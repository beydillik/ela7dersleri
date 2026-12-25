# Fen u7k1 — Besin Zinciri ve Besin Ağı · İzle verisi (2. kitap s. 132–137)
# Kaynak: Kerem'in günlüğü (yaprak, tırtıl, serçe) s. 132; besin zinciri, üretici, tüketici, ayrıştırıcı s. 133; ok yönü, ot–çekirge–kuş–tilki, öğle yemeği, otçul/etçil/hepçil s. 134; besin ağı s. 137.
# Besin ağındaki canlılar Görsel 7.1.3'ten seçildi (kuş, yılan, tilki, şahin, çekirge, fare, tavşan, ot); oklar görseldeki gibi (25 Aralık 2026'da PDF'le karşılaştırıldı). Sadelik için baykuş, kurbağa ve tavşan → şahin oku çizilmedi.
import os, runpy
Y = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_canli.py")); globals().update({k: v for k, v in Y.items() if not k.startswith("__")})


def canli(id_, ic, x, y, ad, r=36, k=1, gizli=True, tik=True, renk="#fff", boy=14):
    return g(id_, daire(ic, x, y, r, k) + T(x, y + r + 17, ad, boy, renk), gizli, tik)


# ---------- 1. bölüm: Kerem'in gördüğü ----------
S1 = svg("Yaprak, tırtıl ve serçe",
    g("gunes", koy(GUNES, 48, 48, 1)) + g("isik", "".join(f"<path class='iz-akis' d='M{a} {b} L{c} {d}' stroke='{SARI}' stroke-width='4' stroke-linecap='round' fill='none'/>" for a, b, c, d in ((54, 88, 58, 114), (68, 84, 76, 112), (80, 74, 94, 112))))
    + canli("yaprak", YAPRAK, 72, 160, "yaprak", 40) + canli("tirtil", TIRTIL, 200, 160, "tırtıl", 40) + canli("serce", SERCE, 328, 160, "serçe", 40)
    + g("ok1", ok(118, 160, 154, 160, SARI, 5)) + g("ok2", ok(246, 160, 282, 160, SARI, 5))
    + "<path id='y-1' d='M72 160 L200 160' fill='none' stroke='none'/><path id='y-2' d='M200 160 L328 160' fill='none' stroke='none'/>"
    + g("enerji", "<circle r='13' fill='#ffe9a8' opacity='.4'/><path d='M3 -11 L-7 2 H-1 L-3 11 L7 -2 H1Z' fill='#ffd166' stroke='#1b2340' stroke-width='1'/>").replace("<g id='enerji' class='iz-gizli'>", "<g id='enerji' class='iz-gizli' transform='translate(72 160)'>")
    + g("l-ure", T(72, 240, "ÜRETİCİ", 14, YES)) + g("l-tuk", T(264, 246, "TÜKETİCİLER", 14, KIR) + f"<path d='M164 226 V230 H364 V226' stroke='{KIR}' stroke-width='2' fill='none'/>")
    + g("l-ad", T(220, 48, "BESİN ZİNCİRİ", 18, SARI)))

# ---------- 2. bölüm: kim kaçıncı ----------
X2 = (54, 151, 249, 346)
S2 = svg("Ot, çekirge, kuş, tilki ve ayrıştırıcılar",
    canli("ot", OT, X2[0], 92, "ot", 35) + canli("cekirge", CEKIRGE, X2[1], 92, "çekirge", 35) + canli("kus", KUS, X2[2], 92, "kuş", 35) + canli("tilki", TILKI, X2[3], 92, "tilki", 35, .9)
    + g("oklar", "".join(ok(X2[i] + 38, 92, X2[i + 1] - 37, 92, SARI, 4) for i in range(3)))
    + g("l-ure", T(X2[0], 42, "üretici", 14, YES)) + g("l-bir", T(X2[1], 26, "birincil", 14, KIR) + T(X2[1], 43, "tüketici", 14, KIR)) + g("l-iki", T(X2[2], 26, "ikincil", 14, KIR) + T(X2[2], 43, "tüketici", 14, KIR)) + g("l-uc", T(X2[3], 26, "üçüncül", 14, KIR) + T(X2[3], 43, "tüketici", 14, KIR))
    + g("kalinti", koy(KALINTI, 74, 222, 1.1) + koy(KALINTI, 328, 222, 1.1, True) + T(74, 262, "ölü yapraklar,", 13, SOLUK) + T(74, 278, "atıklar", 13, SOLUK))
    + g("coz", "".join(f"<path class='iz-akis' d='M{x} 152 L{x2} 186' stroke='{MOR}' stroke-width='3' stroke-linecap='round' fill='none'/>" for x, x2 in ((X2[0], 150), (X2[1], 178), (X2[2], 222), (X2[3], 250))))
    + g("mantar", f"<rect x='138' y='190' width='124' height='70' rx='16' fill='#3a2a66' stroke='{MOR}' stroke-width='2'/>" + koy(MANTAR, 172, 224, .95) + koy(BAKTERI, 226, 226, .95), tik=True)
    + g("l-mb", T(200, 280, "mantar ve bakteriler", 14, MOR)))

