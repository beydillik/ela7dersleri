# Fen 2. dönem u4k2 — Kırılma Kanunları ve Renkler · İzle verisi (kitap s. 19–22)
# Kaynak: s. 19 (dört kanun, şekiller 2–4; sudaki balık), s. 20 (beyaz ışık, prizma, iki kırılma, sabun köpüğü), s. 22 (yağmur damlalarında kırılma → gökkuşağı).
# Kitap dışı basitleştirme: "aynı kâğıda çizilebilir" (düzlem benzetmesi), yarış yolları. Prizmadaki renk açıları abartılı çizildi.
import os, runpy
I = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_isik.py")); globals().update({k: v for k, v in I.items() if not k.startswith("__")})

P = (200, 150); G = 50; K = kir(G)
B0, S0, DUZ = uzak(P, 150, -G), uzak(P, 160, 180 - K), uzak(P, 160, 180 - G)
def donme(id_, a, b, r, renk="#57d68d"):   # doğrultudan ışına dönüş oku (a → b derece)
    p, q = uzak(P, r, a), uzak(P, r, b)
    t = b + (12 if a > b else -12) * -1
    u = uzak(P, r, b + (7 if a > b else -7)); 
    return f"<g id='{id_}' class='iz-gizli'><path d='M{p[0]},{p[1]} A{r},{r} 0 0 {1 if b > a else 0} {q[0]},{q[1]}' fill='none' stroke='{renk}' stroke-width='4'/>{ucgen(u, q, 1, renk, 9)}</g>"
KAGIT = "<g id='kagit' class='iz-gizli'><path d='M58,34 H326 L344,52 V282 H58 Z' fill='#fff' fill-opacity='.16' stroke='#fff' stroke-width='2'/><path d='M326,34 V52 H344' fill='none' stroke='#fff' stroke-width='2'/></g>"
HS = sahne("Havadan suya geçen ışın", ortamlar() + KAGIT + fener("lazer", B0, -G) + yol("y-g", [B0, P]) + yol("y-k", [P, S0])
    + aci("a-gelme", P, 52, -G, 0, "#ff8fb1") + aci("a-kirilma", P, 62, 180, 180 - K, "#b79bff")
    + kesik("dogrultu", [P, DUZ], "#c9d3f2", 2.5) + kesik("normal", [(200, 30), (200, 278)], "#fff", 2.5) + isin("isin-g", [B0, P]) + isin("isin-k", [P, S0], TUR)
    + donme("don", 180 - G + 1, 180 - K - 4, 118) + foton("foton", *B0)
    + yazi("l-n", 200, 22, ["Normal"]) + yazi("l-az", 62, 138, ["az yoğun"], "start", 13, "#c9d3f2") + yazi("l-cok", 40, 172, ["çok yoğun"], "start", 13, "#e6f5ff")
    + yazi("l-gelme", 262, 104, ["Gelme açısı"], renk="#ffb3c9") + yazi("l-kirilma", 142, 226, ["Kırılma açısı"], renk="#d3c4ff"))

# Sudan havaya: suda 35,2°, havada 50°
W0, A0, DZ2 = uzak(P, 122, 180 + K), uzak(P, 150, G), uzak(P, 140, K)
SH = sahne("Sudan havaya geçen ışın", ortamlar() + fener("lazer2", W0, 180 + K) + balik("balik", W0[0] - 14, W0[1] + 8, gizli=True) + goz("goz", A0[0] + 20, A0[1] - 14, -1)
    + aci("a-gelme", P, 62, 180, 180 + K, "#ff8fb1") + aci("a-kirilma", P, 52, 0, G, "#b79bff")
    + kesik("dogrultu", [P, DZ2], "#c9d3f2", 2.5, tik=True) + kesik("normal", [(200, 30), (200, 278)], "#fff", 2.5, gizli=False) + isin("isin-g", [W0, P], tik=True) + isin("isin-k", [P, A0], TUR, tik=True)
    + donme("don", K + 1, G - 4, 112)
    + yazi("l-n", 200, 22, ["Normal"], gizli=False) + yazi("l-az", 62, 138, ["az yoğun"], "start", 13, "#c9d3f2") + yazi("l-cok", 40, 172, ["çok yoğun"], "start", 13, "#e6f5ff")
    + yazi("l-gelme", 262, 226, ["Gelme açısı"], renk="#ffb3c9") + yazi("l-kirilma", 134, 104, ["Kırılma açısı"], renk="#d3c4ff"))

