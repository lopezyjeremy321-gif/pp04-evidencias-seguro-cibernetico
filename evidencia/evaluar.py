"""Cada pregunta del cuestionario → estado real → evidencia → brecha y arreglo. Lógica pura, probada en tests/."""
from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

import yaml

from . import externo as X
from . import m365

CUESTIONARIO = Path(__file__).with_name("cuestionario.yaml")
GLOBAL = "Global Administrator"

ARREGLOS = {
    "mfa_correo": ("Pasar la política «MFA para todos» de modo informe a activada, después de registrar el MFA de todos.", "Switch the “MFA for all users” policy from report-only to on, after everyone has registered MFA."),
    "mfa_registro": ("Registrar Microsoft Authenticator a cada usuario de la lista (15 minutos por persona, en persona).", "Register Microsoft Authenticator for each listed user (15 minutes each, in person)."),
    "mfa_admins": ("Registrar MFA resistente al phishing (llave FIDO2 o passkey) en cada cuenta de administrador hoy mismo.", "Register phishing-resistant MFA (FIDO2 key or passkey) on every admin account today."),
    "auth_heredada": ("Activar la política de acceso condicional que bloquea la autenticación heredada.", "Turn on the conditional access policy that blocks legacy authentication."),
    "admins": ("Dejar 2 administradores globales con cuentas solo de administración; el proveedor, con un rol menor y MFA.", "Keep 2 global admins on admin-only accounts; give the vendor a lesser role with MFA."),
    "reenvio_reglas": ("Borrar las reglas de reenvío a buzones personales y avisar a cada persona del motivo.", "Delete the rules forwarding to personal mailboxes and tell each person why."),
    "reenvio_org": ("Poner AutoForwardingMode en Off en la política de correo saliente.", "Set AutoForwardingMode to Off in the outbound spam policy."),
    "dmarc": ("Activar la firma DKIM y subir DMARC a p=quarantine tras revisar los informes (ver el laboratorio DMARC, PP02).", "Turn on DKIM signing and move DMARC to p=quarantine after reviewing reports (see the DMARC lab, PP02)."),
    "auditoria": ("Mantener la auditoría unificada activada y revisar la retención.", "Keep unified audit logging on and review retention."),
    "rdp_expuesto": ("Cerrar el puerto 3389 a Internet y dar acceso remoto por VPN o puerta de enlace con MFA.", "Close port 3389 to the internet and provide remote access via VPN or a gateway with MFA."),
    "tls": ("Renovar el certificado o activar la renovación automática.", "Renew the certificate or enable auto-renewal."),
    "restauracion": ("Repetir la prueba de restauración cada 6 meses y guardar el registro.", "Repeat the restore test every 6 months and keep the record."),
}
ARREGLOS_MANUAL = {
    "mfa_acceso_remoto": ("VPN o puerta de enlace con MFA para todo acceso remoto; nada de RDP directo.", "VPN or gateway with MFA for all remote access; no direct RDP."),
    "bajas": ("Desactivar la cuenta y quitar la licencia el último día; revisar la lista cada mes.", "Disable the account and remove the license on the last day; review monthly."),
    "gestor_contrasenas": ("Gestor de contraseñas de empresa (Bitwarden, 1Password) con bóvedas compartidas.", "Business password manager (Bitwarden, 1Password) with shared vaults."),
    "filtro_correo": ("Mantener las directivas predefinidas de seguridad estricta de Defender.", "Keep Defender's strict preset security policies."),
    "edr": ("Instalar el EDR en los equipos que faltan, también el del rayos X.", "Install EDR on the missing devices, including the X-ray PC."),
    "parcheo": ("Parches automáticos también en el servidor, con ventana semanal.", "Automatic patching for the server too, with a weekly window."),
    "sin_soporte": ("Comprar ESU o aislar el equipo en su propia red sin Internet.", "Buy ESU or isolate the device on its own network with no internet."),
    "cifrado": ("BitLocker en todos los portátiles, con la clave guardada en Entra ID.", "BitLocker on every laptop, recovery key escrowed in Entra ID."),
    "inventario": ("Inventario automático desde Intune/Defender.", "Automatic inventory from Intune/Defender."),
    "acceso_proveedores": ("Acceso de proveedores solo por una herramienta con MFA y sesiones grabadas.", "Vendor access only through a tool with MFA and recorded sessions."),
    "copias_frecuencia": ("Mantener la copia diaria y vigilar los avisos de fallo.", "Keep daily backups and watch failure alerts."),
    "copias_offline": ("Una copia fuera de la red: almacenamiento inmutable en la nube o disco rotado fuera de la clínica.", "One copy off the network: immutable cloud storage or a rotated off-site disk."),
    "copias_cloud": ("Copia del correo y de OneDrive con un servicio de copia de Microsoft 365.", "Back up mail and OneDrive with a Microsoft 365 backup service."),
    "formacion": ("Formación anual de 45 minutos en español e inglés, con constancia de asistencia.", "Yearly 45-minute training in Spanish and English, with attendance records."),
    "simulacion_phishing": ("Simulación trimestral con el simulador de Defender incluido en la licencia.", "Quarterly simulation with the Defender simulator included in the license."),
    "plan_incidentes": ("Completar la plantilla del plan (plantillas/) y hacer un simulacro de mesa de una hora.", "Complete the plan template (plantillas/) and run a one-hour tabletop."),
    "verificacion_pagos": ("Regla escrita: todo cambio de cuenta se confirma llamando a un número ya conocido.", "Written rule: every bank change is confirmed by calling a known number."),
    "contactos_incidente": ("Lista de contactos de incidente impresa y en el plan.", "Printed incident contact list, also in the plan."),
    "datos_sensibles": ("Mantener el inventario de datos al día.", "Keep the data inventory up to date."),
    "proveedores_criticos": ("Añadir cláusulas de seguridad y aviso de incidentes a los contratos.", "Add security and breach-notice clauses to contracts."),
}


