# Fen 2. dönem u4k1 — Işığın Kırılması · İzle verisi (kitap s. 15–18)
# Kaynak: s. 15 (Balıklıgöl, çay bardağındaki kaşık), s. 18 (tanım, kırılmış görünen kalem, dalgıç–balıkçı, normal ve açılar).
# Kitap dışı basitleştirme: "ışını dümdüz geliyormuş gibi algılar" (kitap yalnız sonucu verir); lazer figürü; ışınlar gerçek oranla (1,33) çizildi.
import os, runpy
I = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_isik.py")); globals().update({k: v for k, v in I.items() if not k.startswith("__")})

# ---------- 1. bölüm: bardaktaki kalem ----------
_ust, _alt = [(238, 62), (207.5, 138)], [(193, 141), (158, 238)]
KALEM = lambda id_, P, uc, gizli: (f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}><path d='M{P[0][0]},{P[0][1]} L{P[1][0]},{P[1][1]}' stroke='#1f9e5a' stroke-width='13' stroke-linecap='{'round' if uc else 'butt'}'/>"
                                   f"<path d='M{P[0][0]},{P[0][1]} L{P[1][0]},{P[1][1]}' stroke='#7fe0a8' stroke-width='3'/></g>")
BARDAK = sahne("Bardaktaki kalem",
    KALEM("kalem-duz", [(238, 62), (165, 244)], True, False)
    + "<g id='su' class='iz-gizli'><path d='M143,140 H277 L271,259 Q270,266 261,266 H159 Q150,266 149,259 Z' fill='#3f9ee0' opacity='.75'/><ellipse cx='210' cy='140' rx='67' ry='8' fill='#8fd0ff'/></g>"
    + "<g id='gercek' class='iz-gizli'><path d='M206,142 L165,244' stroke='#dff3ff' stroke-width='11' stroke-linecap='round' opacity='.35'/></g>" + KALEM("kalem-alt", _alt, True, True) + KALEM("kalem-ust", _ust, True, True)
    + "<path d='M138,84 L148,258 Q149,268 159,268 H261 Q271,268 272,258 L282,84' fill='#dff3ff' fill-opacity='.08' stroke='#dff3ff' stroke-width='3.5' stroke-linejoin='round'/><ellipse cx='210' cy='84' rx='72' ry='9' fill='none' stroke='#dff3ff' stroke-width='2.5'/>"
    + goz("goz", 50, 128) + isin("isin-su", [(172, 226), (147, 211)], ok=.5) + isin("isin-hava", [(147, 211), (68, 131)], ok=.5)
    + etiket("l-hava", 306, 96, 262, 116, 344, 88, ["Hava:", "az yoğun"]) + etiket("l-suy", 302, 200, 258, 200, 344, 196, ["Su:", "çok yoğun"], renk="#8fd0ff"))

# ---------- 2.–3. bölüm: havadan suya giren ışın ----------
P = (200, 150); G = 50; K = kir(G)
B0, S0 = uzak(P, 150, -G), uzak(P, 160, 180 - K)
DUZ = uzak(P, 160, 180 - G)
KIRILMA = sahne("Işığın kırılması", ortamlar() + fener("lazer", B0, -G) + yol("y-g", [B0, P]) + yol("y-k", [P, S0])
    + kesik("dogrultu", [P, DUZ], "#fff", 2.5, tik=True) + isin("isin-g", [B0, P], tik=True) + isin("isin-k", [P, S0], TUR, tik=True) + foton("foton", *B0)
    + yazi("t-ad", 290, 40, ["IŞIĞIN KIRILMASI"], boy=17, renk=SARI) + yazi("l-dg", 344, 212, ["kırılmasaydı"], boy=13))
HARITA = sahne("Işının adları", ortamlar() + fener("lazer", B0, -G)
    + aci("a-gelme", P, 52, -G, 0, "#ff8fb1", tik=True) + aci("a-kirilma", P, 62, 180, 180 - K, "#b79bff", tik=True)
    + kesik("normal", [(200, 30), (200, 278)], "#fff", 2.5, tik=True) + isin("isin-g", [B0, P], tik=True, gizli=False) + isin("isin-k", [P, S0], TUR, tik=True, gizli=False)
    + yazi("l-n", 200, 22, ["Normal (N)"]) + yazi("l-gelen", 78, 104, ["Gelen ışın"], renk=SARI) + yazi("l-kirilan", 316, 236, ["Kırılan ışın"], renk=TUR)
    + etiket("l-gelme", 184, 98, 222, 78, 268, 76, ["Gelme açısı"], renk="#ffb3c9") + etiket("l-kirilma", 208, 206, 176, 226, 128, 234, ["Kırılma açısı"], renk="#d3c4ff"))

