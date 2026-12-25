# Fen 2. dönem 5. ünite, u5k6 ve u5k8–u5k10 İzle sahnelerinin ortak çizimleri (25 Aralık 2026)
# Çizim dili: proton turuncu "+", elektron mavi "−"; oksijen kırmızı, hidrojen beyaz, karbon koyu gri, sodyum mor, klor yeşil.
import math

P, N, E, O, H, C, NA, CL = "#ff7a4d", "#aab3c5", "#5aa9ff", "#e5484d", "#f5f6fa", "#4a4f5c", "#9b6dff", "#3fbf6f"
SARI, SU, CAM, SOLUK = "#ffd166", "#4aa8e8", "#dfe6ff", "#c9d3f2"


def svg(ad, ic, defs=""):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'>{defs}"
            f"<rect width='400' height='300' rx='22' fill='#1b2340'/>{ic}</svg>")


def T(x, y, s, boy=14, renk="#fff", kalin=True, anc="middle"):
    return f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{' font-weight=' + chr(39) + '700' + chr(39) if kalin else ''}>{s}</text>"


def g(id_, ic, gizli=True, tik=False, ek=""):
    return f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}{ek}>{ic}</g>"


def yazi(id_, x, y, satirlar, boy=14, renk="#fff", anc="middle", ara=17, gizli=True):
    satirlar = [satirlar] if isinstance(satirlar, str) else satirlar
    return g(id_, "".join(T(x, y + ara * i, s, boy, renk, True, anc) for i, s in enumerate(satirlar)), gizli)


def afin(ic, dx, dy, dx0=0, dy0=0, olcek=1):
    """İki konum arasında kayan parça: ebeveyn grup 'b' sınıfını alınca (dx0, dy0) → (dx, dy)."""
    b = f"translate({dx}px,{dy}px)" + (f" scale({olcek})" if olcek != 1 else "")
    return f"<g class='iz-afin' style='--a:translate({dx0}px,{dy0}px);--b:{b}'>{ic}</g>"


def top(x, y, r, renk, s="", boy=None, yrenk="#fff"):
    boy = boy or r * 1.1
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' stroke='#0e1530' stroke-width='1'/>" + (T(x, round(y + boy * .36, 1), s, boy, yrenk) if s else "")


def elektron(x, y, r=6.5):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{E}'/><path d='M{round(x - r * .5, 1)} {y} H{round(x + r * .5, 1)}' stroke='#fff' stroke-width='1.8' stroke-linecap='round'/>"


def cevre(cx, cy, r, n, bas=0.0):
    return [(round(cx + r * math.cos(bas + 2 * math.pi * i / n), 1), round(cy + r * math.sin(bas + 2 * math.pi * i / n), 1)) for i in range(n)]


def halka(id_, cx, cy, r, gizli=False, w=2):
    return f"<circle id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''} cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#8fa0d8' stroke-width='{w}'/>"


def beher(x, y, w, h, su, renk=SU, op=".55"):
    """Cam kap: (x, y) sol üst köşe, su = sıvı yüksekliği."""
    return (f"<path d='M{x + 2} {y + h - su} H{x + w - 2} V{y + h - 9} Q{x + w - 2} {y + h - 2} {x + w - 9} {y + h - 2} H{x + 9} Q{x + 2} {y + h - 2} {x + 2} {y + h - 9} Z' fill='{renk}' fill-opacity='{op}'/>"
            f"<path d='M{x} {y} V{y + h - 9} Q{x} {y + h} {x + 9} {y + h} H{x + w - 9} Q{x + w} {y + h} {x + w} {y + h - 9} V{y}' fill='none' stroke='{CAM}' stroke-width='3' stroke-linecap='round'/>")


def kup(x, y, s=16):
    return f"<rect x='{x}' y='{y}' width='{s}' height='{s}' rx='2.5' fill='#fff' stroke='#b9c4e6' stroke-width='1'/>"


def kasik(x, y, h=96):
    return f"<path d='M{x} {y} L{x - 12} {y + h}' stroke='{CAM}' stroke-width='4' stroke-linecap='round'/><ellipse cx='{x - 13}' cy='{y + h + 5}' rx='7' ry='9' fill='{CAM}'/>"


def alev(x, y, k=1):
    return (f"<g transform='translate({x} {y}) scale({k})'><path d='M0 0 C-14 -6 -10 -20 -2 -30 C0 -20 12 -18 10 -6 C9 -2 5 0 0 0Z' fill='#ff8a3a'/>"
            "<path d='M1 -1 C-6 -5 -4 -12 1 -17 C2 -11 7 -10 6 -4 C5 -2 3 -1 1 -1Z' fill='#ffd166'/></g>")


def termo(x, y, seviye, renk):
    return (f"<rect x='{x - 5}' y='{y}' width='10' height='62' rx='5' fill='#fff'/><circle cx='{x}' cy='{y + 66}' r='9' fill='{renk}' stroke='#fff' stroke-width='2'/>"
            f"<rect x='{x - 2.5}' y='{y + 62 - seviye}' width='5' height='{seviye}' fill='{renk}'/>")


def saat(x, y, r=20):
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='#fbf6e6' stroke='{SARI}' stroke-width='3'/><rect x='{x - 4}' y='{y - r - 8}' width='8' height='6' rx='2' fill='{SARI}'/>"
            f"<path d='M{x} {y} V{y - r * .65} M{x} {y} L{x + r * .5} {y + r * .2}' stroke='#1b2340' stroke-width='2.5' stroke-linecap='round'/>")


def kart(x, y, w, h, renk="#2a3a70", cizgi="#7d9bff", r=12):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{renk}' stroke='{cizgi}' stroke-width='1.5'/>"


def su_mol(x, y, k=1):
    return f"<g transform='translate({x} {y}) scale({k})'><circle r='7' fill='{O}'/><circle cx='-6.5' cy='5.5' r='4' fill='{H}'/><circle cx='6.5' cy='5.5' r='4' fill='{H}'/></g>"
