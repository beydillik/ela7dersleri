# İngilizce MEB 2. dönem u10k1 — Uzay kelimeleri (s. 172–176, 180, 184–185) · İzle verisi (1 Ocak 2027).
# Boyut, uzaklık ve hızlar gerçek ölçekte değildir (anlatımda söyleniyor). Kitap dışı: Ay'ın doğal uydu olması, düşen elma, meteor yağmurunun açıklaması; "The rover is on the surface of Mars" cümlesi bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_uzay.py")).items() if not k.startswith("__")})
UZ = "<rect width='400' height='300' fill='#1d2750'/>" + yildizlar((20, 50), (62, 92), (118, 40), (236, 44), (300, 92), (352, 46), (386, 110), (14, 150), (384, 190), (28, 286), (330, 288), (366, 250), (60, 240))
elips = lambda id_, cx, cy, rx, ry, a=0: f"<path id='{id_}' d='M{cx + rx},{cy} A{rx},{ry} 0 1 1 {cx - rx},{cy} A{rx},{ry} 0 1 1 {cx + rx},{cy}' fill='none' stroke='none'/>"
def git(s, n, *p, **k): return {"s": s, "yol": {"n": n, "p": list(p)}, **k}
yor = lambda rx, ry, r="#7f8cc0": koy(yorunge(rx, ry, r), 200, 184)

GS = sahne("Güneş ve çevresindeki gezegenler", UZ + g("yor", yor(46, 28) + yor(66, 38) + yor(108, 58) + yor(130, 69) + yor(152, 80) + yor(172, 90) + yor(190, 99), gizli=False) + g("iz-d", f"<ellipse cx='200' cy='184' rx='88' ry='48' fill='none' stroke='{SARI}' stroke-width='3.5' stroke-dasharray='7 5'/>") + g("yd0", yor(88, 48), gizli=False)
    + g("gun", "<circle cx='200' cy='184' r='25' fill='#ffd166' stroke='#e0a52a' stroke-width='3'/>", gizli=False, tik=True) + koy(merkur(5), 162, 168) + koy(venus(7), 254, 162) + koy(mars(6), 112, 217) + koy(uranus(10), 94, 255) + g("nep", koy(neptun(12), 372, 226), gizli=False, tik=True) + koy(jupiter(17), 76, 164) + koy(saturn(12), 320, 135)
    + elips("y-dun", 200, 184, 88, 48) + f"<g id='dun' data-tik='1' transform='translate(288 184)'>{dunya(11)}</g>"
    + serit("t-1", 62, "There are eight planets in our solar system.", 16.5, w=372) + serit("t-2", 62, "solar system = Güneş Sistemi", 19, w=310) + serit("t-3", 62, "orbit = yörünge", 20, w=200) + serit("t-4", 62, "Neptune orbits the Sun.", 19, w=270) + bant("GEZEGENLERİN YOLU"), yer=300)

UY = sahne("Dünya, Ay ve bir uydu", UZ + g("yr", koy(yorunge(122, 76), 190, 186), gizli=False) + g("dun", koy(dunya(44), 190, 186), gizli=False, tik=True) + elips("y-uy", 190, 186, 122, 76) + "<path id='y-uy2' d='M312,186 A122,76 0 0 0 190,110' fill='none' stroke='none'/>"
    + f"<g id='uydu' data-tik='1' transform='translate(312 186)'>{koy(uydu(), 0, 0, .8)}</g>" + g("ay", koy(ay(19), 48, 130), tik=True)
    + serit("t-1", 62, "satellite = uydu", 20, w=210) + serit("t-2", 62, "Turkish engineers designed Göktürk-2.", 17, w=350) + serit("t-3", 62, "The Moon = Ay", 20, w=200) + bant("DÜNYA'NIN ÇEVRESİNDE"), yer=300)

