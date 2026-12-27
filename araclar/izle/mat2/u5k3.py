# Matematik 2. dönem u5k3 — Kesişim Noktaları ve Ağırlık Merkezi · İzle verisi (kitap s. 22–25)
# Kitap dışı: üçgeni kalem ucunda dengede tutma benzetmesi (ağırlık merkezi adının nereden geldiğini sezdirmek için).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ucgen.py")).items() if not k.startswith("__")})
def uc(f, a, b, c, renk, w=4, ciz=True): return [grup("", cizgi(p, f(p, q, r), renk, w, ciz=ciz)).replace(" id=''", "") for p, q, r in ((a, b, c), (b, a, c), (c, a, b))]
merkez = lambda f, a, b, c: kesis(a, f(a, b, c), b, f(b, a, c))
ko = lambda p, q, r: orta(q, r)

# 1. bölüm
A, B, C = (150, 44), (56, 214), (330, 214)
A2, B2, C2 = (96, 120), (40, 214), (344, 214)
I, I2 = merkez(aciort, A, B, C), merkez(aciort, A2, B2, C2)
u1 = uc(aciort, A, B, C, ACO); u2 = uc(aciort, A2, B2, C2, ACO)
acilar = lambda a, b, c: "".join(yay(p, q, aciort(p, q, r), 26, SARI, 3) + yay(p, aciort(p, q, r), r, 32, SARI, 3) for p, q, r in ((a, b, c), (b, a, c), (c, a, b)))
S1 = svg("Üç açıortayın kesiştiği nokta", grup("u1", ucgen(A, B, C, "#26315a") + acilar(A, B, C)) + "".join(grup(f"c{i + 1}", x, "iz-gizli") for i, x in enumerate(u1)) + tnokta("n1", I, SARI, 8, "iz-gizli", False)
         + "<g id='u2' class='iz-gizli'>" + ucgen(A2, B2, C2, "#26315a") + acilar(A2, B2, C2) + "".join(u2) + nokta(I2, SARI, 8) + "</g>"
         + "<g id='u3' class='iz-gizli'>" + ucgen((90, 60), (90, 220), (310, 220), "#26315a") + dik((90, 220), (90, 60), (310, 220), 16) + "</g>"
         + grup("y-ic", yazi(None, 276, 60, "hep içeride", SARI, 19), "iz-gizli") + kay("y-p1", *PB, 290, 96, 380, 170) + kay("y-p2", 290, 96, *PB, 380, 170) + pisi(*PB))
