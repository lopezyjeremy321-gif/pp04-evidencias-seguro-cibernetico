"""Registro de PRUEBAS DE RESTAURACIÓN: qué se restauró, cuándo, cuánto tardó, quién lo verificó y con qué captura.
Uso: python -m evidencia.restauracion carpeta_cliente --que "..." --inicio 2026-11-20T19:05 --fin 2026-11-20T19:52 \
        --verificado "Nombre, cargo" --comprobacion "..." [--adjunto captura.png] [--resultado ok|fallo]"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

CAMPOS = ("fecha", "que", "inicio", "fin", "verificado_por", "comprobacion", "resultado")


def validar(r: dict) -> list[str]:
    errores = [f"falta {c}" for c in CAMPOS if not r.get(c)]
    if not errores:
        if datetime.fromisoformat(r["fin"]) <= datetime.fromisoformat(r["inicio"]):
            errores.append("el fin debe ser posterior al inicio")
        if r["resultado"] not in ("ok", "fallo"):
            errores.append("resultado debe ser ok o fallo")
    return errores


def registrar(carpeta: Path, r: dict) -> list[dict]:
    errores = validar(r)
    if errores:
        raise ValueError("; ".join(errores))
    p = carpeta / "restauraciones.json"
    lista = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    lista.append(r)
    p.write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
    return lista


def minutos(r: dict) -> int:
    return int((datetime.fromisoformat(r["fin"]) - datetime.fromisoformat(r["inicio"])).total_seconds() // 60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta", type=Path)
    for c in ("que", "inicio", "fin", "verificado", "comprobacion", "adjunto", "donde"):
        ap.add_argument(f"--{c}")
    ap.add_argument("--resultado", default="ok")
    a = ap.parse_args()
    r = {"fecha": (a.inicio or "")[:10], "que": a.que, "donde": a.donde, "inicio": a.inicio, "fin": a.fin, "verificado_por": a.verificado,
         "comprobacion": a.comprobacion, "resultado": a.resultado, "adjunto": a.adjunto}
    registrar(a.carpeta, r)
    print(f"Registrada: {r['que']} · {minutos(r)} min · {r['resultado']}")


if __name__ == "__main__":
    main()
