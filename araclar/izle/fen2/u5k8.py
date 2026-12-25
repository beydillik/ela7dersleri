# Fen u5k8 — Karışımlar ve Çözeltiler · İzle verisi (2. kitap s. 79–83)
# Kaynak: salata, ayran, limonata s. 79; karışımın özellikleri, şeker-su / talaş-su / zeytinyağı-su s. 80; heterojen, homojen, çözelti, çözücü, çözünen,
# çözünme, iyonlar, elektrik iletimi s. 81; alaşım s. 83.
# Görsel basitleştirme (kitap dışı, anlatımda iddia edilmez): tanecik sayısı ve boyu, tuz kristalinin düz ızgarası, şeker molekülünün altıgen simgesi,
# salatadaki sebze parçaları. Suyun mavisi su moleküllerinden bağımsız zemin rengidir.
import os, random, runpy

Y = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_b3.py"))
svg, T, g, yazi, afin, top, beher, kup, kasik, kart, su_mol, SARI, SOLUK, CAM, SU, NA, CL, O, H = (Y[k] for k in "svg T g yazi afin top beher kup kasik kart su_mol SARI SOLUK CAM SU NA CL O H".split())
_r = random.Random(5)

# ---------- 1. bölüm: salata ----------
_dom = lambda x, y: f"<g transform='translate({x} {y})'><circle r='13' fill='#e5484d' stroke='#a82a30' stroke-width='1.5'/><path d='M-6 -3 Q0 -8 6 -3 M-6 4 Q0 8 6 4' stroke='#ff9a9d' stroke-width='2' fill='none'/></g>"
_sal = lambda x, y: f"<g transform='translate({x} {y})'><circle r='12' fill='#d7f2c4' stroke='#3f9a4c' stroke-width='3'/><circle cx='-3' cy='-2' r='1.5' fill='#8fc78a'/><circle cx='4' cy='1' r='1.5' fill='#8fc78a'/><circle cx='-1' cy='5' r='1.5' fill='#8fc78a'/></g>"
_mar = lambda x, y, a=0: f"<path transform='translate({x} {y}) rotate({a})' d='M-20 6 Q-22 -10 -8 -12 Q0 -20 8 -12 Q22 -10 20 6 Q0 14 -20 6Z' fill='#57b86a' stroke='#2f7d40' stroke-width='1.5'/>"
_kase = "<path d='M62 166 H262 Q256 250 162 250 Q68 250 62 166Z' fill='#dfe6ff' stroke='#9fb0e0' stroke-width='2'/>"
_bardak = lambda x, renk, ad: f"<path d='M{x - 24} 110 H{x + 24} L{x + 18} 178 H{x - 18}Z' fill='{renk}' stroke='{CAM}' stroke-width='3'/>" + T(x, 204, ad, 15)
S1 = svg("Salata bir karışımdır",
    g("uclu", "<path d='M38 120 H138 Q134 178 88 178 Q42 178 38 120Z' fill='#dfe6ff'/>" + _mar(66, 114) + _mar(108, 114) + _dom(74, 110) + _sal(98, 108) + _dom(118, 114) + T(88, 204, "salata", 15) + _bardak(212, "#f3f0e4", "ayran") + _bardak(318, "#ffe27a", "limonata"))
    + g("kase", "<rect x='62' y='120' width='200' height='130' fill='#fff' fill-opacity='0'/>"
        + g("mar", "".join(afin(_mar(x, 158, a), 0, 0, 0, -130) for x, a in ((92, -14), (132, 6), (176, -6), (222, 12))), False)
        + g("sal", "".join(afin(_sal(x, y), 0, 0, 0, -140) for x, y in ((118, 142), (166, 138), (208, 146))), False)
        + g("dom", "".join(afin(f"<g class='iz-afin-ic'>{_dom(x, y)}</g>", 0, 0, 0, -150) for x, y in ((92, 146), (142, 146), (190, 142), (232, 150))), False)
        + _kase)
    + g("dom2", "".join(afin(_dom(x, y), 0, 0, 0, -120) for x, y in ((112, 122), (162, 116), (206, 122))))
    + g("tabak", f"<ellipse cx='334' cy='214' rx='46' ry='12' fill='#dfe6ff' stroke='#9fb0e0' stroke-width='2'/>" + _dom(316, 200) + _dom(342, 198) + _dom(330, 182))
    + g("mol", f"<rect x='292' y='92' width='88' height='84' rx='14' fill='#2a3a70' stroke='#7d9bff' stroke-width='1.5'/>" + su_mol(336, 124, 2.3))
    + yazi("l-su", 336, 196, "su: H₂O", 15, SARI)
    + yazi("l-sal", 162, 276, "salata: formülü yok", 15, SARI)
    + yazi("l-iki", 162, 40, "en az 2 farklı madde", 16, SARI)
    + yazi("l-oran", 162, 40, "belirli bir oranı yok", 16, SARI)
    + yazi("l-ayir", 162, 40, "fiziksel yolla ayrılır", 16, SARI))

