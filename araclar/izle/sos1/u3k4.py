# Sosyal u3k4 — Mısır Seferi ve Preveze Deniz Zaferi · İzle verisi (kitap s. 103–105; konu s. 103–109)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu; metin "[s. 102]"–"[s. 105]" arası):
#   s. 103: 1512'de II. Bayezid'den sonra Yavuz Sultan Selim; ilk olarak büyük tehdit Safevi Devleti üzerine sefer, 1514 Çaldıran → doğu sınırları
#          güçlendi; güney sınırlarını güvenli hâle getirmek için Memlüklerle mücadele; Memlükler Mısır, Suriye, Hicaz; Kahire'deki Abbasi halifesi
#          himayelerinde; Mekke ve Medine kontrol ve korumalarında; Hindistan'dan Akdeniz'e Baharat Yolu ticareti ve geliri; dinî, siyasi, ekonomik güç
#          → çıkar çatışması; Turnadağ (1515) → Dulkadiroğulları'na son, Osmanlı'ya katılan son Anadolu beyliği; Türk-İslam dünyasının lideri olmak
#          isteyen iki devlet, gerginlik, savaş kaçınılmaz; Suriye'ye yürüyüş, 1516 Mercidabık; Mısır'a yönelme, zorlu şartlarda Sina Çölü,
#          1517 Ridaniye, Memlüklerin güçlü direnişi, Kahire'ye giriş, Memlük Devleti'ne son, Mısır Osmanlı topraklarına.
#   s. 104: Mısır Seferi'nin sonuçları (siyasi: Suriye, Filistin, Mısır, Sina, Arap Yarımadası; güney sınırları; Doğu Akdeniz hâkimiyeti;
#          dinî: Mekke ve Medine, saygınlık; halife unvanı, İslam dünyasındaki etki; kutsal emanetler İstanbul'a, Topkapı Sarayı;
#          ekonomik: Baharat Yolu denetimi, Doğu–Batı ticaretinde etki, Mısır'ın vergileri ve verimli tarım alanları).
#   s. 105: 1520 I. Süleyman (Kanuni), en parlak ve güçlü dönem, doğuda ve batıda zaferler, sınırlar genişledi; fetihlerin kalıcılığı ve ticaret
#          yolları için denizlerde üstünlük; donanma güçlendirildi, gemi kalitesi, eğitimli denizciler; Barbaros Hayreddin Paşa, Adalar Denizi (Ege)
#          ve Akdeniz'deki başarılar, 1534 kaptanıderya; Avrupa rahatsız; İspanya, Portekiz, Venedik, Papalık → Haçlı donanması, Andrea Doria;
#          Preveze Deniz Muharebesi (27 Eylül 1538): hilal düzeni, kadırgaların hızı, uzun menzilli toplar, ağır Haçlı gemileri etkisiz,
#          Haçlılar geri çekildi, kısa sürede mağlup, ganimet ve esir; denizlerde güçlü devlet, Akdeniz "Türk gölü", deniz ticaret yolları ekonomiye
#          katkı; 27 Eylül 1944'ten beri "Preveze Deniz Zaferi ve Deniz Kuvvetleri Günü".
# Bilerek alınmayanlar: s. 104 Kaynak Ç (Yavuz ile Kemal Paşazâde), "Bana göre en önemli sonuç" etkinliği, s. 105 karekod videosu ve taktik sorusu
#   (Kısa Cevap), s. 106–109 etkinlikleri (yapay zekâ ürünü, çalışma yaprağı, Fetih Marşı, balık kılçığı).
# Kitap dışı basitleştirmeler:
#   Haritalar sadeleştirilmiş, sınırlar kabaca ("kabaca gösteriyoruz"); Safevi ve Memlük sınırları dönemin kaba hâli.
#   Ordunun yürüyüş yolu, Baharat Yolu çizgisi, Haçlı ülkelerinden gelen oklar yalnız gösterim.
#   Kutsal emanet sandığının Kahire'den İstanbul'a gidişi yalnız resimde (anlatım yalnız "İstanbul'a getirildi" der).
#   Preveze sahnesi şematik: gemi sayısı ve yerleşim gerçek değil; hilal düzeni, topların menzili ve Haçlıların çekilmesi resimle gösterilir.
#   Padişahlar ve Barbaros yüzsüz simge figür; tuğra, sancak, bayrak, haç gibi semboller çizilmez.

import math, os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})

PM = gorunum(24, 52, 44, 19.5, 0, 400, 24, 300)
PM2 = gorunum(27.5, 42.5, 40.2, 28.4, 0, 400, 24, 300)
PA = gorunum(-10, 36, 49, 24.5, 0, 400, 24, 300)

_osm = [(24, 44.2), (28.6, 44.2), (28.0, 43.2), (27.8, 42.6), (28.1, 41.6), (29.1, 41.2), (31.4, 41.3), (33.8, 42.0), (35.9, 41.7), (37.3, 41.13),
        (38.4, 40.92), (39.7, 41.0), (39.8, 39.8), (38.8, 38.6), (37.5, 38.0), (36.6, 37.4), (36.2, 36.6), (34.6, 36.8), (32.8, 36.03), (30.5, 36.6),
        (28.3, 36.8), (27.2, 37.9), (26.2, 39.4), (26.1, 40.6), (24, 40.9)]
_safevi = [(40.6, 41.4), (42.5, 41.5), (45, 41.3), (47, 41.8), (49.5, 41.5), (52.5, 42), (52.5, 26), (50.5, 29), (49, 30.2), (48, 30.5), (47.5, 31.5),
           (46, 33), (45.5, 34.5), (44.5, 36.5), (43, 37.2), (41.5, 38.2), (40.8, 39.5)]
_memluk = [(36.2, 36.6), (37.0, 36.95), (38.0, 36.9), (38.8, 36.0), (38.6, 34.5), (37.8, 32.5), (38.8, 30.0), (38.0, 27.5), (39.8, 24.5), (41.4, 20.6),
           (41.6, 19.0), (37.0, 19.0), (36.9, 22.0), (31.0, 22.0), (24.5, 22.0), (24.5, 31.6), (27.2, 31.4), (29.0, 30.9), (29.9, 31.2), (31.0, 31.6),
           (32.3, 31.25), (33.0, 31.1), (34.3, 31.3), (34.75, 32.05), (34.9, 32.4), (35.2, 33.1), (35.5, 33.9), (35.8, 34.4), (35.9, 35.0), (35.8, 35.8)]
_kanuni = [(15.5, 45.2), (17, 46.5), (19.5, 47.8), (22.5, 48.0), (26.5, 47.5), (28.5, 46.8), (30.5, 46.5), (29.7, 45.2), (28.8, 44.5), (28.6, 43.8),
           (28.0, 43.2), (27.8, 42.6), (28.1, 41.6), (29.1, 41.2), (31.4, 41.3), (33.8, 42.0), (35.9, 41.7), (36.5, 41.5), (36.5, 24.0), (25, 24.0),
           (25, 31.6), (22, 36.5), (19.4, 40.4), (19.0, 42.1), (18.1, 42.65), (16.4, 43.5)]
