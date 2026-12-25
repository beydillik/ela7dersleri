# Sosyal u3k10 — Osmanlı Kültürünün İzleri ve Devlet Yönetimi · İzle verisi (kitap s. 136–141)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 136: Osmanlı kültür ve medeniyeti Selçuklu ve Türk beyliklerinin kültürel birikimi üzerine inşa edildi; mimari, vakıf geleneği, toplumsal
#          yaşam bu mirasın geliştirilmesiyle şekillendi. Divriği Ulu Camii ve Darüşşifası: 13. yüzyıl, Türkiye Selçuklu Dönemi, Mengücek Beyliği;
#          cami, darüşşifa, türbe; ibadet, sağlık, sosyal yardım bir arada; darüşşifada hastalar tedavi edilir; kesme taş, geometrik ve bitkisel motif.
#          Süleymaniye Külliyesi: Kanuni, 16. yüzyıl, Mimar Sinan; cami, medreseler, darüşşifa, imaret, hamam, sıbyan mektebi, çarşı; medresede eğitim,
#          darüşşifada sağlık, imarette ihtiyaç sahiplerine yemek.
#   s. 138: Balkan ülkelerinde baklava, pilav, kebap, musakka, dolma, çorba gibi yemek adları; Kuzey Afrika orkestralarında kanun, ud, ney; Şam'da
#          Hamidiye Çarşısı (Osmanlı Dönemi'nde yapıldı, bugün kapalı çarşı); KKTC'de Karagöz, gölge oyunu; Libya, Tunus, Cezayir'de Osmanlı
#          Türkçesinden geçen kelimeler.
#   s. 139: küçük bir uç beyliği; bey hem devletin başı hem ordunun başkomutanı; önemli kararlarda diğer beylerin görüşü; üç kıtaya yayılan güçlü
#          devlet; Türk-İslam gelenekleri ve önceki Türk devletlerinin deneyimi; merkez (saray ve Divan-ı Hümayun, başkent) ve taşra (merkezden uzak
#          eyalet ve sancaklar). Bilgi Kutusu: bey, han, hüdavendigâr, sultan, padişah.
#   s. 140: padişah devletin mutlak hâkimi; idari, askerî, mali geniş yetki; kanunlara, törelere, gelenek ve göreneklere uygun; temel görevler:
#          toprakları genişletmek, adaleti sağlamak, halkın refah ve mutluluğunu artırmak; yardımcı görevlilerle Divan-ı Hümayun'da. Kaynak A: Türkiye
#          Selçuklu Divanı örnek alındı; Orhan Bey zamanından beri; ilk üyeler padişah, vezir, Bursa kadısı; padişahlar başkanlık; Fatih ve sonrası
#          veziriazama bıraktı; Kasr-ı Adl (Adalet Kulesi) penceresinden izlediler. Divan'da idari, askerî, mali konular, şikâyet ve davalar; II. Mahmud
#          Dönemi'nde kaldırıldı, nazırlık (bakanlık) sistemi.
#   s. 141: Divan üyeleri: veziriazam (padişahın vekili, mührü taşır), vezirler (veziriazamın verdiği görevler), kazasker (büyük davalar, kadı ve
#          müderris atamaları), defterdar (gelir-gider, mali işler), nişancı (antlaşma yazışmaları, tuğra), kaptanıderya (donanma, denizcilik),
#          şeyhülislam (fetva).
# Bilerek alınmayanlar: s. 136 "sebepleri nelerdir / açıklayınız" soruları, s. 137 dijital harita etkinliği ve eser adları (OCR bozuk; doğrulanamadı),
#   s. 138 "neden önemlidir" soruları, s. 139 uzman grubu adımları, s. 141 "günümüzde benzer görevler" etkinliği.
# Kitap dışı basitleştirmeler:
#   Bey, padişah ve Divan üyeleri yüzsüz simge figür; taç, tuğra, sancak, mühür deseni yok (mühür sarı halka, tuğra çizilmez).
#   Külliye ve Divriği çizimleri şematik, gerçek planlara benzemez. Haritadaki bölgeler kabaca gösterilir.
#   Divan üyelerinin elindeki simgeler (terazi, kese, kalem, gemi, kitap) yalnız resimde; kitapta yok.

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
            f"paint-order='stroke' stroke-linejoin='round'>{s}</text>")


def kubbeli(x, y, w, h, renk="#e9dcb5", kub="#7fb3c2", s=1.0, minare=0):
    """Kubbeli yapı (taban ortası x, y)."""
    r = w * .32
    m = "".join(f"<rect x='{a - 2.5}' y='{-h - 46}' width='5' height='{h + 46}' fill='#f4ecd4' stroke='#1b2340' stroke-width='.8'/>"
                f"<path d='M{a - 3},{-h - 46} L{a},{-h - 58} L{a + 3},{-h - 46} Z' fill='{kub}' stroke='#1b2340' stroke-width='.8'/>"
                for a in ([-w / 2 - 6, w / 2 + 6] if minare == 2 else [-w / 2 - 6, w / 2 + 6, -w / 2 - 18, w / 2 + 18] if minare == 4 else []))
    return (f"<g transform='translate({x} {y}) scale({s})'>{m}<rect x='{-w / 2}' y='{-h}' width='{w}' height='{h}' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            f"<path d='M{-r},{-h} Q{-r},{-h - r * 1.25} 0,{-h - r * 1.3} Q{r},{-h - r * 1.25} {r},{-h} Z' fill='{kub}' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<path d='M{a - 4},0 L{a - 4},{-h * .45} Q{a},{-h * .62} {a + 4},{-h * .45} L{a + 4},0' fill='#5c677d'/>" for a in range(int(-w / 2) + 9, int(w / 2) - 4, 14))
            + "</g>")


def turbe(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-11' y='-22' width='22' height='22' fill='#e9dcb5' stroke='#1b2340'/>"
            "<path d='M-13,-22 L0,-42 L13,-22 Z' fill='#7d8bb8' stroke='#1b2340'/></g>")


