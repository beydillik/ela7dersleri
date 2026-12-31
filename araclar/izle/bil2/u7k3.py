# Teknoloji ve Tasarım 2. dönem u7k3 — Yenilenebilir Enerji Kaynakları · İzle verisi (31 Aralık 2026)
# Kaynak: MEB Öğretmen Kılavuzu 2021 s. 142–150. Sayılar (2017) alınmadı. Yer altı kesiti ve santraller temsilîdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_enerji.py")).items() if not k.startswith("__")})
akis = lambda d, renk="#d9f0ff", kal=5: f"<path class='iz-akis' d='{d}' stroke='{renk}' stroke-width='{kal}' fill='none' stroke-linecap='round'/>"
daire4 = lambda x, ic: f"<circle cx='{x}' cy='186' r='42' fill='#24305a' stroke='{SARI}' stroke-width='3'/>" + ic

GUN = sahne("Güneşin gücü", g("gunesb", koy(gunes(27), 66, 86), gizli=False)
    + g("dort", daire4(142, koy(kanatlar(30), 142, 182)) + daire4(238, koy(damla_("#5aa9ff"), 238, 192, 1.5)) + daire4(334, koy(isicizgi(), 334, 198, 1.3)))
    + "<g id='evler' class='iz-gizli'><rect y='24' width='400' height='276' fill='#7fb8e6'/><rect y='246' width='400' height='54' fill='#3f7a55'/>" + koy(gunes(24), 62, 78) + koy(agac(), 40, 262, 1.3)
    + f"<rect x='110' y='158' width='230' height='104' fill='#f4ecd4' stroke='{KOYU}' stroke-width='2'/><path d='M100,160 L128,108 H322 L350,160 Z' fill='#c0563a' stroke='{KOYU}' stroke-width='2'/><rect x='212' y='206' width='32' height='56' fill='#8a5a2e' stroke='{KOYU}'/>" + "".join(f"<rect x='{x}' y='186' width='38' height='34' fill='#5c6f94' stroke='{KOYU}' stroke-width='1.6'/>" for x in (136, 278)) + "</g>"
    + g("panel", koy(panel(), 172, 156, 1.35)) + g("panelis", koy(simsek(), 172, 74, 1.1) + "<path d='M172,158 V186' stroke='#ffd166' stroke-width='5' stroke-dasharray='3 6' class='iz-akis'/><rect x='137' y='187' width='36' height='32' fill='#ffe58a'/>")
    + g("kolek", koy(kolektor(), 284, 156, 1.35)) + g("sicak", koy(isicizgi(), 296, 82, 1)) + lbl("e-pan", 172, 58, ["panel"], 15, "#fff") + lbl("e-kol", 292, 58, ["kolektör"], 15, "#fff") + bant("BİTMEYEN KAYNAKLAR"), yer=246, gok="#7fb8e6")

RUZ = sahne("Döndür, elektrik üret", g("esen", "<path d='M10,84 H84 q16,0 12,-15 M22,112 H104 M8,140 H78' stroke='#fff' stroke-width='6' fill='none' stroke-linecap='round'/>")
    + g("direk", koy(direk(148), 176, 116, 1), gizli=False) + g("kanat", koy(kanatlar(68, False), 176, 116) + "<circle cx='176' cy='116' r='66' fill='#fff' fill-opacity='0'/>", gizli=False) + g("donen", koy(kanatlar(68), 176, 116))
    + g("ev", koy(evcik(76, False), 310, 262, 1), gizli=False) + g("evisik", koy(evcik(76, True), 310, 262, 1) + "<path class='iz-akis' d='M178,258 Q230,282 272,250' stroke='#ffd166' stroke-width='5' fill='none'/>")
    + "<g id='hid' class='iz-gizli'><rect y='24' width='400' height='276' fill='#7fb8e6'/><rect y='262' width='400' height='38' fill='#3f7a55'/><path d='M0,84 H130 V262 H0 Z' fill='#3f8fd6'/>" + dalga(0, 130, 86) + f"<path d='M130,70 H154 L184,262 H130 Z' fill='#aeb6c8' stroke='{KOYU}' stroke-width='2'/>" + "<path d='M154,96 Q226,100 234,178' stroke='#3f8fd6' stroke-width='22' fill='none'/>" + akis("M154,96 Q226,100 234,178") + koy("<circle r='42' fill='#24305a' stroke='#c9d3f2' stroke-width='3'/>" + cark(35), 246, 214) + koy(simsek(), 330, 190, 1.7) + "</g>"
    + "<g id='deniz' class='iz-gizli'><rect y='24' width='400' height='276' fill='#9fd3f0'/><path class='iz-yavas' d='M-10,150 q34,-34 68,0 t68,0 t68,0 t68,0 t68,0 t68,0 t68,0 V310 H-10 Z' fill='#2f7fb8'/>" + koy("<circle r='38' fill='#24305a' stroke='#c9d3f2' stroke-width='3'/>" + cark(31), 200, 220) + koy(simsek(), 292, 104, 1.6) + "</g>"
    + bant("DÖNDÜR, ELEKTRİK ÜRET"), yer=258, gok="#5b9bd5")

