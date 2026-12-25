# Fen u5k10 — Karışımların Ayrılması · İzle verisi (2. kitap s. 89–95)
# Kaynak: deniz suyundan tuz, Eylül s. 89; yöntem seçimi, özellik farkları s. 90; kum-su, kepek-un s. 91; damıtma imbiği, Câbir bin Hayyân s. 93;
# buharlaştırma, ayırma hunisi, damıtma, "çözünmüş katıda süzme kullanılamaz", eleme-süzme-mıknatıs hatırlatması s. 94.
# DİKKAT, kitapta çelişki (s. 94): önce "yoğunluğu büyük olan altta kalır", sonra "yoğunluğu küçük olan sıvı ayrı kaba aktarılınca musluk kapatılır" diyor.
# Musluk altta olduğu için önce yoğunluğu BÜYÜK olan (su) akar; anlatım doğrusunu söyler.
# Kitap dışı: demir tozu-kum örneği; alkolün sudan önce kaynaması (kitap alkol-su karışımını s. 94'te soru olarak veriyor). Kum ve kepek taneleri büyütülmüş çizilir.
import os, random, runpy

Y = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_b3.py"))
svg, T, g, yazi, afin, beher, kart, alev, termo, SARI, SOLUK, CAM, SU = (Y[k] for k in "svg T g yazi afin beher kart alev termo SARI SOLUK CAM SU".split())

# ---------- 1. bölüm: üç düzenek ----------
PX = (14, 140, 266)   # üç panelin sol kenarı (genişlik 120)


def _huni(cx, kum):
    return (f"<path d='M{cx - 42} 78 H{cx + 42} L{cx + 7} 126 V148 H{cx - 7} V126Z' fill='#dfe6ff' fill-opacity='.35' stroke='{CAM}' stroke-width='2.5'/><path d='M{cx - 32} 84 H{cx + 32} L{cx} 122Z' fill='#fbf6e6'/>"
            + kum + beher(cx - 34, 168, 68, 56, 30))


_kum = "".join(f"<circle cx='{74 + dx}' cy='{y}' r='4' fill='#d39a57' stroke='#8e5f2a' stroke-width='.8'/>" for dx, y in ((-18, 90), (-9, 91), (0, 90), (9, 91), (18, 90), (-12, 98), (-3, 99), (6, 98), (13, 98), (-5, 107), (4, 107)))
_kepek = "".join(afin(f"<path d='M{x - 7} {y} Q{x} {y - 6} {x + 7} {y} Q{x} {y + 5} {x - 7} {y}Z' fill='#b9783a' transform='rotate({i * 40} {x} {y})'/>", 0, 0, 0, -44) for i, (x, y) in enumerate(((168, 118), (184, 114), (200, 118), (216, 114), (232, 118), (192, 106), (212, 104))))
_un = "".join(afin(f"<circle cx='{x}' cy='{y}' r='2.4' fill='#fff'/>", 0, 78 + i % 5 * 3, 0, -34) for i, (x, y) in enumerate((164 + (k * 13) % 74, 116 + (k * 7) % 8) for k in range(26)))
_demir = "".join(afin(f"<rect x='{x}' y='{y}' width='8' height='5' rx='1' fill='#8c97ad' stroke='#dfe6ff' stroke-width='.6'/>", round((x - 322) * -.35, 1), 128 - y + (i % 2) * 5) for i, (x, y) in enumerate(((290, 206), (302, 198), (314, 208), (326, 199), (338, 207), (350, 200), (308, 212), (332, 212))))
_kum2 = "".join(f"<circle cx='{288 + (i * 11) % 76}' cy='{204 + (i * 5) % 14}' r='3.4' fill='#d39a57' stroke='#8e5f2a' stroke-width='.7'/>" for i in range(18))
_tuzlu = "".join(afin(f"<circle cx='{74 + dx}' cy='{y}' r='2.6' fill='#fff'/>", dx2, 112) for dx, y, dx2 in ((-14, 90, -8), (-4, 88, 0), (7, 90, 6), (15, 92, 8), (-8, 98, -10), (2, 98, 2), (9, 97, 10), (-2, 106, -4)))
S1 = svg("Karışımın farklı özelliğini bul",
    g("p-suz", kart(PX[0], 52, 120, 184) + _huni(74, g("kum", _kum, False)) + g("damla", "<g class='iz-damla'>" + "".join(f"<circle class='dm' cx='74' cy='150' r='3' fill='{SU}' style='--dx:0px;--dy:22px'/>" for _ in range(3)) + "</g>", False))
    + g("p-ele", kart(PX[1], 52, 120, 184) + g("kpk", _kepek, False) + g("un", _un, False)
        + f"<path d='M156 92 V124 H244 V92' fill='none' stroke='{CAM}' stroke-width='4'/><path d='M156 124 H244' stroke='#9fb0e0' stroke-width='4' stroke-dasharray='4 3'/>" + "<path d='M160 212 H240 L234 224 H166Z' fill='#5f6b7a'/>")
    + g("p-mik", kart(PX[2], 52, 120, 184) + "<path d='M274 208 H378 L370 228 H282Z' fill='#5f6b7a'/>" + _kum2 + g("dmr", _demir, False)
        + "<path d='M300 118 V92 A24 24 0 0 1 348 92 V118 H334 V92 A10 10 0 0 0 314 92 V118Z' fill='#e5484d'/><rect x='300' y='110' width='14' height='14' fill='#fff'/><rect x='334' y='110' width='14' height='14' fill='#fff'/>")
    + g("tuzsu", _tuzlu)
    + yazi("l-suz", 74, 256, ["süzme", "kum-su"], 14) + yazi("l-ele", 200, 256, ["eleme", "kepek-un"], 14) + yazi("l-mik", 326, 256, "mıknatıs", 14)
    + yazi("l-tz", 74, 256, ["tuz-su", "ayrılmadı"], 14, "#ff9f7d")
    + yazi("t-soru", 200, 34, "Hangi özellik farklı?", 18, SARI)
    + g("ozel", "".join(kart(80, 66 + i * 42, 240, 34) + T(200, 89 + i * 42, s, 15.5) for i, s in enumerate(("tanecik boyutu", "çözünürlük", "yoğunluk", "kaynama noktası")))))

