"""Sosyal İzle ortak harita ve çizim yardımcıları (u3k1'den; 5 Aralık 2026).
Konu dosyası şöyle yükler:  globals().update(_yukle())  — bkz. u3k2.py. Haritalar sadeleştirilmiştir, ölçekli değildir."""

_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
DENIZ, KARA, KIYI = "#2b5d8e", "#d8c99c", "#7e6f48"
OSM = "#2f9e6e"

# ---------- coğrafya (boylam, enlem; kaba) ----------
KARADENIZ = [(29.05, 41.2), (29.6, 41.17), (31.4, 41.3), (31.8, 41.45), (32.4, 41.75), (33.8, 41.98), (35.15, 42.03), (35.9, 41.7), (36.33, 41.3),
             (37.3, 41.13), (37.9, 41.0), (38.4, 40.92), (39.73, 41.0), (40.5, 41.03), (41.4, 41.4), (41.6, 41.65), (41.67, 42.15), (41.0, 43.0),
             (39.7, 43.6), (39.07, 44.1), (37.8, 44.7), (36.6, 45.2), (35.4, 45.0), (34.0, 44.45), (33.5, 44.6), (32.6, 45.4), (31.8, 46.3),
             (30.75, 46.5), (30.2, 45.8), (29.7, 45.2), (28.8, 44.5), (28.6, 43.8), (28.0, 43.2), (27.8, 42.6), (27.5, 42.45), (27.9, 42.0),
             (28.1, 41.6), (28.6, 41.35)]
MARMARA = [(26.18, 40.05), (26.67, 40.41), (27.1, 40.6), (27.5, 40.97), (28.25, 41.07), (28.98, 41.02), (29.03, 40.98), (29.3, 40.85), (29.92, 40.76),
           (29.5, 40.7), (29.1, 40.43), (28.9, 40.37), (28.0, 40.4), (27.5, 40.4), (26.75, 40.3), (26.4, 40.12), (26.3, 40.0)]
AKDENIZ = [(-5.6, 36.0), (-4.4, 36.7), (-2.0, 36.8), (-1.0, 37.6), (-0.3, 39.5), (0.2, 40.5), (2.2, 41.4), (3.2, 42.3), (3.1, 43.0), (4.0, 43.5),
           (5.4, 43.3), (6.7, 43.5), (7.3, 43.7), (8.9, 44.4), (9.8, 44.1), (10.3, 43.5), (11.0, 42.5), (12.3, 41.8), (13.5, 41.2), (14.25, 40.85),
           (15.6, 40.0), (15.65, 38.2), (16.6, 38.4), (17.1, 39.0), (16.5, 39.7), (17.2, 40.45), (18.5, 40.1), (18.0, 40.6), (16.9, 41.1), (15.9, 41.9),
           (14.7, 42.1), (13.6, 43.6), (12.3, 44.5), (12.3, 45.4), (13.8, 45.6), (14.4, 45.2), (15.2, 44.2), (16.4, 43.5), (18.1, 42.65), (19.0, 42.1),
           (19.4, 41.3), (19.4, 40.4), (20.2, 39.6), (20.7, 38.9), (21.1, 38.3), (21.6, 37.0), (22.1, 36.75), (22.5, 36.4), (23.0, 36.45), (22.8, 37.5),
           (23.7, 37.9), (24.0, 37.7), (24.0, 38.2), (23.9, 38.4), (23.2, 39.0), (22.9, 39.35), (22.6, 40.0), (22.9, 40.6), (23.4, 40.25), (23.9, 40.3),
           (24.4, 40.95), (25.4, 40.95), (25.9, 40.85), (26.1, 40.6), (26.8, 40.62), (26.2, 40.05), (26.3, 40.0), (26.15, 39.5), (26.9, 39.55),
           (26.7, 39.3), (26.95, 39.0), (26.8, 38.6), (27.1, 38.42), (26.3, 38.3), (27.2, 37.9), (27.3, 37.3), (27.4, 37.0), (28.0, 36.95), (28.3, 36.8),
           (28.9, 36.6), (29.1, 36.6), (29.6, 36.2), (30.2, 36.3), (30.55, 36.6), (30.7, 36.88), (31.4, 36.75), (32.0, 36.5), (32.8, 36.03), (33.9, 36.35),
           (34.6, 36.8), (35.4, 36.6), (36.2, 36.6), (35.8, 35.8), (35.9, 35.0), (35.8, 34.4), (35.5, 33.9), (35.2, 33.1), (34.9, 32.4), (34.75, 32.05),
           (34.3, 31.3), (33.0, 31.1), (32.3, 31.25), (31.0, 31.6), (29.9, 31.2), (29.0, 30.9), (27.2, 31.4), (25.2, 31.6), (23.1, 32.6), (21.5, 32.9),
           (20.0, 32.0), (19.5, 30.4), (18.0, 30.8), (15.6, 31.6), (15.0, 32.4), (13.2, 32.9), (11.5, 33.1), (10.1, 33.8), (10.8, 35.5), (11.0, 36.9),
           (10.2, 37.2), (9.8, 37.3), (8.6, 36.9), (6.6, 37.1), (5.1, 36.7), (3.0, 36.8), (1.0, 36.5), (-0.6, 35.7), (-2.0, 35.1), (-4.0, 35.2), (-5.3, 35.9)]