JEO = sahne("Yerin altındaki ısı", "<rect y='168' width='400' height='132' fill='#8a5a3c'/><path d='M0,200 Q100,190 200,202 T400,198 M0,232 Q100,224 200,234 T400,230' stroke='#6e4329' stroke-width='4' fill='none'/>"
    + g("sicak", "<path d='M30,276 Q40,240 120,244 Q220,236 300,246 Q352,252 340,284 Q200,300 60,292 Z' fill='#e0565b'/><path class='iz-yavas' d='M70,268 q14,-10 28,0 t28,0 t28,0 M190,274 q14,-10 28,0 t28,0' stroke='#ffd1a8' stroke-width='4.5' fill='none' stroke-linecap='round'/>", tik=True)
    + g("kuyu", "<path d='M104,262 V146' stroke='#c9d3f2' stroke-width='18'/><path d='M104,262 V146' stroke='#7a3b30' stroke-width='11'/>") + g("cikan", akis("M104,262 V146", "#ffb27a", 7))
    + g("santral", f"<rect x='72' y='92' width='116' height='76' rx='5' fill='#dfe6f5' stroke='{KOYU}' stroke-width='2'/><path d='M64,94 L130,62 L196,94 Z' fill='#5c6f94' stroke='{KOYU}' stroke-width='2'/>" + koy("<circle r='27' fill='#24305a' stroke='#8d99b8' stroke-width='3'/>" + cark(22), 130, 130), tik=True) + g("elk", koy(simsek(), 212, 76, 1.2))
    + g("sera", f"<path d='M236,168 V130 Q236,96 282,96 Q328,96 328,130 V168 Z' fill='#cfe6ff' fill-opacity='.75' stroke='#e8eefc' stroke-width='4'/><path d='M282,96 V168 M236,132 H328' stroke='#e8eefc' stroke-width='3'/>" + "".join(koy(yaprakl(), x, 152, .5) for x in (258, 282, 306)), tik=True)
    + g("gece", "<path d='M344,40 a20,20 0 1 0 14,32 a17,17 0 0 1 -14,-32 Z' fill='#ffe58a'/>" + yildizlar(((40, 56, 2), (250, 50, 1.8), (300, 66, 2), (380, 100, 1.6))))
    + bant("YERİN ALTINDAKİ ISI"), yer=168, gok="#34588f", cim="#8a5a3c")