# ---------- 2. bölüm: buharlaştırma ----------
_r, _coz = random.Random(9), []
while len(_coz) < 24:
    _p = (round(_r.uniform(132, 260), 1), round(_r.uniform(132, 200), 1))
    if all((_p[0] - a) ** 2 + (_p[1] - b) ** 2 > 150 for a, b in _coz): _coz.append(_p)
_tane = [(140 + i * 8, 203) for i in range(15)] + [(152 + i * 8, 196) for i in range(12)] + [(176 + i * 8, 189) for i in range(6)]
S2 = svg("Tuzlu suyun buharlaştırılması",
    g("deniz", "<path d='M0 190 Q50 174 100 190 T200 190 T300 190 T400 190 V300 H0Z' fill='#2f7fc4'/><path d='M0 216 Q50 202 100 216 T200 216 T300 216 T400 216 V300 H0Z' fill='#2468a8'/><circle cx='330' cy='70' r='28' fill='#ffd166'/>"
        "<path d='M60 176 L96 120 L132 176Z' fill='#fff'/><path d='M78 176 L96 140 L118 176Z' fill='#e3e8f7'/>" + T(200, 60, "Deniz suyundan tuz", 18) + T(96, 108, "?", 26, SARI))
    + g("duz", f"<g id='sivi'><rect class='iz-afin' x='0' y='0' width='1' height='1' fill='{SU}' fill-opacity='.6' style='--a:matrix(148,0,0,86,126,126);--b:matrix(148,0,0,44,126,168)'/></g>"
        + g("sivi2", f"<rect x='126' y='190' width='148' height='22' fill='{SU}' fill-opacity='.6'/>")
        + g("tuz", "".join(afin(f"<rect x='{x}' y='{y}' width='6.5' height='6.5' rx='1' fill='#fff'/>", 0, round((200 - y) * .5, 1)) for x, y in _coz), False)
        + g("tuz2", "".join(f"<rect x='{x}' y='{y}' width='6.5' height='6.5' rx='1' fill='#fff' stroke='#b9c4e6' stroke-width='.6'/>" for x, y in _tane))
        + f"<path d='M124 104 V212 H276 V104' fill='none' stroke='{CAM}' stroke-width='4' stroke-linecap='round'/><path d='M110 218 H290 M126 218 V276 M274 218 V276' stroke='#8c97ad' stroke-width='5' stroke-linecap='round'/>")
    + g("ates", alev(180, 268, 1.2) + alev(200, 272, 1.4) + alev(220, 268, 1.2))
    + g("buhar", "".join(f"<path class='iz-dalga' d='M{x} 116 q-9 -13 0 -26 q9 -13 0 -26 q-9 -13 0 -22' stroke='#e8f3ff' stroke-width='6' fill='none' stroke-linecap='round' opacity='.75'/>" for x in (152, 184, 216, 248)))
    + yazi("l-su", 330, 78, ["su buharı", "uçar"], 15, "#8cc4ff") + yazi("l-tuz", 336, 200, ["tuz", "kalır"], 15, "#fff") + yazi("t-bu", 200, 28, "BUHARLAŞTIRMA", 18, SARI) + yazi("l-cz", 58, 160, ["tuz suda", "çözünmüş"], 14, SOLUK))

