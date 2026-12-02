"""Video de muestra de ~70 s (sin audio; todo el mensaje va en texto): tienda rota → informe → tienda corregida → informe.
Sale de informes/ejemplo (escaneo real). Uso: python scripts/video_demo.py → web/demo.mp4"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

FONT, FONT_B = "C\\:/Windows/Fonts/segoeui.ttf", "C\\:/Windows/Fonts/segoeuib.ttf"


def captura(html_path: Path, destino: Path, y: int = 0):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1100, "height": 1000})
        pg.goto(html_path.resolve().as_uri())
        pg.evaluate(f"window.scrollTo(0, {y})")
        pg.screenshot(path=str(destino))
        b.close()


def plano(tmp: Path, n: int, img: Path | None, t1: str, t2: str, dur: float) -> Path:
    (tmp / f"a{n}.txt").write_text(t1, encoding="utf-8")
    (tmp / f"b{n}.txt").write_text(t2, encoding="utf-8")
    out = tmp / f"p{n}.mp4"
    texto = (f"drawtext=fontfile='{FONT_B}':textfile=a{n}.txt:fontcolor=0xfcd38d:fontsize=40:x=(w-tw)/2:y=h-118,"
             f"drawtext=fontfile='{FONT}':textfile=b{n}.txt:fontcolor=0xf8f7f3:fontsize=30:x=(w-tw)/2:y=h-62")
    fade = f"fade=in:0:12,fade=out:st={dur - 0.5}:d=0.5"
    if img:
        cmd = ["-loop", "1", "-t", f"{dur}", "-i", str(img), "-vf",
               f"scale=1280:580:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:16:color=0x14213d,{texto},{fade}"]
    else:
        cmd = ["-f", "lavfi", "-i", f"color=c=0x14213d:s=1280x720:r=25:d={dur}", "-vf",
               f"drawtext=fontfile='{FONT_B}':textfile=a{n}.txt:fontcolor=0xfcd38d:fontsize=52:x=(w-tw)/2:y=h/2-60,"
               f"drawtext=fontfile='{FONT}':textfile=b{n}.txt:fontcolor=0xf8f7f3:fontsize=32:x=(w-tw)/2:y=h/2+20,{fade}"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *cmd, "-r", "25", "-c:v", "libx264", "-pix_fmt", "yuv420p", out.name], cwd=tmp, check=True)
    return out


def main():
    tmp = ROOT / "verificacion" / "_video"
    tmp.mkdir(parents=True, exist_ok=True)
    res = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    pk = ROOT / "verificacion" / "paquete" / "paquete_en.html"
    captura(pk, tmp / "p1.png", 0)
    captura(pk, tmp / "p2.png", 1150)
    captura(pk, tmp / "p3.png", 99999)
    d, q = res["demo"], res["cuestionario"]
    planos = [
        plano(tmp, 0, None, "Your cyber insurance renewal: 40 questions.", "Su renovación del seguro: 40 preguntas. Respóndalas con evidencia.", 6),
        plano(tmp, 1, tmp / "p1.png", f"Read-only check of Microsoft 365: {len(d['sin_mfa'])} users without MFA, one a global admin.",
              f"Solo lectura: {len(d['sin_mfa'])} usuarios sin MFA, uno es administrador global.", 14),
        plano(tmp, 2, tmp / "p2.png", f"{q['preguntas']} insurer questions → actual state → evidence → fix.",
              f"{q['preguntas']} preguntas → estado real → evidencia → arreglo.", 14),
        plano(tmp, 3, tmp / "p3.png", f"{len(d['reenvios_externos'])} rules forwarding mail to personal inboxes. RDP open to the internet.",
              f"{len(d['reenvios_externos'])} reenvíos a buzones personales. RDP abierto a Internet.", 14),
        plano(tmp, 4, None, "Not insurance advice. Evidence, in English and Spanish.", "No es asesoría de seguros. Es evidencia, en inglés y español.", 12),
        plano(tmp, 5, None, "pp04-evidencias-seguro-cibernetico.vercel.app", "Synthetic demo · Demo sintética · Jeremy López", 10),
    ]
    (tmp / "lista.txt").write_text("".join(f"file '{p.name}'\n" for p in planos), encoding="utf-8")
    dest = ROOT / "web" / "demo.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c:v", "libx264", "-crf", "26",
                    "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest)], cwd=tmp, check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(dest, f"{dest.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
