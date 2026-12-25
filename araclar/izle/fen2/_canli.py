# Fen 2. dönem 7. ünite ortak çizimleri: canlılar (merkez 0,0; yaklaşık 60 × 52; hayvanlar sola bakar), oklar, yazılar (25 Aralık 2026)
SARI, YES, KIR, MAVI, MOR, SOLUK = "#ffd166", "#7be0a8", "#ff8f7d", "#8cc4ff", "#c48bff", "#c9d3f2"
KOYU = "#1b2340"


def svg(ad, ic):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'>"
            f"<rect width='400' height='300' rx='22' fill='{KOYU}'/>{ic}</svg>")


def T(x, y, s, boy=14, renk="#fff", anc="middle"):
    return f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700'>{s}</text>"


def g(id_, ic, gizli=True, tik=False):
    return f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}>{ic}</g>"


def koy(ic, x, y, k=1, ters=False):
    return f"<g transform='translate({x} {y}) scale({-k if ters else k} {k})'>{ic}</g>"


def daire(ic, x, y, r=38, k=1, zemin="#2a3a70", cizgi="#7d9bff"):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{zemin}' stroke='{cizgi}' stroke-width='1.5'/>" + koy(ic, x, y, k)


def ok(x1, y1, x2, y2, renk=SARI, kal=4):
    """Düz ok; ucu (x2, y2)."""
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; u, v = (x2 - x1) / L, (y2 - y1) / L; b = kal * 3
    p = lambda a, c: f"{round(x2 - u * a - v * c, 1)} {round(y2 - v * a + u * c, 1)}"
    return (f"<path d='M{x1} {y1} L{p(b * .8, 0)}' stroke='{renk}' stroke-width='{kal}' stroke-linecap='round' fill='none'/>"
            f"<path d='M{x2} {y2} L{p(b, b * .62)} L{p(b, -b * .62)} Z' fill='{renk}'/>")


def _g(x, y, r=2.2): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='#141a30'/><circle cx='{x - r * .3:.1f}' cy='{y - r * .3:.1f}' r='{r * .35:.1f}' fill='#fff'/>"
def _c(d, renk, w=3): return f"<path d='{d}' stroke='{renk}' stroke-width='{w}' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
def _d(d, renk): return f"<path d='{d}' fill='{renk}'/>"
def _e(x, y, a, b, renk, don=0): return f"<ellipse cx='{x}' cy='{y}' rx='{a}' ry='{b}' fill='{renk}'" + (f" transform='rotate({don} {x} {y})'" if don else "") + "/>"