# ---------- 3. bölüm: ayırma hunisi ----------
_HUNI = "M136 58 H224 Q252 116 192 172 V214 H168 V172 Q108 116 136 58Z"


def _dilim(y1, y2):
    """Huninin y1–y2 arasındaki sıvısı (kenar eğrisi noktalarla izlenir; kırpma kullanılmaz, dokunma testi gerçek kenarı görsün)."""
    def x(y):   # sağ kenar: (224,58) → denetim (252,116) → (192,172) eğrisi, sonra 24 birimlik boru
        if y >= 172: return 12
        t = min((k / 400 for k in range(401)), key=lambda k: abs((1 - k) ** 2 * 58 + 2 * k * (1 - k) * 116 + k * k * 172 - y))
        return round((1 - t) ** 2 * 224 + 2 * t * (1 - t) * 252 + t * t * 192 - 180, 1)
    Y_ = [y for y in range(y1, y2, 6)] + [y2]
    return "M" + " L".join(f"{180 + x(y)} {y}" for y in Y_) + " L" + " L".join(f"{180 - x(y)} {y}" for y in reversed(Y_)) + "Z"


S3 = svg("Ayırma hunisi",
    g("bardak", beher(122, 74, 116, 150, 0) + f"<rect x='124' y='148' width='112' height='70' fill='{SU}' fill-opacity='.75'/><rect x='124' y='102' width='112' height='46' fill='#f2c14e'/>", False)
    + g("huni",
        f"<g id='su'><path d='{_dilim(118, 198)}' fill='{SU}' fill-opacity='.9'/></g><g id='yag'><path d='{_dilim(70, 118)}' fill='#f2c14e'/></g>"
        + g("yag2", f"<path d='{_dilim(130, 198)}' fill='#f2c14e'/>")
        + f"<path d='{_HUNI}' fill='none' stroke='{CAM}' stroke-width='4'/><path d='M180 20 V52' stroke='none'/>"
        "<g id='musluk'><rect x='160' y='192' width='40' height='13' rx='4' fill='#ff7a4d'/><rect class='kol' x='196' y='195' width='26' height='7' rx='3' fill='#ff7a4d'/></g>" + beher(130, 238, 100, 52, 0))
    + g("akan", f"<path class='iz-akis' d='M180 214 V284' stroke='{SU}' stroke-width='7'/>")
    + g("kapsu", f"<rect x='132' y='254' width='96' height='34' rx='5' fill='{SU}' fill-opacity='.8'/>")
    + yazi("l-yag", 262, 92, ["zeytinyağı", "yoğunluğu küçük"], 14, "#f2c14e", "start") + yazi("l-suu", 262, 176, ["su", "yoğunluğu büyük"], 14, "#8cc4ff", "start")
    + yazi("l-mus", 70, 196, ["musluk"], 15, "#ff9f7d") + yazi("t-hu", 180, 34, "AYIRMA HUNİSİ", 18, SARI))