KIZILDENIZ = [(32.55, 29.9), (32.7, 28.0), (33.6, 27.2), (35.0, 24.0), (36.9, 22.0), (37.4, 18.5), (38.6, 17.0), (43.4, 12.6), (43.2, 13.3), (42.7, 15.6),
              (42.0, 17.5), (40.5, 19.8), (39.1, 21.5), (38.1, 24.1), (36.6, 25.8), (35.2, 28.0), (34.95, 29.5), (34.6, 28.6), (34.3, 27.75), (33.6, 28.3)]
BASRA_K = [(48.0, 30.0), (48.0, 29.4), (49.6, 27.0), (50.8, 25.6), (51.6, 25.3), (52.0, 24.0), (54.4, 24.3), (56.0, 26.0), (56.3, 26.6), (54.0, 26.7),
           (51.4, 27.9), (50.0, 29.5), (48.5, 30.2)]
HAZAR = [(48.9, 37.6), (49.4, 38.4), (49.9, 40.4), (49.3, 41.3), (48.0, 42.5), (47.5, 43.0), (47.5, 44.6), (46.9, 44.8), (47.3, 45.6), (48.6, 46.4),
         (51.0, 46.8), (53.0, 45.0), (53.0, 37.0)]
ADALAR = [[(23.5, 35.3), (24.0, 35.55), (25.0, 35.42), (26.3, 35.3), (26.1, 35.0), (24.7, 34.95), (23.6, 35.2)],                 # Girit
          [(32.3, 35.0), (32.9, 35.4), (34.6, 35.7), (33.9, 35.1), (34.0, 34.6), (32.9, 34.6), (32.3, 34.8)],                    # Kıbrıs
          [(12.4, 37.8), (13.4, 38.2), (15.6, 38.25), (15.1, 37.0), (15.1, 36.7), (14.4, 36.8), (12.6, 37.6)],                   # Sicilya
          [(8.4, 39.0), (8.2, 40.9), (9.2, 41.25), (9.8, 40.9), (9.6, 39.1), (9.0, 39.0)],                                       # Sardinya
          [(8.6, 41.9), (8.7, 42.6), (9.4, 43.0), (9.55, 42.1), (9.2, 41.4)],                                                    # Korsika
          [(26.0, 39.1), (26.6, 39.35), (26.6, 39.0), (26.1, 38.95)],                                                            # Midilli
          ]


def gorunum(lon0, lon1, lat0, lat1, x0, x1, y0, y1):
    def p(lon, lat):
        return x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0), y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0)
    return p


def yol_d(P, pts, kapali=True):
    xy = [P(*q) for q in pts]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy) + (" Z" if kapali else "")


def harita(P, kl, deniz_id=False):
    """Kara zemin + denizler + adalar. deniz_id=True → denizler dokunulabilir (data-tik) olur."""
    def deniz(id_, pts):
        t = f" id='{id_}' data-tik='1'" if deniz_id and id_ else ""
        return f"<path{t} d='{yol_d(P, pts)}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='1' stroke-linejoin='round'/>"
    bog = P(29.0, 41.02), P(29.05, 41.2)
    return (f"<clipPath id='{kl}'><rect width='400' height='300' rx='22'/></clipPath>"
            f"<g clip-path='url(#{kl})'><rect width='400' height='300' fill='{KARA}'/>")


