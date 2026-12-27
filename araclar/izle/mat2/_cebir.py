"""Matematik 2. dönem 8. tema (cebir) ortak çizimleri (27 Aralık 2026). Temel parçalar _oran.py'den.
Renkler: birinci harfli terim mavi, ikinci terim (öteki harf ya da sabit) turuncu, sonuç sarı, çıkan / eksi kırmızı. Karo uzunlukları temsilîdir (x bilinmiyor)."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_oran.py")).items() if not k.startswith("__")})


def karo(x, y, w, t="", renk=MAV, h=34, s=18):
    """Üzerinde terim yazan karo; sol üst köşe (x, y)."""
    return f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h}' rx='6' fill='{renk}' stroke='{KOYU}' stroke-width='1.8'/>" + (yazi(None, round(x + w / 2, 1), round(y + h / 2 + s * .36, 1), t, KOYU, s) if t else "")
def karolar(n, x, y, w, t="", renk=MAV, ara=4, **k): return "".join(karo(x + i * (w + ara), y, w, t, renk, **k) for i in range(n))
def capraz(x, y, w, h): return f"<path d='M{x + 4},{y + 4} L{x + w - 4},{y + h - 4} M{x + w - 4},{y + 4} L{x + 4},{y + h - 4}' stroke='{KIR}' stroke-width='5' stroke-linecap='round'/>"
def parca(x, y, L, s=30):
    """Renkli parçalı ifade: L = [(metin, renk, genişlik)]; soldan sağa ortalı yazar."""
    o = ""
    for t, c, w in L: o += yazi(None, round(x + w / 2, 1), y, t, c, s); x += w
    return o
