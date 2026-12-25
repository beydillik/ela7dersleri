# Fen 2. dönem u6k3 — Elektriklenme Çeşitleri ve Elektroskop · İzle verisi (2. kitap s. 116–121)
# Kaynak: s. 116–117 (plastik çubuk–yün, cam çubuk–ipek, zıt yükler çeker), s. 118 (dokunma, aynı yükler iter, nötr cisimler), s. 119 (etki ile elektriklenme, elektroskobun tanımı), s. 121 (kalem–kâğıt).
# Kitap dışı: elektroskobun topuzu ve yaprakları, yaprakların açılıp kapanması (kitap yalnız ne işe yaradığını yazıyor); yüklü plastik kalemin negatif gösterilmesi (yüne sürtülen plastik çubuk gibi, s. 116). Asılı toplarda ve çekme sahnesinde yalnız fazla yük çizildi.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_u6.py")).items() if not k.startswith("__")})
IPEK = dict(renk="#b04a78", cizgi="#f3a9c8", orgu=False)

# ---------- 1. sürtünme ----------
# çubuk (200, 131) merkezli ve kumaşa değiyor; sürtünürken iki yana gidip gelir (elektronlar temas varken geçer)
def hareketli(id_, ic): return f"<g id='{id_}' class='iz-gizli' transform='translate(200 131)'>{ic}</g>"
YOL = lambda i: f"<path id='{i}' d='M200,131 L150,131 L250,131 L150,131 L250,131 L200,131' fill='none' stroke='none'/>"
_x = [-105, -75, -45, -15, 15, 45, 75, 105]
_ca, _ce = [(x, -9) for x in (-105, -45, 15, 75)], [(x, -9) for x in (-75, -15, 45, 105)]
_ka, _ke = [(92 + 48 * i, 182) for i in range(5)], [(116 + 48 * i, 182) for i in range(5)]
S1 = svg("Sürtünme ile elektriklenme",
    YOL("y-1") + YOL("y-2")
    + g("yun", kumas(75, 155, 250, 74) + art(_ka) + eks([_ke[0], _ke[4]]))
    + hareketli("plastik", cubuk(-125, -22, 250, 44) + art(_ca) + eks(_ce))
    + goc("goc1", [(_ke[1], (155, 141)), (_ke[2], (215, 141)), (_ke[3], (275, 141))], acik=False)
    + g("ipek", kumas(75, 155, 250, 74, **IPEK) + art(_ka) + eks(_ke))
    + hareketli("cam", cubuk(-125, -22, 250, 44, **CAM) + art(_ca + [(-60, 9)]) + eks([_ce[0], _ce[3]]) + goc("goc2", [((-15, -9), (-48, 74)), ((45, -9), (0, 74)), ((15, 9), (48, 74))]))
    + g("t-pl", T(200, 94, "plastik çubuk", 16)) + g("t-yu", T(200, 256, "yün kumaş", 16)) + g("t-cam", T(200, 94, "cam çubuk", 16)) + g("t-ip", T(200, 256, "ipek kumaş", 16))
    + yazi("l-pl", 200, 70, "negatif yüklü (−)", 15, "#a5cfff") + yazi("l-yu", 200, 278, "pozitif yüklü (+)", 15, "#ffb096")
    + yazi("l-ca", 200, 70, "pozitif yüklü (+)", 15, "#ffb096") + yazi("l-ip", 200, 278, "negatif yüklü (−)", 15, "#a5cfff")
    + g("cek", kay(cubuk(20, 120, 150, 44) + eks([(44, 142), (76, 142), (108, 142), (140, 142)]) + T(95, 196, "plastik", 16), 24, 0, -12)
        + kay(cubuk(230, 120, 150, 44, **CAM) + art([(260, 142), (292, 142), (324, 142), (356, 142)]) + T(305, 196, "cam", 16), -24, 0, 12))
    + g("oklar", ok(60, 92, 160, 92) + ok(340, 92, 240, 92) + T(200, 64, "birbirini çeker", 18, "#7be0a8"))
    + g("son", cubuk(75, 109, 250, 44) + kumas(75, 155, 250, 74)))