def denizler(P, deniz_id=False):
    def deniz(id_, pts):
        t = f" id='{id_}' data-tik='1'" if deniz_id and id_ else ""
        return f"<path{t} d='{yol_d(P, pts)}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='1' stroke-linejoin='round'/>"
    b0, b1 = P(28.99, 41.0), P(29.06, 41.22)
    return (deniz("d-ak", AKDENIZ) + deniz("d-kar", KARADENIZ) + deniz("d-mar", MARMARA) + deniz("", KIZILDENIZ) + deniz("", BASRA_K) + deniz("", HAZAR)
            + f"<path d='M{b0[0]:.1f},{b0[1]:.1f} L{b1[0]:.1f},{b1[1]:.1f}' stroke='{DENIZ}' stroke-width='2.2'/>"
            + "".join(f"<path d='{yol_d(P, a)}' fill='{KARA}' stroke='{KIYI}' stroke-width='.8'/>" for a in ADALAR))


def alan(P, id_, pts, renk=OSM, op=".6", gizli=True, ek=""):
    c = " class='iz-gizli'" if gizli else ""
    return f"<path id='{id_}'{c}{ek} d='{yol_d(P, pts)}' fill='{renk}' fill-opacity='{op}' stroke='{renk}' stroke-width='1.2' stroke-linejoin='round'/>"


def leke(P, id_, lon, lat, rx, ry, renk, op=".7", gizli=True):
    (x, y), (x2, y2) = P(lon, lat), P(lon + rx, lat - ry)
    c = " class='iz-gizli'" if gizli else ""
    return f"<ellipse id='{id_}'{c} cx='{x:.1f}' cy='{y:.1f}' rx='{abs(x2 - x):.1f}' ry='{abs(y2 - y):.1f}' fill='{renk}' fill-opacity='{op}' stroke='#5a4a2a' stroke-width='.8'/>"


