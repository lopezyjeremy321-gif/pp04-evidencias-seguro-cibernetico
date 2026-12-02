"""Genera el inquilino SINTÉTICO de la demo, "Clínica Dental Brisa (demo)" (Florida, 18 usuarios), con el mismo formato
que devuelven Microsoft Graph v1.0 y Exchange Online PowerShell (ConvertTo-Json). Nada de esto es real.
Sembrado a propósito: 3 usuarios sin MFA, 1 admin global sin MFA, 2 reglas de reenvío a buzones externos, MFA para todos
solo en modo informe, autenticación heredada sin bloquear, reenvío automático externo permitido, DMARC p=none, RDP expuesto.
También genera un dominio de Google Workspace pequeño para probar los parsers de Workspace.
Uso: python scripts/generar_demo.py"""
from __future__ import annotations

import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMO = ROOT / "demo"
DOM = "clinicadentalbrisa.example"
G = "https://graph.microsoft.com/v1.0/$metadata#"
GLOBAL_ADMIN = "62e90394-69f5-4237-9190-012177145e10"
EXCHANGE_ADMIN = "29232cdf-9323-42fd-ade2-1d097af3e4de"

# (usuario, nombre, cargo, mfa, métodos)
GENTE = [
    ("ana.perez", "Ana Pérez", "Gerente", True, ["microsoftAuthenticatorPush", "softwareOneTimePasscode"]),
    ("dr.luis.vega", "Dr. Luis Vega", "Odontólogo titular", True, ["microsoftAuthenticatorPush"]),
    ("dra.marta.rios", "Dra. Marta Ríos", "Ortodoncista", True, ["microsoftAuthenticatorPush"]),
    ("dr.pablo.soto", "Dr. Pablo Soto", "Endodoncista", True, ["mobilePhone"]),
    ("recepcion", "Recepción", "Buzón compartido con licencia", False, []),
    ("carla.mendez", "Carla Méndez", "Recepcionista", True, ["microsoftAuthenticatorPush"]),
    ("jose.ortiz", "José Ortiz", "Recepcionista", False, []),
    ("facturacion", "Facturación", "Cobros y seguros dentales", True, ["mobilePhone"]),
    ("lucia.ramos", "Lucía Ramos", "Higienista", True, ["microsoftAuthenticatorPush"]),
    ("diego.cruz", "Diego Cruz", "Higienista", True, ["microsoftAuthenticatorPush"]),
    ("sofia.leon", "Sofía León", "Asistente dental", True, ["mobilePhone"]),
    ("mateo.gil", "Mateo Gil", "Asistente dental", False, []),
    ("valeria.paz", "Valeria Paz", "Asistente dental", True, ["microsoftAuthenticatorPush"]),
    ("andres.mora", "Andrés Mora", "Técnico de rayos X", True, ["softwareOneTimePasscode"]),
    ("paula.navas", "Paula Navas", "Coordinadora de citas", True, ["microsoftAuthenticatorPush"]),
    ("it.externo", "Soporte TI (externo)", "Proveedor de informática", False, []),
    ("admin.brisa", "Admin Brisa", "Cuenta de administración", True, ["fido2", "microsoftAuthenticatorPush"]),
    ("contabilidad", "Contabilidad", "Contadora externa", True, ["mobilePhone"]),
]
ADMINS = {"admin.brisa": [GLOBAL_ADMIN], "it.externo": [GLOBAL_ADMIN], "ana.perez": [EXCHANGE_ADMIN]}


