# Matematik 2. dönem u9k4 — Yamuğun Alanı · İzle verisi (kitap s. 191–195, 198)
# Kitaptan: 8, 12 ve 5 birimlik yamuk (s. 191), iki eş yamuk ve iki üçgen yöntemi (s. 192), 5, 9 ve 10 cm örneği (s. 193). Öteki sayılar ve "yüksekliği bulma" bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ort9.py")).items() if not k.startswith("__")})

# 1. bölüm: 12, 8, yükseklik 5; 1 birim = 15
P = [(24, 138), (204, 138), (162, 63), (42, 63)]; Q = [(204, 138), (324, 138), (342, 63), (162, 63)]
S1 = svg("Bir yamuk ve yanına ters çevrilip konan eşi", grup("t-y", pol(P, MAV)) + grup("t-q", pol(Q, TUR), "iz-gizli") + tikla("k-ust", 88, 50, 60, 24, hat(42, 63, 162, 63, SARI, 6)) + tikla("k-egik", 22, 94, 34, 36, hat(24, 138, 42, 63, ACIK, 5)) + grup("t-alt", hat(24, 138, 204, 138, SARI, 6)) + grup("t-h", hat(76, 63, 76, 138, YES, 5) + dikk(76, 138))
         + SY("e-8", 104, 44, "8", SARI, 22) + SY("e-12", 114, 164, "12", SARI, 22) + SY("e-5", 90, 108, "5", KOYU, 20) + SY("e-8b", 264, 164, "8", SARI, 22) + SY("e-1", 184, 206, "20 · 5 = 100 br²", ACIK, 25) + SY("e-2", 184, 246, "100 ÷ 2 = 50 br²", SARI, 27) + soru("iki eş yamuk:", "paralelkenar 64 cm²", s=32) + pisi(*PB))
