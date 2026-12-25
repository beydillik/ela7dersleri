# Sosyal u3k1 — Osmanlı'nın Kuruluşu, Büyümesi ve Cihan Devleti Anlayışı · İzle verisi (kitap s. 86–93)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 86: 26 Ağustos 1071 Malazgirt Savaşı; öncesi/sonrası haritaları (Harita 3.1, 3.2), savaştan sonra Anadolu'da kurulan Türk beylikleri.
#   s. 87: "Bir beyliğin kurulduğu yer, o beyliğin gelişmesini ve güçlenmesini doğrudan etkileyen önemli unsurlardan biridir."
#          Türkiye Selçuklu Devleti'nin zayıflamasıyla XIII. yüzyılda Anadolu'nun farklı bölgelerinde birçok Türk beyliği.
#   s. 88: Osman Bey: Anadolu'nun kuzeybatısında Söğüt ve çevresi, Doğu Roma İmparatorluğu sınırındaki fetihlerle büyüme, temelleri atıldı.
#   s. 89: Orhan Bey (Bursa başkent; İznik, İzmit; Marmara Denizi'ne kadar; Karesioğulları → denizcilik; Rumeli'ye geçiş, Avrupa'daki ilk fetihler;
#          teşkilatlanma: askerî, eğitim, ekonomik), I. Murad (Balkanlar, Avrupa'nın içlerine; Edirne başkent → Rumeli'deki hâkimiyet;
#          çeyiz ve satın alma → Anadolu'da siyasi birlik; askerî, idari, siyasi gelişmeler), Fatih (1453 İstanbul başkent; siyasi, askerî, ekonomik güç;
#          Balkanlar ve Anadolu'da fetihler), Yavuz (doğu ve güney; Orta Doğu ve Kuzey Afrika; Mısır → kutsal topraklar, önemli ticaret yollarının denetimi),
#          Kanuni (Avrupa, Asya, Afrika; Akdeniz'de ve ticaret yollarında etkinlik; en güçlü dönemlerinden biri).
#   s. 93: Bilgi Kutusu (cihan devleti tanımı; İslamiyet'ten önce adalet ve düzen — Türk Cihan Hâkimiyeti Mefkûresi; sonra İslam dinini yayma düşüncesi;
#          Osmanlı bu anlayışı devam ettirdi), merkezî otorite metni (hükümdar önemli yetki; görevliler ve kurumlar kararları farklı bölgelerde uygular;
#          devlet işleri doğru ve düzenli; kısa sürede büyüdü, uzun yıllar ayakta kaldı).
# Bilerek alınmayanlar (Kemal'in onayı, 5 Aralık 2026): GZFT formu (s. 87), soru kartları ve araştırma raporu (s. 90–91), İnalcık alıntısı (s. 93),
#   tarih bilinci ve Malazgirt parkı haberi (s. 92; "Tarih Bilinci ve Millî Kimlik" kartının karesi 1. bölümün Malazgirt karesi, klip yok).
# Kitap dışı basitleştirmeler:
#   Haritalar sadeleştirilmiştir, ölçekli değildir; sınırlar dönemi kabaca gösterir (anlatımda "kabaca gösteriyoruz" denir). Beylik lekelerine ad yazılmaz.
#   "Rumeli: Osmanlı'nın Avrupa'daki toprakları" — s. 89'daki "Rumeli'ye geçilerek Avrupa'daki ilk fetihler" cümlesinden türetildi.
#   Rumeli'ye geçişte gemi yalnız resimde (kitap yalnız "Rumeli'ye geçilerek" diyor; anlatımda araç söylenmez).
#   Ticaret yolları kesikli çizgiyle yalnız gösterim olarak çizilir ("gösteriyoruz"); çeyiz sandığı ve kese simgesi yalnız resimde.
#   Padişahlar yüzüyle çizilmez (ad etiketi); tuğra, sancak gibi resmî semboller çizilmez. Hükümdar ve görevliler yüzsüz, simge figür.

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


