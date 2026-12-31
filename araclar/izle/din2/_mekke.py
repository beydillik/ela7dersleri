"""Din Kültürü 2. dönem (din2) 4. ünite ortak çizimleri (31 Aralık 2026). Kural: Hz. Muhammed, melekler ve sahabe ÇİZİLMEZ; olay mekân, harita, eşya ve yolla anlatılır.
Yüzsüz figürler yalnız adsız Mekkelilerdir. Her çizim merkezi (0,0) = taban ortası; koy(ic, x, y, k) ile yerleştirilir. Harita ve yapılar temsilî, ölçeksizdir."""
import os, runpy
BU = os.path.dirname(os.path.abspath(__file__))
_Y = runpy.run_path(os.path.join(BU, "..", "sos2", "_yonetim.py"))
_H = runpy.run_path(os.path.join(BU, "..", "sos1", "_harita.py"))
koy, g, nesne, sahne, kisi, lbl, bant, T, ok, tikli, halk, kartsvg = (_Y[k] for k in "koy g nesne sahne kisi lbl bant T ok tikli halk kartsvg".split())
kitap, ferman, yaprak, cami, balon, terazi = (_Y[k] for k in "kitap ferman yaprak cami balon terazi".split())
KOYU, SARI, KUM, GOK, GECE = "#1b2340", "#ffd166", "#d9b77c", "#5b94c9", "#1d2a55"

def kabe(): return ("<path d='M-34,0 V-58 H20 L34,-66 V-10 L20,0 Z' fill='#14161f' stroke='#aab4d4' stroke-width='1.6'/><path d='M20,0 V-58 L34,-66 V-10 Z' fill='#262a3a'/><path d='M-34,-48 H20 L34,-56 V-48 L20,-40 H-34 Z' fill='#d4a72c'/>"
                    "<rect x='-2' y='-32' width='13' height='28' fill='#d4a72c'/>")
def tasev(renk="#e8cfa0", isik=False):   # düz damlı taş ev (≈ 52 × 44)
    return (f"<rect x='-26' y='-40' width='52' height='40' fill='{renk}' stroke='{KOYU}' stroke-width='1.3'/><path d='M-28,-40 V-46 H-20 V-42 H-12 V-46 H-4 V-42 H4 V-46 H12 V-42 H20 V-46 H28 V-40 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.1'/>"
            f"<path d='M-7,0 V-17 Q0,-25 7,-17 V0 Z' fill='#6b4a2b' stroke='{KOYU}' stroke-width='.8'/><rect x='-20' y='-31' width='9' height='10' rx='1' fill='{'#ffe58a' if isik else '#5d6f94'}' stroke='{KOYU}' stroke-width='.8'/><rect x='11' y='-31' width='9' height='10' rx='1' fill='{'#ffe58a' if isik else '#5d6f94'}' stroke='{KOYU}' stroke-width='.8'/>")
def buyukev(renk="#dcb98a"):   # toplantı evi (≈ 110 × 74)
    return (f"<rect x='-55' y='-54' width='110' height='54' fill='{renk}' stroke='{KOYU}' stroke-width='1.4'/><path d='M-59,-54 V-64 H-45 V-58 H-31 V-64 H-17 V-58 H-3 V-64 H11 V-58 H25 V-64 H39 V-58 H50 V-64 H59 V-54 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.2'/>"
            + "".join(f"<path d='M{x - 9},0 V-28 Q{x},-42 {x + 9},-28 V0 Z' fill='#6b4a2b' stroke='{KOYU}'/>" for x in (-34, 0, 34)))