# ---------- 2. bölüm: üç beher ----------
BX = (24, 149, 274)
_sek = [(BX[0] + 12 + 18 * i + (9 if j % 2 else 0), 118 + 19 * j) for j in range(5) for i in range(5) if 18 * i + (9 if j % 2 else 0) < 80]
_sek0 = lambda i: (BX[0] + 36 + i * 7 % 32, 30 + i * 5 % 18)
_tal = [(BX[1] + 14 + i * 11 % 76, 105 + (i * 7) % 17) for i in range(16)]
S2 = svg("Homojen ve heterojen karışım",
    g("b-sek", beher(BX[0], 78, 102, 138, 112) + g("ts", "".join(afin(f"<circle cx='{_sek0(i)[0]}' cy='{_sek0(i)[1]}' r='2.6' fill='#fff'/>", x - _sek0(i)[0], y - _sek0(i)[1]) for i, (x, y) in enumerate(_sek))), False)
    + g("b-tal", beher(BX[1], 78, 102, 138, 112) + g("tt", "".join(afin(f"<rect x='{x}' y='{y}' width='10' height='5' rx='1.5' fill='#d39a57' stroke='#8e5f2a' stroke-width='.8' transform='rotate({i * 47 % 90 - 45} {x + 5} {y + 2})'/>", 0, 0, 0, -74) for i, (x, y) in enumerate(_tal))), False)
    + g("b-yag", beher(BX[2], 78, 102, 138, 112) + g("ty", afin(f"<rect x='{BX[2] + 2}' y='90' width='98' height='26' fill='#f2c14e' fill-opacity='.95'/>", 0, 0, 0, -70)), False)
    + g("t-ad", "".join(T(x + 51, 238, s, 14.5) for x, s in zip(BX, ("Şeker-su", "Talaş-su", "Zeytinyağı-su"))), False)
    + yazi("l-hom", BX[0] + 51, 264, "HOMOJEN", 15, "#7be0a8") + yazi("l-het", 262, 264, "HETEROJEN", 15, "#ff9f7d")
    + g("ornek", "<rect width='400' height='300' rx='22' fill='#1b2340'/>" + kart(22, 34, 170, 208, "#1f4a42", "#7be0a8") + kart(208, 34, 170, 208, "#53342c", "#ff9f7d")
        + T(107, 64, "HOMOJEN", 17, "#7be0a8") + T(293, 64, "HETEROJEN", 17, "#ff9f7d")
        + "".join(T(107, 102 + 34 * i, s, 17) for i, s in enumerate(("hava", "kolonya", "tuzlu su", "metal para"))) + "".join(T(293, 102 + 34 * i, s, 17) for i, s in enumerate(("toprak", "çorba", "kuru yemiş"))))
    + g("sut", T(293, 204, "süt ve ayran", 17, SARI)))

