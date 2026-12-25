# Fen 2. dönem u4k3 — İnce ve Kalın Kenarlı Mercekler · İzle verisi (kitap s. 23–28)
# Kaynak: s. 26 (mercimek), s. 27 (mercek, asal eksen, optik merkez, iki kırılma, ince kenarlı, odak), s. 28 (kalın kenarlı, kapı dürbünü, orman yangını).
# Kitap dışı basitleştirme: "top gibi kavisli" (küresel), böcek örneği; 1. bölümde ışın iki yüzeyde, sonraki çizimlerde sadelik için mercek ortasında kırılıyor (kitaptaki şekil gibi).
import os, runpy
I = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_isik.py")); globals().update({k: v for k, v in I.items() if not k.startswith("__")})
O = (200, 150)
def grup(id_, ic, tik=False): return f"<g id='{id_}'{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''} class='iz-gizli'>{ic}</g>"
def nokta(id_, x, y, renk="#ff5d6c", gizli=True): return f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}><circle cx='{x}' cy='{y}' r='6' fill='{renk}' stroke='#fff' stroke-width='2'/></g>"
EKSEN = kesik("eksen", [(16, 150), (384, 150)], "#ff9fb0", 2)

MERCEK = sahne("Mercek, asal eksen ve optik merkez", EKSEN + "<g id='mercek'>" + ince(200, 150, 110, 34) + "</g>"
    + isin("isin-ust", [(36, 85), (178, 85), (225.5, 95), (372, 165)], tik=True) + isin("isin-alt", [(36, 215), (178, 215), (225.5, 205), (372, 135)], tik=True) + isin("isin-orta", [(60, 80), (200, 150), (330, 215)], TUR, tik=True)
    + grup("halka", "".join(f"<circle cx='{x}' cy='{y}' r='11' fill='none' stroke='#57d68d' stroke-width='3'/>" for x, y in ((178, 85), (225.5, 95))))
    + nokta("n-ust", 200, 44, "#9fb0e0") + nokta("n-alt", 200, 256, "#9fb0e0") + nokta("n-o", *O)
    + grup("mercimek", "".join(f"<g transform='translate({x} {y}) rotate({a})'><ellipse rx='17' ry='8' fill='#b9813f' stroke='#8a5a24' stroke-width='1.5'/><ellipse cx='-4' cy='-2.5' rx='7' ry='2' fill='#e0b076' opacity='.8'/></g>" for x, y, a in ((62, 238, -14), (94, 252, 10), (60, 262, 4), (96, 232, 20))))
    + yazi("l-mercimek", 78, 218, ["mercimek"], boy=13) + yazi("l-eksen", 60, 142, ["asal eksen"], boy=13, renk="#ffb8c4") + yazi("l-o", 252, 142, ["O: optik merkez"], "start", 13))

F = (306, 150); YL = (96, 123, 177, 204)
def bocek(x, y, b): return (f"<g transform='translate({x} {y}) scale({b})'><path d='M-9,-3 L-14,-7 M-9,2 L-14,6 M9,-3 L14,-7 M9,2 L14,6 M-2,-11 L-5,-17 M2,-11 L5,-17' stroke='#141a33' stroke-width='1.6' stroke-linecap='round'/><circle cy='-8' r='5' fill='#141a33'/><ellipse rx='10' ry='9' fill='#e0533d'/><path d='M0,-9 V9' stroke='#141a33' stroke-width='1.4'/>"
                             "<circle cx='-5' cy='-2' r='2' fill='#141a33'/><circle cx='5' cy='-2' r='2' fill='#141a33'/><circle cx='-4' cy='4' r='1.6' fill='#141a33'/><circle cx='4' cy='4' r='1.6' fill='#141a33'/></g>")