def tencere(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-10,-12 L10,-12 L8,0 L-8,0 Z' fill='#5c677d' stroke='#1b2340'/>"
            "<g class='iz-kipir'><path d='M-4,-16 Q-6,-21 -3,-25 M3,-16 Q1,-21 4,-25' fill='none' stroke='#c9d3f2' stroke-width='1.4'/></g></g>")


def terazi(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,0 L0,-18 M-11,-15 L11,-15' stroke='#ffd166' stroke-width='1.6'/>"
            "<path d='M-15,-8 Q-11,-3 -7,-8 Z M7,-8 Q11,-3 15,-8 Z' fill='#ffd166'/><path d='M-11,-15 L-15,-8 M-11,-15 L-7,-8 M11,-15 L7,-8 M11,-15 L15,-8' stroke='#ffd166' stroke-width='.8'/></g>")


def kitap(x, y, s=1.0, renk="#2f9e6e"):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-10,-8 L0,-5 L10,-8 L10,4 L0,7 L-10,4 Z' fill='{renk}' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M0,-5 L0,7' stroke='#1b2340' stroke-width='.8'/></g>")


def belge(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-8' y='-10' width='16' height='20' fill='#f4ecd4' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-5,-5 L5,-5 M-5,0 L5,0 M-5,5 L2,5' stroke='#9aa4b8' stroke-width='1'/><path d='M8,-12 L13,-17' stroke='#6b4a2b' stroke-width='2'/></g>")


def halka(x, y, s=1.0):
    return f"<g transform='translate({x} {y}) scale({s})'><circle r='6' fill='none' stroke='#ffd166' stroke-width='3'/><circle cy='-7' r='3' fill='#e8455a' stroke='#1b2340' stroke-width='.6'/></g>"


# ---------- Bölüm 1: Selçuklu mirası ve külliyeler ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Selçuklu mirası ve külliyeler'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + kutu("miras", 60, 34, 280, ["Selçuklu ve Türk beyliklerinin", "kültürel birikimi → Osmanlı kültürü"], renk="#ffd166", boy=10.5)
    + "<g id='dvr' class='iz-gizli'>" + kubbeli(160, 224, 120, 52, "#d8c99c", "#9aa4b8") + kubbeli(256, 224, 62, 40, "#e9dcb5", "#7fb3c2") + turbe(316, 224, 1.1)
    + "<path d='M108,196 L212,196' stroke='#7e6f48' stroke-width='1' stroke-dasharray='2 3'/>"
    + "</g>"
    + "<g id='d-cami' class='iz-gizli'><rect x='98' y='160' width='124' height='70' rx='8' fill='#fff' fill-opacity='0' stroke='#ffd166' stroke-width='2'/></g>"
    + "<g id='d-sifa' class='iz-gizli'><rect x='220' y='170' width='74' height='60' rx='8' fill='#fff' fill-opacity='0' stroke='#b8ffd6' stroke-width='2'/></g>"
    + lbl("e-dvr", 200, 250, ["Divriği Ulu Camii ve Darüşşifası"], boy=11, renk="#fff")
    + lbl("e-dvr2", 200, 266, ["13. yüzyıl · Mengücek Beyliği"], boy=10, renk="#c9d3f2")
    + kutu("hizmet", 70, 34, 260, ["cami · darüşşifa · türbe", "ibadet · sağlık · sosyal yardım"], renk="#b8ffd6", boy=10.5)
    # Süleymaniye örtüsü
    + "<g id='sul' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + "<g id='s-cami'>" + kubbeli(200, 210, 110, 60, "#f4ecd4", "#7fb3c2", minare=4) + "</g>"
    + "<g id='s-med'>" + kubbeli(64, 224, 64, 30, "#e9dcb5", "#9aa4b8") + yazi(64, 242, "medrese", boy=9.5) + "</g>"
    + "<g id='s-sifa'>" + kubbeli(336, 224, 64, 30, "#e9dcb5", "#9aa4b8") + yazi(336, 242, "darüşşifa", boy=9.5) + "</g>"
    + "<g id='s-imaret'>" + kubbeli(128, 280, 54, 22, "#e9dcb5", "#c0563a") + tencere(128, 262, .9) + yazi(128, 294, "imaret", boy=9.5) + "</g>"
    + "<g id='s-diger'>" + "".join(f"<rect x='{x - 14}' y='262' width='28' height='18' fill='#d8c99c' stroke='#1b2340'/>" for x in (220, 256, 292))
    + yazi(256, 294, "hamam · sıbyan mektebi · çarşı", boy=9) + "</g>"
    + "</g>"
    + lbl("e-sul", 200, 70, ["Süleymaniye Külliyesi · 16. yüzyıl"], boy=11, renk="#ffd166")
    + lbl("e-sinan", 200, 86, ["Kanuni Dönemi · Mimar Sinan"], boy=10, renk="#fff")
    + kutu("imaret-k", 114, 34, 172, ["imaret:", "ihtiyaç sahiplerine yemek"], renk="#ffd166", boy=10)
    + bant("SELÇUKLU MİRASI VE KÜLLİYELER")
    + "</svg>"
)

# ---------- Bölüm 2: Osmanlı kültürünün yaşayan izleri ----------
P2 = gorunum(4, 42, 46.5, 29, 0, 400, 24, 300)


def bolge(id_, lon, lat, rx, ry):
    (x, y), (x2, y2) = P2(lon, lat), P2(lon + rx, lat - ry)
    return (f"<ellipse id='{id_}' data-tik='1' cx='{x:.1f}' cy='{y:.1f}' rx='{abs(x2 - x):.1f}' ry='{abs(y2 - y):.1f}' fill='#ffd166' fill-opacity='.45' "
            "stroke='#5a4a2a' stroke-width='1'/>")