# ---------- 4. bölüm: damıtma ----------
S4 = svg("Damıtma düzeneği",
    g("balon", f"<path d='M78 92 H102 V136 A46 46 0 1 1 78 136Z' fill='{SU}' fill-opacity='.18' stroke='{CAM}' stroke-width='3'/><path d='M46 178 A46 46 0 0 0 134 178Z' fill='{SU}' fill-opacity='.75'/>"
        + g("alk1", "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='#ffb3d1'/>" for x, y in ((62, 188), (78, 198), (94, 186), (108, 198), (120, 186), (70, 210), (90, 212), (106, 212))), False), False)
    + g("sogutucu", "<path d='M150 106 L268 168' stroke='#2a6fb0' stroke-width='34' stroke-linecap='round'/><path d='M150 106 L268 168' stroke='#7fc1f2' stroke-width='28' stroke-linecap='round' opacity='.55'/>", False)
    + f"<path d='M100 86 L286 178 V206' stroke='{CAM}' stroke-width='9' fill='none' stroke-linejoin='round'/><path d='M100 86 L286 178 V206' stroke='#1b2340' stroke-width='4' fill='none' stroke-linejoin='round'/><rect x='72' y='78' width='36' height='16' rx='4' fill='#b98a56'/>"
    + g("toplama", "<rect x='250' y='212' width='72' height='62' fill='#fff' fill-opacity='0'/>" + beher(250, 212, 72, 62, 0), False)
    + g("alk2", "<rect x='253' y='240' width='66' height='31' rx='5' fill='#ffb3d1' fill-opacity='.85'/>")
    + "<path d='M52 236 H128' stroke='#8c97ad' stroke-width='5' stroke-linecap='round'/>" + g("ates", alev(80, 274, .9) + alev(98, 276, 1.05))
    + "<g transform='translate(90 26) scale(.75)'>" + termo(0, 0, 40, "#ff5d5d") + "</g>"
    + "<path id='y-b' d='M90 170 V92 L286 178 V204' fill='none' stroke='none'/>"
    + g("buhar", "<circle r='8' fill='#ffb3d1' opacity='.85'/><circle cx='-9' cy='6' r='6' fill='#ffb3d1' opacity='.7'/><circle cx='9' cy='7' r='5' fill='#ffb3d1' opacity='.7'/>", ek=" transform='translate(90 170)'")
    + g("damla", "<g class='iz-damla'>" + "".join("<circle class='dm' cx='286' cy='208' r='4' fill='#ffb3d1' style='--dx:0px;--dy:30px'/>" for _ in range(3)) + "</g>")
    + yazi("l-ka", 192, 200, ["alkol + su"], 14, "#fff") + yazi("l-kay", 192, 224, ["alkol önce", "kaynar"], 14, "#ffb3d1")
    + yazi("l-sog", 262, 112, ["soğuk boru", "buhar → sıvı"], 14, "#8cc4ff", "start") + yazi("l-alk", 352, 236, ["alkol"], 15, "#ffb3d1") + yazi("l-kalan", 188, 250, ["su balonda kalır"], 14, "#8cc4ff")
    + yazi("t-da", 262, 36, "DAMITMA", 18, SARI)
    + g("petrol", "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
        "<rect x='40' y='92' width='74' height='96' rx='8' fill='#3b3b44' stroke='#8c97ad' stroke-width='3'/><path d='M40 122 H114 M40 158 H114' stroke='#8c97ad' stroke-width='3'/>" + T(77, 214, "ham petrol", 15)
        + f"<path d='M136 140 H178 M168 130 L180 140 L168 150' stroke='{SARI}' stroke-width='4' fill='none' stroke-linecap='round'/>" + T(157, 116, "damıtma", 13, SARI)
        + kart(204, 92, 160, 40) + T(284, 118, "benzin", 16) + kart(204, 144, 160, 40) + T(284, 170, "mazot", 16)
        + T(200, 260, "Damıtma imbiği: Câbir bin Hayyân'ın eseri", 14.5, SOLUK)))

