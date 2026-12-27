# Türkçe 2. dönem u6k1 — Kutadgu Bilig: Simgeler ve Benzetmeler · İzle verisi (kitap s. 118–123)
# Kaynak: s. 118 (taht, bıçak, şeker, acı ilaç), s. 119 (güneş, doğru insan), s. 120 (yokuş, arkadaş). "Simge" tanımı kitap dışı. Şeker hükümdarın sağında (bakana göre solda), ilaç solunda.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hak.py")).items() if not k.startswith("__")})
ODA = "<rect width='400' height='300' fill='#4b4470'/><path d='M0,24 V110 Q36,70 60,24 Z M400,24 V110 Q364,70 340,24 Z' fill='#7a2f3a'/><rect y='250' width='400' height='50' fill='#8a5a3e'/><ellipse cx='200' cy='266' rx='130' ry='20' fill='#a33b44' stroke='#ffd166' stroke-width='2'/>"
hukum = lambda k=1: koy(kisi(0, 0, "#2f7a5a", 1.35, sapka="kavuk"), 0, -40)
aydoldu = lambda: kisi(0, 0, "#4f7cff", 1.7, sapka="kavuk")
sehpa = lambda x: f"<path d='M{x - 24},214 L{x - 28},256 M{x + 24},214 L{x + 28},256' stroke='#6b4a2b' stroke-width='6' stroke-linecap='round'/><rect x='{x - 38}' y='206' width='76' height='11' rx='4' fill='#a9743f' stroke='#1b2340'/>"

SIM = sahne("Hükümdarın odası", ODA + g("taht", koy(taht(), 200, 258, 1.45), gizli=False, tik=True) + g("huk", koy(hukum(), 200, 258, 1.2), gizli=False) + g("ayak", "<path d='M154,262 a14,8 0 1 0 1,0 M200,268 a14,8 0 1 0 1,0 M246,262 a14,8 0 1 0 1,0' stroke='#ffd166' stroke-width='4' fill='none'/>")
    + g("bicak", "<path d='M184,186 L150,176' stroke='#2f7a5a' stroke-width='11' stroke-linecap='round'/><circle cx='146' cy='174' r='8' fill='#e9cfa8' stroke='#1b2340'/><g transform='translate(118 172) scale(-1.5 1.5)'>" + bicak() + "</g>", gizli=False, tik=True, alan=(54, 148, 92, 46)) + g("aydoldu", koy(aydoldu(), 338, 262), gizli=False, tik=True) + serit("s-adl", 60, "“sağa sola eğilmeyen”") + serit("s-is", 60, "İş uzamaz, karar gecikmez.") + serit("s-sim", 60, "simge = anlam taşıyan nesne") + bant("HÜKÜMDARIN ODASI"))

IKI = sahne("Sağda ve solda", ODA + g("huk", koy(taht(), 200, 258, 1.2) + koy(hukum(), 200, 258, 1), gizli=False, tik=True) + sehpa(98) + sehpa(302) + g("seker", koy(seker(), 98, 206, 1.15), gizli=False, tik=True, alan=(62, 148, 72, 62)) + g("ilac", koy(ilac(), 302, 206, 1.1), gizli=False, tik=True, alan=(270, 142, 64, 68))
    + g("hakli", koy(kisi(0, 0, "#5ec4ff", 1.35), 34, 280)) + g("zorba", koy(kisi(0, 0, "#b8434e", 1.35), 366, 280)) + serit("s-gul", 60, "güler yüz ve adalet", w=230) + serit("s-buru", 60, "Yüzünü buruşturur.", w=230) + serit("s-bir", 60, "Oğlu da yabancı da birdir.", w=280) + bant("SAĞDA VE SOLDA"))

GUN = sahne("Hükümdarın adı", "<rect width='400' height='250' fill='#5a9bd8'/><path d='M0,220 Q100,170 210,208 T400,196 V300 H0 Z' fill='#4f9a5a'/>" + g("isik", "".join(f"<path d='M200,92 L{x},{y}' stroke='#ffe58a' stroke-width='16' stroke-opacity='.4' stroke-linecap='round'/>" for x, y in ((74, 206), (200, 206), (326, 206)))) + g("gunes", koy(gunes(29), 200, 88), gizli=False, tik=True)
    + g("ev", koy(ev(), 74, 252, 1.5), gizli=False, tik=True) + g("ev2", koy(ev("#c9b98f", "#6b5a3a"), 200, 252, 1.2), gizli=False) + g("agac", koy(agac(), 326, 256, 1.35), gizli=False, tik=True) + g("cicek", "".join(koy(cicek(c), x, y, 1.15) for x, y, c in ((130, 276, "#ff8fb3"), (160, 290, "#fff"), (244, 288, "#ff8fb3"), (276, 272, "#ffd9e6"), (366, 288, "#ff8fb3"), (30, 290, "#ffd9e6"))))
    + lbl("l-ayni", 322, 82, ["hep parlak"], 17) + lbl("l-es", 88, 82, ["ayırmaz"], 17) + lbl("l-duz", 76, 170, ["düzen"], 17) + bant("HÜKÜMDARIN ADI"))

