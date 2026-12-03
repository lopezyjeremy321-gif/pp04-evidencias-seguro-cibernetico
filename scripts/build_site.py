"""Genera site/: caso en inglés (/) y español (/es/) con el visor del cuestionario de la demo, los paquetes PDF y la
plantilla del plan de incidentes. Cifras de verificacion/resultados.json. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://pp04-evidencias-seguro-cibernetico.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp04-evidencias-seguro-cibernetico"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape

T = {
    "en": {
        "path": "/", "other": "/es/", "other_label": "Español",
        "title": "Cyber insurance readiness evidence pack (Microsoft 365 / Google Workspace, read-only) · PP04",
        "desc": "Answer your cyber insurance questionnaire with evidence: read-only checks of MFA, admins, mail forwarding and audit logs in Microsoft 365 or Google Workspace, external domain checks, a restore-test record and an incident response plan, in English and Spanish.",
        "skip": "Skip to content", "tag": "PP04 · Insurance evidence", "chip": "Read-only · Microsoft 365 · Google Workspace",
        "h1": "Your cyber insurance renewal asks 40 questions. Answer them with evidence.",
        "hero": "For 5–50-person businesses, their IT providers and insurance brokers: read-only checks of Microsoft 365 or Google Workspace and of your domain, mapped to the questions insurers ask, with the gap and the fix for each one. In English and Spanish.",
        "cta": "Ask about an evidence pack",
        "why_h": "Why it matters",
        "why": ["Insurers now ask for MFA, EDR, restorable backups and an incident plan, and more of them verify instead of trusting a checkbox.",
                "A verified case: the insurer of the City of Hamilton (Canada) denied about CA$5 million in claims after the February 2024 ransomware attack because incomplete MFA was the root cause; the city carried the full recovery cost, about CA$18.3 million (CBC, Global News).",
                "A wrong answer on the questionnaire can cost more than the gap itself."],
        "res_h": "Demo: “Clínica Dental Brisa (demo)”",
        "res_p": "A synthetic Microsoft 365 tenant for an invented Florida dental clinic with 18 users, exported in the real Graph and Exchange Online formats. Seeded on purpose: users without MFA, an admin without MFA, forwarding to personal mailboxes, MFA for all only in report mode, RDP open to the internet. Figures from verificacion/resultados.json.",
        "stats": ["users without MFA found (1 is a global admin)", "rules forwarding mail to external mailboxes", "insurer questions mapped to evidence", "acceptance criteria met"],
        "tbl": "Questionnaire → actual state → evidence → fix", "th": ["No.", "Question", "Status", "Evidence", "Fix"],
        "est": {"cumple": "Meets", "parcial": "Partial", "no_cumple": "Does not meet", "sin_evidencia": "No evidence"},
        "todas": "All", "filtro": "Showing {n} questions", "auto": "checked automatically", "manual": "client's statement",
        "dl_h": "Downloads", "dl": [("informes/paquete_en.pdf", "Evidence pack, English (PDF)"), ("informes/paquete_es.pdf", "Evidence pack, Spanish (PDF)"),
                                    ("plantillas/PLAN-RESPUESTA-INCIDENTES.md", "Incident response plan template EN/ES"), ("media/demo.mp4", "70-second video (text on screen)")],
        "real_h": "Also tested on a real domain",
        "real_p": "The external checks (SPF, DKIM, DMARC, TLS and public port data) ran against jeiperdservices.com, Jeremy's own domain: SPF {spf}, DKIM {dkim}, DMARC {dmarc} (p={pol}), TLS {tls}, risky ports open: {puertos}.",
        "how_h": "How it works",
        "steps": ["The client's admin approves a read-only app (Microsoft Graph) or token (Google Admin SDK). Exchange settings are exported with Get-* cmdlets only.",
                  "The parsers read who has MFA, who is an admin, conditional access (and whether it is enforced or only reporting), forwarding rules and audit logging.",
                  "Passive external checks of the domain: SPF, DKIM, DMARC, TLS and public data on exposed ports (nothing is scanned).",
                  "The client records a restore test and answers what can't be read automatically (EDR, backups, training, payments), each with an attachment.",
                  "Each insurer question gets a status, the evidence and the fix, in a PDF in English and Spanish, plus an incident response plan template."],
        "who_h": "Who it is for", "who": "The manager of a Florida dental clinic who has to renew the policy and just received a 40-question questionnaire. Best sold as a second step or through the clinic's IT provider or broker, never cold: it needs admin consent.",
        "price_h": "Price", "price": "Evidence pack for up to 50 users: from US$600, including the restore-test guide and the incident plan template filled in with you. MSPs: white-label rate per tenant.",
        "note_h": "What this is not",
        "notes": ["Not insurance advice and no guarantee of coverage. It documents the technical state on a date; what to answer is the client's decision with their broker.",
                  "Read-only. No permission that writes, ever. Credentials live in .env, never in the repository; client data stays out of git.",
                  "The clinic, its users and its domain are invented; no real tenant was used. The live connectors are written and unit-tested but have not run against a real tenant yet."],
        "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "book": "Book 15 minutes",
    },
    "es": {
        "path": "/es/", "other": "/", "other_label": "English",
        "title": "Paquete de evidencias para el seguro cibernético (Microsoft 365 / Google Workspace, solo lectura) · PP04",
        "desc": "Responda el cuestionario del seguro cibernético con evidencia: comprobaciones de solo lectura de MFA, administradores, reenvíos y auditoría en Microsoft 365 o Google Workspace, revisión externa del dominio, registro de prueba de restauración y plan de respuesta a incidentes, en español e inglés.",
        "skip": "Saltar al contenido", "tag": "PP04 · Evidencias para el seguro", "chip": "Solo lectura · Microsoft 365 · Google Workspace",
        "h1": "La renovación de su seguro cibernético trae 40 preguntas. Respóndalas con evidencia.",
        "hero": "Para empresas de 5 a 50 personas, sus proveedores de informática y sus corredores de seguros: comprobaciones de solo lectura de Microsoft 365 o Google Workspace y del dominio, relacionadas con las preguntas que hacen las aseguradoras, con la brecha y el arreglo de cada una. En español e inglés.",
        "cta": "Pregunte por un paquete de evidencias",
        "why_h": "Por qué importa",
        "why": ["Las aseguradoras ya piden MFA, EDR, copias restaurables y plan de incidentes, y cada vez más lo verifican en lugar de fiarse de una casilla.",
                "Un caso verificado: la aseguradora de la ciudad de Hamilton (Canadá) negó unos 5 millones de dólares canadienses en reclamaciones tras el ransomware de febrero de 2024, porque la causa raíz fue un MFA incompleto; la ciudad asumió todo el costo de recuperación, unos 18,3 millones (CBC, Global News).",
                "Una respuesta equivocada en el cuestionario puede costar más que la propia brecha."],
        "res_h": "Demo: «Clínica Dental Brisa (demo)»",
        "res_p": "Un inquilino de Microsoft 365 sintético de una clínica dental inventada en Florida, con 18 usuarios, exportado en los formatos reales de Graph y Exchange Online. Sembrado a propósito: usuarios sin MFA, un administrador sin MFA, reenvíos a buzones personales, MFA para todos solo en modo informe y RDP abierto a Internet. Cifras de verificacion/resultados.json.",
        "stats": ["usuarios sin MFA detectados (1 es administrador global)", "reglas que reenvían correo a buzones externos", "preguntas de aseguradora con su evidencia", "criterios de aceptación cumplidos"],
        "tbl": "Cuestionario → estado real → evidencia → arreglo", "th": ["N.º", "Pregunta", "Estado", "Evidencia", "Arreglo"],
        "est": {"cumple": "Cumple", "parcial": "Parcial", "no_cumple": "No cumple", "sin_evidencia": "Sin evidencia"},
        "todas": "Todas", "filtro": "Mostrando {n} preguntas", "auto": "comprobado de forma automática", "manual": "declaración del cliente",
        "dl_h": "Descargas", "dl": [("informes/paquete_es.pdf", "Paquete de evidencias en español (PDF)"), ("informes/paquete_en.pdf", "Paquete de evidencias en inglés (PDF)"),
                                    ("plantillas/PLAN-RESPUESTA-INCIDENTES.md", "Plantilla de plan de respuesta a incidentes ES/EN"), ("media/demo.mp4", "Video de 70 segundos (con texto en pantalla)")],
        "real_h": "También probado con un dominio real",
        "real_p": "Las comprobaciones externas (SPF, DKIM, DMARC, TLS y datos públicos de puertos) se ejecutaron sobre jeiperdservices.com, el dominio de Jeremy: SPF {spf}, DKIM {dkim}, DMARC {dmarc} (p={pol}), TLS {tls}, puertos de riesgo abiertos: {puertos}.",
        "how_h": "Cómo funciona",
        "steps": ["El administrador del cliente aprueba una aplicación de solo lectura (Microsoft Graph) o un token (Google Admin SDK). La configuración de Exchange se exporta solo con cmdlets Get-*.",
                  "Los parsers leen quién tiene MFA, quién es administrador, el acceso condicional (y si se aplica o solo informa), las reglas de reenvío y la auditoría.",
                  "Comprobaciones externas pasivas del dominio: SPF, DKIM, DMARC, TLS y datos públicos de puertos expuestos (no se escanea nada).",
                  "El cliente registra una prueba de restauración y responde lo que no se puede leer de forma automática (EDR, copias, formación, pagos), cada cosa con su adjunto.",
                  "Cada pregunta de la aseguradora recibe su estado, la evidencia y el arreglo, en un PDF en español e inglés, más una plantilla de plan de respuesta a incidentes."],
        "who_h": "Para quién es", "who": "El gerente de una clínica dental de Florida que debe renovar su póliza y acaba de recibir un cuestionario de 40 preguntas. Se vende como segundo paso, o a través de su proveedor de informática o su corredor, nunca en frío: necesita el consentimiento del administrador.",
        "price_h": "Precio", "price": "Paquete de evidencias hasta 50 usuarios: desde US$600, con la guía de la prueba de restauración y la plantilla del plan de incidentes rellenada con usted. MSP: tarifa de marca blanca por inquilino.",
        "note_h": "Lo que esto no es",
        "notes": ["No es asesoría de seguros ni garantiza cobertura. Documenta el estado técnico en una fecha; qué responder lo decide el cliente con su corredor.",
                  "Solo lectura. Nunca un permiso que escriba. Las credenciales van en .env, nunca en el repositorio; los datos de clientes no entran en git.",
                  "La clínica, sus usuarios y su dominio son inventados; no se usó ningún inquilino real. Los conectores en vivo están escritos y probados con pruebas unitarias, pero todavía no se han ejecutado contra un inquilino real."],
        "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "book": "Agenda 15 minutos",
    },
}


def page(lang: str, res: dict, filas: list[dict]) -> str:
    t = T[lang]
    d, c = res["demo"], res["criterios"]
    stats = [str(len(d["sin_mfa"])), str(len(d["reenvios_externos"])), str(res["cuestionario"]["preguntas"]), f"{sum(c.values())} / {len(c)}"]
    st = "".join(f'<div class="stat"><b>{a}</b><span>{E(b)}</span></div>' for a, b in zip(stats, t["stats"]))
    tot = res["cuestionario"]["total"]
    botones = [f'<button type="button" data-filtro="todas" aria-pressed="true">{t["todas"]} ({res["cuestionario"]["preguntas"]})</button>'] + \
              [f'<button type="button" data-filtro="{k}" aria-pressed="false">{t["est"][k]} ({tot[k]})</button>' for k in ("no_cumple", "parcial", "cumple") if tot[k]]
    filas_html = "".join(
        f'<tr data-estado="{f["estado"]}"><td>{f["id"]}</td><td>{E(f["pregunta"][lang])}</td><td><span class="est {f["estado"]}">{t["est"][f["estado"]]}</span></td>'
        f'<td>{E(f["detalle"][lang])}<span class="fuente">{t["auto"] if f["tipo"] == "auto" else t["manual"]}</span></td>'
        f'<td>{E(f["arreglo"][lang]) if f["arreglo"] else "—"}</td></tr>' for f in filas)
    r = res["externo_real"]
    real = t["real_p"].format(spf=r["resumen"]["spf"], dkim=r["resumen"]["dkim"], dmarc=r["resumen"]["dmarc"], pol=r["dmarc"]["politica"], tls=r["resumen"]["tls"],
                              puertos=", ".join(map(str, r["resumen"]["puertos_riesgo"])) or ("none" if lang == "en" else "ninguno"))
    dl = "".join(f'<li><a href="/{u}">{E(l)}</a></li>' for u, l in t["dl"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": "US",
          "availableLanguage": ["en", "es"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}, "url": URL + t["path"]}
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}">
<link rel="canonical" href="{URL}{t["path"]}"><link rel="alternate" hreflang="en" href="{URL}/"><link rel="alternate" hreflang="es" href="{URL}/es/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{t["path"]}">
<meta name="theme-color" content="#14213d"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/Newsreader-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag"><span class="sello" aria-hidden="true"></span>{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["other_label"]}</a></div>
<div class="hero"><span class="chip">{t["chip"]}</span><h1>{t["h1"]}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="mailto:{MAIL}?subject={"Insurance%20evidence%20pack" if lang == "en" else "Paquete%20de%20evidencias"}">{t["cta"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-why"><h2 id="h-why">{t["why_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["why"])}</ul></section>
<section aria-labelledby="h-res"><h2 id="h-res">{t["res_h"]}</h2><p class="lead">{E(t["res_p"])}</p><div class="stats">{st}</div>
<div class="filtros" hidden>{"".join(botones)}</div><p id="filtro-estado" role="status" data-plantilla="{t["filtro"]}"></p>
<div class="scroll"><table id="tabla-cuestionario"><caption>{t["tbl"]}</caption><thead><tr>{"".join(f'<th scope="col">{x}</th>' for x in t["th"])}</tr></thead><tbody>{filas_html}</tbody></table></div>
<h3 class="h-sub">{t["dl_h"]}</h3><ul class="descargas">{dl}</ul>
<h3 class="h-sub">{t["real_h"]}</h3><p>{E(real)}</p></section>
<section aria-labelledby="h-how"><h2 id="h-how">{t["how_h"]}</h2><ol class="steps">{"".join(f"<li>{E(x)}</li>" for x in t["steps"])}</ol>
<h3 class="h-sub">{t["who_h"]}</h3><p>{E(t["who"])}</p></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><p>{E(t["price"])}</p><p><a class="cta" href="{CAL}">{t["book"]}</a></p></section>
<section aria-labelledby="h-note"><h2 id="h-note">{t["note_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["notes"])}</ul><p><a href="{REPO}">GitHub</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a></p></footer><script src="/visor.js" defer></script></body></html>
"""


