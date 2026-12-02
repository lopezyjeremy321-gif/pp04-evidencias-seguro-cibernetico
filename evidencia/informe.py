"""«Insurance Readiness Evidence Pack» en español e inglés (HTML autónomo → PDF con Playwright)."""
from __future__ import annotations

import html
from pathlib import Path

from . import evaluar as V
from . import externo as X
from . import m365
from .restauracion import minutos

E = html.escape
PRIORIDAD = ["Q03", "Q19", "Q02", "Q04", "Q21", "Q09", "Q10", "Q23", "Q29", "Q05", "Q28", "Q16"]
T = {
    "es": {"titulo": "Paquete de evidencias para el seguro cibernético", "sub": "Insurance Readiness Evidence Pack",
           "aviso": "No es asesoría de seguros ni garantiza cobertura. Documenta el estado técnico en una fecha, con evidencia de solo lectura, para responder el cuestionario de la aseguradora con datos.",
           "demo": "DEMO con datos sintéticos: la empresa, los usuarios y el dominio son inventados.",
           "prep": "Preparado por", "fecha": "Fecha", "res": "Resumen", "prio": "Lo primero que hay que arreglar", "cuest": "Cuestionario → estado real → evidencia",
           "th": ["N.º", "Pregunta", "Estado", "Lo que muestra la evidencia", "Arreglo"], "est": {"cumple": "Cumple", "parcial": "Parcial", "no_cumple": "No cumple", "sin_evidencia": "Sin evidencia"},
           "temas": {"mfa": "MFA", "cuentas": "Cuentas", "correo": "Correo", "equipos": "Equipos", "red": "Red", "copias": "Copias", "personas": "Personas", "incidentes": "Incidentes", "datos": "Datos"},
           "anexo": "Anexos", "a1": "Usuarios sin MFA", "a2": "Reglas de reenvío externo", "a3": "Comprobaciones externas del dominio", "a4": "Última prueba de restauración", "a5": "Fuentes de datos (solo lectura)",
           "auto": "automática", "manual": "declaración", "fuente": "Fuente", "adj": "Adjunto",
           "cols_mfa": ["Usuario", "Cargo", "Admin"], "cols_fw": ["Buzón", "Regla", "Acción", "Destino"], "si": "sí", "no": "no",
           "n": "{c} cumple · {p} parcial · {n} no cumple · {s} sin evidencia, de {t} preguntas ({a} comprobadas de forma automática)"},
    "en": {"titulo": "Insurance Readiness Evidence Pack", "sub": "Paquete de evidencias para el seguro cibernético",
           "aviso": "Not insurance advice and does not guarantee coverage. It documents the technical state on a given date, with read-only evidence, so the insurer's questionnaire can be answered with data.",
           "demo": "DEMO with synthetic data: the company, users and domain are invented.",
           "prep": "Prepared by", "fecha": "Date", "res": "Summary", "prio": "Fix these first", "cuest": "Questionnaire → actual state → evidence",
           "th": ["No.", "Question", "Status", "What the evidence shows", "Fix"], "est": {"cumple": "Meets", "parcial": "Partial", "no_cumple": "Does not meet", "sin_evidencia": "No evidence"},
           "temas": {"mfa": "MFA", "cuentas": "Accounts", "correo": "Email", "equipos": "Devices", "red": "Network", "copias": "Backups", "personas": "People", "incidentes": "Incidents", "datos": "Data"},
           "anexo": "Annexes", "a1": "Users without MFA", "a2": "External forwarding rules", "a3": "External domain checks", "a4": "Latest restore test", "a5": "Data sources (read-only)",
           "auto": "automatic", "manual": "declared", "fuente": "Source", "adj": "Attachment",
           "cols_mfa": ["User", "Role", "Admin"], "cols_fw": ["Mailbox", "Rule", "Action", "Destination"], "si": "yes", "no": "no",
           "n": "{c} meet · {p} partial · {n} do not meet · {s} no evidence, out of {t} questions ({a} checked automatically)"},
}
CSS = """@page{size:A4;margin:14mm}body{font:10pt/1.45 "Public Sans",Segoe UI,Arial,sans-serif;color:#14213d;margin:0}
h1{font:700 22pt/1.1 Newsreader,Georgia,serif;margin:0}h2{font:700 14pt Newsreader,Georgia,serif;margin:20px 0 8px;border-bottom:2px solid #14213d;break-after:avoid}
h3{font:700 11pt "Public Sans",sans-serif;margin:14px 0 6px}.sub{color:#4a5568;margin:2px 0 10px}.aviso{border-left:4px solid #b45309;background:#fff7ed;padding:8px 10px}
.demo{border-left:4px solid #6d28d9;background:#f5f3ff;padding:6px 10px;font-weight:700}
table{border-collapse:collapse;width:100%;font-size:8.6pt}th,td{border:1px solid #cbd5e1;padding:4px 6px;text-align:left;vertical-align:top}th{background:#eef2f7}
tr{break-inside:avoid}.e{font-weight:700;white-space:nowrap}.cumple{color:#166534}.parcial{color:#92400e}.no_cumple{color:#991b1b}.sin_evidencia{color:#475569}
.barras{display:grid;grid-template-columns:7em 1fr;gap:4px 8px;align-items:center}.barra{display:flex;height:12px;border-radius:3px;overflow:hidden;background:#eef2f7}
.barra span{display:block}.b-cumple{background:#16a34a}.b-parcial{background:#f59e0b}.b-no_cumple{background:#dc2626}.b-sin_evidencia{background:#94a3b8}
ol li{margin-bottom:4px}.peq{font-size:8.5pt;color:#4a5568}"""


