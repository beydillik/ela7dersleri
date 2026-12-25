# Fen u7k2 — Ekoloji Piramidi ve Biyolojik Birikim · İzle verisi (2. kitap s. 138–142)
# Kaynak: ot–tavşan–yılan–kartal piramidi s. 138 (Görsel 7.1.4); çimen–çekirge–kirpi–tilki ve ilaçlama s. 139; piramidin özellikleri, enerji aktarımı s. 141; biyolojik birikim (mısır–mısır kurdu–serçe–leylek), gökdoğan s. 142.
# Kitap ilaçlama etkinliğinin sonucunu öğrenciye bırakıyor (s. 139): çimen artar, kirpi ve tilki azalır (yalnız bu zincir düşünülerek; kitabın s. 159 V. sorusuyla aynı mantık).
# Kitap dışı basitleştirme: enerji çubuklarının boyu ve mor nokta sayıları temsilîdir (sayı söylenmez); enerjinin harcandığı işler (koşma, nefes, ısınma) "yaşamsal faaliyet" örneğidir; mısıra bulaşan ilaç, s. 142'deki "tarım uygulamaları" kirliliğinin örneğidir.
import os, random, runpy
Y = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_canli.py")); globals().update({k: v for k, v in Y.items() if not k.startswith("__")})

AX, AY, TY, YB = 200, 14, 270, 140                       # tepe, taban, yarı taban
KY = [270, 208, 146, 84, 14]                             # basamak sınırları (alttan üste)
RENK = ["#2f7d5b", "#35609e", "#8a5a2f", "#8c3f55"]
yar = lambda y: YB * (y - AY) / (TY - AY)


def kat(i, ic, ad, tik=True):
    a, u = KY[i], KY[i + 1]; ha, hu = yar(a), yar(u); ym = (a + u) / 2 + 6
    return g(f"kat{i + 1}", f"<path d='M{AX - ha:.1f} {a} L{AX - hu:.1f} {u} H{AX + hu:.1f} L{AX + ha:.1f} {a} Z' fill='{RENK[i]}' stroke='#dfe6ff' stroke-width='2' stroke-linejoin='round'/>" + ic
             + T(round(AX - yar(ym) - 10, 1), ym + 3, ad, 14, "#fff", "end"), True, tik)


def yan(f1):   # piramidin yan yüzü: tepeden sağ arka köşeye
    return AX + 184 * f1, AY + 220 * f1


dizi = lambda ic, n, y, ara, k, x0=AX: "".join(koy(ic, round(x0 + (j - (n - 1) / 2) * ara, 1), y, k) for j in range(n))
S1 = svg("Ekoloji piramidi",
    g("yanyuz", f"<path d='M{AX} {AY} L{yan(1)[0]} {yan(1)[1]} L{AX + YB} {TY} Z' fill='#4a3580' stroke='{MOR}' stroke-width='2' stroke-linejoin='round'/>" + koy(MANTAR, 341, 214, .42) + koy(BAKTERI, 309, 172, .42) + koy(MANTAR, 281, 128, .34) + koy(BAKTERI, 255, 92, .3))
    + kat(0, dizi(OT, 8, 240, 28, .75), "ot") + kat(1, dizi(TAVSAN, 4, 182, 37, .72), "tavşan") + kat(2, dizi(YILAN, 2, 120, 42, .72), "yılan") + kat(3, koy(KARTAL, AX, 60, .72), "kartal")
    + g("l-bas", T(262, 40, "her kat bir", 13.5, SARI, "start") + T(262, 58, "beslenme basamağı", 13.5, SARI, "start"))
    + g("l-ust", ok(268, 72, 268, 22, SARI, 4) + T(282, 34, "birey sayısı,", 13, SARI, "start") + T(282, 50, "toplam kütle azalır", 13, SARI, "start"))
    + g("l-vuc", T(282, 72, "vücut büyür", 13, YES, "start"))
    + g("l-ayr", T(336, 116, "ayrıştırıcılar", 14, MOR)))

# ---------- 2. bölüm: enerji ----------
X2, TB = (48, 140, 232, 324), 188


