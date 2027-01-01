# Teknoloji ve Tasarım 2. dönem u7k1 — Enerji ve Türleri · İzle verisi (1 Ocak 2027)
# Kaynak: konu kartları (MEB programı ve MEB Öğretmen Kılavuzu 2021 s. 137–141). Kırmızı top, kaşık ve oyuncak araba örnekleri bizim; şimşek simgesi enerjiyi temsil eder.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_enerji.py")).items() if not k.startswith("__")})
akis = lambda d, renk="#ffd166", kal=6: f"<path class='iz-akis' d='{d}' stroke='{renk}' stroke-width='{kal}' fill='none' stroke-linecap='round'/>"
top_ = f"<circle r='16' fill='#e0565b' stroke='{KOYU}' stroke-width='2'/><path d='M-9,-8 Q-2,-14 5,-11' stroke='#fff' stroke-width='3' fill='none' stroke-linecap='round'/>"
levha = lambda id_, x, y, s, w: g(id_, f"<rect x='{x - w / 2}' y='{y - 17}' width='{w}' height='34' rx='10' fill='#fff' stroke='{SARI}' stroke-width='2.5'/>" + T(x, y + 6, s, 17, KOYU))
bosluk = lambda x, y, w, h: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='#fff' fill-opacity='0'/>"

HAR = sahne("Koşan çocuk, raftaki top ve gerilmiş yay", g("kos", koy(kosan(), 84, 276, 1.45) + bosluk(36, 140, 100, 140), gizli=False, tik=True) + g("hiz", "<path d='M14,196 H36 M8,218 H34 M14,240 H38' stroke='#fff' stroke-width='5' stroke-linecap='round'/>")
    + g("raf", f"<rect x='206' y='152' width='96' height='11' rx='3' fill='#a9743f' stroke='{KOYU}' stroke-width='1.5'/><path d='M216,163 V180 M292,163 V180' stroke='#8a5a2e' stroke-width='6'/>", gizli=False) + "<path id='y-dus' d='M250,136 H318 V258' fill='none' stroke='none'/>" + f"<g id='top' data-tik='1' transform='translate(250 136)'>{top_}</g>"
    + g("birik", "".join(koy(simsek(), x, 112 - 6 * (i % 2), .7) for i, x in enumerate((226, 250, 274))))
    + g("yay", f"<path d='M262,120 Q346,186 262,252' stroke='#a9743f' stroke-width='9' fill='none' stroke-linecap='round'/><path d='M262,120 L206,186 L262,252' stroke='#fff' stroke-width='3' fill='none'/><path d='M206,186 H330' stroke='#ffd166' stroke-width='6'/><path d='M346,186 L326,175 V197 Z' fill='#e0565b'/>")
    + levha("e-har", 92, 62, "hareket enerjisi", 158) + levha("e-pot", 294, 62, "potansiyel enerji", 168) + bant("KOŞAN VE BEKLEYEN ENERJİ"), yer=276, gok="#34588f")

ISI = sahne("Güneş ve sıcak çay", g("gun", koy(gunes(30), 84, 112), gizli=False) + g("isik", "".join(ok(126 + 4 * i, 112 + 22 * i, 186 + 6 * i, 128 + 34 * i, "#fff3b0", 5) for i in range(3))) + g("cicek", "".join(f"<path d='M{x},262 V{y}' stroke='#3f7a33' stroke-width='5'/><circle cx='{x}' cy='{y}' r='13' fill='{r}' stroke='{KOYU}' stroke-width='1.5'/><circle cx='{x}' cy='{y}' r='5' fill='#ffd166'/>" for x, y, r in ((232, 206, "#ff7a9a"), (272, 192, "#fff"), (312, 208, "#c86bd6"))), gizli=False) + g("sicak", koy(isicizgi(), 250, 158, 1) + koy(isicizgi(), 302, 158, 1))
    + "<g id='mas' class='iz-gizli'><rect y='24' width='400' height='276' fill='#46527e'/><rect y='246' width='400' height='54' fill='#a9743f'/></g>" + g("cay", f"<path d='M84,150 H196 L184,246 H96 Z' fill='#fff' stroke='{KOYU}' stroke-width='2'/><path d='M196,164 q34,4 -6,44' stroke='#fff' stroke-width='10' fill='none'/><ellipse cx='140' cy='150' rx='56' ry='13' fill='#c0703a' stroke='{KOYU}' stroke-width='2'/>" + koy(isicizgi("#fff"), 126, 112, 1)) 
    + g("kas", "<path d='M150,152 L262,96' stroke='#8fd0ff' stroke-width='9' stroke-linecap='round'/>") + g("kas2", "<path d='M150,152 L262,96' stroke='#ff7b54' stroke-width='9' stroke-linecap='round'/>") + g("git", ok(206, 148, 262, 118, "#ffd166", 6) + T(318, 138, "ısı", 20, SARI))
    + levha("e-isi", 286, 226, "sıcak → soğuk", 156) + bant("ISITIR, AYDINLATIR"), yer=262, gok="#5a95cf")