def saray():   # Habeş kralının sarayı, temsilî (≈ 120 × 100)
    return (f"<rect x='-44' y='-56' width='88' height='56' fill='#e7d3b0' stroke='{KOYU}' stroke-width='1.4'/>" + "".join(f"<rect x='{x - 11}' y='-78' width='22' height='78' fill='#d9bd8c' stroke='{KOYU}' stroke-width='1.3'/><path d='M{x - 14},-78 L{x},-98 L{x + 14},-78 Z' fill='#a3543c' stroke='{KOYU}'/>" for x in (-50, 50))
            + f"<path d='M-14,0 V-26 Q0,-46 14,-26 V0 Z' fill='#6b4a2b' stroke='{KOYU}'/><path d='M-26,-56 L0,-76 L26,-56 Z' fill='#a3543c' stroke='{KOYU}'/><rect x='-33' y='-44' width='9' height='13' rx='4' fill='#5d6f94'/><rect x='24' y='-44' width='9' height='13' rx='4' fill='#5d6f94'/>")
def deve(yuk="#c0563a"):   # sola bakan yüklü deve (≈ 66 × 52), binici yok
    return (f"<path d='M-14,-18 L-16,0 M-6,-18 L-5,0 M12,-18 L11,0 M20,-19 L22,0' stroke='#9c6b36' stroke-width='4.4' stroke-linecap='round'/><path d='M-18,-24 Q-28,-22 -29,-38 L-24,-39 Q-22,-31 -16,-31 Z' fill='#c08a4a' stroke='{KOYU}' stroke-width='1'/>"
            f"<path d='M-20,-24 Q-16,-34 -6,-32 Q3,-48 12,-32 Q24,-32 25,-22 Q22,-14 4,-14 Q-16,-14 -20,-24 Z' fill='#c08a4a' stroke='{KOYU}' stroke-width='1.1'/><path d='M-38,-39 Q-37,-46 -28,-45 L-23,-41 Q-23,-36 -29,-36 Z' fill='#c08a4a' stroke='{KOYU}' stroke-width='1'/><circle cx='-30' cy='-41.5' r='1.3' fill='{KOYU}'/>"
            f"<path d='M-8,-33 L3,-43 L15,-33 V-22 H-8 Z' fill='{yuk}' stroke='{KOYU}' stroke-width='1'/><path d='M-8,-28 H15' stroke='{SARI}' stroke-width='2'/><path d='M25,-23 Q29,-18 27,-12' stroke='#9c6b36' stroke-width='2' fill='none'/>")
