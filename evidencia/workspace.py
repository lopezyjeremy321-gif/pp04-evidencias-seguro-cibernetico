"""Parsers de Google Workspace (Admin SDK Directory users.list y Gmail settings.getAutoForwarding), solo lectura."""
from __future__ import annotations

import json
from pathlib import Path


def usuarios(carpeta: Path) -> list[dict]:
    d = json.loads((carpeta / "workspace" / "users.json").read_text(encoding="utf-8"))
    return [u for u in d.get("users", []) if not u.get("suspended") and not u.get("archived")]


def sin_2sv(carpeta: Path) -> list[dict]:
    return [{"upn": u["primaryEmail"].lower(), "nombre": u["name"]["fullName"], "admin": bool(u.get("isAdmin") or u.get("isDelegatedAdmin")),
             "aplicado": bool(u.get("isEnforcedIn2Sv"))} for u in usuarios(carpeta) if not u.get("isEnrolledIn2Sv")]


def reenvios_externos(carpeta: Path) -> list[dict]:
    p = carpeta / "workspace" / "autoForwarding.json"
    if not p.exists():
        return []
    propios = {u["primaryEmail"].split("@")[1].lower() for u in usuarios(carpeta)}
    out = []
    for buzon, cfg in json.loads(p.read_text(encoding="utf-8")).items():
        dest = (cfg.get("emailAddress") or "").lower()
        if cfg.get("enabled") and dest and dest.split("@")[-1] not in propios:
            out.append({"buzon": buzon.lower(), "regla": "Reenvío automático de Gmail", "accion": "autoForwarding", "destino": dest})
    return out