# ---------- 3. bölüm: çözelti ----------
_tz = [(44 + (i * 37) % 116, 128 + (i * 23) % 104) for i in range(26)]
_tz0 = lambda i: (88 + (i % 6) * 5, 44 + (i // 6) * 5)
_tuzluk = "<path d='M-15 -6 L-12 26 H12 L15 -6Z' fill='#fff' fill-opacity='.9' stroke='#9fb0e0' stroke-width='2'/><path d='M-15 -6 Q0 -28 15 -6Z' fill='#9aa3b8'/><circle cx='-5' cy='-12' r='1.6' fill='#1b2340'/><circle cx='5' cy='-12' r='1.6' fill='#1b2340'/><circle cx='0' cy='-15' r='1.6' fill='#1b2340'/>"
_surahi = f"<path d='M-16 -18 H14 L18 28 H-18Z' fill='{SU}' fill-opacity='.7' stroke='{CAM}' stroke-width='2.5'/><path d='M16 -8 Q32 -4 28 10 Q26 18 18 18' fill='none' stroke='{CAM}' stroke-width='3.5'/>"
S3 = svg("Çözelti: çözücü ve çözünen",
    g("bh", beher(28, 78, 146, 170, 132), False)
    + g("tuz", "".join(afin(f"<rect x='{_tz0(i)[0]}' y='{_tz0(i)[1]}' width='4.4' height='4.4' fill='#fff'/>", x - _tz0(i)[0], y - _tz0(i)[1]) for i, (x, y) in enumerate(_tz)))
    + g("kas", kasik(128, 50, 130))
    + yazi("t-coz", 292, 40, "ÇÖZELTİ", 20, SARI)
    + g("i-tuz", kart(214, 66, 156, 62) + f"<g transform='translate(244 96)'>{_tuzluk}</g>") + yazi("l-nen", 312, 94, ["çözünen", "tuz (az)"], 15)
    + g("i-su", kart(214, 154, 156, 62) + f"<g transform='translate(242 182) scale(.95)'>{_surahi}</g>") + yazi("l-cucu", 318, 182, ["çözücü", "su (çok)"], 15)
    + g("t-iki", T(312, 102, "tuz", 16) + T(318, 190, "su", 16))
    + yazi("t-arti", 292, 148, "+", 22, SARI)
    + g("alasim", "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
        "<path d='M52 122 H148 L136 190 H64Z' fill='#5f6b7a' stroke='#aab3c5' stroke-width='3'/><ellipse cx='100' cy='122' rx='48' ry='10' fill='#ffb03a'/><ellipse cx='88' cy='121' rx='18' ry='4' fill='#ff7a4d'/>"
        + Y["alev"](80, 226) + Y["alev"](100, 230, 1.1) + Y["alev"](120, 226) + f"<path d='M172 156 H214 M204 146 L216 156 L204 166' stroke='{SARI}' stroke-width='4' fill='none' stroke-linecap='round'/>"
        "<path d='M244 176 L256 136 H348 L360 176Z' fill='#c9d3e6' stroke='#8c97ad' stroke-width='2'/><path d='M256 136 L266 124 H338 L348 136Z' fill='#eef2fb'/>"
        + T(302, 98, "ALAŞIM", 20, SARI) + T(302, 206, "çelik · tunç · lehim", 15) + T(100, 98, "eritilir", 15)))

# ---------- 4. bölüm: tuz ve şeker suda (tanecik) ----------
LX, RX = 26, 222
def _iyon(x, y, na): return top(x, y, 9, NA if na else CL, "", 9) + f"<g class='yuk'><path d='M{x - 4.5} {y} H{x + 4.5}{f' M{x} {y - 4.5} V{y + 4.5}' if na else ''}' stroke='#fff' stroke-width='2.2' stroke-linecap='round'/></g>"
def _seker(x, y): return f"<path d='M{x - 10} {y} L{x - 5} {y - 8.7} H{x + 5} L{x + 10} {y} L{x + 5} {y + 8.7} H{x - 5}Z' fill='#fff' stroke='#b9c4e6' stroke-width='1.5'/>"
_h1 = [(LX + 24, 150), (LX + 74, 146), (LX + 126, 152), (LX + 36, 196), (LX + 84, 192), (LX + 132, 200), (LX + 20, 232), (LX + 66, 236), (LX + 110, 232)]
_b1 = [(LX + 58 + 18 * (i % 3), 40 + 18 * (i // 3)) for i in range(9)]
_b2 = [(RX + 58 + 20 * (i % 3), 40 + 18 * (i // 3)) for i in range(9)]
_mol = lambda X: "".join(su_mol(X + dx, y, .8) for dx, y in ((48, 164), (100, 168), (56, 214), (106, 212), (136, 172), (16, 176), (88, 244), (42, 246), (134, 240), (18, 212)))
def _devre(X, id_, yanik):
    amp = f"<circle cx='{X + 76}' cy='30' r='14' fill='{SARI if yanik else '#59628a'}' stroke='{CAM}' stroke-width='2'/>" + (f"<path d='M{X + 76} 4 V11 M{X + 51} 14 L{X + 58} 19 M{X + 101} 14 L{X + 94} 19' stroke='{SARI}' stroke-width='3.5' stroke-linecap='round'/>" if yanik else "")
    return (f"<path d='M{X + 62} 34 H{X + 10} V218 M{X + 90} 34 H{X + 142} V84' stroke='{CAM}' stroke-width='3' fill='none'/><path d='M{X + 142} 110 V218' stroke='{CAM}' stroke-width='3'/>"
            f"<rect x='{X + 5}' y='170' width='10' height='62' rx='3' fill='#59628a' stroke='{CAM}'/><rect x='{X + 137}' y='170' width='10' height='62' rx='3' fill='#59628a' stroke='{CAM}'/>"
            f"<rect x='{X + 133}' y='72' width='18' height='38' rx='4' fill='#ff7a4d'/><rect x='{X + 138}' y='67' width='8' height='6' fill='{CAM}'/>" + T(X + 142, 96, "pil", 9.5) + amp)
S4 = svg("Tuz ve şeker suda çözünür",
    g("b-tuz", beher(LX, 104, 152, 156, 136) + g("m1", _mol(LX), False), False) + g("b-sek", beher(RX, 104, 152, 156, 136) + g("m2", _mol(RX), False), False)
    + g("krs", "".join(afin(_iyon(x, y, i % 2 == 0), _h1[i][0] - x, _h1[i][1] - y) for i, (x, y) in enumerate(_b1)))
    + g("skr", "".join(afin(_seker(x, y), _h1[i][0] - LX + RX - x, _h1[i][1] - y) for i, (x, y) in enumerate(_b2)))
    + g("d-tuz", _devre(LX, "a1", True)) + g("d-sek", _devre(RX, "a2", False))
    + g("t-ad", T(LX + 76, 284, "Tuzlu su", 15.5) + T(RX + 64, 284, "Şekerli su", 15.5), False)
    + g("l-iyon", _iyon(160, 36, True) + T(174, 41, "sodyum iyonu", 14, "#fff", True, "start") + _iyon(160, 62, False) + T(174, 67, "klor iyonu", 14, "#fff", True, "start")))

IZLE = {
    "baslik": "Karışımın içinde ne oluyor?",
    "hap": [{"i": 2, "c": "Heterojen karışımın her yeri {aynı değildir|aynıdır}: ayran, çorba, toprak."},
            {"i": 3, "c": "Homojen karışımın özel adı {çözeltidir|bileşiktir}."}],
    "bolumler": [
        {"baslik": "Salata bir karışımdır", "sahne": S1, "bas": {"ac": ["uclu"], "kapa": ["kase"]},
         "adimlar": [
             {"s": "Aslı ile annesi sofraya salata, ayran ve limonata hazırlıyor. Üçü de birer karışımdır.", "vurgu": ["uclu"], "isaret": None},
             {"s": "Salatada domates, salatalık ve marul var. Karışım, en az iki farklı maddeden oluşur.", "kapa": ["uclu"], "ac": ["kase", "l-iki"], "sinif": {"mar": "+b", "sal": "+b", "dom": "+b"}, "vurgu": ["l-iki"], "isaret": "l-iki"},
             {"s": "Domates salatada da domatestir. Karışımdaki maddelerin yapısı değişmez, yeni bir madde oluşmaz.", "kapa": ["l-iki"], "vurgu": ["dom"], "isaret": "dom"},
             {"s": "Aslı biraz daha domates ekletti. Karışımın belirli bir oranı yoktur.", "ac": ["dom2", "l-oran"], "sinif": {"dom2": "+b"}, "vurgu": ["dom2", "l-oran"], "isaret": "dom2"},
             {"s": "Bu yüzden karışımın formülü de olmaz. Su gibi bileşiklerin ise formülü vardır.", "kapa": ["l-oran"], "ac": ["mol", "l-su", "l-sal"], "vurgu": ["l-su", "l-sal"], "isaret": "mol"},
             {"s": "Domatesleri seçip çıkarabilirsin. Karışımlar fiziksel yollarla ayrılabilir.", "kapa": ["mol", "l-su", "l-sal", "dom2"], "ac": ["tabak", "l-ayir"], "vurgu": ["tabak", "l-ayir"], "isaret": "tabak"},
             {"s": "Akılda kalsın: Karışım saf değildir, belirli oranı ve formülü yoktur.", "kapa": ["l-ayir"], "vurgu": ["kase"], "isaret": "kase"}],
         "ozet": [1, 3, 4, 6],
         "ara": {"sonra": 4, "soru": "Formülü olan hangisi? Dokun.", "hedef": "mol", "dokun": ["mol", "kase"], "es": {"dom2": "kase"}},
         "sor": {"soru": "Salataya bir avuç da zeytin attık. Şimdi elimizde ne var?", "secenekler": ["Yeni bir bileşik", "Yine bir karışım"], "dogru": 1, "ipucu": "Maddelerin yapısından söz eden cümleyi hatırla."}},
        {"baslik": "Her yeri aynı mı?", "sahne": S2,
         "adimlar": [
             {"s": "Üç kaba eşit miktarda su koyduk. Birine şeker, birine talaş, birine zeytinyağı ekleyip karıştıralım.", "ac": ["ts", "tt", "ty"], "sinif": {"ts": "+b", "tt": "+b", "ty": "+b"}, "vurgu": ["t-ad"], "isaret": None, "sure": 7000},
             {"s": "Noktalar şekeri gösteriyor: suyun her yerine eşit dağıldı. Her yerinde aynı özellik görülen karışıma homojen karışım denir.", "ac": ["l-hom"], "vurgu": ["b-sek", "l-hom"], "isaret": "b-sek"},
             {"s": "Talaş ve zeytinyağı ise suyun üstünde kaldı. Bu kapların altı ile üstü aynı değil.", "kapa": ["l-hom"], "vurgu": ["tt", "ty"], "isaret": "b-tal"},
             {"s": "Her yerinde aynı özellik görülmeyen karışıma heterojen karışım denir. Maddeler eşit dağılmamıştır.", "ac": ["l-hom", "l-het"], "vurgu": ["l-het"], "isaret": "l-het"},
             {"s": "Hava, kolonya ve tuzlu su homojendir. Toprak, çorba ve karışık kuru yemiş heterojendir.", "ac": ["ornek"], "isaret": None},
             {"s": "Dikkat! Süt ve ayran tek bir madde gibi görünse de heterojendir.", "ac": ["sut"], "vurgu": ["sut"], "isaret": "sut"},
             {"s": "Akılda kalsın: Karışımın her yeri aynıysa homojen, aynı değilse heterojendir.", "kapa": ["ornek", "sut"], "vurgu": ["l-hom", "l-het"], "isaret": "l-hom"}],
         "ozet": [1, 3, 5, 6],
         "ara": {"sonra": 2, "soru": "Her yeri aynı olan kap hangisi? Dokun.", "hedef": "b-sek", "dokun": ["b-sek", "b-tal", "b-yag"]},
         "sor": {"soru": "Kolonya şişesinin üstünden ve dibinden birer damla aldık. Damlalar nasıldır?", "secenekler": ["Birbirinin aynısıdır", "Birbirinden farklıdır"], "dogru": 0, "ipucu": "Kolonyadan söz eden cümleyi hatırla."}},
        {"baslik": "Çözücü ve çözünen", "sahne": S3,
         "adimlar": [
             {"s": "Homojen karışımların özel bir adı vardır: çözelti.", "ac": ["t-coz"], "vurgu": ["t-coz"], "isaret": "t-coz"},
             {"s": "Suya biraz tuz atıp karıştıralım. Tuz her yere dağılır ve gözle görünmez. Biz noktalarla gösteriyoruz.", "ac": ["tuz", "kas"], "sinif": {"tuz": "+b"}, "isaret": "bh"},
             {"s": "Dağılan maddeye çözünen denir. Burada çözünen, tuzdur.", "kapa": ["kas"], "ac": ["i-tuz", "l-nen"], "vurgu": ["i-tuz", "l-nen"], "isaret": "i-tuz"},
             {"s": "Onu içinde dağıtan maddeye çözücü denir. Burada çözücü, sudur.", "ac": ["i-su", "l-cucu", "t-arti"], "vurgu": ["i-su", "l-cucu"], "isaret": "i-su"},
             {"s": "Genellikle miktarı az olan çözünen, fazla olan çözücüdür. Su ile yapılan çözeltilerde ise çözücü, az da olsa hep sudur.", "vurgu": ["i-su"], "isaret": "i-su"},
             {"s": "Katılar da çözelti oluşturabilir. Metaller eritilip karıştırılır ve soğutulur. Buna alaşım denir: çelik, tunç, lehim gibi.", "ac": ["alasim"], "isaret": None},
             {"s": "Akılda kalsın: Çözücü ile çözünen birleşince çözelti olur.", "kapa": ["alasim", "l-nen", "l-cucu"], "ac": ["t-iki"], "vurgu": ["t-coz"], "isaret": "t-coz"}],
         "ozet": [0, 2, 3, 6],
         "sor": {"soru": "Bir sürahi suya biraz şeker attık. Çözücü hangisidir?", "secenekler": ["Şeker", "Su"], "dogru": 1, "ipucu": "Maddelerin miktarından söz eden cümleyi hatırla."}},
        {"baslik": "Tuz ve şeker suda", "sahne": S4,
         "adimlar": [
             {"s": "Şimdi suya çok yakından bakalım. Tuz, sodyum ve klor taneciklerinden oluşur.", "ac": ["krs"], "vurgu": ["krs"], "isaret": "krs"},
             {"s": "Tuz suya girince tanecikler birbirinden uzaklaşır ve her yere dağılır. Buna çözünme denir.", "sinif": {"krs": "+b"}, "isaret": "b-tuz", "sure": 5500},
             {"s": "Tuz, suda iyonlarına ayrıldı: artı yüklü sodyum ve eksi yüklü klor.", "ac": ["l-iyon"], "vurgu": ["krs", "l-iyon"], "isaret": "l-iyon"},
             {"s": "Şeker de çözünür, ama iyonlarına ayrılmaz. Moleküller hâlinde dağılır.", "ac": ["skr"], "sinif": {"skr": "+b"}, "vurgu": ["skr"], "isaret": "b-sek"},
             {"s": "Kaplara pil ve ampul bağlayalım. Tuzlu suda ampul yandı: iyonlar sayesinde çözelti elektrik akımını iletir.", "kapa": ["l-iyon"], "ac": ["d-tuz"], "vurgu": ["d-tuz"], "isaret": "d-tuz"},
             {"s": "Şekerli suda ampul yanmadı. Şekerli su elektrik akımını iletmez.", "ac": ["d-sek"], "vurgu": ["d-sek"], "isaret": "d-sek"},
             {"s": "Akılda kalsın: Çözünen maddenin tanecikleri, suyun her yerine dağılır.", "isaret": None, "vurgu": ["t-ad"]}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 3, "soru": "Suda iyonlarına ayrılan hangisi? Dokun.", "hedef": "b-tuz", "dokun": ["b-tuz", "b-sek"], "es": {"krs": "b-tuz", "skr": "b-sek"}, "gizle": ["l-iyon"]},
         "sor": {"soru": "Başka bir madde suda çözündü ve ampulü yaktı. Bu madde suda nasıl dağılmıştır?", "secenekler": ["İyonlarına ayrılarak", "Moleküller hâlinde"], "dogru": 0, "ipucu": "Ampulün neden yandığından söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Karışım": {"bolum": 0, "kadar": 4, "vurgu": ["kase"], "klip": [1, 6]},
        "Heterojen Karışım": {"bolum": 1, "kadar": 4, "vurgu": ["b-tal", "b-yag"], "klip": [2, 6]},
        "Homojen Karışım": {"bolum": 1, "kadar": 2, "vurgu": ["b-sek"], "klip": [0, 2]},
        "Çözelti": {"bolum": 2, "kadar": 4, "vurgu": ["i-tuz", "i-su"], "klip": [0, 6]},
        "Çözünme": {"bolum": 3, "kadar": 3, "vurgu": ["krs"], "klip": [0, 4]},
        "Elektrik İleten Çözelti": {"bolum": 3, "kadar": 6, "vurgu": ["d-tuz"], "klip": [4, 6]},
    },
}

IZLE["sesHazir"] = True   # Kemal onayladı (25 Aralık 2026)