def main():
    res = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    filas = json.loads((ROOT / "verificacion" / "paquete" / "evaluacion.json").read_text(encoding="utf-8"))
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "es").mkdir(parents=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "visor.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    (SITE / "informes").mkdir()
    for l in ("es", "en"):
        shutil.copy(ROOT / "verificacion" / "paquete" / f"paquete_{l}.pdf", SITE / "informes" / f"paquete_{l}.pdf")
    (SITE / "plantillas").mkdir()
    shutil.copy(ROOT / "plantillas" / "PLAN-RESPUESTA-INCIDENTES.md", SITE / "plantillas" / "PLAN-RESPUESTA-INCIDENTES.md")
    (SITE / "media").mkdir()
    if (ROOT / "web" / "demo.mp4").exists():
        shutil.copy(ROOT / "web" / "demo.mp4", SITE / "media" / "demo.mp4")
    (SITE / "index.html").write_text(page("en", res, filas), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(page("es", res, filas), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/", "/es/")) + "</urlset>\n", encoding="utf-8")
    (SITE / "llms.txt").write_text(f"""# PP04 · Cyber insurance readiness evidence pack (read-only Microsoft 365 / Google Workspace)
> {T["en"]["desc"]}

- Demo: synthetic tenant "Clínica Dental Brisa (demo)", 18 users: {len(res["demo"]["sin_mfa"])} without MFA (1 global admin), {len(res["demo"]["reenvios_externos"])} external forwarding rules, {res["cuestionario"]["preguntas"]} insurer questions mapped.
- Not insurance advice; no guarantee of coverage. Read-only.
- Contact: {MAIL} · Code: {REPO}
""", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