def yaprak(): return "<path d='M20,230 Q110,130 380,150 Q330,280 120,276 Q60,270 20,230 Z' fill='#3f9a55'/><path d='M24,230 Q170,214 372,152' stroke='#8fd69b' stroke-width='3' fill='none'/>"
INCE = sahne("İnce kenarlı mercek", kesik("eksen", [(16, 150), (384, 150)], "#ff9fb0", 1.6, gizli=False) + "<g id='mercek'>" + ince(200, 150, 84, 22) + "</g>"
    + grup("isinlar", "".join(isin(f"i{i}", [(36, y), (200, y), F, (366, r1(150 + (150 - y) * 60 / 106))], gizli=False, ok=.5) for i, y in enumerate(YL)))
    + nokta("n-o", *O, gizli=False) + nokta("n-f", *F) + yazi("l-o", 200, 142, ["O"], boy=15, gizli=False) + yazi("l-f", 316, 200, ["F: odak", "noktası"], "start", 13, renk="#ffb8c4")
    + grup("simge", "<path d='M352,34 V92 M344,44 L352,32 L360,44 M344,82 L352,94 L360,82' fill='none' stroke='#fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/>")
    + yazi("l-simge", 334, 60, ["Kısa", "gösterimi"], "end", 13) + grup("olcu", "<path d='M200,246 H306 M200,238 V254 M306,238 V254' stroke='#57d68d' stroke-width='3'/><path d='M200,160 V236 M306,160 V236' stroke='#57d68d' stroke-width='1.3' stroke-dasharray='4 4'/>")
    + yazi("l-olcu", 253, 274, ["odak uzaklığı"], boy=14, renk="#8ff0b8") + yazi("l-ad", 100, 44, ["İNCE KENARLI", "(yakınsak)"], boy=15, renk=SARI)
    + grup("buy", zemin() + yaprak() + bocek(84, 226, .9) + "<g><path d='M286,214 L340,274' stroke='#8a5a24' stroke-width='13' stroke-linecap='round'/><circle cx='226' cy='146' r='82' fill='#dff6ff' fill-opacity='.35' stroke='#dfe5f7' stroke-width='9'/></g>" + bocek(226, 154, 4))
    + yazi("l-buy", 226, 40, ["büyük ve düz görünür"], boy=15))

F2 = (96, 150)
def insan(x, y, b): return f"<g transform='translate({x} {y}) scale({b})'><circle cy='-26' r='9' fill='#f2c9a5'/><path d='M-9,-29 Q0,-42 9,-29 Z' fill='#5a3a1e'/><path d='M-11,-14 Q0,-20 11,-14 L13,14 H-13 Z' fill='#4f8fd0'/><path d='M-6,14 V34 M6,14 V34' stroke='#2b3a63' stroke-width='7' stroke-linecap='round'/></g>"
KALIN = sahne("Kalın kenarlı mercek", kesik("eksen", [(16, 150), (384, 150)], "#ff9fb0", 1.6, gizli=False) + "<g id='mercek'>" + kalin(200, 150, 84, 26) + "</g>"
    + grup("uzanti", "".join(f"<path d='M200,{y} L{F2[0]},{F2[1]}' stroke='#fff' stroke-width='2' stroke-dasharray='6 6'/>" for y in YL))
    + grup("isinlar", "".join(isin(f"i{i}", [(30, y), (200, y), (340, r1(y + (y - 150) * 140 / 104))], gizli=False, ok=.45) for i, y in enumerate(YL)))
    + nokta("n-o", *O, gizli=False) + nokta("n-f", *F2) + yazi("l-o", 218, 144, ["O"], boy=15, gizli=False) + yazi("l-f", 92, 262, ["F: odak noktası"], boy=13, renk="#ffb8c4") + "<path id='e-fc' class='iz-gizli' d='M94,248 L96,162' stroke='#9fb0e0' stroke-width='1.3'/>"
    + grup("simge", "<path d='M372,118 V182 M364,110 L372,121 L380,110 M364,190 L372,179 L380,190' fill='none' stroke='#fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/>")
    + yazi("l-simge", 358, 122, ["Kısa", "gösterimi"], "end", 13) + yazi("l-ad", 100, 40, ["KALIN KENARLI", "(ıraksak)"], boy=15, renk=SARI)
    + grup("kapi", zemin() + "<rect x='30' y='14' width='340' height='272' rx='10' fill='#7a4a26'/><rect x='52' y='32' width='296' height='236' rx='8' fill='none' stroke='#5e3617' stroke-width='5'/><circle cx='200' cy='150' r='104' fill='#20284a' stroke='#d9b45a' stroke-width='10'/>"
           "<path d='M128,82 L172,122 H228 L272,82 M128,218 L172,182 H228 L272,218 M172,122 V182 M228,122 V182' stroke='#7f8fc4' stroke-width='2.5' fill='none'/>" + "<rect x='186' y='134' width='28' height='48' fill='#3a4678'/>" + insan(160, 178, .62) + insan(238, 180, .55))
    + yazi("l-kapi", 200, 282, ["cisimler küçük, alan geniş"], boy=13)
    + grup("gozluk", zemin() + "<g><circle cx='148' cy='150' r='38' fill='#9fdcff' fill-opacity='.35' stroke='#ffd166' stroke-width='6'/><circle cx='252' cy='150' r='38' fill='#9fdcff' fill-opacity='.35' stroke='#ffd166' stroke-width='6'/><path d='M186,146 Q200,134 214,146 M110,144 L86,134 M290,144 L314,134' fill='none' stroke='#ffd166' stroke-width='6' stroke-linecap='round'/></g>")
    + yazi("l-gozluk", 200, 222, ["uzak gözlüğü"], boy=14))

