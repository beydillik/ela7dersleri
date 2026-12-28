"""Akış şeması parçaları (mat2 u8k14; 28 Aralık 2026). Şekiller kitapla aynı (s. 158–160): oval = başla / bitir, paralelkenar = veri girişi, dikdörtgen = işlem, baklava = karar, belge = yazdır.
Bütün şekiller (x, y) merkezli."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})
MOR = "#c3a6ff"
_y = lambda x, y, t, s: yazi(None, round(x, 1), round(y + s * .36, 1), t, KOYU, s)
_k = f"stroke='{KOYU}' stroke-width='2' stroke-linejoin='round'"
def oval(x, y, t, w=100, h=34, s=17, renk=YES): return f"<rect x='{x - w / 2}' y='{y - h / 2}' width='{w}' height='{h}' rx='{h / 2}' fill='{renk}' {_k}/>" + _y(x, y, t, s)
def paralel(x, y, t, w=130, h=34, s=17, renk=MAV): return f"<polygon points='{x - w / 2 + 14},{y - h / 2} {x + w / 2},{y - h / 2} {x + w / 2 - 14},{y + h / 2} {x - w / 2},{y + h / 2}' fill='{renk}' {_k}/>" + _y(x, y, t, s)
def islem(x, y, t, w=130, h=34, s=17, renk=TUR): return f"<rect x='{x - w / 2}' y='{y - h / 2}' width='{w}' height='{h}' fill='{renk}' {_k}/>" + _y(x, y, t, s)
def baklava(x, y, t, w=130, h=60, s=17, renk=MOR): return f"<polygon points='{x},{y - h / 2} {x + w / 2},{y} {x},{y + h / 2} {x - w / 2},{y}' fill='{renk}' {_k}/>" + _y(x, y, t, s)
def belge(x, y, t, w=120, h=34, s=17, renk="#f3e6c8"):
    a, b, c, d = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    return f"<path d='M{a},{c} H{b} V{d - 4} Q{x + w / 4},{d - 12} {x},{d - 2} T{a},{d - 4} Z' fill='{renk}' {_k}/>" + _y(x, y - 2, t, s)
def oklu(*n, renk="#c9d2ea", w=3):
    """Köşeli ok: n = (x, y) noktaları; ucu sonda."""
    (x1, y1), (x2, y2) = n[-2:]; k = 7
    u = f"{x2 - k},{y2 - k} {x2 + k},{y2 - k}" if y2 > y1 else f"{x2 - k},{y2 + k} {x2 + k},{y2 + k}" if y2 < y1 else f"{x2 - k},{y2 - k} {x2 - k},{y2 + k}" if x2 > x1 else f"{x2 + k},{y2 - k} {x2 + k},{y2 + k}"
    return f"<path d='M" + " L".join(f"{a},{b}" for a, b in n) + f"' stroke='{renk}' stroke-width='{w}' fill='none' stroke-linejoin='round'/><polygon points='{x2},{y2} {u}' fill='{renk}'/>"