def uid(nombre: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{nombre}.{DOM}"))


def escribir(rel: str, obj):
    p = DEMO / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def main():
    users, reg = [], []
    for u, nombre, cargo, mfa, metodos in GENTE:
        upn = f"{u}@{DOM}"
        users.append({"id": uid(u), "displayName": nombre, "userPrincipalName": upn, "mail": upn, "jobTitle": cargo,
                      "accountEnabled": True, "userType": "Member", "assignedLicenses": [{"skuId": "f245ecc8-75af-4f8e-b61f-27d8114de5f3", "disabledPlans": []}]})
        reg.append({"id": uid(u), "userPrincipalName": upn, "userDisplayName": nombre, "userType": "member", "isAdmin": u in ADMINS,
                    "isSsprRegistered": mfa, "isSsprEnabled": True, "isSsprCapable": mfa, "isMfaRegistered": mfa, "isMfaCapable": mfa,
                    "isPasswordlessCapable": "fido2" in metodos, "methodsRegistered": metodos,
                    "isSystemPreferredAuthenticationMethodEnabled": True, "systemPreferredAuthenticationMethods": metodos[:1],
                    "userPreferredMethodForSecondaryAuthentication": "push" if "microsoftAuthenticatorPush" in metodos else ("sms" if metodos else "none"),
                    "lastUpdatedDateTime": "2026-11-28T06:12:44Z"})
    # una cuenta deshabilitada (antigua empleada): no cuenta como usuario sin MFA
    users.append({"id": uid("rosa.bello"), "displayName": "Rosa Bello (baja)", "userPrincipalName": f"rosa.bello@{DOM}", "mail": None,
                  "jobTitle": "Recepcionista (baja 2025)", "accountEnabled": False, "userType": "Member", "assignedLicenses": []})
    reg.append({"id": uid("rosa.bello"), "userPrincipalName": f"rosa.bello@{DOM}", "userDisplayName": "Rosa Bello (baja)", "userType": "member",
                "isAdmin": False, "isSsprRegistered": False, "isSsprEnabled": True, "isSsprCapable": False, "isMfaRegistered": False,
                "isMfaCapable": False, "isPasswordlessCapable": False, "methodsRegistered": [], "isSystemPreferredAuthenticationMethodEnabled": True,
                "systemPreferredAuthenticationMethods": [], "userPreferredMethodForSecondaryAuthentication": "none", "lastUpdatedDateTime": "2026-11-28T06:12:44Z"})
    # un invitado externo (laboratorio dental): tampoco es usuario de la clínica
    users.append({"id": uid("lab.guest"), "displayName": "Laboratorio Dental Sur (invitado)", "userPrincipalName": f"pedidos_labsur.example#EXT#@{DOM}",
                  "mail": "pedidos@labsur.example", "jobTitle": None, "accountEnabled": True, "userType": "Guest", "assignedLicenses": []})
    escribir("graph/users.json", {"@odata.context": G + "users(id,displayName,userPrincipalName,mail,jobTitle,accountEnabled,userType,assignedLicenses)", "value": users})
    escribir("graph/userRegistrationDetails.json", {"@odata.context": G + "reports/authenticationMethods/userRegistrationDetails", "value": reg})
    escribir("graph/identitySecurityDefaultsEnforcementPolicy.json", {
        "@odata.context": G + "policies/identitySecurityDefaultsEnforcementPolicy/$entity", "id": "00000000-0000-0000-0000-000000000005",
        "displayName": "Security Defaults", "description": "Security defaults is a set of basic identity security mechanisms recommended by Microsoft.", "isEnabled": False})
    pol = lambda nombre, estado, incluir, roles, control, apps=("All",), tipos=("all",): {  # noqa: E731
        "id": str(uuid.uuid5(uuid.NAMESPACE_URL, nombre)), "displayName": nombre, "state": estado, "createdDateTime": "2024-03-11T15:02:10Z",
        "conditions": {"users": {"includeUsers": list(incluir), "excludeUsers": [], "includeRoles": list(roles), "excludeRoles": [], "includeGroups": [], "excludeGroups": []},
                       "applications": {"includeApplications": list(apps), "excludeApplications": []}, "clientAppTypes": list(tipos),
                       "platforms": None, "locations": None, "signInRiskLevels": [], "userRiskLevels": []},
        "grantControls": {"operator": "OR", "builtInControls": [control], "customAuthenticationFactors": [], "termsOfUse": []}, "sessionControls": None}
    escribir("graph/conditionalAccessPolicies.json", {"@odata.context": G + "identity/conditionalAccess/policies", "value": [
        pol("CA01 - MFA para administradores", "enabled", [], [GLOBAL_ADMIN, EXCHANGE_ADMIN], "mfa"),
        pol("CA02 - MFA para todos los usuarios", "enabledForReportingButNotEnforced", ["All"], [], "mfa"),
        pol("CA03 - Bloquear autenticación heredada", "disabled", ["All"], [], "block", tipos=("exchangeActiveSync", "other")),
    ]})
    defs = {GLOBAL_ADMIN: "Global Administrator", EXCHANGE_ADMIN: "Exchange Administrator"}
    asign = []
    for u, roles in ADMINS.items():
        nombre = next(g[1] for g in GENTE if g[0] == u)
        for r in roles:
            asign.append({"id": str(uuid.uuid5(uuid.NAMESPACE_URL, u + r)), "principalId": uid(u), "roleDefinitionId": r, "directoryScopeId": "/",
                          "principal": {"@odata.type": "#microsoft.graph.user", "id": uid(u), "displayName": nombre, "userPrincipalName": f"{u}@{DOM}"},
                          "roleDefinition": {"id": r, "displayName": defs[r], "isBuiltIn": True}})
    escribir("graph/roleAssignments.json", {"@odata.context": G + "roleManagement/directory/roleAssignments(principal(),roleDefinition())", "value": asign})
    regla = lambda nombre, accion, destinos: {  # noqa: E731
        "id": str(uuid.uuid5(uuid.NAMESPACE_URL, nombre))[:28] + "=", "displayName": nombre, "sequence": 1, "isEnabled": True, "hasError": False, "isReadOnly": False,
        "conditions": {}, "exceptions": {}, "actions": {accion: [{"emailAddress": {"name": d, "address": d}} for d in destinos], "stopProcessingRules": False}}
    reglas = {
        "recepcion": [regla("Copia al móvil", "forwardTo", ["recepcion.brisa@gmail.example"])],
        "facturacion": [regla("Pagos de seguros", "redirectTo", ["cobros.brisa@outlook.example"]), regla("Archivar facturas", "moveToFolder", [])],
        "ana.perez": [regla("Avisos de citas a Paula", "forwardTo", [f"paula.navas@{DOM}"])],
    }
    for u, _, _, _, _ in GENTE:
        rs = reglas.get(u, [])
        for r in rs:
            if not r["actions"].get("moveToFolder") and "moveToFolder" in r["actions"]:
                r["actions"] = {"moveToFolder": "AAMkAGI2Facturas", "stopProcessingRules": False}
        escribir(f"graph/messageRules/{uid(u)}.json", {"@odata.context": G + f"users('{uid(u)}')/mailFolders('inbox')/messageRules", "value": rs})
    escribir("exchange/AdminAuditLogConfig.json", {"Name": "Admin Audit Log Settings", "AdminAuditLogEnabled": True, "UnifiedAuditLogIngestionEnabled": True,
                                                   "AdminAuditLogAgeLimit": "90.00:00:00", "LogLevel": "None"})
    escribir("exchange/HostedOutboundSpamFilterPolicy.json", [{"Name": "Default", "Identity": "Default", "IsDefault": True, "AutoForwardingMode": "On",
                                                              "RecipientLimitExternalPerHour": 0, "ActionWhenThresholdReached": "BlockUserForToday"}])
    escribir("exchange/RemoteDomain.json", [{"Identity": "Default", "DomainName": "*", "AutoForwardEnabled": True, "AutoReplyEnabled": True}])
    escribir("externo.json", {
        "dominio": DOM, "fuente": "SINTÉTICO (el dominio de la demo no existe); mismo formato que evidencia/externo.py",
        "spf": {"registro": "v=spf1 include:spf.protection.outlook.com ~all", "estado": "ok"},
        "dmarc": {"registro": f"v=DMARC1; p=none; rua=mailto:dmarc@{DOM}", "politica": "none"},
        "dkim": {"selectores_encontrados": [], "probados": ["selector1", "selector2", "google", "default", "k1"]},
        "mx": ["clinicadentalbrisa-example.mail.protection.outlook.com"],
        "tls": {"host": f"www.{DOM}", "protocolo": "TLSv1.3", "emisor": "R11", "caduca": "2026-12-19T23:59:59Z", "dias_restantes": 17},
        "internetdb": {"ip": "203.0.113.47", "ports": [443, 3389], "vulns": [], "hostnames": [f"remoto.{DOM}"], "nota": "RDP del software dental"},
    })
    # Google Workspace (para probar los parsers; otra empresa sintética)
    ws = "consultoriobahia.example"
    escribir("workspace/users.json", {"kind": "admin#directory#users", "users": [
        {"kind": "admin#directory#user", "primaryEmail": f"{n}@{ws}", "name": {"fullName": f}, "isAdmin": a, "isDelegatedAdmin": False,
         "isEnrolledIn2Sv": e, "isEnforcedIn2Sv": False, "suspended": s, "archived": False}
        for n, f, a, e, s in [("marta", "Marta Bahía", True, True, False), ("luis", "Luis Bahía", False, False, False),
                              ("admin2", "Admin Dos", True, False, False), ("baja", "Ex Empleado", False, False, True)]]})
    escribir("workspace/autoForwarding.json", {f"luis@{ws}": {"enabled": True, "emailAddress": "luis.casa@gmail.example", "disposition": "leaveInInbox"},
                                               f"marta@{ws}": {"enabled": False}})
    print("demo generada en", DEMO)


if __name__ == "__main__":
    main()