_serit = lambda id_, y, renk, dolgu, hiz, ek="": (f"<g id='{id_}' class='iz-gizli {hiz}'><rect x='30' y='{y}' width='340' height='74' rx='16' fill='{dolgu}' stroke='{renk}' stroke-width='2.5'/>{ek}"
    + "".join(f"<path class='iz-akis' d='M48,{y + d} H352' stroke='#ffd166' stroke-width='5' stroke-linecap='round' style='stroke-dasharray:10 17'/>" for d in (24, 38, 52)) + "</g>")
DIK = sahne("Dik gelen ışın ve ışığın hızı", "<g id='dik'>" + ortamlar() + fener("lazer3", (200, 48), 0) + kesik("dn", [(200, 60), (200, 284)], "#fff", 2) + isin("isin-dik", [(200, 48), (200, 150), (200, 284)], kal=4)
    + yol("y-d1", [(200, 50), (200, 150)]) + yol("y-d2", [(200, 150), (200, 280)]) + foton("foton", 200, 50) + "<path id='dikaci' class='iz-gizli' d='M200,136 H214 V150' fill='none' stroke='#fff' stroke-width='2.5'/>"
    + yazi("l-dik", 222, 132, ["dik (90°)"], "start", 14) + "</g>"
    + "<g id='yaris' class='iz-gizli'>" + zemin() + yazi("t-yaris", 200, 40, ["Işık nerede hızlı?"], boy=18, renk=SARI, gizli=False) + "</g>"
    + _serit("yol-hava", 62, "#c9d3f2", "#33457c", "iz-hizli") + _serit("yol-su", 178, "#8fd0ff", "#2673b4", "iz-agir", "".join(f"<path d='M{x},190 q8,-6 16,0 q8,6 16,0' fill='none' stroke='#8fd0ff' stroke-width='2'/>" for x in (60, 170, 280)))
    + yazi("l-yh", 40, 154, ["Hava: az yoğun, ışık hızlı"], "start", 14) + yazi("l-ys", 40, 270, ["Su: çok yoğun, ışık yavaş"], "start", 14, "#8fd0ff"))

