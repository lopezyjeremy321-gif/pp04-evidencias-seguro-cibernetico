"""Contraste WCAG de los pares de colores de web/site.css (claro y oscuro)."""


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PAIRS = {"texto": ("#0b1730", "#f8f7f3"), "apagado": ("#3d4a63", "#ffffff"), "enlace": ("#1d4ed8", "#f8f7f3"),
         "cumple": ("#166534", "#dcfce7"), "parcial": ("#92400e", "#fef3c7"), "no cumple": ("#991b1b", "#fee2e2"),
         "héroe": ("#f8f7f3", "#14213d"), "héroe apagado": ("#c9d2e3", "#14213d"), "chip": ("#fcd38d", "#14213d"), "botón": ("#0b1730", "#fcd38d"),
         "oscuro texto": ("#eef1f7", "#0a1122"), "oscuro apagado": ("#c3cbdb", "#121b30"), "oscuro enlace": ("#a5b8ff", "#121b30"),
         "oscuro cumple": ("#86efac", "#13301f"), "oscuro parcial": ("#fcd38d", "#352711"), "oscuro no cumple": ("#fca5a5", "#3b1515")}


def test_contraste():
    bad = {k: round(ratio(a, b), 2) for k, (a, b) in PAIRS.items() if ratio(a, b) < 4.5}
    assert not bad, bad
