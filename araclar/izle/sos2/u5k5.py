# Sosyal 2. dönem u5k5 — Üretim, Dağıtım, Tüketim ve Tasarruf · İzle verisi (kitap s. 94–100, 104–106)
# Kaynak: s. 95 (Göksu'nun meyve suyu işletmesi; yatırım, pazarlama, üretim, dağıtım, tüketim adımları), s. 100 (üç halka, tanımlar, döngü), s. 104 (tasarruf tanımı, örnekleri, yatırım bağı), s. 105 (Tasarruf Kulübü → kütüphane).
# Yorum: kitap hikâyedeki adımları öğrenciye buldurur; "araç gereç almak = yatırım, şişelemek = üretim, afiş ve sosyal medya = pazarlama, markete ulaştırmak = dağıtım, satın alıp içmek = tüketim" eşleştirmesi s. 94 ve s. 100 tanımlarından yapıldı.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ekonomi.py")).items() if not k.startswith("__")})
_AD = ("yatırım", "üretim", "pazarlama", "dağıtım", "tüketim")
def cip(i): x = 42 + 79 * i; return g(f"c{i}", f"<rect x='{x - 38}' y='32' width='76' height='24' rx='9' fill='{KOYU}' stroke='{SARI}' stroke-width='1.5'/>" + T(x, 48.5, _AD[i], 13, SARI))
MEY = sahne("Göksu'nun meyve suyu", "<g id='bahce'>" + koy(agac(), 40, 226, 1.7) + koy(agac("#ffd166"), 356, 226, 1.7) + "</g>" + g("goksu", koy(kadin("#ff9f43"), 104, 286, 1.7), gizli=False)
    + g("hayal", f"<ellipse cx='190' cy='130' rx='62' ry='46' fill='#fff' stroke='{KOYU}' stroke-width='1.5'/><circle cx='140' cy='184' r='8' fill='#fff' stroke='{KOYU}'/><circle cx='126' cy='202' r='5' fill='#fff' stroke='{KOYU}'/>" + koy(sise(), 190, 162, 1.7))
    + g("makine", koy(makine(), 196, 284, 1.45), alan=(140, 196, 112, 92)) + g("siseler", "".join(koy(sise(), x, 286, 1.15) for x in (268, 292, 316)), alan=(254, 236, 76, 54)) + g("afis", koy(afis(), 318, 208, 1.5), alan=(276, 102, 84, 108))
    + "<g id='yol' class='iz-gizli'><rect width='400' height='300' fill='#6fa8d8'/><rect y='204' width='400' height='96' fill='#59627c'/><path d='M0,256 H400' stroke='#fff' stroke-width='3' stroke-dasharray='20 14'/>" + koy(fabrika("#ffe3b0", "#ff9f43"), 66, 206, 1.1) + g("market", koy(market(), 324, 206, 1.55), gizli=False) + "</g>"
    + "<path id='y-kam' d='M76,290 L206,290' fill='none' stroke='none'/>" + nesne("kamyon", 76, 290, koy(kamyon("#3f8fd6", koy(sise(), -34, -11, .85) + koy(sise(), -16, -11, .85) + koy(sise(), 2, -11, .85)), 0, 0, 1.3))
    + g("alici", kisi(304, 288, "#c86bd6", 1.6) + koy(sise(), 338, 280, 1) + kisi(374, 288, "#2f9e6e", 1.6))
    + "".join(cip(i) for i in range(5)) + bant("GÖKSU'NUN MEYVE SUYU"), gok="#6fb1de")

_N = {"uret": (200, 96), "dagit": (312, 226), "tuket": (88, 226)}
def halka(ad, ic): x, y = _N[ad]; return g("h-" + ad, f"<circle cx='{x}' cy='{y}' r='46' fill='#24305a' stroke='{SARI}' stroke-width='4'/>" + g("i-" + ad, ic), gizli=False, tik=True, alan=(x - 46, y - 46, 92, 92))
DON = sahne("Üretim, dağıtım, tüketim döngüsü", halka("uret", koy(fabrika(), 200, 124, .72)) + halka("dagit", koy(kamyon(), 313, 246, .82)) + halka("tuket", kisi(76, 250, "#4f7cff", 1.25) + koy(sepet(), 104, 252, .75))
    + g("ok1", ok(246, 128, 286, 172, "#8fe0b0", 7)) + g("ok2", ok(256, 240, 146, 240, "#8fe0b0", 7)) + g("ok3", ok(112, 172, 152, 128, "#8fe0b0", 7))
    + lbl("l-uret", 262, 74, ["üretim"], 15, SARI, anc="start") + lbl("l-dagit", 312, 290, ["dağıtım"], 15, SARI) + lbl("l-tuket", 88, 290, ["tüketim"], 15, SARI)
    + g("isler", "".join(baret(x, 184, c, .95) for x, c in ((176, "#c86bd6"), (200, "#2f9e6e"), (224, "#e08a3a"))) + T(200, 201, "yeni işler", 13))
    + g("gelis", koy(cubuk(), 200, 214, 1.05)) + bant("ÜÇ HALKALI ZİNCİR"), yer=300, gok="#34588f")

