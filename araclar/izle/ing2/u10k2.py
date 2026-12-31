# İngilizce MEB 2. dönem u10k2 — Gezegenleri karşılaştırma (s. 174, 175, 182, 186, 187) · İzle verisi.
# Boyut ve uzaklıklar gerçek ölçekte değil (anlatımda söyleniyor). s. 174 tablosundaki sıcaklık ve uzaklık sayıları kullanılmadı.
# "Mercury is smaller / closer … than Earth", "Neptune is farther … than Earth", "Mercury is the smallest planet" cümleleri bizim; bilgi kitaptan (s. 174–175).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_uzay.py")).items() if not k.startswith("__")})
UZ = "<rect width='400' height='300' fill='#1d2750'/>" + yildizlar((20, 50), (62, 92), (118, 40), (180, 96), (236, 44), (300, 92), (352, 46), (386, 110), (14, 150), (384, 190), (28, 286), (210, 290), (330, 288), (150, 284))
def gz(id_, ic, x, y, ad, ey, boy=16): return g(id_, koy(ic, x, y), gizli=False, tik=True) + g("e-" + id_, T(x, ey, ad, boy, SARI), gizli=False)

BOY = sahne("Büyük ve küçük gezegenler", UZ + gz("jup", jupiter(66), 106, 178, "Jupiter", 268) + gz("dun", dunya(27), 246, 178, "Earth", 268) + gz("mer", merkur(12), 346, 178, "Mercury", 218)
    + serit("t-1", 62, "Jupiter is bigger than Earth.", 19, w=310) + serit("t-2", 62, "big  →  bigger than", 21, w=250) + serit("t-3", 62, "Mercury is smaller than Earth.", 19, w=310) + serit("t-4", 62, "small  →  smaller than", 21, w=270) + bant("BÜYÜK MÜ, KÜÇÜK MÜ?"), yer=300)
ISI = sahne("Sıcak ve soğuk gezegenler", UZ + gz("ven", venus(36), 66, 176, "Venus", 268) + gz("dun", dunya(36), 192, 176, "Earth", 268) + gz("nep", neptun(36), 318, 176, "Neptune", 268)
    + g("o-1", koy(olcer(.95, "#e0565b"), 122, 218, 1.1), gizli=False) + g("o-2", koy(olcer(.5, "#e8973a"), 248, 218, 1.1), gizli=False) + g("o-3", koy(olcer(.08, "#4f9dff"), 374, 218, 1.1), gizli=False)
    + serit("t-1", 62, "Venus is hotter than Earth.", 19, w=300) + serit("t-2", 62, "hot  →  hotter than", 21, w=250) + serit("t-3", 62, "Neptune is colder than Earth.", 19, w=310) + serit("t-4", 62, "cold  →  colder than", 21, w=260) + bant("SICAK MI, SOĞUK MU?"), yer=300)
YAK = sahne("Güneş'e yakın ve uzak gezegenler", UZ + "".join(f"<path d='M{x - 22},96 Q{x + 18},164 {x - 22},232' stroke='#7f8cc0' stroke-width='2' stroke-dasharray='5 5' fill='none'/>" for x in (118, 204, 346))
    + g("gun", "<circle cx='-14' cy='176' r='74' fill='#ffd166' stroke='#e0a52a' stroke-width='3'/>" + T(29, 181, "Sun", 16, KOYU), gizli=False) + gz("mer", merkur(12), 116, 176, "Mercury", 252) + gz("dun", dunya(20), 202, 176, "Earth", 252) + gz("nep", neptun(24), 342, 176, "Neptune", 252)
    + g("y-1", ok(66, 206, 108, 206)) + g("y-2", ok(66, 222, 330, 222, "#8fd0ff"))
    + serit("t-1", 62, "Mercury is closer to the Sun than Earth.", 17, w=364) + serit("t-2", 62, "close to  →  closer to", 21, w=280) + serit("t-3", 62, "Neptune is farther from the Sun than Earth.", 16.5, w=376) + serit("t-4", 62, "far from  →  farther from", 21, w=300) + bant("YAKIN MI, UZAK MI?"), yer=300)
