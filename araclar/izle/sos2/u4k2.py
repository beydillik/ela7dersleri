# Sosyal 2. dönem u4k2 — Demokratik, Laik, Sosyal ve Hukuk Devleti · İzle verisi (kitap s. 17–22)
# Kaynak: s. 17 (demokrasi, seçimle gelenler, belirli süre, denetim), s. 18 (çoğulculuk), s. 19 (laiklik; Anayasa madde 24), s. 20 (sosyal devlet: eğitim, evde sağlık,
#   burs/aylık/işsizlik sigortası, vergi ve gelir dağılımı, afet), s. 21 (hukuk devleti; Antalya'daki trafik polisi haberi), s. 22 (yan yana cami, kilise, sinagog: Hatay örneği).
# Kitap dışı basitleştirme: "refah = rahat ve güvenli yaşam" açıklaması; meydan, sokak ve binalar temsilî. Bayrak, arma, parti adı yok; figürler yüzsüz.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yonetim.py")).items() if not k.startswith("__")})

def makam(id_, x, ad, renk): return g(id_, f"<rect x='{x - 44}' y='40' width='88' height='68' rx='10' fill='{KOYU}' fill-opacity='.9' stroke='{renk}' stroke-width='1.5'/>" + kisi(x, 86, renk, .9) + "".join(T(x, 101, ad, 10.5) for _ in (0,)))
DEM = sahne("Seçim sandığı ve halk", "<g id='halk'>" + halk(92, 262, 6, 1.05, 27) + "</g>"
    + g("sandik", koy(sandik(), 226, 262, 1.25), gizli=False, alan=(180, 186, 92, 80)) + "<path id='y-oy' d='M118,214 Q170,140 226,192' fill='none' stroke='none'/>" + nesne("zarf", 118, 214, koy(zarf(), 0, 0, 1.25))
    + g("takvim", koy(takvim(), 330, 262, 1.35), alan=(294, 196, 72, 70))
    + makam("m-cb", 52, "Cumhurbaşkanı", "#e08a3a") + makam("m-mv", 150, "Milletvekili", "#5aa9ff") + makam("m-bb", 248, "Belediye başk.", "#57d68d") + makam("m-mu", 346, "Muhtar", "#c79bff")
    + g("balonlar", "".join(koy(balon(c, f"<path d='M-14,-25 H14 M-14,-18 H6' stroke='#1b2340' stroke-width='2.5' stroke-linecap='round'/>", i % 2 == 1), x, y, 1.1) for i, (x, y, c) in enumerate(((46, 196, "#5aa9ff"), (112, 168, "#57d68d"), (176, 150, "#ffb45a")))))
    + g("denetim", "<circle cx='300' cy='110' r='30' fill='#cfe6ff' fill-opacity='.35' stroke='#ffd166' stroke-width='6'/><path d='M322,132 L344,156' stroke='#ffd166' stroke-width='10' stroke-linecap='round'/>" + koy(kagit(), 300, 110, 1.3))
    + bant("DEMOKRATİK DEVLET"))