def kay(id_, x, ic, s): return f"<circle cx='{x}' cy='92' r='32' fill='#24305a' stroke='{SARI}' stroke-width='2.5'/>" + ic + T(x, 143, s, 14)
TAS = sahne("Tasarruf nedir?", g("kumbara", koy(para(11), 198, 198) + koy(kumbara(), 200, 286, 1.45), gizli=False, alan=(152, 214, 100, 76))
    + g("kaynak", kay("", 56, koy(para(17), 56, 92), "para") + kay("", 152, f"<path d='M152,68 q-22,28 0,40 q22,-12 0,-40 Z' fill='#5ec4ff' stroke='{KOYU}'/>", "su") + kay("", 248, koy(ampul(), 248, 112, 1), "enerji") + kay("", 344, koy(saat(18), 344, 92), "zaman"))
    + g("musluk", koy(musluk(), 52, 246, 1.3) + f"<path d='M50,256 h30 l-4,32 h-22 Z' fill='#d9ecff' fill-opacity='.7' stroke='{KOYU}'/><path d='M53,272 h24 l-3,14 h-18 Z' fill='#5ec4ff'/>") + g("defter", f"<rect x='96' y='228' width='46' height='60' rx='3' fill='#fff' stroke='{KOYU}' stroke-width='1.5'/><rect x='96' y='228' width='9' height='60' fill='#e0565b'/><path d='M110,240 H137 M110,249 H137 M110,258 H137 M110,267 H137 M110,276 H130' stroke='#7d8bb8' stroke-width='2.2'/>", alan=(92, 222, 54, 70))
    + g("geri", koy(geridonusum(), 330, 288, 1.4), alan=(292, 216, 76, 76)) + g("atik", koy(sise("#cfe6ff"), 276, 288, 1) + koy(kagit(), 384, 270, .9))
    + g("koru", koy(kalkan(), 200, 178, 1.15)) + bant("KAYNAKLARI KULLANMAK"), yer=236, gok="#4a78a8")

BIR = sahne("Birikimin gücü", g("okul", koy(okul(), 104, 222, 1.7), gizli=False, alan=(30, 112, 148, 112)) + g("cocuk", "".join(koy(cocuk(c), x, 288, 1.35) for x, c in ((40, "#4f7cff"), (88, "#c86bd6"), (136, "#2f9e6e"), (184, "#e08a3a"))), gizli=False, alan=(16, 234, 196, 58))
    + g("kumbara", koy(kumbara(), 304, 284, 1.9), gizli=False, alan=(244, 194, 124, 94)) + g("paralar", "".join(koy(para(11), x, y) for x, y in ((282, 116), (314, 98), (300, 146), (332, 138), (296, 176), (268, 158))))
    + "<g id='kutup' class='iz-gizli'><rect width='400' height='300' fill='#e6d5b5'/><rect y='226' width='400' height='74' fill='#b98a55'/>" + koy(raf(), 84, 228, 1.6) + koy(raf(), 316, 228, 1.6) + f"<rect x='150' y='256' width='100' height='8' fill='#8a5a2e' stroke='{KOYU}'/><path d='M160,264 V290 M240,264 V290' stroke='#8a5a2e' stroke-width='6'/>" + koy(kitap("#4f7cff"), 200, 256, 1) + "".join(koy(cocuk(c), x, 290, 1.35) for x, c in ((128, "#2f9e6e"), (274, "#c86bd6"))) + "</g>"
    + "<g id='ulke' class='iz-gizli'><rect width='400' height='300' fill='#3d6ca3'/><rect y='226' width='400' height='74' fill='#3f7a55'/>" + g("yigin", "".join(koy(para(15), x, 220 - 11 * j) for x, n in ((44, 3), (76, 5), (108, 7)) for j in range(n)) + T(76, 250, "tasarruf", 15, SARI), gizli=False) + "</g>"
    + g("fab", ok(136, 186, 176, 186) + koy(fabrika(), 238, 228, 1.1) + T(238, 250, "yatırım", 15, SARI)) + g("gelir", koy(cubuk(), 344, 224, 1.4) + "".join(baret(x, 294, c, .8) for x, c in ((210, "#4f7cff"), (238, "#c86bd6"), (266, "#e08a3a"))) + T(344, 250, "gelir", 15, SARI))
    + bant("BİRİKİMİN GÜCÜ"), gok="#5b9bd0")