RENK = ["#ff4b4b", "#ff9a3c", "#ffe14d", "#46d06a", "#4aa3ff", "#4256d6", "#9b4be0"]
ADLAR = ["kırmızı", "turuncu", "sarı", "yeşil", "mavi", "lacivert", "mor"]
_t = [.42 + .013 * i * 1.15 for i in range(8)]
_c = [(r1(170 + 80 * t), r1(60 + 155 * t)) for t in _t]
_e = [(312, 122 + 18 * i) for i in range(8)]
GIR = (130, 137.5)
_yel = "".join(f"<path d='M{GIR[0]},{GIR[1]} L{_c[i][0]},{_c[i][1]} L{_c[i + 1][0]},{_c[i + 1][1]} Z' fill='{RENK[i]}' opacity='.75'/><path d='M{_c[i][0]},{_c[i][1]} L{_e[i][0]},{_e[i][1]} L{_e[i + 1][0]},{_e[i + 1][1]} L{_c[i + 1][0]},{_c[i + 1][1]} Z' fill='{RENK[i]}'/>" for i in range(7))
_yay = lambda cx, cy, R, w: "".join(f"<path d='M{cx - R + w * i},{cy} A{R - w * i},{R - w * i} 0 0 1 {cx + R - w * i},{cy}' fill='none' stroke='{RENK[i]}' stroke-width='{w + .6}'/>" for i in range(7))
PRIZMA = sahne("Prizma ve renkler", "<g id='renkler' class='iz-gizli'>" + _yel + "</g>"
    + "<path id='prizma' d='M170,60 L90,215 L250,215 Z' fill='#cfeaff' fill-opacity='.22' stroke='#e6f5ff' stroke-width='3' stroke-linejoin='round'/><path d='M170,60 L250,215 L276,196 L190,56 Z' fill='#cfeaff' fill-opacity='.12' stroke='#e6f5ff' stroke-width='1.5' stroke-linejoin='round'/>"
    + isin("isin-b", [(18, 176), GIR], "#ffffff", 6)
    + f"<g id='giris' class='iz-gizli'><circle cx='{GIR[0]}' cy='{GIR[1]}' r='13' fill='#fff' fill-opacity='.12' stroke='{SARI}' stroke-width='3'/></g><g id='cikis' class='iz-gizli'><circle cx='{(_c[0][0] + _c[7][0]) / 2:.1f}' cy='{(_c[0][1] + _c[7][1]) / 2:.1f}' r='16' fill='#fff' fill-opacity='.12' stroke='{SARI}' stroke-width='3'/></g>"
    + yazi("l-beyaz", 50, 200, ["beyaz ışık"], boy=14) + "<g id='l-adlar' class='iz-gizli'>" + "".join(f"<text x='318' y='{135 + 18 * i}' fill='{'#8f9dff' if i == 5 else '#c08cf0' if i == 6 else RENK[i]}' font-size='14' font-weight='700'>{a}</text>" for i, a in enumerate(ADLAR)) + "</g>"
    + "<g id='doga' class='iz-gizli'><rect width='400' height='300' fill='#7db7e8'/><path d='M0,236 Q100,206 200,232 T400,226 V300 H0 Z' fill='#4f9e4a'/>" + _yay(200, 240, 170, 9)
    + "<g fill='#e9f1fb'><ellipse cx='62' cy='60' rx='40' ry='18'/><ellipse cx='88' cy='48' rx='28' ry='18'/></g>" + "".join(f"<path d='M{x},{y} q-4,8 0,11 q4,-3 0,-11 Z' fill='#e6f5ff'/>" for x, y in ((44, 86), (62, 98), (80, 86), (98, 96), (50, 116), (88, 118))) + "</g>"
    + "<g id='kopuk' class='iz-gizli'>" + "".join(f"<g transform='translate({x} {y})'><circle r='{r}' fill='#fff' fill-opacity='.18' stroke='#fff' stroke-width='1.5'/><path d='M{-r * .75:.1f},{-r * .2:.1f} A{r * .78:.1f},{r * .78:.1f} 0 0 1 {r * .1:.1f},{-r * .77:.1f}' stroke='#ff7ad1' stroke-width='4' fill='none' stroke-linecap='round'/><path d='M{r * .72:.1f},{r * .2:.1f} A{r * .75:.1f},{r * .75:.1f} 0 0 1 {-r * .1:.1f},{r * .74:.1f}' stroke='#46d0c0' stroke-width='4' fill='none' stroke-linecap='round'/><path d='M{-r * .5:.1f},{r * .1:.1f} A{r * .5:.1f},{r * .5:.1f} 0 0 1 {r * .1:.1f},{-r * .5:.1f}' stroke='#ffe14d' stroke-width='3' fill='none' stroke-linecap='round'/></g>" for x, y, r in ((170, 196, 30), (232, 214, 22), (212, 158, 17))) + "</g>")