def ikon(id_, lon, lat, ic):
    x, y = P2(lon, lat)
    return f"<g id='{id_}' class='iz-gizli' transform='translate({x:.1f} {y:.1f})'><circle r='13' fill='#1b2340' fill-opacity='.85' stroke='#fff'/>{ic}</g>"


_tabak = "<ellipse cy='3' rx='9' ry='3.5' fill='#f4f6fb'/><path d='M-6,1 Q0,-7 6,1 Z' fill='#d9a441'/>"
_saz = "<ellipse cx='-2' cy='3' rx='5' ry='6' fill='#b8743f' stroke='#1b2340' stroke-width='.6'/><path d='M1,-1 L7,-9' stroke='#b8743f' stroke-width='2'/>"
_carsi = "<path d='M-9,6 L-9,-2 Q0,-10 9,-2 L9,6 Z' fill='#d8c99c' stroke='#1b2340' stroke-width='.6'/><path d='M-4,6 L-4,1 Q0,-3 4,1 L4,6' fill='#5c677d'/>"
_golge = "<rect x='-9' y='-8' width='18' height='14' fill='#f4ecd4'/><path d='M-4,5 L-3,-2 L-6,-5 M-3,-2 L1,-3 M3,5 L3,-1 L6,-4' stroke='#1b2340' stroke-width='1.6' fill='none'/>"
_balon = "<path d='M-9,-7 L9,-7 L9,3 L-1,3 L-5,8 L-5,3 L-9,3 Z' fill='#f4f6fb'/><path d='M-6,-3 L6,-3 M-6,0 L3,0' stroke='#5c677d'/>"

S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlı kültürünün yaşayan izleri'>" + _ZEMIN
    + harita(P2, "k102") + denizler(P2)
    + bolge("r-balkan", 21.5, 43.2, 3.4, 1.9) + bolge("r-afrika", 19.0, 31.4, 12.0, 1.9) + bolge("r-sam", 37.8, 34.6, 1.9, 1.4) + bolge("r-kibris", 33.3, 35.15, 1.6, .6)
    + ikon("i-yemek", 16.6, 45.4, _tabak) + ikon("i-saz", 9.0, 33.6, _saz) + ikon("i-kelime", 21.5, 33.4, _balon) + ikon("i-carsi", 39.8, 36.2, _carsi)
    + ikon("i-golge", 32.0, 36.9, _golge)
    + "</g>"
    + lbl("e-balkan", P2(21.5, 43.2)[0], P2(21.5, 43.2)[1] + 4, ["Balkanlar"], boy=11)
    + lbl("e-afrika", P2(19, 31.4)[0], P2(19, 31.4)[1] + 4, ["Kuzey Afrika"], boy=11)
    + lbl("e-sam", P2(37.8, 34.6)[0] + 2, P2(37.8, 34.6)[1] + 26, ["Şam (Suriye)"], boy=10.5)
    + lbl("e-kibris", P2(33.3, 35.15)[0] - 4, P2(33.3, 35.15)[1] + 22, ["KKTC"], boy=10.5)
    + kutu("eser", 226, 30, 166, ["Osmanlı eserleri bugün", "farklı ülkelerde de var"], renk="#ffd166", boy=10.5)
    + kutu("yemek", 226, 30, 166, ["baklava · pilav · kebap", "musakka · dolma · çorba"], renk="#ffd166", boy=10.5)
    + kutu("saz", 226, 30, 166, ["Türk müziği sazları:", "kanun · ud · ney"], renk="#b8ffd6", boy=10.5)
    + kutu("carsi", 226, 30, 166, ["Hamidiye Çarşısı (Şam)", "bugün kapalı çarşı"], renk="#9fd8ff", boy=10.5)
    + kutu("golge", 226, 30, 166, ["Karagöz oyunları", "gölge oyunu geleneği"], renk="#e6dcff", boy=10.5)
    + kutu("kelime", 226, 30, 166, ["Osmanlı Türkçesinden", "hastehane · ucak"], renk="#ffd166", boy=10.5)
    + bant("OSMANLI KÜLTÜRÜNÜN YAŞAYAN İZLERİ")
    + lbl("c-harita", 8, 294, ["Harita çok sadeleştirilmiştir."], boy=9, renk="#fff", kalin=False, gizli=False, anc="start")
    + "</svg>"
)