OT = _d("M-20 24 Q-24 2 -28 -8 Q-14 2 -12 24Z M-10 24 Q-12 -6 -18 -22 Q0 -6 0 24Z M-2 24 Q0 -12 6 -28 Q12 -8 8 24Z M8 24 Q12 0 24 -14 Q22 6 18 24Z", "#57c46a") + _d("M-14 24 Q-12 8 -6 0 Q-4 12 -4 24Z M4 24 Q8 8 14 2 Q14 14 12 24Z", "#8ee08f") + _e(0, 24, 26, 3.5, "#3a7d46")
YAPRAK = _d("M-28 14 Q-26 -22 26 -22 Q30 18 -14 20 Q-20 20 -28 14Z", "#57c46a") + _c("M-30 22 Q-8 8 20 -16 M-12 9 L-12 -6 M-2 2 L0 -12 M-6 5 L8 10 M6 -4 L18 0", "#2f8a45", 2.2)
YONCA = _c("M0 26 Q2 10 0 0 M0 26 Q-12 18 -14 8", "#3f9c52", 3) + "".join(_e(x, y, 10, 9, r) for x, y, r in ((-9, -10, "#57c46a"), (9, -10, "#4db862"), (0, 2, "#6fd37f"), (-18, 6, "#57c46a"), (-10, 10, "#4db862"))) + _c("M-9 -10 L0 -4 L9 -10 M0 -4 V4", "#c9f2cf", 1.5)
DOMATES = _e(0, 4, 25, 21, "#e5484d") + _e(-9, -4, 6, 4, "#ff8a8a", -25) + _d("M0 -14 L-14 -18 L-6 -11 L-10 -3 L0 -9 L10 -3 L6 -11 L14 -18Z", "#46a758") + _c("M0 -14 Q0 -22 5 -25", "#46a758", 3)
MISIR = _d("M-4 26 Q-24 8 -14 -14 Q-6 4 0 26Z M4 26 Q24 8 14 -14 Q6 4 0 26Z", "#4db862") + _d("M-10 14 Q-13 -18 0 -28 Q13 -18 10 14 Q0 22 -10 14Z", "#ffcf4a") + "".join(f"<circle cx='{x}' cy='{y}' r='2' fill='#e0a21c'/>" for y in range(-18, 14, 6) for x in (-5, 0, 5)) + _d("M-2 26 Q-18 14 -13 2 Q-2 10 0 26Z M2 26 Q18 14 13 2 Q2 10 0 26Z", "#6fd37f")
TIRTIL = "".join(f"<circle cx='{x}' cy='{y}' r='9' fill='{r}'/>" + _c(f"M{x} {y + 8} V{y + 13}", "#4c8a2f", 2.5) for x, y, r in ((24, 6, "#7cc04b"), (13, 1, "#a5dc6e"), (1, -1, "#7cc04b"), (-10, 2, "#a5dc6e"))) + "<circle cx='-21' cy='2' r='11' fill='#7cc04b'/>" + _c("M-26 -8 Q-28 -16 -33 -17 M-18 -9 Q-17 -17 -12 -19", "#4c8a2f", 2) + _g(-25, 0) + _c("M-28 7 Q-24 10 -20 7", KOYU, 1.6)
KURT = "".join(f"<circle cx='{x}' cy='{y}' r='7.5' fill='{r}'/>" for x, y, r in ((24, 4, "#e8c9a0"), (15, -1, "#d9b07c"), (5, -2, "#e8c9a0"), (-5, 1, "#d9b07c"), (-14, 4, "#e8c9a0"))) + "<circle cx='-23' cy='4' r='8.5' fill='#8a5a34'/>" + _g(-26, 2) + "".join(f"<circle cx='{x}' cy='{y}' r='1.3' fill='#8a5a34'/>" for x, y in ((24, 1), (15, -4), (5, -5), (-5, -2), (-14, 1)))
CEKIRGE = _c("M6 6 L18 -16 L28 18 M-2 8 L-8 20 M-10 7 L-18 19", "#4d8f2c", 3) + _d("M-26 -2 Q-24 -10 -14 -9 L26 0 Q28 5 22 7 L-14 10 Q-26 10 -26 -2Z", "#86c94a") + _d("M-10 -8 Q10 -12 30 0 L-6 3Z", "#a9e06e") + _c("M-24 -7 Q-26 -20 -14 -25 M-21 -8 Q-20 -18 -6 -21", "#4d8f2c", 1.8) + _g(-20, -2) + _c("M0 6 L16 -12", "#6cae37", 4.5)


def _kus(govde, gogus, gaga, kuyruk="#6b4a30", ayak="#e09a3a"):
    return (_c("M-2 18 V26 M6 18 V26", ayak, 2) + _d("M14 0 L34 -8 L32 2 L16 10Z", kuyruk) + _e(2, 4, 19, 15, govde) + _e(-5, 9, 12, 9.5, gogus) + f"<circle cx='-14' cy='-9' r='11' fill='{govde}'/>"
            + _d("M-24 -11 L-34 -6 L-23 -4Z", gaga) + _g(-17, -11) + _d("M-2 -2 Q14 -6 20 6 Q8 14 -2 8Z", kuyruk))


SERCE = _kus("#a9744a", "#ead7bd", "#4a3a30") + _d("M-22 -16 Q-14 -24 -4 -14 Q-12 -14 -22 -16Z", "#7a4c2c")
KUS = _kus("#4f9be0", "#ffd9b0", "#f2a93b", "#2f6fb4")


def _yirtici(govde, gogus, koyu):
    return (_d("M8 14 L22 30 L30 20 L18 4Z", koyu) + _d("M-12 -8 Q4 -22 18 -2 Q26 14 14 22 Q-8 26 -12 4Z", govde) + _d("M-12 0 Q-4 -4 2 6 Q4 18 -2 22 Q-12 18 -12 0Z", gogus) + "".join(_c(f"M-8 {y} l3 3 M-2 {y + 2} l3 3", koyu, 1.6) for y in (6, 13))
            + f"<circle cx='-10' cy='-14' r='11' fill='{koyu}'/>" + _d("M-19 -18 Q-32 -18 -29 -5 Q-26 -10 -18 -10Z", "#ffc53d") + _g(-13, -15, 2.4) + _c("M-18 -20 L-8 -18", KOYU, 2) + _d("M2 -6 Q24 -8 24 20 Q10 18 2 -6Z", koyu) + _c("M-6 22 l-3 6 M0 23 l0 6 M5 22 l3 6", "#ffc53d", 2.5))