def _barras(res: dict, t: dict) -> str:
    filas = []
    for tema, c in res["por_tema"].items():
        tot = sum(c.values())
        seg = "".join(f'<span class="b-{e}" style="width:{c[e] / tot * 100:.1f}%"></span>' for e in ("cumple", "parcial", "no_cumple", "sin_evidencia") if c[e])
        filas.append(f'<span>{t["temas"][tema]}</span><div class="barra" role="img" aria-label="{E(str(c))}">{seg}</div>')
    return f'<div class="barras">{"".join(filas)}</div>'


def html_pack(empresa: str, d: Path, ext: dict, dec: dict, rest: list, filas: list, lang: str, fecha: str, demo: bool = True) -> str:
    t = T[lang]
    res = V.resumen(filas)
    tot = res["total"]
    prio = [f for k in PRIORIDAD for f in filas if f["id"] == k and f["estado"] != "cumple"][:6]
    def evid(f):
        ev = f["evidencia"]
        fuente = ev if isinstance(ev, str) else (ev or {}).get("archivo") or ((ev or {}).get("adjunto") and f'{t["adj"]}: {ev["adjunto"]}') or ""
        return f'{E(f["detalle"][lang])}<br><span class="peq">{t["auto"] if f["tipo"] == "auto" else t["manual"]}{" · " + E(str(fuente)) if fuente else ""}</span>'
    tabla = "".join(f'<tr><td>{f["id"]}</td><td>{E(f["pregunta"][lang])}</td><td class="e {f["estado"]}">{t["est"][f["estado"]]}</td>'
                    f'<td>{evid(f)}</td><td>{E(f["arreglo"][lang]) if f["arreglo"] else "—"}</td></tr>' for f in filas)
    sin = m365.sin_mfa(d)
    fw = m365.reenvios_externos(d)
    a1 = "".join(f'<tr><td>{E(x["upn"])}</td><td>{E(x["cargo"] or "")}</td><td>{t["si"] + " (" + ", ".join(x["roles"]) + ")" if x["admin"] else t["no"]}</td></tr>' for x in sin)
    a2 = "".join(f'<tr><td>{E(x["buzon"])}</td><td>{E(x["regla"])}</td><td>{E(x["accion"])}</td><td>{E(x["destino"])}</td></tr>' for x in fw)
    rx = X.resumen(ext)
    a3 = (f'<p>{E(ext["dominio"])} · SPF: <code>{E(str((ext.get("spf") or {}).get("registro")))}</code> · DMARC: <code>{E(str((ext.get("dmarc") or {}).get("registro")))}</code> · '
          f'DKIM: {E(", ".join((ext.get("dkim") or {}).get("selectores_encontrados") or []) or "—")} · TLS: {E(str((ext.get("tls") or {}).get("protocolo")))}, '
          f'{(ext.get("tls") or {}).get("dias_restantes")} d · Puertos/ports: {E(str((ext.get("internetdb") or {}).get("ports")))}'
          f'{" · " + E(str(rx["puertos_riesgo"])) if rx["puertos_riesgo"] else ""}</p><p class="peq">{E(ext.get("fuente", ""))}</p>')
    r = max(rest, key=lambda x: x["fecha"]) if rest else None
    a4 = (f'<p>{E(r["fecha"])} · {E(r["que"] if lang == "es" else r.get("que_en", r["que"]))} · {E(r.get("donde") or "")} · '
          f'{minutos(r)} min · {E(r["verificado_por"])} · {E(r["comprobacion"] if lang == "es" else r.get("comprobacion_en", r["comprobacion"]))}</p>') if r else "<p>—</p>"
    todas = sorted(str(p.relative_to(d)).replace("\\", "/") for p in d.rglob("*.json") if not str(p.relative_to(d)).startswith("workspace"))
    reglas = [f for f in todas if f.startswith("graph/messageRules/")]
    fuentes = [f for f in todas if f not in reglas] + ([f"graph/messageRules/ ({len(reglas)} buzones)"] if reglas else [])
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t['titulo']} · {E(empresa)}</title><style>{CSS}</style></head><body>
<h1>{t['titulo']}</h1><p class="sub">{t['sub']} · <b>{E(empresa)}</b> · {t['fecha']}: {E(fecha)} · {t['prep']}: Jeremy López, Jeiperd Solutions</p>
{f'<p class="demo">{t["demo"]}</p>' if demo else ''}<p class="aviso">{t['aviso']}</p>
<h2>{t['res']}</h2><p>{t['n'].format(c=tot['cumple'], p=tot['parcial'], n=tot['no_cumple'], s=tot['sin_evidencia'], t=res['preguntas'], a=res['automaticas'])}</p>
{_barras(res, t)}
<h3>{t['prio']}</h3><ol>{''.join(f'<li><b>{E(f["pregunta"][lang])}</b> {E(f["detalle"][lang])} → {E(f["arreglo"][lang])}</li>' for f in prio)}</ol>
<h2>{t['cuest']}</h2><table><thead><tr>{''.join(f'<th scope="col">{x}</th>' for x in t['th'])}</tr></thead><tbody>{tabla}</tbody></table>
<h2>{t['anexo']}</h2>
<h3>{t['a1']}</h3><table><thead><tr>{''.join(f'<th>{x}</th>' for x in t['cols_mfa'])}</tr></thead><tbody>{a1}</tbody></table>
<h3>{t['a2']}</h3><table><thead><tr>{''.join(f'<th>{x}</th>' for x in t['cols_fw'])}</tr></thead><tbody>{a2}</tbody></table>
<h3>{t['a3']}</h3>{a3}<h3>{t['a4']}</h3>{a4}
<h3>{t['a5']}</h3><p class="peq">{E(', '.join(fuentes))} · declaraciones.yaml ({E(str(dec.get('quien')))}, {E(str(dec.get('fecha')))})</p>
</body></html>"""


def pdf(html_text: str, destino: Path):
    from playwright.sync_api import sync_playwright
    destino.parent.mkdir(parents=True, exist_ok=True)
    tmp = destino.with_suffix(".html")
    tmp.write_text(html_text, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(tmp.resolve().as_uri())
        pg.pdf(path=str(destino), format="A4", print_background=True)
        b.close()