# ---------- Bölüm 1: Malazgirt ve Türk beylikleri ----------
P1 = gorunum(25, 45, 43.5, 34.5, 0, 400, 40, 274)
_b1_erken = [(36.5, 40.3, .9, .5), (41.3, 39.9, .8, .45), (39.4, 39.7, .7, .4), (40.5, 37.9, .9, .45), (27.2, 38.5, .5, .35)]
_b1_beylik = [(27.9, 39.7, .8, .45, "#e9a23b"), (27.6, 38.75, .6, .35, "#d9667a"), (27.9, 37.95, .7, .33, "#b886d9"), (28.4, 37.2, .7, .33, "#e9c23b"),
              (29.7, 39.1, .8, .45, "#5aa9e6"), (30.8, 37.9, .7, .45, "#e07a3a"), (30.5, 37.05, .6, .3, "#c97ab8"), (33.1, 37.3, 1.3, .55, "#d9a441"),
              (33.6, 41.25, 1.1, .38, "#8fb85a"), (36.0, 39.4, 1.7, .75, "#c98a5a"), (37.0, 37.7, .7, .38, "#e06b6b"), (35.3, 37.1, .6, .32, "#6bc2c2")]
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Malazgirt ve Anadolu’daki Türk beylikleri'>" + _ZEMIN
    + harita(P1, "kl1")
    + alan(P1, "roma", [(25, 43.5), (28.0, 42.6), (29.3, 41.4), (30.4, 41.2), (29.9, 40.4), (29.6, 39.9), (28.5, 40.0), (27.0, 39.8), (26.2, 39.5), (25, 39.8)],
           renk="#7d6bb0", op=".5")
    + alan(P1, "selcuk", [(28.6, 38.4), (30.0, 39.8), (32.0, 40.6), (35.0, 41.0), (38.5, 40.6), (40.0, 39.5), (38.6, 37.5), (35.5, 36.8), (32.0, 36.6), (29.5, 37.4)],
           renk="#d9a441", op=".55")
    + "<g id='erken' class='iz-gizli'>" + "".join(leke(P1, f"er{i}", *b, renk="#c98a5a", gizli=False) for i, b in enumerate(_b1_erken)) + "</g>"
    + "<g id='beylik' class='iz-gizli'>" + "".join(leke(P1, f"bl{i}", *b[:4], renk=b[4], gizli=False) for i, b in enumerate(_b1_beylik)) + "</g>"
    + leke(P1, "osm", 30.2, 40.1, .75, .38, OSM, op=".95")
    + denizler(P1)
    + ok(P1, "ok1", [(44.6, 39.6), (42.5, 39.4), (40.0, 39.3)], renk="#ffd166")
    + ok(P1, "ok2", [(41.0, 38.9), (38.0, 38.9), (35.0, 38.6)], renk="#ffd166")
    + ok(P1, "ok3", [(40.5, 40.0), (37.5, 40.4), (33.5, 39.8)], renk="#ffd166")
    + "</g>"
    + lbl("t-ana", 250, 215, ["ANADOLU"], boy=15, renk="#ffd166", gizli=False)
    + sehir(P1, "malaz", 42.53, 39.14, "Malazgirt", dy=-10, yildiz=True)
    + lbl("e-1071", 351, 182, ["26 Ağustos 1071"], boy=12, renk="#ffd166")
    + lbl("e-roma", 46, 74, ["Doğu Roma"], boy=12)
    + lbl("e-selcuk", 230, 165, ["Türkiye Selçuklu"], boy=12)
    + lbl("e-13", 230, 165, ["XIII. yüzyıl: birçok beylik"], boy=12, renk="#ffd166")
    + lbl("e-osm", 104, 112, ["Osmanlı"], boy=12, renk="#b8ffd6")
    + lbl("e-yer", 200, 262, ["Kurulduğu yer önemli!"], boy=13, renk="#ffd166")
    + lbl("e-harita", 384, 270, ["Harita sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end")
    + "</svg>"
)

# ---------- Bölüm 2: Osman Bey ve Orhan Bey ----------
P2 = gorunum(25.6, 31.4, 42.2, 38.9, 0, 400, 0, 300)
_osman = [(29.75, 40.25), (30.5, 40.45), (30.7, 39.85), (30.2, 39.6), (29.7, 39.75)]
_orhan = [(28.5, 40.0), (28.6, 40.4), (29.1, 40.43), (29.5, 40.7), (29.95, 40.85), (30.6, 40.95), (30.75, 40.3), (30.5, 39.6), (29.6, 39.55), (28.8, 39.65)]
_karesi = [(26.3, 39.9), (26.4, 40.12), (27.3, 40.4), (28.3, 40.4), (28.6, 39.8), (28.3, 39.2), (27.0, 39.0), (26.6, 39.3)]
_gelibolu = [(26.15, 40.0), (26.75, 40.45), (27.15, 40.66), (26.9, 40.8), (26.5, 40.62), (26.25, 40.3)]
_roma2 = [(25.0, 42.6), (30.6, 42.6), (30.6, 41.1), (30.05, 40.45), (29.85, 40.1), (29.3, 39.95), (28.6, 39.95), (27.3, 39.9), (26.3, 39.7), (25.0, 39.8)]