# ---------- Bölüm 3: Beylikten devlete: yönetim ----------
_unvan = ["bey", "han", "hüdavendigâr", "sultan", "padişah"]
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Beylikten devlete yönetim'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + "<g id='bey'>" + kisi(80, 222, "#7d4fb0", 1.4, "kavuk", ek="<path d='M12,-6 L22,-30' stroke='#c9d3f2' stroke-width='2.4'/><path d='M9,-10 L16,-8' stroke='#ffd166' stroke-width='2'/>")
    + yazi(80, 242, "bey", boy=11) + "</g>"
    + kutu("bey-k", 150, 34, 238, ["devletin başı", "+ ordunun başkomutanı"], renk="#ffd166", boy=11)
    + "<g id='beyler' class='iz-gizli'>" + "".join(kisi(x, 222, c, .85, "kavuk") for x, c in ((150, "#2f6f9e"), (190, "#8a5a44"), (230, "#2d6a4f")))
    + "<g class='iz-kipir'>" + "".join(f"<path d='M{x - 8},{150} L{x + 8},{150} L{x + 8},{162} L{x},{162} L{x - 4},{167} L{x - 4},{162} L{x - 8},{162} Z' fill='#f4f6fb'/>"
                                     for x in (150, 190, 230)) + "</g>" + yazi(190, 242, "diğer beylerin görüşü", "#b8ffd6", 10) + "</g>"
    + "<g id='merdiven' class='iz-gizli'>" + "".join(
        f"<g id='u{i}'><rect x='{132 + i * 50}' y='{206 - i * 22}' width='50' height='{20 + i * 22}' fill='#3e4c85' stroke='#9fb0ff'/>"
        + yazi(157 + i * 50, 220 - i * 22, ad, "#fff", 8 if len(ad) > 8 else 10) + "</g>" for i, ad in enumerate(_unvan)) + "</g>"
    + kutu("unvan-k", 12, 34, 260, ["unvanlar değişti: küçük beylik", "→ güçlü devlet"], renk="#ffd166", boy=10.5)
    + kutu("uc", 150, 34, 238, ["üç kıtaya yayılan", "güçlü bir devlet"], renk="#b8ffd6", boy=11)
    # merkez–taşra örtüsü
    + "<g id='yonetim' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/>"
    + "".join(f"<path d='M200,170 L{x},{y}' stroke='#5c6aa0' stroke-width='2' stroke-dasharray='4 4'/>" for x, y in ((64, 96), (336, 96), (54, 250), (346, 250), (200, 276)))
    + "<g id='merkez'><circle cx='200' cy='170' r='46' fill='#2f9e6e' fill-opacity='.35' stroke='#b8ffd6' stroke-width='2'/>"
    + kubbeli(184, 182, 40, 22, "#f4ecd4", "#7fb3c2", .9) + kubbeli(222, 182, 30, 18, "#e9dcb5", "#9aa4b8", .9)
    + yazi(200, 204, "saray · Divan-ı Hümayun", "#fff", 9) + "</g>"
    + "<g id='tasra'>" + "".join(f"<g><circle cx='{x}' cy='{y}' r='20' fill='#c99a06' fill-opacity='.3' stroke='#ffd166'/>" + yazi(x, y + 4, t, "#fff", 9) + "</g>"
                                for (x, y), t in (((64, 96), "eyalet"), ((336, 96), "sancak"), ((54, 250), "sancak"), ((346, 250), "eyalet"), ((200, 276), "sancak")))
    + "</g></g>"
    + lbl("e-merkez", 200, 112, ["MERKEZ: başkent"], boy=12, renk="#b8ffd6")
    + lbl("e-tasra", 200, 52, ["TAŞRA: merkezden uzak eyalet ve sancaklar"], boy=11, renk="#ffd166")
    + bant("BEYLİKTEN DEVLETE")
    + "</svg>"
)

# ---------- Bölüm 4: Padişah ----------
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Padişah'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + "<g id='padisah'>" + kisi(70, 222, "#7d4fb0", 1.5, "kavuk") + yazi(70, 244, "padişah", boy=11) + "</g>"
    + kutu("hakim", 130, 34, 258, ["devletin mutlak hâkimi", "idari · askerî · mali geniş yetki"], renk="#ffd166", boy=10.5)
    + kutu("uygun", 130, 34, 258, ["kanunlara · törelere", "gelenek ve göreneklere uygun"], renk="#b8ffd6", boy=10.5)
    + "<g id='gorev' class='iz-gizli'>"
    + "<g id='g1'><rect x='134' y='110' width='76' height='76' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#9fd8ff'/>"
    + "<path d='M150,160 Q160,132 172,150 Q182,128 196,152 L196,170 L150,170 Z' fill='#d8c99c' stroke='#7e6f48'/><path d='M182,150 L200,140 M194,136 L201,140 L196,147' stroke='#ffd166' stroke-width='2' fill='none'/>"
    + yazi(172, 202, "toprakları genişletmek", "#9fd8ff", 8.5) + "</g>"
    + "<g id='g2'><rect x='222' y='110' width='76' height='76' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#ffd166'/>" + terazi(260, 168, 2.2)
    + yazi(260, 202, "adaleti sağlamak", "#ffd166", 8.5) + "</g>"
    + "<g id='g3'><rect x='310' y='110' width='76' height='76' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#b8ffd6'/>"
    + kisi(334, 172, "#8a7f6a", .7) + kisi(354, 172, "#4f7cff", .7) + kisi(372, 174, "#c86bd6", .55)
    + yazi(348, 202, "halkın refahı", "#b8ffd6", 8.5) + "</g></g>"
    + "<g id='yard' class='iz-gizli'>" + "".join(kisi(x, 266, c, .75, "kavuk") for x, c in ((160, "#2f6f9e"), (196, "#8a5a44"), (232, "#2d6a4f"), (268, "#5c677d")))
    + yazi(214, 290, "yardımcı görevliler", "#fff", 10) + "</g>"
    + "<g id='divan4' class='iz-gizli'>" + kubbeli(336, 280, 70, 36, "#f4ecd4", "#7fb3c2") + yazi(336, 294, "Divan-ı Hümayun", "#ffd166", 9.5) + "</g>"
    + bant("PADİŞAH")
    + "</svg>"
)