_osm_bat = [(19.4, 40.4), (19.0, 42.1), (18.1, 42.65), (17.5, 44.5), (19.5, 44.8), (22.5, 44.5), (26.5, 44.2)] + _osm[1:] + [(24.5, 39.0), (24.0, 37.0), (22.0, 36.2), (20.5, 38.5)]   # Yunanistan ve Mora Fatih alanında (u3k1 haritasıyla aynı; 25 Aralık 2026)
ATLANTIK = [(-10.5, 49.5), (-4.5, 48.5), (-1.2, 46.2), (-1.8, 43.4), (-8.9, 43.3), (-9.3, 38.7), (-8.9, 37.0), (-6.0, 36.2), (-5.6, 36.0),
            (-6.0, 35.8), (-9.5, 30.0), (-10.5, 24.0)]


def atlantik(P):
    return f"<path d='{yol_d(P, ATLANTIK)}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='1' stroke-linejoin='round'/>"


def kilic(x, y, id_, gizli=True):
    c = " class='iz-gizli'" if gizli else ""
    return (f"<g id='{id_}'{c} transform='translate({x:.1f} {y:.1f})'><circle r='10' fill='#1b2340' fill-opacity='.75'/>"
            "<path d='M-6,-6 L6,6 M6,-6 L-6,6' stroke='#f4f6fb' stroke-width='2.4' stroke-linecap='round'/>"
            "<path d='M-7,-3 L-3,-7 M7,-3 L3,-7' stroke='#ffd166' stroke-width='2' stroke-linecap='round'/></g>")


def kisi2(x, y, govde, s=1.0, sapka=None, id_=None, tik=False, gizli=False, ek=""):
    i = f" id='{id_}'" if id_ else ""
    c = " class='iz-gizli'" if gizli else ""
    sp = {"migfer": "<path d='M-8,-33 Q0,-46 8,-33 Z' fill='#9aa4b8' stroke='#1b2340' stroke-width='1'/>",
          "kavuk": "<path d='M-8,-35 Q-9,-48 0,-49 Q9,-48 8,-35 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/><path d='M-8,-36 L8,-36' stroke='#d9a441' stroke-width='2'/>",
          "sarik": "<ellipse cx='0' cy='-37' rx='8.5' ry='4.5' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"}.get(sapka, "")
    return (f"<g{i}{c} transform='translate({x} {y}) scale({s})'><path d='M-11,0 Q-12,-24 0,-25 Q12,-24 11,0 Z' fill='{govde}' stroke='#1b2340' stroke-width='1'/>"
            f"<circle cy='-31' r='7' fill='#e9cfa8' stroke='#1b2340' stroke-width='1'/>{sp}{ek}</g>")


def kadirga(s=1.0, renk="#c0563a"):
    return (f"<g transform='scale({s})'><path d='M-16,0 L16,0 L12,6 L-12,6 Z' fill='#6b4a2b' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<path d='M{a},5 L{a - 3},11' stroke='#3d2b1f' stroke-width='1'/>" for a in (-9, -4, 1, 6, 11))
            + f"<path d='M0,0 L0,-15' stroke='#3d2b1f' stroke-width='1.4'/><path d='M1,-14 L11,-3 L1,-3 Z' fill='{renk}' stroke='#1b2340' stroke-width='.6'/></g>")


def kalyon(x, y, s=1.0):
    """Büyük, ağır yelkenli (Haçlı gemisi; sembolsüz)."""
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-20,2 L20,2 L15,11 L-15,11 Z' fill='#5a3d24' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-14,2 L-14,-6 L-6,-6 L-6,2' fill='#6b4a2b' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-3,2 L-3,-24 M8,2 L8,-18' stroke='#3d2b1f' stroke-width='1.6'/>"
            "<path d='M-12,-21 L6,-21 L4,-6 L-10,-6 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='.7'/><path d='M-11,-15 L5,-15' stroke='#c0563a' stroke-width='2'/>"
            "<path d='M1,-15 L16,-15 L14,-3 L3,-3 Z' fill='#eef1f7' stroke='#1b2340' stroke-width='.7'/></g>")


