"""Genera el paquete de la demo (PDF ES/EN) y verificacion/resultados.json con los criterios de aceptación.
También ejecuta las comprobaciones externas REALES sobre un dominio propio de Jeremy (jeiperdservices.com) para validar
el módulo con datos de verdad (correos de DMARC ocultos)."""
from __future__ import annotations

import json
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from evidencia import evaluar as V  # noqa: E402
from evidencia import externo as X  # noqa: E402
from evidencia import informe as I  # noqa: E402
from evidencia import m365  # noqa: E402

DEMO = ROOT / "demo"
HOY = date(2026, 12, 2)
DOMINIO_PROPIO = "jeiperdservices.com"


def main():
    t0 = time.time()
    ext, dec, res = V.cargar_demo(DEMO)
    filas = V.evaluar(DEMO, ext, dec, res, HOY)
    seg_eval = round(time.time() - t0, 2)
    salida = ROOT / "verificacion" / "paquete"
    for l in ("es", "en"):
        I.pdf(I.html_pack("Clínica Dental Brisa (demo)", DEMO, ext, dec, res, filas, l, HOY.isoformat()), salida / f"paquete_{l}.pdf")
    (salida / "evaluacion.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    sin = m365.sin_mfa(DEMO)
    fw = m365.reenvios_externos(DEMO)
    real = X.revisar(DOMINIO_PROPIO)
    (ROOT / "verificacion" / "externo_real.json").write_text(json.dumps(real, ensure_ascii=False, indent=1), encoding="utf-8")
    resumen = V.resumen(filas)
    out = {
        "criterios": {
            "detecta_3_usuarios_sin_mfa": sorted(x["upn"].split("@")[0] for x in sin if not x["admin"]) == ["jose.ortiz", "mateo.gil", "recepcion"],
            "detecta_admin_sin_mfa": [x["upn"].split("@")[0] for x in sin if x["admin"]] == ["it.externo"],
            "detecta_2_reglas_de_reenvio_externo": len(fw) == 2,
            "mapea_al_menos_25_preguntas": resumen["preguntas"] >= 25,
            "ignora_deshabilitados_e_invitados": not any("rosa.bello" in x["upn"] or "labsur" in x["upn"] for x in sin),
        },
        "demo": {"empresa": "Clínica Dental Brisa (demo)", "usuarios_activos": len(m365.usuarios_activos(DEMO)),
                 "sin_mfa": [{"usuario": x["upn"].split("@")[0], "admin": x["admin"]} for x in sin],
                 "reenvios_externos": [{"buzon": r["buzon"].split("@")[0], "destino": r["destino"], "accion": r["accion"]} for r in fw],
                 "acceso_condicional": {k: v for k, v in m365.politicas_ca(DEMO).items() if k != "politicas"},
                 "externo": X.resumen(ext)},
        "cuestionario": resumen,
        "segundos_evaluacion": seg_eval,
        "externo_real": {"dominio": DOMINIO_PROPIO, "resumen": X.resumen(real), "dmarc": real["dmarc"], "fecha": real["fecha"]},
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["criterios"], indent=1), resumen["total"], out["externo_real"]["resumen"])
    if not all(out["criterios"].values()):
        sys.exit("FALLO: no se cumple algún criterio")


if __name__ == "__main__":
    main()