# ---------- 2. dokunma ----------
_kr = [(84, 118), (120, 100), (156, 118), (84, 158), (120, 178), (156, 158)]
def asili(id_, isaretler, ek=""):
    """İki ipte asılı top; grup 'b' sınıfını alınca toplar birbirinden uzaklaşır."""
    def top(x, yon): return don(f"<path d='M{x},50 V150' stroke='#dfe6ff' stroke-width='2.5'/>" + kure(x, 172, 27) + isaretler(x), x, 50, 0, 20 * yon)
    return g(id_, "<rect x='110' y='40' width='180' height='12' rx='6' fill='#8a6a4a'/>" + top(172, 1) + top(228, -1) + ek)
S2 = svg("Dokunma ile elektriklenme",
    g("kure", kure(120, 138, 62) + art(_kr) + eks([(98, 138), (142, 138)]), True)
    + g("cub", kay(cubuk(236, 116, 150, 44, "#5a6484", "#b9c4e6") + art([(256, 138), (300, 138), (344, 138)]) + eks([(278, 138)]) + goc("goc3", [((322, 138), (120 + 54, 126)), ((366, 138), (120 + 54, 150))]), -54, 0), True)
    + g("t-k", T(120, 226, "küre", 16), True) + g("t-c", T(285, 188, "çubuk", 16), True)
    + yazi("l-k0", 120, 250, "pozitif yüklü (+)", 15, "#ffb096") + yazi("l-c0", 285, 212, "nötr", 15, "#fff") + yazi("l-c1", 285, 212, "pozitif yüklü (+)", 15, "#ffb096")
    + asili("it", lambda x: art([(x - 11, 163), (x + 11, 163), (x, 183)])) + asili("it2", lambda x: eks([(x - 11, 163), (x + 11, 163), (x, 183)]))
    + g("oklar", ok(160, 236, 96, 236) + ok(240, 236, 304, 236) + T(200, 270, "birbirini iter", 18, "#7be0a8"))
    + g("son", kure(148, 140, 52) + kure(252, 140, 52, "#5a6484")))

# ---------- 3. etki ----------
_bas = [(230, 116), (276, 88), (326, 112), (236, 152), (290, 142)]          # nötr kürede dağınık elektronlar
_yak = [(216, 112), (208, 138), (216, 164), (234, 126), (234, 152)]
S3 = svg("Etki ile elektriklenme",
    g("etkis", kure(280, 138, 82) + art([(252, 92), (256, 180), (300, 100), (326, 140), (302, 176)], 10) + goc("goc4", list(zip(_bas, _yak)), 10)
        + "<ellipse id='yakin' cx='228' cy='138' rx='30' ry='56' fill='#fff' fill-opacity='0'/><ellipse id='uzak' cx='326' cy='138' rx='32' ry='60' fill='#fff' fill-opacity='0'/>", True)
    + g("cub", kay(cubuk(24, 117, 146, 42, **CAM) + art([(45, 138), (71, 138), (97, 138), (123, 138), (149, 138)], 10), 0, 0, -120))
    + g("t-cu", T(97, 190, "pozitif çubuk", 15)) + g("t-ku", T(280, 246, "küre", 16), True)
    + yazi("l-ara", 184, 42, "dokunmuyor!", 16, SARI) + g("l-ark", "<path d='M184,50 V168' stroke='#ffd166' stroke-width='2.5' stroke-dasharray='5 5'/>")
    + yazi("l-ya", 190, 70, "eksiler burada", 14.5, "#a5cfff", "end") + yazi("l-uz", 372, 40, "artılar fazla", 14.5, "#ffb096", "end")
    + yazi("t-et", 200, 280, "etki ile (temassız) elektriklenme", 16, SARI)
    + g("kag", "<rect x='60' y='226' width='270' height='10' rx='5' fill='#8a6a4a'/><g transform='rotate(14 200 90)'>" + cubuk(110, 72, 180, 34, "#d9a03a", "#ffe0a0") + "<path d='M290,74 L322,89 L290,104 Z' fill='#ffe0a0'/>" + eks([(136, 89), (170, 89), (204, 89), (238, 89), (270, 89)]) + "</g>"
        + "<g id='kagp'>" + "".join(kay(f"<path d='M{x},{222} l12,-10 l10,6 l-6,9 Z' fill='#fff' stroke='#c9d3f2'/>", dx, dy) for x, dx, dy in ((128, 6, -128), (166, 4, -116), (204, 0, -106), (242, -4, -98))) + "</g>" + T(200, 270, "yüklü kalem, nötr kâğıtlar", 16))
    + g("notr", "<rect x='90' y='30' width='220' height='12' rx='6' fill='#8a6a4a'/><path d='M140,42 V96 M260,42 V96' stroke='#dfe6ff' stroke-width='2.5'/>" + "".join(f"<g transform='rotate(180 {x} 142)'>{balon(x, 142, 1.05, r).replace('<path d=' + chr(39) + 'M0,54 q8,14 0,28' + chr(39) + ' fill=' + chr(39) + 'none' + chr(39) + ' stroke=' + chr(39) + '#fff' + chr(39) + ' stroke-width=' + chr(39) + '2' + chr(39) + '/>', '')}</g>" + art([(x - 13, 128), (x + 13, 154)]) + eks([(x + 13, 128), (x - 13, 154)]) for x, r in ((140, "#7d5bd0"), (260, "#2f8f7a"))) + T(200, 232, "iki nötr balon", 16)))