def cargar_cuestionario() -> list[dict]:
    return yaml.safe_load(CUESTIONARIO.read_text(encoding="utf-8"))


def _r(estado, es, en, evidencia=None):
    return {"estado": estado, "detalle": {"es": es, "en": en}, "evidencia": evidencia}


def auto(clave: str, d: Path, ext: dict, restauraciones: list[dict], hoy: date) -> dict:
    ca = m365.politicas_ca(d)
    sin = m365.sin_mfa(d)
    ex = m365.exchange(d)
    ra = X.resumen(ext)
    nombres = lambda xs: ", ".join(x["upn"].split("@")[0] for x in xs)  # noqa: E731
    if clave == "mfa_correo":
        e = ca["mfa_todos"]
        if e == "enabled":
            return _r("cumple", "Política de MFA para todos activada.", "MFA-for-all policy is on.", "graph/conditionalAccessPolicies.json")
        if e == "enabledForReportingButNotEnforced":
            return _r("parcial", "La política «MFA para todos» existe pero está en modo informe: no se aplica.", "The “MFA for all” policy exists but is report-only: it is not enforced.", "graph/conditionalAccessPolicies.json")
        return _r("no_cumple", "Ninguna política exige MFA a todos y los valores de seguridad predeterminados están desactivados.", "No policy requires MFA for everyone and security defaults are off.", "graph/conditionalAccessPolicies.json")
    if clave == "mfa_registro":
        if not sin:
            return _r("cumple", "Todos los usuarios activos tienen MFA registrado.", "Every active user has MFA registered.", "graph/userRegistrationDetails.json")
        n_act = len(m365.usuarios_activos(d))
        return _r("no_cumple", f"{len(sin)} de {n_act} usuarios activos sin MFA: {nombres(sin)}.", f"{len(sin)} of {n_act} active users without MFA: {nombres(sin)}.",
                  {"archivo": "graph/userRegistrationDetails.json", "filas": sin})
    if clave == "mfa_admins":
        adm = [x for x in sin if x["admin"]]
        if not adm:
            return _r("cumple", "Todas las cuentas de administración tienen MFA registrado.", "Every admin account has MFA registered.", "graph/roleAssignments.json")
        return _r("no_cumple", f"Administrador sin MFA registrado: {nombres(adm)} ({', '.join(adm[0]['roles'])}). La política de MFA para administradores le pedirá registrarlo, y quien tenga su contraseña podría hacerlo antes.",
                  f"Admin without MFA registered: {nombres(adm)} ({', '.join(adm[0]['roles'])}). The admin MFA policy will ask them to register, and whoever has the password could do it first.",
                  {"archivo": "graph/roleAssignments.json + userRegistrationDetails.json", "filas": adm})
    if clave == "auth_heredada":
        if ca["bloqueo_heredada"] == "enabled":
            return _r("cumple", "La autenticación heredada está bloqueada.", "Legacy authentication is blocked.", "graph/conditionalAccessPolicies.json")
        es_ = {"disabled": "existe pero está desactivada", "enabledForReportingButNotEnforced": "existe pero está en modo informe", None: "no existe"}
        en_ = {"disabled": "exists but is off", "enabledForReportingButNotEnforced": "exists but is report-only", None: "does not exist"}
        e = ca["bloqueo_heredada"]
        return _r("no_cumple", f"La política que bloquea la autenticación heredada {es_.get(e, e)}.", f"The policy blocking legacy authentication {en_.get(e, e)}.", "graph/conditionalAccessPolicies.json")
    if clave == "admins":
        globales = [u for u, roles in m365.admins(d).items() if GLOBAL in roles]
        sin_ids = {x["upn"] for x in sin}
        malos = [u for u in globales if u in sin_ids]
        est = "cumple" if 2 <= len(globales) <= 4 and not malos else "parcial"
        return _r(est, f"{len(globales)} administradores globales: {', '.join(u.split('@')[0] for u in globales)}" + (f"; sin MFA: {', '.join(u.split('@')[0] for u in malos)}." if malos else "."),
                  f"{len(globales)} global admins: {', '.join(u.split('@')[0] for u in globales)}" + (f"; without MFA: {', '.join(u.split('@')[0] for u in malos)}." if malos else "."),
                  {"archivo": "graph/roleAssignments.json", "filas": globales})
    if clave == "reenvio_reglas":
        rs = m365.reenvios_externos(d)
        if not rs:
            return _r("cumple", "Ninguna regla reenvía fuera de la organización.", "No rule forwards outside the organization.", "graph/messageRules/")
        return _r("no_cumple", f"{len(rs)} reglas reenvían a buzones externos: " + "; ".join(f"{r['buzon'].split('@')[0]} → {r['destino']}" for r in rs) + ".",
                  f"{len(rs)} rules forward to external mailboxes: " + "; ".join(f"{r['buzon'].split('@')[0]} → {r['destino']}" for r in rs) + ".",
                  {"archivo": "graph/users/{id}/mailFolders/inbox/messageRules", "filas": rs})
    if clave == "reenvio_org":
        if ex["reenvio_externo_bloqueado"]:
            return _r("cumple", "El reenvío automático externo está bloqueado.", "External auto-forwarding is blocked.", "exchange/HostedOutboundSpamFilterPolicy.json")
        return _r("no_cumple", f"La política de correo saliente permite reenviar fuera (AutoForwardingMode = {ex['reenvio_auto_politica']}).",
                  f"The outbound policy allows forwarding out (AutoForwardingMode = {ex['reenvio_auto_politica']}).", "exchange/HostedOutboundSpamFilterPolicy.json")
    if clave == "dmarc":
        ok = [k for k in ("spf", "dkim", "dmarc") if ra[k] == "ok"]
        pol = (ext.get("dmarc") or {}).get("politica")
        est = "cumple" if len(ok) == 3 else ("parcial" if ok else "no_cumple")
        return _r(est, f"SPF {ra['spf']}, DKIM {ra['dkim']}, DMARC p={pol or 'ninguna'}.", f"SPF {ra['spf']}, DKIM {ra['dkim']}, DMARC p={pol or 'none'}.", "externo.json (DNS)")
    if clave == "auditoria":
        a = ex["auditoria_unificada"]
        return _r("cumple" if a else "no_cumple", "Auditoría unificada activada." if a else "Auditoría unificada desactivada.",
                  "Unified audit logging is on." if a else "Unified audit logging is off.", "exchange/AdminAuditLogConfig.json")
    if clave == "rdp_expuesto":
        pr = ra["puertos_riesgo"]
        if not pr:
            return _r("cumple", "Los datos públicos no muestran servicios de administración abiertos.", "Public data shows no admin services open.", "externo.json (InternetDB)")
        return _r("no_cumple", "Abierto a Internet según datos públicos: " + ", ".join(f"{p}: {n}" for p, n in pr.items()) + ".",
                  "Open to the internet per public data: " + ", ".join(f"{p}: {n}" for p, n in pr.items()) + ".", {"archivo": "externo.json (InternetDB)", "filas": ext.get("internetdb")})
    if clave == "tls":
        t = ext.get("tls") or {}
        if ra["tls"] == "ok":
            return _r("cumple", f"{t.get('protocolo')}, certificado válido {t.get('dias_restantes')} días más.", f"{t.get('protocolo')}, certificate valid for {t.get('dias_restantes')} more days.", "externo.json (TLS)")
        return _r("parcial", f"{t.get('protocolo')}, pero el certificado caduca en {t.get('dias_restantes')} días.", f"{t.get('protocolo')}, but the certificate expires in {t.get('dias_restantes')} days.", "externo.json (TLS)")
    if clave == "restauracion":
        buenas = [r for r in restauraciones if r.get("resultado") == "ok" and (hoy - date.fromisoformat(r["fecha"])).days <= 365]
        if not buenas:
            return _r("no_cumple", "No hay ninguna prueba de restauración registrada en los últimos 12 meses.", "No restore test recorded in the last 12 months.", "restauraciones.json")
        r = max(buenas, key=lambda x: x["fecha"])
        mins = int((datetime.fromisoformat(r["fin"]) - datetime.fromisoformat(r["inicio"])).total_seconds() // 60)
        return _r("cumple", f"Prueba del {r['fecha']}: {r['que']}; {mins} minutos; verificada por {r['verificado_por']}.",
                  f"Test on {r['fecha']}: {r['que_en']}; {mins} minutes; verified by {r['verificado_por']}.", {"archivo": "restauraciones.json", "filas": [r]})
    raise KeyError(clave)


def evaluar(d: Path, ext: dict, declaraciones: dict, restauraciones: list[dict], hoy: date | None = None) -> list[dict]:
    hoy = hoy or date.today()
    out = []
    resp = (declaraciones or {}).get("respuestas", {})
    for q in cargar_cuestionario():
        tipo, clave = q["fuente"].split(":")
        if tipo == "auto":
            r = auto(clave, d, ext, restauraciones, hoy)
            arr = ARREGLOS[clave]
        else:
            m = resp.get(clave)
            r = _r(m["estado"], m["es"], m["en"], {"adjunto": m.get("adjunto"), "declara": declaraciones.get("quien")}) if m else \
                _r("sin_evidencia", "Sin respuesta ni evidencia.", "No answer or evidence.")
            arr = ARREGLOS_MANUAL[clave]
        r.update({"id": q["id"], "tema": q["tema"], "pregunta": {"es": q["es"], "en": q["en"]}, "tipo": tipo, "clave": clave,
                  "arreglo": None if r["estado"] == "cumple" else {"es": arr[0], "en": arr[1]}})
        out.append(r)
    return out


def resumen(filas: list[dict]) -> dict:
    estados = ("cumple", "parcial", "no_cumple", "sin_evidencia")
    por_tema: dict[str, dict] = {}
    for f in filas:
        t = por_tema.setdefault(f["tema"], {e: 0 for e in estados})
        t[f["estado"]] += 1
    total = {e: sum(1 for f in filas if f["estado"] == e) for e in estados}
    return {"preguntas": len(filas), "automaticas": sum(1 for f in filas if f["tipo"] == "auto"), "total": total, "por_tema": por_tema}


def cargar_demo(d: Path) -> tuple[dict, dict, list]:
    ext = json.loads((d / "externo.json").read_text(encoding="utf-8"))
    dec = yaml.safe_load((d / "declaraciones.yaml").read_text(encoding="utf-8"))
    res = json.loads((d / "restauraciones.json").read_text(encoding="utf-8"))
    return ext, dec, res