# ---------- 3. bölüm: öğle yemeği ----------
S3 = svg("Öğle yemeğindeki besin zincirleri",
    g("tabak", f"<ellipse cx='200' cy='30' rx='62' ry='17' fill='#eef1fb'/><ellipse cx='200' cy='28' rx='44' ry='10' fill='#c9582f'/><circle cx='182' cy='26' r='6' fill='#e5484d'/><circle cx='204' cy='29' r='5' fill='#6fbf5a'/><circle cx='220' cy='26' r='6' fill='#8a4f2a'/>" + T(276, 34, "etli türlü", 14, SOLUK, "start"), False)
    + canli("domates", DOMATES, 70, 100, "domates", 34, .95) + canli("sen1", COCUK, 330, 100, "sen", 34, .95) + g("ok1", ok(110, 100, 290, 100, SARI, 5))
    + canli("yonca", YONCA, 70, 220, "yonca", 34, .95) + canli("kuzu", KUZU, 200, 220, "kuzu", 34, .95) + canli("sen2", COCUK, 330, 220, "sen", 34, .95) + g("ok2", ok(110, 220, 160, 220, SARI, 5)) + g("ok3", ok(240, 220, 290, 220, SARI, 5))
    + g("l-1", T(200, 84, "birincil tüketici", 14, KIR)) + g("l-2", T(200, 178, "birincil", 14, KIR)) + g("l-3", T(330, 178, "ikincil", 14, KIR)))

# ---------- 4. bölüm: besin ağı ----------
AG = {"ot": (OT, 200, 252, "ot"), "cekirge": (CEKIRGE, 66, 186, "çekirge"), "fare": (FARE, 200, 176, "fare"), "tavsan": (TAVSAN, 334, 186, "tavşan"),
      "kus": (KUS, 66, 108, "kuş"), "yilan": (YILAN, 118, 38, "yılan"), "tilki": (TILKI, 334, 104, "tilki"), "sahin": (SAHIN, 232, 38, "şahin")}
R = 25


def bag(a, b, renk=SARI):
    (_, x1, y1, _), (_, x2, y2, _) = AG[a], AG[b]; L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; u, v = (x2 - x1) / L, (y2 - y1) / L
    return ok(round(x1 + u * (R + 3), 1), round(y1 + v * (R + 3), 1), round(x2 - u * (R + 3), 1), round(y2 - v * (R + 3), 1), renk, 3.5)


def dugum(k):
    ic, x, y, ad = AG[k]; sag = x >= 200 or k == "sahin"
    return g(k, daire(ic, x, y, R, .7) + T(x + (R + 5 if sag and x < 300 else (-(R + 5) if x > 300 else R + 5)), y + 5, ad, 13.5, "#fff", "end" if x > 300 else "start") if k not in ("kus", "yilan") else daire(ic, x, y, R, .7) + T(x - R - 5, y + 5, ad, 13.5, "#fff", "end"), True, True)


S4 = svg("Çayırdaki besin ağı",
    g("z1", bag("ot", "cekirge") + bag("cekirge", "kus") + bag("kus", "yilan") + bag("yilan", "sahin")) + g("z2", bag("ot", "fare", YES) + bag("fare", "sahin", YES))
    + g("z3", bag("ot", "tavsan", MAVI) + bag("tavsan", "tilki", MAVI)) + g("z4", bag("fare", "tilki", KIR))
    + "".join(dugum(k) for k in AG))

