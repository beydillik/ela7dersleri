# Matematik 2. tema İzle yardımcıları (u2k1, u2k2; 10 Aralık 2026). Görsel dil t2_cizim.py ile aynı: eğik izdüşüm (i sağa, j arkaya: sağ-yukarı
# çapraz yarı ölçek, k yukarı), küp yüzleri üst/ön/yan, açınımda eş yüz renkleri (üst-alt sarı, ön-arka mavi, sağ-sol pembe).
# Afin geçiş: <rect class='iz-afin' style='--a:matrix(…);--b:matrix(…)'> birim kareyi a'dan b'ye taşır (defter.css .iz-afin; sinif {id: "+b"}).
KUP = ("#9fe6cf", "#4fc3a1", "#2f8f73")
YUZ = ("#ffd166", "#6fb3ff", "#ff8fab")
TEAL, SOLUK, ACIK, SARI = "#4fc3a1", "#9aa3bf", "#f5f6fa", "#f2c14e"
FONT = "font-family='Lexend, Baloo 2, sans-serif' font-weight='800'"

PISI_IC = ("<circle cx='32' cy='32' r='32' fill='#1f9e8f'/><path d='M14 30 L12 10 L27 21z M50 30 L52 10 L37 21z' fill='#f2a65a'/>"
           "<path d='M15.5 26 L14.5 14 L23.5 21z M48.5 26 L49.5 14 L40.5 21z' fill='#ffd7b0'/><ellipse cx='32' cy='36' rx='20' ry='18' fill='#f2a65a'/>"
           "<path d='M24 20 q2 4 0 7 M32 18 v7 M40 20 q-2 4 0 7' stroke='#d9803a' stroke-width='2.2' fill='none' stroke-linecap='round'/>"
           "<ellipse cx='32' cy='43' rx='11' ry='8' fill='#fff3e6'/><circle cx='24.5' cy='34' r='4.6' fill='#fff'/><circle cx='39.5' cy='34' r='4.6' fill='#fff'/>"
           "<circle cx='25.3' cy='34.6' r='2.6' fill='#16302c'/><circle cx='38.7' cy='34.6' r='2.6' fill='#16302c'/><circle cx='26.1' cy='33.6' r='.9' fill='#fff'/>"
           "<circle cx='39.5' cy='33.6' r='.9' fill='#fff'/><path d='M29.8 40 h4.4 l-2.2 2.6z' fill='#e8590c'/>"
           "<path d='M32 42.6 v2 M32 44.6 q-3 2.4 -5.5 .6 M32 44.6 q3 2.4 5.5 .6' stroke='#16302c' stroke-width='1.4' fill='none' stroke-linecap='round'/>"
           "<path d='M8 40 h11 M8 44 h11 M45 40 h11 M45 44 h11' stroke='#fff3e6' stroke-width='1.3' stroke-linecap='round'/>")


def pisi(x, y):
    return f"<g id='pisi' transform='translate({x:.0f} {y:.0f})'><g transform='translate(-17 -17) scale(.53)'>{PISI_IC}</g></g>"


def kay(id_, x1, y1, x2, y2, cx=None, cy=None):
    cx = (x1 + x2) / 2 if cx is None else cx
    cy = (y1 + y2) / 2 if cy is None else cy
    return f"<path id='{id_}' d='M{x1:.0f},{y1:.0f} Q{cx:.0f},{cy:.0f} {x2:.0f},{y2:.0f}' fill='none' stroke='none'/>"


def svg(etiket, ic):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{etiket}' data-robot='ic'>"
            "<rect width='400' height='300' rx='22' fill='#1b2340'/>" + ic + "</svg>")


def ad(s, **k):
    a = {"s": s}
    for x in ("ac", "kapa", "vurgu"):
        if k.get(x): a[x] = list(k[x])
    if k.get("sinif"): a["sinif"] = k["sinif"]
    if k.get("yol"): a["yol"] = {"n": "pisi", "p": list(k["yol"])}
    return a


def yazi(id_, x, y, t, fill=ACIK, size=14, cls="", hiza="middle"):
    i = f" id='{id_}'" if id_ else ""
    c = f" class='{cls}'" if cls else ""
    return f"<text{i}{c} x='{x:.1f}' y='{y:.1f}' text-anchor='{hiza}' {FONT} font-size='{size}' fill='{fill}'>{t}</text>"