# Üç yapı, devlet binasının çevresindeki çemberde: uzaklıklar gerçekten eşit (yarıçap 131).
_yapi = lambda id_, x, y, ic: g(id_, koy(ic, x, y, .92), gizli=False, alan=(x - 42, y - 78, 84, 80))
LAIK = sahne("Aynı meydanda cami, kilise ve sinagog",
    "<g id='iki'>" + f"<rect x='34' y='82' width='150' height='112' rx='14' fill='#3e4c85' stroke='#c79bff' stroke-width='2'/><rect x='216' y='82' width='150' height='112' rx='14' fill='#3e4c85' stroke='#5aa9ff' stroke-width='2'/>"
    + koy(cami(), 60, 166, .5) + koy(kilise(), 109, 166, .5) + koy(sinagog(), 156, 166, .5) + koy(konak(), 291, 166, 1.05) + T(109, 186, "din işleri", 14) + T(291, 186, "devlet işleri", 14)
    + "<path d='M200,70 V206' stroke='#ffd166' stroke-width='4' stroke-dasharray='9 6' stroke-linecap='round'/></g>"
    + kutu("akil", 236, 210, 150, ["akıl · bilim · hukuk"], renk="#9fd8ff", boy=12)
    + "<g id='meydan' class='iz-gizli'><rect width='400' height='300' fill='#3a5b8c'/><rect y='104' width='400' height='196' fill='#4f8a5c'/><circle cx='200' cy='262' r='131' fill='#d8c99c' stroke='#8a7a55' stroke-width='3'/>"
    + _yapi("kilise", 200, 131, kilise()) + _yapi("cami", 74, 215, cami()) + _yapi("sinagog", 326, 215, sinagog()) + "</g>"
    + g("cizgi", "".join(f"<path d='M200,262 L{x},{y}' stroke='#1d6fa3' stroke-width='4' stroke-dasharray='8 6' stroke-linecap='round'/><circle cx='{x}' cy='{y}' r='5' fill='#1d6fa3'/>" for x, y in ((78, 215), (200, 131), (322, 215))))
    + g("devlet", koy(konak(), 200, 286, .85), alan=(156, 226, 88, 66))
    + g("insan", kisi(118, 276, "#4f7cff", .9) + kisi(140, 200, "#c86bd6", .9) + kisi(262, 200, "#2f9e6e", .9) + kisi(284, 276, "#e08a3a", .9))
    + g("kalkan", "<g transform='translate(196 10) scale(.75)'><path d='M200,58 L236,70 V98 Q234,124 200,138 Q166,124 164,98 V70 Z' fill='#2f9e6e' stroke='#fff' stroke-width='3'/>" + "<path d='M184,98 l11,12 l22,-26' stroke='#fff' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>")
    + bant("LAİK DEVLET"))

_kart = lambda id_, x, ic, renk: g(id_, f"<rect x='{x - 56}' y='70' width='112' height='140' rx='14' fill='#3e4c85' stroke='{renk}' stroke-width='2'/>" + koy(ic, x, 176, 2), gizli=False, tik=True)
SOS = sahne("Devlet desteğinin olduğu bir sokak", "<rect y='232' width='400' height='68' fill='#5c677d'/><path d='M0,268 H400' stroke='#fff' stroke-width='3' stroke-dasharray='16 12'/>"
    + g("okul", koy(okul(), 74, 232, 1.35), gizli=False, alan=(12, 146, 124, 86)) + g("konutlar", koy(konut(), 176, 232, 1.2) + koy(konut(), 226, 232, 1), gizli=False, alan=(150, 146, 100, 86))
    + "<g id='yasliev'>" + koy(ev(), 338, 232, 1.9) + "</g>" + g("hasta", koy(yasli(), 296, 236, .95), gizli=False)
    + g("kitaplar", koy(kitap(), 38, 128, .9) + koy(kitap("#5aa9ff"), 74, 122, .9) + koy(kitap("#57d68d"), 110, 128, .9))
    + "<path id='y-arac' d='M-50,284 L262,284' fill='none' stroke='none'/>" + nesne("arac", -50, 284, "<rect x='-42' y='-46' width='84' height='50' fill='#fff' fill-opacity='0'/>" + koy(saglikaraba(), 0, 0, 1.15))
    + "<g id='afet' class='iz-gizli'><rect width='400' height='300' fill='#5d6f95'/><rect y='226' width='400' height='74' fill='#7a6a50'/>"
    + "<path d='M22,226 L40,196 L58,206 L76,182 L98,204 L118,194 L132,226 Z' fill='#9aa4b8' stroke='#1b2340'/><path d='M50,214 L82,204 M70,220 L106,210' stroke='#5c677d' stroke-width='4'/>"
    + "<path d='M156,240 L190,192 L224,240 Z' fill='#fff' stroke='#1b2340'/><path d='M182,240 L190,210 L198,240 Z' fill='#5aa9ff'/>" + halk(190, 268, 4, .8, 24)
    + g("yenievler", koy(konut(), 292, 226, 1.15) + koy(konut(), 348, 226, 1.15) + tikli(320, 118, 14), gizli=False) + "</g>"
    + "<g id='vergi' class='iz-gizli'><rect width='400' height='300' fill='#24305a'/><path d='M200,96 V214 M150,216 H250 M96,110 H304' stroke='#ffd166' stroke-width='7' stroke-linecap='round'/><circle cx='200' cy='94' r='9' fill='#ffd166'/>"
    + "".join(f"<path d='M{x},110 L{x - 34},168 H{x + 34} Z' fill='none' stroke='#ffd166' stroke-width='3'/><path d='M{x - 38},168 a38,18 0 0 0 76,0 Z' fill='#ffd166'/>" + "".join(f"<ellipse cx='{x - 14 + 14 * i}' cy='{162 - 7 * (i % 2)}' rx='10' ry='5' fill='#e9c23b' stroke='#7e5a10'/>" for i in range(3)) for x in (96, 304))
    + halk(96, 262, 2, 1, 28) + halk(304, 262, 2, 1, 28) + "</g>"
    + "<g id='kisiler' class='iz-gizli'><rect width='400' height='300' fill='#24305a'/>" + _kart("k-ogr", 70, cocuk(), "#5aa9ff") + _kart("k-yasli", 200, yasli(), "#c79bff") + _kart("k-is", 330, isarayan(), "#57d68d")
    + "<g id='l-ne'>" + T(70, 200, "burs", 15, SARI) + T(200, 200, "aylık", 15, SARI) + T(330, 200, "işsizlik sigortası", 11.5, SARI) + "</g></g>"
    + bant("SOSYAL DEVLET"))