IZLE = {
    "baslik": "Bir ürün bize nasıl ulaşır?",
    "hap": [{"i": 1, "c": "Dağıtım, malları {tüketiciye|fabrikaya} ulaştırır."},
            {"i": 4, "c": "Tasarruf, kaynakları {verimli|gereksiz} kullanmaktır."}],
    "bolumler": [
        {"baslik": "Göksu'nun meyve suyu", "sahne": MEY, "adimlar": [
            {"s": "Göksu, çocukken bahçedeki meyvelerden içecek üretmeyi hayal ederdi.", "ac": ["hayal"], "vurgu": ["hayal"], "isaret": "hayal"},
            {"s": "Büyüyünce işletmesini kurdu, araç gereç aldı. Buna yatırım denir.", "kapa": ["hayal"], "ac": ["makine", "c0"], "vurgu": ["makine"], "isaret": "makine"},
            {"s": "Meyve suyunu hazırladı, şişelere doldurdu. Bu, üretimdir.", "ac": ["siseler", "c1"], "vurgu": ["siseler"], "isaret": "siseler"},
            {"s": "Afişler tasarladı, sosyal medyada ürününü tanıttı. Buna pazarlama denir.", "kapa": ["bahce"], "ac": ["afis", "c2"], "vurgu": ["afis"], "isaret": "afis"},
            {"s": "Şişeleri marketlere ve sipariş verenlere ulaştırdı. Bu, dağıtımdır.", "kapa": ["goksu", "makine", "siseler", "afis"], "ac": ["yol", "kamyon", "c3"], "yol": {"n": "kamyon", "p": ["y-kam"]}, "isaret": None},
            {"s": "İnsanlar meyve suyunu satın aldı ve içti. Bu da tüketimdir.", "ac": ["alici", "c4"], "vurgu": ["alici"], "isaret": "alici"},
            {"s": "Akılda kalsın: Bir ürün, bize gelene kadar birçok adımdan geçer.", "kapa": ["c0", "c1", "c2", "c3", "c4", "alici"], "isaret": "t-bas"}],
         "ozet": [2, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Göksu ürününü hangisiyle tanıttı? Dokun.", "hedef": "afis", "dokun": ["afis", "makine", "siseler"], "gizle": ["c2"]},
         "sor": {"soru": "Göksu'nun şişeleri markete ulaştırması hangi adımdır?", "secenekler": ["Üretim", "Dağıtım"], "dogru": 1, "ipucu": "Marketlerden söz eden cümleyi hatırla."}},
        {"baslik": "Üç halkalı zincir", "sahne": DON, "adimlar": [
            {"s": "Ekonominin temelinde üç aşama var. Bunlar bir zincirin halkaları gibi bağlıdır.", "isaret": None},
            {"s": "İlk halka üretim. İhtiyaçlar için mal ve hizmet ortaya konur. Üretim artınca yeni işler açılır.", "ac": ["i-uret", "l-uret", "isler"], "vurgu": ["h-uret"], "isaret": "h-uret"},
            {"s": "İkinci halka dağıtım. Mallar tüketiciye ulaşır. Yollar ve depolar gelişmişse ürün hızlı gelir.", "kapa": ["isler"], "ac": ["ok1", "i-dagit", "l-dagit"], "vurgu": ["h-dagit"], "isaret": "h-dagit"},
            {"s": "Üçüncü halka tüketim. İhtiyacımız olan ürünleri kullanırız.", "ac": ["ok2", "i-tuket", "l-tuket"], "vurgu": ["h-tuket"], "isaret": "h-tuket"},
            {"s": "Tüketim artınca yeniden üretim gerekir. Böylece döngü başa döner.", "ac": ["ok3"], "vurgu": ["ok3"], "isaret": "ok3"},
            {"s": "Üç halka dengeli yürürse ülkenin ekonomisi gelişir.", "ac": ["gelis"], "vurgu": ["gelis"], "isaret": "gelis"},
            {"s": "Akılda kalsın: Üç halka birbirine bağlıdır.", "kapa": ["gelis"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Hangisi artınca yeni işler açılır? Dokun.", "hedef": "h-uret", "dokun": ["h-uret", "h-dagit"]},
         "sor": {"soru": "Ürünleri kullandığımız halka hangisi? Dokun.", "hedef": "h-tuket", "ad": "Tüketim", "ipucu": "İhtiyacımız olan ürünlerden söz eden cümleyi hatırla."}},
        {"baslik": "Tasarruf nedir?", "sahne": TAS, "adimlar": [
            {"s": "Tasarruf, elimizdeki kaynakları en verimli şekilde kullanmaktır.", "vurgu": ["kumbara"], "isaret": "kumbara"},
            {"s": "Kaynak yalnız para değildir. Su, enerji ve zaman da birer kaynaktır.", "ac": ["kaynak"], "vurgu": ["kaynak"], "isaret": "kaynak"},
            {"s": "Suyu ihtiyacımız kadar kullanırız. Defterimizin sayfalarını boşa harcamayız.", "ac": ["musluk", "defter"], "vurgu": ["musluk", "defter"], "isaret": "defter"},
            {"s": "Cam, kâğıt, plastik ve pilleri geri dönüşüme göndeririz.", "ac": ["geri", "atik"], "vurgu": ["geri"], "isaret": "geri"},
            {"s": "Böylece kaynakları, gelecekteki ihtiyaçlarımız için korumuş oluruz.", "ac": ["koru"], "vurgu": ["koru"], "isaret": "koru"},
            {"s": "Akılda kalsın: Tasarruf, gereksiz tüketimi önler.", "kapa": ["koru"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 5],
         "ara": {"sonra": 3, "soru": "Boş cam şişeyi hangisine atarız? Dokun.", "hedef": "geri", "dokun": ["geri", "kumbara", "defter"], "gizle": ["atik"]},
         "sor": {"soru": "Hangisi tasarruftur?", "secenekler": ["Defterin bütün sayfalarını kullanmak", "Yarım defteri atıp yenisini almak"], "dogru": 0, "ipucu": "Evde ve okulda yaptıklarımızdan söz eden cümleleri hatırla."}},
        {"baslik": "Birikimin gücü", "sahne": BIR, "adimlar": [
            {"s": "Bir ortaokulda öğrenciler Tasarruf Kulübü kurdu. Harçlıklarından her gün azar azar biriktirdiler.", "vurgu": ["cocuk"], "isaret": "cocuk"},
            {"s": "Aylar geçti, kumbaralar doldu. Küçük miktarlar büyük bir birikime dönüştü.", "ac": ["paralar"], "vurgu": ["kumbara"], "isaret": "kumbara"},
            {"s": "Öğrenciler bu parayla okullarına kütüphane kurdu.", "kapa": ["paralar"], "ac": ["kutup"], "vurgu": ["kutup"], "isaret": "kutup"},
            {"s": "Ülkeler için de böyledir. Yatırım yapabilmek için tasarruf gerekir.", "kapa": ["kutup"], "ac": ["ulke", "fab"], "vurgu": ["yigin"], "isaret": "yigin"},
            {"s": "Yatırım artınca üretim artar, yeni işler açılır. Ülkenin geliri yükselir.", "ac": ["gelir"], "vurgu": ["gelir"], "isaret": "gelir"},
            {"s": "Akılda kalsın: Küçük birikimler, büyük işlere dönüşebilir.", "kapa": ["ulke", "fab", "gelir"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 1, "soru": "Küçük paralar nerede birikti? Dokun.", "hedef": "kumbara", "dokun": ["kumbara", "okul", "cocuk"], "gizle": ["paralar"]},
         "sor": {"soru": "Öğrenciler birikimleriyle ne yaptı?", "secenekler": ["Bir geziye çıktılar", "Kütüphane kurdular"], "dogru": 1, "ipucu": "Paranın nereye harcandığını anlatan cümleyi hatırla."}},
    ],
    "kartlar": {
        "Yatırım": {"bolum": 3, "kadar": 5, "vurgu": ["fab"], "klip": [3, 5]},
        "Üretim": {"bolum": 0, "kadar": 3, "vurgu": ["siseler"], "klip": [1, 3]},
        "Pazarlama": {"bolum": 0, "kadar": 4, "vurgu": ["afis"], "klip": [2, 4]},
        "Dağıtım": {"bolum": 0, "kadar": 5, "vurgu": ["kamyon"], "klip": [3, 5]},
        "Tüketim": {"bolum": 0, "kadar": 6, "vurgu": ["alici"], "klip": [4, 6]},
        "Ekonomik Döngü": {"bolum": 1, "kadar": 6, "vurgu": ["ok3"], "klip": [0, 6]},
        "Tasarruf": {"bolum": 2, "kadar": 4, "vurgu": ["kaynak"], "klip": [0, 5]},
    },
}