# ---------- 4. bölüm: dalgıç ve balıkçı ----------
E_, D_ = (92, 97), (281.6, 240)      # balıkçının gözü, dalgıç
def balikci(id_, dy=0, op=1, gizli=False):
    return (f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}><g transform='translate(0 {dy})' opacity='{op}'><circle cx='86' cy='98' r='9' fill='#f2c9a5'/><path d='M74,95 H99 L93,87 H79 Z' fill='#d9a441'/>"
            "<path d='M78,108 Q86,104 94,108 L96,128 H76 Z' fill='#e0533d'/><path d='M80,127 H100 V146' stroke='#2b57a8' stroke-width='7' fill='none' stroke-linejoin='round' stroke-linecap='round'/>"
            "<path d='M90,113 L108,116' stroke='#f2c9a5' stroke-width='5' stroke-linecap='round'/><path d='M106,118 L140,84' stroke='#c98b4a' stroke-width='2.5' stroke-linecap='round'/></g></g>")
def dalgic(id_, y=240, op=1, gizli=False):
    return (f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}><g transform='translate(281.6 {y})' opacity='{op}'><path d='M8,4 L48,14' stroke='#22304f' stroke-width='13' stroke-linecap='round'/><path d='M46,13 L66,8 M46,15 L66,24' stroke='#22304f' stroke-width='6' stroke-linecap='round'/>"
            "<path d='M66,8 L80,2 M66,24 L80,28' stroke='#ffd166' stroke-width='6' stroke-linecap='round'/><rect x='14' y='-9' width='24' height='9' rx='4' fill='#c9d3f2' transform='rotate(14 26 -4)'/><circle r='10' fill='#22304f'/><circle cx='-3' cy='1' r='7' fill='#f2c9a5'/><rect x='-10' y='-4' width='11' height='7' rx='3' fill='#8fe0ff' stroke='#22304f' stroke-width='1.5'/></g></g>")
_dy = 29 - 97
GOL = sahne("Dalgıç ve balıkçı", ortamlar(ad=False)
    + "<path d='M0,146 H112 V156 H0 Z' fill='#a8703a'/><path d='M22,156 V236 M92,156 V236' stroke='#7e4f22' stroke-width='9'/>"
    + balikci("hayalet-b", _dy, .5, True) + balikci("balikci") + dalgic("hayalet-d", 191, .5, True) + dalgic("dalgic")
    + kesik("uz1", [P, (D_[0] - 4, 191)]) + kesik("uz2", [P, (92, 30)])
    + isin("r1", [(272, 230), P, (100, 101)]) + isin("r2", [(100, 101), P, (272, 230)])
    + balik("balik-1", 176, 252, gizli=True) + balik("balik-2", 176, 206, op=.5, gizli=True)
    + yazi("l-d1", 330, 176, ["Gördüğü yer"], boy=13) + yazi("l-b1", 168, 36, ["Gördüğü yer"], boy=13) + yazi("l-bl", 218, 200, ["görünen"], "start", 13) + yazi("l-bg", 218, 258, ["gerçek"], "start", 13))

