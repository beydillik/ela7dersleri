"""Fen 5. ünite (u5k1–u5k5) ortak çizim yardımcıları (25 Aralık 2026). Çizim dili: proton turuncu "+", nötron gri, elektron mavi "−";
oksijen kırmızı, hidrojen beyaz, karbon koyu gri, sodyum mor, klor yeşil. Renk ve büyüklükler gösterimdir, ölçekli değildir."""
import math

PRO, NOT, ELK = "#ff7a4d", "#aab3c5", "#5aa9ff"
RENK = {"O": "#e5484d", "H": "#f5f6fa", "C": "#555d70", "Na": "#9b6cd6", "Cl": "#3fbf6b", "Fe": "#8a97b1", "Cu": "#d98a4b", "X": "#38bfae"}
CAP = {"O": 15, "H": 10, "C": 13, "Na": 13, "Cl": 17, "Fe": 13, "Cu": 13, "X": 12}
ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
BAS = "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{}'>"
gz = " class='iz-gizli'"


def svg(ad, ic): return BAS.format(ad) + ZEMIN + ic + "</svg>"
def g(id_, ic, acik=False, tik=False, ek=""): return f"<g id='{id_}'{'' if acik else gz}{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}{ek}>{ic}</g>"
def tasi(x, y, ic, o=1): return f"<g transform='translate({x} {y})" + (f" scale({o})" if o != 1 else "") + f"'>{ic}</g>"


def yaz(x, y, t, boy=14, renk="#fff", kalin=False, anc="middle"):
    return f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-family='sans-serif'{' font-weight=' + chr(39) + '700' + chr(39) if kalin else ''}>{t}</text>"


def etk(id_, x, y, satir, hedef=None, bas=None, boy=14, renk="#fff", kalin=True, anc="middle"):
    """Yazı etiketi; hedef verilirse bas noktasından hedefe ince çizgi."""
    satir = [satir] if isinstance(satir, str) else satir
    c = f"<line x1='{bas[0]}' y1='{bas[1]}' x2='{hedef[0]}' y2='{hedef[1]}' stroke='#9fb0e0' stroke-width='1.5'/>" if hedef else ""
    return g(id_, c + "".join(yaz(x, y + 16 * i, s, boy if i == 0 else 12, renk if i == 0 else "#c9d3f2", kalin and i == 0, anc) for i, s in enumerate(satir)))


# ---------- atomun içindeki parçacıklar ----------
def _isaret(r, arti): return f"<path d='M{-r * .5:.1f},0 H{r * .5:.1f}" + (f" M0,{-r * .5:.1f} V{r * .5:.1f}" if arti else "") + f"' stroke='#fff' stroke-width='{max(1.4, r * .2):.1f}' stroke-linecap='round'/>"
def parca(x, y, r, tur):
    c = {"p": PRO, "n": NOT, "e": ELK}[tur]
    return tasi(x, y, f"<circle r='{r}' fill='{c}' stroke='#1b2340' stroke-width='{max(.6, r * .08):.1f}'/><circle cx='{-r * .35:.1f}' cy='{-r * .4:.1f}' r='{r * .2:.1f}' fill='#fff' opacity='.55'/>" + ("" if tur == "n" else _isaret(r, tur == "p")))


def cekirdek(r=10, x=0, y=0):
    """3 proton + 4 nötron: (protonlar, nötronlar) — ayrı gruplara konsun diye ikili döner."""
    d = r * 1.86; yer = [(x + d * math.cos(math.radians(60 * i - 90)), y + d * math.sin(math.radians(60 * i - 90))) for i in range(6)]
    pr = "".join(parca(round(a, 1), round(b, 1), r, "p") for a, b in yer[::2]); ne = parca(x, y, r, "n") + "".join(parca(round(a, 1), round(b, 1), r, "n") for a, b in yer[1::2])
    return pr, ne


def donen(r, acilar, sn, b=7):
    """Çekirdek (0,0) çevresinde yavaşça dönen elektronlar; "−" işareti dik dursun diye her elektron ters yöne döner."""
    an = lambda s: f"<animateTransform attributeName='transform' type='rotate' from='0' to='{s}360' dur='{sn}s' repeatCount='indefinite'/>"
    return "<g>" + "".join(tasi(*nokta(r, a), f"<g>{parca(0, 0, b, 'e')}{an('-')}</g>") for a in acilar) + an("") + "</g>"


def halka(r, renk="#7d9bff", w=2, genis=True):
    return (f"<circle r='{r}' fill='none' stroke='#fff' stroke-opacity='0' stroke-width='24'/>" if genis else "") + f"<circle r='{r}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-dasharray='5 4'/>"


def nokta(r, aci): return round(r * math.cos(math.radians(aci)), 1), round(r * math.sin(math.radians(aci)), 1)
def elektronlar(r, acilar, b=7): return "".join(parca(*nokta(r, a), b, "e") for a in acilar)


