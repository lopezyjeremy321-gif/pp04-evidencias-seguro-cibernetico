# Exportación de SOLO LECTURA de Exchange Online para el paquete de evidencias.
# Solo usa cmdlets Get-*. Requiere el módulo ExchangeOnlineManagement y una cuenta con el rol "View-Only Organization Management".
# Uso:  .\scripts\exportar_exchange.ps1 -Destino .\clientes\<cliente>\exchange
param([Parameter(Mandatory = $true)][string]$Destino)
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $Destino | Out-Null
Connect-ExchangeOnline -ShowBanner:$false
Get-AdminAuditLogConfig | Select-Object Name, AdminAuditLogEnabled, UnifiedAuditLogIngestionEnabled, AdminAuditLogAgeLimit, LogLevel |
    ConvertTo-Json -Depth 4 | Out-File -Encoding utf8 (Join-Path $Destino "AdminAuditLogConfig.json")
@(Get-HostedOutboundSpamFilterPolicy | Select-Object Name, Identity, IsDefault, AutoForwardingMode, RecipientLimitExternalPerHour, ActionWhenThresholdReached) |
    ConvertTo-Json -Depth 4 | Out-File -Encoding utf8 (Join-Path $Destino "HostedOutboundSpamFilterPolicy.json")
@(Get-RemoteDomain | Select-Object Identity, DomainName, AutoForwardEnabled, AutoReplyEnabled) |
    ConvertTo-Json -Depth 4 | Out-File -Encoding utf8 (Join-Path $Destino "RemoteDomain.json")
Disconnect-ExchangeOnline -Confirm:$false
Write-Output "Exportado en $Destino"