IZLE = {
    "baslik": "Karışanları geri ayıralım",
    "hap": [{"i": 4, "c": "Ayırma hunisinde yoğunluğu büyük olan sıvı {altta|üstte} kalır."},
            {"i": 5, "c": "Damıtma, sıvıları {kaynama noktası|tanecik boyutu} farkıyla ayırır."}],
    "bolumler": [
        {"baslik": "Önce farkı bul", "sahne": S1, "bas": {"ac": ["t-soru"]},
         "adimlar": [
             {"s": "Karışımlar fiziksel yollarla ayrılır. Yöntemi seçmek için maddelerin hangi özelliği farklı, ona bakarız.", "ac": ["ozel"], "vurgu": ["t-soru"], "isaret": "t-soru"},
             {"s": "Kum suda çözünmez. Kum ile suyu süzeriz: su geçer, kum süzgeçte kalır.", "kapa": ["ozel"], "ac": ["p-suz", "l-suz"], "vurgu": ["kum", "l-suz"], "isaret": "l-suz"},
             {"s": "Kepekli unda tanecik boyutları farklıdır. Eleriz: un geçer, kepek elekte kalır.", "ac": ["p-ele", "l-ele"], "sinif": {"kpk": "+b", "un": "+b"}, "vurgu": ["l-ele"], "isaret": "l-ele"},
             {"s": "Demir tozu kuma karıştıysa mıknatıs kullanırız. Mıknatıs demiri çeker, kum yerinde kalır.", "ac": ["p-mik", "l-mik"], "sinif": {"dmr": "+b"}, "vurgu": ["dmr", "l-mik"], "isaret": "l-mik"},
             {"s": "Peki tuzlu suyu süzsek? Tuz suda çözünmüştür, suyla birlikte süzgeçten geçer.", "kapa": ["kum", "l-suz"], "ac": ["tuzsu", "l-tz"], "sinif": {"tuzsu": "+b"}, "vurgu": ["l-tz"], "isaret": "l-tz"},
             {"s": "Öyleyse tuzlu su için başka bir yol gerekir. Onu birazdan göreceğiz.", "vurgu": ["tuzsu"], "isaret": "p-suz"},
             {"s": "Akılda kalsın: Önce maddelerin farkını bul, sonra yöntemi seç.", "vurgu": ["t-soru"], "isaret": "t-soru"}],
         "ozet": [0, 1, 4, 6],
         "sor": {"soru": "Çakıl ile un karışmış. Hangisini kullanırsın?", "secenekler": ["Mıknatıs", "Elek"], "dogru": 1, "ipucu": "Tanecik boyutundan söz eden cümleyi hatırla."}},
        {"baslik": "Tuzlu sudan tuz", "sahne": S2, "bas": {"ac": ["deniz"], "kapa": ["duz"]},
         "adimlar": [
             {"s": "Eylül merak ediyor: Deniz suyundan tuz nasıl elde edilir?", "isaret": None},
             {"s": "Tuz, deniz suyunda çözünmüştür. Süzemeyiz ama suyu uzaklaştırabiliriz.", "kapa": ["deniz"], "ac": ["duz", "l-cz"], "vurgu": ["tuz"], "isaret": "l-cz"},
             {"s": "Kabı ısıtalım. Su buharlaşır ve havaya karışır, tuz ise buharlaşmaz.", "kapa": ["l-cz"], "ac": ["ates", "buhar", "l-su"], "sinif": {"sivi": "+b", "tuz": "+b"}, "vurgu": ["l-su"], "isaret": "l-su"},
             {"s": "Su azaldıkça tuz taneleri dibe çöker.", "kapa": ["sivi", "tuz"], "ac": ["sivi2", "tuz2"], "vurgu": ["tuz2"], "isaret": "tuz2"},
             {"s": "Su bitti, kapta yalnız tuz kaldı. Bu yönteme buharlaştırma denir.", "kapa": ["sivi2", "buhar", "ates", "l-su"], "ac": ["l-tuz", "t-bu"], "vurgu": ["tuz2", "l-tuz"], "isaret": "l-tuz"},
             {"s": "Buharlaştırma, bir sıvıda çözünmüş katıyı elde etmek için kullanılır.", "kapa": ["l-tuz"], "vurgu": ["t-bu"], "isaret": "t-bu"},
             {"s": "Akılda kalsın: Katı-sıvı çözeltileri buharlaştırma ile ayrılır.", "vurgu": ["t-bu"], "isaret": "t-bu"}],
         "ozet": [1, 2, 4, 6],
         "ara": {"sonra": 3, "soru": "Kaptan hiç ayrılmayacak madde hangisi? Dokun.", "hedef": "tuz2", "dokun": ["tuz2", "buhar"]},
         "sor": {"soru": "Bu yöntemin sonunda suya ne oldu?", "secenekler": ["Havaya karıştı", "Kabın dibinde kaldı"], "dogru": 0, "ipucu": "Kabı ısıttığımız anı hatırla."}},
        {"baslik": "Zeytinyağı ile su", "sahne": S3, "bas": {"kapa": ["huni"]},
         "adimlar": [
             {"s": "Zeytinyağı suda çözünmez. İkisini aynı kaba koyunca iki ayrı tabaka oluşur.", "vurgu": ["bardak"], "isaret": "bardak"},
             {"s": "Bu karışımı ayırma hunisine dökelim. Bu huninin altında bir musluk vardır.", "kapa": ["bardak"], "ac": ["huni", "l-mus", "t-hu"], "vurgu": ["musluk", "l-mus"], "isaret": "l-mus"},
             {"s": "Yoğunluğu küçük olan zeytinyağı üstte, yoğunluğu büyük olan su altta kalır.", "kapa": ["l-mus"], "ac": ["l-yag", "l-suu"], "vurgu": ["l-yag", "l-suu"], "isaret": "l-suu"},
             {"s": "Musluğu açalım. Önce alttaki su akar.", "kapa": ["l-yag", "l-suu"], "ac": ["akan", "kapsu"], "vurgu": ["musluk"], "isaret": "akan"},
             {"s": "Su bitince musluğu kapatırız. Zeytinyağı hunide kalır.", "kapa": ["akan", "su", "yag"], "ac": ["yag2"], "vurgu": ["yag2", "kapsu"], "isaret": "yag2"},
             {"s": "İki sıvı ayrıldı. Bunu yoğunluk farkı sayesinde yaptık.", "vurgu": ["kapsu", "yag2"], "isaret": "kapsu"},
             {"s": "Akılda kalsın: Ayırma hunisi, birbiri içinde çözünmeyen sıvıları ayırır.", "vurgu": ["t-hu"], "isaret": "t-hu"}],
         "ozet": [0, 2, 3, 6],
         "ara": {"sonra": 2, "soru": "Yoğunluğu büyük olan sıvı hangisi? Dokun.", "hedef": "su", "dokun": ["yag", "su"]},
         "sor": {"soru": "Hunide yoğunlukları farklı iki sıvı var. Musluk açılınca önce hangisi akar?", "secenekler": ["Yoğunluğu küçük olan", "Yoğunluğu büyük olan"], "dogru": 1, "ipucu": "Üstte ve altta kalan sıvılardan söz eden cümleyi hatırla."}},
        {"baslik": "Damıtma", "sahne": S4,
         "adimlar": [
             {"s": "Alkol suda çözünür. Tabaka oluşmaz, bu yüzden ayırma hunisi işe yaramaz.", "ac": ["l-ka"], "vurgu": ["l-ka"], "isaret": "balon"},
             {"s": "Ama kaynama noktaları farklıdır. Isıtınca kaynama noktası düşük olan alkol önce kaynar ve buharlaşır.", "ac": ["ates", "buhar", "l-kay"], "vurgu": ["l-kay"], "isaret": "l-kay"},
             {"s": "Buhar soğuk borudan geçerken soğur ve yeniden sıvı olur.", "ac": ["l-sog"], "yol": {"n": "buhar", "p": ["y-b"]}, "vurgu": ["l-sog"], "isaret": "l-sog", "sure": 5000},
             {"s": "Alkol öteki kapta birikir, su balonda kalır. Bu yönteme damıtma denir.", "kapa": ["buhar", "alk1", "l-ka", "l-kay"], "ac": ["damla", "alk2", "l-alk", "l-kalan", "t-da"], "vurgu": ["alk2", "l-alk", "t-da"], "isaret": "l-alk"},
             {"s": "Ham petrolden benzin ve mazot da damıtmayla elde edilir. Damıtma imbiği, Câbir bin Hayyân'ın eseridir.", "ac": ["petrol"], "isaret": None},
             {"s": "Akılda kalsın: Damıtma, sıvı-sıvı çözeltilerini kaynama noktası farkıyla ayırır.", "kapa": ["petrol", "damla", "ates", "l-alk", "l-kalan"], "vurgu": ["t-da"], "isaret": "t-da"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 2, "soru": "Buhar nerede yeniden sıvı oldu? Dokun.", "hedef": "sogutucu", "dokun": ["balon", "sogutucu", "toplama"], "gizle": ["buhar"]},
         "sor": {"soru": "Buharlaştırmada sıvı uçup gider. Damıtmada sıvıya ne olur?", "secenekler": ["Başka bir kapta toplanır", "O da havaya karışır"], "dogru": 0, "ipucu": "Soğuk borudan söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Yöntem Seçimi": {"bolum": 0, "kadar": 1, "vurgu": ["t-soru"], "klip": [0, 2]},
        "Süzme, Eleme, Mıknatıs": {"bolum": 0, "kadar": 4, "vurgu": ["l-suz", "l-ele", "l-mik"], "klip": [1, 5]},
        "Buharlaştırma": {"bolum": 1, "kadar": 4, "vurgu": ["l-su", "tuz2"], "klip": [1, 6]},
        "Ayırma Hunisi": {"bolum": 2, "kadar": 3, "vurgu": ["l-yag", "l-suu"], "klip": [1, 6]},
        "Damıtma": {"bolum": 3, "kadar": 4, "vurgu": ["l-alk", "l-sog"], "klip": [1, 5]},
    },
}