# ---------- 4. elektroskop ----------
def yaprak(yan, s):
    """yan: 'l' / 'r'. Üç iç içe dönüş: açılma (1), daha çok açılma (2), biraz kapanma (3)."""
    ic = f"<path d='M200,168 L{200 + 7 * s},172 L{200 + 7 * s},236 L{200 + s},236 Z' fill='#f2c14e' stroke='#fff3c4' stroke-width='1.2'/>" + g(f"ye{yan}", eks([(200 + 5 * s, 200), (200 + 5 * s, 224)], 7))
    for n, a in ((3, 13), (2, -17), (1, -27)): ic = f"<g id='{yan}{n}'>{don(ic, 200, 168, 0, a * s)}</g>"
    return ic
_ac = lambda n, e="+": {f"l{n}": e + "b", f"r{n}": e + "b"}
S4 = svg("Elektroskop",
    "<path d='M176,112 H224 V136 Q286,150 286,206 Q286,262 246,262 H154 Q114,262 114,206 Q114,150 176,136 Z' fill='#dfe6ff' fill-opacity='.1' stroke='#dfe6ff' stroke-width='3' stroke-linejoin='round'/><rect x='182' y='100' width='36' height='20' rx='5' fill='#8a6a4a'/>"
    + "<rect x='196' y='62' width='8' height='108' rx='3' fill='#c9a04a'/>"
    + g("topuz", "<circle cx='200' cy='56' r='21' fill='#f2c14e' stroke='#fff3c4' stroke-width='2'/><ellipse cx='192' cy='46' rx='6' ry='4' fill='#fff' opacity='.6'/>", True)
    + g("yapraklar", yaprak("l", -1) + yaprak("r", 1) + "<path d='M158,172 H242 L254,244 H146 Z' fill='#fff' fill-opacity='0'/>", True)
    + g("inen", eks([(0, -30), (0, -10), (0, 10), (0, 30)], 8)).replace("id='inen'", "id='inen' transform='translate(200 60)'") + "<path id='y-in' d='M200,58 V190' fill='none' stroke='none'/>"
    + g("cubd", kay(cubuk(221, 39, 140, 34) + eks([(262, 56), (322, 56)]) + g("cubk", eks([(242, 56), (282, 56), (302, 56), (342, 56)]), True), 0, 0, 150))
    + g("cubn", kay(cubuk(256, 39, 130, 34) + eks([(276, 56), (306, 56), (336, 56), (366, 56)]), 0, 0, 130))
    + g("cubp", kay(cubuk(256, 39, 130, 34, **CAM) + art([(276, 56), (306, 56), (336, 56), (366, 56)]), 0, 0, 130))
    + g("l-to", "<path d='M128,56 H174' stroke='#9fb0e0' stroke-width='1.5'/>" + T(122, 61, "topuz", 16, "#fff", "end")) + g("l-yp", "<path d='M96,214 H186' stroke='#9fb0e0' stroke-width='1.5'/>" + T(90, 219, "yapraklar", 16, "#fff", "end"))
    + yazi("l-kap", 200, 286, "nötr: yapraklar kapalı", 16) + yazi("l-ac", 200, 286, "yüklü: yapraklar açık", 16, SARI)
    + yazi("l-cok", 16, 130, ["daha çok", "açıldı"], 16, "#7be0a8", "start") + yazi("l-az", 16, 130, ["biraz", "kapandı"], 16, "#ffb096", "start"))