KABLO = "M70,150 H150"
ELE = sahne("Santralden eve gelen elektrik", g("san", f"<path d='M14,250 V196 L38,178 V196 L62,178 V250 Z' fill='#9aa4b8' stroke='{KOYU}' stroke-width='2'/><rect x='64' y='150' width='16' height='100' fill='#c9d3f2' stroke='{KOYU}' stroke-width='2'/>" + koy(simsek(), 38, 224, .9), gizli=False, tik=True)
    + g("direk", "".join(f"<path d='M{x},262 V118 M{x - 16},130 H{x + 16}' stroke='#8a5a2e' stroke-width='6'/>" for x in (118, 190)) + "<path d='M72,152 Q96,148 118,128 Q154,150 190,128 Q216,146 238,136' stroke='#1b2340' stroke-width='3' fill='none'/>", gizli=False) + g("akim", akis("M72,152 Q96,148 118,128 Q154,150 190,128 Q216,146 238,136"))
    + g("ev", f"<path d='M230,110 L310,58 L390,110 Z' fill='#c0563a' stroke='{KOYU}' stroke-width='2'/><rect x='238' y='110' width='146' height='152' fill='#f4ecd4' stroke='{KOYU}' stroke-width='2'/><path d='M238,186 H384' stroke='{KOYU}' stroke-width='2'/>", gizli=False)
    + g("lam", "<circle cx='274' cy='150' r='26' fill='#ffe58a'/>" + koy(ampul(), 274, 172, 1.05), tik=True) + g("fir", f"<rect x='322' y='126' width='50' height='52' rx='5' fill='#46527e' stroke='{KOYU}' stroke-width='2'/><rect x='329' y='141' width='36' height='28' rx='3' fill='#ff7b54'/><circle cx='334' cy='133' r='3' fill='#fff'/><circle cx='346' cy='133' r='3' fill='#fff'/>", tik=True)
    + g("zil", f"<path d='M288,242 Q292,234 292,222 Q292,204 308,204 Q324,204 324,222 Q324,234 328,242 Z' fill='#ffd166' stroke='{KOYU}' stroke-width='2'/><circle cx='308' cy='247' r='5' fill='#e39a1b'/><path d='M276,210 q-7,12 0,24 M340,210 q7,12 0,24' stroke='#4f7cff' stroke-width='4' fill='none' stroke-linecap='round'/>", tik=True)
    + levha("e-elk", 130, 76, "elektrik enerjisi", 170) + levha("e-bir", 130, 76, "lamba: ışık", 130) + levha("e-iki", 130, 76, "fırın: ısı", 120) + levha("e-uc", 130, 76, "zil: ses", 110) + bant("TELLERLE YOLCULUK"), yer=262, gok="#4f86bf")

