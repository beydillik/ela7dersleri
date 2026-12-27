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
# ---------- denklem (u8k5–u8k8; 28 Aralık 2026) ----------
def kesr(x, y, pay, payda, renk=ACIK, s=24, w=None):
    """Alt alta kesir; çizgi (x, y) ortalı."""
    w = w or max(len(pay), len(payda)) * s * .56 + 8
    return yazi(None, x, round(y - s * .32, 1), pay, renk, s) + f"<path d='M{x - w / 2:.1f},{y} h{w:.1f}' stroke='{renk}' stroke-width='{max(2, s * .11):.1f}' stroke-linecap='round'/>" + yazi(None, x, round(y + s * .98, 1), payda, renk, s)
def disk(x, y, t, renk=MAV, w=32, h=92, s=17):
    """Yandan görünen halter diski; orta yüksekliği y (barın hizası)."""
    return f"<rect x='{x}' y='{y - h / 2}' width='{w}' height='{h}' rx='8' fill='{renk}' stroke='{KOYU}' stroke-width='2'/>" + yazi(None, x + w / 2, y + s * .36, t, KOYU, s)
def halter(y=88, x1=20, x2=356):
    """Bar ve ortadaki sehpa (denge)."""
    return f"<path d='M{x1},{y} H{x2}' stroke='#c9d2ea' stroke-width='7' stroke-linecap='round'/><path d='M188,{y + 4} L170,{y + 52} M188,{y + 4} L206,{y + 52}' stroke='#8fa0cc' stroke-width='6' stroke-linecap='round'/>"
def kefeler(y=112, x1=100, x2=282, w=150):
    """İki kefesi aynı hizada terazi; kefelerin üstü y."""
    k = lambda x: f"<path d='M{x - w / 2},{y} H{x + w / 2} L{x + w / 2 - 18},{y + 14} H{x - w / 2 + 18} Z' fill='#8fa0cc'/>"
    o = (x1 + x2) / 2
    return k(x1) + k(x2) + f"<path d='M{x1},{y + 16} H{x2}' stroke='#c9d2ea' stroke-width='6' stroke-linecap='round'/><path d='M{o},{y + 16} V{y + 44} M{o - 26},{y + 46} H{o + 26}' stroke='#c9d2ea' stroke-width='7' stroke-linecap='round'/>"
def kutu(x, y, t="x", renk=MAV, w=32, s=18): return karo(x, y, w, t, renk, w, s)