HUK = sahne("Herkes için aynı kanun", "<g id='sokak'><rect y='196' width='400' height='34' fill='#b9c0cf'/><path d='M0,230 H400' stroke='#8a93a8' stroke-width='4'/><rect y='232' width='400' height='68' fill='#5c677d'/><path d='M0,266 H400' stroke='#fff' stroke-width='3' stroke-dasharray='16 12'/>"
    + koy(konut(), 40, 196, 1.3) + koy(konut(), 96, 196, 1.1) + koy(ev(), 350, 196, 1.6) + "</g>"
    + g("oburaraba", koy(araba("#e08a3a"), 74, 262, .8), gizli=False, alan=(42, 232, 64, 32)) + g("yaya", kisi(318, 226, "#c86bd6", 1), gizli=False, alan=(300, 180, 36, 50))
    + "<path id='y-polis' d='M-50,298 L110,298 Q180,292 212,224' fill='none' stroke='none'/>" + nesne("polis", -50, 298, "<rect x='-42' y='-46' width='84' height='50' fill='#fff' fill-opacity='0'/>" + koy(polisaraba(), 0, 0, 1.15))
    + g("ceza", "<rect x='176' y='78' width='74' height='88' rx='6' fill='#fff' stroke='#e0565b' stroke-width='3'/><path d='M188,112 H238 M188,126 H238 M188,140 H222' stroke='#7d8bb8' stroke-width='3'/>" + T(213, 99, "CEZA", 15, "#c0392b"))
    + "<g id='mahkeme' class='iz-gizli'><rect width='400' height='300' fill='#24305a'/><rect y='232' width='400' height='68' fill='#33513f'/>" + koy(adliye(), 250, 240, 1.9) + "</g>"
    + "<path id='y-vat' d='M40,262 L142,262' fill='none' stroke='none'/>" + nesne("vatandas", 40, 262, kisi(0, 0, "#c86bd6", 1.3) + koy(kagit(), 18, -22, .8))
    + "<g id='tartan' class='iz-gizli'><rect width='400' height='300' fill='#24305a'/>" + koy(terazi("#ffd166"), 200, 122, 3.2) + koy(hakim(), 66, 262, 1.5) + koy(cekic(), 326, 214, 1.5) + "</g>"
    + bant("HUKUK DEVLETİ"))