_od = (192, 268)
_ag = lambda x, y, b: f"<g transform='translate({x} {y}) scale({b})'><rect x='-6' y='0' width='12' height='46' fill='#7a4a26'/><path d='M0,-74 L34,-18 H-34 Z M0,-48 L40,10 H-40 Z' fill='#2f7d46'/></g>"
ORMAN = sahne("Ormandaki şişe", "<rect width='400' height='200' fill='#8cc7f0'/><path d='M0,176 Q120,150 240,170 T400,162 V300 H0 Z' fill='#9fae4f'/>"
    "<circle id='gunes' cx='62' cy='46' r='24' fill='#ffd166' stroke='#fff3c4' stroke-width='4'/>" + _ag(330, 150, 1.05) + _ag(262, 138, .8) + _ag(384, 160, .9) + _ag(24, 176, .7)
    + "<g id='ot'>" + "".join(f"<path d='M{x},{y} l-5,-14 M{x},{y} l1,-17 M{x},{y} l7,-13' stroke='#c9a03a' stroke-width='2.5' stroke-linecap='round'/>" for x, y in ((172, 270), (184, 276), (198, 276), (212, 271), (158, 276), (226, 277), (192, 268))) + "</g>"
    + "<g id='sise'><g transform='translate(160 206) rotate(-8)'><path d='M-46,-19 H26 Q40,-17 46,-8 H60 V8 H46 Q40,17 26,19 H-46 Q-53,19 -53,12 V-12 Q-53,-19 -46,-19 Z' fill='#cfeeff' fill-opacity='.65' stroke='#fff' stroke-width='2.5'/><rect x='60' y='-9' width='10' height='18' rx='2' fill='#3f7fd0'/><path d='M-50,-5 H36 Q32,14 24,16 H-45 Q-50,16 -50,11 Z' fill='#5fb4ee' opacity='.7'/><path d='M-40,-12 H18' stroke='#fff' stroke-width='3' stroke-linecap='round' opacity='.8'/></g></g>"
    + grup("isinlar", "".join(isin(f"i{i}", [a, b, _od], "#fff1a8", 2.6, gizli=False, ok=.5) for i, (a, b) in enumerate((((60, 90), (131, 206)), ((84, 82), (160, 206)), ((108, 74), (187, 203))))))
    + grup("parilti", f"<circle cx='{_od[0]}' cy='{_od[1]}' r='9' fill='#fff' opacity='.9'/><circle cx='{_od[0]}' cy='{_od[1]}' r='16' fill='#ffd166' opacity='.45'/>")
    + grup("duman", "<g class='iz-yavas'>" + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#d5d9e6' opacity='.7'/>" for x, y, r in ((198, 216, 8), (208, 198, 11), (200, 176, 14), (212, 152, 16))) + "</g>")
    + grup("alev", "<g transform='translate(192 276) scale(.8) translate(-248 -262)'><g class='iz-kipir'><path d='M224,262 Q222,238 236,226 Q236,238 244,234 Q242,214 256,200 Q256,220 268,230 Q276,242 272,262 Z' fill='#ff7a2f'/><path d='M234,262 Q232,246 244,240 Q246,248 252,238 Q262,248 262,262 Z' fill='#ffd84d'/></g></g>")
    + grup("obur", "<g transform='translate(160 -186)'><rect x='34' y='214' width='196' height='70' rx='14' fill='#1b2340' opacity='.9'/><path d='M54,232 H80 L77,266 H57 Z' fill='#cfeeff' fill-opacity='.5' stroke='#fff' stroke-width='2'/><ellipse cx='122' cy='252' rx='19' ry='11' fill='#7ecb8f' fill-opacity='.7' stroke='#fff' stroke-width='2'/><path d='M172,236 q14,8 28,0 l6,30 q-20,8 -40,0 Z' fill='#e9f1fb' fill-opacity='.55' stroke='#fff' stroke-width='2'/></g>")
    + yazi("l-obur", 292, 94, ["bardak · şişe tabanı · poşet"], boy=11.5, kalin=False)
    + grup("cop", "<g transform='translate(330 236)'><path d='M-20,-22 H20 L16,34 H-16 Z' fill='#2f9e6e' stroke='#fff' stroke-width='2'/><rect x='-24' y='-30' width='48' height='9' rx='3' fill='#2f9e6e' stroke='#fff' stroke-width='2'/><path d='M-7,-12 L-5,24 M7,-12 L5,24' stroke='#fff' stroke-width='2.5'/></g>"))

IZLE = {
    "baslik": "Işığı toplayan ve dağıtan camlar",
    "hap": [{"i": 2, "c": "İnce kenarlı mercek ışığı {toplar|dağıtır}."},
            {"i": 5, "c": "Doğaya atılan su dolu şişe ışığı toplayıp {yangın|gökkuşağı} çıkarabilir."}],
    "bolumler": [
        {"baslik": "Mercek nedir?", "sahne": MERCEK, "adimlar": [
            {"s": "Mercek, cam ya da sert plastikten yapılan saydam bir cisimdir. En az bir yüzeyi küreseldir, yani top gibi kavislidir.", "vurgu": ["mercek"], "isaret": "mercek"},
            {"s": "Adı, Latince mercimek kelimesinden gelir. Bu merceğin şekli de mercimeğe benzer.", "ac": ["mercimek", "l-mercimek"], "vurgu": ["mercimek"], "isaret": "l-mercimek"},
            {"s": "Merceğin ortasından yatay geçtiği kabul edilen çizgiye asal eksen denir.", "kapa": ["mercimek", "l-mercimek"], "ac": ["eksen", "l-eksen"], "vurgu": ["eksen", "l-eksen"], "isaret": "l-eksen"},
            {"s": "Asal eksenin üzerinde, merceğin tam ortasındaki nokta optik merkezdir. O harfiyle gösterilir.", "ac": ["n-o", "n-ust", "n-alt", "l-o"], "vurgu": ["n-o", "l-o"], "isaret": "l-o"},
            {"s": "Optik merkezden geçen ışın kırılmaz, dümdüz devam eder.", "kapa": ["n-ust", "n-alt", "l-o", "l-eksen"], "ac": ["isin-orta"], "vurgu": ["isin-orta"], "isaret": "isin-orta"},
            {"s": "Öbür ışınlar iki kez kırılır: Biri merceğe girerken, biri mercekten çıkarken.", "ac": ["isin-ust", "isin-alt", "halka"], "vurgu": ["halka"], "isaret": "halka"},
            {"s": "Akılda kalsın: Mercekler saydamdır ve ışığı kırar.", "kapa": ["halka"], "isaret": None}],
         "ozet": [0, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Merceğin optik merkezine dokun.", "hedef": "n-o", "dokun": ["n-o", "n-ust", "n-alt"]},
         "sor": {"soru": "Mercekten hiç kırılmadan geçen ışına dokun.", "hedef": "isin-orta", "ad": "Optik merkezden geçen ışın", "ipucu": "Dümdüz devam eden ışından söz eden cümleyi hatırla."}},
        {"baslik": "İnce kenarlı mercek", "sahne": INCE, "adimlar": [
            {"s": "Ortası kalın, kenarları ince olan merceğe ince kenarlı mercek denir. Öbür adı yakınsak mercektir.", "ac": ["l-ad"], "vurgu": ["mercek", "l-ad"], "isaret": "mercek"},
            {"s": "Çizimlerde kısaca böyle, çift taraflı okla gösterilir.", "ac": ["simge", "l-simge"], "vurgu": ["simge"], "isaret": "l-simge"},
            {"s": "Asal eksene paralel ışınlar gönderelim. Mercek onları kırar ve bir noktada toplar.", "ac": ["isinlar"], "vurgu": ["isinlar"], "isaret": "mercek"},
            {"s": "Işınların toplandığı noktaya odak noktası denir. F harfiyle gösterilir.", "ac": ["n-f", "l-f"], "vurgu": ["n-f", "l-f"], "isaret": "l-f"},
            {"s": "Odak noktasının optik merkeze olan uzaklığına odak uzaklığı denir.", "ac": ["olcu", "l-olcu"], "vurgu": ["olcu", "l-olcu"], "isaret": "l-olcu"},
            {"s": "Bu merceğe yakın duran cisim büyük ve düz görünür. Büyüteçte ve okuma gözlüğünde ince kenarlı mercek kullanılır.", "kapa": ["l-ad", "l-simge", "l-f", "l-olcu", "olcu", "simge"], "ac": ["buy", "l-buy"], "vurgu": ["l-buy"], "isaret": "l-buy"},
            {"s": "Akılda kalsın: İnce kenarlı mercek ışığı toplar.", "kapa": ["buy", "l-buy"], "isaret": "mercek"}],
         "ozet": [0, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Işınlar hangi noktada toplandı? Dokun.", "hedef": "n-f", "dokun": ["n-f", "n-o"], "gizle": ["l-o"]},
         "sor": {"soru": "Büyüteçle yakındaki böceğe bakınca onu nasıl görürüz?", "secenekler": ["Küçük ve ters", "Büyük ve düz"], "dogru": 1, "ipucu": "Yaprağın üstündeki böceğe baktığımız sahneyi hatırla."}},
        {"baslik": "Kalın kenarlı mercek", "sahne": KALIN, "adimlar": [
            {"s": "Ortası ince, kenarları kalın olan merceğe kalın kenarlı mercek denir. Öbür adı ıraksak mercektir.", "ac": ["l-ad"], "vurgu": ["mercek", "l-ad"], "isaret": "mercek"},
            {"s": "Çizimlerde uçları içe dönük, çift taraflı okla gösterilir.", "ac": ["simge", "l-simge"], "vurgu": ["simge"], "isaret": "l-simge"},
            {"s": "Yine paralel ışınlar gönderelim. Bu kez ışınlar birbirinden uzaklaşır, yani dağılır.", "ac": ["isinlar"], "vurgu": ["isinlar"], "isaret": "mercek", "kapa": ["simge", "l-simge"]},
            {"s": "Kırılan ışınları geriye doğru uzatalım. Uzantılar tek bir noktada kesişir. Bu nokta, kalın kenarlı merceğin odak noktasıdır.", "ac": ["uzanti", "n-f", "l-f", "e-fc"], "vurgu": ["n-f", "l-f"], "isaret": "l-f"},
            {"s": "Kalın kenarlı mercekle cisimler olduğundan küçük görülebilir. Dış kapı dürbünü bu sayede geniş bir alanı gösterir.", "kapa": ["l-ad", "l-simge", "l-f", "e-fc", "simge"], "ac": ["kapi", "l-kapi"], "vurgu": ["l-kapi"], "isaret": "l-kapi"},
            {"s": "Uzağı görmekte zorlananların gözlüğünde de kalın kenarlı mercek bulunur.", "kapa": ["kapi", "l-kapi"], "ac": ["gozluk", "l-gozluk"], "vurgu": ["gozluk"], "isaret": "gozluk"},
            {"s": "Akılda kalsın: Kalın kenarlı mercek ışığı dağıtır.", "kapa": ["gozluk", "l-gozluk"], "isaret": "mercek"}],
         "ozet": [0, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Beyaz kesikli çizgiler hangi noktada kesişti? Dokun.", "hedef": "n-f", "dokun": ["n-f", "n-o"], "gizle": ["l-o"]},
         "sor": {"soru": "Dış kapı dürbününden bakınca dışarısı nasıl görünür?", "secenekler": ["Olduğundan büyük", "Olduğundan küçük"], "dogru": 1, "ipucu": "Kapı dürbününden söz eden cümleleri hatırla."}},
        {"baslik": "Ormandaki şişe", "sahne": ORMAN, "adimlar": [
            {"s": "Biri ormana bir şişe atmış. Şişenin içinde su var.", "vurgu": ["sise"], "isaret": "sise"},
            {"s": "Su dolu şişe, ince kenarlı mercek gibi davranır.", "vurgu": ["sise"], "isaret": "sise"},
            {"s": "Güneş ışınları şişeden geçerken kırılır ve bir noktada toplanır.", "ac": ["isinlar", "parilti"], "vurgu": ["parilti"], "isaret": "parilti"},
            {"s": "Işığın toplandığı yerdeki kuru otlar tutuşabilir. Orman yangınları böyle de çıkabilir.", "ac": ["duman", "alev"], "vurgu": ["alev"], "isaret": "alev"},
            {"s": "Cam bardak, şişe tabanı ve su dolu şeffaf poşet de aynı tehlikeyi oluşturur.", "ac": ["obur", "l-obur"], "vurgu": ["obur"], "isaret": "obur"},
            {"s": "Akılda kalsın: Çöpünü doğaya bırakma. Çevreni temiz tutarak ormanı korursun.", "kapa": ["alev", "duman", "isinlar", "parilti", "obur", "l-obur", "sise"], "ac": ["cop"], "vurgu": ["cop"], "isaret": "cop"}],
         "ozet": [1, 2, 3, 5],
         "sor": {"soru": "Bunlardan hangisi ormanda aynı tehlikeyi oluşturur?", "secenekler": ["Su dolu şeffaf poşet", "Tahta kaşık"], "dogru": 0, "ipucu": "Şişeye benzeyen öbür çöpleri saydığımız cümleyi hatırla."}},
    ],
    "kartlar": {
        "Mercek": {"bolum": 0, "kadar": 1, "vurgu": ["mercek"], "klip": [0, 2]},
        "Optik Merkez": {"bolum": 0, "kadar": 4, "vurgu": ["n-o", "l-o"], "klip": [2, 5]},
        "İnce Kenarlı Mercek": {"bolum": 1, "kadar": 3, "vurgu": ["mercek", "l-ad"], "klip": [0, 3]},
        "Odak Noktası": {"bolum": 1, "kadar": 4, "vurgu": ["n-f", "l-f"], "klip": [2, 4]},
        "Odak Uzaklığı": {"bolum": 1, "kadar": 5, "vurgu": ["olcu", "l-olcu"], "klip": [3, 5]},
        "Kalın Kenarlı Mercek": {"bolum": 2, "kadar": 3, "vurgu": ["mercek", "l-ad"], "klip": [0, 4]},
        "Mercek Gibi Davranan Şişe": {"bolum": 3, "kadar": 3, "vurgu": ["sise", "parilti"], "klip": [1, 4]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