BIY = sahne("Atık değil, enerji", g("atik", koy(musir(), 52, 226, 1.35) + koy(musir(), 92, 232, 1.15) + "<path d='M124,234 Q128,196 156,196 Q186,196 190,234 Z' fill='#7a5233' stroke='#1b2340' stroke-width='1.8'/>" + "<path d='M142,212 l12,6 M162,206 l10,8' stroke='#c9a26a' stroke-width='3'/>" + koy(copkutusu(True), 228, 236, 1.2))
    + g("ener", "".join(koy(simsek(), x, y, .85) for x, y in ((62, 128), (156, 172), (228, 142)))) + lbl("y-biy", 146, 92, ["biyokütle"], 20, SARI)
    + "<g id='tesis' class='iz-gizli'><rect y='24' width='400' height='276' fill='#34588f'/><rect y='240' width='400' height='60' fill='#3f7a55'/>" + koy(musir(), 44, 246, 1.2) + ok(74, 204, 110, 204, SARI, 6)
    + f"<path d='M122,250 V176 Q122,130 176,130 Q230,130 230,176 V250 Z' fill='#2f9e6e' stroke='{KOYU}' stroke-width='2.4'/><path d='M122,180 H230' stroke='#1f7550' stroke-width='4'/>" + koy(damla_("#ffd166"), 176, 220, 1.2) + "</g>"
    + g("isin", koy(alev(), 278, 96, 1.35)) + g("arac", koy(araba("#4f7cff"), 300, 252, 1.25)) + g("elk", koy(simsek(), 342, 92, 1.4)) + bant("ATIK DEĞİL, ENERJİ"), gok="#34588f")

