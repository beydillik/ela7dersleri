# Matematik 2. dönem u5k1 — Üçgenin Yardımcı Elemanları · İzle verisi (kitap s. 16–18, 21)
# Dört katlama kitaptaki sırayla: AB ile AC üst üste (s. 16), B köşesi BC üzerine (s. 17), B ile C üst üste (s. 17), orta nokta ile A (s. 18).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ucgen.py")).items() if not k.startswith("__")})
A, B, C = (130, 46), (46, 216), (346, 216)
D, E, F = aciort(A, B, C), ayak(A, B, C), orta(B, C)
P = kesis(F, (F[0], 0), A, C)          # orta dikmenin AC'yi kestiği yer
HARF = harf("l-A", A, "A", 0, -14) + harf("l-B", B, "B", -14, 12) + harf("l-C", C, "C", 14, 8)
KOSE = lambda r=6: tnokta("k-A", A, r=r, tik=False) + tnokta("k-B", B, r=r, tik=False) + tnokta("k-C", C, r=r, tik=False)
IZ = f"<g id='iz0'>{poly([A, B, C], 'none', SOLUK, 2, ' stroke-dasharray=' + chr(39) + '5 5' + chr(39))}</g>"
kagit = lambda sabit, katlanan, u, v: IZ + "<g id='kagit'>" + poly(sabit, KAGIT, KAGIT, 1.5) + kat("kat", katlanan, u, v) + "</g>"

# Soru üçgeni: tepeden inen üç çizgi, hepsi aynı renk; her birinin kendi işareti var
def uc_cizgi(a, b, c):
    d, e, f = aciort(a, b, c), ayak(a, b, c), orta(b, c)
    s = lambda id_, u, isaret: grup(id_, alan(a, u, 16) + cizgi(a, u, "#cfe0ff", 4) + isaret + f"<circle cx='{u[0]:.1f}' cy='{u[1]:.1f}' r='16' fill='#ffffff' fill-opacity='0.01'/>" + nokta(u, "#cfe0ff", 7), "", True)
    return "<g id='soruOrn' class='iz-gizli'>" + ucgen(a, b, c, "#26315a") + s("q-yuk", e, dik(e, a, c if e[0] < f[0] else b)) + s("q-aci", d, yay(a, b, d, 34) + yay(a, d, c, 40)) + s("q-kor", f, esit(b, f, 2) + esit(f, c, 2)) + "</g>"