odunlar = "".join(f"<g transform='translate({x} {y}) rotate({a})'><rect x='-36' y='-9' width='72' height='18' rx='8' fill='#8a5a2e' stroke='{KOYU}' stroke-width='1.6'/><ellipse cx='36' rx='6' ry='9' fill='#e0b27a' stroke='{KOYU}' stroke-width='1.4'/></g>" for x, y, a in ((0, 0, 8), (4, -14, -10)))
araba2 = f"<path d='M-46,-12 V-28 H-30 L-18,-46 H18 L30,-28 H46 V-12 Z' fill='#4f7cff' stroke='{KOYU}' stroke-width='2'/><path d='M-20,-30 L-13,-41 H13 L20,-30 Z' fill='#cfe9ff'/><circle cx='-24' cy='-10' r='10' fill='#2d2d3a' stroke='#c9d3f2' stroke-width='3'/><circle cx='24' cy='-10' r='10' fill='#2d2d3a' stroke='#c9d3f2' stroke-width='3'/>"
kutu3 = lambda id_, x, ic: g(id_, f"<rect x='{x}' y='92' width='116' height='100' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + ic, tik=True)
KIM = sahne("Pil, ekmek ve odun", kutu3("pil", 14, koy(pil(), 72, 142, 1.25)) + kutu3("ekm", 142, koy(f"<path d='M-34,20 V-2 Q-42,-26 -16,-26 H16 Q42,-26 34,-2 V20 Z' fill='#f0cf96' stroke='#a8661c' stroke-width='5'/>", 200, 144)) + kutu3("odu", 270, koy(odunlar, 328, 152))
    + "<path id='y-ar' d='M40,284 H112' fill='none' stroke='none'/>" + f"<g id='oyun' class='iz-gizli' transform='translate(40 284)'>{koy(araba2, 0, 0, .8)}</g>" + g("kosan", koy(kosan("#2f9e6e"), 204, 286, .95)) + g("ates", koy(alev(), 328, 262, 1.5))
    + g("oklar", "".join(ok(x, 196, x, 212, SARI, 5) for x in (72, 200, 328))) + levha("e-kim", 200, 62, "kimyasal enerji", 164) + bant("SAKLI ENERJİ"), yer=284, gok="#34466f")

IZLE = {
    "baslik": "Enerji avındayız",
    "hap": [{"i": 0, "c": "Enerji, {iş|resim} yapabilme yeteneğidir."}, {"i": 2, "c": "Yüksekte duran ya da gerilmiş şeyde potansiyel enerji {birikir|kaybolur}."}],
    "bolumler": [
        {"baslik": "Koşan ve bekleyen enerji", "sahne": HAR, "adimlar": [
            {"s": "Koşmak, ısınmak, lamba yakmak… Hepsi bir iş. İş yapabilme yeteneğine enerji denir.", "vurgu": ["kos"], "isaret": "kos"},
            {"s": "Koşan çocuk hareket ediyor. Onda hareket enerjisi var. Öbür adı kinetik enerji.", "ac": ["hiz", "e-har"], "vurgu": ["kos"], "isaret": "e-har"},
            {"s": "Raftaki top hiç kıpırdamıyor. Ama yüksekte duruyor. Onda enerji birikmiş: potansiyel enerji.", "ac": ["birik", "e-pot"], "vurgu": ["birik"], "isaret": "top"},
            {"s": "Top raftan düştü! Biriken enerji harekete dönüştü.", "kapa": ["birik"], "yol": {"n": "top", "p": ["y-dus"]}, "isaret": None},
            {"s": "Gerilmiş yayda da potansiyel enerji birikir. Ok şimdi bekliyor.", "kapa": ["raf", "top"], "ac": ["yay"], "vurgu": ["yay"], "isaret": "e-pot"},
            {"s": "Akılda kalsın: Kıpırdamayan bir şeyde de enerji olabilir.", "kapa": ["e-har", "e-pot", "hiz"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Şu anda hareket eden hangisi? Dokun.", "hedef": "kos", "dokun": ["kos", "top"]},
         "sor": {"soru": "Yayı bıraktık, ok fırladı. Yayda biriken enerjiye ne oldu?", "secenekler": ["Oku hareket ettirdi.", "Yayın içinde kaldı."], "dogru": 0, "ipucu": "Raftan düşen topu hatırla."}},
        {"baslik": "Isıtır, aydınlatır", "sahne": ISI, "adimlar": [
            {"s": "Güneş bize ışık enerjisi gönderir. Işık sayesinde çiçekleri görürüz.", "ac": ["isik"], "vurgu": ["isik"], "isaret": "gun"},
            {"s": "Güneş ısı enerjisi de verir. Isı bizi ve çevremizi ısıtır.", "ac": ["sicak"], "vurgu": ["sicak"], "isaret": "gun"},
            {"s": "Şimdi sıcak çaya soğuk bir kaşık koyduk.", "kapa": ["gun", "isik", "sicak", "cicek"], "ac": ["mas", "cay", "kas"], "vurgu": ["kas"], "isaret": "kas"},
            {"s": "Az sonra kaşık da ısındı. Isı, sıcak olandan soğuk olana geçti.", "kapa": ["kas"], "ac": ["kas2", "git", "e-isi"], "vurgu": ["git"], "isaret": "e-isi"},
            {"s": "Akılda kalsın: Isının yönünü bulmak için önce hangisi daha sıcak, ona bak.", "kapa": ["git", "e-isi"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "sor": {"soru": "Soğuk suya sıcak bir taş attık. Isı nereden nereye geçer?", "secenekler": ["Sudan taşa", "Taştan suya"], "dogru": 1, "ipucu": "Çaydaki kaşığı hatırla. Burada hangisi daha sıcak?"}},
        {"baslik": "Tellerle yolculuk", "sahne": ELE, "adimlar": [
            {"s": "Elektrik santralde üretilir. Santral evden çok uzakta.", "vurgu": ["san"], "isaret": "san"},
            {"s": "Elektrik enerjisi teller üstünden kolayca eve taşınır.", "ac": ["akim", "e-elk"], "vurgu": ["akim"], "isaret": "e-elk"},
            {"s": "Evde iş başlar. Lambada elektrik ışığa dönüşür.", "kapa": ["e-elk"], "ac": ["lam", "e-bir"], "vurgu": ["lam"], "isaret": "e-bir"},
            {"s": "Fırında ısıya dönüşür.", "kapa": ["e-bir"], "ac": ["fir", "e-iki"], "vurgu": ["fir"], "isaret": "e-iki"},
            {"s": "Zilde ise sese dönüşür. Ses de bir enerjidir.", "kapa": ["e-iki"], "ac": ["zil", "e-uc"], "vurgu": ["zil"], "isaret": "e-uc"},
            {"s": "Akılda kalsın: Elektrik eve tek biçimde gelir, evde başka başka enerjilere dönüşür.", "kapa": ["e-uc"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Elektriği ısıya çeviren hangisi? Dokun.", "hedef": "fir", "dokun": ["san", "lam", "fir"], "gizle": ["e-iki"]},
         "sor": {"soru": "Ütüde elektrik en çok hangi enerjiye dönüşür?", "secenekler": ["Ses enerjisine", "Isı enerjisine"], "dogru": 1, "ipucu": "Ütüyle ne yaparız? Çalışırken dokunmak neden tehlikeli?"}},
        {"baslik": "Saklı enerji", "sahne": KIM, "adimlar": [
            {"s": "Pilin içinde enerji saklıdır. Buna kimyasal enerji denir.", "ac": ["pil", "e-kim"], "vurgu": ["pil"], "isaret": "e-kim"},
            {"s": "Ekmekte ve bütün besinlerde de kimyasal enerji vardır. Odunda da.", "ac": ["ekm", "odu"], "vurgu": ["ekm", "odu"], "isaret": "odu"},
            {"s": "Dışarıdan bakınca belli olmaz. Kullanınca ortaya çıkar.", "isaret": "t-bas"},
            {"s": "Pil oyuncağı yürütür. Ekmek bizi koşturur. Odun yanınca ısı ve ışık verir.", "ac": ["oklar", "oyun", "kosan", "ates"], "yol": {"n": "oyun", "p": ["y-ar"]}, "isaret": None},
            {"s": "Akılda kalsın: Bu enerji maddenin içinde bekler.", "kapa": ["e-kim", "oklar", "oyun", "kosan", "ates"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3],
         "ara": {"sonra": 2, "soru": "Yürümek için enerjiyi hangisinden alırız? Dokun.", "hedef": "ekm", "dokun": ["pil", "ekm", "odu"]},
         "sor": {"soru": "Hangisinin içinde kimyasal enerji saklıdır?", "secenekler": ["Bir avuç fındıkta", "Boş bir cam şişede"], "dogru": 0, "ipucu": "Üç resmi hatırla. Hangisi onlardan birine benziyor?"}},
    ],
    "kartlar": {
        "Enerji": {"bolum": 0, "kadar": 1, "vurgu": ["kos"], "klip": [0, 2]},
        "Hareket Enerjisi": {"bolum": 0, "kadar": 2, "vurgu": ["kos", "hiz"], "klip": [1, 2]},
        "Potansiyel Enerji": {"bolum": 0, "kadar": 3, "vurgu": ["birik"], "klip": [2, 5]},
        "Isı ve Işık Enerjisi": {"bolum": 1, "kadar": 2, "vurgu": ["isik", "sicak"], "klip": [0, 4]},
        "Elektrik Enerjisi": {"bolum": 2, "kadar": 2, "vurgu": ["akim"], "klip": [0, 5]},
        "Kimyasal Enerji": {"bolum": 3, "kadar": 2, "vurgu": ["pil", "ekm", "odu"], "klip": [0, 4]},
    },
}