# ---------- atom modelleri (0,0 merkezli, yarıçap ≈ 40) ----------
def m_dalton(): return "<circle r='38' fill='#8e9bd8'/><circle r='38' fill='#1b2340' opacity='.12' cx='4' cy='5'/><ellipse cx='-13' cy='-15' rx='11' ry='7' fill='#fff' opacity='.55' transform='rotate(-35 -13 -15)'/>"
UZUM = [(-20, -14), (4, -25), (22, -8), (-6, 0), (15, 17), (-22, 14), (-2, 26)]
def m_kek(): return "<circle r='38' fill='#f0a27e' stroke='#d9764c' stroke-width='2'/>" + "".join(tasi(x, y, "<path d='M-3.5,0 H3.5 M0,-3.5 V3.5' stroke='#a8401a' stroke-width='1.8' stroke-linecap='round'/>") for x, y in ((-30, 2), (-9, -26), (17, -21), (8, -11), (30, 7), (3, 10), (-13, 27)))
def m_uzum(b=5.5): return "".join(parca(x, y, b, "e") for x, y in UZUM)
def m_thomson(): return m_kek() + m_uzum()
def _cek4(): return "".join(parca(x, y, 4.6, t) for x, y, t in ((0, -4.6, "n"), (-4.6, 0, "p"), (4.6, 0, "p"), (0, 4.6, "p")))   # 3 proton (3 elektronla dengeli) + 1 nötron görünür
def m_ruther():
    yol = "".join(f"<ellipse rx='40' ry='14' fill='none' stroke='#9fb0e0' stroke-width='1.4' transform='rotate({a})'/>" for a in (0, 60, 120))
    el = "".join(tasi(round(40 * math.cos(math.radians(a)) * math.cos(t) - 14 * math.sin(math.radians(a)) * math.sin(t), 1), round(40 * math.cos(t) * math.sin(math.radians(a)) + 14 * math.sin(t) * math.cos(math.radians(a)), 1), parca(0, 0, 5, "e")) for a, t in ((0, .5), (60, 2.6), (120, 4.4)))
    return "<circle r='41' fill='#fff' fill-opacity='0'/>" + yol + _cek4() + el
def m_bohr(don=True):
    e1, e2 = elektronlar(21, (20, 200), 4.5), elektronlar(38, (120,), 4.5)
    return "<circle r='41' fill='#fff' fill-opacity='0'/>" + "".join(f"<circle r='{r}' fill='none' stroke='#9fb0e0' stroke-width='1.6'/>" for r in (21, 38)) + _cek4() + (donen(21, (20, 200), 14, 4.5) + donen(38, (120,), 22, 4.5) if don else e1 + e2)
def m_modern():
    import random
    r = random.Random(5); n = []
    for _ in range(170):
        a, d = r.uniform(0, 360), min(40, abs(r.gauss(23, 9))); x, y = nokta(d, a); n.append(f"<circle cx='{x}' cy='{y}' r='1.5' fill='{ELK}' opacity='{.95 - d / 60:.2f}'/>")
    return f"<circle r='40' fill='{ELK}' opacity='.16'/><circle r='28' fill='{ELK}' opacity='.2'/>" + "".join(n) + _cek4()


# ---------- atomlar ve moleküller (0,0 merkezli) ----------
def top(e, x=0, y=0, o=1):
    r = CAP[e] * o
    return tasi(x, y, f"<circle r='{r:.1f}' fill='{RENK[e]}' stroke='{'#c3cad9' if e == 'C' else '#101630'}' stroke-width='{1.3 * min(1, o):.1f}'/><circle cx='{-r * .35:.1f}' cy='{-r * .38:.1f}' r='{r * .22:.1f}' fill='#fff' opacity='{'.95' if e == 'H' else '.5'}'/>")
def O2(o=1): return top("O", -12 * o, 0, o) + top("O", 12 * o, 0, o)
def H2(o=1): return top("H", -8 * o, 0, o) + top("H", 8 * o, 0, o)
def su_h(o=1): return top("H", -15 * o, 10 * o, o) + top("H", 15 * o, 10 * o, o)
def su_o(o=1): return top("O", 0, -4 * o, o)
def SU(o=1): return su_h(o) + su_o(o)
def co_o(o=1): return top("O", -23 * o, 0, o) + top("O", 23 * o, 0, o)
def co_c(o=1): return top("C", 0, 0, o)
def CO2(o=1): return co_o(o) + co_c(o)
def X2(o=1): return top("X", -10 * o, 0, o) + top("X", 10 * o, 0, o)
def izgara(e, s, k, o=1):   # dizili atomlar (metal)
    d = CAP[e] * 1.9 * o
    return "".join(top(e, round((i - (k - 1) / 2) * d, 1), round((j - (s - 1) / 2) * d, 1), o) for j in range(s) for i in range(k))
def tuz(s=3, k=4, o=1):
    d = 24 * o
    return "".join(top("Na" if (i + j) % 2 else "Cl", round((i - (k - 1) / 2) * d, 1), round((j - (s - 1) / 2) * d, 1), o * .8) for j in range(s) for i in range(k))
def kutu(w, h, renk="#7d9bff", dolu="#232e58"): return f"<rect x='{-w / 2}' y='{-h / 2}' width='{w}' height='{h}' rx='12' fill='{dolu}' stroke='{renk}' stroke-width='2'/>"
def ok(x1, y1, x2, y2, renk="#ffd166", w=3):
    a = math.atan2(y2 - y1, x2 - x1); p = [(x2 - 9 * math.cos(a + s), y2 - 9 * math.sin(a + s)) for s in (.5, -.5)]
    return f"<path d='M{x1},{y1} L{x2},{y2} M{p[0][0]:.1f},{p[0][1]:.1f} L{x2},{y2} L{p[1][0]:.1f},{p[1][1]:.1f}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>"
def kayan(id_, ic, a, b):
    """a noktasından b noktasına 1,6 sn'de kayan nesne (sinif {id: "+b"}; aynı adımda birden çok nesne kayabilir)."""
    return f"<g id='{id_}' class='iz-gizli iz-afin' style='--a: translate({a[0]}px, {a[1]}px); --b: translate({b[0]}px, {b[1]}px)'>{ic}</g>"
def yol(id_, d): return f"<path id='{id_}' d='{d}' fill='none' stroke='none'/>"


# ---------- kavram kartı çizimi (120×120) ----------
def kart(ic): return f"<svg viewBox='0 0 120 120' xmlns='http://www.w3.org/2000/svg' role='img'><rect width='120' height='120' rx='22' fill='#1b2340'/>{ic}</svg>"