B1 = {"baslik": "Eşini yanına koy", "sahne": S1, "adimlar": [
    ad("Yamuğun sarı kenarları birbirine paraleldir: 8 ve 12 birim. Aralarındaki dik uzaklık yüksekliktir: 5 birim.", ac=["e-8", "e-12", "e-5"], vurgu=["k-ust", "t-alt", "t-h"]),
    ad("Aynı yamuktan bir tane daha alalım. Ters çevirip yanına koyalım.", ac=["t-q"], vurgu=["t-q"]),
    ad("Bir paralelkenar oldu. Tabanı 12 + 8 = 20 birim.", ac=["e-8b"], vurgu=["e-12", "e-8b"]),
    ad("Paralelkenarın alanı 20 · 5 = 100 birimkare.", ac=["e-1"], vurgu=["e-1"]),
    ad("İçinde iki eş yamuk var. Birinin alanı 50 birimkare.", ac=["e-2"], vurgu=["e-2", "t-y"]),
    ad("Akılda kalsın: İki eş yamuk bir paralelkenar yapar.", vurgu=["t-y", "t-q"]),
    ad("Şimdi sıra sende.", kapa=["t-y", "t-q", "k-ust", "k-egik", "t-alt", "t-h", "e-8", "e-12", "e-5", "e-8b", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [1, 3, 4], "ara": {"sonra": 1, "soru": "Hangi kenar, alt kenara paralel? Dokun.", "hedef": "k-ust", "dokun": ["k-ust", "k-egik"]},
  "sor": {"soru": "Bir yamuğun alanı kaç cm²?", "secenekler": ["32 cm²", "128 cm²"], "dogru": 0, "ipucu": "Paralelkenarın içinde kaç yamuk var?"}}
# 2. bölüm: 5, 9, 10; 1 birim = 14
S2 = svg("Paralel kenarları 5 cm ve 9 cm, yüksekliği 10 cm olan yamuk", grup("t-y", pol([(30, 186), (156, 186), (128, 46), (58, 46)], MAV) + hat(30, 186, 156, 186, SARI, 6) + hat(58, 46, 128, 46, SARI, 6) + dikk(76, 186)) + tikla("c-yuk", 62, 92, 28, 50, hat(76, 46, 76, 186, YES, 6)) + tikla("c-egik", 126, 92, 34, 50, hat(156, 186, 128, 46, ACIK, 5))
         + SY("e-5", 94, 36, "5 cm", SARI, 18) + SY("e-9", 94, 212, "9 cm", SARI, 18) + SY("e-10", 105, 154, "10 cm", KOYU, 16) + SY("e-1", 276, 62, "5 + 9 = 14", ACIK, 23) + SY("e-2", 276, 102, "14 · 10 = 140", ACIK, 23) + SY("e-3", 276, 142, "140 ÷ 2 = 70 cm²", SARI, 22) + SY("e-4", 200, 254, "(a + b) · h ÷ 2", ACIK, 25) + soru("paralel kenarlar 4 ve 6 cm", "yükseklik 3 cm", s=27) + pisi(*PB))
B2 = {"baslik": "Üç adımda alan", "sahne": S2, "adimlar": [
    ad("Paralel kenarlar 5 ve 9 santimetre, yükseklik 10 santimetre.", ac=["e-5", "e-9", "e-10"], vurgu=["t-y", "c-yuk"]),
    ad("Birinci adım: Paralel kenarları topla. 5 + 9 = 14.", ac=["e-1"], vurgu=["e-1"]),
    ad("İkinci adım: Yükseklikle çarp. 14 · 10 = 140.", ac=["e-2"], vurgu=["e-2"]),
    ad("Üçüncü adım: 2'ye böl. Çünkü iki yamuğun alanını bulmuştuk. 70 cm².", ac=["e-3"], vurgu=["e-3"]),
    ad("Harflerle yazalım. a ile b paralel kenarlar, h yükseklik.", ac=["e-4"], vurgu=["e-4"]),
    ad("Akılda kalsın: Paralel kenarları topla, yükseklikle çarp, 2'ye böl.", vurgu=["e-1", "e-2", "e-3"]),
    ad("Şimdi sıra sende.", kapa=["t-y", "c-yuk", "c-egik", "e-5", "e-9", "e-10", "e-1", "e-2", "e-3", "e-4"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 1, "soru": "Şimdi hangi çizginin uzunluğuyla çarpacağız? Dokun.", "hedef": "c-yuk", "dokun": ["c-yuk", "c-egik"]},
  "sor": {"soru": "Yamuğun alanı kaç cm²?", "secenekler": ["30 cm²", "15 cm²"], "dogru": 1, "ipucu": "Üç adımın üçünü de yaptın mı? Son adım neydi?"}}
# 3. bölüm: 10, 6, yükseklik 4; 1 birim = 22
A, B, C, D = (30, 150), (250, 150), (200, 62), (68, 62)
S3 = svg("Köşegeniyle iki üçgene ayrılmış yamuk", grup("t-y", pol([A, B, C, D], "#46527e")) + tikla("u-mavi", 120, 126, 100, 24, pol([A, B, C], MAV), "iz-gizli") + tikla("u-tur", 74, 62, 64, 40, pol([A, C, D], TUR), "iz-gizli") + grup("t-kos", hat(*A, *C, KIR, 5))
         + grup("t-h", hat(286, 62, 286, 150, YES, 4) + hat(278, 62, 294, 62, YES, 4) + hat(278, 150, 294, 150, YES, 4) + T_(322, 113, "4 cm", YES, 19)) + grup("t-10", T_(140, 176, "10 cm", ACIK, 19)) + grup("t-6", T_(134, 50, "6 cm", ACIK, 19)) + SY("e-1", 150, 208, "10 · 4 ÷ 2 = 20", MAV, 22) + SY("e-2", 150, 238, "6 · 4 ÷ 2 = 12", TUR, 22) + SY("e-3", 150, 274, "20 + 12 = 32 cm²", SARI, 25) + soru("üçgenler:", "15 cm² ve 9 cm²", s=34) + pisi(*PB))
B3 = {"baslik": "Bir çizgiyle böl", "sahne": S3, "adimlar": [
    ad("Kuralı unutursan bu yol kurtarır. Yamuğun bir köşegenini çizelim.", vurgu=["t-kos"]),
    ad("İki üçgen oldu: biri mavi, biri turuncu. İkisinin de yüksekliği 4 santimetre.", ac=["u-mavi", "u-tur"], vurgu=["u-mavi", "u-tur"]),
    ad("Mavi üçgenin tabanı 10 santimetre. Alanı 10 · 4 ÷ 2 = 20 cm².", ac=["e-1"], vurgu=["e-1"]),
    ad("Turuncu üçgenin tabanı 6 santimetre. Alanı 6 · 4 ÷ 2 = 12 cm².", ac=["e-2"], vurgu=["e-2"]),
    ad("Topla: 20 + 12 = 32 cm². Üç adımlı kural da aynı sonucu verir.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Bir köşegen, yamuğu iki üçgene ayırır.", vurgu=["t-kos"]),
    ad("Şimdi sıra sende. Yamuk iki üçgene ayrıldı.", kapa=["t-y", "u-mavi", "u-tur", "t-kos", "t-h", "t-10", "t-6", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 1, "soru": "Hangi üçgenin tabanı daha uzun? Dokun.", "hedef": "u-mavi", "dokun": ["u-mavi", "u-tur"]},
  "sor": {"soru": "Yamuğun alanı kaç cm²?", "secenekler": ["24 cm²", "12 cm²"], "dogru": 0, "ipucu": "Yamuk bu iki parçadan oluşuyor. Bir daha bölmek gerekir mi?"}}
# 4. bölüm: 7, 13, alan 60; 1 birim = 12
S4 = svg("Alanı 60 santimetrekare olan yamuğun yüksekliği aranıyor", grup("t-y", pol([(20, 148), (176, 148), (140, 76), (56, 76)], MAV) + hat(20, 148, 176, 148, SARI, 6) + hat(56, 76, 140, 76, SARI, 6) + hat(80, 76, 80, 148, YES, 5) + dikk(80, 148) + T_(98, 64, "7 cm", SARI, 18) + T_(98, 174, "13 cm", SARI, 18) + T_(108, 118, "h = ?", KOYU, 18))
         + SY("e-0", 278, 46, "alan = 60 cm²", ACIK, 21) + SY("e-1", 278, 84, "60 · 2 = 120", ACIK, 22) + SY("e-2", 278, 122, "7 + 13 = 20", ACIK, 22) + SY("e-3", 278, 162, "120 ÷ 20 = 6 cm", SARI, 22) + sec(("n-a", "n-b"), 204, ("120 ÷ 20", "120 − 20"), 112, x0=50, s=19) + soru("alan = 35 cm²", "paralel kenarlar 3 ve 7 cm", s=27) + pisi(*PB))
B4 = {"baslik": "Kayıp uzunluk", "sahne": S4, "adimlar": [
    ad("Alan 60 cm², paralel kenarlar 7 ve 13 santimetre. Yükseklik kayıp.", ac=["e-0"], vurgu=["t-y", "e-0"]),
    ad("Son adımda 2'ye bölmüştük. Geri alalım: 60 · 2 = 120.", ac=["e-1"], vurgu=["e-1"]),
    ad("Paralel kenarların toplamı 20. Yüksekliği hangi işlem verir?", ac=["e-2", "n-a", "n-b"], vurgu=["n-a", "n-b"]),
    ad("20 ile çarpmıştık, şimdi 20'ye böleriz: 120 ÷ 20 = 6 santimetre.", kapa=["n-a", "n-b"], ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Yükseklik için alanı 2 ile çarp, paralel kenarların toplamına böl.", vurgu=["e-1", "e-3"]),
    ad("Şimdi sıra sende.", kapa=["t-y", "e-0", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 2, "soru": "Yüksekliği hangi işlem verir? Dokun.", "hedef": "n-a", "dokun": ["n-a", "n-b"]},
  "sor": {"soru": "Yükseklik kaç cm?", "secenekler": ["3,5 cm", "7 cm"], "dogru": 1, "ipucu": "Kuralın son adımını geri aldın mı?"}}
IZLE = {"baslik": "Pisi yamuğu tamamlıyor", "karesiz": ["Özel Yamuklar"],
        "hap": [{"i": 0, "c": "İki eş yamuk bir {paralelkenar|üçgen} yapar."}, {"i": 1, "c": "Paralel kenarları {topla|çarp}, yükseklikle çarp, 2'ye böl."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Paralel Kenarlar ve Yükseklik": {"bolum": 0, "kadar": 1, "vurgu": ["k-ust", "t-alt", "t-h"], "klip": [0, 1]}, "İki Eş Yamuk": {"bolum": 0, "kadar": 5, "vurgu": ["t-y", "t-q"], "klip": [1, 5]},
                    "Yamuğun Alanı": {"bolum": 1, "kadar": 4, "vurgu": ["e-3"], "klip": [0, 4]}, "İki Üçgene Ayır": {"bolum": 2, "kadar": 5, "vurgu": ["u-mavi", "u-tur"], "klip": [0, 5]}, "Kayıp Yükseklik": {"bolum": 3, "kadar": 4, "vurgu": ["e-3"], "klip": [0, 4]}}}