YOL = sahne("İki yol", "<rect width='400' height='300' fill='#54699c'/><path d='M0,300 L0,262 L190,98 L380,262 L400,262 V300 Z' fill='#3f7a55'/>" + g("yokus", "<path d='M28,252 L176,124' stroke='#e8d39a' stroke-width='17' stroke-linecap='round'/>", gizli=False, tik=True) + g("inis", "<path d='M206,124 L352,252' stroke='#b98a6a' stroke-width='17' stroke-linecap='round'/>", gizli=False, tik=True)
    + nesne("yolcu", 0, 0, kisi(0, 0, "#4f7cff", 1.25), gizli=True) + "<path id='y-cik' d='M40,238 L170,126' fill='none' stroke='none'/>" + g("mesale", koy(mesale(), 60, 170, 1.05), tik=True, alan=(36, 94, 48, 80)) + lbl("l-yok", 100, 292, ["iyilik: zor"], 16) + lbl("l-in", 300, 292, ["kötülük: kolay"], 16)
    + g("dogru", koy(kisi(0, 0, "#2f9e6e", 1.5), 190, 262) + koy(balon("#fff", koy(kalp("#ff5c7a", .6), 0, -20)), 96, 236, 1.5) + koy(balon("#ffd166", koy(kalp("#ff5c7a", .6), 0, -20), True), 284, 236, 1.5) + T(96, 168, "düşündüğü", 16) + T(284, 168, "söylediği", 16)) + bant("İKİ YOL"))

