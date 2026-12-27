# Matematik 2. dönem u5k4 — Kenarortay İnşası · İzle verisi (kitap s. 28–30)
# s. 28'deki orta dikme adımları (iki yay, iki kesişim, birleştirme) ile s. 28–29'daki kenarortay inşası birleştirildi. "Açıklık yarıdan büyük olmalı" açıklaması bizimdir (yaylar ancak o zaman kesişir).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ucgen.py")).items() if not k.startswith("__")})
A, B, C = (120, 34), (76, 178), (276, 178); F = orta(B, C); r = 115
h = (r * r - 100 * 100) ** .5; K, L = (F[0], F[1] - h), (F[0], F[1] + h)
UC = grup("ucg", ucgen(A, B, C, "#26315a"))
KOSE = tnokta("k-A", A, ACIK, 6, "", False) + tnokta("k-B", B, ACIK, 6, "", False) + tnokta("k-C", C, ACIK, 6, "", False) + harf("l-A", A, "A", -16, 2) + harf("l-B", B, "B", -15, 8) + harf("l-C", C, "C", 15, 8)
YB, YC = yayciz(B, r, -52, 52, ACO), yayciz(C, r, 232, 128, ACO)
SONK = ["ucg", "k-A", "k-B", "k-C", "l-A", "l-B", "l-C"]
yol = kay("y-p1", *PB, 340, 60, 392, 170) + kay("y-p2", 340, 60, *PB, 392, 170)

