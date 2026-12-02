"""Comprobaciones externas PASIVAS de un dominio: lo que cualquiera ve desde fuera.
- DNS: SPF, DMARC, DKIM (selectores habituales), MX.
- TLS del sitio web: protocolo, emisor y días hasta que caduca el certificado (una conexión normal, como un navegador).
- Puertos expuestos según datos PÚBLICOS de Shodan InternetDB (no se escanea nada).
Solo para dominios del cliente con su permiso."""
from __future__ import annotations

import json
import socket
import ssl
import time
import urllib.request
from datetime import datetime, timezone

SELECTORES = ["selector1", "selector2", "google", "default", "k1", "s1", "s2", "dkim", "zmail", "mail", "smtp"]
RESOLVEDORES = ["1.1.1.1", "8.8.8.8"]   # públicos: el DNS de una red local o VPN puede devolver respuestas falsas


def _resolver():
    import dns.resolver
    r = dns.resolver.Resolver(configure=False)
    r.nameservers = RESOLVEDORES
    r.lifetime = 8
    return r


def ocultar_correos(registro: str | None) -> str | None:
    """Los rua/ruf de DMARC llevan direcciones de correo de personas: no van a un informe que se comparte."""
    import re
    return re.sub(r"mailto:[^,;\s]+", "mailto:[oculto]", registro) if registro else registro


def _txt(nombre: str) -> list[str]:
    try:
        return [b"".join(r.strings).decode("utf-8", "replace") for r in _resolver().resolve(nombre, "TXT")]
    except Exception:
        return []


def dns_correo(dominio: str) -> dict:
    spf = [t for t in _txt(dominio) if t.lower().startswith("v=spf1")]
    dmarc = [t for t in _txt("_dmarc." + dominio) if t.lower().startswith("v=dmarc1")]
    politica = None
    if dmarc:
        partes = dict(p.strip().split("=", 1) for p in dmarc[0].split(";") if "=" in p)
        politica = partes.get("p", "").strip().lower() or None
    dkim = [s for s in SELECTORES if any("p=" in t for t in _txt(f"{s}._domainkey.{dominio}"))]
    try:
        mx = sorted(str(r.exchange).rstrip(".") for r in _resolver().resolve(dominio, "MX"))
    except Exception:
        mx = []
    return {"spf": {"registro": spf[0] if spf else None, "estado": "ok" if len(spf) == 1 else ("varios" if spf else "falta")},
            "dmarc": {"registro": ocultar_correos(dmarc[0]) if dmarc else None, "politica": politica},
            "dkim": {"selectores_encontrados": dkim, "probados": SELECTORES}, "mx": mx}


def tls(host: str, puerto: int = 443) -> dict:
    ctx = ssl.create_default_context()
    with socket.create_connection((host, puerto), timeout=10) as s, ctx.wrap_socket(s, server_hostname=host) as t:
        cert = t.getpeercert()
        caduca = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
        emisor = dict(x[0] for x in cert["issuer"]).get("organizationName") or dict(x[0] for x in cert["issuer"]).get("commonName")
        return {"host": host, "protocolo": t.version(), "emisor": emisor, "caduca": caduca.isoformat(),
                "dias_restantes": (caduca - datetime.now(timezone.utc)).days}


def internetdb(ip: str) -> dict:
    """Datos públicos de Shodan InternetDB (gratis, sin clave). 404 = Shodan no tiene nada de esa IP."""
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://internetdb.shodan.io/{ip}", headers={"User-Agent": "evidencia-seguro/1.0"}), timeout=15) as r:
            d = json.loads(r.read())
            return {"ip": ip, "ports": d.get("ports", []), "vulns": d.get("vulns", []), "hostnames": d.get("hostnames", [])}
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"ip": ip, "ports": [], "vulns": [], "hostnames": [], "nota": "sin datos públicos"}
        raise


def revisar(dominio: str, web: str | None = None) -> dict:
    web = web or dominio
    out = {"dominio": dominio, "fecha": time.strftime("%Y-%m-%dT%H:%M:%S"), "fuente": "consultas reales (DNS, TLS, InternetDB)"}
    out.update(dns_correo(dominio))
    try:
        out["tls"] = tls(web)
    except Exception as e:  # noqa: BLE001
        out["tls"] = {"host": web, "error": type(e).__name__}
    try:
        ip = str(_resolver().resolve(web, "A")[0])
        out["internetdb"] = internetdb(ip)
    except Exception as e:  # noqa: BLE001
        out["internetdb"] = {"error": type(e).__name__}
    return out


PUERTOS_RIESGO = {3389: "RDP (escritorio remoto)", 22: "SSH", 23: "Telnet", 445: "SMB", 5900: "VNC", 21: "FTP", 1433: "SQL Server", 3306: "MySQL"}


def resumen(ext: dict) -> dict:
    """Estado de cada comprobación externa: ok / brecha, con su detalle."""
    pol = (ext.get("dmarc") or {}).get("politica")
    puertos = (ext.get("internetdb") or {}).get("ports", [])
    t = ext.get("tls") or {}
    return {
        "spf": "ok" if (ext.get("spf") or {}).get("estado") == "ok" else "brecha",
        "dmarc": "ok" if pol in ("quarantine", "reject") else "brecha",
        "dkim": "ok" if (ext.get("dkim") or {}).get("selectores_encontrados") else "brecha",
        "tls": "ok" if t.get("protocolo") in ("TLSv1.2", "TLSv1.3") and t.get("dias_restantes", 0) >= 30 else "brecha",
        "puertos_riesgo": {p: PUERTOS_RIESGO[p] for p in puertos if p in PUERTOS_RIESGO},
        "vulns_publicas": (ext.get("internetdb") or {}).get("vulns", []),
    }