HEP = sahne("Sekiz gezegen", UZ + "".join(g(i, koy(c, x, 178), gizli=False, tik=True) for i, c, x in (("mer", merkur(8), 20), ("ven", venus(14), 50), ("dun", dunya(15), 86), ("mar", mars(11), 118), ("jup", jupiter(42), 177), ("sat", saturn(25), 268), ("ura", uranus(18), 334), ("nep", neptun(17), 376)))
    + g("e-jup", T(177, 244, "Jupiter", 16, SARI)) + g("e-mer", T(34, 212, "Mercury", 15, SARI)) + g("e-sat", T(268, 232, "Saturn", 16, SARI))
    + g("tac", koy("<path d='M-16,0 L-19,-16 L-8,-7 L0,-20 L8,-7 L19,-16 L16,0 Z' fill='#ffd166' stroke='#1b2340' stroke-width='2'/>", 177, 134))
    + serit("t-1", 62, "Jupiter is the largest planet.", 19, w=310) + serit("t-2", 62, "large → larger → the largest", 20, w=320) + serit("t-3", 62, "Mercury is the smallest planet.", 19, w=320) + serit("t-4", 62, "Saturn has more rings than the other planets.", 16, w=376) + bant("HEPSİNİN İÇİNDE"), yer=300)

IZLE = {
    "baslik": "Gezegenler yarışıyor",
    "hap": [{"i": 2, "c": "{{closer to}} daha yakın · {{farther from}} {daha uzak|daha büyük}."}, {"i": 3, "c": "{{more … than}}: {daha çok|en çok}."}],
    "bolumler": [
        {"baslik": "Büyük mü, küçük mü?", "sahne": BOY, "adimlar": [
            {"s": "Üç gezegen yan yana geldi. Resim gerçek ölçüde değil ama sıralama doğru.", "vurgu": ["jup", "dun", "mer"], "isaret": "dun"},
            {"s": "{{Jupiter is bigger than Earth.}} Jüpiter Dünya'dan daha büyük.", "ac": ["t-1"], "vurgu": ["jup"], "isaret": "jup"},
            {"s": "{{big}}, büyük. {{bigger than}}, bir şeyden daha büyük.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "{{Mercury is smaller than Earth.}} Merkür Dünya'dan daha küçük.", "kapa": ["t-2"], "ac": ["t-3"], "vurgu": ["mer"], "isaret": "mer"},
            {"s": "{{small}}, küçük. {{smaller than}}, bir şeyden daha küçük.", "kapa": ["t-3"], "ac": ["t-4"], "isaret": "t-4"},
            {"s": "Akılda kalsın: Önce hangi iki şeyin karşılaştırıldığına bak.", "kapa": ["t-4"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Dünya'dan daha küçük olan hangisi? Dokun.", "hedef": "mer", "dokun": ["jup", "dun", "mer"], "gizle": ["t-2"]},
         "sor": {"soru": "“Karpuz elmadan daha büyük” diyeceksin. {{A watermelon is ____ an apple.}} Hangisi gelir?", "secenekler": ["{{bigger than}}", "{{big than}}"], "dogru": 0, "ipucu": "Sıfat olduğu gibi mi kalıyor, değişiyor mu?"}},
        {"baslik": "Sıcak mı, soğuk mu?", "sahne": ISI, "adimlar": [
            {"s": "Şimdi sıcaklığa bakalım. Termometreleri görüyor musun?", "vurgu": ["o-1", "o-2", "o-3"], "isaret": "o-2"},
            {"s": "{{Venus is hotter than Earth.}} Venüs Dünya'dan daha sıcak.", "ac": ["t-1"], "vurgu": ["ven", "o-1"], "isaret": "ven"},
            {"s": "{{hot}} yazarken dikkat! Son harfi ikiye çıkıyor: {{hotter}}.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "{{Neptune is colder than Earth.}} Neptün Dünya'dan daha soğuk.", "kapa": ["t-2"], "ac": ["t-3"], "vurgu": ["nep", "o-3"], "isaret": "nep"},
            {"s": "{{cold}} kelimesinde harf ikiye çıkmıyor: {{colder}}.", "kapa": ["t-3"], "ac": ["t-4"], "isaret": "t-4"},
            {"s": "Akılda kalsın: Harflere dikkat et, bazen ikiye çıkar.", "kapa": ["t-4"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Dünya'dan daha soğuk olan hangisi? Dokun.", "hedef": "nep", "dokun": ["ven", "dun", "nep"], "gizle": ["t-2"]},
         "sor": {"soru": "{{In Türkiye, winter is ____ summer.}} Hangisi gelir?", "secenekler": ["{{hotter than}}", "{{colder than}}"], "dogru": 1, "ipucu": "{{winter}} kış, {{summer}} yaz. Montunu ne zaman giyersin?"}},
        {"baslik": "Yakın mı, uzak mı?", "sahne": YAK, "adimlar": [
            {"s": "Güneş solda duruyor. Gezegenler onun çevresinde dönüyor.", "vurgu": ["gun"], "isaret": "gun"},
            {"s": "{{Mercury is closer to the Sun than Earth.}} Merkür Güneş'e Dünya'dan daha yakın.", "ac": ["y-1", "t-1"], "vurgu": ["mer"], "isaret": "mer"},
            {"s": "{{close to}}, yakın. {{closer to}}, daha yakın.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "{{Neptune is farther from the Sun than Earth.}} Neptün Güneş'ten Dünya'ya göre daha uzak.", "kapa": ["t-2"], "ac": ["y-2", "t-3"], "vurgu": ["nep"], "isaret": "nep"},
            {"s": "{{far from}}, uzak. {{farther from}}, daha uzak.", "kapa": ["t-3"], "ac": ["t-4"], "isaret": "t-4"},
            {"s": "Akılda kalsın: Küçük kelimeleri de unutma, onlar kalıbın parçası.", "kapa": ["t-4", "y-1", "y-2"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Güneş'ten en uzakta duran hangisi? Dokun.", "hedef": "nep", "dokun": ["mer", "dun", "nep"], "gizle": ["t-2"]},
         "sor": {"soru": "Teyzen size 2 kilometre, deden 10 kilometre uzakta. {{My aunt's house is ____ us than my grandpa's house.}} Hangisi gelir?", "secenekler": ["{{closer to}}", "{{farther from}}"], "dogru": 0, "ipucu": "Cümle kimin eviyle başlıyor? Onun yolu uzun mu, kısa mı?"}},
        {"baslik": "Hepsinin içinde", "sahne": HEP, "adimlar": [
            {"s": "Bu kez sekiz gezegenin hepsi burada. Artık ikisini değil, hepsini karşılaştırıyoruz.", "isaret": "dun"},
            {"s": "{{Jupiter is the largest planet.}} Jüpiter en büyük gezegen.", "ac": ["e-jup", "tac", "t-1"], "vurgu": ["jup"], "isaret": "jup"},
            {"s": "{{large}}, büyük. {{larger}}, daha büyük. {{the largest}}, en büyük.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "{{Mercury is the smallest planet.}} Merkür en küçük gezegen.", "kapa": ["t-2"], "ac": ["e-mer", "t-3"], "vurgu": ["mer"], "isaret": "mer"},
            {"s": "{{Saturn has more rings than the other planets.}} Satürn'ün halkaları ötekilerden daha çok.", "kapa": ["t-3"], "ac": ["e-sat", "t-4"], "vurgu": ["sat"], "isaret": "sat"},
            {"s": "Akılda kalsın: Önce say. İki şey mi var, koca bir grup mu?", "kapa": ["t-4", "tac"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Çevresinde kocaman halkalar olan hangisi? Dokun.", "hedef": "sat", "dokun": ["jup", "sat", "nep"], "gizle": ["t-3"]},
         "sor": {"soru": "Sınıfta otuz öğrenci var. Ali hepsinden uzun. {{Ali is ____ student in our class.}} Hangisi gelir?", "secenekler": ["{{taller than}}", "{{the tallest}}"], "dogru": 1, "ipucu": "Ali bir kişiyle mi, bütün sınıfla mı karşılaştırılıyor?"}},
    ],
    "kartlar": {
        "bigger than": {"bolum": 0, "kadar": 1, "vurgu": ["jup"], "klip": [1, 3]},
        "smaller than": {"bolum": 0, "kadar": 3, "vurgu": ["mer"], "klip": [3, 5]},
        "hotter than, colder than": {"bolum": 1, "kadar": 1, "vurgu": ["ven", "nep"], "klip": [1, 5]},
        "closer to": {"bolum": 2, "kadar": 1, "vurgu": ["mer"], "klip": [1, 3]},
        "farther from": {"bolum": 2, "kadar": 3, "vurgu": ["nep"], "klip": [3, 5]},
        "more … than": {"bolum": 3, "kadar": 4, "vurgu": ["sat"], "klip": [4, 5]},
        "the largest, the smallest": {"bolum": 3, "kadar": 3, "vurgu": ["jup", "mer"], "klip": [1, 4]},
    },
}