def lbl(id_, x, y, satirlar, boy=13, renk="#fff", kalin=True, gizli=True, anc="middle", ara=None):
    ara = ara or boy + 2
    k = " font-weight='700'" if kalin else ""
    c = " class='iz-gizli'" if gizli else ""
    t = "".join(f"<text x='{x:.1f}' y='{y + ara * i:.1f}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{k} stroke='#1b2340' stroke-width='3' "
                f"paint-order='stroke' stroke-linejoin='round'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}'{c}>{t}</g>"


def sehir(P, id_, lon, lat, ad, dx=0, dy=-9, yildiz=False, gizli=True, boy=12, anc="middle"):
    x, y = P(lon, lat)
    c = " class='iz-gizli'" if gizli else ""
    if yildiz:
        pts = " ".join(f"{x + r * __import__('math').cos(__import__('math').radians(a - 90)):.1f},{y + r * __import__('math').sin(__import__('math').radians(a - 90)):.1f}"
                       for i, a in enumerate(range(0, 360, 36)) for r in [(7 if i % 2 == 0 else 3)])
        isr = f"<polygon points='{pts}' fill='#ffd166' stroke='#1b2340' stroke-width='1'/>"
    else:
        isr = f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3.6' fill='#fff' stroke='#1b2340' stroke-width='1.5'/>"
    t = (f"<text x='{x + dx:.1f}' y='{y + dy:.1f}' text-anchor='{anc}' fill='#fff' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
         f"paint-order='stroke' stroke-linejoin='round'>{ad}</text>")
    return f"<g id='{id_}'{c}>{isr}{t}</g>"


def ok(P, id_, pts, renk="#fff", w=2.6, gizli=True):
    """Kesikli, akan ok (iz-akis): yolun yönünde akar; ucunda ok başı."""
    import math
    d = yol_d(P, pts, kapali=False)
    (xa, ya), (xb, yb) = P(*pts[-2]), P(*pts[-1])
    a = math.atan2(yb - ya, xb - xa)
    u = [(xb + 7 * math.cos(a + s * 2.6), yb + 7 * math.sin(a + s * 2.6)) for s in (-1, 1)]
    c = " class='iz-gizli'" if gizli else ""
    return (f"<g id='{id_}'{c}><path class='iz-akis' d='{d}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round'/>"
            f"<path d='M{u[0][0]:.1f},{u[0][1]:.1f} L{xb:.1f},{yb:.1f} L{u[1][0]:.1f},{u[1][1]:.1f}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/></g>")


HUKUMDAR = ["Osman Bey", "Orhan Bey", "I. Murad", "Fatih", "Yavuz", "Kanuni"]


def zaman(aktif, bant=24):
    """Üstte zaman şeridi: hükümdar adları (yüz yok). Önceki adlar beyaz, sonrakiler soluk; aktif sarı vurgulanır (id z<i>)."""
    xs = [36 + i * 65.6 for i in range(6)]
    s = f"<rect width='400' height='{bant}' fill='#1b2340' fill-opacity='.82'/><path d='M20,{bant - 5} L380,{bant - 5}' stroke='#5c6aa0' stroke-width='1.5'/>"
    for i, (x, ad) in enumerate(zip(xs, HUKUMDAR)):
        r = "#fff" if i <= aktif else "#7d8bb8"
        ad2 = "Fatih · 1453" if ad == "Fatih" else ad
        for id_, rr, c in ((f"z{i}", r, ""), (f"zb{i}", "#fff", " class='iz-gizli'")):
            if id_.startswith("zb") and i <= aktif: continue
            s += (f"<g id='{id_}'{c}><circle cx='{x:.1f}' cy='{bant - 5}' r='3' fill='{rr}'/>"
                  f"<text x='{x:.1f}' y='{bant - 10}' text-anchor='middle' fill='{rr}' font-size='10.5' font-weight='700'>{ad2}</text></g>")
    return s


def gemi(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-11,2 L11,2 L7,8 L-7,8 Z' fill='#6b4a2b' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M0,2 L0,-14' stroke='#3d2b1f' stroke-width='1.6'/><path d='M1,-13 L10,-1 L1,-1 Z' fill='#f4f6fb'/><path d='M-1,-11 L-8,-1 L-1,-1 Z' fill='#e9edf7'/></g>")


def sandik(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><rect x='-9' y='-6' width='18' height='12' rx='2' fill='#9c5b2e' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-9,-6 Q0,-13 9,-6' fill='#b8743f' stroke='#1b2340' stroke-width='1'/><rect x='-2' y='-3' width='4' height='5' fill='#ffd166'/></g>")


def kese(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><path d='M-8,-1 C-10,8 10,8 8,-1 C6,-5 3,-6 3,-8 L-3,-8 C-3,-6 -6,-5 -8,-1 Z' fill='#e9c23b' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-4,-8 L4,-8' stroke='#7e5a10' stroke-width='2'/><text x='0' y='4' text-anchor='middle' font-size='8' font-weight='700' fill='#7e5a10'>¤</text></g>")


def figur(x, y, renk, s=1.0, id_=None, gizli=False):
    """Yüzsüz simge figür (ayaklar x, y)."""
    i = f" id='{id_}'" if id_ else ""
    c = " class='iz-gizli'" if gizli else ""
    return (f"<g{i}{c} transform='translate({x} {y}) scale({s})'><path d='M-11,0 Q-12,-24 0,-25 Q12,-24 11,0 Z' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            "<circle cy='-31' r='7.5' fill='#e9cfa8' stroke='#1b2340' stroke-width='1'/><path d='M-7.5,-33 Q0,-43 7.5,-33 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/></g>")


def koy(x, y, id_):
    ev = lambda dx, h: (f"<rect x='{x + dx - 7}' y='{y - h}' width='14' height='{h}' fill='#e9dcb5' stroke='#1b2340' stroke-width='1'/>"
                        f"<path d='M{x + dx - 9},{y - h} L{x + dx},{y - h - 9} L{x + dx + 9},{y - h} Z' fill='#c0563a' stroke='#1b2340' stroke-width='1'/>")
    return f"<g id='{id_}'><ellipse cx='{x}' cy='{y + 2}' rx='30' ry='7' fill='#3e4c85'/>" + ev(-14, 12) + ev(4, 16) + ev(18, 10) + "</g>"


def tik(x, y, id_):
    return (f"<g id='{id_}' class='iz-gizli'><circle cx='{x}' cy='{y}' r='9' fill='{OSM}' stroke='#fff' stroke-width='1.5'/>"
            f"<path d='M{x - 4},{y} L{x - 1},{y + 3.5} L{x + 4.5},{y - 3.5}' stroke='#fff' stroke-width='2.2' fill='none' stroke-linecap='round'/></g>")


