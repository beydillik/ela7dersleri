"""Matematik 2. dönem 7. tema (olasılık) ortak çizimleri (27 Aralık 2026). Temel parçalar _oran.py ve _ucgen.py'den.
Renkler: yazı turuncu, tura mavi (kitaptaki grafiklerle aynı); birinci olay mavi, ikinci olay turuncu, ortak çıktı sarı."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_oran.py")).items() if not k.startswith("__")})
PEM, MOR = "#f783ac", "#c3a6ff"
NOK = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def zar(x, y, n, k=20, renk="#f5f6fa"):
    """Sayı küpünün üst yüzü; merkez (x, y), yarı kenar k."""
    return f"<rect x='{x - k}' y='{y - k}' width='{2 * k}' height='{2 * k}' rx='{k * .28:.1f}' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/>" + "".join(f"<circle cx='{x + a * k * .5:.1f}' cy='{y + b * k * .5:.1f}' r='{k * .17:.1f}' fill='{KOYU}'/>" for a, b in NOK[n])
def para(x, y, t, r=20):
    """Madenî para: 'Y' yazı yüzü (1 TL), 'T' tura yüzü (yıldız); gerçek para çizimi değil."""
    ic = yazi(None, x, y + r * .35, "1", KOYU, round(r * 1.1)) if t == "Y" else f"<polygon points='{' '.join(f'{x + (r * .58 if i % 2 == 0 else r * .25) * math.sin(math.pi * i / 5):.1f},{y - (r * .58 if i % 2 == 0 else r * .25) * math.cos(math.pi * i / 5):.1f}' for i in range(10))}' fill='{KOYU}'/>"
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{TUR if t == 'Y' else MAV}' stroke='#f5f6fa' stroke-width='2'/>" + ic
def dilim(x, y, r, L):
    """Daire grafiği / çark: L = [(oran, renk)]; saat 12'den saat yönünde."""
    o, a = "", 0.0; T = sum(p for p, _ in L)
    for p, c in L:
        b = a + p / T * 2 * math.pi; n = lambda t: f"{x + r * math.sin(t):.1f},{y - r * math.cos(t):.1f}"
        o += f"<path d='M{x},{y} L{n(a)} A{r},{r} 0 {1 if b - a > math.pi else 0} 1 {n(b)} Z' fill='{c}' stroke='{KOYU}' stroke-width='1.6'/>"; a = b
    return o
def top(x, y, renk, r=12): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/><path d='M{x - r * .5:.1f},{y - r * .35:.1f} q{r * .3:.1f},{-r * .35:.1f} {r * .6:.1f},{-r * .2:.1f}' stroke='#fff' stroke-opacity='.7' stroke-width='2' fill='none' stroke-linecap='round'/>"
def torba(x, y, w, h):
    """Ağzı büzgülü torba (içi yarı saydam)."""
    return f"<path d='M{x + w * .3:.1f},{y} C{x - w * .12:.1f},{y + h * .35:.1f} {x - w * .05:.1f},{y + h} {x + w * .5:.1f},{y + h} C{x + w * 1.05:.1f},{y + h} {x + w * 1.12:.1f},{y + h * .35:.1f} {x + w * .7:.1f},{y} Z' fill='#8a6d3b' fill-opacity='.45' stroke='#d9b36c' stroke-width='3'/><path d='M{x + w * .24:.1f},{y} H{x + w * .76:.1f}' stroke='#d9b36c' stroke-width='7' stroke-linecap='round'/>"
def harfk(x, y, t, renk=KAGIT, k=19): return f"<rect x='{x - k}' y='{y - k}' width='{2 * k}' height='{2 * k}' rx='6' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/>" + yazi(None, x, y + k * .4, t, KOYU, round(k * 1.1))
def halka(x, y, r, renk): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' fill-opacity='.16' stroke='{renk}' stroke-width='3.4'/>"
