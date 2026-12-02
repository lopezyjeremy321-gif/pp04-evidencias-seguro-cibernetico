# Cyber insurance readiness evidence pack (PP04) · read-only Microsoft 365 / Google Workspace

**Read-only** checks of Microsoft 365 or Google Workspace (MFA, admins, conditional access, forwarding rules, audit logging) and of the domain (SPF, DKIM, DMARC, TLS, public exposed-port data), a **restore-test record** and an **incident response plan template**, mapped to typical cyber insurance questions: **question → actual state → evidence → gap and fix**, in an English and Spanish PDF.

Case page: https://pp04-evidencias-seguro-cibernetico.vercel.app/ · Spanish: https://pp04-evidencias-seguro-cibernetico.vercel.app/es/ · [README en español](README.md)

> **Demo.** “Clínica Dental Brisa (demo)” is invented; its 18 users and domain are synthetic. **Not insurance advice; no guarantee of coverage.**

**Who it is for:** the manager of a Florida dental clinic renewing the policy with a 40-question questionnaire, reached through their MSP or broker.

## Measured results (`verificacion/resultados.json`)
| Measurement | Result |
|---|---|
| Users without MFA found | **4** (1 global admin) |
| Rules forwarding to external mailboxes | **2** |
| Insurer questions mapped to evidence | **32** (12 automatic): 5 meet, 11 partial, 16 do not meet |
| Acceptance criteria | **5 / 5** |
| Real external check (jeiperdservices.com) | SPF ok, DKIM ok, DMARC ok, TLS ok |
| Case page: axe | **0 violations** |
| Tests | 13 |

Commands: [AGENTS.md](AGENTS.md) · Decisions: [DECISIONES.md](DECISIONES.md) · Pending: [PENDIENTES.md](PENDIENTES.md). MIT code.