B1 = svg("Kâğıdı katlayınca açı ikiye bölünür", kagit([A, D, C], [A, B, D], A, D) + KOSE() + HARF
         + grup("y-iz", cizgi(A, D, ACO, 5, ciz=True) + nokta(D, ACO, 6), "iz-gizli") + grup("y-yay", yay(A, B, D, 40, "#c2255c", 4) + yay(A, D, C, 46, "#c2255c", 4), "iz-gizli")
         + yazi("e-ad", 285, 74, "açıortay", ACO, 22, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + ucgen((170, 50), (60, 202), (316, 202), "#26315a") + cizgi((170, 50), aciort((170, 50), (60, 202), (316, 202)), ACO, 4)
         + yay((170, 50), (60, 202), (316, 202), 30) + yazi(None, 226, 52, "80°", SARI, 20) + yazi(None, yayyeri((170, 50), (60, 220), aciort((170, 50), (60, 202), (316, 202)), 62)[0], yayyeri((170, 50), (60, 220), aciort((170, 50), (60, 202), (316, 202)), 62)[1] + 7, "?", ACIK, 22) + "</g>"
         + kay("y-p1", *PB, 296, 110, 372, 170) + kay("y-p2", 296, 110, *PB, 372, 170) + pisi(*PB))
BOLUM1 = {"baslik": "İlk katlama", "sahne": B1, "adimlar": [
    ad("Miyav, ben Pisi! Bir üçgenin kenarları ve açıları vardır. Bunlara temel eleman denir.", vurgu=["kagit"]),
    ad("Üçgene özel çizgiler de çizeriz. Onlara yardımcı eleman denir. Dört tanesini kâğıt katlayarak bulalım.", vurgu=["kagit"]),
    ad("İlk katlama: A köşesinden katla. İki yan kenar üst üste gelsin.", sinif={"kat": "+b"}, ac=["kat-arka"]),
    ad("Kâğıdı aç. Kat izi, A açısını iki eş açıya böldü.", sinif={"kat": "-b"}, kapa=["kat-arka"], ac=["y-iz", "y-yay"], vurgu=["y-yay"]),
    ad("Açıyı iki eş açıya bölüp karşı kenara uzanan bu çizgiye açıortay denir.", ac=["e-ad"], vurgu=["y-iz"], yol=["y-p1"]),
    ad("Akılda kalsın: Açıortay, açıyı iki eş parçaya böler.", vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Bu üçgenin tepe açısına açıortay çizdik.", kapa=["iz0", "kagit", "k-A", "k-B", "k-C", "l-A", "l-B", "l-C", "y-iz", "y-yay", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [2, 3, 4], "ara": {"sonra": 3, "soru": "Kat izi hangi köşeden çıkıyor? Dokun.", "hedef": "k-A", "dokun": ["k-A", "k-B", "k-C"]},
  "sor": {"soru": "Bütün açı 80°. Soru işaretli açı kaç derecedir?", "secenekler": ["80°", "40°"], "dogru": 1, "ipucu": "Açıortayın ne yaptığını söyleyen cümleyi hatırla."}}

B2 = svg("Kâğıdı alt kenar üst üste gelecek biçimde katla", kagit([A, E, C], [A, B, E], A, E) + KOSE() + HARF
         + grup("y-iz", cizgi(A, E, YUK, 5, ciz=True) + nokta(E, YUK, 6), "iz-gizli") + grup("y-dik", dik(E, A, C, 18, "#c2255c", 4), "iz-gizli")
         + grup("y-parca", cizgi((B[0] + 3, 234), (E[0] - 4, 234), SARI, 5) + cizgi((E[0] + 4, 234), (C[0] - 3, 234), SARI, 5), "iz-gizli")
         + yazi("e-ad", 285, 74, "yükseklik", YUK, 22, "iz-gizli") + uc_cizgi((104, 46), (56, 214), (356, 214))
         + kay("y-p1", *PB, 296, 110, 372, 170) + kay("y-p2", 296, 110, *PB, 372, 170) + pisi(*PB))
BOLUM2 = {"baslik": "İkinci katlama", "sahne": B2, "adimlar": [
    ad("Kâğıdı yeniden düz koy. Bu kez alt kenarı kendi üstüne katlayacağız.", vurgu=["kagit"]),
    ad("A köşesinin hizasından katla. B köşesi, alt kenarın üstüne gelsin.", sinif={"kat": "+b"}, ac=["kat-arka"]),
    ad("Kâğıdı aç. Kat izi, alt kenarla doksan derecelik açı yapıyor.", sinif={"kat": "-b"}, kapa=["kat-arka"], ac=["y-iz", "y-dik"], vurgu=["y-dik"]),
    ad("Köşeden karşı kenara çizilen bu dikmeye yükseklik denir.", ac=["e-ad"], vurgu=["y-iz"], yol=["y-p1"]),
    ad("Alttaki iki parçaya bak: Biri kısa, biri uzun. Yükseklik kenarı ortalamak zorunda değil.", ac=["y-parca"], vurgu=["y-parca"]),
    ad("Akılda kalsın: Yükseklik, köşeden karşı kenara dik iner.", vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Üç çizginin üstündeki işaretlere dikkatle bak.", kapa=["iz0", "kagit", "k-A", "k-B", "k-C", "l-A", "l-B", "l-C", "y-iz", "y-dik", "y-parca", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 2, "soru": "Doksan dereceyi gösteren işaret nerede? Dokun.", "hedef": "y-dik", "dokun": ["y-dik", "k-A", "k-C"]},
  "sor": {"soru": "Bu üç çizgiden yükseklik olana dokun.", "hedef": "q-yuk", "ad": "kenara dik inen çizgi", "ipucu": "Katlanan kâğıdın açılınca nasıl bir açı bıraktığını anlatan cümleyi hatırla."}}

B3 = svg("Kâğıdı iki köşesi üst üste gelecek biçimde katla", kagit([A, B, F, P], [P, F, C], P, F) + KOSE() + HARF
         + grup("y-iz", cizgi((F[0], 84), (F[0], 252), ODK, 5, ciz=True), "iz-gizli") + tnokta("k-F", F, ODK, 7, "iz-gizli", False)
         + grup("y-es", esit(B, F, 2, "#c2255c", 9, 4) + esit(F, C, 2, "#c2255c", 9, 4), "iz-gizli") + grup("y-dik", dik(F, (F[0], 0), C, 18, "#c2255c", 4), "iz-gizli")
         + yazi("e-ad", 296, 74, "kenar orta dikme", ODK, 19, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + ucgen((250, 60), (50, 200), (330, 200), "#26315a") + cizgi((190, 60), (190, 232), ODK, 4) + dik((190, 200), (190, 0), (330, 200), 14)
         + yazi(None, 120, 226, "?", ACIK, 20) + yazi(None, 260, 226, "?", ACIK, 20) + yazi(None, 190, 262, "alt kenarın tamamı 12 cm", SARI, 16) + "</g>"
         + kay("y-p1", *PB, 160, 34, 380, 30) + kay("y-p2", 160, 34, *PB, 380, 30) + pisi(*PB))
BOLUM3 = {"baslik": "Üçüncü katlama", "sahne": B3, "adimlar": [
    ad("Şimdi köşeden katlamıyoruz. C köşesini tut, B köşesinin üstüne getir.", sinif={"kat": "+b"}, ac=["kat-arka"]),
    ad("Kâğıdı aç. Kat izi, alt kenarı iki eşit parçaya böldü.", sinif={"kat": "-b"}, kapa=["kat-arka"], ac=["y-iz", "k-F", "y-es"], vurgu=["y-es"]),
    ad("Üstelik kat izi alt kenara dik.", ac=["y-dik"], vurgu=["y-dik"]),
    ad("Kenarı dik kesip iki eşit parçaya ayıran bu çizgiye kenar orta dikme denir.", ac=["e-ad"], vurgu=["y-iz"]),
    ad("Kat izini yukarı doğru takip et. Bu üçgende A köşesinden geçmiyor.", vurgu=["k-A"], yol=["y-p1"]),
    ad("Akılda kalsın: Kenar orta dikme hem ortada hem diktir.", vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Bu üçgenin alt kenarına kenar orta dikme çizdik.", kapa=["iz0", "kagit", "k-A", "k-B", "k-C", "k-F", "l-A", "l-B", "l-C", "y-iz", "y-es", "y-dik", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 3, "soru": "Alt kenarın tam ortası neresi? Dokun.", "hedef": "k-F", "dokun": ["k-B", "k-F", "k-C"], "gizle": ["y-es"]},
  "sor": {"soru": "Alt kenarın iki parçası kaçar santimetredir?", "secenekler": ["4 cm ve 8 cm", "6 cm ve 6 cm"], "dogru": 1, "ipucu": "Kâğıt açılınca alt kenarda ne gördüğümüzü anlatan cümleyi hatırla."}}

B4 = svg("Köşeyi alt kenardaki bir noktayla birleştir", grup("ucg", ucgen(A, B, C, KAGIT, "#8a6d3b", 2.5)) + grup("y-od", cizgi((F[0], 84), (F[0], 252), ODK, 5) + dik(F, (F[0], 0), C, 16, "#c2255c", 4), "iz-gizli")
         + grup("y-ko", cizgi(A, F, "#1f9d55", 5, ciz=True), "iz-gizli") + grup("y-es", esit(B, F, 2, "#c2255c", 9, 4) + esit(F, C, 2, "#c2255c", 9, 4)) + KOSE() + tnokta("k-F", F, KOR, 7, "", False) + HARF + harf("l-F", F, "F", -16, 24)
         + yazi("e-ad", 296, 60, "kenarortay", KOR, 20, "iz-gizli") + yazi("e-od", 296, 92, "kenar orta dikme", ODK, 16, "iz-gizli") + uc_cizgi((296, 46), (44, 214), (344, 214))
         + kay("y-p1", *PB, 160, 30, 380, 20) + kay("y-p2", 160, 30, *PB, 380, 20) + pisi(*PB))
BOLUM4 = {"baslik": "Dördüncü çizgi", "sahne": B4, "adimlar": [
    ad("Katlayarak alt kenarın orta noktasını bulmuştuk. Bu noktanın adı F olsun.", vurgu=["k-F"]),
    ad("Şimdi cetveli al. F noktasını, karşısındaki A köşesiyle birleştir.", ac=["y-ko"], vurgu=["k-A"], yol=["y-p1"]),
    ad("Bir kenarın ortasını karşı köşeyle birleştiren doğru parçasına kenarortay denir.", ac=["e-ad"], vurgu=["y-ko"]),
    ad("Kenarortay hep köşeden çıkar. Kenara dik olması gerekmez.", vurgu=["k-A"]),
    ad("Kenar orta dikme ise hep diktir. Köşeden geçmesi gerekmez.", ac=["y-od", "e-od"], vurgu=["y-od"]),
    ad("Akılda kalsın: Kenarortay, köşeyi karşı kenarın ortasına bağlar.", kapa=["y-od", "e-od"], vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Yeni üçgende üç çizgi var, işaretlerine bak.", kapa=["ucg", "y-ko", "y-es", "k-A", "k-B", "k-C", "k-F", "l-A", "l-B", "l-C", "l-F", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 4, "soru": "Hangi çizgi köşeden geçmiyor? Dokun.", "hedef": "y-od", "dokun": ["y-ko", "y-od"]},
  "sor": {"soru": "Bu üç çizgiden kenarortay olana dokun.", "hedef": "q-kor", "ad": "köşeyi kenarın ortasına bağlayan çizgi", "ipucu": "F noktasını nasıl bulduğumuzu anlatan cümleyi hatırla."}}
IZLE = {"baslik": "Pisi katlıyor: üçgenin yardımcı elemanları",
        "hap": [{"i": 1, "c": "Açıortay, {bir açıyı|bir kenarı} iki eş parçaya böler."}, {"i": 4, "c": "Kenarortay, köşeyi karşı kenarın {ortasına|ucuna} bağlar."}],
        "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4],
        "kartlar": {"Temel ve Yardımcı Eleman": {"bolum": 0, "kadar": 2, "vurgu": ["kagit"], "klip": [0, 2]},
                    "Açıortay": {"bolum": 0, "kadar": 5, "vurgu": ["y-iz"], "klip": [2, 5]},
                    "Yükseklik": {"bolum": 1, "kadar": 4, "vurgu": ["y-iz"], "klip": [1, 5]},
                    "Kenar Orta Dikme": {"bolum": 2, "kadar": 4, "vurgu": ["y-iz"], "klip": [0, 5]},
                    "Kenarortay": {"bolum": 3, "kadar": 3, "vurgu": ["y-ko"], "klip": [0, 3]},
                    "Kenarortay mı, Orta Dikme mi?": {"bolum": 3, "kadar": 5, "vurgu": ["y-od"], "klip": [3, 6]}}}