def cubuk(id_, x, h, oran=None, gizli=True):
    r = f"<rect x='{x - 17}' y='{TB - h}' width='34' height='{h}' rx='{min(6, h / 2)}' fill='{SARI}'/>"
    if oran: r = f"<g class='iz-afin' style='--a:matrix(1,0,0,1,0,0);--b:matrix(1,0,0,{oran},0,{TB * (1 - oran):.1f})'>{r}</g>"
    return g(id_, r, gizli)


def harca(id_, x, ust):
    return g(id_, "".join(f"<path class='iz-akis' d='M{x + d} {ust} V{ust - 34}' stroke='{KIR}' stroke-width='4' stroke-linecap='round' fill='none'/>" for d in (-11, 0, 11)))


S2 = svg("Enerji basamaktan basamağa azalır",
    "".join(f"<rect x='{x - 21}' y='46' width='42' height='{TB - 42}' rx='9' fill='#27345f' stroke='#5f70b0' stroke-width='1.5'/>" for x in X2)
    + "".join(g(i, daire(ic, x, 232, 29, .78) + T(x, 278, ad, 14), False, True) for i, ic, x, ad in (("ot", OT, X2[0], "ot"), ("tavsan", TAVSAN, X2[1], "tavşan"), ("yilan", YILAN, X2[2], "yılan"), ("kartal", KARTAL, X2[3], "kartal")))
    + g("gunes", koy(GUNES, X2[0], 24, .55)) + cubuk("c-ot", X2[0], 136) + cubuk("c-tav", X2[1], 84, .24) + cubuk("c-yil", X2[2], 20, .3) + cubuk("c-kar", X2[3], 6)
    + harca("h-tav", X2[1], 98) + harca("h-yil", X2[2], 160)
    + g("g1", ok(X2[0] + 26, 120, X2[1] - 24, 120, "#fff", 4)) + g("g2", ok(X2[1] + 26, 178, X2[2] - 24, 178, "#fff", 4)) + g("g3", ok(X2[2] + 26, 178, X2[3] - 24, 178, "#fff", 4))
    + g("l-har", T(X2[1] + 6, 34, "koşma, nefes, ısınma", 14, KIR)))

# ---------- 3. bölüm: biyolojik birikim ----------