SAHIN = _yirtici("#a5713f", "#f1dfc2", "#7a4e28")
KARTAL = _yirtici("#6b4a30", "#8a6444", "#4b3220").replace("r='11' fill='#4b3220'", "r='11' fill='#f5f1e6'")
GOKDOGAN = _yirtici("#6f86a6", "#f2f0e8", "#465a78")
LEYLEK = _c("M4 8 V28 M10 8 V28", "#ff7a4d", 2.2) + _d("M-8 0 Q8 -12 32 6 Q14 16 -4 10Z", "#fff") + _d("M8 -2 Q24 -4 34 8 Q20 12 10 8Z", "#30363f") + _c("M-6 4 Q-16 -6 -10 -20", "#fff", 7) + "<circle cx='-11' cy='-22' r='6.5' fill='#fff'/>" + _d("M-16 -24 L-37 -16 L-15 -18Z", "#ff7a4d") + _g(-13, -23, 1.7)
TILKI = _d("M16 6 Q38 8 34 -16 Q24 -10 18 -4Z", "#e8762c") + _d("M34 -16 Q37 -6 32 -1 Q28 -8 34 -16Z", "#fff") + _e(6, 8, 18, 11, "#e8762c") + _c("M-6 14 V25 M2 17 V25 M12 17 V25 M19 14 V25", "#5b3420", 4) + _d("M-26 -22 L-20 -10 L-30 -4 L-36 4 Q-22 14 -10 6 L-2 -4 L-4 -22 L-13 -13Z", "#f08a3e") + _d("M-36 4 Q-24 14 -10 6 Q-18 2 -24 1Z", "#fff") + "<circle cx='-35' cy='4' r='2.6' fill='#141a30'/>" + _g(-20, -4)
TAVSAN = "<circle cx='23' cy='10' r='6' fill='#fff'/>" + _e(8, 9, 17, 13, "#b9a28c") + _e(-7, -21, 4, 12, "#b9a28c", -8) + _e(0, -20, 4, 12, "#cdb8a4", 12) + _e(-7, -20, 1.8, 8, "#f3b6b6", -8) + "<circle cx='-10' cy='-3' r='11' fill='#c7b19b'/>" + _g(-14, -5) + "<circle cx='-21' cy='-1' r='1.8' fill='#e58a8a'/>" + _e(12, 20, 11, 4.5, "#c7b19b") + _e(-5, 20, 7, 3.5, "#c7b19b")
FARE = _c("M20 10 Q34 14 33 0", "#e3a9a9", 2.4) + _e(4, 7, 19, 11.5, "#9aa3b5") + _d("M-8 -2 Q-26 0 -30 10 Q-18 18 -4 14Z", "#aab3c5") + "<circle cx='-6' cy='-6' r='8' fill='#aab3c5'/><circle cx='-6' cy='-6' r='4.6' fill='#f0b7b7'/><circle cx='-30' cy='9' r='2.2' fill='#e58a8a'/>" + _g(-19, 6, 1.9) + _c("M-6 18 V21 M12 17 V21", "#e3a9a9", 3)
YILAN = _c("M30 16 Q18 26 12 12 Q6 -4 -2 10 Q-10 24 -14 4 L-14 -8", "#5fae57", 9) + _c("M30 16 Q18 26 12 12 Q6 -4 -2 10 Q-10 24 -14 4", "#d6e67a", 1.8).replace("fill='none'", "fill='none' stroke-dasharray='4 5'") + _e(-19, -13, 12, 8.5, "#6dc064") + _g(-22, -15) + _c("M-31 -11 L-37 -10 M-37 -10 l-3 -3 M-37 -10 l-3 2", "#ff6b6b", 1.6)
KIRPI = _d("M-14 14 L-16 2 L-19 -6 L-10 -6 L-12 -16 L-2 -11 L0 -22 L7 -12 L15 -19 L17 -8 L27 -9 L23 0 L32 4 L25 9 L30 16Z", "#7a5638") + _c("M-6 0 l-3 -6 M4 -2 l0 -7 M13 0 l3 -7 M20 6 l5 -5 M-2 8 l-2 -5 M9 8 l1 -6", "#b48a63", 1.8) + _d("M-10 -4 Q-24 0 -34 9 Q-28 16 -10 16 Q-4 6 -10 -4Z", "#e9c9a3") + "<circle cx='-34' cy='8' r='2.8' fill='#141a30'/>" + _g(-20, 5) + _c("M-10 17 V21 M4 16 V21 M18 16 V21", "#c79f75", 3.5)
KUZU = _c("M-4 14 V26 M4 16 V26 M14 16 V26 M20 14 V26", "#4a4f5c", 3.5) + "".join(f"<circle cx='{x}' cy='{y}' r='9' fill='#f5f1e8'/>" for x, y in ((-4, -2), (6, -7), (17, -5), (24, 3), (18, 11), (7, 12), (-4, 9), (8, 2))) + _e(-17, -4, 9, 11, "#5c5560", 14) + _e(-8, -11, 7, 3.5, "#5c5560", -20) + "<circle cx='-14' cy='-14' r='6' fill='#f5f1e8'/>" + "<circle cx='-20' cy='-5' r='2.8' fill='#fff'/><circle cx='-20.6' cy='-5' r='1.5' fill='#141a30'/>"
COCUK = _d("M-17 28 Q-17 8 0 8 Q17 8 17 28Z", "#7d6bff") + "<circle cx='0' cy='-6' r='15' fill='#f3c9a5'/>" + _d("M-17 0 Q-20 -25 0 -25 Q20 -25 17 0 Q14 -12 4 -14 Q-8 -14 -14 -6Z", "#5a3825") + _e(-18, 2, 4.5, 10, "#5a3825") + _e(18, 2, 4.5, 10, "#5a3825") + "<circle cx='-5' cy='-5' r='1.9' fill='#141a30'/><circle cx='5' cy='-5' r='1.9' fill='#141a30'/>" + _c("M-5 1 Q0 6 5 1", "#a5522f", 1.8)
MANTAR = _d("M-6 24 Q-4 10 -7 2 H7 Q4 10 7 24Z", "#f3e4cd") + _d("M-24 4 Q-22 -20 0 -20 Q22 -20 24 4 Q0 10 -24 4Z", "#d9583f") + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#fff'/>" for x, y, r in ((-11, -6, 4), (3, -12, 3.4), (13, -2, 3.6), (-1, 0, 2.4))) + _d("M14 24 Q15 17 13 13 H21 Q19 17 20 24Z", "#f3e4cd") + _d("M7 14 Q9 5 17 5 Q25 5 27 14Z", "#e98a5a")
BAKTERI = "".join(f"<g transform='translate({x} {y}) rotate({d})'><rect x='-10' y='-5' width='20' height='10' rx='5' fill='{r}'/>" + _c("M10 0 q4 -4 7 0 q3 4 6 0 M-5 -5 v-4 M0 -5 v-4 M5 -5 v-4 M-5 5 v4 M0 5 v4 M5 5 v4", r, 1.3) + "<circle cx='-4' r='1.6' fill='#fff' opacity='.8'/></g>" for x, y, d, r in ((-10, -9, 20, "#7be0a8"), (8, 4, -30, "#8cc4ff"), (-12, 14, 5, "#c48bff")))
GUNES = "".join(f"<path d='M0 -25 V-33' stroke='#ffd166' stroke-width='4' stroke-linecap='round' transform='rotate({a})'/>" for a in range(0, 360, 45)) + "<circle r='19' fill='#ffd166'/><circle r='14' fill='#ffe08a'/>"
KALINTI = _d("M-28 14 Q-26 0 -10 2 Q-8 14 -28 14Z", "#a9743f") + _c("M-27 13 L-13 5", "#6e4724", 1.5) + _d("M2 14 Q2 -2 18 -4 Q20 12 2 14Z", "#c48a3f") + _c("M3 13 L15 0", "#7c5423", 1.5) + _d("M-12 18 Q-8 10 0 14 Q8 12 10 19Z", "#6b4a30")
