# Matematik 2. tema Blok C İzle yardımcıları (u2k6, u2k7; 17 Aralık 2026). _hacim.py'nin üstüne: birim basamakları, ızgaralı blok, su, dereceli kap.
# "Basamak" yalnız birim basamağı ("merdiven" işlem sırasının sözü); virgül için "üç kez kayar" denir. Aşağı/çarp turuncu, yukarı/böl mavi.
import os, runpy
_H = {k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hacim.py")).items() if not k.startswith("__")}
globals().update(_H)
CARP, BOL, SU = "#ffa26b", "#8fc1ff", "#58b4f0"
BX, BW, BY, BH, BALT = 20, 80, 104, 40, 268   # basamaklar: sol, genişlik, ilk basamağın üstü, basamak yüksekliği, taban


def b_ust(n): return BX + n * BW + BW / 2, BY + n * BH


def basamaklar(birimler, pre="b", renk=("#4a5a96", "#42518a", "#3a487c", "#33406e")):
    out = ""
    for n, b in enumerate(birimler):
        x, y = BX + n * BW, BY + n * BH
        out += grup(f"{pre}{n}", f"<rect x='{x}' y='{y}' width='{BW}' height='{BALT - y}' fill='{renk[n]}' stroke='#1b2340' stroke-width='2'/><rect x='{x}' y='{y}' width='{BW}' height='6' fill='{ALTIN[1]}'/>"
                    + yazi(None, x + BW / 2, y + 29, b, ACIK, 19))
    return out


def gecis(pre, t, renk, dy=0):
    """Basamak aralarının etiketi ({pre}1..3): inilen basamağın üstünde."""
    return "".join(yazi(f"{pre}{n}", b_ust(n)[0] + 4, b_ust(n)[1] - 44 + dy, t, renk, 14, "iz-gizli") for n in (1, 2, 3))


def hop(id_, a, b):
    """Pisi'nin bir basamaktan ötekine sıçraması (yay)."""
    (x1, y1), (x2, y2) = b_ust(a), b_ust(b)
    return kay(id_, x1, y1 - 17, x2, y2 - 17, (x1 + x2) / 2, min(y1, y2) - 62)


def blok(I, J, K, x, y, s, r=KUP):
    """I × J × K eş küpün görünen yüzleri (ızgara çizgili; küpleri tek tek çizmez)."""
    f = yuzler(I * s, J * s, K * s, x, y); d = J * s / 2
    g = poly(f["on"], r[1]) + poly(f["ust"], r[0]) + poly(f["sag"], r[2]); p = ""
    for i in range(1, I): p += f"M{x + i * s:.1f} {y:.1f} V{y - K * s:.1f} L{x + i * s + d:.1f} {y - K * s - d:.1f} "
    for k in range(1, K): p += f"M{x:.1f} {y - k * s:.1f} H{x + I * s:.1f} L{x + I * s + d:.1f} {y - k * s - d:.1f} "
    for j in range(1, J): p += f"M{x + j * s / 2:.1f} {y - K * s - j * s / 2:.1f} H{x + I * s + j * s / 2:.1f} V{y - j * s / 2:.1f} "
    return g + f"<path d='{p.strip()}' stroke='#1b2340' stroke-width='1' fill='none'/>"
