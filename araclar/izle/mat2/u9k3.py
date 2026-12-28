# Matematik 2. dönem u9k3 — Eşkenar Dörtgenin Alanı · İzle verisi (kitap s. 186–190)
# Kitaptan: 8 ve 12 birimlik köşegenler, dikdörtgenin yarısı ve dört dik üçgen (s. 186, 187), iki alan kuralı (s. 188), alanı 1200 cm² ve bir çıtası 40 cm olan uçurtma (s. 189). Öteki sayılar bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ort9.py")).items() if not k.startswith("__")})

# 1. bölüm: 12 × 8 birim, 1 birim = 15
X, Y, U = 24, 30, 15
E_ = ed(X + 6 * U, Y + 4 * U, 12 * U, 8 * U); O = (X + 6 * U, Y + 4 * U); KO = [(X, Y), (X + 12 * U, Y), (X + 12 * U, Y + 8 * U), (X, Y + 8 * U)]
S1 = svg("Kareli zeminde köşegenleri 12 ve 8 birim olan eşkenar dörtgen", grup("t-iz", izgara(X, Y, 12, 8, U)) + grup("t-dik", pol(KO, SARI, SARI, 3, .12), "iz-gizli") + grup("t-ed", pol(E_, MAV, KOYU)) + grup("t-dis", "".join(pol([a, b, c], TUR) for a, b, c in ((KO[0], E_[0], E_[3]), (KO[1], E_[0], E_[1]), (KO[2], E_[1], E_[2]), (KO[3], E_[2], E_[3]))), "iz-gizli")
         + tikla("c-kos", X + 45, O[1] - 12, 90, 24, hat(X, O[1], X + 12 * U, O[1], KIR, 5)) + grup("t-kos2", hat(O[0], Y, O[0], Y + 8 * U, KIR, 5) + dikk(*O)) + tikla("c-ken", X + 118, Y + 14, 34, 30, hat(E_[0][0], E_[0][1], E_[1][0], E_[1][1], ACIK, 5))
         + SY("e-12", 244, O[1] + 6, "12 birim", KIR, 18) + SY("e-8", O[0], 172, "8 birim", KIR, 18) + SY("e-1", 306, 60, "12 · 8 = 96", ACIK, 22) + SY("e-2", 200, 216, "96 ÷ 2 = 48 br²", SARI, 28) + soru("dikdörtgen = 60 cm²", s=34) + pisi(*PB))