def kafile(): return koy(deve("#c0563a"), -34, 0, .9) + koy(deve("#2f7fb8"), 34, 0, .9)
def hurma(): return ("<path d='M-2,0 Q3,-22 0,-42 H4 Q8,-20 4,0 Z' fill='#8a5a2e' stroke='#5d3c1c' stroke-width='.8'/>" + "".join(f"<path d='M2,-42 Q{x},{y} {x2},{y2}' stroke='#3f8a4f' stroke-width='4.5' fill='none' stroke-linecap='round'/>" for x, y, x2, y2 in ((-10, -58, -22, -42), (-6, -64, -14, -58), (14, -58, 26, -42), (10, -64, 18, -58), (2, -58, 2, -62))) + "<circle cx='-3' cy='-39' r='2.6' fill='#7a3f1d'/><circle cx='7' cy='-39' r='2.6' fill='#7a3f1d'/>")
def dag(w=220, h=170, renk="#a9855a"):   # kayalık dağ, taban ortası
    a, b = w / 2, h
    return (f"<path d='M{-a},0 Q{-a * .62},{-b * .34} {-a * .4},{-b * .62} L{-a * .24},{-b * .74} Q{-a * .08},{-b} {a * .1},{-b * .95} Q{a * .3},{-b * .8} {a * .42},{-b * .55} Q{a * .7},{-b * .28} {a},0 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/>"
            f"<path d='M{-a * .5},{-b * .3} l{a * .12},{-b * .1} l{a * .1},{b * .06} M{a * .3},{-b * .3} l{a * .1},{-b * .12} l{a * .12},{b * .1} M{-a * .02},{-b * .2} l{a * .1},{-b * .08} l{a * .1},{b * .07}' stroke='#7c5c38' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
def magara(isik=False): return (f"<path d='M-24,2 Q-28,-22 -10,-32 Q10,-38 22,-20 Q28,-8 24,2 Z' fill='#7c5c38' stroke='{KOYU}' stroke-width='1.4'/><path d='M-14,2 Q-16,-16 -3,-23 Q10,-24 14,-8 L14,2 Z' fill='{'#ffe58a' if isik else '#241a12'}'/>")
def put(): return f"<rect x='-11' y='-8' width='22' height='8' fill='#7d8494' stroke='{KOYU}'/><path d='M-7,-8 V-30 Q0,-42 7,-30 V-8 Z' fill='#a3a9b8' stroke='{KOYU}' stroke-width='1.2'/><path d='M-3,-26 L2,-20 L-2,-14' stroke='#7d8494' stroke-width='1.6' fill='none'/>"
def fal(): return f"<ellipse cx='0' cy='-4' rx='17' ry='6' fill='#8a5a2e' stroke='{KOYU}'/>" + "".join(f"<path d='M{x},{y} l{d},-22' stroke='#f0dcae' stroke-width='3.4' stroke-linecap='round'/>" for x, y, d in ((-8, -5, -5), (0, -5, 1), (8, -5, 6)))
def kandil(yanik=True): return ((f"<ellipse cx='16' cy='-25' rx='13' ry='15' fill='#ffe58a' fill-opacity='.35'/><path d='M16,-37 Q23,-27 16,-20 Q9,-27 16,-37 Z' fill='#ffb84d'/>" if yanik else "<path d='M16,-20 q-5,-6 0,-11 q5,-5 0,-11' stroke='#c9d3f2' stroke-width='2' fill='none' stroke-linecap='round'/>")
    + f"<path d='M-18,-10 Q-16,0 0,0 Q14,-1 21,-18 H11 Q8,-14 2,-14 H-14 Q-18,-14 -18,-10 Z' fill='#c98f4a' stroke='{KOYU}' stroke-width='1.3'/><circle cx='-20' cy='-9' r='4.5' fill='none' stroke='#c98f4a' stroke-width='3'/>")
def kalem(): return f"<g transform='rotate(28)'><rect x='-3' y='-42' width='7' height='34' rx='2' fill='#c98f4a' stroke='{KOYU}'/><path d='M-3,-8 L.5,2 L4,-8 Z' fill='{KOYU}'/></g>"
def ekmek(): return f"<ellipse cx='0' cy='-3' rx='19' ry='5' fill='#7d8494' stroke='{KOYU}'/><path d='M-15,-5 Q-15,-20 0,-20 Q15,-20 15,-5 Z' fill='#d9a35a' stroke='{KOYU}' stroke-width='1.2'/><path d='M-7,-17 l3,6 M0,-19 l3,7 M7,-17 l2,6' stroke='#a8703a' stroke-width='1.8'/>"
def kapi(): return f"<path d='M-14,0 V-26 Q0,-40 14,-26 V0 Z' fill='#ffe58a' stroke='{KOYU}' stroke-width='1.4'/><path d='M-14,0 V-26 Q-9,-33 -4,-34 V4 Z' fill='#8a5a2e' stroke='{KOYU}' stroke-width='1.2'/>"
def ay(): return "<path d='M6,-16 a17,17 0 1 0 9,27 a14,14 0 0 1 -9,-27 Z' fill='#ffe58a'/>"
def yildiz(L): return "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#fff'/>" for x, y, r in L)
def isinlar(r1=20, r2=30, n=12, renk=SARI):
    import math
    return "".join(f"<path d='M{r1 * math.cos(a):.1f},{r1 * math.sin(a):.1f} L{r2 * math.cos(a):.1f},{r2 * math.sin(a):.1f}' stroke='{renk}' stroke-width='3' stroke-linecap='round'/>" for a in (i * 2 * math.pi / n for i in range(n)))
