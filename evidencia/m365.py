"""Parsers de las exportaciones de solo lectura de Microsoft 365 (formato real de Graph v1.0 y de Exchange Online PowerShell).
Cada función recibe la carpeta con las exportaciones y devuelve datos simples. Lógica pura, probada en tests/."""
from __future__ import annotations

import json
from pathlib import Path

GLOBAL_ADMIN = "62e90394-69f5-4237-9190-012177145e10"


def _leer(carpeta: Path, rel: str):
    p = carpeta / rel
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return d["value"] if isinstance(d, dict) and "value" in d else d


def dominios_propios(carpeta: Path) -> set[str]:
    return {u["userPrincipalName"].split("@")[1].lower() for u in _leer(carpeta, "graph/users.json") or [] if u.get("userType") == "Member"}


def usuarios_activos(carpeta: Path) -> list[dict]:
    """Miembros habilitados (sin invitados ni cuentas deshabilitadas)."""
    return [u for u in _leer(carpeta, "graph/users.json") or [] if u.get("accountEnabled") and u.get("userType") == "Member"]


def admins(carpeta: Path) -> dict[str, list[str]]:
    """UPN → roles de administración (roleManagement/directory/roleAssignments con principal y roleDefinition expandidos)."""
    out: dict[str, list[str]] = {}
    for a in _leer(carpeta, "graph/roleAssignments.json") or []:
        upn = (a.get("principal") or {}).get("userPrincipalName")
        if upn:
            out.setdefault(upn.lower(), []).append((a.get("roleDefinition") or {}).get("displayName") or a["roleDefinitionId"])
    return out


def sin_mfa(carpeta: Path) -> list[dict]:
    """Usuarios activos sin ningún método de MFA registrado (reports/authenticationMethods/userRegistrationDetails)."""
    activos = {u["id"]: u for u in usuarios_activos(carpeta)}
    roles = admins(carpeta)
    out = []
    for r in _leer(carpeta, "graph/userRegistrationDetails.json") or []:
        if r["id"] in activos and not r.get("isMfaRegistered"):
            upn = r["userPrincipalName"].lower()
            out.append({"upn": upn, "nombre": r.get("userDisplayName"), "cargo": activos[r["id"]].get("jobTitle"),
                        "admin": bool(roles.get(upn)) or bool(r.get("isAdmin")), "roles": roles.get(upn, [])})
    return out


def _cubre_a_todos(p: dict) -> bool:
    u = p["conditions"]["users"]
    return "All" in u.get("includeUsers", []) and not u.get("excludeUsers") and not u.get("excludeGroups")


def politicas_ca(carpeta: Path) -> dict:
    """Resumen de acceso condicional: MFA para todos / para admins (y si se aplica o solo informa) y bloqueo de autenticación heredada."""
    pols = _leer(carpeta, "graph/conditionalAccessPolicies.json") or []
    defaults = _leer(carpeta, "graph/identitySecurityDefaultsEnforcementPolicy.json") or {}
    res = {"security_defaults": bool(defaults.get("isEnabled")), "mfa_todos": None, "mfa_admins": None, "bloqueo_heredada": None, "politicas": []}
    for p in pols:
        ctrl = set((p.get("grantControls") or {}).get("builtInControls") or [])
        apps = p["conditions"]["applications"].get("includeApplications", [])
        tipos = set(p["conditions"].get("clientAppTypes") or [])
        res["politicas"].append({"nombre": p["displayName"], "estado": p["state"], "controles": sorted(ctrl)})
        if "mfa" in ctrl and "All" in apps:
            if _cubre_a_todos(p):
                res["mfa_todos"] = _mejor(res["mfa_todos"], p["state"])
            if GLOBAL_ADMIN in p["conditions"]["users"].get("includeRoles", []) or _cubre_a_todos(p):
                res["mfa_admins"] = _mejor(res["mfa_admins"], p["state"])
        if "block" in ctrl and tipos & {"exchangeActiveSync", "other"}:
            res["bloqueo_heredada"] = _mejor(res["bloqueo_heredada"], p["state"])
    if res["security_defaults"]:
        res["mfa_todos"] = res["mfa_admins"] = res["bloqueo_heredada"] = "enabled"
    return res


def _mejor(actual: str | None, nuevo: str) -> str:
    orden = {"enabled": 3, "enabledForReportingButNotEnforced": 2, "disabled": 1, None: 0}
    return nuevo if orden.get(nuevo, 0) > orden.get(actual, 0) else actual


def reenvios_externos(carpeta: Path) -> list[dict]:
    """Reglas de bandeja de entrada que reenvían o redirigen fuera de los dominios propios (users/{id}/mailFolders/inbox/messageRules)."""
    propios = dominios_propios(carpeta)
    upn = {u["id"]: u["userPrincipalName"].lower() for u in usuarios_activos(carpeta)}
    out = []
    for f in sorted((carpeta / "graph" / "messageRules").glob("*.json")):
        uid = f.stem
        for r in _leer(carpeta, f"graph/messageRules/{f.name}") or []:
            if not r.get("isEnabled", True):
                continue
            for accion in ("forwardTo", "redirectTo", "forwardAsAttachmentTo"):
                for d in (r.get("actions") or {}).get(accion) or []:
                    dest = d["emailAddress"]["address"].lower()
                    if dest.split("@")[-1] not in propios:
                        out.append({"buzon": upn.get(uid, uid), "regla": r["displayName"], "accion": accion, "destino": dest})
    return out


def exchange(carpeta: Path) -> dict:
    audit = _leer(carpeta, "exchange/AdminAuditLogConfig.json") or {}
    salida = _leer(carpeta, "exchange/HostedOutboundSpamFilterPolicy.json") or []
    remoto = _leer(carpeta, "exchange/RemoteDomain.json") or []
    pol = next((p for p in salida if p.get("IsDefault")), salida[0] if salida else {})
    dom = next((d for d in remoto if d.get("Identity") == "Default"), {})
    # "Automatic" = el sistema decide; desde 2020 Microsoft lo trata como desactivado para reenvío externo
    return {"auditoria_unificada": audit.get("UnifiedAuditLogIngestionEnabled"),
            "reenvio_auto_politica": pol.get("AutoForwardingMode"), "reenvio_auto_dominio_remoto": dom.get("AutoForwardEnabled"),
            "reenvio_externo_bloqueado": pol.get("AutoForwardingMode") in ("Off", "Automatic") if pol else None}