def nokta(i, n, ara, cap=3.2):
    r, L, a, u = random.Random(5 + i), [], KY[i], KY[i + 1]
    for _ in range(90000):
        if len(L) == n: break
        y = r.uniform(u + (20 if i == 3 else 7), a - 7); h = yar(y) - 9; x = AX + r.uniform(-h, h)
        if all((x - p) ** 2 + (y - q) ** 2 > ara ** 2 for p, q in L): L.append((x, y))
    assert len(L) == n, (i, len(L))
    return "".join(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{cap}' fill='#d9a6ff' stroke='#4b1f7a' stroke-width='1'/>" for x, y in L)


S3 = svg("Zararlı madde yukarı çıktıkça birikir",
    kat(0, dizi(MISIR, 5, 240, 44, .75), "mısır") + kat(1, dizi(KURT, 3, 181, 54, .68), "mısır kurdu") + kat(2, dizi(SERCE, 2, 119, 42, .62), "serçe") + kat(3, koy(LEYLEK, AX, 62, .6), "leylek")
    + g("n1", nokta(0, 7, 20)) + g("n2", nokta(1, 13, 13)) + g("n3", nokta(2, 18, 9)) + g("n4", nokta(3, 20, 6.6, 2.5))
    + g("l-not", "<circle cx='26' cy='30' r='4' fill='#d9a6ff'/>" + T(38, 35, "zararlı madde", 14, "#d9a6ff", "start"))
    + g("atik", ok(300, 178, 342, 178, KIR, 4) + T(346, 160, "birazı atılır", 13, KIR))
    + g("l-ad", T(20, 62, "BİYOLOJİK", 15, SARI, "start") + T(20, 80, "BİRİKİM", 15, SARI, "start"))
    + g("gok", daire(GOKDOGAN, 332, 62, 38, 1) + T(332, 118, "gökdoğan", 14)))

# ---------- 4. bölüm: denge ----------
X4 = (54, 152, 250, 346)
_sut = lambda id_, x, ad, ic: g(id_, f"<rect x='{x - 40}' y='54' width='80' height='182' rx='14' fill='#2a3a70' stroke='#7d9bff' stroke-width='1.5'/>" + ic, False, True) + T(x, 260, ad, 14.5)
S4 = svg("Bir canlı azalınca", "<g transform='translate(-8 0)'>"
    + _sut("cimen", X4[0], "çimen", koy(OT, 54, 206, .85) + koy(OT, 38, 160, .6)) + _sut("cekirge", X4[1], "çekirge", koy(CEKIRGE, 152, 206, .85))
    + _sut("kirpi", X4[2], "kirpi", koy(KIRPI, 252, 206, .85)) + _sut("tilki", X4[3], "tilki", koy(TILKI, 346, 206, .85))
    + g("cim2", koy(OT, 72, 160, .6) + koy(OT, 38, 118, .6) + koy(OT, 72, 118, .6) + koy(OT, 54, 80, .6)) + g("cek2", koy(CEKIRGE, 152, 166, .85) + koy(CEKIRGE, 152, 126, .85) + koy(CEKIRGE, 152, 86, .85), False)
    + g("kir2", koy(KIRPI, 252, 156, .85) + koy(KIRPI, 252, 106, .85), False) + g("til2", koy(TILKI, 346, 154, .85), False)
    + g("oklar", ok(97, 145, 110, 145, SARI, 3.5) + ok(195, 145, 208, 145, SARI, 3.5) + ok(293, 145, 304, 145, SARI, 3.5), False)
    + g("ilac", "".join(f"<ellipse cx='{x}' cy='{y}' rx='17' ry='9' fill='#c9d3f2' opacity='.75'/>" for x, y in ((130, 22), (152, 16), (174, 22), (152, 28))) + "".join(f"<path d='M{x} 38 v12' stroke='#c9d3f2' stroke-width='3' stroke-linecap='round'/>" for x in (134, 152, 170)))
    + g("d-cek", ok(152, 14, 152, 46, KIR, 6)) + g("d-cim", ok(54, 46, 54, 14, YES, 6)) + g("d-kir", ok(250, 14, 250, 46, KIR, 6)) + g("d-til", ok(346, 14, 346, 46, KIR, 6)) + "</g>")

IZLE = {
    "baslik": "Kim altta, kim üstte?",
    "hap": [{"i": 0, "c": "Ekoloji piramidinin en {altında|üstünde} üreticiler bulunur."},
            {"i": 3, "c": "Yukarı çıktıkça biriken zararlı madde {artar|azalır}."}],
    "bolumler": [
        {"baslik": "Piramidi kuruyoruz", "sahne": S1,
         "adimlar": [
             {"s": "Zincirimiz şu: ot, tavşan, yılan, kartal. Şimdi üst üste dizelim. En alta üretici gelir: ot.", "ac": ["kat1"], "vurgu": ["kat1"], "isaret": "kat1"},
             {"s": "Üstüne sırayla tüketiciler gelir: tavşan, yılan ve en tepeye kartal.", "ac": ["kat2", "kat3", "kat4"], "vurgu": ["kat2", "kat3", "kat4"], "isaret": "kat4"},
             {"s": "Bu modele ekoloji piramidi denir. Her katı bir beslenme basamağıdır.", "ac": ["l-bas"], "vurgu": ["l-bas"], "isaret": "l-bas"},
             {"s": "Say bakalım: Ot çok, kartal tek. Yukarı çıktıkça genellikle birey sayısı ve toplam kütle azalır.", "kapa": ["l-bas"], "ac": ["l-ust"], "vurgu": ["l-ust"], "isaret": "l-ust"},
             {"s": "Ama tek tek bakarsan, canlıların vücudu genellikle büyür.", "ac": ["l-vuc"], "vurgu": ["l-vuc"], "isaret": "l-vuc"},
             {"s": "Mantar ve bakteriler her basamakta iş yapar. Bu yüzden ayrıştırıcılar yan yüzde gösterilir.", "kapa": ["l-ust", "l-vuc"], "ac": ["yanyuz", "l-ayr"], "vurgu": ["yanyuz", "l-ayr"], "isaret": "l-ayr"},
             {"s": "Akılda kalsın: Piramidin tabanı geniş, tepesi dardır.", "kapa": ["l-ayr"], "isaret": None}],
         "ozet": [0, 1, 3, 6],
         "ara": {"sonra": 3, "soru": "Birey sayısı en az olan basamak hangisi? Dokun.", "hedef": "kat4", "dokun": ["kat1", "kat2", "kat3", "kat4"]},
         "sor": {"soru": "Toplam canlı kütlesi en fazla olan basamak hangisi? Dokun.", "hedef": "kat1", "ad": "En alttaki basamak (ot)", "ipucu": "Yukarı çıkınca nelerin azaldığını anlatan cümleyi hatırla."}},
        {"baslik": "Enerji nereye gidiyor?", "sahne": S2,
         "adimlar": [
             {"s": "Ot, enerjisini güneşten alır. Sarı çubuk, ottaki enerjiyi gösteriyor.", "ac": ["gunes", "c-ot"], "vurgu": ["c-ot"], "isaret": "c-ot"},
             {"s": "Tavşan otu yer, enerji besinle ona geçer. Buna enerji aktarımı denir.", "ac": ["g1", "c-tav"], "vurgu": ["g1", "c-tav"], "isaret": "c-tav"},
             {"s": "Tavşan koşar, nefes alır, vücudunu ısıtır. Aldığı enerjinin çok büyük kısmını böyle harcar.", "kapa": ["g1"], "ac": ["h-tav", "l-har"], "sinif": {"c-tav": "+b"}, "vurgu": ["l-har"], "isaret": "l-har"},
             {"s": "Yılan tavşanı yiyince, ona yalnız bu az enerji geçer.", "kapa": ["h-tav", "l-har"], "ac": ["g2", "c-yil"], "vurgu": ["g2", "c-yil"], "isaret": "c-yil"},
             {"s": "Yılan da çoğunu harcar. Kartala daha da azı ulaşır.", "kapa": ["g2"], "ac": ["h-yil", "g3", "c-kar"], "sinif": {"c-yil": "+b"}, "vurgu": ["g3", "c-kar"], "isaret": "c-kar"},
             {"s": "Akılda kalsın: Canlılar, aldıkları enerjinin çoğunu yaşamak için harcar.", "kapa": ["h-yil", "g3", "gunes", "c-ot", "c-tav", "c-yil", "c-kar"], "isaret": None}],
         "ozet": [1, 2, 4, 5],
         "sor": {"soru": "Bu zincirde en az enerji hangi canlıya ulaşır? Dokun.", "hedef": "kartal", "ad": "Kartal", "ipucu": "Sarı çubukların nasıl değiştiğini gözünün önüne getir."}},
        {"baslik": "Biriken zararlı madde", "sahne": S3,
         "adimlar": [
             {"s": "Bir mısır tarlasındayız. Mor noktalar, ilaçlardan mısıra bulaşan zararlı madde.", "ac": ["kat1", "n1", "l-not"], "vurgu": ["n1"], "isaret": "l-not"},
             {"s": "Mısır kurdu bir sürü mısır yer. Zararlı madde de vücuduna girer.", "ac": ["kat2", "n2"], "vurgu": ["n2"], "isaret": "kat2"},
             {"s": "Bunun bir kısmı boşaltımla atılır. Bir kısmı ise vücudunda birikir.", "ac": ["atik"], "vurgu": ["atik"], "isaret": "atik"},
             {"s": "Serçe birçok mısır kurdu, leylek de birçok serçe yer. Her basamakta mor noktalar sıklaşır.", "kapa": ["atik"], "ac": ["kat3", "n3", "kat4", "n4"], "vurgu": ["n3", "n4"], "isaret": "kat3"},
             {"s": "İşte buna biyolojik birikim denir.", "ac": ["l-ad"], "vurgu": ["l-ad"], "isaret": "l-ad"},
             {"s": "Gökdoğan da kendi piramidinin tepesindedir. Biriken kirleticiler onu zayıflatır, sayısı giderek azalır.", "kapa": ["l-ad"], "ac": ["gok"], "vurgu": ["gok"], "isaret": "gok"},
             {"s": "Akılda kalsın: Vücuttan atılamayan zararlı madde birikir.", "kapa": ["gok", "n1", "n2", "n3", "n4", "l-not"], "isaret": None}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Mor noktaların en sık olduğu basamak hangisi? Dokun.", "hedef": "kat4", "dokun": ["kat1", "kat2", "kat3", "kat4"]},
         "sor": {"soru": "Kirli bir gölde küçük balık yosunu, büyük balık küçük balığı yiyor. Zararlı madde en çok hangisinde birikir?", "secenekler": ["Büyük balıkta", "Yosunda"], "dogru": 0, "ipucu": "Serçe ile leylekten söz eden cümleyi hatırla."}},
        {"baslik": "Biri azalırsa", "sahne": S4,
         "adimlar": [
             {"s": "Çimeni çekirge, çekirgeyi kirpi, kirpiyi tilki yer. Sayıları dengededir.", "vurgu": ["oklar"], "isaret": None},
             {"s": "Bir gün ilaçlama yapıldı ve çekirgeler azaldı.", "kapa": ["cek2"], "ac": ["ilac"], "vurgu": ["cekirge"], "isaret": "cekirge"},
             {"s": "Çimeni yiyen azaldı. Bu yüzden çimen çoğaldı.", "kapa": ["ilac"], "ac": ["d-cek", "cim2", "d-cim"], "vurgu": ["d-cim"], "isaret": "cimen"},
             {"s": "Kirpi ise yiyecek çekirge bulamadı. Kirpilerin sayısı azaldı.", "kapa": ["kir2"], "ac": ["d-kir"], "vurgu": ["d-kir"], "isaret": "kirpi"},
             {"s": "Kirpi azalınca tilki de aç kaldı. Tilkiler de azaldı.", "kapa": ["til2"], "ac": ["d-til"], "vurgu": ["d-til"], "isaret": "tilki"},
             {"s": "Bu yüzden her canlıyı ve yaşadığı doğal alanı korumalıyız.", "vurgu": ["oklar"], "isaret": None},
             {"s": "Akılda kalsın: Bir canlının sayısı değişince, bütün zincir etkilenir.", "kapa": ["d-cek", "d-cim", "d-kir", "d-til", "cim2"], "ac": ["cek2", "kir2", "til2"], "isaret": None}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Çekirge azalınca hangisi çoğaldı? Dokun.", "hedef": "cimen", "dokun": ["cimen", "kirpi", "tilki"], "gizle": ["d-cek", "d-cim", "d-kir"]},
         "sor": {"soru": "Yalnız bu zinciri düşün: Tilkiler azalsaydı kirpilere ne olurdu?", "secenekler": ["Sayıları azalırdı", "Sayıları artardı"], "dogru": 1, "ipucu": "Çimeni yiyenin azaldığını anlatan cümleyi hatırla."}},
    ],
    "kartlar": {
        "Ekoloji Piramidi": {"bolum": 0, "kadar": 6, "vurgu": ["kat1"], "klip": [0, 3]},
        "Beslenme Basamağı": {"bolum": 0, "kadar": 3, "vurgu": ["l-bas"], "klip": [1, 3]},
        "Birey Sayısı": {"bolum": 0, "kadar": 4, "vurgu": ["l-ust"], "klip": [2, 4]},
        "Vücut Büyüklüğü": {"bolum": 0, "kadar": 5, "vurgu": ["kat4"], "klip": [3, 5]},
        "Enerji Aktarımı": {"bolum": 1, "kadar": 5, "vurgu": ["c-kar"], "klip": [1, 5]},
        "Biyolojik Birikim": {"bolum": 2, "kadar": 5, "vurgu": ["n4"], "klip": [1, 5]},
        "Doğal Denge": {"bolum": 3, "kadar": 5, "vurgu": ["oklar"], "klip": [1, 6]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