def ayakizi(x, y, k=1, d=0): return f"<g transform='translate({x} {y}) rotate({d}) scale({k})'><ellipse cx='-4' cy='0' rx='2.6' ry='4.6' fill='#8a6a3c'/><ellipse cx='4' cy='-8' rx='2.6' ry='4.6' fill='#8a6a3c'/></g>"
def cadir(renk="#f4f7ff"): return f"<path d='M-26,0 L0,-34 L26,0 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.4'/><path d='M-7,0 L0,-20 L7,0 Z' fill='#6b4a2b'/>"
def sepet(): return f"<path d='M-15,-14 H15 L11,0 H-11 Z' fill='#b98142' stroke='{KOYU}'/><path d='M-13,-9 H13 M-12,-4 H12' stroke='#8a5a2e'/><circle cx='-7' cy='-16' r='4.5' fill='#e0565b'/><circle cx='2' cy='-18' r='4.5' fill='#e08a3a'/><circle cx='9' cy='-16' r='4.5' fill='#6cc070'/>"
def pazar(): return f"<path d='M-26,0 V-34 M26,0 V-34' stroke='#8a5a2e' stroke-width='3.5'/><path d='M-32,-32 L-24,-46 H24 L32,-32 Z' fill='#e0565b' stroke='{KOYU}'/><path d='M-19,-32 L-14,-46 H-5 L-7,-32 Z M7,-32 L5,-46 H14 L19,-32 Z' fill='#fff'/><rect x='-28' y='-12' width='56' height='12' fill='#b98142' stroke='{KOYU}'/>" + koy(sepet(), -12, -11, .7) + koy(sepet(), 13, -11, .7)
def emanet(): return (f"<rect x='-22' y='-20' width='44' height='20' rx='2' fill='#9c5b2e' stroke='{KOYU}' stroke-width='1.3'/><path d='M-22,-20 Q0,-38 22,-20 Z' fill='#b8743f' stroke='{KOYU}' stroke-width='1.3'/><rect x='-4' y='-22' width='8' height='10' rx='1.5' fill='{SARI}' stroke='{KOYU}' stroke-width='.8'/><path d='M-14,-20 V0 M14,-20 V0' stroke='{SARI}' stroke-width='2'/>")
def ortu(): return f"<path d='M-34,0 Q-38,-9 -32,-14 Q-36,-24 -26,-27 H28 Q36,-24 33,-14 Q38,-8 33,0 Z' fill='#7a5ce0' stroke='{KOYU}' stroke-width='1.3'/><path d='M-32,-14 H33' stroke='{KOYU}' stroke-width='1.2'/><path d='M-24,-20 H24 M-25,-7 H25' stroke='#c3b0ff' stroke-width='2.4' stroke-dasharray='7 6'/>"   # katlanmış örtü (içinde kimse yok)
def bulut(renk="#5c677d"): return f"<path d='M-26,0 a11,11 0 0 1 3,-21 a15,15 0 0 1 28,-4 a12,12 0 0 1 21,12 a8,8 0 0 1 -2,13 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.2'/>"
def kuzey(x, y): return koy(f"<circle r='15' fill='{KOYU}' fill-opacity='.8' stroke='{SARI}'/><path d='M0,-12 L5,6 L0,2 L-5,6 Z' fill='#e0565b'/>", x, y) + f"<text x='{x}' y='{y + 30}' text-anchor='middle' fill='#fff' font-size='13' font-weight='700' stroke='{KOYU}' stroke-width='3' paint-order='stroke'>kuzey</text>"
def nokta(x, y, renk="#fff", r=7): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' stroke='{KOYU}' stroke-width='2'/>"
def e(id_, x, y, ad, boy=14, renk="#fff"): return lbl("e-" + id_, x, y, ad if isinstance(ad, list) else [ad], boy, renk)
def ize(id_, d, renk=SARI, w=5):   # kendini çizen kesintisiz rota (harita yolu)
    return f"<g id='{id_}' class='iz-gizli'><path d='{d}' fill='none' stroke='{KOYU}' stroke-width='{w + 3}' stroke-linecap='round' stroke-linejoin='round' stroke-opacity='.45'/><path class='iz-ciz' pathLength='1' d='{d}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/></g>"
def plaka(x, y, s, w=130, renk=SARI, boy=14): return f"<rect x='{x - w / 2}' y='{y - 17}' width='{w}' height='25' rx='8' fill='{KOYU}' fill-opacity='.92' stroke='{renk}' stroke-width='1.6'/>{T(x, y, s, boy, renk)}"