QA, QB, QC = (236, 50), (60, 206), (330, 206)
S1 = svg("Kenarortay için iki nokta gerekir", UC + grup("y-hedef", cizgi(A, F, KOR, 4, True), "iz-gizli") + tnokta("k-F", F, KOR, 8, "iz-gizli", False) + KOSE + harf("l-soru", F, "?", 0, 28, SARI, 24, "iz-gizli")
         + grup("arac-c", cetvel(120, 236, 150), "iz-gizli") + grup("arac-p", pergel((306, 170), (352, 170), 78), "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + ucgen(QA, QB, QC, "#26315a") + harf(None, QA, "A", 16, 0) + "".join(tnokta(i, p, "#cfe0ff", 9) for i, p in (("q-bc", orta(QB, QC)), ("q-ab", orta(QA, QB)), ("q-ac", orta(QA, QC)))) + "</g>" + yol + pisi(*PB))
B1 = {"baslik": "Plan yapalım", "sahne": S1, "adimlar": [
    ad("A köşesinden bir kenarortay çizeceğiz. Kenarortay iki noktayı birleştirir.", ac=["y-hedef"], vurgu=["y-hedef"]),
    ad("Birinci nokta hazır: A köşesi.", vurgu=["k-A"]),
    ad("İkinci nokta, karşı kenarın tam ortası. Onu bizim bulmamız gerekiyor.", ac=["k-F", "l-soru"], vurgu=["k-F"]),
    ad("İki aracımız var: pergel ve ölçüsüz cetvel. Bu cetvelde sayı yok, onunla ölçemeyiz.", ac=["arac-c", "arac-p"], vurgu=["arac-c"]),
    ad("Akılda kalsın: Önce orta nokta bulunur, sonra köşeyle birleştirilir.", vurgu=["k-F", "k-A"]),
    ad("Şimdi sıra sende. Yeni üçgende A köşesinden kenarortay çizeceğiz.", kapa=SONK + ["y-hedef", "k-F", "l-soru", "arac-c", "arac-p"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 4], "ara": {"sonra": 3, "soru": "Yalnız düz çizgi çizmeye yarayan araç hangisi? Dokun.", "hedef": "arac-c", "dokun": ["arac-c", "arac-p"]},
  "sor": {"soru": "A köşesinden çıkan kenarortay için hangi orta nokta gerekir? Dokun.", "hedef": "q-bc", "ad": "A köşesinin karşısındaki kenarın ortası", "ipucu": "Bizim bulmamız gereken noktadan söz eden cümleyi hatırla."}}

S2 = svg("Pergelle iki yay", UC + grup("yB", YB, "iz-gizli") + grup("yC", YC, "iz-gizli") + KOSE + grup("pB", pergel(B, (B[0] + r, B[1])), "iz-gizli") + grup("pC", pergel(C, (C[0] - r, C[1])), "iz-gizli")
         + tnokta("n-K", K, SARI, 8, "iz-gizli", False) + tnokta("n-L", L, SARI, 8, "iz-gizli", False) + harf("l-K", K, "K", 20, 4, SARI, 17, "iz-gizli") + harf("l-L", L, "L", 20, 12, SARI, 17, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + cizgi((70, 170), (290, 170), ACIK, 5) + nokta((70, 170), ACIK, 7) + nokta((290, 170), ACIK, 7) + harf(None, (70, 170), "B", -4, 30) + harf(None, (290, 170), "C", 4, 30) + yayciz((70, 170), 135, -48, 48, ACO).replace(" class='iz-ciz' pathLength='1'", "")
         + cizgi((70, 170), (70 + 135 * .8, 170 - 135 * .6), SARI, 2.5, True) + yazi(None, 104, 116, "5 cm", SARI, 18) + yazi(None, 282, 120, "? cm", SARI, 18) + "</g>" + yol + pisi(*PB))
B2 = {"baslik": "Pergel iş başında", "sahne": S2, "adimlar": [
    ad("Pergelin sivri ucunu B köşesine koy. Açıklığı, kenarın yarısından büyük olsun.", ac=["pB"], vurgu=["pB"]),
    ad("Bir yay çiz.", ac=["yB"], vurgu=["yB"]),
    ad("Pergelin açıklığını hiç bozma. Sivri ucu C köşesine taşı ve bir yay daha çiz.", kapa=["pB"], ac=["pC", "yC"], vurgu=["pC"]),
    ad("Yaylar biri yukarıda biri aşağıda, iki yerde kesişti. Bu noktalar K ve L olsun.", kapa=["pC"], ac=["n-K", "n-L", "l-K", "l-L"], vurgu=["n-K", "n-L"], yol=["y-p1"]),
    ad("Bu iki nokta, B köşesine de C köşesine de eşit uzaklıktadır.", vurgu=["n-K", "n-L"]),
    ad("Akılda kalsın: İki yay, aynı açıklık.", vurgu=["yB", "yC"]),
    ad("Şimdi sıra sende. B köşesinden bir yay çizdik.", kapa=SONK + ["yB", "yC", "n-K", "n-L", "l-K", "l-L"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [0, 2, 3], "ara": {"sonra": 3, "soru": "Yayların kesiştiği üstteki nokta hangisi? Dokun.", "hedef": "n-K", "dokun": ["n-K", "n-L", "k-A"]},
  "sor": {"soru": "C köşesinden yay çizerken pergel kaç santimetre açık olmalı?", "secenekler": ["5 cm", "3 cm"], "dogru": 0, "ipucu": "Sivri ucu taşırken neyi bozmamamız gerektiğini hatırla."}}

S3 = svg("Cetvelle iki çizgi", UC + grup("yay", YB + YC) + grup("y-kl", cizgi((K[0], K[1] - 18), (L[0], L[1] + 12), ODK, 4, ciz=True), "iz-gizli") + grup("y-ko", cizgi(A, F, KOR, 5, ciz=True), "iz-gizli") + grup("y-es", esit(B, F, 2) + esit(F, C, 2), "iz-gizli")
         + KOSE + tnokta("n-K", K, SARI, 7, "", False) + tnokta("n-L", L, SARI, 7, "", False) + harf("l-K", K, "K", 20, 4, SARI) + harf("l-L", L, "L", 20, 12, SARI) + tnokta("k-F", F, KOR, 8, "iz-gizli", False) + harf("l-F", F, "F", 27, 22, KOR, 17, "iz-gizli")
         + yazi("e-ad", 330, 46, "kenarortay", KOR, 17, "iz-gizli") + kay("y-p1", *PB, 340, 90, 392, 170) + kay("y-p2", 340, 90, *PB, 392, 170)
         + "<g id='soruOrn' class='iz-gizli'>" + (lambda a, b, c: (lambda f: ucgen(a, b, c, "#26315a") + "".join(grup(i, alan(p, q, 16) + cizgi(p, q, "#cfe0ff", 5), "", True) for i, p, q in (("q-kl", (f[0], 66), (f[0], 268)), ("q-kc", a, f), ("q-yan", a, c))) + esit(b, f, 2) + esit(f, c, 2) + dik(f, (f[0], 0), b, 14))(orta(b, c)))((270, 46), (50, 204), (326, 204)) + "</g>" + pisi(*PB))
B3 = {"baslik": "Cetvel iş başında", "sahne": S3, "adimlar": [
    ad("Şimdi sıra cetvelde. K ile L noktalarını birleştir.", ac=["y-kl"], vurgu=["n-K", "n-L"]),
    ad("Bu çizgi, alt kenarın orta dikmesidir. Kenarı tam ortadan keser.", ac=["y-es", "k-F", "l-F"], vurgu=["y-es"]),
    ad("Aradığımız orta noktayı bulduk. Adı F olsun.", vurgu=["k-F"], yol=["y-p1"]),
    ad("Cetveli bir kez daha kullan. F noktasını A köşesiyle birleştir.", ac=["y-ko"], vurgu=["y-ko"]),
    ad("İşte kenarortay! Yaylar ve orta dikme yalnızca yardım etti.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Akılda kalsın: Son çizgi, orta noktayı köşeye bağlar.", vurgu=["y-ko"]),
    ad("Şimdi sıra sende. Bu yeni üçgende üç kalın çizgi var.", kapa=SONK + ["yay", "y-kl", "y-ko", "y-es", "n-K", "n-L", "l-K", "l-L", "k-F", "l-F", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [0, 2, 3], "ara": {"sonra": 2, "soru": "Alt kenarın orta noktası hangisi? Dokun.", "hedef": "k-F", "dokun": ["k-F", "n-K", "n-L"]},
  "sor": {"soru": "Bu çizimde kenarortay hangi çizgidir? Dokun.", "hedef": "q-kc", "ad": "köşeyi orta noktaya bağlayan çizgi", "ipucu": "Cetveli ikinci kez kullandığımız cümleyi hatırla."}}

A4, B4_, C4 = (200, 40), (112, 200), (288, 200); F4 = orta(B4_, C4)
S4 = svg("İkizkenar üçgende kenarortay", grup("u1", ucgen(A4, B4_, C4, "#26315a") + esit(A4, B4_) + esit(A4, C4)) + grup("yay", yayciz(B4_, 112, -50, 50) + yayciz(C4, 112, 230, 130), "iz-gizli")
         + grup("y-od", cizgi((200, 20), (200, 278), ODK, 5, ciz=True), "iz-gizli") + tnokta("k-A", A4, SARI, 8, "", False) + tnokta("k-B", B4_, ACIK, 6, "", False) + tnokta("k-F", F4, KOR, 8, "iz-gizli", False)
         + yazi("e-iki", 76, 60, "ikizkenar", ACIK, 17) + yazi("e-esk", 76, 60, "eşkenar", ACIK, 17, "iz-gizli")
         + "<g id='u2' class='iz-gizli'>" + (lambda a, b, c: ucgen(a, b, c, "#26315a") + "".join(cizgi(p, orta(q, s), KOR, 4) + esit(q, orta(q, s)) + esit(orta(q, s), s) for p, q, s in ((a, b, c), (b, a, c), (c, a, b))))((200, 44), (105, 208.5), (295, 208.5)) + "</g>"
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(grup(i, f"<rect x='{x}' y='70' width='112' height='140' rx='14' fill='#26315a' stroke='#3a4570' stroke-width='2'/>" + ucgen(*[(x + p, 200 - q) for p, q in t], "#33406e", ACIK, 3)
             + "".join(esit((x + t[m][0], 200 - t[m][1]), (x + t[n][0], 200 - t[n][1]), 1, k=7) for m, n in e), "", True) for i, x, t, e in (
             ("q-1", 14, ((20, 100), (14, 14), (98, 14)), ()), ("q-2", 144, ((56, 108), (18, 14), (94, 14)), ((0, 1), (0, 2))), ("q-3", 274, ((92, 84), (12, 14), (100, 14)), ()))) + "</g>"
         + kay("y-p1", *PB, 330, 70, 392, 170) + kay("y-p2", 330, 70, *PB, 392, 170) + pisi(*PB))
B4 = {"baslik": "Kısa yol var mı?", "sahne": S4, "adimlar": [
    ad("Bu üçgenin iki yan kenarı eşit. Alt kenarına aynı yolla başlayalım.", ac=["yay"], vurgu=["u1"]),
    ad("Yayların kesiştiği yerleri birleştir. Çizgi, A köşesinin tam üstünden geçti!", ac=["y-od", "k-F"], vurgu=["k-A"], yol=["y-p1"]),
    ad("Ayrıca birleştirmeye gerek kalmadı. Orta dikme burada kenarortayın da üstünde.", vurgu=["y-od"]),
    ad("Eşkenar üçgende bu kısa yol her üç kenarda da işe yarar.", kapa=["u1", "yay", "y-od", "k-A", "k-B", "k-F", "e-iki"], ac=["u2", "e-esk"], vurgu=["u2"]),
    ad("Akılda kalsın: Eşit yan kenarlar varsa, orta dikme köşeden de geçer.", vurgu=["u2"]),
    ad("Şimdi sıra sende. Üç üçgenin alt kenarına orta dikme çizeceğiz.", kapa=["u2", "e-esk"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 2, "soru": "Orta dikme hangi köşeden geçti? Dokun.", "hedef": "k-A", "dokun": ["k-A", "k-B"]},
  "sor": {"soru": "Hangi üçgende orta dikme üst köşeden de geçer? Dokun.", "hedef": "q-2", "ad": "ortadaki üçgen", "ipucu": "Üçgenin yan kenarlarından söz eden cümleyi hatırla."}}
IZLE = {"baslik": "Pisi inşa ediyor: kenarortay",
        "hap": [{"i": 1, "c": "İki yay da {aynı|farklı} pergel açıklığıyla çizilir."}, {"i": 4, "c": "Son adımda orta nokta, karşısındaki {köşeyle|kenarla} birleştirilir."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Pergel ve Ölçüsüz Cetvel": {"bolum": 0, "kadar": 4, "vurgu": ["arac-c", "arac-p"], "klip": [2, 5]},
                    "Önce Orta Nokta": {"bolum": 0, "kadar": 3, "vurgu": ["k-F"], "klip": [0, 3]},
                    "İki Yay, Aynı Açıklık": {"bolum": 1, "kadar": 4, "vurgu": ["n-K", "n-L"], "klip": [0, 5]},
                    "K ile L'yi Birleştir": {"bolum": 2, "kadar": 3, "vurgu": ["k-F"], "klip": [0, 3]},
                    "Köşeyle Birleştir": {"bolum": 2, "kadar": 5, "vurgu": ["y-ko"], "klip": [2, 5]},
                    "Orta Dikme Yetince": {"bolum": 3, "kadar": 3, "vurgu": ["y-od"], "klip": [0, 4]}}}