IZLE = {
    "baslik": "Sürt, dokundur, yaklaştır",
    "hap": [{"i": 2, "c": "Etki ile elektriklenmede cisimler birbirine {dokunmaz|sürtünür}."},
            {"i": 4, "c": "Yüklü cisim nötr cismi {çeker|iter}, iki nötr cisim birbirini etkilemez."}],
    "bolumler": [
        {"baslik": "Sürtünme ile", "sahne": S1, "bas": {"ac": ["plastik", "yun", "goc1", "t-pl", "t-yu"]}, "adimlar": [
            {"s": "Bir plastik çubuk ve bir yün kumaş. Başta ikisi de nötr.", "isaret": "t-pl"},
            {"s": "Şimdi çubuğu yüne sürtelim.", "yol": {"n": "plastik", "p": ["y-1"]}, "sure": 2600, "isaret": None},
            {"s": "Yündeki bazı elektronlar plastik çubuğa geçti.", "sinif": {"goc1": "+b"}, "vurgu": ["goc1"], "isaret": "t-pl"},
            {"s": "Çubuk elektron kazandı, negatif yüklendi. Yün elektron kaybetti, pozitif yüklendi.", "ac": ["l-pl", "l-yu"], "vurgu": ["l-pl", "l-yu"], "isaret": "l-pl"},
            {"s": "Bu kez cam çubuğu ipek kumaşa sürtelim.", "kapa": ["plastik", "yun", "goc1", "t-pl", "t-yu", "l-pl", "l-yu"], "ac": ["cam", "ipek", "t-cam", "t-ip"], "yol": {"n": "cam", "p": ["y-2"]}, "sure": 2800, "isaret": None},
            {"s": "Elektronlar bu kez camdan ipeğe geçti. Cam pozitif, ipek negatif yüklendi.", "sinif": {"goc2": "+b"}, "ac": ["l-ca", "l-ip"], "vurgu": ["l-ca", "l-ip"], "isaret": "l-ca"},
            {"s": "Negatif plastik ile pozitif cam çubuğu yaklaştıralım. Zıt yükler birbirini çeker.", "kapa": ["cam", "ipek", "t-cam", "t-ip", "l-ca", "l-ip"], "ac": ["cek", "oklar"], "sinif": {"cek": "+b"}, "vurgu": ["oklar"], "isaret": "oklar"},
            {"s": "Akılda kalsın: Sürtünmede elektronlar bir cisimden ötekine geçer.", "kapa": ["cek", "oklar"], "ac": ["son"], "isaret": None}],
         "ozet": [2, 3, 5, 6, 7],
         "ara": {"sonra": 3, "soru": "Elektron veren cisim hangisi? Dokun.", "hedef": "yun", "dokun": ["plastik", "yun"]},
         "sor": {"soru": "Birbirine sürtülen iki cisim nasıl yüklenir?", "secenekler": ["Aynı yükle", "Zıt yükle"], "dogru": 1, "ipucu": "Çubuğun ve yünün yükünden söz eden cümleleri hatırla."}},
        {"baslik": "Dokunma ile", "sahne": S2, "bas": {"ac": ["l-k0", "l-c0"]}, "adimlar": [
            {"s": "Küre pozitif yüklü. Yanındaki çubuk ise nötr.", "vurgu": ["l-k0", "l-c0"], "isaret": "l-k0"},
            {"s": "Çubuğu küreye dokunduralım.", "kapa": ["l-c0"], "sinif": {"cub": "+b"}, "isaret": "t-c"},
            {"s": "Çubuktaki bazı elektronlar küreye geçti.", "sinif": {"goc3": "+b"}, "vurgu": ["goc3"], "isaret": "goc3"},
            {"s": "Yük, küre ile çubuk arasında paylaşıldı. Artık ikisi de pozitif yüklü.", "ac": ["l-c1"], "vurgu": ["l-k0", "l-c1"], "isaret": "l-c1"},
            {"s": "İki topu da pozitif yükleyip yan yana asalım. Birbirlerini ittiler.", "kapa": ["kure", "cub", "t-k", "t-c", "l-k0", "l-c1"], "ac": ["it", "oklar"], "sinif": {"it": "+b", "it2": "+b"}, "vurgu": ["oklar"], "isaret": "oklar"},
            {"s": "İkisi de negatif yüklü olsaydı, yine birbirlerini iterlerdi.", "kapa": ["it"], "ac": ["it2"], "vurgu": ["it2"], "isaret": "oklar"},
            {"s": "Akılda kalsın: Aynı yükler birbirini iter.", "kapa": ["it2", "oklar"], "ac": ["son"], "isaret": None}],
         "ozet": [1, 2, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Elektronlar hangi cisimden çıktı? Dokun.", "hedef": "cub", "dokun": ["kure", "cub"]},
         "sor": {"soru": "Negatif yüklü küre, nötr küreye dokundu. Nötr küre nasıl yüklenir?", "secenekler": ["Negatif", "Pozitif"], "dogru": 0, "ipucu": "Yükün paylaşılmasından söz eden cümleleri hatırla."}},
        {"baslik": "Etki ile", "sahne": S3, "adimlar": [
            {"s": "Nötr bir küreye pozitif yüklü bir çubuk yaklaşıyor. Ama ona dokunmuyor.", "ac": ["cub", "t-cu", "l-ara", "l-ark"], "sinif": {"cub": "+b"}, "vurgu": ["l-ara"], "isaret": "t-cu"},
            {"s": "Çubuktaki artılar, küredeki elektronları kendine çeker. Eksiler çubuğa yakın tarafta toplanır.", "kapa": ["l-ara", "l-ark"], "ac": ["l-ya"], "sinif": {"goc4": "+b"}, "vurgu": ["goc4", "l-ya"], "isaret": "l-ya"},
            {"s": "Kürenin uzak tarafında elektron azaldı. Orada artılar fazla kaldı.", "ac": ["l-uz"], "vurgu": ["l-uz"], "isaret": "l-uz"},
            {"s": "Buna etki ile elektriklenme denir. Cisimler dokunmaz, yani temassızdır. Sürtünme ve dokunma ise temaslıdır.", "kapa": ["l-ya", "l-uz"], "ac": ["t-et"], "vurgu": ["t-et"], "isaret": "t-et"},
            {"s": "Yüklü plastik kalem, nötr kâğıt parçalarını böyle çeker. Yüklü cisim nötr cismi çeker.", "kapa": ["etkis", "cub", "t-cu", "t-ku", "t-et"], "ac": ["kag"], "sinif": {"kagp": "+b"}, "isaret": None},
            {"s": "Peki ikisi de nötr olursa? Birbirlerini ne iterler ne de çekerler.", "kapa": ["kag"], "ac": ["notr"], "vurgu": ["notr"], "isaret": None},
            {"s": "Akılda kalsın: Etki ile elektriklenmede cisimler birbirine dokunmaz.", "kapa": ["notr"], "ac": ["etkis", "cub", "t-cu", "t-ku"], "isaret": None}],
         "ozet": [0, 1, 2, 4, 6],
         "ara": {"sonra": 2, "soru": "Elektronlar hangi tarafta toplandı? Dokun.", "hedef": "yakin", "dokun": ["yakin", "uzak"], "es": {"goc4": "yakin"}},
         "sor": {"soru": "Yan yana asılı iki nötr balona ne olur?", "secenekler": ["Hiçbir şey olmaz", "Birbirlerini çekerler"], "dogru": 0, "ipucu": "İki balondan söz eden cümleyi hatırla."}},
        {"baslik": "Elektroskop", "sahne": S4, "adimlar": [
            {"s": "Bu alet elektroskop. Üstünde bir topuz, içinde iki ince yaprak var.", "ac": ["l-to", "l-yp"], "vurgu": ["l-to", "l-yp"], "isaret": "l-to"},
            {"s": "Elektroskop nötrken yapraklar kapalı durur.", "kapa": ["l-to"], "ac": ["l-kap"], "vurgu": ["l-kap"], "isaret": "l-yp"},
            {"s": "Negatif yüklü bir çubuğu topuza dokunduralım. Bazı elektronlar yapraklara kadar iner.", "kapa": ["l-kap", "l-yp", "cubk"], "ac": ["cubd", "inen"], "sinif": {"cubd": "+b"}, "yol": {"n": "inen", "p": ["y-in"]}},
            {"s": "İki yaprak da negatif yüklendi. Birbirlerini ittiler ve açıldılar.", "kapa": ["inen"], "ac": ["yel", "yer", "l-ac"], "sinif": _ac(1), "isaret": "yapraklar"},
            {"s": "Demek ki bu çubuk yüklüymüş. Nötr olsaydı yapraklar açılmazdı.", "vurgu": ["cubd"], "isaret": "cubd"},
            {"s": "Elektroskop artık negatif. Ona negatif bir cisim yaklaşırsa yapraklar daha çok açılır.", "kapa": ["cubd", "l-ac"], "ac": ["cubn", "l-cok"], "sinif": {"cubn": "+b", **_ac(2)}, "vurgu": ["l-cok"], "isaret": "l-cok"},
            {"s": "Pozitif bir cisim yaklaşırsa yapraklar biraz kapanır. Yükün cinsini böyle anlarız.", "kapa": ["cubn", "l-cok"], "ac": ["cubp", "l-az"], "sinif": {"cubp": "+b", **_ac(2, "-"), **_ac(3)}, "vurgu": ["l-az"], "isaret": "l-az"},
            {"s": "Akılda kalsın: Elektroskop, cismin yüklü olup olmadığını gösterir.", "kapa": ["cubp", "l-az", "yel", "yer"], "sinif": _ac(3, "-"), "isaret": "topuz"}],
         "ozet": [2, 3, 5, 6, 7],
         "ara": {"sonra": 3, "soru": "Negatif yüklenip birbirinden uzaklaşan hangisi? Dokun.", "hedef": "yapraklar", "dokun": ["topuz", "yapraklar", "cubd"]},
         "sor": {"soru": "Elektroskobun yaprakları neden açılır?", "secenekler": ["Zıt yüklendikleri için", "Aynı yükle yüklendikleri için"], "dogru": 1, "ipucu": "İki yapraktan söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Sürtünme ile Elektriklenme": {"bolum": 0, "kadar": 4, "vurgu": ["goc1"], "klip": [0, 4]},
        "Zıt Yükler": {"bolum": 0, "kadar": 7, "vurgu": ["oklar"], "klip": [5, 7]},
        "Dokunma ile Elektriklenme": {"bolum": 1, "kadar": 4, "vurgu": ["goc3"], "klip": [0, 4]},
        "Aynı Yükler": {"bolum": 1, "kadar": 5, "vurgu": ["oklar"], "klip": [4, 6]},
        "Etki ile Elektriklenme": {"bolum": 2, "kadar": 3, "vurgu": ["goc4"], "klip": [0, 4]},
        "Yüklü ve Nötr Cisim": {"bolum": 2, "kadar": 5, "vurgu": ["kagp"], "klip": [4, 6]},
        "Elektroskop": {"bolum": 3, "kadar": 4, "vurgu": ["yapraklar"], "klip": [0, 5]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
