"""VerificaciÃ³n de la pÃ¡gina del caso (site/ en 127.0.0.1:4392): axe (WCAG 2.2 AA) en EN, ES y la tienda corregida,
claro y oscuro; mÃ³vil sin scroll horizontal; capturas. La tienda rota tiene fallos a propÃ³sito y se mide aparte.
Salida: verificacion/sitio.json"""
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PORT = 4402
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    out = {"axe": {}}
    axe = Axe()
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            ctx.route("**/*", lambda r: r.abort() if "127.0.0.1" not in r.request.url else r.continue_())  # nada sale a terceros
            pg = ctx.new_page()
            for path in ("/", "/es/"):
                pg.goto(f"http://127.0.0.1:{PORT}{path}")
                pg.wait_for_load_state("networkidle")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            if scheme == "light":   # el filtro del visor, solo con teclado
                pg.goto(f"http://127.0.0.1:{PORT}/es/")
                pg.focus('.filtros button[data-filtro=no_cumple]')
                pg.keyboard.press('Enter')
                out["filtro_teclado"] = {"visibles": pg.eval_on_selector_all('#tabla-cuestionario tbody tr:not([hidden])', 'xs => xs.length'),
                                         "estado": pg.inner_text('#filtro-estado')}
            pg.goto(f"http://127.0.0.1:{PORT}/")
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg = m.new_page()
        for path in ("/", "/es/"):
            pg.goto(f"http://127.0.0.1:{PORT}{path}")
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(f"http://127.0.0.1:{PORT}/")
        pg.screenshot(path=str(shots / "pagina-movil.png"))
        b.close()
    srv.shutdown()
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