IZLE = {
    "baslik": "Hangi enerji kaynakları bitmez?",
    "hap": [{"i": 2, "c": "Rüzgâr ve düşen su {türbini|pili} döndürür."}, {"i": 4, "c": "Biyokütle: bitki ve hayvan {atıklarından|oyuncaklarından} enerji."}],
    "bolumler": [
        {"baslik": "Bitmeyen kaynaklar", "sahne": GUN, "adimlar": [
            {"s": "Güneş her sabah yeniden doğar. Işığını kullanırız ama bitmez.", "vurgu": ["gunesb"], "isaret": "gunesb"},
            {"s": "Rüzgâr, su ve yer altındaki ısı da böyledir. Bunlara yenilenebilir kaynak denir.", "ac": ["dort"], "vurgu": ["dort"], "isaret": "dort"},
            {"s": "Çatıdaki güneş paneli, ışığı doğrudan elektriğe çevirir.", "ac": ["evler", "panel", "panelis", "e-pan"], "vurgu": ["panel"], "isaret": "panel"},
            {"s": "Yanındaki güneş kolektörüdür. O, suyu ısıtır.", "ac": ["kolek", "sicak", "e-kol"], "vurgu": ["kolek"], "isaret": "kolek"},
            {"s": "İkisi benzer görünür ama işleri farklıdır.", "vurgu": ["panel", "kolek"], "isaret": "panel"},
            {"s": "Akılda kalsın: Güneş, en büyük enerji kaynağımızdır.", "kapa": ["e-pan", "e-kol"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "Lambayı yakan hangisi? Dokun.", "hedef": "panel", "dokun": ["panel", "kolek"], "gizle": ["panelis", "sicak"], "yanlis": "Kolektör suyu ısıtır."},
         "sor": {"soru": "Duşta sıcak su istiyoruz. Çatıya hangisini koyarız?", "secenekler": ["Güneş paneli", "Güneş kolektörü"], "dogru": 1, "ipucu": "İkisinin işini anlatan cümleleri hatırla."}},
        {"baslik": "Döndür, elektrik üret", "sahne": RUZ, "adimlar": [
            {"s": "Rüzgâr eser ve türbinin kanatlarını döndürür.", "ac": ["esen", "donen"], "kapa": ["kanat"], "vurgu": ["esen"], "isaret": "kanat"},
            {"s": "Dönen kanatlar jeneratörü çalıştırır. Elektrik üretilir, evlere gider.", "ac": ["evisik"], "vurgu": ["evisik"], "isaret": "ev"},
            {"s": "Rüzgâr durunca kanatlar da durur. Elektrik üretilmez.", "kapa": ["esen", "donen", "evisik"], "ac": ["kanat"], "vurgu": ["kanat"], "isaret": "kanat"},
            {"s": "Barajda ise türbini, yüksekten akan su döndürür.", "ac": ["hid"], "vurgu": ["hid"], "isaret": "hid"},
            {"s": "Denizdeki dalgalar da türbin döndürebilir.", "ac": ["deniz"], "vurgu": ["deniz"], "isaret": "deniz"},
            {"s": "Akılda kalsın: Rüzgâr da su da hareketiyle elektrik üretir.", "kapa": ["deniz", "hid", "kanat"], "ac": ["esen", "donen", "evisik"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Rüzgâr durunca elektriksiz kalan yer neresi? Dokun.", "hedef": "ev", "dokun": ["kanat", "direk", "ev"]},
         "sor": {"soru": "Rüzgâr türbini ne zaman elektrik üretmez?", "secenekler": ["Hava durgunken", "Hava karanlıkken"], "dogru": 0, "ipucu": "Kanatların durduğu cümleyi hatırla."}},
        {"baslik": "Yerin altındaki ısı", "sahne": JEO, "adimlar": [
            {"s": "Yerin derinlerinde çok sıcak su ve buhar vardır.", "ac": ["sicak"], "vurgu": ["sicak"], "isaret": "sicak"},
            {"s": "Derin bir kuyu açılır. Sıcak su ve buhar yukarı çıkar.", "ac": ["kuyu", "cikan"], "vurgu": ["cikan"], "isaret": "kuyu"},
            {"s": "Buhar türbini döndürür ve elektrik üretilir. Buna jeotermal enerji denir.", "ac": ["santral", "elk"], "vurgu": ["santral"], "isaret": "santral"},
            {"s": "Sıcak suyla evler ve seralar da ısıtılır.", "ac": ["sera"], "vurgu": ["sera"], "isaret": "sera"},
            {"s": "Rüzgâr durabilir ama bu ısı hep oradadır. Santral gece gündüz çalışır.", "ac": ["gece"], "vurgu": ["gece"], "isaret": "gece"},
            {"s": "Akılda kalsın: Türkiye, jeotermal enerjide zengin bir ülkedir.", "kapa": ["cikan", "elk"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "sor": {"soru": "Resimdeki serayı kışın ne ısıtır?", "secenekler": ["Yerden çıkan sıcak su", "Yakılan kömür"], "dogru": 0, "ipucu": "Seralardan söz eden cümleyi hatırla."}},
        {"baslik": "Atık değil, enerji", "sahne": BIY, "adimlar": [
            {"s": "Bitki sapları, hayvan gübresi ve yemek atıkları çöp gibi görünür.", "ac": ["atik"], "vurgu": ["atik"], "isaret": "atik"},
            {"s": "Aslında hepsi canlılardan gelir ve içlerinde enerji vardır. Bunlara biyokütle denir.", "ac": ["ener", "y-biy"], "vurgu": ["ener"], "isaret": "atik"},
            {"s": "Özel tesislerde biyokütleden gaz ve yakıt yapılır.", "kapa": ["atik", "ener", "y-biy"], "ac": ["tesis"], "vurgu": ["tesis"], "isaret": "tesis"},
            {"s": "Bu yakıtla ısınırız, araç sürer, elektrik üretiriz.", "ac": ["isin", "arac", "elk"], "vurgu": ["isin", "arac", "elk"], "isaret": "arac"},
            {"s": "Akılda kalsın: Çöp sandığımız şey işe yarayabilir.", "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "sor": {"soru": "Hangisinden biyokütle enerjisi elde edilir?", "secenekler": ["Kum ve taş", "Kuru yaprak"], "dogru": 1, "ipucu": "Canlılardan söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Yenilenebilir Kaynak": {"bolum": 0, "kadar": 2, "vurgu": ["dort"], "klip": [0, 2]},
        "Güneş Enerjisi": {"bolum": 0, "kadar": 4, "vurgu": ["panel"], "klip": [2, 5]},
        "Rüzgâr Enerjisi": {"bolum": 1, "kadar": 2, "vurgu": ["donen"], "klip": [0, 3]},
        "Suyun Enerjisi": {"bolum": 1, "kadar": 4, "vurgu": ["hid"], "klip": [3, 5]},
        "Jeotermal Enerji": {"bolum": 2, "kadar": 3, "vurgu": ["cikan"], "klip": [0, 4]},
        "Biyokütle Enerjisi": {"bolum": 3, "kadar": 2, "vurgu": ["ener"], "klip": [1, 4]},
    },
}
