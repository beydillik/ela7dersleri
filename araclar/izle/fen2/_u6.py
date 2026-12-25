"""Fen 2. dönem 6. ünite (elektriklenme) ortak çizimleri (25 Aralık 2026). Çizim dili: + yük turuncu #ff7a4d, − yük mavi #5aa9ff.
Yük sayıları gösterimdir; bir şekilde yalnız elektronlar (−) yer değiştirir, artılar hep yerinde kalır."""
import math
ART, EKS, GRI, SARI, SOLUK = "#ff7a4d", "#5aa9ff", "#aab3c5", "#ffd166", "#c9d3f2"


def svg(ad, ic): return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'><rect width='400' height='300' rx='22' fill='#1b2340'/>{ic}</svg>"
def g(id_, ic, acik=False, tik=False): return f"<g id='{id_}'{'' if acik else ' class=' + chr(39) + 'iz-gizli' + chr(39)}{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}>{ic}</g>"
def T(x, y, s, boy=15, renk="#fff", anc="middle"): return f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' font-family='sans-serif'>{s}</text>"
def yazi(id_, x, y, sat, boy=15, renk="#fff", anc="middle", acik=False):
    sat = [sat] if isinstance(sat, str) else sat
    return g(id_, "".join(T(x, y + 18 * i, s, boy, renk, anc) for i, s in enumerate(sat)), acik)


def yuk(x, y, arti, r=9):
    k = round(r * .52, 1)
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='{ART if arti else EKS}' stroke='#1b2340' stroke-width='1'/><path d='M{x - k:g} {y} H{x + k:g}" + (f" M{x} {y - k:g} V{y + k:g}" if arti else "")
            + f"' stroke='#fff' stroke-width='{max(1.6, r * .24):.1f}' stroke-linecap='round'/>")
def art(P, r=9): return "".join(yuk(x, y, True, r) for x, y in P)
def eks(P, r=9): return "".join(yuk(x, y, False, r) for x, y in P)


def kay(ic, dx, dy, dx0=0, dy0=0): return f"<g class='iz-afin' style='--a:translate({dx0}px,{dy0}px);--b:translate({dx}px,{dy}px)'>{ic}</g>"
def don(ic, x, y, a, b):
    """(x, y) çevresinde a → b derece dönen parça (üstteki grup 'b' sınıfını alınca)."""
    t = lambda d: f"translate({x}px,{y}px) rotate({d}deg) translate({-x}px,{-y}px)"
    return f"<g class='iz-afin' style='--a:{t(a)};--b:{t(b)}'>{ic}</g>"
def goc(id_, L, r=9, acik=True):
    """Yer değiştiren elektronlar: L = [(başlangıç, bitiş)]."""
    return g(id_, "".join(kay(yuk(a[0], a[1], False, r), b[0] - a[0], b[1] - a[1]) for a, b in L), acik)


def kure(x, y, r, renk="#46548c"): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' stroke='#8fa0d8' stroke-width='2.5'/><ellipse cx='{x - r * .4:.1f}' cy='{y - r * .62:.1f}' rx='{r * .24:.1f}' ry='{r * .11:.1f}' fill='#fff' opacity='.35' transform='rotate(-30 {x - r * .4:.1f} {y - r * .62:.1f})'/>"
def cubuk(x, y, w, h=40, renk="#6b5bb0", cizgi="#a99be8"): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{h / 2:g}' fill='{renk}' stroke='{cizgi}' stroke-width='2.5'/><path d='M{x + h / 2:g} {y + 6} H{x + w - h / 2:g}' stroke='#fff' stroke-width='2.5' opacity='.35' stroke-linecap='round'/>"
CAM = dict(renk="#3f7f8c", cizgi="#bff0f5")
def kumas(x, y, w, h, renk="#8a5a3c", cizgi="#d9a679", orgu=True):
    n = 8; a = w / n
    d = f"M{x},{y} " + " ".join(f"q{a / 2:g},{-7 if i % 2 else 7} {a:g},0" for i in range(n)) + f" V{y + h} " + " ".join(f"q{-a / 2:g},{7 if i % 2 else -7} {-a:g},0" for i in range(n)) + " Z"
    ic = "".join(f"<path d='M{x + 12 + i * 22},{y + h - 16} l6,7 l6,-7' fill='none' stroke='{cizgi}' stroke-width='2' opacity='.7'/>" for i in range(int((w - 16) // 22))) if orgu else f"<path d='M{x + 14},{y + h - 14} Q{x + w / 2:g},{y + h - 4} {x + w - 14},{y + h - 14}' fill='none' stroke='#fff' stroke-width='2.5' opacity='.45'/>"
    return f"<path d='{d}' fill='{renk}' stroke='{cizgi}' stroke-width='2.5' stroke-linejoin='round'/>{ic}"
def balon(x, y, k=1, renk="#d6517d"):
    return f"<g transform='translate({x} {y}) scale({k})'><path d='M0,46 C-46,30 -44,-44 0,-44 C44,-44 46,30 0,46 Z' fill='{renk}'/><path d='M-6,54 L0,45 L6,54 Z' fill='{renk}'/><path d='M0,54 q8,14 0,28' fill='none' stroke='#fff' stroke-width='2'/><ellipse cx='-17' cy='-20' rx='7' ry='12' fill='#fff' opacity='.4' transform='rotate(20 -17 -20)'/></g>"
def ok(x1, y1, x2, y2, renk="#57d68d", k=5):
    L = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / L, (y2 - y1) / L; bx, by = x2 - u * 12, y2 - v * 12
    return f"<path d='M{x1},{y1} L{bx:.1f},{by:.1f}' stroke='{renk}' stroke-width='{k}' stroke-linecap='round'/><path d='M{x2},{y2} L{bx - v * 9:.1f},{by + u * 9:.1f} L{bx + v * 9:.1f},{by - u * 9:.1f} Z' fill='{renk}'/>"
def bulut(x, y, k=1, renk="#8793b5"): return f"<g transform='translate({x} {y}) scale({k})' fill='{renk}'><ellipse rx='62' ry='24' cy='10'/><circle cx='-26' cy='-6' r='24'/><circle cx='8' cy='-16' r='30'/><circle cx='36' cy='-2' r='20'/></g>"
def simsek(P, renk="#ffe14d", k=6):
    d = "M" + " L".join(f"{x},{y}" for x, y in P)
    return f"<path class='iz-ciz' pathLength='1' d='{d}' fill='none' stroke='{renk}' stroke-width='{k}' stroke-linejoin='round' stroke-linecap='round'/>"