B1 = {"baslik": "Dikdörtgenin içinde", "sahne": S1, "adimlar": [
    ad("Eşkenar dörtgenin dört kenarı eştir. Karşılıklı köşeleri birleştiren kırmızı çizgilere köşegen denir.", vurgu=["c-kos", "t-kos2"]),
    ad("Köşegenler birbirini dik keser ve ortalar. Bunların uzunlukları 12 birim ve 8 birim.", ac=["e-12", "e-8"], vurgu=["e-12", "e-8"]),
    ad("Köşelerinden geçen bir dikdörtgen çizelim. Kenarları köşegenler kadar: 12 · 8 = 96.", ac=["t-dik", "e-1"], vurgu=["t-dik", "e-1"]),
    ad("İçeride 4 eş üçgen var. Dışarıda da aynı üçgenden 4 tane.", ac=["t-dis"], vurgu=["t-dis"]),
    ad("Demek ki eşkenar dörtgen, dikdörtgenin yarısı: 48 birimkare.", ac=["e-2"], vurgu=["e-2"]),
    ad("Akılda kalsın: Eşkenar dörtgen, köşegenleriyle çizilen dikdörtgenin yarısıdır.", vurgu=["t-ed", "t-dik"]),
    ad("Şimdi sıra sende. Eşkenar dörtgen, dikdörtgenin içine tam yerleşti.", kapa=["t-iz", "t-dik", "t-ed", "t-dis", "c-kos", "t-kos2", "c-ken", "e-12", "e-8", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [2, 3, 4], "ara": {"sonra": 2, "soru": "Hangi çizgi bir köşegendir? Dokun.", "hedef": "c-kos", "dokun": ["c-kos", "c-ken"], "gizle": ["t-kos2"]},
  "sor": {"soru": "Eşkenar dörtgenin alanı kaç cm²?", "secenekler": ["30 cm²", "120 cm²"], "dogru": 0, "ipucu": "Dışarıda kalan parçalar, içeridekiler kadardı."}}
# 2. bölüm: köşegenler 10 ve 12, 1 birim = 15
O2 = (104, 112); E2 = ed(*O2, 150, 180)
S2 = svg("Köşegenleri 10 cm ve 12 cm olan eşkenar dörtgen", grup("t-ed", pol(E2, MAV)) + grup("t-uc", pol([E2[0], E2[1], O2], SARI), "iz-gizli") + grup("t-kos", hat(29, 112, 179, 112, KIR, 5) + hat(104, 22, 104, 202, KIR, 5) + dikk(*O2)) + SY("e-a", 206, 118, "10 cm", KIR, 16) + SY("e-b", 138, 34, "12 cm", KIR, 16)
         + SY("e-1", 284, 52, "10 · 12 = 120", ACIK, 23) + SY("e-2", 284, 90, "120 ÷ 2 = 60 cm²", SARI, 22) + SY("e-3", 284, 144, "5 · 6 ÷ 2 = 15", ACIK, 21) + SY("e-4", 284, 178, "4 · 15 = 60", ACIK, 21) + sec(("n-a", "n-b"), 220, ("2'ye böl", "2 ile çarp"), 116, x0=48, s=19) + soru("köşegenler", "6 cm ve 8 cm", s=34) + pisi(*PB))
B2 = {"baslik": "Köşegenlerle hesap", "sahne": S2, "adimlar": [
    ad("Köşegenler 10 ve 12 santimetre. Önce dikdörtgenin alanı gibi çarpalım: 10 · 12 = 120.", ac=["e-a", "e-b", "e-1"], vurgu=["e-1"]),
    ad("Bu, dikdörtgenin alanı. Eşkenar dörtgen için ne yapmalıyız?", ac=["n-a", "n-b"], vurgu=["n-a", "n-b"]),
    ad("Yarısını alırız: 120 ÷ 2 = 60 cm².", kapa=["n-a", "n-b"], ac=["e-2"], vurgu=["e-2"]),
    ad("Başka yoldan bakalım. Bir dik üçgenin dik kenarları 5 ve 6 santimetre. Alanı 15 cm².", ac=["t-uc", "e-3"], vurgu=["t-uc", "e-3"]),
    ad("Böyle 4 eş üçgen var. 4 · 15 yine 60 cm² eder.", ac=["e-4"], vurgu=["e-4"]),
    ad("Akılda kalsın: Köşegenleri çarp, 2'ye böl.", vurgu=["e-1", "e-2"]),
    ad("Şimdi sıra sende.", kapa=["t-ed", "t-uc", "t-kos", "e-a", "e-b", "e-1", "e-2", "e-3", "e-4"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 4], "ara": {"sonra": 1, "soru": "120 sayısına ne yapmalıyız? Dokun.", "hedef": "n-a", "dokun": ["n-a", "n-b"]},
  "sor": {"soru": "Alan kaç cm²?", "secenekler": ["48 cm²", "24 cm²"], "dogru": 1, "ipucu": "Çarpınca hangi şeklin alanını bulmuş oluyorsun?"}}
# 3. bölüm: kenar 5, yükseklik 4 (3-4-5), 1 birim = 27
A, B, C, D = (36, 176), (171, 176), (252, 68), (117, 68)
S3 = svg("Kenarı 5 cm ve yüksekliği 4 cm olan eşkenar dörtgen", grup("t-ed", pol([A, B, C, D], MAV)) + tikla("c-taban", 48, 166, 50, 24, hat(*A, *B, TUR, 6)) + tikla("c-yuk", 103, 90, 28, 50, hat(*D, 117, 176, YES, 6) + dikk(117, 176)) + tikla("c-egik", 196, 100, 34, 44, hat(*B, *C, ACIK, 5))
         + SY("e-t", 104, 206, "5 cm", TUR, 20) + SY("e-y", 146, 132, "4 cm", KOYU, 17) + SY("e-k", 238, 140, "5 cm", ACIK, 17) + SY("e-1", 306, 206, "5 · 4", ACIK, 26) + SY("e-2", 296, 238, "= 20 cm²", SARI, 24) + soru("kenar = 10 cm", "yükseklik = 9 cm", s=32) + pisi(*PB))
B3 = {"baslik": "Köşegen yoksa", "sahne": S3, "adimlar": [
    ad("Köşegenler verilmediyse başka yol var. Her eşkenar dörtgen aynı zamanda paralelkenardır.", vurgu=["t-ed"]),
    ad("Alt kenarı taban seçelim: 5 santimetre. Tabana dik inen yeşil çizgi yükseklik: 4 santimetre.", ac=["e-t", "e-y"], vurgu=["c-taban", "c-yuk"]),
    ad("Paralelkenar gibi hesapla: taban çarpı yükseklik. 5 · 4 = 20 cm².", ac=["e-1", "e-2"], vurgu=["e-1", "e-2"]),
    ad("Dikkat: Eğik kenar da 5 santimetre, ama o yükseklik değil. Yükseklik tabana dik olmalı.", ac=["e-k"], vurgu=["c-egik"]),
    ad("Akılda kalsın: Kenar ve yükseklik verilirse ikisini çarpmak yeter.", vurgu=["c-taban", "c-yuk"]),
    ad("Şimdi sıra sende.", kapa=["t-ed", "c-taban", "c-yuk", "c-egik", "e-t", "e-y", "e-k", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 1, "soru": "Yükseklik hangi çizgi? Dokun.", "hedef": "c-yuk", "dokun": ["c-yuk", "c-egik"]},
  "sor": {"soru": "Eşkenar dörtgenin alanı kaç cm²?", "secenekler": ["45 cm²", "90 cm²"], "dogru": 1, "ipucu": "Bunlar köşegen mi? Paralelkenarda ne yapıyorduk?"}}
# 4. bölüm: uçurtma 40 × 60
E4 = ed(92, 112, 116, 174)
S4 = svg("Eşkenar dörtgen uçurtma: alanı 1200 santimetrekare, bir çıtası 40 cm", grup("t-uc", pol(E4, MAV) + hat(34, 112, 150, 112, "#f3e6c8", 6) + hat(92, 25, 92, 199, KIR, 6) + f"<path d='M92,199 q16,14 0,28 q-16,14 0,28' stroke='{TUR}' stroke-width='4' fill='none'/>" + T_(28, 78, "40 cm", "#f3e6c8", 15) + T_(108, 158, "?", KOYU, 24))
         + SY("e-0", 272, 52, "alan = 1200 cm²", ACIK, 21) + SY("e-1", 272, 92, "1200 · 2 = 2400", ACIK, 21) + SY("e-2", 272, 132, "2400 ÷ 40 = 60 cm", SARI, 21) + SY("e-3", 272, 172, "40 · 60 ÷ 2 = 1200 ✓", ACIK, 18) + sec(("n-a", "n-b"), 196, ("2400 ÷ 40", "2400 · 40"), 112, x0=130, s=18) + soru("alan = 20 cm²", "köşegen = 5 cm", s=34) + pisi(*PB))
B4 = {"baslik": "Kayıp çıta", "sahne": S4, "adimlar": [
    ad("Bu uçurtmanın çıtaları köşegenleridir. Alan 1200 cm², bir çıta 40 santimetre. Öteki kaç?", ac=["e-0"], vurgu=["t-uc", "e-0"]),
    ad("Alanı bulurken en son 2'ye bölmüştük. Onu geri alalım: 1200 · 2 = 2400.", ac=["e-1"], vurgu=["e-1"]),
    ad("2400, iki çıtanın çarpımı. Kayıp çıtayı hangi işlem verir?", ac=["n-a", "n-b"], vurgu=["n-a", "n-b"]),
    ad("Bildiğimiz çıtaya böleriz: 2400 ÷ 40 = 60 santimetre.", kapa=["n-a", "n-b"], ac=["e-2"], vurgu=["e-2"]),
    ad("Kontrol edelim: 40 · 60 ÷ 2 = 1200. Tuttu!", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Kayıp köşegen için alanı 2 ile çarp, bilinen köşegene böl.", vurgu=["e-1", "e-2"]),
    ad("Şimdi sıra sende. Öteki köşegeni bul.", kapa=["t-uc", "e-0", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 2, "soru": "Kayıp çıtayı hangi işlem verir? Dokun.", "hedef": "n-a", "dokun": ["n-a", "n-b"]},
  "sor": {"soru": "Öteki köşegen kaç cm?", "secenekler": ["8 cm", "4 cm"], "dogru": 0, "ipucu": "Önce ikiye bölmeyi geri aldın mı?"}}
IZLE = {"baslik": "Pisi uçurtma yapıyor", "karesiz": ["Köşegeni Verilen Kare"],
        "hap": [{"i": 0, "c": "Eşkenar dörtgen, köşegenleriyle çizilen dikdörtgenin {yarısıdır|iki katıdır}."}, {"i": 2, "c": "Kenar ve yükseklik verilirse ikisini {çarpmak yeter|çarpıp yarısını al}."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Dikdörtgenin Yarısı": {"bolum": 0, "kadar": 5, "vurgu": ["t-dis", "e-2"], "klip": [2, 5]}, "Köşegenleri Çarp, 2'ye Böl": {"bolum": 1, "kadar": 3, "vurgu": ["e-2"], "klip": [0, 3]},
                    "Dört Dik Üçgen": {"bolum": 1, "kadar": 5, "vurgu": ["t-uc", "e-4"], "klip": [3, 5]}, "Taban Çarpı Yükseklik": {"bolum": 2, "kadar": 3, "vurgu": ["c-taban", "c-yuk"], "klip": [0, 4]}, "Kayıp Köşegen": {"bolum": 3, "kadar": 4, "vurgu": ["e-2"], "klip": [0, 5]}}}
