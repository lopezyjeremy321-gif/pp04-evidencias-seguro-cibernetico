# Paquete de evidencias para el seguro cibernético (PP04) · Microsoft 365 / Google Workspace en solo lectura

Comprobaciones de **solo lectura** de Microsoft 365 o Google Workspace (MFA, administradores, acceso condicional, reglas de reenvío, auditoría) y del dominio (SPF, DKIM, DMARC, TLS y puertos expuestos según datos públicos), un **registro de pruebas de restauración** y una **plantilla de plan de respuesta a incidentes**. Todo se relaciona con las preguntas típicas de los cuestionarios de seguro cibernético: **pregunta → estado real → evidencia → brecha y arreglo**, en un PDF en español e inglés.

Página del caso: https://pp04-evidencias-seguro-cibernetico.vercel.app/es/ · Inglés: https://pp04-evidencias-seguro-cibernetico.vercel.app/ · [English README](README.en.md)

> **Es una demo.** «Clínica Dental Brisa (demo)» es inventada: sus 18 usuarios y su dominio son sintéticos. **No es asesoría de seguros ni garantiza cobertura.**

**Para quién:** el gerente de una clínica dental de Florida que debe renovar su póliza y recibió un cuestionario de 40 preguntas. Se vende como segundo paso o en marca blanca a través de su MSP o corredor, nunca en frío.

![Página del caso](docs/capturas/pagina-claro.png)

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Usuarios sin MFA detectados | **4**: recepcion, jose.ortiz, mateo.gil, it.externo (admin global) |
| Reglas de reenvío a buzones externos | **2**: facturacion → cobros.brisa@outlook.example; recepcion → recepcion.brisa@gmail.example |
| Cuentas deshabilitadas e invitados ignorados | sí |
| Acceso condicional | MFA para todos en **modo informe** (no aplicado); bloqueo de autenticación heredada desactivado |
| Preguntas de aseguradora con su evidencia | **32** (12 comprobadas de forma automática): 5 cumple, 11 parcial, 16 no cumple |
| Criterios de aceptación | **5 / 5** |
| Comprobación externa real (jeiperdservices.com) | SPF ok, DKIM ok, DMARC ok (p=quarantine), TLS ok, sin puertos de riesgo |
| Página: axe (WCAG 2.2 AA) en EN y ES, claro y oscuro | **0 violaciones** · el filtro del visor funciona con teclado |
| Pruebas | 13 (parsers de Graph, Exchange y Workspace; conector solo GET; restauraciones; contraste) |

Paquetes de ejemplo: [español (PDF)](site/informes/paquete_es.pdf) · [inglés (PDF)](site/informes/paquete_en.pdf) · [plantilla de plan de incidentes](plantillas/PLAN-RESPUESTA-INCIDENTES.md)

## Cómo funciona
1. El administrador del cliente aprueba una aplicación de **solo lectura** de Microsoft Graph (o un token de Google Admin SDK). Exchange se exporta con `scripts/exportar_exchange.ps1` (solo `Get-*`).
2. `evidencia/m365.py` y `evidencia/workspace.py` leen MFA, administradores, acceso condicional, reenvíos y auditoría.
3. `evidencia/externo.py`: SPF, DKIM, DMARC, TLS y datos públicos de Shodan InternetDB (no se escanea nada).
4. `evidencia/restauracion.py` registra la prueba de restauración; lo que no se puede leer se declara con adjunto (`declaraciones.yaml`).
5. `evidencia/evaluar.py` relaciona las 32 preguntas con la evidencia y `evidencia/informe.py` genera el PDF.

Comandos y reglas: [AGENTS.md](AGENTS.md) · Decisiones: [DECISIONES.md](DECISIONES.md) · Pendientes: [PENDIENTES.md](PENDIENTES.md)

## Lo que todavía no está resuelto
- No hay inquilino de prueba: los conectores en vivo están escritos y probados con pruebas unitarias, pero no se han ejecutado contra Microsoft 365 real.
- El EDR, las copias y la formación se declaran; todavía no se leen de Defender.

## Licencia
Código MIT. Fuentes Newsreader y Public Sans bajo SIL Open Font License.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
