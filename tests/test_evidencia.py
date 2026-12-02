import json
import urllib.request
from datetime import date
from pathlib import Path

import pytest

from evidencia import conectores as C
from evidencia import evaluar as V
from evidencia import externo as X
from evidencia import m365, restauracion, workspace

DEMO = Path(__file__).resolve().parent.parent / "demo"


def test_detecta_los_usuarios_sin_mfa_y_el_admin():
    sin = m365.sin_mfa(DEMO)
    assert sorted(x["upn"].split("@")[0] for x in sin if not x["admin"]) == ["jose.ortiz", "mateo.gil", "recepcion"]
    assert [x["upn"].split("@")[0] for x in sin if x["admin"]] == ["it.externo"]
    # la cuenta deshabilitada y el invitado no cuentan
    assert not any("rosa.bello" in x["upn"] or "labsur" in x["upn"] for x in sin)


def test_detecta_las_dos_reglas_de_reenvio_externo_y_no_la_interna():
    rs = m365.reenvios_externos(DEMO)
    assert {(r["buzon"].split("@")[0], r["accion"]) for r in rs} == {("recepcion", "forwardTo"), ("facturacion", "redirectTo")}
    assert not any(r["destino"].endswith("clinicadentalbrisa.example") for r in rs)


def test_acceso_condicional_en_modo_informe_no_cuenta_como_aplicado():
    ca = m365.politicas_ca(DEMO)
    assert ca["mfa_todos"] == "enabledForReportingButNotEnforced" and ca["mfa_admins"] == "enabled" and ca["bloqueo_heredada"] == "disabled"


def test_security_defaults_cubren_todo(tmp_path):
    import shutil
    shutil.copytree(DEMO / "graph", tmp_path / "graph")
    p = tmp_path / "graph" / "identitySecurityDefaultsEnforcementPolicy.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["isEnabled"] = True
    p.write_text(json.dumps(d), encoding="utf-8")
    ca = m365.politicas_ca(tmp_path)
    assert ca["mfa_todos"] == ca["bloqueo_heredada"] == "enabled"


def test_exchange_reenvio_y_auditoria():
    ex = m365.exchange(DEMO)
    assert ex["auditoria_unificada"] is True and ex["reenvio_externo_bloqueado"] is False


def test_workspace_parsers():
    sin = workspace.sin_2sv(DEMO)
    assert {(x["upn"].split("@")[0], x["admin"]) for x in sin} == {("luis", False), ("admin2", True)}   # el suspendido no cuenta
    assert [r["destino"] for r in workspace.reenvios_externos(DEMO)] == ["luis.casa@gmail.example"]


def test_externo_resumen_y_correos_ocultos():
    ext = json.loads((DEMO / "externo.json").read_text(encoding="utf-8"))
    r = X.resumen(ext)
    assert r["dmarc"] == "brecha" and r["dkim"] == "brecha" and r["spf"] == "ok" and r["tls"] == "brecha" and 3389 in r["puertos_riesgo"]
    assert X.ocultar_correos("v=DMARC1; p=none; rua=mailto:ana@x.com,mailto:b@y.com; ruf=mailto:c@z.com") == \
        "v=DMARC1; p=none; rua=mailto:[oculto],mailto:[oculto]; ruf=mailto:[oculto]"


def test_cuestionario_mapea_al_menos_25_preguntas_y_todas_tienen_estado():
    ext, dec, res = V.cargar_demo(DEMO)
    filas = V.evaluar(DEMO, ext, dec, res, date(2026, 12, 2))
    assert len(filas) >= 25
    assert all(f["estado"] in ("cumple", "parcial", "no_cumple", "sin_evidencia") for f in filas)
    assert all(f["arreglo"] for f in filas if f["estado"] != "cumple")
    estados = {f["id"]: f["estado"] for f in filas}
    assert estados["Q02"] == estados["Q03"] == estados["Q09"] == estados["Q19"] == "no_cumple"
    assert estados["Q01"] == "parcial" and estados["Q25"] == "cumple"


def test_sin_declaraciones_queda_sin_evidencia():
    ext, _, res = V.cargar_demo(DEMO)
    filas = V.evaluar(DEMO, ext, {}, res, date(2026, 12, 2))
    assert all(f["estado"] == "sin_evidencia" for f in filas if f["tipo"] == "manual")


def test_restauracion_caduca_a_los_12_meses():
    ext, dec, res = V.cargar_demo(DEMO)
    assert next(f for f in V.evaluar(DEMO, ext, dec, res, date(2028, 1, 1)) if f["id"] == "Q25")["estado"] == "no_cumple"


def test_registro_de_restauracion_valida(tmp_path):
    with pytest.raises(ValueError):
        restauracion.registrar(tmp_path, {"fecha": "2026-01-01", "que": "x", "inicio": "2026-01-01T10:00", "fin": "2026-01-01T09:00",
                                          "verificado_por": "A", "comprobacion": "c", "resultado": "ok"})
    lista = restauracion.registrar(tmp_path, {"fecha": "2026-01-01", "que": "x", "inicio": "2026-01-01T10:00", "fin": "2026-01-01T10:30",
                                              "verificado_por": "A", "comprobacion": "c", "resultado": "ok"})
    assert restauracion.minutos(lista[0]) == 30


class _Resp:
    def __init__(self, obj):
        self._b = json.dumps(obj).encode()

    def read(self):
        return self._b

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_conector_solo_hace_get_y_pagina():
    vistos = []
    paginas = {"https://graph.microsoft.com/v1.0/users": {"value": [1, 2], "@odata.nextLink": "https://graph.microsoft.com/v1.0/users?p=2"},
               "https://graph.microsoft.com/v1.0/users?p=2": {"value": [3]}}

    def abrir(req: urllib.request.Request):
        vistos.append((req.get_method(), req.full_url, req.get_header("Authorization")))
        return _Resp(paginas[req.full_url])

    out = C.Lector("tok", abrir).get_todo("https://graph.microsoft.com/v1.0/users")
    assert out["value"] == [1, 2, 3] and "@odata.nextLink" not in out
    assert all(m == "GET" for m, _, _ in vistos) and all(a == "Bearer tok" for *_, a in vistos)
    assert not any(hasattr(C.Lector, x) for x in ("post", "patch", "put", "delete"))
