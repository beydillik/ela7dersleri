"""Matematik 2. dönem 9. tema (daire, eşkenar dörtgen ve yamuk alanı) ortak çizimleri (28 Aralık 2026). Temel parçalar _cebir.py'den.
Açılar derece, saat yönünde, 0 = yukarı. Şekiller ölçeklidir: çizilen uzunluklar yazılan sayılarla orantılı."""
import math, os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})
MOR = "#c3a6ff"
def nok(x, y, r, a): return (x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a)))
def daire(x, y, r, renk=MAV, op=1, w=3, kenar=KOYU): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' fill-opacity='{op}' stroke='{kenar}' stroke-width='{w}'/>"
def sek(x, y, r, a1, a2, renk=MAV, w=2, kenar=KOYU, op=1):
    """Daire dilimi: merkez (x, y), a1'den a2'ye."""
    p, q = nok(x, y, r, a1), nok(x, y, r, a2)
    return f"<path d='M{x:.1f},{y:.1f} L{p[0]:.1f},{p[1]:.1f} A{r},{r} 0 {int(a2 - a1 > 180)} 1 {q[0]:.1f},{q[1]:.1f} Z' fill='{renk}' fill-opacity='{op}' stroke='{kenar}' stroke-width='{w}' stroke-linejoin='round'/>"
def yayc(x, y, r, a1, a2, renk=SARI, w=5):
    p, q = nok(x, y, r, a1), nok(x, y, r, a2)
    return f"<path d='M{p[0]:.1f},{p[1]:.1f} A{r},{r} 0 {int(a2 - a1 > 180)} 1 {q[0]:.1f},{q[1]:.1f}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round'/>"
def pasta(x, y, r, n, r1=MAV, r2=TUR, w=2): return "".join(sek(x, y, r, i * 360 / n, (i + 1) * 360 / n, r2 if i % 2 else r1, w) for i in range(n))
def dizi(n, x, y, r, r1=MAV, r2=TUR, w=1.4):
    """n eş dilim, bir yukarı bir aşağı yan yana dizilmiş; sol üst köşe (x, y), boy r, en ≈ πr."""
    t = 180 / n; g = r * math.sin(math.radians(t)); h = r * math.cos(math.radians(t)); o = ""
    for i in range(n):
        cx = x + g * (i + 1)
        if i % 2 == 0: o += sek(cx, y, r, 180 - t, 180 + t, r1, w)
        else: o += sek(cx, y + h, r, -t, t, r2, w)
    return o
def pol(P, renk=MAV, kenar=KOYU, w=2.4, op=1): return f"<polygon points='{' '.join(f'{a:.1f},{b:.1f}' for a, b in P)}' fill='{renk}' fill-opacity='{op}' stroke='{kenar}' stroke-width='{w}' stroke-linejoin='round'/>"
def hat(x1, y1, x2, y2, renk=ACIK, w=4, kes=""): return f"<path d='M{x1},{y1} L{x2},{y2}' stroke='{renk}' stroke-width='{w}' fill='none' stroke-linecap='round'" + (f" stroke-dasharray='{kes}'" if kes else "") + "/>"
def dikk(x, y, dx=10, dy=-10, renk=SARI, w=2.4): return f"<path d='M{x + dx},{y} V{y + dy} H{x}' stroke='{renk}' stroke-width='{w}' fill='none'/>"
def izgara(x, y, n, m, k, renk="#3a4672"): return f"<path d='" + " ".join(f"M{x + i * k},{y} V{y + m * k}" for i in range(n + 1)) + " " + " ".join(f"M{x},{y + i * k} H{x + n * k}" for i in range(m + 1)) + f"' stroke='{renk}' stroke-width='1' fill='none'/>"
def ed(x, y, e, f): return [(x, y - f / 2), (x + e / 2, y), (x, y + f / 2), (x - e / 2, y)]