IZLE = {
    "baslik": "Kim kimi yer?",
    "hap": [{"i": 1, "c": "Besin zincirinde okun ucu, {yiyen|yenen} canlıyı gösterir."},
            {"i": 4, "c": "Birçok besin {zinciri|piramidi} birleşince besin ağı oluşur."}],
    "bolumler": [
        {"baslik": "Kerem'in gördükleri", "sahne": S1,
         "adimlar": [
             {"s": "Kerem piknikte bir tırtılın yaprak yediğini gördü. Sonra bir serçe geldi, tırtılı yedi.", "ac": ["yaprak", "tirtil", "serce"], "vurgu": ["tirtil"], "isaret": "tirtil"},
             {"s": "Peki yaprak ne yer? Hiçbir şey! Bitkiler, güneşin ışık enerjisiyle kendi besinini üretir.", "ac": ["gunes", "isik"], "vurgu": ["yaprak"], "isaret": "gunes"},
             {"s": "Bu yüzden bitkilere üretici denir. Tırtıl ve serçe ise tüketicidir: Besinini başka canlılardan alır.", "ac": ["l-ure", "l-tuk"], "vurgu": ["l-ure", "l-tuk"], "isaret": "l-ure"},
             {"s": "Şimdi enerjiyi izle. Besinle birlikte yapraktan tırtıla, oradan serçeye geçiyor.", "kapa": ["l-ure", "l-tuk"], "ac": ["enerji"], "yol": {"n": "enerji", "p": ["y-1", "y-2"]}},
             {"s": "Bu sıraya besin zinciri denir. Okla gösterilir; okun ucu, yiyen canlıya bakar.", "kapa": ["enerji"], "ac": ["l-ad", "ok1", "ok2"], "vurgu": ["ok1", "ok2"], "isaret": "ok1"},
             {"s": "Akılda kalsın: Besin zincirinin ilk basamağı hep üreticidir.", "kapa": ["l-ad", "ok1", "ok2"], "vurgu": ["yaprak"], "isaret": "yaprak"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 2, "soru": "Kendi besinini üreten hangisi? Dokun.", "hedef": "yaprak", "dokun": ["yaprak", "tirtil", "serce"]},
         "sor": {"soru": "Fare buğday yiyor. Zinciri çizerken okun ucu kimi göstermeli?", "secenekler": ["Buğdayı", "Fareyi"], "dogru": 1, "ipucu": "Zincirin nasıl çizildiğini anlatan cümleyi hatırla."}},
        {"baslik": "Kim kaçıncı?", "sahne": S2,
         "adimlar": [
             {"s": "Daha uzun bir zincire bakalım: ot, çekirge, kuş ve tilki.", "ac": ["ot", "cekirge", "kus", "tilki", "oklar"], "vurgu": ["oklar"], "isaret": None},
             {"s": "Ot üreticidir. Otu yiyen çekirge, birincil tüketicidir.", "ac": ["l-ure", "l-bir"], "vurgu": ["cekirge", "l-bir"], "isaret": "cekirge"},
             {"s": "Çekirgeyi yiyen kuş, ikincil tüketici olur. Kuşu yiyen tilki de üçüncül tüketici.", "ac": ["l-iki", "l-uc"], "vurgu": ["kus", "tilki"], "isaret": "l-iki"},
             {"s": "Peki ölen canlılar, atıklar, yere düşen yapraklar ne olur?", "kapa": ["l-ure", "l-bir", "l-iki", "l-uc"], "ac": ["kalinti"], "vurgu": ["kalinti"], "isaret": "kalinti"},
             {"s": "Bazı mantar ve bakteriler bunları çürütür, maddeler doğaya geri döner. Onlara ayrıştırıcı denir.", "ac": ["mantar", "l-mb"], "vurgu": ["mantar"], "isaret": "mantar"},
             {"s": "Ayrıştırıcılar zincirin yalnız bir yerinde değil, her basamağında bulunabilir.", "ac": ["coz"], "vurgu": ["coz"], "isaret": "mantar"},
             {"s": "Akılda kalsın: Bir canlının sırasını, kimi yediği belirler.", "kapa": ["l-mb", "coz"], "vurgu": ["oklar"], "isaret": "oklar"}],
         "ozet": [1, 2, 4, 6],
         "ara": {"sonra": 2, "soru": "İkincil tüketici hangisi? Dokun.", "hedef": "kus", "dokun": ["ot", "cekirge", "kus", "tilki"]},
         "sor": {"soru": "Kurumuş yaprakları toprağa geri kazandıran hangisi? Dokun.", "hedef": "mantar", "ad": "Mantar ve bakteriler", "ipucu": "Çürütmekten söz eden cümleyi hatırla."}},
        {"baslik": "Öğle yemeğinde sen", "sahne": S3,
         "adimlar": [
             {"s": "Öğle yemeğinde etli türlü var. Bakalım sen kaçıncı tüketicisin?", "vurgu": ["tabak"], "isaret": "tabak"},
             {"s": "Türlüdeki domates üreticidir. Domatesi yediğinde birincil tüketici olursun.", "ac": ["domates", "ok1", "sen1", "l-1"], "vurgu": ["sen1", "l-1"], "isaret": "l-1"},
             {"s": "Türlüdeki et ise kuzudan geldi. Kuzu da yonca yemişti. Zincir uzadı!", "kapa": ["l-1"], "ac": ["yonca", "ok2", "kuzu", "ok3", "sen2"], "vurgu": ["kuzu"], "isaret": "kuzu"},
             {"s": "Yoncayı yiyen kuzu birincil tüketicidir. Kuzunun etini yiyen sen, bu kez ikincil tüketicisin.", "ac": ["l-2", "l-3"], "vurgu": ["sen2", "l-3"], "isaret": "l-3"},
             {"s": "Kuzu gibi yalnız bitki yiyene otçul, yalnız et yiyene etçil denir. Sen ikisini de yersin: Hepçilsin.", "kapa": ["l-2", "l-3"], "vurgu": ["kuzu", "sen2"], "isaret": "kuzu"},
             {"s": "Akılda kalsın: Aynı canlı, her zincirde aynı sırada olmayabilir.", "vurgu": ["sen1", "sen2"], "isaret": "sen1"}],
         "ozet": [1, 3, 5],
         "ara": {"sonra": 2, "soru": "Et zincirindeki üretici hangisi? Dokun.", "hedef": "yonca", "dokun": ["yonca", "kuzu", "sen2"], "yanlis": "Üretici, kendi besinini üreten bitkidir."},
         "sor": {"soru": "İnek ot yedi, sen de ineğin sütünü içtin. Sen kaçıncı tüketicisin?", "secenekler": ["Birincil", "İkincil"], "dogru": 1, "ipucu": "Kuzunun zincirini anlatan cümleyi hatırla."}},
        {"baslik": "Zincirler birleşince", "sahne": S4,
         "adimlar": [
             {"s": "Bir çayırdayız. Otu çekirge, çekirgeyi kuş, kuşu yılan, yılanı da şahin yer. Bu, bir zincir.", "ac": ["ot", "cekirge", "kus", "yilan", "sahin", "z1"], "vurgu": ["z1"], "isaret": "cekirge"},
             {"s": "Otu fare de yer. Fareyi de şahin yer. İşte ikinci zincir.", "ac": ["fare", "z2"], "vurgu": ["z2"], "isaret": "fare"},
             {"s": "Tavşan da ot yer, tilki de tavşanı. Üstelik tilki fareyi de yer!", "ac": ["tavsan", "tilki", "z3", "z4"], "vurgu": ["z3", "z4"], "isaret": "tilki"},
             {"s": "Demek ki bir canlı, birden çok canlıya besin olabilir.", "vurgu": ["ot"], "isaret": "ot"},
             {"s": "Birden çok besin zincirinden oluşan bu yapıya besin ağı denir.", "vurgu": ["z1", "z2", "z3", "z4"], "isaret": None},
             {"s": "Akılda kalsın: Canlılar tek bir zincirde beslenmez.", "vurgu": ["z1", "z2"], "isaret": None}],
         "ozet": [1, 2, 4],
         "ara": {"sonra": 2, "soru": "Hem farenin hem tavşanın besini hangisi? Dokun.", "hedef": "ot", "dokun": ["ot", "cekirge", "kus"], "yanlis": "Oklar bu canlıdan hem fareye hem tavşana gidiyor."},
         "sor": {"soru": "Fareyle de yılanla da beslenen canlı hangisi? Dokun.", "hedef": "sahin", "ad": "Şahin", "ipucu": "Fareden ve yılandan çıkan okları izle."}},
    ],
    "kartlar": {
        "Besin Zinciri": {"bolum": 0, "kadar": 5, "vurgu": ["ok1", "ok2"], "klip": [3, 6]},
        "Üretici": {"bolum": 0, "kadar": 3, "vurgu": ["yaprak"], "klip": [0, 3]},
        "Birincil Tüketici": {"bolum": 1, "kadar": 2, "vurgu": ["cekirge"], "klip": [0, 2]},
        "İkincil Tüketici": {"bolum": 1, "kadar": 3, "vurgu": ["kus"], "klip": [1, 3]},
        "Ayrıştırıcı": {"bolum": 1, "kadar": 5, "vurgu": ["mantar"], "klip": [3, 6]},
        "Hepçil": {"bolum": 2, "kadar": 4, "vurgu": ["sen1", "sen2"], "klip": [0, 5]},
        "Besin Ağı": {"bolum": 3, "kadar": 5, "vurgu": ["z1", "z2", "z3", "z4"], "klip": [1, 5]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