def gemi(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-11,2 L11,2 L7,8 L-7,8 Z' fill='#6b4a2b' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M0,2 L0,-14' stroke='#3d2b1f' stroke-width='1.6'/><path d='M1,-13 L10,-1 L1,-1 Z' fill='#f4f6fb'/><path d='M-1,-11 L-8,-1 L-1,-1 Z' fill='#e9edf7'/></g>")


_g0, _g1, _g2 = P2(27.75, 40.47), P2(27.2, 40.44), P2(26.75, 40.4)
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osman Bey ve Orhan Bey dönemleri'>" + _ZEMIN
    + harita(P2, "kl2")
    + alan(P2, "roma", _roma2, renk="#7d6bb0", op=".45")
    + alan(P2, "a-osman", _osman, op=".85")
    + alan(P2, "a-orhan", _orhan, op=".65")
    + alan(P2, "a-karesi", _karesi, renk="#e9a23b", op=".7")
    + alan(P2, "a-karesi-o", _karesi, op=".65")
    + alan(P2, "a-gelibolu", _gelibolu, op=".7")
    + denizler(P2, deniz_id=True)
    + ok(P2, "ok-roma", [(30.3, 40.0), (30.05, 40.3), (29.8, 40.55)], renk="#ffd166")
    + "</g>"
    + zaman(0)
    + sehir(P2, "sogut", 30.18, 40.02, "Söğüt", dy=16)
    + sehir(P2, "bursa", 29.06, 40.19, "Bursa", dy=17, yildiz=True)
    + sehir(P2, "iznik", 29.72, 40.43, "İznik", dx=-6, dy=16, anc="end")
    + sehir(P2, "izmit", 29.92, 40.77, "İzmit", dx=7, dy=-6, anc="start")
    + sehir(P2, "istanbul", 28.97, 41.01, "İstanbul", dy=-8, gizli=False, boy=11)
    + lbl("e-roma", 96, 92, ["Doğu Roma"], boy=13)
    + lbl("e-karesi", 150, 246, ["Karesioğulları"], boy=12)
    + lbl("e-marmara", 215, 140, ["Marmara Denizi"], boy=12, renk="#bfe3ff")
    + lbl("e-karadeniz", 250, 56, ["Karadeniz"], boy=12, renk="#bfe3ff", gizli=False)
    + lbl("e-ege", 32, 262, ["Ege"], boy=12, renk="#bfe3ff", gizli=False)
    + lbl("e-rumeli", 30, 138, ["Rumeli"], boy=13, renk="#ffd166", anc="start")
    + f"<path id='y-gemi' d='M{_g0[0]:.1f},{_g0[1]:.1f} Q{_g1[0]:.1f},{_g1[1] + 6:.1f} {_g2[0]:.1f},{_g2[1]:.1f}' fill='none' stroke='none'/>"
    + f"<g id='gemi' class='iz-gizli' transform='translate({_g0[0]:.1f} {_g0[1]:.1f})'>" + gemi(0, 0, 1.2) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 3: I. Murad ----------
P3 = gorunum(19, 33, 45.3, 37.2, 0, 400, 0, 300)
_murad_b = [(21.0, 42.0), (21.2, 42.9), (22.8, 43.4), (25.5, 43.4), (27.7, 42.7), (28.3, 41.6), (28.2, 41.07), (27.5, 40.97), (27.1, 40.6), (26.67, 40.41),
            (26.2, 40.05), (26.1, 40.6), (25.0, 40.95), (24.0, 40.8), (22.9, 40.55), (22.0, 40.4), (21.0, 40.9)]
_onceki = [(26.2, 39.4), (26.4, 40.12), (27.3, 40.4), (28.6, 40.4), (29.1, 40.43), (29.5, 40.7), (29.95, 40.85), (30.6, 40.95), (30.75, 40.3),
           (30.5, 39.55), (29.6, 39.55), (28.6, 39.2), (27.0, 39.0)]
_ceyiz = [(29.0, 39.0), (29.2, 39.6), (30.6, 39.55), (30.9, 38.9), (29.8, 38.7)]
_satin = [(30.3, 37.7), (30.4, 38.5), (31.6, 38.55), (31.7, 37.75)]


def sandik(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><rect x='-9' y='-6' width='18' height='12' rx='2' fill='#9c5b2e' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-9,-6 Q0,-13 9,-6' fill='#b8743f' stroke='#1b2340' stroke-width='1'/><rect x='-2' y='-3' width='4' height='5' fill='#ffd166'/></g>")


def kese(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><path d='M-8,-1 C-10,8 10,8 8,-1 C6,-5 3,-6 3,-8 L-3,-8 C-3,-6 -6,-5 -8,-1 Z' fill='#e9c23b' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-4,-8 L4,-8' stroke='#7e5a10' stroke-width='2'/><text x='0' y='4' text-anchor='middle' font-size='8' font-weight='700' fill='#7e5a10'>¤</text></g>")


S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='I. Murad dönemi'>" + _ZEMIN
    + harita(P3, "kl3")
    + alan(P3, "a-once", _onceki, op=".65", gizli=False)
    + alan(P3, "a-balkan", _murad_b, op=".6")
    + alan(P3, "a-ceyiz", _ceyiz, op=".6")
    + alan(P3, "a-satin", _satin, op=".6")
    + alan(P3, "a-ist", [(28.55, 40.95), (28.6, 41.3), (29.15, 41.3), (29.15, 40.95)], renk="#7d6bb0", op=".85", gizli=False)
    + denizler(P3)
    + ok(P3, "ok-b1", [(26.6, 41.6), (24.5, 42.4), (22.4, 42.7)], renk="#ffd166")
    + ok(P3, "ok-b2", [(26.0, 41.4), (24.0, 41.3), (22.2, 41.0)], renk="#ffd166")
    + "</g>"
    + zaman(2)
    + sehir(P3, "bursa", 29.06, 40.19, "Bursa", dy=16, yildiz=True, gizli=False)
    + sehir(P3, "edirne", 26.56, 41.68, "Edirne", dy=-10, yildiz=True)
    + lbl("e-avrupa", 80, 70, ["AVRUPA"], boy=14, renk="#ffd166")
    + lbl("e-anadolu", 330, 240, ["ANADOLU"], boy=14, renk="#ffd166")
    + lbl("e-balkan", 120, 128, ["Balkanlar"], boy=13)
    + lbl("e-rumeli", 175, 176, ["Rumeli: Osmanlı’nın", "Avrupa’daki toprakları"], boy=11, renk="#ffd166")
    + lbl("e-ist", 300, 140, ["İstanbul (Doğu Roma)"], boy=10, renk="#e6dcff")
    + "<g id='ceyiz' class='iz-gizli'>" + sandik(*P3(29.9, 39.2)) + "</g>"
    + "<g id='satin' class='iz-gizli'>" + kese(*P3(31.0, 38.1)) + "</g>"
    + lbl("e-ceyiz", 330, 196, ["çeyiz"], boy=11)
    + lbl("e-satin", 352, 268, ["satın alma"], boy=11)
    + lbl("e-birlik", 300, 290, ["Anadolu’da siyasi birlik güçlendi"], boy=11, renk="#b8ffd6")
    + "</svg>"
)

# ---------- Bölüm 4: Fatih, Yavuz, Kanuni ----------
P4 = gorunum(0, 50, 49, 21, 0, 400, 24, 298)
_fatih = [(19.4, 41.8), (18.6, 42.6), (16.5, 43.6), (16.4, 44.9), (19.2, 44.95), (21.5, 44.75), (23.0, 43.8), (25.0, 43.65), (27.0, 44.0), (28.6, 44.0),
          (29.5, 41.5), (33.0, 42.2), (37.0, 41.5), (40.2, 41.2), (40.5, 40.2), (38.8, 39.6), (37.0, 38.9), (35.0, 37.5), (34.3, 36.3), (30.0, 35.8),
          (27.0, 36.5), (25.5, 38.5), (24.5, 37.0), (22.0, 36.0), (20.5, 38.5), (19.4, 40.0)]
_yavuz = [(40.2, 41.2), (42.5, 41.3), (44.0, 40.0), (43.5, 38.5), (42.0, 37.2), (40.5, 36.3), (39.5, 34.5), (38.2, 32.0), (36.5, 29.5), (37.5, 26.5),
          (39.0, 23.5), (40.5, 21.0), (36.0, 21.0), (31.5, 21.8), (25.0, 22.0), (25.0, 31.6), (29.0, 31.6), (34.0, 31.6), (35.9, 36.5), (36.8, 38.0),
          (38.8, 39.6), (40.5, 40.2)]
_kanuni = [
    [(16.4, 44.9), (16.0, 46.8), (17.5, 47.8), (20.0, 48.3), (22.5, 48.0), (22.8, 46.5), (21.5, 44.75)],
    [(43.5, 38.5), (44.5, 37.5), (46.0, 35.5), (46.3, 33.5), (48.0, 31.0), (48.3, 29.9), (47.0, 29.5), (44.5, 30.5), (42.0, 32.0), (40.5, 34.0),
     (39.5, 34.5), (40.5, 36.3), (42.0, 37.2)],
    [(25.0, 31.6), (25.0, 29.0), (20.0, 29.5), (18.0, 30.0), (15.0, 30.5), (11.5, 31.5), (11.5, 33.2), (13.2, 33.2), (15.6, 31.8), (19.5, 30.6), (20.0, 32.2),
     (23.0, 33.0), (25.2, 32.0)],
    [(1.5, 35.3), (1.5, 36.7), (8.6, 37.1), (8.4, 35.5), (5.0, 35.0)]]
_onceki4 = [(21.0, 42.0), (21.2, 42.9), (22.8, 43.4), (25.5, 43.4), (27.7, 42.7), (28.3, 41.6), (28.2, 41.07), (26.2, 40.05), (26.2, 39.4), (28.6, 39.2),
            (31.6, 38.7), (31.6, 40.9), (29.95, 40.85), (28.6, 40.4), (26.1, 40.6), (24.0, 40.8), (21.0, 40.9)]
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Fatih, Yavuz ve Kanuni dönemleri'>" + _ZEMIN
    + harita(P4, "kl4")
    + alan(P4, "a-once", _onceki4, op=".7", gizli=False)
    + alan(P4, "a-fatih", _fatih, op=".6")
    + alan(P4, "a-yavuz", _yavuz, op=".55")
    + "<g id='a-kanuni' class='iz-gizli'>" + "".join(alan(P4, f"ak{i}", p, op=".5", gizli=False) for i, p in enumerate(_kanuni)) + "</g>"
    + denizler(P4)
    + ok(P4, "ok-dogu", [(38.0, 39.5), (41.5, 39.5), (43.5, 39.3)], renk="#ffd166", w=2.2)
    + ok(P4, "ok-guney", [(36.0, 36.0), (34.5, 33.0), (31.5, 30.6)], renk="#ffd166", w=2.2)
    + "<g id='tic' class='iz-gizli'>"
    + ok(P4, "tic1", [(40.5, 20.5), (37.0, 25.0), (33.4, 28.5), (32.5, 30.0), (30.2, 31.0)], renk="#fff", w=2, gizli=False)
    + ok(P4, "tic2", [(48.5, 30.0), (44.4, 33.3), (40.0, 35.5), (37.2, 36.2), (36.0, 36.0)], renk="#fff", w=2, gizli=False)
    + "</g>"
    + "</g>"
    + zaman(3)
    + sehir(P4, "istanbul", 28.97, 41.01, "İstanbul", dy=-10, yildiz=True)
    + sehir(P4, "misir", 31.24, 30.04, "Mısır", dx=-9, dy=4, anc="end")
    + lbl("e-tic", 352, 268, ["Ticaret yolları", "(kesikli çizgi)"], boy=11, renk="#fff")
    + lbl("e-avrupa", 80, 64, ["AVRUPA"], boy=15, renk="#ffd166")
    + lbl("e-asya", 360, 176, ["ASYA"], boy=15, renk="#ffd166")
    + lbl("e-afrika", 96, 262, ["AFRİKA"], boy=15, renk="#ffd166")
    + lbl("e-akdeniz", 130, 166, ["Akdeniz"], boy=12, renk="#bfe3ff")
    + lbl("e-uc", 200, 290, ["Üç kıtaya uzanan devlet"], boy=12, renk="#b8ffd6")
    + lbl("e-harita", 392, 46, ["Sınırları kabaca gösteriyoruz."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end")
    + "</svg>"
)

# ---------- Bölüm 5: Cihan devleti ve merkezî otorite ----------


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


_C = (292, 168)
_K = [(234, 78), (352, 78), (234, 262), (352, 262)]
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Cihan devleti ve merkezî otorite'>" + _ZEMIN
    + "<path d='M200,24 L200,284' stroke='#3e4c85' stroke-width='1.5' stroke-dasharray='4 5'/>"
    # cihan devleti
    + lbl("t-cihan", 100, 30, ["CİHAN DEVLETİ"], boy=14, renk="#ffd166", gizli=False)
    + "<g id='dunya' class='iz-gizli'><circle cx='100' cy='92' r='44' fill='#2b5d8e' stroke='#bfe3ff' stroke-width='2'/>"
    "<path d='M70,66 C84,58 96,72 90,84 C86,94 70,92 66,82 Z M100,98 C114,90 132,100 128,116 C122,128 104,124 102,112 Z M106,58 C118,54 130,62 126,72 C118,74 110,70 106,58 Z' fill='#8fb85a'/>"
    "<ellipse cx='100' cy='92' rx='18' ry='44' fill='none' stroke='#bfe3ff' stroke-width='1' opacity='.6'/>"
    "<path d='M56,92 L144,92' stroke='#bfe3ff' stroke-width='1' opacity='.6'/></g>"
    + lbl("e-guc", 100, 152, ["Dünya çapında büyük", "güç ve etki"], boy=11)
    + "<g id='adalet' class='iz-gizli'><rect x='12' y='178' width='84' height='70' rx='10' fill='#24305a' stroke='#9fb0e0'/>"
    "<path d='M54,190 L54,224 M40,224 L68,224 M34,198 L74,198' stroke='#ffd166' stroke-width='2.2' stroke-linecap='round'/>"
    "<path d='M34,198 L28,212 L40,212 Z M74,198 L68,212 L80,212 Z' fill='#ffd166' fill-opacity='.35' stroke='#ffd166' stroke-width='1.4' stroke-linejoin='round'/>"
    "<text x='54' y='240' text-anchor='middle' fill='#fff' font-size='10.5' font-weight='700'>Adalet ve düzen</text></g>"
    + "<g id='yayma' class='iz-gizli'><rect x='104' y='178' width='88' height='70' rx='10' fill='#24305a' stroke='#9fb0e0'/>"
    "<text x='148' y='198' text-anchor='middle' fill='#57d68d' font-size='16' font-weight='700'>+</text>"
    "<path d='M134,206 Q141,202 148,206 Q155,202 162,206 L162,222 Q155,218 148,222 Q141,218 134,222 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"
    "<path d='M148,206 L148,222' stroke='#1b2340' stroke-width='1'/>"
    "<text x='148' y='236' text-anchor='middle' fill='#fff' font-size='9.5' font-weight='700'>İslam dinini</text>"
    "<text x='148' y='246' text-anchor='middle' fill='#fff' font-size='9.5' font-weight='700'>yayma düşüncesi</text></g>"
    + lbl("e-once", 54, 262, ["İslamiyet’ten önce"], boy=9.5, renk="#c9d3f2", kalin=False)
    + lbl("e-sonra", 148, 262, ["İslamiyet’in", "kabulünden sonra"], boy=9.5, renk="#c9d3f2", kalin=False)
    + lbl("e-devam", 100, 290, ["Osmanlı bu anlayışı devam ettirdi"], boy=10.5, renk="#b8ffd6")
    # merkezî otorite
    + lbl("t-merkez", 296, 30, ["MERKEZÎ OTORİTE"], boy=14, renk="#ffd166", gizli=False)
    + "".join(koy(x, y, f"k{i}") for i, (x, y) in enumerate(_K))
    + "<g id='yollar' class='iz-gizli'>" + "".join(
        f"<path class='iz-akis' d='M{_C[0]},{_C[1] - 18} L{x},{y + (14 if y < 150 else -30)}' stroke='#ffd166' stroke-width='2' fill='none' stroke-linecap='round'/>"
        for x, y in _K) + "</g>"
    + "<g id='huk' class='iz-gizli'><rect x='270' y='164' width='44' height='10' rx='3' fill='#6b4a2b' stroke='#1b2340' stroke-width='1'/>"
    + figur(292, 164, "#b5303f", 1.25) + "</g>"
    + lbl("l-huk", 292, 190, ["Hükümdar"], boy=11)
    + "<g id='gorev' class='iz-gizli'>" + "".join(figur(round(_C[0] + .6 * (x - _C[0])), round(_C[1] - 18 + .6 * (y - _C[1] + 18)) + 14, "#4f7cff", .62) for x, y in _K) + "</g>"
    + lbl("e-gorev", 292, 132, ["görevliler ve kurumlar"], boy=10)
    + "".join(tik(x + 30, y - 30, f"tk{i}") for i, (x, y) in enumerate(_K))
    + lbl("e-duzen", 294, 292, ["işler doğru ve düzenli"], boy=10.5, renk="#b8ffd6")
    + "</svg>"
)

IZLE = {
    "baslik": "Osmanlı'nın kuruluşu ve büyümesi",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Osmanlı Beyliği, Osman Bey Dönemi'nde {Söğüt|Bursa} ve çevresinde kuruldu."},
            {"i": 3, "c": "Yavuz {Mısır'ı|İstanbul'u} aldı; Kanuni Dönemi'nde devlet üç kıtaya yayıldı."}],
    "bolumler": [
        {
            "baslik": "Malazgirt ve Türk beylikleri",
            "sahne": S1,
            "adimlar": [
                {"s": "Haritada Anadolu'yu görüyorsun. Haritayı sadeleştirdik. 26 Ağustos 1071'de Malazgirt Savaşı yapıldı.",
                 "ac": ["malaz", "e-1071"], "vurgu": ["malaz"], "isaret": "malaz"},
                {"s": "Bu savaştan sonra Anadolu'da Türk beylikleri kuruldu.",
                 "ac": ["ok1", "ok2", "ok3", "erken"], "vurgu": ["erken"], "isaret": "ok2"},
                {"s": "On üçüncü yüzyılda Türkiye Selçuklu Devleti zayıfladı.",
                 "kapa": ["ok1", "ok2", "ok3", "erken"], "ac": ["selcuk", "e-selcuk"], "sinif": {"selcuk": "+iz-kotu"}, "isaret": "selcuk"},
                {"s": "Bunun üzerine Anadolu'nun farklı bölgelerinde birçok Türk beyliği kuruldu.",
                 "kapa": ["selcuk", "e-selcuk"], "sinif": {"selcuk": "-iz-kotu"}, "ac": ["beylik", "e-13"], "vurgu": ["beylik"], "isaret": "beylik"},
                {"s": "Osmanlı Beyliği de bunlardan biriydi. Anadolu'nun kuzeybatısında, Doğu Roma İmparatorluğu'nun sınırında bulunuyordu.",
                 "kapa": ["e-13"], "ac": ["osm", "e-osm", "roma", "e-roma"], "vurgu": ["osm"], "isaret": "osm"},
                {"s": "Bir beyliğin kurulduğu yer, o beyliğin gelişmesini ve güçlenmesini doğrudan etkiler.",
                 "ac": ["e-yer"], "vurgu": ["osm", "e-yer"], "isaret": "osm"},
                {"s": "Akılda kalsın: Malazgirt bir dönüm noktasıdır. Bu savaştan sonra Anadolu'da Türk beylikleri kuruldu.",
                 "kapa": ["e-yer"], "vurgu": ["malaz", "beylik"], "isaret": "malaz"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 4, "soru": "Osmanlı Beyliği hangisiydi? Dokun.", "hedef": "osm", "dokun": ["osm", "roma", "beylik"]},
            "sor": {"soru": "Bir beyliğin gelişmesini ve güçlenmesini doğrudan etkileyen önemli unsurlardan biri hangisidir?",
                    "secenekler": ["Beyliğin adı", "Kurulduğu yer"], "dogru": 1,
                    "ipucu": "Pusula, Osmanlı'yı haritada gösterdikten sonra neyin önemli olduğunu söyledi? Hatırla."},
        },
        {
            "baslik": "Osman Bey ve Orhan Bey",
            "sahne": S2,
            "bas": {"vurgu": ["z0"]},
            "adimlar": [
                {"s": "Osman Bey Dönemi'nde Osmanlı Beyliği, Anadolu'nun kuzeybatısında Söğüt ve çevresinde kuruldu.",
                 "ac": ["a-osman", "sogut"], "vurgu": ["a-osman", "z0"], "isaret": "sogut"},
                {"s": "Beylik, Doğu Roma İmparatorluğu sınırındaki fetihlerle büyümeye başladı. Bu dönemde devletin temelleri atıldı.",
                 "ac": ["roma", "e-roma", "ok-roma"], "vurgu": ["e-roma"], "isaret": "ok-roma"},
                {"s": "Orhan Bey Dönemi'nde Bursa fethedildi ve başkent oldu.",
                 "kapa": ["ok-roma"], "ac": ["a-orhan", "bursa", "zb1"], "vurgu": ["bursa", "zb1"], "isaret": "bursa"},
                {"s": "Ardından İznik ve İzmit alındı. Osmanlı toprakları Marmara Denizi'ne kadar genişledi.",
                 "ac": ["iznik", "izmit", "e-marmara"], "vurgu": ["e-marmara"], "isaret": "e-marmara"},
                {"s": "Karesioğulları Beyliği Osmanlı Devleti'ne katıldı. Böylece denizcilik faaliyetleri başladı.",
                 "ac": ["a-karesi", "e-karesi"], "vurgu": ["a-karesi"], "isaret": "a-karesi"},
                {"s": "Osmanlılar Rumeli'ye geçti ve Avrupa'daki ilk fetihleri gerçekleştirdi.",
                 "kapa": ["a-karesi"], "ac": ["a-karesi-o", "gemi"], "yol": {"n": "gemi", "p": ["y-gemi"]}, "sure": 3800, "isaret": "gemi"},
                {"s": "Rumeli'de ilk topraklar alındı.", "ac": ["a-gelibolu", "e-rumeli"], "vurgu": ["a-gelibolu"], "isaret": "a-gelibolu"},
                {"s": "Teşkilatlanma çalışmalarıyla Osmanlı askerî, eğitim ve ekonomik alanlarda güçlendi.",
                 "vurgu": ["a-orhan"], "isaret": "a-orhan"},
                {"s": "Akılda kalsın: Osman Bey Söğüt'te kurdu. Orhan Bey Bursa'yı başkent yaptı ve Rumeli'ye geçti.",
                 "vurgu": ["sogut", "bursa"], "isaret": "bursa"},
            ],
            "ozet": [0, 2, 5],
            "ara": {"sonra": 4, "soru": "Osmanlı'ya katılan Karesioğulları Beyliği neresi? Dokun.", "hedef": "a-karesi", "dokun": ["a-karesi", "a-osman", "a-orhan"]},
            "sor": {"soru": "İznik ve İzmit alınınca Osmanlı toprakları hangi denize kadar genişledi? O denize dokun.",
                    "hedef": "d-mar", "ad": "Marmara Denizi",
                    "ipucu": "Pusula İznik ve İzmit'ten hemen sonra bir denizin adını söyledi. Hatırla."},
        },
        {
            "baslik": "I. Murad Dönemi",
            "sahne": S3,
            "bas": {"vurgu": ["z2"]},
            "adimlar": [
                {"s": "I. Murad Dönemi'nde Osmanlı Devleti fetihlerini Balkanlar'da sürdürdü. Sınırlar Avrupa'nın içlerine doğru genişledi.",
                 "ac": ["a-balkan", "ok-b1", "ok-b2", "e-balkan", "e-avrupa", "e-anadolu"], "vurgu": ["a-balkan"], "isaret": "ok-b1"},
                {"s": "Edirne fethedildi ve başkent oldu.",
                 "kapa": ["ok-b1", "ok-b2"], "ac": ["edirne"], "vurgu": ["edirne"], "isaret": "edirne"},
                {"s": "Böylece Osmanlı Devleti'nin Rumeli'deki hâkimiyeti güçlendi. Osmanlı'nın Avrupa'daki topraklarına Rumeli deniyordu.",
                 "kapa": ["e-balkan"], "ac": ["e-rumeli"], "vurgu": ["e-rumeli", "a-balkan"], "isaret": "e-rumeli"},
                {"s": "Anadolu beyliklerinden çeyiz ve satın alma yoluyla topraklar kazanıldı.",
                 "ac": ["a-ceyiz", "ceyiz", "e-ceyiz", "a-satin", "satin", "e-satin"], "vurgu": ["ceyiz", "satin"], "isaret": "ceyiz"},
                {"s": "Böylece Anadolu'da siyasi birlik güçlendi.", "ac": ["e-birlik"], "vurgu": ["e-birlik"], "isaret": "e-birlik"},
                {"s": "Bu dönemde Osmanlı askerî, idari ve siyasi alanlarda önemli gelişmeler kaydetti. Haritada eski başkent Bursa da görünüyor.",
                 "vurgu": ["bursa", "edirne"], "isaret": "bursa"},
                {"s": "Akılda kalsın: Önce Bursa, sonra Edirne başkent oldu.",
                 "kapa": ["e-rumeli", "e-avrupa", "e-anadolu", "e-birlik", "e-ceyiz", "e-satin"], "vurgu": ["bursa", "edirne"], "isaret": "edirne"},
            ],
            "ozet": [1, 2, 3],
            "ara": {"sonra": 3, "soru": "Çeyiz yoluyla kazanılan topraklar hangisi? Dokun.", "hedef": "a-ceyiz", "dokun": ["a-ceyiz", "a-satin", "a-balkan"], "es": {"ceyiz": "a-ceyiz", "satin": "a-satin"}},
            "sor": {"soru": "Edirne'nin başkent olmasıyla Osmanlı'nın hangi bölgedeki hâkimiyeti güçlendi?",
                    "secenekler": ["Rumeli'deki", "Doğu Anadolu'daki"], "dogru": 0,
                    "ipucu": "Pusula, Edirne başkent olduktan hemen sonra hangi bölgenin adını söyledi? Hatırla."},
        },
        {
            "baslik": "Fatih, Yavuz ve Kanuni",
            "sahne": S4,
            "bas": {"vurgu": ["z3"]},
            "adimlar": [
                {"s": "Fatih Sultan Mehmed Dönemi'nde, 1453 yılında İstanbul fethedildi ve başkent oldu.",
                 "ac": ["istanbul"], "vurgu": ["istanbul", "z3"], "isaret": "istanbul"},
                {"s": "Osmanlı siyasi, askerî ve ekonomik açıdan güç kazandı. Balkanlar ve Anadolu'da fetihler sürdü.",
                 "ac": ["a-fatih"], "vurgu": ["a-fatih"], "isaret": "a-fatih"},
                {"s": "Yavuz Sultan Selim Dönemi'nde fetihler doğu ve güney yönünde sürdü. Sınırlar Orta Doğu ve Kuzey Afrika'ya doğru genişledi.",
                 "ac": ["a-yavuz", "ok-dogu", "ok-guney", "zb4"], "vurgu": ["a-yavuz", "zb4"], "isaret": "ok-guney"},
                {"s": "Mısır'ın fethedilmesiyle kutsal toprakların yönetimi Osmanlı'ya geçti.",
                 "kapa": ["ok-dogu", "ok-guney"], "ac": ["misir"], "vurgu": ["misir"], "isaret": "misir"},
                {"s": "Önemli ticaret yollarının denetimi de sağlandı. Ticaret yollarını haritada kesikli çizgiyle gösteriyoruz.",
                 "ac": ["tic", "e-tic"], "vurgu": ["tic"], "isaret": "tic1"},
                {"s": "Kanuni Sultan Süleyman Dönemi'nde topraklar önemli ölçüde genişledi.",
                 "kapa": ["tic", "e-tic"], "ac": ["a-kanuni", "zb5"], "vurgu": ["a-kanuni", "zb5"], "isaret": "ak1"},
                {"s": "Osmanlı Devleti; Avrupa, Asya ve Afrika'da geniş bir coğrafyaya hâkim oldu.",
                 "ac": ["e-avrupa", "e-asya", "e-afrika"], "vurgu": ["e-avrupa", "e-asya", "e-afrika"], "isaret": "e-asya"},
                {"s": "Akdeniz'de etkinliğini artırdı. Bu dönem, Osmanlı'nın en güçlü dönemlerinden biriydi.",
                 "ac": ["e-akdeniz"], "vurgu": ["e-akdeniz"], "isaret": "e-akdeniz"},
                {"s": "Akılda kalsın: Kanuni Dönemi'nde Osmanlı üç kıtaya uzanan bir devletti.",
                 "ac": ["e-uc"], "vurgu": ["e-uc"], "isaret": "e-uc"},
            ],
            "ozet": [0, 3, 6],
            "ara": {"sonra": 4, "soru": "Yavuz Dönemi'nde katılan topraklar hangisi? Dokun.", "hedef": "a-yavuz", "dokun": ["a-yavuz", "a-fatih"], "es": {"misir": "a-yavuz"}, "gizle": ["tic"]},
            "sor": {"soru": "Yavuz Dönemi'nde Mısır'ın fethiyle kutsal toprakların yanında neyin denetimi de sağlandı?",
                    "secenekler": ["Avrupa'daki kalelerin", "Önemli ticaret yollarının"], "dogru": 1,
                    "ipucu": "Pusula Mısır'dan sonra kutsal toprakların yanında bir şey daha saydı. Neydi?"},
        },
        {
            "baslik": "Cihan devleti ve merkezî otorite",
            "sahne": S5,
            "adimlar": [
                {"s": "Cihan devleti, dünya çapında büyük bir güce ve etkiye sahip olan devlet demektir.",
                 "ac": ["dunya", "e-guc"], "vurgu": ["t-cihan", "dunya"], "isaret": "dunya"},
                {"s": "İslamiyet'ten önce Türk devletleri dünyada adalet ve düzeni sağlamayı amaçladı. Buna Türk Cihan Hâkimiyeti Mefkûresi denir.",
                 "ac": ["adalet", "e-once"], "vurgu": ["adalet"], "isaret": "adalet"},
                {"s": "İslamiyet'in kabulünden sonra bu amaca İslam dinini yayma düşüncesi de eklendi.",
                 "ac": ["yayma", "e-sonra"], "vurgu": ["yayma"], "isaret": "yayma"},
                {"s": "Osmanlı Devleti de kendinden önceki Türk devletlerinin bu anlayışını devam ettirdi.",
                 "ac": ["e-devam"], "vurgu": ["e-devam"], "isaret": "e-devam"},
                {"s": "Peki Osmanlı nasıl yönetiliyordu? Devletin başındaki hükümdar, ülke yönetiminde önemli bir yetkiye sahipti.",
                 "ac": ["huk", "l-huk"], "vurgu": ["huk", "t-merkez"], "isaret": "huk"},
                {"s": "Hükümdara yardımcı olan görevliler ve kurumlar, kararların ülkenin farklı bölgelerinde uygulanmasını sağladı.",
                 "ac": ["yollar", "gorev", "e-gorev"], "vurgu": ["gorev"], "isaret": "k1"},
                {"s": "Bu sayede devlet işleri doğru ve düzenli yürütüldü.",
                 "ac": ["tk0", "tk1", "tk2", "tk3", "e-duzen"], "vurgu": ["e-duzen"], "isaret": "e-duzen"},
                {"s": "Güçlü merkezî otorite sayesinde Osmanlı kısa sürede büyüdü ve uzun yıllar ayakta kaldı.",
                 "sinif": {"huk": "+iz-iyi"}, "vurgu": ["tk0", "tk1", "tk2", "tk3"], "isaret": "huk"},
                {"s": "Akılda kalsın: Merkez güçlü olunca ülke düzenli olur.",
                 "kapa": ["l-huk", "e-gorev"], "sinif": {"huk": "-iz-iyi"}, "vurgu": ["e-duzen"], "isaret": "e-duzen"},
            ],
            "ozet": [0, 2, 5, 7],
            "ara": {"sonra": 5, "soru": "Hükümdara yardımcı olan görevliler hangileri? Dokun.", "hedef": "gorev", "dokun": ["gorev", "huk", "dunya"]},
            "sor": {"soru": "Osmanlı'da ülke yönetiminde önemli bir yetkiye sahip olan kimdi?",
                    "secenekler": ["Devletin başındaki hükümdar", "Her bölgenin kendi halkı"], "dogru": 0,
                    "ipucu": "Pusula 'Peki Osmanlı nasıl yönetiliyordu?' dedikten sonra kimden söz etti? Hatırla."},
        },
    ],
    "kartlar": {
        "Malazgirt ve Türk Beylikleri": {"bolum": 0, "kadar": 4, "vurgu": ["malaz", "beylik"], "klip": [0, 4]},
        "Osmanlı Beyliği'nin Kuruluşu": {"bolum": 1, "kadar": 2, "vurgu": ["a-osman", "sogut"], "klip": [0, 2]},
        "Orhan Bey ve I. Murad Dönemleri": {"bolum": 2, "kadar": 2, "vurgu": ["bursa", "edirne"], "klip": [0, 3]},
        "Fatih, Yavuz ve Kanuni Dönemleri": {"bolum": 3, "kadar": 7, "vurgu": ["istanbul", "misir", "e-avrupa", "e-asya", "e-afrika"], "klip": [0, 7]},
        "Tarih Bilinci ve Millî Kimlik": {"bolum": 0, "kadar": 1, "vurgu": ["malaz"]},
        "Cihan Devleti": {"bolum": 4, "kadar": 4, "vurgu": ["dunya", "adalet", "yayma"], "klip": [0, 4]},
        "Merkezî Otorite": {"bolum": 4, "kadar": 7, "vurgu": ["huk", "gorev"], "klip": [4, 8]},
    },
}