kaya = lambda x, y, k=1: koy("<path d='M-14,0 L-10,-11 L2,-14 L13,-6 L15,0 Z' fill='#8f3f25'/>", x, y, k)
INIS = sahne("Ağaçtan düşen elma ve Mars'a inen araç", "<rect width='400' height='300' fill='#1d2750'/>"
    + g("bahce", f"<rect width='400' height='300' fill='#5a95cf'/><rect y='256' width='400' height='44' fill='#3f8a55'/><path d='M284,262 V150' stroke='#8a5a2e' stroke-width='20'/><circle cx='284' cy='134' r='44' fill='#3fa35f'/><circle cx='240' cy='150' r='32' fill='#3fa35f'/><circle cx='328' cy='150' r='32' fill='#3fa35f'/>" + koy(kisi(0, 0, "#7a5ce0", 1.7), 110, 272), gizli=False)
    + "<path id='y-el' d='M226,168 V246' fill='none' stroke='none'/>" + f"<g id='elma' transform='translate(226 168)'><circle r='9' fill='#e0565b' {ST}/><path d='M0,-8 q2,-8 7,-8' stroke='#8a5a2e' stroke-width='2.5' fill='none'/></g>" + g("o-yer", ok(196, 170, 196, 240))
    + g("mars", "<rect width='400' height='300' fill='#3a2340'/>" + yildizlar((40, 110), (96, 140), (330, 100), (366, 150), (230, 96), (24, 170)), tik=False) + g("gok", koy(dunya(9), 62, 116), tik=True) + g("yuz", "<path d='M0,300 V238 Q100,222 200,238 T400,234 V300 Z' fill='#d9603b'/>" + kaya(60, 250) + kaya(330, 258, 1.3) + kaya(120, 284, .9), tik=True)
    + "<path id='y-in' d='M210,130 V246' fill='none' stroke='none'/>" + f"<g id='arac' class='iz-gizli' data-tik='1' transform='translate(210 130)'>{koy(inisaraci(), 0, 0, 1.15)}</g>"
    + serit("t-1", 62, "gravity = yer çekimi", 20, w=250) + serit("t-2", 62, "Newton discovered gravity.", 19, w=290) + serit("t-3", 62, "surface = yüzey", 20, w=210) + serit("t-4", 62, "It is on the surface of Mars.", 19, w=310) + bant("AŞAĞI ÇEKEN NE?"), yer=300)

EVR = sahne("Galaksiler ve gök taşı", UZ + g("gal", koy(galaksi(1.9), 200, 180)) + g("cok", "".join(koy(galaksi(k), x, y) for x, y, k in ((64, 132, .7), (334, 140, .75), (80, 236, .8), (322, 244, .7), (200, 250, .55))))
    + g("yer", "<rect width='400' height='300' fill='#16204a'/>" + yildizlar((40, 120), (90, 160), (150, 110), (330, 110), (366, 170), (250, 190), (30, 200)) + "<path d='M0,300 V262 Q110,238 220,262 T400,256 V300 Z' fill='#24543c'/>" + koy(kisi(0, 0, "#e0565b", 1.5), 90, 276) + koy(kisi(0, 0, "#4f7cff", 1.5), 130, 278))
    + "<path id='y-met' d='M352,108 L190,214' fill='none' stroke='none'/>" + f"<g id='met' class='iz-gizli' transform='translate(352 108)'>{goktasi(.9)}</g>" + g("yag", "".join(koy(goktasi(k), x, y) for x, y, k in ((240, 130, .5), (318, 190, .6), (60, 170, .45), (360, 130, .45))))
    + serit("t-1", 62, "galaxy = galaksi", 20, w=220) + serit("t-2", 62, "universe = evren", 20, w=220) + serit("t-3", 62, "The universe is a big place.", 19, w=300) + serit("t-4", 62, "meteor = gök taşı", 20, w=230) + serit("t-5", 62, "meteor shower = meteor yağmuru", 18, w=330) + bant("YILDIZLARIN ARASINDA"), yer=300)

