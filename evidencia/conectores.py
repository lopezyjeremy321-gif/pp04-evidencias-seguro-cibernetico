"""Conectores de SOLO LECTURA. Guardan las respuestas tal cual en la misma estructura de carpetas que la demo, así los
parsers no distinguen entre datos reales y sintéticos.

Microsoft 365 (Graph, aplicación con consentimiento de administrador y SOLO permisos de lectura):
  User.Read.All, AuditLog.Read.All (userRegistrationDetails), Policy.Read.All (acceso condicional y valores
  predeterminados), RoleManagement.Read.Directory, MailboxSettings.Read (reglas de bandeja de entrada).
  Exchange (auditoría y reenvío automático): scripts/exportar_exchange.ps1, que solo usa cmdlets Get-*.
Google Workspace: token de un administrador con los ámbitos admin.directory.user.readonly y gmail.settings.basic (lectura).

La clase Lector solo sabe hacer GET: no hay ningún método que escriba. Las credenciales van en .env (nunca en el repo)."""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

GRAPH = "https://graph.microsoft.com/v1.0"
ENDPOINTS_GRAPH = {
    "graph/users.json": "/users?$select=id,displayName,userPrincipalName,mail,jobTitle,accountEnabled,userType,assignedLicenses&$top=999",
    "graph/userRegistrationDetails.json": "/reports/authenticationMethods/userRegistrationDetails",
    "graph/identitySecurityDefaultsEnforcementPolicy.json": "/policies/identitySecurityDefaultsEnforcementPolicy",
    "graph/conditionalAccessPolicies.json": "/identity/conditionalAccess/policies",
    "graph/roleAssignments.json": "/roleManagement/directory/roleAssignments?$expand=principal,roleDefinition",
}


class Lector:
    """Cliente HTTP de solo lectura con paginación (@odata.nextLink / nextPageToken)."""

    def __init__(self, token: str, abrir=urllib.request.urlopen):
        self._token = token
        self._abrir = abrir

    def get(self, url: str) -> dict:
        req = urllib.request.Request(url, method="GET", headers={"Authorization": f"Bearer {self._token}", "Accept": "application/json"})
        with self._abrir(req) as r:
            return json.loads(r.read())

    def get_todo(self, url: str) -> dict:
        """Une todas las páginas de una colección de Graph en un solo objeto {"value": [...]}."""
        primera = self.get(url)
        if "value" not in primera:
            return primera
        valores, sig = list(primera["value"]), primera.get("@odata.nextLink")
        while sig:
            p = self.get(sig)
            valores += p.get("value", [])
            sig = p.get("@odata.nextLink")
        primera["value"] = valores
        primera.pop("@odata.nextLink", None)
        return primera


def token_graph(tenant: str, client_id: str, secreto: str, abrir=urllib.request.urlopen) -> str:
    """Flujo de credenciales de cliente (app-only). Pide solo el ámbito .default: los permisos son los de lectura concedidos."""
    datos = urllib.parse.urlencode({"client_id": client_id, "client_secret": secreto, "grant_type": "client_credentials",
                                    "scope": "https://graph.microsoft.com/.default"}).encode()
    req = urllib.request.Request(f"https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token", data=datos, method="POST")
    with abrir(req) as r:
        return json.loads(r.read())["access_token"]


def exportar_m365(destino: Path, lector: Lector) -> list[str]:
    hechos = []
    for rel, ruta in ENDPOINTS_GRAPH.items():
        _guardar(destino / rel, lector.get_todo(GRAPH + ruta))
        hechos.append(rel)
    usuarios = json.loads((destino / "graph/users.json").read_text(encoding="utf-8"))["value"]
    for u in usuarios:
        if u.get("accountEnabled") and u.get("userType") == "Member":
            try:
                reglas = lector.get_todo(f"{GRAPH}/users/{u['id']}/mailFolders/inbox/messageRules")
            except urllib.error.HTTPError as e:   # usuario sin buzón
                if e.code != 404:
                    raise
                reglas = {"value": []}
            _guardar(destino / "graph" / "messageRules" / f"{u['id']}.json", reglas)
    hechos.append("graph/messageRules/")
    return hechos


def exportar_workspace(destino: Path, lector: Lector, dominio: str) -> list[str]:
    users, token = [], None
    while True:
        q = {"domain": dominio, "maxResults": 500, "projection": "basic"}
        if token:
            q["pageToken"] = token
        p = lector.get("https://admin.googleapis.com/admin/directory/v1/users?" + urllib.parse.urlencode(q))
        users += p.get("users", [])
        token = p.get("nextPageToken")
        if not token:
            break
    _guardar(destino / "workspace/users.json", {"kind": "admin#directory#users", "users": users})
    fw = {}
    for u in users:
        if not u.get("suspended"):
            fw[u["primaryEmail"]] = lector.get(f"https://gmail.googleapis.com/gmail/v1/users/{urllib.parse.quote(u['primaryEmail'])}/settings/autoForwarding")
    _guardar(destino / "workspace/autoForwarding.json", fw)
    return ["workspace/users.json", "workspace/autoForwarding.json"]


def _guardar(p: Path, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def desde_entorno(destino: Path) -> list[str]:
    """Lee GRAPH_TENANT, GRAPH_CLIENT_ID y GRAPH_CLIENT_SECRET del entorno (.env) y exporta."""
    t = token_graph(os.environ["GRAPH_TENANT"], os.environ["GRAPH_CLIENT_ID"], os.environ["GRAPH_CLIENT_SECRET"])
    return exportar_m365(destino, Lector(t))