B1 = {"baslik": "Üç açıortay", "sahne": S1, "adimlar": [
    ad("Her üçgenin üç açısı vardır. Öyleyse üç açıortay çizebiliriz.", vurgu=["u1"]),
    ad("Birinci açıortayı çizelim. Şimdi ikincisi.", ac=["c1", "c2"]),
    ad("Üçüncüsü de aynı noktadan geçti! Üç açıortay tek bir noktada kesişir.", ac=["c3", "n1"], vurgu=["n1"], yol=["y-p1"]),
    ad("Bir de geniş açılı üçgene bakalım. Kesişim noktası yine içeride.", kapa=["u1", "c1", "c2", "c3", "n1"], ac=["u2"], vurgu=["u2"]),
    ad("Akılda kalsın: Açıortaylar hangi üçgende olursa olsun iç bölgede kesişir.", ac=["y-ic"], vurgu=["y-ic"]),
    ad("Şimdi sıra sende. Bu üçgenin bir açısı doksan derece.", kapa=["u2", "y-ic"], ac=["u3"], yol=["y-p2"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 2, "soru": "Üç açıortayın buluştuğu noktaya dokun.", "hedef": "n1", "dokun": ["n1", "t-A1", "t-C1"]},
  "sor": {"soru": "Bu üçgenin açıortayları nerede kesişir?", "secenekler": ["Dik açının köşesinde", "Üçgenin iç bölgesinde"], "dogru": 1, "ipucu": "Geniş açılı üçgene baktığımızda ne gördüğümüzü hatırla."}}
B1["sahne"] = S1.replace("<g id='u2'", tnokta("t-A1", A, ACIK, 6, "", False) + tnokta("t-C1", C, ACIK, 6, "", False) + "<g id='u2'", 1)
B1["adimlar"][3]["kapa"] += ["t-A1", "t-C1"]

# 2. bölüm: ağırlık merkezi
A, B, C = (126, 40), (52, 196), (340, 196); G = merkez(ko, A, B, C)
u = uc(ko, A, B, C, KOR); M = [orta(B, C), orta(A, C), orta(A, B)]
es = esit(B, M[0], 1) + esit(M[0], C, 1) + esit(A, M[1], 2) + esit(M[1], C, 2) + esit(A, M[2], 3) + esit(M[2], B, 3)
QA, QB, QC = (270, 50), (60, 210), (336, 210); QG = merkez(ko, QA, QB, QC); QM = orta(QB, QC); QN = orta(QA, QB)
qes = esit(QB, QM, 1) + esit(QM, QC, 1) + esit(QA, QN, 2) + esit(QN, QB, 2) + esit(QA, orta(QA, QC), 3) + esit(orta(QA, QC), QC, 3)
KL = (200, 176)
dz = lambda p: (p[0] - G[0] + KL[0], (p[1] - G[1]) * .22 + KL[1])
S2 = svg("Üç kenarortayın kesiştiği nokta", grup("u1", ucgen(A, B, C, "#26315a") + es + "".join(nokta(p, KOR, 6) for p in M)) + "".join(grup(f"c{i + 1}", x, "iz-gizli") for i, x in enumerate(u)) + tnokta("n1", G, SARI, 8, "iz-gizli", False)
         + "<g id='denge' class='iz-gizli'><path d='M194,178 h12 v84 h-12 Z' fill='#ffa94d' stroke='#1b2340' stroke-width='2'/>" + poly([dz(A), dz(B), dz(C)], "#4fc3a1", ACIK, 3) + "<path d='M200,170 l-6,12 h12 Z' fill='#f3e6c8' stroke='#1b2340' stroke-width='1.6'/>" + nokta(KL, SARI, 6) + "</g>"
         + yazi("e-ad", 276, 60, "ağırlık merkezi", SARI, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + ucgen(QA, QB, QC, "#26315a") + "".join(uc(ko, QA, QB, QC, "#cfe0ff", 3, False)) + qes + "".join(tnokta(i, p, "#cfe0ff", 9) for i, p in (("q-g", QG), ("q-a", QA), ("q-m", QM), ("q-n", QN))) + "</g>"
         + kay("y-p1", *PB, 290, 92, 384, 170) + kay("y-p2", 290, 92, *PB, 384, 170) + pisi(*PB))
B2_ = {"baslik": "Dengede duran üçgen", "sahne": S2, "adimlar": [
    ad("Şimdi kenarların orta noktalarını işaretledik. Aynı sayıda çizgisi olan parçalar eşit.", vurgu=["u1"]),
    ad("Her orta noktayı karşı köşeyle birleştirelim. Üç kenarortay çizdik.", ac=["c1", "c2", "c3"]),
    ad("Onlar da tek noktada kesişti. Bu noktaya ağırlık merkezi denir.", ac=["n1", "e-ad"], vurgu=["n1"], yol=["y-p1"]),
    ad("Karton bir üçgeni bu noktadan kalem ucuna koyarsan dengede durur.", kapa=["u1", "c1", "c2", "c3", "n1"], ac=["denge"], vurgu=["denge"]),
    ad("Ağırlık merkezi de her üçgende iç bölgededir.", kapa=["denge"], ac=["u1", "c1", "c2", "c3", "n1"], vurgu=["n1"]),
    ad("Akılda kalsın: Kenarortaylar ağırlık merkezinde kesişir.", vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Bu üçgende dört nokta işaretli.", kapa=["u1", "c1", "c2", "c3", "n1", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 5], "sor": {"soru": "Üçgenin ağırlık merkezine dokun.", "hedef": "q-g", "ad": "üç kenarortayın kesiştiği nokta", "ipucu": "Kalem ucundan söz eden cümleyi ve ondan öncekini hatırla."}}

# 3. bölüm: yükseklikler dar ve dik açılıda
A, B, C = (150, 44), (56, 214), (320, 214); H = merkez(ayak, A, B, C)
R, S_, T = (84, 214), (84, 60), (300, 214); RF = ayak(R, S_, T)
dd = lambda a, b, c: dik(ayak(a, b, c), a, c, 12) + dik(ayak(b, a, c), b, c, 12) + dik(ayak(c, a, b), c, b, 12)
QR, QS, QT = (200, 60), ara((200, 60), (60, 200), 1), (330, 190)   # dik açı yukarıda (eğik üçgen)
import math as _m
QS = (200 - 150 * _m.cos(_m.radians(48)), 60 + 150 * _m.sin(_m.radians(48))); QT = (200 + 190 * _m.cos(_m.radians(42)), 60 + 190 * _m.sin(_m.radians(42)))
QI = ((QR[0] + QS[0] + QT[0]) / 3, (QR[1] + QS[1] + QT[1]) / 3)
S3 = svg("Yüksekliklerin kesiştiği nokta", grup("u1", ucgen(A, B, C, "#26315a")) + "".join(grup(f"c{i + 1}", x, "iz-gizli") for i, x in enumerate(uc(ayak, A, B, C, YUK))) + grup("d1", dd(A, B, C), "iz-gizli") + tnokta("n1", H, SARI, 8, "iz-gizli", False)
         + "<g id='u2' class='iz-gizli'>" + ucgen(R, S_, T, "#26315a") + "</g>" + grup("y-dik", dik(R, S_, T, 18, SARI, 3.4), "iz-gizli")
         + grup("h1", cizgi(S_, R, YUK, 6, ciz=True), "iz-gizli") + grup("h2", cizgi(T, R, YUK, 6, ciz=True), "iz-gizli") + grup("h3", cizgi(R, RF, YUK, 5, ciz=True) + dik(RF, R, T, 12), "iz-gizli")
         + tnokta("n-S", S_, ACIK, 6, "iz-gizli", False) + tnokta("n-T", T, ACIK, 6, "iz-gizli", False) + tnokta("n2", R, SARI, 8, "iz-gizli", False)
         + yazi("e-dar", 286, 56, "dar açılı", ACIK, 17) + yazi("e-dik", 286, 56, "dik açılı", ACIK, 17, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + ucgen(QR, QS, QT, "#26315a") + dik(QR, QS, QT, 18, SARI, 3.4) + "".join(tnokta(i, p, "#cfe0ff", 9) for i, p in (("q-r", QR), ("q-s", QS), ("q-t", QT), ("q-i", QI))) + "</g>"
         + kay("y-p1", *PB, 290, 90, 384, 170) + kay("y-p2", 290, 90, *PB, 384, 170) + pisi(*PB))
B3 = {"baslik": "Yükseklikler buluşuyor", "sahne": S3, "adimlar": [
    ad("Yükseklikler biraz farklı davranır. Önce bütün açıları dar olan bir üçgen seçelim.", vurgu=["u1"]),
    ad("Üç yüksekliği çizdik. Dar açılı üçgende iç bölgede kesiştiler.", ac=["c1", "c2", "c3", "d1", "n1"], vurgu=["n1"], yol=["y-p1"]),
    ad("Şimdi dik açılı bir üçgen. Bir köşesinde doksan derecelik açı var.", kapa=["u1", "c1", "c2", "c3", "d1", "n1", "e-dar"], ac=["u2", "y-dik", "e-dik", "n-S", "n-T"], vurgu=["y-dik"]),
    ad("Birbirine dik iki kenar, zaten birer yüksekliktir.", ac=["h1", "h2"], vurgu=["h1", "h2"]),
    ad("Üçüncü yükseklik de dik açının köşesinden çıkar. Üçü bu köşede buluşur.", ac=["h3", "n2"], vurgu=["n2"]),
    ad("Akılda kalsın: Dar açılıda içeride, dik açılıda dik köşede.", vurgu=["n2"]),
    ad("Şimdi sıra sende. Bu üçgen biraz dönmüş, işaretlerine dikkatle bak.", kapa=["u2", "y-dik", "h1", "h2", "h3", "n2", "n-S", "n-T", "e-dik"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 3, 4], "ara": {"sonra": 2, "soru": "Doksan derecelik köşe hangisi? Dokun.", "hedef": "y-dik", "dokun": ["y-dik", "n-S", "n-T"]},
  "sor": {"soru": "Bu üçgenin yükseklikleri hangi noktada kesişir? Dokun.", "hedef": "q-r", "ad": "dik açının köşesi", "ipucu": "Birbirine dik iki kenardan söz eden cümleyi hatırla."}}

# 4. bölüm: geniş açılı
A, B, C = (176, 158), (76, 236), (296, 236); H = merkez(ayak, A, B, C); FB, FC, FA = ayak(B, A, C), ayak(C, A, B), ayak(A, B, C)
kucuk = lambda cx, cy, t, k: [(cx + x * k, cy + y * k) for x, y in t]
def acili(cx, cy, b, c, w):
    """Alt açıları b ve c olan üçgen; taban genişliği w, tabanın sol ucu (cx, cy)."""
    tb, tc = _m.tan(_m.radians(b)), _m.tan(_m.radians(c)); x = w * tc / (tb + tc); return (cx + x, cy - x * tb), (cx, cy), (cx + w, cy)
Q1, Q2 = acili(30, 190, 70, 50, 120), acili(190, 190, 40, 20, 180)
def qu(id_, t, s, ac):
    a, b, c = t; ort = (min(p[0] for p in t) + max(p[0] for p in t)) / 2
    return grup(id_, ucgen(a, b, c, "#26315a") + yazi(None, ort, 220, s, ACIK, 17))
S4 = svg("Geniş açılı üçgende yükseklikler", grup("u1", ucgen(A, B, C, "#26315a")) + grup("y-gen", yay(A, B, C, 20, SARI, 4), "iz-gizli")
         + grup("h1", cizgi(A, FA, YUK, 4, ciz=True) + dik(FA, A, C, 11), "iz-gizli") + grup("uza", cizgi(A, FB, SOLUK, 3, True) + cizgi(A, FC, SOLUK, 3, True), "iz-gizli")
         + grup("h2", cizgi(B, FB, YUK, 4, ciz=True) + dik(FB, B, C, 11), "iz-gizli") + grup("h3", cizgi(C, FC, YUK, 4, ciz=True) + dik(FC, C, B, 11), "iz-gizli")
         + grup("uz2", cizgi(FB, H, YUK, 3, True) + cizgi(FC, H, YUK, 3, True) + cizgi(A, H, YUK, 3, True), "iz-gizli") + tnokta("n1", H, SARI, 8, "iz-gizli", False) + tnokta("n-A", A, ACIK, 6, "", False) + tnokta("n-B", B, ACIK, 6, "", False)
         + yazi("e-gen", 70, 50, "geniş açılı", ACIK, 17)
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 90, 60, "1. üçgen", SARI, 17) + yazi(None, 280, 60, "2. üçgen", SARI, 17) + qu("s1", Q1, "70° · 60° · 50°", 0) + qu("s2", Q2, "40° · 120° · 20°", 0) + "</g>"
         + kay("y-p1", *PB, 340, 60, 390, 160) + kay("y-p2", 340, 60, *PB, 390, 160) + pisi(*PB))
B4 = {"baslik": "Yolu uzayan yükseklikler", "sahne": S4, "adimlar": [
    ad("Bu üçgenin üstteki açısı doksan dereceden büyük. Bu, geniş açılı bir üçgen.", ac=["y-gen"], vurgu=["y-gen"]),
    ad("Tepeden inen yükseklik kolay. Ama yandaki köşelerden dik inecek yer yok.", ac=["h1"], vurgu=["h1"]),
    ad("O zaman kenarları uzatırız. Yükseklikler bu uzantılara dik iner.", ac=["uza", "h2", "h3"], vurgu=["uza"]),
    ad("Yükseklikleri de uzatalım. Bu kez üçgenin dışında kesiştiler!", ac=["uz2", "n1"], vurgu=["n1"], yol=["y-p1"]),
    ad("Demek ki yüksekliklerin kesiştiği yer, üçgenin açılarına göre değişir.", vurgu=["u1"]),
    ad("Akılda kalsın: Geniş açılı üçgende yükseklikler dışarıda buluşur.", vurgu=["n1"]),
    ad("Şimdi sıra sende. İki üçgenin açılarını oku.", kapa=["u1", "y-gen", "h1", "uza", "h2", "h3", "uz2", "n1", "n-A", "n-B", "e-gen"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [2, 3, 5], "ara": {"sonra": 3, "soru": "Üç yüksekliğin buluştuğu yere dokun.", "hedef": "n1", "dokun": ["n1", "n-A", "n-B"]},
  "sor": {"soru": "Hangi üçgende yükseklikler dış bölgede kesişir?", "secenekler": ["1. üçgen", "2. üçgen"], "dogru": 1, "ipucu": "İlk cümlede üçgenin üstteki açısı için ne söylediğimi hatırla."}}
IZLE = {"baslik": "Pisi arıyor: çizgiler nerede buluşur?",
        "hap": [{"i": 1, "c": "Kenarortayların kesiştiği noktaya {ağırlık merkezi|kenar orta dikme} denir."}, {"i": 4, "c": "Geniş açılı üçgende yükseklikler {dış|iç} bölgede kesişir."}],
        "bolumler": [B1, B2_, B3, B4],
        "kartlar": {"Açıortayların Kesişimi": {"bolum": 0, "kadar": 3, "vurgu": ["n1"], "klip": [0, 5]},
                    "Ağırlık Merkezi": {"bolum": 1, "kadar": 3, "vurgu": ["n1"], "klip": [0, 4]},
                    "Hep İçeride Olanlar": {"bolum": 0, "kadar": 5, "vurgu": ["y-ic"], "klip": [3, 5]},
                    "Dar Açılıda Yükseklikler": {"bolum": 2, "kadar": 2, "vurgu": ["n1"], "klip": [0, 2]},
                    "Dik Açılıda Yükseklikler": {"bolum": 2, "kadar": 5, "vurgu": ["n2"], "klip": [2, 5]},
                    "Geniş Açılıda Yükseklikler": {"bolum": 3, "kadar": 4, "vurgu": ["n1"], "klip": [0, 4]}}}