IZLE = {
    "baslik": "Uzayda kelime turu",
    "hap": [{"i": 0, "c": "{{solar system}}: {Güneş Sistemi|güneş enerjisi}."}, {"i": 3, "c": "{{gravity}} yer çekimi · {{surface}} {yüzey|yörünge}."}],
    "bolumler": [
        {"baslik": "Gezegenlerin yolu", "sahne": GS, "adimlar": [
            {"s": "Uzaydan bakıyoruz. Bu basit bir resim; boylar ve uzaklıklar gerçek değil.", "isaret": "nep"},
            {"s": "{{There are eight planets in our solar system.}} Güneş Sistemi'mizde sekiz gezegen var.", "ac": ["t-1"], "vurgu": ["yor"], "isaret": "dun"},
            {"s": "{{solar}}, Güneş'le ilgili demek. {{solar system}}, Güneş ve çevresinde dönen her şey.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            git("Dünya'yı izle! Hep aynı yoldan dönüyor. Bu yolun adı {{orbit}}, yörünge.", "dun", "y-dun", kapa=["t-2", "yd0"], ac=["iz-d", "t-3"], vurgu=["iz-d"], isaret=None),
            {"s": "{{orbit}} fiil de olur. {{Neptune orbits the Sun.}} Neptün, Güneş'in çevresinde döner.", "kapa": ["t-3"], "ac": ["t-4"], "vurgu": ["nep"], "isaret": "nep"},
            {"s": "Akılda kalsın: Kesik çizgiyi gözünde canlandır. Gezegen onun üstünde ilerler.", "kapa": ["t-4"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Bütün gezegenler neyin çevresinde dönüyor? Dokun.", "hedef": "gun", "dokun": ["gun", "dun", "nep"], "gizle": ["t-2"]},
         "sor": {"soru": "{{The Moon orbits the Earth.}} Ay ne yapıyor?", "secenekler": ["Dünya'ya yaklaşıp iniyor.", "Dünya'nın çevresinde dönüyor."], "dogru": 1, "ipucu": "Neptün'den söz eden cümleyi hatırla."}},
        {"baslik": "Dünya'nın çevresinde", "sahne": UY, "adimlar": [
            git("Dünya'ya yaklaştık. Bak, çevresinde bir araç dönüyor!", "uydu", "y-uy", isaret=None),
            {"s": "Bu araca {{satellite}} denir. Türkçesi uydu.", "ac": ["t-1"], "vurgu": ["uydu"], "isaret": "uydu"},
            git("{{Turkish engineers designed Göktürk-2.}} Göktürk-2 uydusunu Türk mühendisler tasarladı.", "uydu", "y-uy2", kapa=["t-1"], ac=["t-2"], isaret=None),
            {"s": "Ay da Dünya'nın çevresinde döner. Ama onu kimse yapmadı. Ay, doğal bir uydu.", "kapa": ["t-2"], "ac": ["ay", "t-3"], "isaret": "t-3"},
            {"s": "Kısacası, bir gezegenin çevresinde dönen cisme ya da araca uydu deriz.", "kapa": ["t-3"], "ac": ["t-1"], "vurgu": ["ay", "uydu"], "isaret": "t-1"},
            {"s": "Akılda kalsın: Kim kimin çevresinde dönüyor? Önce bunu sor.", "kapa": ["t-1"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "ara": {"sonra": 3, "soru": "İnsanların yaptığı hangisi? Dokun.", "hedef": "uydu", "dokun": ["dun", "uydu", "ay"], "gizle": ["t-3"]},
         "sor": {"soru": "Jüpiter'in çevresinde çok sayıda cisim dönüyor. {{Jupiter has many ____.}} Hangisi gelir?", "secenekler": ["{{satellites}}", "{{orbits}}"], "dogru": 0, "ipucu": "Dönen cismin adı mı, üstünde döndüğü yolun adı mı?"}},
        {"baslik": "Aşağı çeken ne?", "sahne": INIS, "adimlar": [
            {"s": "Dünya'ya indik. Dalda bir elma var. Birazdan kopacak.", "vurgu": ["elma"], "isaret": "elma"},
            git("Elma aşağı düştü. Onu çeken kuvvet {{gravity}}, yer çekimi.", "elma", "y-el", ac=["o-yer", "t-1"], isaret=None),
            {"s": "{{Newton discovered gravity.}} Newton yer çekimini keşfetti.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            git("Şimdi Mars'tayız. Araç indi ve yere dokundu.", "arac", "y-in", kapa=["bahce", "elma", "o-yer", "t-2"], ac=["mars", "gok", "yuz", "arac"], isaret=None),
            {"s": "Aracın durduğu yere {{surface}}, yüzey denir. Bir şeyin en üst kısmıdır.", "ac": ["t-3"], "vurgu": ["yuz"], "isaret": "t-3"},
            {"s": "{{It is on the surface of Mars.}} Araç, Mars'ın yüzeyinde.", "kapa": ["t-3"], "ac": ["t-4"], "vurgu": ["arac"], "isaret": "arac"},
            {"s": "Akılda kalsın: Biri bir kuvvet, öteki bir yer.", "kapa": ["t-4"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 4, "soru": "Yüzey resimde neresi? Dokun.", "hedef": "yuz", "dokun": ["gok", "arac", "yuz"], "gizle": ["t-3"]},
         "sor": {"soru": "{{There is ice on the surface of the lake.}} {{lake}}, göl demek. Buz nerede?", "secenekler": ["Gölün dibinde", "Gölün üstünde"], "dogru": 1, "ipucu": "Mars'a inen aracı hatırla. Nerede duruyordu?"}},
        {"baslik": "Yıldızların arasında", "sahne": EVR, "adimlar": [
            {"s": "Çok uzaklara geldik. Milyarlarca yıldız bir arada duruyor: {{galaxy}}, galaksi.", "ac": ["gal", "t-1"], "vurgu": ["gal"], "isaret": "gal"},
            {"s": "Başka galaksiler de var. Hepsini içine alan yer {{universe}}, evren.", "kapa": ["t-1"], "ac": ["cok", "t-2"], "vurgu": ["gal", "cok"], "isaret": "t-2"},
            {"s": "{{The universe is a big place.}} Evren büyük bir yerdir.", "kapa": ["t-2"], "ac": ["t-3"], "isaret": "t-3"},
            git("Gece oldu, yeryüzündeyiz. Gökyüzünde bir ışık kaydı: {{meteor}}, gök taşı.", "met", "y-met", kapa=["t-3", "gal", "cok"], ac=["yer", "met", "t-4"], isaret=None),
            {"s": "Arka arkaya çok sayıda geçerse {{meteor shower}} deriz, meteor yağmuru.", "kapa": ["t-4"], "ac": ["yag", "t-5"], "vurgu": ["yag"], "isaret": "t-5"},
            {"s": "Akılda kalsın: Kelimeyi duyunca resmini düşün.", "kapa": ["t-5", "met", "yag"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "sor": {"soru": "Hangisi daha büyük?", "secenekler": ["{{the universe}}", "{{a galaxy}}"], "dogru": 0, "ipucu": "Uzaklara baktığımız ilk iki resmi hatırla. Hangisi hangisinin içindeydi?"}},
    ],
    "kartlar": {
        "solar system": {"bolum": 0, "kadar": 3, "vurgu": ["gun", "yor"], "klip": [0, 3]},
        "orbit": {"bolum": 0, "kadar": 4, "vurgu": ["iz-d"], "klip": [3, 5]},
        "universe, galaxy": {"bolum": 3, "kadar": 2, "vurgu": ["gal"], "klip": [0, 3]},
        "satellite": {"bolum": 1, "kadar": 2, "vurgu": ["uydu"], "klip": [0, 4]},
        "gravity": {"bolum": 2, "kadar": 2, "vurgu": ["o-yer"], "klip": [0, 3]},
        "surface": {"bolum": 2, "kadar": 5, "vurgu": ["yuz"], "klip": [3, 6]},
        "meteor": {"bolum": 3, "kadar": 4, "vurgu": ["met"], "klip": [3, 5]},
    },
}