IZLE = {
    "baslik": "Hükümdarın eşyaları konuşuyor",
    "hap": [{"i": 3, "c": "Hükümdarın karakteri {güneş|gölge} gibi değişmez."}, {"i": 5, "c": "Doğru insanın düşündüğü ile söylediği {birdir|farklıdır}."}],
    "bolumler": [
        {"baslik": "Hükümdarın odası", "sahne": SIM, "adimlar": [
            {"s": "Hükümdar Gündoğdu tahtında oturuyor. Karşısında Aydoldu var. Aydoldu, odadaki eşyalara şaşırıyor.", "vurgu": ["aydoldu"], "isaret": "aydoldu"},
            {"s": "Gümüş tahtın üç ayağı var. Ayaklar sağlam durdukça taht yıkılmaz.", "ac": ["ayak"], "isaret": "ayak"},
            {"s": "Hükümdar, benim karakterim de böyledir, diyor. Adaletten sağa sola eğilmem.", "kapa": ["ayak"], "ac": ["s-adl"], "vurgu": ["taht"], "isaret": "s-adl"},
            {"s": "Elindeki bıçak da bir şey anlatıyor: Hak arayan kimsenin işini uzatmaz.", "kapa": ["s-adl"], "ac": ["s-is"], "vurgu": ["bicak"], "isaret": "bicak"},
            {"s": "Bir anlamı gösteren nesneye simge denir. Taht ve bıçak birer simgedir.", "kapa": ["s-is"], "ac": ["s-sim"], "vurgu": ["taht", "bicak"], "isaret": "s-sim"},
            {"s": "Akılda kalsın: Simgeyi görünce, bu neyi anlatıyor diye sor.", "kapa": ["s-sim"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Eğilmeyen adaleti hangi eşya anlatıyor? Dokun.", "hedef": "taht", "dokun": ["taht", "bicak", "aydoldu"], "gizle": ["s-adl"], "es": {"huk": "taht"}},
         "sor": {"soru": "Bıçak, hükümdarın hangi özelliğini anlatıyor?", "secenekler": ["Herkesi korkutmasını", "Kararı geciktirmemesini"], "dogru": 1, "ipucu": "Hak arayan kişiden söz eden cümleyi hatırla."}},
        {"baslik": "Sağda ve solda", "sahne": IKI, "adimlar": [
            {"s": "Hükümdarın sağında şeker, solunda acı bir ilaç duruyor.", "vurgu": ["seker", "ilac"], "isaret": "seker"},
            {"s": "Haksızlığa uğrayan biri gelince hükümdar ona güler yüz ve adalet gösterir. Şeker bunu anlatır.", "ac": ["hakli", "s-gul"], "vurgu": ["seker"], "isaret": "seker"},
            {"s": "Zorbalar ise adaletli kararı duyunca yüzlerini buruşturur. Sanki acı ilaç içmiş gibi olurlar.", "kapa": ["s-gul"], "ac": ["zorba", "s-buru"], "vurgu": ["ilac"], "isaret": "ilac"},
            {"s": "Hükümdar, karar verirken gelenin kim olduğuna bakmaz. Oğlu da yabancı da birdir.", "kapa": ["s-buru"], "ac": ["s-bir"], "vurgu": ["huk"], "isaret": "huk"},
            {"s": "Akılda kalsın: Aynı adalet, birine tatlı, öbürüne acı gelir.", "kapa": ["s-bir", "hakli", "zorba"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 1, "soru": "Güler yüzü anlatan hangisi? Dokun.", "hedef": "seker", "dokun": ["seker", "ilac", "huk"], "gizle": ["hakli", "s-gul"]},
         "sor": {"soru": "Hükümdarın kararı kime acı ilaç gibi gelir?", "secenekler": ["Zorbalık yapana", "Hakkını arayana"], "dogru": 0, "ipucu": "Yüzünü buruşturanlardan söz eden cümleyi hatırla."}},
        {"baslik": "Hükümdarın adı", "sahne": GUN, "adimlar": [
            {"s": "Aydoldu merak ediyor: Adınız neden Gündoğdu? Çünkü bir bilge, hükümdarın karakterini güneşe benzetmiş.", "vurgu": ["gunes"], "isaret": "gunes"},
            {"s": "Güneş küçülmez, parlaklığı hep aynıdır. Hükümdarın adaleti de değişmez.", "ac": ["l-ayni"], "isaret": "l-ayni"},
            {"s": "Güneş, kirli temiz demeden her yeri aydınlatır. Hükümdarın adaletinden de herkes yararlanır.", "ac": ["isik", "l-es"], "vurgu": ["ev", "ev2"], "isaret": "l-es"},
            {"s": "Güneşin sıcaklığı çiçekler açtırır. Adalet de ulaştığı ülkede düzen sağlar.", "kapa": ["isik"], "ac": ["cicek", "l-duz"], "vurgu": ["cicek"], "isaret": "l-duz"},
            {"s": "Akılda kalsın: Benzetmede iki şeyin ortak özelliğini ararız.", "kapa": ["l-ayni", "l-es", "l-duz"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 1, "soru": "Hükümdarın karakteri neye benzetilmiş? Dokun.", "hedef": "gunes", "dokun": ["gunes", "ev", "agac"], "gizle": ["l-ayni"]},
         "sor": {"soru": "Çiçeklerin açması, ülkede neyin olmasına benziyor?", "secenekler": ["Savaşın", "Düzenin"], "dogru": 1, "ipucu": "Güneşin sıcaklığından söz eden cümleyi hatırla."}},
        {"baslik": "İki yol", "sahne": YOL, "adimlar": [
            {"s": "Hükümdara göre iyilik, yokuş tırmanmak gibidir. Zordur ama insanı yükseltir.", "ac": ["yolcu", "l-yok"], "yol": {"n": "yolcu", "p": ["y-cik"]}, "vurgu": ["yokus"], "isaret": "l-yok"},
            {"s": "Kötülük ise iniş gibidir. Kolayca yapılır ama değersizdir.", "ac": ["l-in"], "vurgu": ["inis"], "isaret": "l-in"},
            {"s": "Yanındaki arkadaş da önemlidir. İyi arkadaş, iyiliğin yolunu gösteren bir meşale gibidir.", "ac": ["mesale"], "vurgu": ["mesale"], "isaret": "mesale"},
            {"s": "Peki doğru insan kimdir? Düşündüğü ile söylediği bir olan kişidir.", "kapa": ["yolcu", "mesale", "l-yok", "l-in", "yokus", "inis"], "ac": ["dogru"], "vurgu": ["dogru"], "isaret": "dogru"},
            {"s": "Onun içi de dışı gibidir. Akılda kalsın: Zor olan yol seni yükseltir.", "kapa": ["dogru"], "ac": ["yokus", "inis", "yolcu"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 1, "soru": "İyilik hangi yola benziyor? Dokun.", "hedef": "yokus", "dokun": ["yokus", "inis"], "gizle": ["l-yok", "l-in", "yolcu"]},
         "sor": {"soru": "Hangisi doğru insandır?", "secenekler": ["İçinden geçeni saklayıp başka söyleyen", "İçinden geçeni olduğu gibi söyleyen"], "dogru": 1, "ipucu": "İki balonda ne vardı, hatırla."}},
    ],
    "kartlar": {
        "Üç Ayaklı Taht": {"bolum": 0, "kadar": 2, "vurgu": ["taht"], "klip": [1, 2]},
        "Elindeki Bıçak": {"bolum": 0, "kadar": 4, "vurgu": ["bicak"], "klip": [3, 4]},
        "Şeker ve Acı İlaç": {"bolum": 1, "kadar": 1, "vurgu": ["seker", "ilac"], "klip": [0, 2]},
        "Güneşe Benzeyen Karakter": {"bolum": 2, "kadar": 4, "vurgu": ["gunes"], "klip": [0, 3]},
        "Yokuş ve İniş": {"bolum": 3, "kadar": 2, "vurgu": ["yokus"], "klip": [0, 1]},
        "Arkadaş ve Meşale": {"bolum": 3, "kadar": 3, "vurgu": ["mesale"], "klip": [1, 2]},
        "Doğru İnsan Kimdir?": {"bolum": 3, "kadar": 4, "vurgu": ["dogru"], "klip": [3, 4]},
    },
}