# ---------- Bölüm 5: Divan-ı Hümayun ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Divan-ı Hümayun'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='divan'><rect x='120' y='150' width='200' height='86' fill='#f4ecd4' stroke='#1b2340'/>"
    + "<path d='M170,150 Q170,104 220,100 Q270,104 270,150 Z' fill='#7fb3c2' stroke='#1b2340'/>"
    + "".join(f"<path d='M{a - 9},236 L{a - 9},196 Q{a},184 {a + 9},196 L{a + 9},236' fill='#c9d3f2' stroke='#1b2340' stroke-width='.8'/>" for a in (148, 184, 256, 292))
    + "<rect x='196' y='196' width='48' height='40' fill='#6b4a2b' stroke='#1b2340'/></g>"
    + "<g id='kule' class='iz-gizli'><rect x='334' y='96' width='36' height='140' fill='#e9dcb5' stroke='#1b2340'/><path d='M330,96 L352,62 L374,96 Z' fill='#7d8bb8' stroke='#1b2340'/>"
    + "<rect x='342' y='112' width='20' height='16' rx='3' fill='#ffd166' stroke='#1b2340'/></g>"
    + lbl("e-kule", 352, 252, ["Kasr-ı Adl", "(Adalet Kulesi)"], boy=10, renk="#ffd166")
    + kutu("selcuk", 12, 34, 262, ["Türkiye Selçuklu Divanı örnek alındı", "Orhan Bey zamanından beri var"], renk="#ffd166", boy=10)
    + "<g id='ilk' class='iz-gizli'>" + kisi(70, 230, "#7d4fb0", 1.0, "kavuk") + kisi(30, 230, "#2f6f9e", .85, "kavuk") + kisi(104, 230, "#2d6a4f", .85, "kavuk")
    + yazi(70, 250, "padişah · vezir · Bursa kadısı", "#fff", 9) + "</g>"
    + "<g id='baskan' class='iz-gizli'><path d='M70,170 L70,150' stroke='#ffd166' stroke-width='2.5'/><path d='M63,157 L70,148 L77,157' fill='none' stroke='#ffd166' stroke-width='2.5'/></g>"
    + kutu("fatih", 12, 34, 262, ["Fatih ve sonraki padişahlar:", "başkanlık veziriazama"], renk="#b8ffd6", boy=10.5)
    + kutu("konu", 12, 34, 262, ["idari · askerî · mali konular", "şikâyetler ve davalar"], renk="#9fd8ff", boy=10.5)
    + "<g id='kaldir' class='iz-gizli'><path d='M124,104 L316,232 M316,104 L124,232' stroke='#ff6b6b' stroke-width='4' stroke-linecap='round'/></g>"
    + kutu("nazir", 12, 34, 262, ["II. Mahmud kaldırdı →", "nazırlık (bakanlık) sistemi"], renk="#ff9f9f", boy=10.5)
    + bant("DİVAN-I HÜMAYUN")
    + "</svg>"
)

# ---------- Bölüm 6: Divan üyeleri ----------
_uye = [("p-vzr", 56, "#7d4fb0", "veziriazam"), ("p-vez", 112, "#2f6f9e", "vezirler"), ("p-kaz", 166, "#8a5a44", "kazasker"),
        ("p-def", 218, "#2d6a4f", "defterdar"), ("p-nis", 270, "#5c677d", "nişancı"), ("p-kap", 322, "#2b4c8c", "kaptanıderya"),
        ("p-sey", 372, "#6b5a8a", "şeyhülislam")]
_simge = {"p-vzr": halka(18, -22, .9), "p-kaz": terazi(18, -12, .9), "p-def": kese(17, -14), "p-nis": belge(18, -18, .9),
          "p-kap": gemi(19, -12, .8), "p-sey": kitap(18, -18, .9)}


def uye(n, id_, x, renk, ad):
    if id_ == "p-vez":
        ic = kisi(0, 0, renk, 1.15, "kavuk")
        g = f"<g id='{id_}' data-tik='1' transform='translate({x} 236)'><rect x='-24' y='-50' width='48' height='58' fill='#000' fill-opacity='0'/>{ic}</g>"
    else:
        g = (f"<g id='{id_}' data-tik='1' transform='translate({x} 236)'><rect x='-20' y='-50' width='44' height='58' fill='#000' fill-opacity='0'/>"
             + kisi(0, 0, renk, 1.15, "kavuk") + _simge[id_] + "</g>")
    return g + lbl("l-" + id_[2:], x, 256 if n % 2 == 0 else 271, [ad], boy=10)


S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Divan üyeleri'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='240' width='400' height='60' fill='#3a4a3a'/>"
    + "<rect x='18' y='226' width='370' height='14' rx='5' fill='#9c5b2e' stroke='#1b2340'/>"
    + "".join(uye(n, *u) for n, u in enumerate(_uye))
    + kutu("k-vzr", 40, 34, 320, ["padişahtan sonra en yetkili devlet adamı", "padişahın vekili · mührü taşırdı"], renk="#ffd166", boy=10.5)
    + kutu("k-vez", 40, 34, 320, ["tecrübeli devlet adamları", "veziriazamın verdiği görevler"], renk="#b8ffd6", boy=10.5)
    + kutu("k-kaz", 40, 34, 320, ["büyük davalara bakar", "kadı ve müderrisleri atardı"], renk="#9fd8ff", boy=10.5)
    + kutu("k-def", 40, 34, 320, ["devletin gelir ve giderlerini", "denetler, mali işleri yürütürdü"], renk="#ffd166", boy=10.5)
    + kutu("k-nis", 40, 34, 320, ["antlaşma yazışmaları", "resmî belgelere tuğra çekerdi"], renk="#e6dcff", boy=10.5)
    + kutu("k-kap", 40, 34, 320, ["donanma ve denizcilik", "işlerinden sorumluydu"], renk="#9fd8ff", boy=10.5)
    + kutu("k-sey", 40, 34, 320, ["kararların İslam dinine", "uygunluğu: fetva verirdi"], renk="#b8ffd6", boy=10.5)
    + bant("DİVAN-I HÜMAYUN ÜYELERİ")
    + "</svg>"
)