IZLE = {
    "baslik": "Kalem neden kırık görünüyor?",
    "hap": [{"i": 0, "c": "Işık, başka bir saydam ortama geçerken {doğrultu ve hız|yalnız renk} değiştirir."},
            {"i": 3, "c": "Gelme açısı ve kırılma açısı {normale|su yüzeyine} göre ölçülür."}],
    "bolumler": [
        {"baslik": "Bardaktaki kalem", "sahne": BARDAK, "adimlar": [
            {"s": "Boş bir bardağın içinde bir kalem var. Kalem düz görünüyor.", "isaret": "kalem-duz", "vurgu": ["kalem-duz"]},
            {"s": "Şimdi bardağı suyla dolduralım. Kalem kırılmış gibi görünüyor!", "kapa": ["kalem-duz"], "ac": ["su", "kalem-ust", "kalem-alt"], "vurgu": ["kalem-alt"], "isaret": "kalem-alt"},
            {"s": "Kalem aslında sapasağlam. Kalemin suyun içindeki kısmından gözümüze ışık ışınları gelir.", "ac": ["goz", "gercek", "isin-su"], "vurgu": ["isin-su"], "isaret": "isin-su"},
            {"s": "Bu ışınlar sudan havaya geçerken doğrultu değiştirir. Biz de kalemin alt kısmını başka bir yerde görürüz.", "ac": ["isin-hava"], "vurgu": ["isin-hava"], "isaret": "goz"},
            {"s": "Bunun nedeni, suyun havadan daha yoğun bir ortam olmasıdır.", "ac": ["l-hava", "l-suy"], "vurgu": ["l-suy"], "isaret": "l-suy"},
            {"s": "Akılda kalsın: Kalem kırılmaz, ondan gelen ışınlar doğrultu değiştirir.", "vurgu": ["kalem-alt"], "isaret": "kalem-alt"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 1, "soru": "Kalemin yeri değişmiş gibi görünen kısmına dokun.", "hedef": "kalem-alt", "dokun": ["kalem-ust", "kalem-alt"]},
         "sor": {"soru": "Kalemin alt ucundan gelen ışınlar göze ulaşırken hangi yolu izledi?", "secenekler": ["Havadan suya geçti", "Sudan havaya geçti"], "dogru": 1,
                 "ipucu": "Işınların nereden yola çıktığından söz eden cümleyi hatırla."}},
        {"baslik": "Işık nasıl kırılır?", "sahne": KIRILMA, "adimlar": [
            {"s": "Burada iki saydam ortam var: üstte hava, altta su.", "vurgu": ["t-hava", "t-su"], "isaret": "sinir"},
            {"s": "Havadan suya, eğik bir ışık ışını gönderelim.", "ac": ["isin-g"], "vurgu": ["lazer"], "isaret": "lazer"},
            {"s": "Işın suya girince dümdüz gitmedi. Doğrultusu değişti.", "ac": ["isin-k"], "vurgu": ["isin-k"], "isaret": "isin-k"},
            {"s": "Kesikli çizgiye bak. Işın kırılmasaydı bu yoldan dümdüz giderdi.", "ac": ["dogrultu", "l-dg"], "vurgu": ["dogrultu"], "isaret": "dogrultu"},
            {"s": "Yalnız doğrultusu değil, suya geçince hızı da değişir.", "ac": ["foton"], "yol": {"n": "foton", "p": ["y-g", "y-k"]}},
            {"s": "Işığın yoğunluğu farklı bir saydam ortama geçerken doğrultu ve hız değiştirmesine ışığın kırılması denir.", "kapa": ["foton"], "ac": ["t-ad"], "vurgu": ["t-ad"], "isaret": "t-ad"},
            {"s": "Akılda kalsın: Işık, başka bir saydam ortama eğik geçerken kırılır.", "vurgu": ["sinir"], "isaret": "sinir"}],
         "ozet": [1, 2, 3, 5],
         "sor": {"soru": "Işın suda gerçekte hangi yoldan gitti? Dokun.", "hedef": "isin-k", "ad": "Kırılan ışın",
                 "ipucu": "Işının suya girince ne yaptığından söz eden cümleyi hatırla."}},
        {"baslik": "Çizgilerin adları", "sahne": HARITA, "adimlar": [
            {"s": "Bu resimdeki çizgilerin birer adı var. Şimdi onları tanıyalım.", "vurgu": ["isin-g", "isin-k"], "isaret": "isin-g"},
            {"s": "Işının yüzeye değdiği yerden dik bir kesikli çizgi çizeriz. Buna yüzeyin normali denir, kısaca N harfiyle gösterilir.", "ac": ["normal", "l-n"], "vurgu": ["normal", "l-n"], "isaret": "l-n"},
            {"s": "Yüzeye ulaşan ışına gelen ışın denir. Öbür ortama geçip doğrultu değiştiren ışın ise kırılan ışındır.", "ac": ["l-gelen", "l-kirilan"], "vurgu": ["l-gelen", "l-kirilan"], "isaret": "l-kirilan"},
            {"s": "Gelen ışın ile normal arasındaki açı, gelme açısıdır.", "ac": ["a-gelme", "l-gelme"], "vurgu": ["a-gelme", "l-gelme"], "isaret": "l-gelme"},
            {"s": "Kırılan ışın ile normal arasındaki açı da kırılma açısıdır.", "ac": ["a-kirilma", "l-kirilma"], "vurgu": ["a-kirilma", "l-kirilma"], "isaret": "l-kirilma"},
            {"s": "Dikkat et: Açıları su yüzeyinden değil, normalden ölçeriz.", "vurgu": ["normal"], "isaret": "l-n"},
            {"s": "Akılda kalsın: İki ışın, bir normal ve iki açı.", "isaret": None}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Yüzeye dik çizilen çizgi hangisi? Dokun.", "hedef": "normal", "dokun": ["normal", "isin-g", "isin-k"]},
         "sor": {"soru": "Kırılma açısı hangisi? Dokun.", "hedef": "a-kirilma", "ad": "Kırılma açısı", "ipucu": "Açının adında hangi ışının adı geçiyor? O ışından söz eden cümleyi hatırla."}},
        {"baslik": "Dalgıç ve balıkçı", "sahne": GOL, "adimlar": [
            {"s": "Balıkçı iskelede oturuyor, dalgıç suyun içinde. Bakalım birbirlerini nerede görüyorlar?", "vurgu": ["balikci", "dalgic"], "isaret": "balikci"},
            {"s": "Dalgıçtan gelen ışınlar sudan havaya geçerken kırılır ve balıkçının gözüne ulaşır.", "ac": ["r1"], "vurgu": ["r1"], "isaret": "dalgic"},
            {"s": "Balıkçı ışınları dümdüz geliyormuş gibi algılar. Bu yüzden dalgıcı olduğundan daha yakında görür.", "ac": ["uz1", "hayalet-d", "l-d1"], "vurgu": ["hayalet-d"], "isaret": "hayalet-d"},
            {"s": "Şimdi dalgıç yukarı baksın. Işınlar bu kez havadan suya geçerken kırılır.", "kapa": ["r1", "uz1", "hayalet-d", "l-d1"], "ac": ["r2"], "vurgu": ["r2"], "isaret": "dalgic"},
            {"s": "Dalgıç, balıkçıyı olduğundan daha uzakta görür.", "ac": ["uz2", "hayalet-b", "l-b1"], "vurgu": ["hayalet-b"], "isaret": "hayalet-b"},
            {"s": "Göldeki balıkların yüzeye yakın görünmesinin nedeni de ışığın kırılmasıdır.", "kapa": ["r2", "uz2", "hayalet-b", "l-b1"], "ac": ["balik-1", "balik-2", "l-bl", "l-bg"], "vurgu": ["balik-2"], "isaret": "balik-2"},
            {"s": "Akılda kalsın: Işık kırılınca cisimleri bulundukları yerden farklı bir yerde görürüz.", "kapa": ["balik-1", "balik-2", "l-bl", "l-bg"], "isaret": None}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 4, "soru": "Balıkçının gerçekten oturduğu yere dokun.", "hedef": "balikci", "dokun": ["balikci", "hayalet-b"]},
         "sor": {"soru": "İskeledeki balıkçı, dalgıcı nerede görür?", "secenekler": ["Olduğundan daha yakında", "Olduğundan daha uzakta"], "dogru": 0,
                 "ipucu": "Balıkçının ışınları nasıl algıladığından söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Işığın Kırılması": {"bolum": 1, "kadar": 6, "vurgu": ["isin-k"], "klip": [1, 6]},
        "Yüzeyin Normali": {"bolum": 2, "kadar": 2, "vurgu": ["normal", "l-n"], "klip": [1, 2]},
        "Gelen Işın": {"bolum": 2, "kadar": 3, "vurgu": ["isin-g", "l-gelen"], "klip": [2, 3]},
        "Kırılan Işın": {"bolum": 2, "kadar": 3, "vurgu": ["isin-k", "l-kirilan"], "klip": [2, 3]},
        "Gelme Açısı": {"bolum": 2, "kadar": 4, "vurgu": ["a-gelme", "l-gelme"], "klip": [3, 4]},
        "Kırılma Açısı": {"bolum": 2, "kadar": 5, "vurgu": ["a-kirilma", "l-kirilma"], "klip": [4, 5]},
        "Görünen Yer": {"bolum": 3, "kadar": 3, "vurgu": ["hayalet-d"], "klip": [1, 3]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