def sandik(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><rect x='-9' y='-6' width='18' height='12' rx='2' fill='#2f9e6e' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-9,-6 Q0,-13 9,-6' fill='#3fb37f' stroke='#1b2340' stroke-width='1'/><rect x='-2' y='-3' width='4' height='5' fill='#ffd166'/></g>")


def saray(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><rect x='-14' y='-6' width='28' height='12' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-14,-6 L0,-14 L14,-6 Z' fill='#9fb0e0' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-9,6 L-9,0 M-3,6 L-3,0 M3,6 L3,0 M9,6 L9,0' stroke='#7d8bb8' stroke-width='2'/></g>")


def bugday(x, y):
    return (f"<g transform='translate({x:.1f} {y:.1f})'><path d='M0,10 L0,-8' stroke='#c99a06' stroke-width='1.6'/>"
            + "".join(f"<ellipse cx='{s * 3}' cy='{yy}' rx='2.4' ry='4' fill='#e9c23b' stroke='#7e5a10' stroke-width='.6' transform='rotate({s * 30} {s * 3} {yy})'/>"
                      for yy in (-6, -1, 4) for s in (-1, 1)) + "</g>")


def kalkan(x, y, s=1.0):
    return (f"<g transform='translate({x:.1f} {y:.1f}) scale({s})'><path d='M0,-12 L10,-8 L9,3 Q6,10 0,13 Q-6,10 -9,3 L-10,-8 Z' fill='{OSM}' stroke='#fff' stroke-width='1.5'/>"
            "<path d='M-4,0 L-1,3.5 L5,-3.5' stroke='#fff' stroke-width='2' fill='none' stroke-linecap='round'/></g>")


def baharat(s=1.0):
    return (f"<g transform='scale({s})'><path d='M-7,6 Q-9,-2 -4,-5 L4,-5 Q9,-2 7,6 Z' fill='#d9480f' stroke='#1b2340' stroke-width='1'/>"
            "<circle cx='-2' cy='0' r='1.3' fill='#ffd166'/><circle cx='2.5' cy='2' r='1.3' fill='#ffd166'/></g>")


def kutu(id_, x, y, w, satirlar, renk="#ffd166", boy=11):
    h = 12 + 15 * len(satirlar)
    t = "".join(f"<text x='{x + w / 2}' y='{y + 18 + 15 * i}' text-anchor='middle' fill='{'#fff' if i else renk}' font-size='{boy}' font-weight='700'>{s}</text>"
                for i, s in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='9' fill='#1b2340' fill-opacity='.9' stroke='{renk}'/>{t}</g>"


NOT = lbl("e-harita", 392, 40, ["Harita sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end")

# ---------- Bölüm 1: Yavuz ve Memlükler ----------
_cal = PM(44.0, 39.1)
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Yavuz ve Memlükler'>" + _ZEMIN
    + harita(PM, "kb1")
    + alan(PM, "r-osm", _osm, op=".7", gizli=False, ek=" data-tik='1'")
    + alan(PM, "r-safevi", _safevi, renk="#b886d9", op=".6", gizli=False, ek=" data-tik='1'")
    + alan(PM, "r-memluk", _memluk, renk="#e0a03a", op=".6", gizli=False, ek=" data-tik='1'")
    + denizler(PM)
    + ok(PM, "baharat", [(51.5, 20.0), (42.0, 19.7), (39.5, 22.0), (37.0, 25.5), (34.8, 28.2), (33.0, 29.8), (31.3, 30.6), (30.0, 31.8), (27.5, 33.5)],
         renk="#ff9f43", w=2.6)
    + ok(PM, "ok-cal", [(36.0, 39.6), (39.5, 39.6), (42.8, 39.2)], renk="#fff", w=2.4)
    + kilic(*_cal, "m-cal")
    + ok(PM, "ok-guney", [(34.5, 38.6), (35.6, 37.0), (36.3, 35.3)], renk="#ffd166", w=3)
    + sehir(PM, "e-kahire", 31.24, 30.05, "Kahire", dx=-4, dy=-9)
    + sehir(PM, "e-mekke", 39.83, 21.42, "Mekke", dx=-24, dy=4)
    + sehir(PM, "e-medine", 39.61, 24.47, "Medine", dx=-26, dy=4)
    + sehir(PM, "c-ist", 28.98, 41.01, "İstanbul", dy=-9, gizli=False)
    + "</g>"
    + zaman(4)
    + lbl("e-osm", 120, 104, ["Osmanlı"], boy=12, renk="#b8ffd6", gizli=False)
    + lbl("e-safevi", 346, 120, ["Safevi Devleti"], boy=12, renk="#f0dcff")
    + lbl("e-cal", 290, 98, ["Çaldıran 1514"], boy=11, renk="#fff")
    + lbl("e-dogu", 290, 112, ["doğu sınırı güçlendi"], boy=10.5, renk="#b8ffd6")
    + lbl("e-memluk", 232, 210, ["Memlük Devleti"], boy=12, renk="#ffe1b0")
    + lbl("e-misir", 104, 230, ["Mısır"], boy=11, renk="#fff")
    + lbl("e-suriye", 248, 168, ["Suriye"], boy=11, renk="#fff")
    + lbl("e-hicaz", 268, 262, ["Hicaz"], boy=11, renk="#fff")
    + lbl("e-halife", 100, 180, ["Abbasi halifesi", "Kahire’de"], boy=10, renk="#ffd166")
    + lbl("e-bahar", 120, 290, ["Baharat Yolu (gösteriyoruz)"], boy=10.5, renk="#ffb37a")
    + lbl("e-catisma", 200, 290, ["dinî, siyasi, ekonomik güç → çıkar çatışması"], boy=11, renk="#ff9f9f")
    + NOT
    + "</svg>"
)

# ---------- Bölüm 2: Turnadağ, Mercidabık, Ridaniye ----------
_sina = [(32.4, 31.1), (34.3, 31.3), (34.9, 29.5), (34.3, 27.75), (33.6, 28.3), (32.6, 29.9)]
_y = lambda pts: "M" + " L".join("{:.1f},{:.1f}".format(*PM2(*q)) for q in pts)
_Y1 = [(33.2, 39.3), (35.0, 38.6), (36.6, 37.4), (37.25, 36.6)]
_Y2 = [(37.25, 36.6), (36.6, 35.2), (35.9, 33.6), (35.0, 32.0), (34.2, 31.0), (33.2, 30.6)]
_Y3 = [(33.2, 30.6), (32.3, 30.4), (31.6, 30.3)]
_o0 = PM2(*_Y1[0])
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Mısır Seferi'>" + _ZEMIN
    + harita(PM2, "kb2")
    + alan(PM2, "r-osm", _osm, op=".6", gizli=False)
    + alan(PM2, "r-memluk", _memluk, renk="#e0a03a", op=".55", gizli=False)
    + alan(PM2, "r-yeni", _memluk, op=".6")
    + leke(PM2, "dulkadir", 37.0, 37.85, .75, .4, "#d9480f", op=".75")
    + f"<path id='col' class='iz-gizli' d='{yol_d(PM2, _sina)}' fill='#f2d48a' stroke='#c99a06' stroke-width='1' stroke-dasharray='2 3'/>"
    + denizler(PM2)
    + f"<path id='y-1' d='{_y(_Y1)}' fill='none' stroke='none'/><path id='y-2' d='{_y(_Y2)}' fill='none' stroke='none'/><path id='y-3' d='{_y(_Y3)}' fill='none' stroke='none'/>"
    + f"<path id='iz1' class='iz-gizli' d='{_y(_Y1)}' fill='none' stroke='#fff' stroke-width='2' stroke-dasharray='4 4'/>"
    + f"<path id='iz2' class='iz-gizli' d='{_y(_Y2)}' fill='none' stroke='#fff' stroke-width='2' stroke-dasharray='4 4'/>"
    + f"<path id='iz3' class='iz-gizli' d='{_y(_Y3)}' fill='none' stroke='#fff' stroke-width='2' stroke-dasharray='4 4'/>"
    + kilic(*PM2(37.2, 38.25), "m-turna") + kilic(*PM2(37.25, 36.6), "m-merci") + kilic(*PM2(31.7, 30.45), "m-rida")
    + sehir(PM2, "e-kahire", 31.24, 30.05, "Kahire", dx=-8, dy=18)
    + f"<g id='ordu' class='iz-gizli' transform='translate({_o0[0]:.1f} {_o0[1]:.1f})'>" + kisi2(-8, 8, "#2f9e6e", .42, "migfer") + kisi2(2, 8, "#2f9e6e", .42, "migfer") + kisi2(12, 8, "#2f9e6e", .42, "migfer") + "</g>"
    + "</g>"
    + "<rect width='400' height='24' fill='#1b2340' fill-opacity='.85'/>" + lbl("t-sefer", 200, 17, ["MISIR SEFERİ · 1516–1517"], boy=13, renk="#ffd166", gizli=False)
    + lbl("e-osm", 150, 56, ["Osmanlı"], boy=12, renk="#b8ffd6", gizli=False)
    + lbl("e-memluk", 300, 200, ["Memlük Devleti"], boy=12, renk="#ffe1b0", gizli=False)
    + lbl("e-turna", 300, 50, ["Turnadağ 1515"], boy=11, renk="#fff")
    + lbl("e-dulk", 300, 64, ["Dulkadiroğulları: son Anadolu beyliği"], boy=10, renk="#ffd166", anc="middle")
    + lbl("e-lider", 200, 290, ["iki devlet de Türk-İslam dünyasının lideri olmak istiyordu"], boy=10.5, renk="#ff9f9f")
    + lbl("e-merci", 340, 138, ["Mercidabık 1516"], boy=11, renk="#fff")
    + lbl("e-sina", 218, 278, ["Sina Çölü"], boy=11, renk="#7e5a10").replace("stroke='#1b2340'", "stroke='#f2d48a'")
    + lbl("e-rida", 96, 216, ["Ridaniye 1517"], boy=11, renk="#fff")
    + lbl("e-misir", 200, 290, ["Kahire’ye girildi · Mısır Osmanlı’ya katıldı"], boy=11, renk="#b8ffd6")
    + lbl("e-harita", 12, 40, ["Harita sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="start")
    + "</svg>"
)

# ---------- Bölüm 3: Siyasi ve ekonomik sonuçlar ----------
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Mısır Seferinin sonuçları'>" + _ZEMIN
    + harita(PM, "kb3")
    + alan(PM, "r-osm", _osm, op=".7", gizli=False)
    + alan(PM, "r-safevi", _safevi, renk="#b886d9", op=".45", gizli=False)
    + alan(PM, "r-memluk", _memluk, renk="#e0a03a", op=".55", gizli=False)
    + alan(PM, "r-yeni", _memluk, op=".72")
    + denizler(PM, deniz_id=True)
    + f"<path id='y-bahar' d='{yol_d(PM, [(51.5, 20.0), (42.0, 19.7), (39.5, 22.0), (37.0, 25.5), (34.8, 28.2), (33.0, 29.8), (31.3, 30.6), (30.0, 31.8), (27.5, 33.5)], kapali=False)}' fill='none' stroke='none'/>"
    + ok(PM, "bahar", [(51.5, 20.0), (42.0, 19.7), (39.5, 22.0), (37.0, 25.5), (34.8, 28.2), (33.0, 29.8), (31.3, 30.6), (30.0, 31.8), (27.5, 33.5)], renk="#ff9f43", w=2.6)
    + "<g id='kalkan' class='iz-gizli'>" + kalkan(*PM(34.5, 23.2), 1.2) + kalkan(*PM(39.0, 32.0), 1.0) + "</g>"
    + "<g id='ekonomi' class='iz-gizli'>" + kese(*PM(29.5, 27.5)) + bugday(*PM(31.2, 27.0)) + bugday(*PM(32.2, 27.3)) + "</g>"
    + f"<g id='spice' class='iz-gizli' transform='translate({PM(51.5, 20.0)[0]:.1f} {PM(51.5, 20.0)[1]:.1f})'>" + baharat(1.1) + "</g>"
    + "</g>"
    + "<rect width='400' height='24' fill='#1b2340' fill-opacity='.85'/>" + lbl("t-son", 200, 17, ["MISIR SEFERİ'NİN SONUÇLARI"], boy=13, renk="#ffd166", gizli=False)
    + kutu("katilan", 236, 210, 158, ["Osmanlı’ya katıldı:", "Suriye · Filistin · Mısır", "Sina · Arap Yarımadası"], renk="#b8ffd6", boy=10.5)
    + lbl("e-guney", 140, 286, ["güney sınırları güvende"], boy=11, renk="#b8ffd6")
    + lbl("e-dakdeniz", 88, 150, ["Doğu Akdeniz’de", "hâkimiyet güçlendi"], boy=10.5, renk="#ffd166")
    + lbl("e-hint", 330, 290, ["Hindistan’dan →"], boy=10, renk="#ffb37a")
    + lbl("e-bahar", 200, 112, ["Baharat Yolu Osmanlı denetiminde", "Doğu–Batı ticaretinde etki arttı"], boy=10.5, renk="#ffb37a")
    + lbl("e-vergi", 88, 270, ["vergiler · verimli tarım"], boy=10.5, renk="#ffd166")
    + NOT
    + "</svg>"
)

# ---------- Bölüm 4: Dinî sonuçlar ----------
_ka, _ist = PM(31.24, 30.05), PM(28.98, 41.01)
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Dinî sonuçlar'>" + _ZEMIN
    + harita(PM, "kb4")
    + alan(PM, "r-osm", _osm, op=".7", gizli=False)
    + alan(PM, "r-yeni", _memluk, op=".7", gizli=False)
    + alan(PM, "r-safevi", _safevi, renk="#b886d9", op=".45", gizli=False)
    + denizler(PM)
    + sehir(PM, "e-mekke", 39.83, 21.42, "Mekke", dx=-24, dy=4, yildiz=True)
    + sehir(PM, "e-medine", 39.61, 24.47, "Medine", dx=-27, dy=4, yildiz=True)
    + sehir(PM, "c-kahire", 31.24, 30.05, "Kahire", dx=-8, dy=-9, gizli=False)
    + sehir(PM, "c-ist", 28.98, 41.01, "İstanbul", dx=0, dy=-10, gizli=False)
    + f"<path id='y-emanet' d='M{_ka[0]:.1f},{_ka[1]:.1f} Q{_ka[0] - 30:.1f},{(_ka[1] + _ist[1]) / 2:.1f} {_ist[0]:.1f},{_ist[1] + 8:.1f}' fill='none' stroke='none'/>"
    + f"<path id='iz-emanet' class='iz-gizli iz-akis' d='M{_ka[0]:.1f},{_ka[1]:.1f} Q{_ka[0] - 30:.1f},{(_ka[1] + _ist[1]) / 2:.1f} {_ist[0]:.1f},{_ist[1] + 8:.1f}' fill='none' stroke='#b8ffd6' stroke-width='2'/>"
    + f"<g id='emanet' class='iz-gizli' transform='translate({_ka[0]:.1f} {_ka[1]:.1f})'>" + sandik(0, 0) + "</g>"
    + "<g id='topkapi' class='iz-gizli'>" + saray(_ist[0] + 26, _ist[1] - 22) + "</g>"
    + "</g>"
    + "<rect width='400' height='24' fill='#1b2340' fill-opacity='.85'/>" + lbl("t-dini", 200, 17, ["DİNÎ SONUÇLAR"], boy=13, renk="#ffd166", gizli=False)
    + kutu("saygin", 236, 140, 156, ["İslam dünyasında", "saygınlık arttı"], renk="#b8ffd6")
    + kutu("halife", 236, 34, 156, ["Yavuz’dan sonra", "padişahlar: halife unvanı"], renk="#ffd166")
    + kutu("etki", 236, 86, 156, ["İslam dünyasında", "etkisi arttı"], renk="#ffd166")
    + lbl("e-emanet", 132, 196, ["kutsal emanetler", "(Hırka-i Saadet, Sakal-ı Şerif…)"], boy=10, renk="#fff")
    + lbl("e-topkapi", 112, 84, ["Topkapı Sarayı’nda", "koruma altında"], boy=10.5, renk="#b8ffd6", anc="start")
    + lbl("e-harita", 392, 294, ["Harita sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end")
    + "</svg>"
)

# ---------- Bölüm 5: Kanuni, denizler, Barbaros ----------
_hd = PA(17.0, 38.8)
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kanuni ve Barbaros'>" + _ZEMIN
    + harita(PA, "kb5")
    + alan(PA, "r-kanuni", _kanuni, op=".55")
    + alan(PA, "r-osm", _osm_bat, op=".65", gizli=False)
    + alan(PA, "r-misir", _memluk, op=".65", gizli=False)
    + atlantik(PA) + denizler(PA)
    + "<g id='donanma' class='iz-gizli'>" + "".join(f"<g transform='translate({PA(lo, la)[0]:.1f} {PA(lo, la)[1]:.1f})'>{kadirga(.6)}</g>"
                                                   for lo, la in ((25.2, 38.6), (26.6, 37.3), (24.5, 36.6), (27.8, 35.6))) + "</g>"
    + "".join(sehir(PA, f"e-{k}", lo, la, ad, dy=-8, boy=10) for k, lo, la, ad in
              (("isp", -3.7, 40.4, "İspanya"), ("por", -8.0, 39.6, "Portekiz"), ("ven", 12.33, 45.44, "Venedik"), ("pap", 12.5, 41.9, "Papalık")))
    + "<g id='birlesme' class='iz-gizli'>" + "".join(ok(PA, f"b{i}", pts, renk="#e6dcff", w=2, gizli=False) for i, pts in enumerate(
        ([(-3.7, 40.0), (5.0, 39.3), (15.6, 38.9)], [(-8.0, 39.2), (-2.0, 37.6), (6.0, 38.3), (15.6, 38.6)], [(12.6, 45.0), (15.5, 42.5), (17.0, 39.9)], [(12.8, 41.6), (15.0, 40.6), (16.4, 39.6)]))) + "</g>"
    + f"<g id='hacli' class='iz-gizli'>{kalyon(_hd[0], _hd[1] - 6, .55)}{kalyon(_hd[0] + 14, _hd[1] + 6, .5)}</g>"
    + "</g>"
    + zaman(5)
    + lbl("e-kanuni", 300, 62, ["1520: I. Süleyman (Kanuni)"], boy=11, renk="#ffd166")
    + lbl("e-genis", 300, 76, ["doğuda ve batıda zaferler"], boy=10, renk="#b8ffd6")
    + kutu("onem", 112, 236, 176, ["Denizde üstünlük neden?", "fetihler kalıcı olsun", "ticaret yolları güvende olsun"], renk="#ffd166", boy=10.5)
    + lbl("e-donanma", 300, 220, ["güçlü donanma ·", "eğitimli denizciler"], boy=10, renk="#fff")
    + "<g id='barbaros' class='iz-gizli'><rect x='8' y='190' width='96' height='100' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#ffd166'/>"
    + kisi2(56, 252, "#2b5d8e", 1.2, "kavuk", id_="p-barbaros")
    + "<text x='56' y='268' text-anchor='middle' fill='#fff' font-size='10' font-weight='700'>Barbaros</text>"
    + "<text x='56' y='281' text-anchor='middle' fill='#fff' font-size='10' font-weight='700'>Hayreddin Paşa</text></g>"
    + lbl("e-kaptan", 56, 182, ["1534: kaptanıderya"], boy=10.5, renk="#ffd166")
    + lbl("e-hacli", 150, 160, ["Haçlı donanması", "başında Andrea Doria"], boy=10, renk="#e6dcff")
    + "</svg>"
)

# ---------- Bölüm 6: Preveze ----------
PI = gorunum(14, 30, 45, 34.5, 8, 120, 32, 112)
_pv = PI(20.75, 38.95)


def _hilal_konum():
    return [(95 * (1 - math.cos(math.radians(a))), 78 * math.sin(math.radians(a))) for a in (-70, -46, -23, 0, 23, 46, 70)]


S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Preveze Deniz Zaferi'>" + _ZEMIN
    + "<clipPath id='kb6'><rect width='400' height='300' rx='22'/></clipPath><g clip-path='url(#kb6)'>"
    + f"<rect width='400' height='300' fill='{DENIZ}'/>"
    + "".join(f"<path d='M{x},{y} q6,-4 12,0 q6,4 12,0' stroke='#4a7fb5' stroke-width='1.4' fill='none'/>" for x, y in
              ((40, 60), (150, 50), (250, 70), (340, 54), (80, 250), (200, 270), (300, 240), (360, 290), (20, 180), (230, 160)))
    + "<g id='osm-duz'>" + "".join(f"<g transform='translate(60 {y})'>{kadirga(.75)}</g>" for y in (90, 120, 150, 180, 210, 240)) + "</g>"
    + "<path id='y-ileri' d='M70,162 L120,162' fill='none' stroke='none'/>"
    + "<g id='osm-hilal' class='iz-gizli' transform='translate(70 162)'>" + "".join(f"<g transform='translate({x:.1f} {y:.1f})'>{kadirga(.75)}</g>" for x, y in _hilal_konum()) + "</g>"
    + "<g id='atis' class='iz-gizli'>" + "".join(f"<path class='iz-akis' d='M{x1},{y1} L{x2},{y2}' stroke='#ffd166' stroke-width='2.4' fill='none'/>"
                                                for (x1, y1), (x2, y2) in (((192, 90), (288, 103)), ((136, 132), (316, 142)), ((136, 192), (290, 184)), ((192, 234), (318, 222)))) + "</g>"
    + "<path id='y-cekil' d='M0,0 L150,-40' fill='none' stroke='none'/>"
    + "<g id='hacli' transform='translate(0 0)'>" + "".join(kalyon(x, y, 1.05) for x, y in ((300, 105), (328, 145), (302, 185), (330, 225), (356, 180))) + "</g>"
    + "</g>"
    + "<rect width='400' height='24' fill='#1b2340' fill-opacity='.85'/>" + lbl("t-pv", 200, 17, ["PREVEZE DENİZ ZAFERİ · 27 EYLÜL 1538"], boy=13, renk="#ffd166", gizli=False)
    + "<g id='mini'><clipPath id='kb6m'><rect x='8' y='32' width='112' height='80' rx='8'/></clipPath><g clip-path='url(#kb6m)'>"
    + f"<rect x='8' y='32' width='112' height='80' fill='{KARA}'/><path d='{yol_d(PI, AKDENIZ)}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='.8'/>"
    + f"<path d='{yol_d(PI, ADALAR[0])}' fill='{KARA}' stroke='{KIYI}' stroke-width='.6'/></g>"
    + "<rect x='8' y='32' width='112' height='80' rx='8' fill='none' stroke='#ffd166' stroke-width='1.5'/></g>"
    + sehir(PI, "e-pv", 20.75, 38.95, "Preveze", dx=-6, dy=-7, yildiz=True, boy=10)
    + lbl("e-osm", 74, 290, ["Osmanlı donanması"], boy=11, renk="#b8ffd6", gizli=False)
    + lbl("e-hac", 330, 290, ["Haçlı donanması"], boy=11, renk="#e6dcff", gizli=False)
    + lbl("e-hilal", 112, 70, ["hilal düzeni"], boy=11, renk="#ffd166")
    + lbl("e-hiz", 210, 290, ["hızlı kadırgalar"], boy=11, renk="#ffd166")
    + lbl("e-menzil", 260, 64, ["uzun menzilli toplar"], boy=11, renk="#ffd166")
    + kutu("sonuc", 196, 92, 196, ["Preveze’den sonra", "denizlerde de güçlü devlet", "Akdeniz âdeta bir “Türk gölü”"], renk="#b8ffd6", boy=10.5)
    + lbl("e-ganimet", 296, 178, ["ganimet ve esir"], boy=11, renk="#fff")
    + lbl("e-eko", 294, 196, ["deniz ticaret yolları güvende →", "ekonomiye katkı"], boy=10.5, renk="#ffd166")
    + lbl("e-gun", 294, 238, ["27 Eylül: Preveze Deniz Zaferi", "ve Deniz Kuvvetleri Günü (1944’ten beri)"], boy=10, renk="#fff")
    + "</svg>"
)

IZLE = {
    "baslik": "Mısır Seferi ve Preveze",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 0, "c": "Yavuz Sultan Selim 1514'te Çaldıran'da {Safevileri|Memlükleri} yendi."},
            {"i": 4, "c": "Barbaros 1538'de Preveze'de Haçlı donanmasını {hilal|kare} düzeniyle yendi."}],
    "bolumler": [
        {
            "baslik": "Yavuz ve Memlükler",
            "sahne": S1,
            "adimlar": [
                {"s": "II. Bayezid'den sonra, 1512 yılında Yavuz Sultan Selim Osmanlı tahtına çıktı. Haritada sınırları kabaca gösteriyoruz.",
                 "vurgu": ["z4", "r-osm"], "isaret": "r-osm"},
                {"s": "Yavuz, ilk olarak devlet için büyük tehdit oluşturan Safevi Devleti üzerine sefere çıktı.",
                 "ac": ["e-safevi", "ok-cal"], "vurgu": ["r-safevi"], "isaret": "e-safevi"},
                {"s": "1514'te Çaldıran Savaşı'nı kazanarak devletin doğu sınırlarını güçlendirdi.",
                 "ac": ["m-cal", "e-cal", "e-dogu"], "vurgu": ["m-cal"], "isaret": "m-cal"},
                {"s": "Ardından güney sınırlarını da güvenli hâle getirmek için Memlük Devleti ile mücadeleye başladı.",
                 "kapa": ["ok-cal", "e-dogu"], "ac": ["ok-guney", "e-memluk"], "vurgu": ["r-memluk"], "isaret": "ok-guney"},
                {"s": "Memlükler Mısır, Suriye ve Hicaz gibi önemli bölgeleri yönetiyordu.",
                 "ac": ["e-misir", "e-suriye", "e-hicaz"], "vurgu": ["r-memluk"], "isaret": "e-misir"},
                {"s": "Kahire'deki Abbasi halifesi onların himayesindeydi. Mekke ve Medine de onların korumasındaydı.",
                 "ac": ["e-kahire", "e-halife", "e-mekke", "e-medine"], "vurgu": ["e-mekke", "e-medine"], "isaret": "e-kahire"},
                {"s": "Hindistan'dan Akdeniz'e uzanan Baharat Yolu'ndaki ticareti büyük ölçüde kontrol ediyor, buradan önemli gelir elde ediyorlardı.",
                 "kapa": ["e-halife"], "ac": ["baharat", "e-bahar"], "vurgu": ["e-bahar"], "isaret": "baharat"},
                {"s": "Memlüklerin dinî, siyasi ve ekonomik gücü, Osmanlı ile çıkarlarının çatışmasına neden oluyordu.",
                 "kapa": ["e-bahar"], "ac": ["e-catisma"], "vurgu": ["r-memluk", "r-osm"], "isaret": "e-catisma"},
                {"s": "Akılda kalsın: Yavuz önce Çaldıran'da Safevileri yendi, sonra Memlüklerle mücadeleye başladı.",
                 "kapa": ["e-catisma", "baharat", "ok-guney"], "vurgu": ["m-cal"], "isaret": "m-cal"},
            ],
            "ozet": [2, 4, 6],
            "ara": {"sonra": 3, "soru": "Yavuz önce hangi devletin üzerine gitti? Dokun.", "hedef": "r-safevi", "dokun": ["r-osm", "r-safevi", "r-memluk"], "es": {"m-cal": "r-safevi"}, "gizle": ["ok-guney"]},
            "sor": {"soru": "Memlüklerin yönettiği topraklara dokun.",
                    "hedef": "r-memluk", "ad": "Memlük Devleti",
                    "ipucu": "Memlükler Mısır'ı, Suriye'yi ve Hicaz'ı yönetiyordu; Kahire onlardaydı. Hatırla."},
        },
        {
            "baslik": "Mercidabık ve Ridaniye",
            "sahne": S2,
            "adimlar": [
                {"s": "Güney sınırlarının güvenliğini sağlamak isteyen Osmanlı, 1515'te Turnadağ Savaşı ile Dulkadiroğulları Beyliği'ne son verdi.",
                 "ac": ["dulkadir", "m-turna", "e-turna"], "vurgu": ["dulkadir"], "isaret": "m-turna"},
                {"s": "Böylece Dulkadiroğulları, Osmanlı'ya katılan son Anadolu beyliği oldu.",
                 "ac": ["e-dulk"], "vurgu": ["e-dulk"], "isaret": "e-dulk"},
                {"s": "Türk-İslam dünyasının lideri olmak isteyen iki devlet arasında gerginlik arttı ve savaş kaçınılmaz oldu.",
                 "ac": ["e-lider"], "vurgu": ["r-memluk", "r-osm"], "isaret": "e-lider"},
                {"s": "Yavuz Sultan Selim ordusuyla Suriye'ye doğru yola çıktı. 1516'da Mercidabık Savaşı'nı Osmanlı ordusu kazandı.",
                 "kapa": ["e-lider", "e-dulk"], "ac": ["ordu", "iz1"], "yol": {"n": "ordu", "p": ["y-1"]}, "sure": 3800, "isaret": "ordu"},
                {"s": "Mercidabık zaferinden sonra Yavuz Mısır'a yöneldi. Osmanlı ordusu zorlu şartlar altında Sina Çölü'nü geçti.",
                 "ac": ["m-merci", "e-merci", "col", "e-sina", "iz2"], "yol": {"n": "ordu", "p": ["y-2"]}, "sure": 4600, "isaret": "ordu"},
                {"s": "Ordu 1517'de Ridaniye'ye ulaştı. Memlükler güçlü bir direniş gösterdi ama Osmanlı ordusu yine kazandı.",
                 "kapa": ["e-sina"], "ac": ["iz3", "m-rida", "e-rida"], "yol": {"n": "ordu", "p": ["y-3"]}, "isaret": "m-rida"},
                {"s": "Yavuz Kahire'ye girerek Memlük Devleti'ne son verdi ve Mısır'ı Osmanlı topraklarına kattı.",
                 "ac": ["e-kahire", "r-yeni", "e-misir"], "vurgu": ["r-yeni"], "isaret": "e-kahire"},
                {"s": "Akılda kalsın: Mercidabık 1516'da, Ridaniye 1517'de kazanıldı. Mısır Osmanlı'ya katıldı.",
                 "kapa": ["e-misir"], "vurgu": ["m-merci", "m-rida"], "isaret": "m-merci"},
            ],
            "ozet": [3, 4, 6],
            "ara": {"sonra": 3, "soru": "Dulkadiroğulları Beyliği neresiydi? Dokun.", "hedef": "dulkadir", "dokun": ["dulkadir", "r-osm", "r-memluk"], "es": {"m-turna": "dulkadir"}},
            "sor": {"soru": "Dulkadiroğulları, Osmanlı'ya katılan nasıl bir beylik oldu?",
                    "secenekler": ["İlk Anadolu beyliği", "Son Anadolu beyliği"], "dogru": 1,
                    "ipucu": "Turnadağ Savaşı'ndan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Siyasi ve ekonomik sonuçlar",
            "sahne": S3,
            "adimlar": [
                {"s": "Mısır Seferi'nin önemli sonuçları oldu. Memlüklerin toprakları olan Suriye, Filistin, Mısır, Sina ve Arap Yarımadası Osmanlı'ya katıldı.",
                 "ac": ["r-yeni", "katilan"], "vurgu": ["r-yeni"], "isaret": "katilan"},
                {"s": "Osmanlı Devleti'nin güney sınırları güvence altına alındı.",
                 "kapa": ["katilan"], "ac": ["kalkan", "e-guney"], "vurgu": ["kalkan"], "isaret": "kalkan"},
                {"s": "Doğu Akdeniz'de Osmanlı hâkimiyeti güçlendi.",
                 "kapa": ["e-guney"], "ac": ["e-dakdeniz"], "vurgu": ["d-ak"], "isaret": "e-dakdeniz"},
                {"s": "Hindistan ve Güneydoğu Asya'dan çıkan baharatlar, Orta Doğu üzerinden Avrupa'ya taşınıyordu.",
                 "kapa": ["e-dakdeniz"], "ac": ["bahar", "e-hint", "spice"], "yol": {"n": "spice", "p": ["y-bahar"]}, "sure": 4500, "isaret": "spice"},
                {"s": "Bu Baharat Yolu Osmanlı'nın denetimine geçti. Doğu–Batı ticaretinde Osmanlı'nın etkisi arttı.",
                 "kapa": ["e-hint"], "ac": ["e-bahar"], "vurgu": ["bahar"], "isaret": "e-bahar"},
                {"s": "Mısır'dan alınan vergiler ve verimli tarım alanları Osmanlı ekonomisini güçlendirdi.",
                 "kapa": ["e-bahar", "spice"], "ac": ["ekonomi", "e-vergi"], "vurgu": ["ekonomi"], "isaret": "ekonomi"},
                {"s": "Akılda kalsın: Mısır Seferi ile sınırlar güvene alındı, ekonomi güçlendi.",
                 "kapa": ["e-vergi", "bahar"], "vurgu": ["r-yeni"], "isaret": "kalkan"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 2, "soru": "Osmanlı'ya yeni katılan topraklar hangisi? Dokun.", "hedef": "r-yeni", "dokun": ["r-yeni", "r-osm", "r-safevi"]},
            "sor": {"soru": "Mısır Seferi'nden sonra Osmanlı hâkimiyetinin güçlendiği denize dokun.",
                    "hedef": "d-ak", "ad": "Akdeniz",
                    "ipucu": "Mısır'ın ve Suriye'nin kıyıları hangi denize bakıyor? Hatırla."},
        },
        {
            "baslik": "Dinî sonuçlar",
            "sahne": S4,
            "adimlar": [
                {"s": "Mısır Seferi'nin dinî sonuçları da oldu. Mekke ve Medine Osmanlı topraklarına katıldı.",
                 "ac": ["e-mekke", "e-medine"], "vurgu": ["e-mekke", "e-medine"], "isaret": "e-medine"},
                {"s": "Böylece Osmanlı Devleti'nin İslam dünyasındaki saygınlığı arttı.",
                 "ac": ["saygin"], "vurgu": ["saygin"], "isaret": "saygin"},
                {"s": "Yavuz Sultan Selim'den sonra Osmanlı padişahları halife unvanını taşımaya başladı.",
                 "ac": ["halife"], "vurgu": ["halife"], "isaret": "halife"},
                {"s": "Halife unvanıyla Osmanlı Devleti'nin İslam dünyasındaki etkisi arttı.",
                 "ac": ["etki"], "vurgu": ["etki"], "isaret": "etki"},
                {"s": "Hırka-i Saadet, Sakal-ı Şerif, Hazreti Muhammed'in kılıcı ve mührü gibi kutsal emanetler İstanbul'a getirildi.",
                 "ac": ["emanet", "iz-emanet", "e-emanet"], "yol": {"n": "emanet", "p": ["y-emanet"]}, "sure": 4800, "isaret": "emanet"},
                {"s": "Kutsal emanetler Topkapı Sarayı'nda koruma altına alındı.",
                 "kapa": ["e-emanet", "iz-emanet"], "ac": ["topkapi", "e-topkapi"], "vurgu": ["topkapi"], "isaret": "topkapi"},
                {"s": "Akılda kalsın: Mekke ve Medine Osmanlı'ya katıldı; kutsal emanetler Topkapı Sarayı'nda korundu.",
                 "kapa": ["etki", "saygin"], "vurgu": ["e-mekke", "e-medine", "topkapi"], "isaret": "topkapi"},
            ],
            "ozet": [0, 2, 5],
            "ara": {"sonra": 4, "soru": "Kutsal emanetler hangi şehre getirildi? Dokun.", "hedef": "c-ist", "dokun": ["c-ist", "c-kahire"], "gizle": ["emanet", "iz-emanet"]},
            "sor": {"soru": "Osmanlı padişahlarının halife unvanını taşıması neyi artırdı?",
                    "secenekler": ["İslam dünyasındaki etkisini", "Avrupa'daki topraklarını"], "dogru": 0,
                    "ipucu": "Pusula halife unvanından hemen sonra neyin arttığını söyledi. Hatırla."},
        },
        {
            "baslik": "Kanuni ve Barbaros",
            "sahne": S5,
            "adimlar": [
                {"s": "1520'de Yavuz Sultan Selim vefat edince yerine oğlu I. Süleyman, yani Kanuni tahta geçti.",
                 "ac": ["e-kanuni"], "vurgu": ["z5", "e-kanuni"], "isaret": "e-kanuni"},
                {"s": "Bu dönemde doğuda ve batıda büyük zaferler kazanıldı. Osmanlı sınırları oldukça genişledi. Sınırları kabaca gösteriyoruz.",
                 "ac": ["r-kanuni", "e-genis"], "vurgu": ["r-kanuni"], "isaret": "r-kanuni"},
                {"s": "Osmanlı, fetihlerin kalıcı olması ve ticaret yollarının güvenliği için denizlerde üstün olmanın önemini biliyordu.",
                 "kapa": ["e-genis"], "ac": ["onem"], "vurgu": ["onem"], "isaret": "onem"},
                {"s": "Bu amaçla donanma güçlendirildi, gemilerin kalitesi artırıldı ve iyi eğitimli denizciler yetiştirildi.",
                 "kapa": ["onem"], "ac": ["donanma", "e-donanma"], "vurgu": ["donanma"], "isaret": "donanma"},
                {"s": "Barbaros Hayreddin Paşa bu dönemde yetişen en önemli denizcilerden biriydi.",
                 "kapa": ["e-donanma"], "ac": ["barbaros"], "vurgu": ["p-barbaros"], "isaret": "barbaros"},
                {"s": "Ege'deki ve Akdeniz'deki başarıları sayesinde 1534'te İstanbul'a çağrıldı ve kaptanıderya oldu.",
                 "ac": ["e-kaptan"], "vurgu": ["e-kaptan", "donanma"], "isaret": "e-kaptan"},
                {"s": "Osmanlı'nın denizlerde güçlenmesi Avrupa devletlerini rahatsız etti.",
                 "ac": ["e-isp", "e-por", "e-ven", "e-pap"], "vurgu": ["e-ven", "e-pap"], "isaret": "e-ven"},
                {"s": "İspanya, Portekiz, Venedik ve Papalık birleşerek büyük bir Haçlı donanması kurdu. Başına Andrea Doria getirildi.",
                 "ac": ["birlesme", "hacli", "e-hacli"], "vurgu": ["hacli"], "isaret": "hacli"},
                {"s": "Akılda kalsın: Barbaros, Kanuni döneminin en önemli denizcilerinden biriydi.",
                 "kapa": ["birlesme", "e-hacli"], "vurgu": ["p-barbaros"], "isaret": "barbaros"},
            ],
            "ozet": [2, 4, 7],
            "ara": {"sonra": 3, "soru": "Güçlendirilen donanma hangisi? Dokun.", "hedef": "donanma", "dokun": ["donanma", "r-osm", "r-kanuni"], "es": {"r-misir": "r-osm"}},
            "sor": {"soru": "Osmanlı denizlerde üstün olmayı neden önemli buluyordu?",
                    "secenekler": ["Kutsal emanetleri İstanbul'a getirmek için", "Fetihler kalıcı olsun, ticaret yolları güvende olsun diye"], "dogru": 1,
                    "ipucu": "Pusula denizde üstünlük için iki amaç söyledi. O amaçları hatırla."},
        },
        {
            "baslik": "Preveze Deniz Zaferi",
            "sahne": S6,
            "adimlar": [
                {"s": "27 Eylül 1538'de Osmanlı ve Haçlı donanmaları Akdeniz'deki Preveze açıklarında karşılaştı.",
                 "ac": ["e-pv"], "vurgu": ["e-pv"], "isaret": "e-pv"},
                {"s": "Osmanlı donanmasının başında Barbaros Hayreddin Paşa vardı. Donanmasını hilal şeklinde düzenledi.",
                 "kapa": ["osm-duz"], "ac": ["osm-hilal", "e-hilal"], "vurgu": ["osm-hilal"], "isaret": "osm-hilal"},
                {"s": "Kadırgaların hızlı hareket kabiliyetini kullanarak Haçlılara saldırdı.",
                 "ac": ["e-hiz"], "yol": {"n": "osm-hilal", "p": ["y-ileri"]}, "sure": 3200, "isaret": "osm-hilal"},
                {"s": "Uzun menzilli Osmanlı topları büyük ve ağır Haçlı gemilerini etkisiz hâle getirdi.",
                 "kapa": ["e-hiz", "e-hilal"], "ac": ["atis", "e-menzil"], "sinif": {"hacli": "+iz-kotu"}, "isaret": "hacli"},
                {"s": "Haçlı donanması savaşta başarısız olunca geri çekilmek zorunda kaldı.",
                 "kapa": ["atis", "e-menzil"], "yol": {"n": "hacli", "p": ["y-cekil"]}, "sure": 3600, "isaret": None},
                {"s": "Osmanlı donanması düşmanı kısa sürede yendi; çok sayıda ganimet ve esir ele geçirdi.",
                 "ac": ["e-ganimet"], "vurgu": ["osm-hilal"], "isaret": "osm-hilal"},
                {"s": "Osmanlı, denizlerde de güçlü bir devlet olduğunu tüm dünyaya gösterdi. Akdeniz âdeta bir Türk gölü hâline geldi.",
                 "kapa": ["e-ganimet", "hacli"], "ac": ["sonuc"], "vurgu": ["sonuc"], "isaret": "sonuc"},
                {"s": "Deniz ticaret yollarının güvence altına alınması Osmanlı ekonomisine katkıda bulundu.",
                 "ac": ["e-eko"], "vurgu": ["e-eko"], "isaret": "e-eko"},
                {"s": "Akılda kalsın: Zaferin kazanıldığı 27 Eylül, Preveze Deniz Zaferi ve Deniz Kuvvetleri Günü olarak kutlanıyor.",
                 "kapa": ["e-eko"], "ac": ["e-gun"], "vurgu": ["e-gun"], "isaret": "e-gun"},
            ],
            "ozet": [1, 3, 6],
            "ara": {"sonra": 3, "soru": "Barbaros'un donanması hangisi? Dokun.", "hedef": "osm-hilal", "dokun": ["osm-hilal", "hacli"], "gizle": ["atis"]},
            "sor": {"soru": "Deniz ticaret yollarının güvence altına alınması neye katkı sağladı?",
                    "secenekler": ["Osmanlı ekonomisine", "Mekke ve Medine'nin Osmanlı'ya katılmasına"], "dogru": 0,
                    "ipucu": "Son adımlardan birinde Pusula ticaret yollarının neye katkı sağladığını söyledi. Hatırla."},
        },
    ],
    "kartlar": {
        "Yavuz Sultan Selim": {"bolum": 0, "kadar": 3, "vurgu": ["m-cal", "r-safevi"], "klip": [0, 3]},
        "Memlük Devleti": {"bolum": 0, "kadar": 7, "vurgu": ["r-memluk"], "klip": [3, 8]},
        "Mercidabık ve Ridaniye": {"bolum": 1, "kadar": 7, "vurgu": ["m-merci", "m-rida"], "klip": [3, 7]},
        "Mısır Seferi'nin Sonuçları": {"bolum": 2, "kadar": 6, "vurgu": ["r-yeni", "bahar"], "klip": [0, 6]},
        "Halifelik ve Kutsal Emanetler": {"bolum": 3, "kadar": 6, "vurgu": ["halife", "topkapi"], "klip": [2, 6]},
        "Barbaros Hayreddin Paşa": {"bolum": 4, "kadar": 6, "vurgu": ["p-barbaros", "donanma"], "klip": [3, 6]},
        "Preveze Deniz Zaferi": {"bolum": 5, "kadar": 5, "vurgu": ["osm-hilal"], "klip": [1, 5]},
    },
}