IZLE = {
    "baslik": "Osmanlı Kültürünün İzleri ve Devlet Yönetimi",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 3, "c": "Yönetim ikiye ayrıldı: merkez (başkent) ve {taşra|divan} (eyalet ve sancaklar)."},
            {"i": 5, "c": "Veziriazam padişahtan sonra en yetkili kişiydi ve padişahın {mührünü|tacını} taşırdı."}],
    "bolumler": [
        {
            "baslik": "Selçuklu mirası ve külliyeler",
            "sahne": S1,
            "adimlar": [
                {"s": "Osmanlı kültürü, kendinden önceki Selçuklu Devleti ve Türk beyliklerinin zengin kültürel birikimi üzerine kuruldu.",
                 "ac": ["miras"], "vurgu": ["miras"], "isaret": "miras"},
                {"s": "Divriği Ulu Camii ve Darüşşifası, on üçüncü yüzyılda Türkiye Selçuklu Dönemi'nde Mengücek Beyliği tarafından yapıldı.",
                 "kapa": ["miras"], "ac": ["dvr", "e-dvr", "e-dvr2"], "vurgu": ["dvr"], "isaret": "dvr"},
                {"s": "Bu yapı topluluğu cami, darüşşifa ve türbeden oluşur. Darüşşifa bölümünde hastalar tedavi edilirdi.",
                 "ac": ["d-cami", "d-sifa"], "vurgu": ["d-sifa"], "isaret": "d-sifa"},
                {"s": "Divriği Ulu Camii ve Darüşşifası ibadet, sağlık ve sosyal yardım hizmetlerini bir arada sunar.",
                 "kapa": ["d-cami", "d-sifa"], "ac": ["hizmet"], "vurgu": ["hizmet"], "isaret": "hizmet"},
                {"s": "Süleymaniye Külliyesi ise on altıncı yüzyılda Kanuni Dönemi'nde Mimar Sinan tarafından yapıldı.",
                 "kapa": ["hizmet", "e-dvr", "e-dvr2"], "ac": ["sul", "e-sul", "e-sinan"], "vurgu": ["s-cami"], "isaret": "s-cami"},
                {"s": "Külliyede caminin çevresinde medreseler, darüşşifa, imaret, hamam, sıbyan mektebi ve çarşı bulunur.",
                 "kapa": ["e-sinan"], "vurgu": ["s-med", "s-sifa", "s-imaret", "s-diger"], "isaret": "s-med"},
                {"s": "Medreselerde eğitim, darüşşifada sağlık hizmeti verildi. İmarette ise ihtiyaç sahiplerine yemek verildi.",
                 "kapa": ["e-sul"], "ac": ["imaret-k"], "vurgu": ["s-imaret"], "isaret": "s-imaret"},
                {"s": "Akılda kalsın: Osmanlı kültürü, Selçuklu ve Türk beyliklerinin mirası üzerine kuruldu.",
                 "kapa": ["imaret-k"], "vurgu": ["s-cami"], "isaret": "s-cami"},
            ],
            "ozet": [0, 3, 6],
            "ara": {"sonra": 2, "soru": "Hastaların tedavi edildiği bölüm hangisi? Dokun.", "hedef": "d-sifa", "dokun": ["d-sifa", "d-cami"]},
            "sor": {"soru": "Divriği Ulu Camii ve Darüşşifası hangi hizmetleri bir arada sunar?",
                    "secenekler": ["Ticaret ve askerlik", "İbadet, sağlık ve sosyal yardım"], "dogru": 1,
                    "ipucu": "Divriği'deki yapı topluluğunun hizmetlerinden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Osmanlı kültürünün yaşayan izleri",
            "sahne": S2,
            "adimlar": [
                {"s": "Osmanlı kültürünün izleri bugün de farklı ülkelerde yaşamaya devam ediyor. Haritayı kabaca gösteriyoruz.",
                 "ac": ["eser"], "vurgu": ["eser"], "isaret": "eser"},
                {"s": "Balkan ülkelerinde baklava, pilav, kebap, musakka, dolma ve çorba gibi Türk mutfağına ait yemek adlarına sıkça rastlanır.",
                 "kapa": ["eser"], "ac": ["yemek", "i-yemek", "e-balkan"], "vurgu": ["r-balkan"], "isaret": "r-balkan"},
                {"s": "Kuzey Afrika ülkelerinin orkestralarında kanun, ud ve ney gibi Türk müziği sazları kullanılır.",
                 "kapa": ["yemek"], "ac": ["saz", "i-saz", "e-afrika"], "vurgu": ["r-afrika"], "isaret": "r-afrika"},
                {"s": "Libya, Tunus ve Cezayir'de Osmanlı Türkçesinden geçen bazı kelimeler günlük dilde kullanılır.",
                 "kapa": ["saz"], "ac": ["kelime", "i-kelime"], "vurgu": ["r-afrika"], "isaret": "i-kelime"},
                {"s": "Suriye'nin başkenti Şam'daki Hamidiye Çarşısı Osmanlı Dönemi'nde yapıldı. Bugün kapalı çarşı olarak kullanılıyor.",
                 "kapa": ["kelime"], "ac": ["carsi", "i-carsi", "e-sam"], "vurgu": ["r-sam"], "isaret": "r-sam"},
                {"s": "Kuzey Kıbrıs Türk Cumhuriyeti'nde Osmanlı kültürüne ait Karagöz oyunları sahneleniyor, gölge oyunu geleneği yaşatılıyor.",
                 "kapa": ["carsi"], "ac": ["golge", "i-golge", "e-kibris"], "vurgu": ["r-kibris"], "isaret": "r-kibris"},
                {"s": "Akılda kalsın: Osmanlı kültürünün izleri yemekte, müzikte, dilde ve yapılarda bugün de yaşıyor.",
                 "kapa": ["golge", "i-yemek", "i-saz", "i-kelime", "i-carsi", "i-golge"], "vurgu": ["r-balkan", "r-afrika", "r-sam", "r-kibris"], "isaret": "r-sam"},
            ],
            "ozet": [1, 4, 5],
            "ara": {"sonra": 3, "soru": "Yemek adlarımızı kullanan Balkan ülkeleri nerede? Dokun.", "hedef": "r-balkan", "dokun": ["r-balkan", "r-afrika", "r-sam"], "gizle": ["i-yemek", "i-saz", "i-kelime"]},
            "sor": {"soru": "Karagöz oyunlarının bugün de sahnelendiği yere dokun.",
                    "hedef": "r-kibris", "ad": "Kuzey Kıbrıs Türk Cumhuriyeti",
                    "ipucu": "Gölge oyunu geleneğinden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Beylikten devlete",
            "sahne": S3,
            "adimlar": [
                {"s": "Osmanlı Devleti Anadolu'da küçük bir uç beyliği olarak ortaya çıktı. Yönetim anlayışı Türk geleneklerine göre şekillendi.",
                 "vurgu": ["bey"], "isaret": "bey"},
                {"s": "Bu anlayışa göre bey hem devletin başı hem de ordunun başkomutanıydı.",
                 "ac": ["bey-k"], "vurgu": ["bey-k"], "isaret": "bey-k"},
                {"s": "Ancak bey seçimi ve önemli kararlarda diğer beylerin de görüşleri dikkate alındı.",
                 "kapa": ["bey-k"], "ac": ["beyler"], "vurgu": ["beyler"], "isaret": "beyler"},
                {"s": "Devlet zamanla büyüdü ve üç kıtaya yayılan güçlü bir devlet hâline geldi.",
                 "kapa": ["beyler"], "ac": ["uc"], "vurgu": ["uc"], "isaret": "uc"},
                {"s": "Yöneticilerin unvanları da sırayla bey, han, hüdavendigâr, sultan ve padişah oldu.",
                 "kapa": ["uc"], "ac": ["merdiven"], "vurgu": ["u0", "u1", "u2", "u3", "u4"], "isaret": "u4"},
                {"s": "Bu değişim, Osmanlı'nın küçük bir beylikten güçlü bir devlete dönüştüğünü gösterir.",
                 "ac": ["unvan-k"], "vurgu": ["unvan-k"], "isaret": "unvan-k"},
                {"s": "Devlet büyüdükçe yönetim iki kola ayrıldı. Merkez yönetimi, saray ve Divan-ı Hümayun'un bulunduğu başkent yönetimiydi.",
                 "kapa": ["unvan-k"], "ac": ["yonetim", "e-merkez"], "vurgu": ["merkez"], "isaret": "merkez"},
                {"s": "Taşra yönetimi ise ülkenin merkezden uzak eyalet ve sancaklarının yönetimiydi.",
                 "ac": ["e-tasra"], "vurgu": ["tasra"], "isaret": "e-tasra"},
                {"s": "Akılda kalsın: Osmanlı'da yönetim merkez ve taşra olmak üzere iki kola ayrıldı.",
                 "vurgu": ["merkez", "tasra"], "isaret": "merkez"},
            ],
            "ozet": [1, 4, 6],
            "ara": {"sonra": 4, "soru": "Yöneticilerin en son unvanı hangisi oldu? Dokun.", "hedef": "u4", "dokun": ["u0", "u1", "u3", "u4"]},
            "sor": {"soru": "Beyliğin ilk dönemlerinde bey hangi görevleri üstlenirdi?",
                    "secenekler": ["Hem devletin başıydı hem ordunun başkomutanı", "Yalnız orduya komuta ederdi"], "dogru": 0,
                    "ipucu": "Türk geleneklerine göre beyin görevinden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Padişah",
            "sahne": S4,
            "adimlar": [
                {"s": "Osmanlı Devleti'nde devlet başkanlığı görevini padişahlar yürüttü.",
                 "vurgu": ["padisah"], "isaret": "padisah"},
                {"s": "Padişahlar devletin mutlak hâkimiydi. İdari, askerî ve mali konularda geniş yetkileri vardı.",
                 "ac": ["hakim"], "vurgu": ["hakim"], "isaret": "hakim"},
                {"s": "Padişahlar bu yetkileri kullanırken kanunlara, törelere, gelenek ve göreneklere uygun hareket ettiler.",
                 "kapa": ["hakim"], "ac": ["uygun"], "vurgu": ["uygun"], "isaret": "uygun"},
                {"s": "Padişahların temel görevleri, önceki Türk hükümdarlarında olduğu gibi ülke topraklarını genişletmekti.",
                 "kapa": ["uygun"], "ac": ["gorev"], "vurgu": ["g1"], "isaret": "g1"},
                {"s": "Adaleti sağlamak ve halkın refah ve mutluluğunu artırmak da padişahın temel görevlerindendi.",
                 "vurgu": ["g2", "g3"], "isaret": "g2"},
                {"s": "Padişahlar devleti tek başlarına yönetmedi. Kendilerine yardımcı olan görevlilerle birlikte yürüttüler.",
                 "ac": ["yard"], "vurgu": ["yard"], "isaret": "yard"},
                {"s": "Bu görevlilerle, en önemli yönetim kurumu olan Divan-ı Hümayun'da bir araya geldiler.",
                 "ac": ["divan4"], "vurgu": ["divan4"], "isaret": "divan4"},
                {"s": "Akılda kalsın: Padişah geniş yetkiliydi ama devleti görevlilerle birlikte yönetti.",
                 "vurgu": ["padisah", "yard"], "isaret": "padisah"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 4, "soru": "Ülkeyi büyütmekle ilgili görev hangisi? Dokun.", "hedef": "g1", "dokun": ["g1", "g2", "g3"]},
            "sor": {"soru": "Padişahlar yetkilerini kullanırken neye uygun hareket ederdi?",
                    "secenekler": ["Yalnız kendi isteklerine", "Kanunlara, törelere, gelenek ve göreneklere"], "dogru": 1,
                    "ipucu": "Padişahın yetkilerini nasıl kullandığından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Divan-ı Hümayun",
            "sahne": S5,
            "adimlar": [
                {"s": "Divan-ı Hümayun, merkez teşkilatının temeliydi.",
                 "vurgu": ["divan"], "isaret": "divan"},
                {"s": "İlk Osmanlı Divanı, Türkiye Selçuklu Devleti'ndeki Divan örnek alınarak kuruldu. Orhan Bey zamanından beri vardı.",
                 "ac": ["selcuk"], "vurgu": ["selcuk"], "isaret": "selcuk"},
                {"s": "İlk zamanlar Divan üyeleri padişah, vezir ve Bursa kadısıydı. Toplantılara padişahlar başkanlık ederdi.",
                 "kapa": ["selcuk"], "ac": ["ilk", "baskan"], "vurgu": ["ilk"], "isaret": "ilk"},
                {"s": "Fatih ve ondan sonraki padişahlar bu görevi veziriazamlara bıraktı.",
                 "kapa": ["baskan"], "ac": ["fatih"], "vurgu": ["fatih"], "isaret": "fatih"},
                {"s": "Padişahlar bundan sonra toplantıları Kasr-ı Adl, yani Adalet Kulesi denilen pencereden izledi.",
                 "kapa": ["fatih", "ilk"], "ac": ["kule", "e-kule"], "vurgu": ["kule"], "isaret": "kule"},
                {"s": "Divan'da idari, askerî ve mali konular ile şikâyet ve davalar görüşülüp karara bağlandı.",
                 "kapa": ["e-kule"], "ac": ["konu"], "vurgu": ["konu"], "isaret": "konu"},
                {"s": "Divan teşkilatı II. Mahmud Dönemi'nde kaldırıldı, yerine nazırlık yani bakanlık sistemi kuruldu.",
                 "kapa": ["konu"], "ac": ["kaldir", "nazir"], "vurgu": ["nazir"], "isaret": "nazir"},
                {"s": "Akılda kalsın: Divan-ı Hümayun, devlet işlerinin görüşüldüğü en önemli yönetim kurumuydu.",
                 "kapa": ["kaldir", "nazir"], "vurgu": ["divan"], "isaret": "divan"},
            ],
            "ozet": [2, 3, 5],
            "ara": {"sonra": 4, "soru": "Padişahlar toplantıyı nereden izledi? Dokun.", "hedef": "kule", "dokun": ["kule", "divan"]},
            "sor": {"soru": "Divan-ı Hümayun'da hangi konular görüşülüp karara bağlanırdı?",
                    "secenekler": ["İdari, askerî, mali konular ile şikâyet ve davalar", "Yalnız düğün ve bayram hazırlıkları"], "dogru": 0,
                    "ipucu": "Divan'da görüşülenlerden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Divan-ı Hümayun üyeleri",
            "sahne": S6,
            "adimlar": [
                {"s": "Veziriazam, padişahtan sonra en yetkili devlet adamıydı. Padişahın vekili sayılır, mührünü taşırdı.",
                 "ac": ["k-vzr", "l-vzr"], "vurgu": ["p-vzr"], "isaret": "p-vzr"},
                {"s": "Vezirler tecrübeli devlet adamlarıydı. Veziriazamın verdiği görevleri yerine getirirlerdi.",
                 "kapa": ["k-vzr"], "ac": ["k-vez", "l-vez"], "vurgu": ["p-vez"], "isaret": "p-vez"},
                {"s": "Kazasker, Divan'a gelen büyük davalara bakar, kadı ve müderrislerin atamalarını yapardı.",
                 "kapa": ["k-vez"], "ac": ["k-kaz", "l-kaz"], "vurgu": ["p-kaz"], "isaret": "p-kaz"},
                {"s": "Defterdar, devletin gelir ve giderlerini denetler, mali işlerini yürütürdü.",
                 "kapa": ["k-kaz"], "ac": ["k-def", "l-def"], "vurgu": ["p-def"], "isaret": "p-def"},
                {"s": "Nişancı, diğer devletlerle yapılan antlaşmaların yazışmalarını yürütür, resmî belgelere padişahın tuğrasını çekerdi.",
                 "kapa": ["k-def"], "ac": ["k-nis", "l-nis"], "vurgu": ["p-nis"], "isaret": "p-nis"},
                {"s": "Kaptanıderya, donanma ve denizcilikle ilgili işlerden sorumluydu.",
                 "kapa": ["k-nis"], "ac": ["k-kap", "l-kap"], "vurgu": ["p-kap"], "isaret": "p-kap"},
                {"s": "Şeyhülislam, Divan'da alınan kararların İslam dinine uygun olup olmadığı konusunda fetva verirdi.",
                 "kapa": ["k-kap"], "ac": ["k-sey", "l-sey"], "vurgu": ["p-sey"], "isaret": "p-sey"},
                {"s": "Akılda kalsın: Divan üyelerinin her birinin ayrı bir görevi vardı.",
                 "kapa": ["k-sey"], "isaret": None},
            ],
            "ozet": [0, 3, 6],
            "ara": {"sonra": 3, "soru": "Büyük davalara bakan üye hangisiydi? Dokun.", "hedef": "p-kaz", "dokun": ["p-vzr", "p-kaz", "p-def"]},
            "sor": {"soru": "Veziriazamın verdiği görevleri yerine getiren Divan üyesine dokun.",
                    "hedef": "p-vez", "ad": "Vezirler",
                    "ipucu": "Veziriazamın verdiği görevlerden söz eden cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Külliye": {"bolum": 0, "kadar": 6, "vurgu": ["s-cami", "s-med", "s-sifa", "s-imaret"], "klip": [4, 7]},
        "Osmanlı'nın Yaşayan İzleri": {"bolum": 1, "kadar": 6, "vurgu": ["r-balkan", "r-afrika", "r-sam", "r-kibris"], "klip": [1, 6]},
        "Merkez ve Taşra Yönetimi": {"bolum": 2, "kadar": 8, "vurgu": ["merkez", "tasra"], "klip": [6, 8]},
        "Padişah": {"bolum": 3, "kadar": 5, "vurgu": ["padisah", "gorev"], "klip": [1, 5]},
        "Divan-ı Hümayun": {"bolum": 4, "kadar": 2, "vurgu": ["divan", "selcuk"], "klip": [0, 3]},
        "Veziriazam": {"bolum": 5, "kadar": 1, "vurgu": ["p-vzr"], "klip": [0, 1]},
        "Divan Üyeleri": {"bolum": 5, "kadar": 8, "vurgu": ["p-def", "p-kaz", "p-kap"], "klip": [2, 7]},
    },
}
