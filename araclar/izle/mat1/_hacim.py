# Matematik 2. tema Blok B İzle yardımcıları (u2k4, u2k5; 17 Aralık 2026). _t2.py'nin üstüne: prizma, katman grubu, kutu çizgisi, düşen katman.
# Tabandaki katman sarı (konu çizimleri ve Beceri "Katman katman" ile aynı), ayrıtlar en yeşil / boy mor / yükseklik pembe.
import os, runpy
_T = {k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_t2.py")).items() if not k.startswith("__")}
globals().update(_T)
ALTIN = ("#ffe8a3", "#f2c14e", "#b8902a")
EN, BOY, YUK = "#5fd08f", "#b197fc", "#f783ac"
PB = (370, 268)


def kayma(dx, dy): return f"matrix(1,0,0,1,{dx:.1f},{dy:.1f})"


def kupler(I, J, x0, y0, s, k=0, renk=KUP, j0=0, i0=0):
    """k. katmandaki I × J küp (arkadan öne)."""
    out = ""
    for j in range(j0 + J - 1, j0 - 1, -1):
        for i in range(i0, i0 + I):
            f = kup_yuz(i, j, k, x0, y0, s)
            out += poly(f["on"], renk[1]) + poly(f["ust"], renk[0]) + poly(f["yan"], renk[2])
    return out


def grup(id_, ic, A=None, B=None, cls=""):
    """Grup; A/B verilirse afin geçişli (sinif {id: '+b'})."""
    c = (("iz-afin " if A else "") + cls).strip()
    return f"<g id='{id_}'" + (f" class='{c}'" if c else "") + (f" style='--a:{A};--b:{B}'" if A else "") + f">{ic}</g>"


def dusen(id_, I, J, k, x0, y0, s, renk=KUP, yuk=70):
    """Yukarıdan yerine inen katman (başta gizli)."""
    return grup(id_, kupler(I, J, x0, y0, s, k, renk), kayma(0, -yuk), kayma(0, 0), "iz-gizli")


def tel(id_, a, b, c, x, y, cls="", arka=True, sw=2):
    """Kutu çizgisi: a en, b boy (derinlik, piksel; çizimde yarısı), c yükseklik."""
    d = b / 2
    g = (f"<path d='M{x + d:.1f} {y - d:.1f} H{x + a + d:.1f} M{x + d:.1f} {y - d:.1f} V{y - c - d:.1f} M{x + d:.1f} {y - d:.1f} L{x:.1f} {y:.1f}' "
         f"stroke='{SOLUK}' stroke-width='1.5' stroke-dasharray='4 3' fill='none'/>") if arka else ""
    g += (f"<path d='M{x:.1f} {y:.1f} H{x + a:.1f} V{y - c:.1f} H{x:.1f} Z M{x:.1f} {y - c:.1f} L{x + d:.1f} {y - c - d:.1f} H{x + a + d:.1f} L{x + a:.1f} {y - c:.1f} "
          f"M{x + a + d:.1f} {y - c - d:.1f} V{y - d:.1f} L{x + a:.1f} {y:.1f}' stroke='{ACIK}' stroke-width='{sw}' fill='none' stroke-linejoin='round'/>")
    return grup(id_, g, cls=cls)


def yuzler(a, b, c, x, y):
    """Kutunun görünen üç yüzünün köşeleri."""
    d = b / 2
    return {"on": [(x, y), (x + a, y), (x + a, y - c), (x, y - c)], "ust": [(x, y - c), (x + a, y - c), (x + a + d, y - c - d), (x + d, y - c - d)],
            "sag": [(x + a, y), (x + a + d, y - d), (x + a + d, y - c - d), (x + a, y - c)], "taban": [(x, y), (x + a, y), (x + a + d, y - d), (x + d, y - d)]}


def kutu_dolu(a, b, c, x, y, r=("#33406e", "#3f4f86", "#283258")):
    f = yuzler(a, b, c, x, y)
    return poly(f["on"], r[0], ACIK, 2) + poly(f["ust"], r[1], ACIK, 2) + poly(f["sag"], r[2], ACIK, 2)


def olcu(pre, a, b, c, x, y, t, cls="iz-gizli", size=14):
    """Üç ayrıtın renkli çizgisi ve etiketi: {pre}en, {pre}boy, {pre}yuk."""
    d = b / 2
    L = lambda x1, y1, x2, y2, r: f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{r}' stroke-width='5' stroke-linecap='round'/>"
    return (grup(pre + "en", L(x, y, x + a, y, EN) + yazi(None, x + a / 2, y + 19, t[0], EN, size), cls=cls)
            + grup(pre + "boy", L(x + a, y, x + a + d, y - d, BOY) + yazi(None, x + a + d / 2 + 8, y - d / 2 + 12, t[1], BOY, size, hiza="start"), cls=cls)
            + grup(pre + "yuk", L(x, y, x, y - c, YUK) + yazi(None, x - 8, y - c / 2 + 5, t[2], YUK, size, hiza="end"), cls=cls))