IZLE = {
    "baslik": "Kırılmanın kuralları ve renkler",
    "hap": [{"i": 1, "c": "Az yoğundan çok yoğuna geçen ışın normale {yaklaşır|paralel gider}."},
            {"i": 4, "c": "Beyaz ışık prizmada kırılarak {renklerine ayrılır|söner}."}],
    "bolumler": [
        {"baslik": "Havadan suya", "sahne": HS, "adimlar": [
            {"s": "Işığın kırılmasının kuralları vardır. Birinci kural: Gelen ışın, normal ve kırılan ışın aynı düzlemdedir.", "ac": ["kagit", "normal", "l-n", "isin-g", "isin-k"], "vurgu": ["kagit"], "isaret": "l-n"},
            {"s": "Yani üçünü de aynı kâğıdın üzerine çizebilirsin.", "vurgu": ["kagit"], "isaret": "kagit"},
            {"s": "Şimdi ışını izle. Az yoğun havadan, çok yoğun suya geçiyor.", "kapa": ["kagit"], "ac": ["foton", "l-az", "l-cok"], "yol": {"n": "foton", "p": ["y-g", "y-k"]}},
            {"s": "Işın suda dümdüz gitmedi, normale yaklaşacak şekilde kırıldı.", "kapa": ["foton"], "ac": ["dogrultu", "don"], "vurgu": ["don"], "isaret": "don"},
            {"s": "Normale yaklaşınca aradaki açı küçülür. Bu yüzden kırılma açısı, gelme açısından küçüktür.", "ac": ["a-gelme", "a-kirilma", "l-gelme", "l-kirilma"], "vurgu": ["a-kirilma", "l-kirilma"], "isaret": "l-kirilma"},
            {"s": "Akılda kalsın: Az yoğundan çok yoğuna geçen ışın, normale yaklaşır.", "kapa": ["a-gelme", "a-kirilma", "l-gelme", "l-kirilma"], "vurgu": ["normal"], "isaret": "l-n"}],
         "ozet": [0, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Kırılan ışın hangi çizgiye yaklaştı? Dokun.", "hedef": "normal", "dokun": ["normal", "dogrultu"]},
         "sor": {"soru": "Işık havadan suya geçti. Hangi açı daha büyüktür?", "secenekler": ["Gelme açısı", "Kırılma açısı"], "dogru": 0, "ipucu": "İki açıyı karşılaştıran cümleyi hatırla."}},
        {"baslik": "Sudan havaya", "sahne": SH, "adimlar": [
            {"s": "Bu kez lazer suyun içinde. Işın sudan yola çıkacak.", "vurgu": ["lazer2"], "isaret": "lazer2"},
            {"s": "Işın, çok yoğun sudan az yoğun havaya geçti ve kırıldı.", "ac": ["isin-g", "isin-k", "l-az", "l-cok"], "vurgu": ["isin-g", "isin-k"], "isaret": "isin-k"},
            {"s": "Kesikli çizgiye bak. Işın normalden uzaklaşacak şekilde kırıldı.", "ac": ["dogrultu", "don"], "vurgu": ["don"], "isaret": "don"},
            {"s": "Normalden uzaklaşınca açı büyür. Bu yüzden kırılma açısı, gelme açısından büyüktür.", "ac": ["a-gelme", "a-kirilma", "l-gelme", "l-kirilma"], "vurgu": ["a-kirilma", "l-kirilma"], "isaret": "l-kirilma"},
            {"s": "Sudaki balığı da böyle görürüz. Balıktan gelen ışınlar havaya geçerken normalden uzaklaşır ve gözümüze ulaşır.", "kapa": ["lazer2", "a-gelme", "a-kirilma", "l-gelme", "l-kirilma", "don"], "ac": ["balik", "goz"], "vurgu": ["balik"], "isaret": "balik"},
            {"s": "Akılda kalsın: Çok yoğundan az yoğuna geçen ışın, normalden uzaklaşır.", "isaret": "l-n", "vurgu": ["normal"]}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 2, "soru": "Normalden uzaklaşan ışın hangisi? Dokun.", "hedef": "isin-k", "dokun": ["isin-g", "isin-k"]},
         "sor": {"soru": "Bu resimde gelen ışın hangisi? Dokun.", "hedef": "isin-g", "ad": "Gelen ışın (suyun içindeki)", "ipucu": "Işının nereden yola çıktığından söz eden cümleyi hatırla."}},
        {"baslik": "Dik ışın ve ışığın hızı", "sahne": DIK, "adimlar": [
            {"s": "Peki ışın su yüzeyine tam dik gelirse ne olur?", "ac": ["dikaci", "l-dik"], "vurgu": ["l-dik"], "isaret": "lazer3"},
            {"s": "Dik gelen ışın, öbür ortama kırılmadan geçer. Dümdüz yoluna devam eder.", "ac": ["isin-dik"], "vurgu": ["isin-dik"], "isaret": "isin-dik"},
            {"s": "Ama bir şeyi yine de değişir. Işık suda aynı hızda gitmez.", "ac": ["foton"], "yol": {"n": "foton", "p": ["y-d1", "y-d2"]}},
            {"s": "Şimdi iki yol düşün. Işık birinde havada, birinde suda ilerliyor.", "kapa": ["dik"], "ac": ["yaris", "yol-hava", "yol-su"], "isaret": "yol-hava"},
            {"s": "Havada ışık hızlıdır. Su daha yoğun olduğu için ışık orada yavaşlar.", "ac": ["l-yh", "l-ys"], "vurgu": ["yol-su", "l-ys"], "isaret": "l-ys"},
            {"s": "Işık sudan yeniden havaya çıkarsa tekrar hızlanır.", "vurgu": ["yol-hava", "l-yh"], "isaret": "l-yh"},
            {"s": "Akılda kalsın: Saydam ortamın yoğunluğu arttıkça ışığın hızı azalır.", "kapa": ["l-yh", "l-ys"], "isaret": "t-yaris"}],
         "ozet": [1, 3, 4, 6],
         "ara": {"sonra": 4, "soru": "Işığın yavaşladığı yol hangisi? Dokun.", "hedef": "yol-su", "dokun": ["yol-hava", "yol-su"]},
         "sor": {"soru": "Işık sudan yeniden havaya çıkınca ne olur?", "secenekler": ["Hızlanır", "Yavaşlar"], "dogru": 0, "ipucu": "İki yolu karşılaştırdığımız cümleleri hatırla."}},
        {"baslik": "Beyaz ışığın renkleri", "sahne": PRIZMA, "adimlar": [
            {"s": "Güneş ışığına beyaz ışık denir. Aslında içinde bütün renkler vardır.", "ac": ["isin-b", "l-beyaz"], "vurgu": ["isin-b"], "isaret": "l-beyaz"},
            {"s": "Beyaz ışığı saydam bir prizmaya gönderelim. Işık prizmaya girerken kırılır.", "ac": ["giris"], "vurgu": ["giris"], "isaret": "giris"},
            {"s": "Prizmadan çıkarken yeniden kırılır. Böylece renklere ayrılır.", "ac": ["cikis", "renkler"], "vurgu": ["cikis"], "isaret": "cikis"},
            {"s": "Renkler şöyle sıralanır: kırmızı, turuncu, sarı, yeşil, mavi, lacivert ve mor.", "kapa": ["giris", "cikis"], "ac": ["l-adlar"], "vurgu": ["renkler"], "isaret": "l-adlar"},
            {"s": "Gökkuşağı da böyle oluşur. Güneş ışığı, yağmur damlalarında kırılır.", "kapa": ["l-adlar", "l-beyaz"], "ac": ["doga"], "vurgu": [], "isaret": "doga"},
            {"s": "Sabun köpüğünde de bazen gökkuşağının renklerini görebilirsin.", "ac": ["kopuk"], "vurgu": ["kopuk"], "isaret": "kopuk"},
            {"s": "Akılda kalsın: Beyaz ışık bütün renklerden oluşur.", "kapa": ["doga", "kopuk"], "isaret": "prizma"}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 2, "soru": "Beyaz ışık ilk nerede kırıldı? Dokun.", "hedef": "giris", "dokun": ["giris", "cikis"]},
         "sor": {"soru": "Prizmaya girip çıkan ışık kaç kez kırılır?", "secenekler": ["Bir kez", "İki kez"], "dogru": 1, "ipucu": "Işığın prizmadaki yolculuğundan söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Aynı Düzlem": {"bolum": 0, "kadar": 1, "vurgu": ["kagit"], "klip": [0, 2]},
        "Normale Yaklaşma": {"bolum": 0, "kadar": 4, "vurgu": ["don", "isin-k"], "klip": [2, 5]},
        "Normalden Uzaklaşma": {"bolum": 1, "kadar": 3, "vurgu": ["don", "isin-k"], "klip": [0, 4]},
        "Dik Gelen Işın": {"bolum": 2, "kadar": 2, "vurgu": ["isin-dik"], "klip": [0, 3]},
        "Işığın Hızı": {"bolum": 2, "kadar": 5, "vurgu": ["yol-su"], "klip": [3, 6]},
        "Prizma": {"bolum": 3, "kadar": 4, "vurgu": ["prizma"], "klip": [0, 4]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