IZLE = {
    "baslik": "Devletimizin dört niteliği",
    "hap": [{"i": 1, "c": "Farklı görüşlere ve partilere yer verilmesine {çoğulculuk|laiklik} denir."},
            {"i": 2, "c": "Laik devlet bütün dinlere {eşit|farklı} mesafededir."}],
    "bolumler": [
        {"baslik": "Demokratik devlet", "sahne": DEM, "adimlar": [
            {"s": "Demokraside egemenlik halkındır. Halk, yöneticilerini özgürce yapılan seçimlerle belirler.", "vurgu": ["halk"], "isaret": "halk"},
            {"s": "Seçmen oyunu verir. Zarf sandığa gider.", "ac": ["zarf"], "yol": {"n": "zarf", "p": ["y-oy"]}, "isaret": "sandik"},
            {"s": "Cumhurbaşkanı, milletvekilleri, belediye başkanları ve muhtarlar böyle göreve gelir.", "kapa": ["zarf"], "ac": ["m-cb", "m-mv", "m-bb", "m-mu"], "isaret": "m-mv"},
            {"s": "Seçilen kişiler bu yetkiyi belirli bir süre kullanır. Süre bitince yeniden seçim yapılır.", "kapa": ["m-cb", "m-mv", "m-bb", "m-mu"], "ac": ["takvim"], "vurgu": ["takvim"], "isaret": "takvim"},
            {"s": "Farklı görüşler ve farklı partiler de vardır. Buna çoğulculuk denir.", "ac": ["balonlar"], "vurgu": ["balonlar"], "isaret": "balonlar"},
            {"s": "Halk, alınan kararları denetleme hakkına da sahiptir.", "kapa": ["takvim"], "ac": ["denetim"], "vurgu": ["denetim"], "isaret": "denetim"},
            {"s": "Akılda kalsın: Demokratik devlette yönetme yetkisi halktan gelir.", "kapa": ["denetim", "balonlar"], "vurgu": ["halk"], "isaret": "halk"}],
         "ozet": [0, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Halk kararını nerede bildirir? Dokun.", "hedef": "sandik", "dokun": ["sandik", "takvim"]},
         "sor": {"soru": "Seçilen yöneticinin görev süresi doldu. Ne olur?", "secenekler": ["Ömür boyu görevde kalır", "Yeniden seçim yapılır"], "dogru": 1, "ipucu": "Belirli süreden söz eden cümleleri hatırla."}},
        {"baslik": "Laik devlet", "sahne": LAIK, "adimlar": [
            {"s": "Laiklik, din ve devlet işlerinin birbirinden ayrılmasıdır.", "vurgu": ["iki"], "isaret": "iki"},
            {"s": "Yasalar, eğitim ve yönetim; akıl, bilim ve hukuk kurallarına göre düzenlenir.", "ac": ["akil"], "vurgu": ["akil"], "isaret": "akil"},
            {"s": "Şimdi bir meydana bakalım. Cami, kilise ve sinagog aynı yerde duruyor.", "kapa": ["iki", "akil"], "ac": ["meydan"], "isaret": "t-bas"},
            {"s": "Devlet hepsine eşit mesafededir. Hiçbirine ayrıcalık tanımaz.", "ac": ["cizgi", "devlet"], "vurgu": ["cizgi"], "isaret": "devlet"},
            {"s": "İnsanlar istedikleri dine inanır, ibadetlerini özgürce yapar.", "ac": ["insan"], "vurgu": ["insan"], "isaret": "insan"},
            {"s": "Kimse ibadete ya da inancını açıklamaya zorlanamaz. Bunu anayasamız güvence altına alır.", "ac": ["kalkan"], "vurgu": ["kalkan"], "isaret": "kalkan"},
            {"s": "Akılda kalsın: Laik devlet, inancı ne olursa olsun herkese eşit davranır.", "kapa": ["kalkan"], "vurgu": ["insan"], "isaret": "devlet"}],
         "ozet": [0, 1, 3, 6],
         "ara": {"sonra": 3, "soru": "Üç ibadet yerine eşit uzaklıkta duran yapı hangisi? Dokun.", "hedef": "devlet", "dokun": ["devlet", "cami", "kilise", "sinagog"], "gizle": ["cizgi"]},
         "sor": {"soru": "Laik devlette okullardaki eğitim neye göre düzenlenir?", "secenekler": ["Akla ve bilime göre", "Bir dinin kurallarına göre"], "dogru": 0, "ipucu": "Yasalardan ve eğitimden söz eden cümleyi hatırla."}},
        {"baslik": "Sosyal devlet", "sahne": SOS, "adimlar": [
            {"s": "Sosyal devlet, insanların refahını yükseltmek için çalışır. Refah, rahat ve güvenli yaşamaktır.", "isaret": "konutlar", "vurgu": ["konutlar"]},
            {"s": "Eğitimde ve sağlıkta herkese eşit fırsat sunar. Ders kitaplarını ücretsiz dağıtır.", "ac": ["kitaplar"], "vurgu": ["kitaplar"], "isaret": "okul"},
            {"s": "Hastaneye gidemeyen yaşlıların evine sağlık ekibi gönderir.", "ac": ["arac"], "yol": {"n": "arac", "p": ["y-arac"]}, "isaret": "hasta"},
            {"s": "Afetlerde yardıma koşar, yıkılan evlerin yerine yenilerini yapar.", "kapa": ["kitaplar", "arac"], "ac": ["afet"], "vurgu": ["yenievler"], "isaret": "yenievler"},
            {"s": "Vergi politikalarıyla gelirin daha adaletli dağılmasına çalışır.", "kapa": ["afet"], "ac": ["vergi"], "isaret": "vergi"},
            {"s": "Öğrenciye burs, yaşlıya aylık verir. İşsiz kalan kişi için de işsizlik sigortası vardır.", "kapa": ["vergi"], "ac": ["kisiler"], "vurgu": ["l-ne"], "isaret": "k-yasli"},
            {"s": "Akılda kalsın: Sosyal devlet, desteğe ihtiyacı olanı yalnız bırakmaz.", "isaret": "t-bas"}],
         "ozet": [0, 3, 5, 6],
         "ara": {"sonra": 2, "soru": "Hastaya evinde yardım getiren hangisi? Dokun.", "hedef": "arac", "dokun": ["arac", "okul", "konutlar"]},
         "sor": {"soru": "Burs bu kişilerden hangisine verilir? Dokun.", "hedef": "k-ogr", "ad": "Çantalı öğrenci", "ipucu": "Burstan ve aylıktan söz eden cümleyi hatırla."}},
        {"baslik": "Hukuk devleti", "sahne": HUK, "adimlar": [
            {"s": "Hukuk devletinde herkes kanun önünde eşittir.", "isaret": "t-bas"},
            {"s": "Antalya'da yaşanan bir olaya bakalım. Bir trafik polisi, görev aracını yaya kaldırımına park etti.", "ac": ["polis"], "yol": {"n": "polis", "p": ["y-polis"]}, "isaret": "polis"},
            {"s": "Bir vatandaş bunu paylaştı. Yetkililer inceledi ve ceza kesti.", "ac": ["ceza"], "vurgu": ["ceza"], "isaret": "ceza"},
            {"s": "Çünkü devlet görevlileri de kanunlara uymak zorundadır.", "vurgu": ["polis"], "isaret": "polis"},
            {"s": "Bir sorun yaşayan kişi mahkemeye gidip hakkını arayabilir.", "kapa": ["ceza", "polis", "sokak", "oburaraba", "yaya"], "ac": ["mahkeme", "vatandas"], "yol": {"n": "vatandas", "p": ["y-vat"]}, "isaret": "mahkeme"},
            {"s": "Mahkemeler bağımsızdır. Adalet ve hukuk kurallarına göre karar verir.", "kapa": ["vatandas"], "ac": ["tartan"], "isaret": "tartan"},
            {"s": "Akılda kalsın: Kanun, kişinin görevine bakılmadan herkese aynı uygulanır.", "isaret": "t-bas"}],
         "ozet": [0, 3, 5, 6],
         "ara": {"sonra": 1, "soru": "Kurala uymayan hangisi? Dokun.", "hedef": "polis", "dokun": ["polis", "oburaraba", "yaya"]},
         "sor": {"soru": "Bir yönetici hâkime \"Şöyle karar ver.\" dedi. Hâkim ne yapmalıdır?", "secenekler": ["Yöneticinin dediğini yapmalı", "Hukuk kurallarına göre karar vermeli"], "dogru": 1, "ipucu": "Mahkemelerin nasıl karar verdiğinden söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Demokratik Devlet": {"bolum": 0, "kadar": 1, "vurgu": ["sandik"], "klip": [0, 3]},
        "Çoğulculuk": {"bolum": 0, "kadar": 5, "vurgu": ["balonlar"], "klip": [4, 5]},
        "Laik Devlet": {"bolum": 1, "kadar": 4, "vurgu": ["devlet"], "klip": [2, 5]},
        "Sosyal Devlet": {"bolum": 2, "kadar": 6, "vurgu": ["kisiler"], "klip": [2, 6]},
        "Hukuk Devleti": {"bolum": 3, "kadar": 3, "vurgu": ["ceza"], "klip": [0, 4]},
        "Hak Arama": {"bolum": 3, "kadar": 5, "vurgu": ["mahkeme"], "klip": [4, 6]},
    },
}
