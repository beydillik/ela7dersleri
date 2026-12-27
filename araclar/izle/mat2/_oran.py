"""Matematik 2. dönem 6. tema (oran) ortak çizimleri (27 Aralık 2026). Temel parçalar _ucgen.py'den.
Renkler: birinci nicelik mavi, ikinci nicelik turuncu (kart, sahne ve soruda aynı); sonuç sarı. Dokunma sorusunda seçenekler tek renk.
Uzunluklar ölçekli çizilir: serit(…, w) piksel genişliğidir, ölçek sahnede verilir."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ucgen.py")).items() if not k.startswith("__")})
MAV, TUR, YES, KIR, KOYU = "#6fb3ff", "#ffa94d", "#57d68d", "#ff8f8f", "#1b2340"


def tikla(id_, x, y, w, h, ic, cls=""):
    """Dokunulabilir grup: görünmez geniş alan + çizim."""
    return grup(id_, f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='#ffffff' fill-opacity='0.01'/>" + ic, cls, True)
def serit(x, y, w, h=26, renk=MAV, n=1, r=5):
    """Düz şerit; n > 1 ise n eş parçaya bölünmüş."""
    o = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h}' rx='{r}' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/>"
    for i in range(1, n): o += f"<path d='M{x + w * i / n:.1f},{y} v{h}' stroke='{KOYU}' stroke-width='2'/>"
    return o
def kalem(x, y, w, h=24, renk=YES):
    """Uzunluğu w olan kurşun kalem (ucu sağda)."""
    u = min(16, w * .25)
    return (f"<path d='M{x},{y} H{x + w - u:.1f} L{x + w:.1f},{y + h / 2} L{x + w - u:.1f},{y + h} H{x} Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/>"
            f"<path d='M{x + w - u:.1f},{y} L{x + w:.1f},{y + h / 2} L{x + w - u:.1f},{y + h} Z' fill='#f3e6c8' stroke='{KOYU}' stroke-width='1.4'/><path d='M{x},{y + h / 2} H{x + w - u:.1f}' stroke='{KOYU}' stroke-opacity='.35' stroke-width='1.4'/>")
def kose(x1, x2, y, renk=SARI, k=6):
    """Uzunluk ölçüsü çizgisi (uçları tırnaklı)."""
    return f"<path d='M{x1:.1f},{y - k} v{2 * k} M{x1:.1f},{y} H{x2:.1f} M{x2:.1f},{y - k} v{2 * k}' stroke='{renk}' stroke-width='3' fill='none' stroke-linecap='round'/>"
def yayok(x1, y1, x2, y2, dx=0, dy=-26, renk=SARI, w=3.2, k=8):
    """Eğri ok: (x1,y1) → (x2,y2), tepe kayması dx, dy."""
    cx, cy = (x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy; a = math.atan2(y2 - cy, x2 - cx)
    p = [(x2 - k * math.cos(a - s), y2 - k * math.sin(a - s)) for s in (.5, -.5)]
    return (f"<path d='M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}' stroke='{renk}' stroke-width='{w}' fill='none' stroke-linecap='round'/>"
            f"<polygon points='{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} {p[1][0]:.1f},{p[1][1]:.1f}' fill='{renk}'/>")
def limon(x, y, r=11): return f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r * .78:.1f}' fill='#ffe066' stroke='#c99a06' stroke-width='1.6'/><path d='M{x + r:.1f},{y} l{r * .3:.1f},0' stroke='#c99a06' stroke-width='3' stroke-linecap='round'/>"
def bardak(x, y, s=1): return f"<g transform='translate({x} {y}) scale({s})'><path d='M-9,-13 H9 L6.5,13 H-6.5 Z' fill='#dbeafe' fill-opacity='.35' stroke='#dbeafe' stroke-width='1.8'/><path d='M-8.1,-5 H8.1 L6.2,11.6 H-6.2 Z' fill='#6fb3ff'/></g>"
def kucukkalem(x, y): return f"<path d='M{x - 4},{y - 13} h8 v19 l-4,8 l-4,-8 Z' fill='{MAV}' stroke='{KOYU}' stroke-width='1.2'/>"
def silgi(x, y): return f"<rect x='{x - 9}' y='{y - 6}' width='18' height='12' rx='3' fill='{TUR}' stroke='{KOYU}' stroke-width='1.2'/>"
def dizi(f, n, x, y, d, sutun=99, dy=28, **k): return "".join(f(x + (i % sutun) * d, y + (i // sutun) * dy, **k) for i in range(n))
def hucre(x, y, w, h, t, renk=ACIK, dolgu="#26315a", boy=20): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{dolgu}' stroke='{SOLUK}' stroke-width='1.6'/>" + (yazi(None, x + w / 2, y + h / 2 + boy * .35, t, renk, boy) if t else "")
def dogru(x1, x2, y, renk=ACIK): return f"<path d='M{x1},{y} H{x2}' stroke='{renk}' stroke-width='3' stroke-linecap='round'/><polygon points='{x2 + 9},{y} {x2 - 2},{y - 5} {x2 - 2},{y + 5}' fill='{renk}'/>"
def cizik(x, y, k=7, renk=ACIK): return f"<path d='M{x:.1f},{y - k} v{2 * k}' stroke='{renk}' stroke-width='3' stroke-linecap='round'/>"