def poly(pts, fill, stroke="#1b2340", sw=1.6, ek=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f"<polygon points='{p}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round'{ek}/>"


def mat(a, b, c, d, e, f):
    return f"matrix({a:.2f},{b:.2f},{c:.2f},{d:.2f},{e:.1f},{f:.1f})"


def afin(id_, A, B, fill, cls="", sw=1.6, ek=""):
    """Birim kare: A (başlangıç) → B (sonuç) matrisleri. cls: iz-gizli vb."""
    i = f" id='{id_}'" if id_ else ""
    return (f"<rect{i} class='iz-afin{' ' + cls if cls else ''}' style='--a:{A};--b:{B}' width='1' height='1' fill='{fill}' stroke='#1b2340' "
            f"stroke-width='{sw}' vector-effect='non-scaling-stroke'{ek}/>")


# ---------- Eş küp yapıları: h[j][i] (j = 0 en önde), kuleler yerden ----------
def kupler_listesi(h):
    return [(i, j, k) for j, sat in enumerate(h) for i, n in enumerate(sat) for k in range(n)]


def kup_yuz(i, j, k, x0, y0, s):
    d = s / 2
    x, y = x0 + i * s + j * d, y0 - k * s - j * d
    return {"on": [(x, y), (x + s, y), (x + s, y - s), (x, y - s)],
            "ust": [(x, y - s), (x + s, y - s), (x + s + d, y - s - d), (x + d, y - s - d)],
            "yan": [(x + s, y), (x + s + d, y - d), (x + s + d, y - s - d), (x + s, y - s)], "x": x, "y": y}


def m_on(i, j, k, x0, y0, s):
    f = kup_yuz(i, j, k, x0, y0, s); return mat(s, 0, 0, -s, f["x"], f["y"])


def m_ust(i, j, k, x0, y0, s):
    f = kup_yuz(i, j, k, x0, y0, s); return mat(s, 0, s / 2, -s / 2, f["x"], f["y"] - s)


def m_yan(i, j, k, x0, y0, s):
    f = kup_yuz(i, j, k, x0, y0, s); return mat(s / 2, -s / 2, 0, -s, f["x"] + s, f["y"])


def m_hucre(c, r, gx, gy, g):
    """Görünüm karesi (c, r): (gx, gy) ızgaranın sol-alt köşesi, r = 0 en alt."""
    return mat(g, 0, 0, -g, gx + c * g, gy - r * g)


def yapi(h, x0, y0, s, pre="c", sira_grup=None):
    """Küpler arkadan öne, alttan üste, soldan sağa çizilir. Her küp <g id='{pre}{i}{j}{k}'>. sira_grup: {j: grup id} (sırayı ayrı grup yapar)."""
    K = sorted(kupler_listesi(h), key=lambda c: (-c[1], c[2], c[0]))
    out, acik = "", None
    for i, j, k in K:
        if sira_grup is not None and acik != j:
            if acik is not None and acik in sira_grup: out += "</g>"
            if j in sira_grup: out += f"<g id='{sira_grup[j]}'>"
            acik = j
        f = kup_yuz(i, j, k, x0, y0, s)
        out += f"<g id='{pre}{i}{j}{k}'>" + poly(f["on"], KUP[1]) + poly(f["ust"], KUP[0]) + poly(f["yan"], KUP[2]) + "</g>"
    if sira_grup is not None and acik in sira_grup: out += "</g>"
    return out


def gor(h, yon):
    """Görünüm kareleri {(c, r)} (u2k1 s. 121–122): ön (i, k); arka önün aynası; sağ (j, k) ön taraf solda; üst (i, j) ön taraf aşağıda; alt üstün yatay aynası."""
    I, J = len(h[0]), len(h)
    if yon in ("on", "arka"):
        C = {(i if yon == "on" else I - 1 - i, r) for i in range(I) for r in range(max(h[j][i] for j in range(J)))}
    elif yon in ("sag", "sol"):
        C = {(j if yon == "sag" else J - 1 - j, r) for j in range(J) for r in range(max(h[j]))}
    else:
        C = {(i, j if yon == "ust" else J - 1 - j) for j in range(J) for i in range(I) if h[j][i]}
    mc, mr = min(c for c, _ in C), min(r for _, r in C)
    return frozenset((c - mc, r - mr) for c, r in C)


def izgara(C, gx, gy, g, renk=TEAL, id_=None, cls="", tik=False):
    i = f" id='{id_}'" if id_ else ""
    c = f" class='{cls}'" if cls else ""
    t = " data-tik='1'" if tik else ""
    ic = "".join(f"<rect x='{gx + cc * g:.1f}' y='{gy - (r + 1) * g:.1f}' width='{g}' height='{g}' fill='{renk}' stroke='#1b2340' stroke-width='1.6'/>" for cc, r in sorted(C))
    if tik:   # dokunma alanı: ızgaranın kutusu
        w = (max(cc for cc, _ in C) + 1) * g; hh = (max(r for _, r in C) + 1) * g
        ic = f"<rect x='{gx - 6:.1f}' y='{gy - hh - 6:.1f}' width='{w + 12:.1f}' height='{hh + 12:.1f}' rx='8' fill='#ffffff' fill-opacity='0.04' stroke='#3a4570' stroke-width='1.5'/>" + ic
    return f"<g{i}{c}{t}>{ic}</g>"


def izgara_orta(C, cx, gy, g, **k):
    w = (max(c for c, _ in C) + 1) * g
    return izgara(C, cx - w / 2, gy, g, **k)


def ok(id_, x1, y1, x2, y2, renk=SARI, cls="", tik=False):
    """Bakış oku (x1, y1) → (x2, y2); tik: dokunulabilir (geniş görünmez alanla)."""
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 9
    p1 = (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)); p2 = (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))
    c = f" class='{cls}'" if cls else ""
    t = " data-tik='1'" if tik else ""
    alan = (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='#ffffff' stroke-opacity='0.01' stroke-width='22' stroke-linecap='round'/>" if tik else "")
    return (f"<g id='{id_}'{c}{t}>{alan}<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{renk}' stroke-width='4' stroke-linecap='round'/>"
            f"<polygon points='{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}' fill='{renk}'/></g>")
