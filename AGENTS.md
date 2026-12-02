# AGENTS.md · PP04 Paquete de evidencias para el seguro cibernético (Microsoft 365 / Google Workspace, solo lectura)

## Comandos (siempre con `.venv/Scripts/python.exe`)
| Qué | Comando |
|---|---|
| Inquilino sintético de la demo | `python scripts/generar_demo.py` → `demo/` (formato real de Graph v1.0 y Exchange Online) |
| Exportar un cliente (Graph) | `python -c "from evidencia import conectores as C; from pathlib import Path; C.desde_entorno(Path('clientes/<cliente>'))"` con GRAPH_TENANT, GRAPH_CLIENT_ID y GRAPH_CLIENT_SECRET en `.env` |
| Exportar Exchange | `scripts/exportar_exchange.ps1 -Destino clientes/<cliente>/exchange` (solo cmdlets Get-*) |
| Registrar una prueba de restauración | `python -m evidencia.restauracion clientes/<cliente> --que … --inicio … --fin … --verificado … --comprobacion …` |
| Medición y paquete de la demo | `python scripts/medir.py` → `verificacion/resultados.json`, `verificacion/paquete/paquete_{es,en}.pdf` |
| Página del caso | `python scripts/video_demo.py`, `python scripts/build_site.py`, `python scripts/verify_site.py` |
| Pruebas | `python -m pytest -q tests` |
| Desplegar | `git push` a `main` (Vercel `pp04-evidencias-seguro-cibernetico`, Root Directory `site`) |

## Reglas
- **Solo lectura, siempre.** `conectores.Lector` solo tiene GET; una prueba lo vigila. Permisos de Graph: User.Read.All, AuditLog.Read.All, Policy.Read.All, RoleManagement.Read.Directory, MailboxSettings.Read. Nada que escriba.
- Consentimiento de administrador por escrito antes de conectar con un cliente. Credenciales en `.env`; exportaciones en `clientes/` (fuera de git, borradas a los 30 días).
- No es asesoría de seguros ni garantiza cobertura; no opinar sobre pólizas. Nunca "certificado" ni "garantizado". No usar la cifra "82 % de reclamaciones sin MFA".
- Venta de segundo paso (clientes de N1/N2) o en marca blanca por MSP o corredor; nunca en frío.
- Las comprobaciones externas usan DNS públicos (1.1.1.1, 8.8.8.8) y ocultan los correos de DMARC.
