# Matematik 2. dönem u9k1 — Dairenin Alanı · İzle verisi (kitap s. 174–177)
# Kitaptan: daireyi 8 ve 16 eş dilime kesip dizmek (s. 174), dikdörtgenin kenarları r ve πr (s. 175), π · r² (s. 176), yarıçap 10 cm ve alan 75 cm² örnekleri (s. 176). Öteki sayılar bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ort9.py")).items() if not k.startswith("__")})

# 1. bölüm: kes ve diz
R = 56
S1 = svg("Daire eş dilimlere kesilip yan yana diziliyor", grup("t-duz", daire(84, 130, R)) + grup("t-kes", pasta(84, 130, R, 8), "iz-gizli")
         + tikla("g-8", 172, 14, 192, 62, dizi(8, 176, 18, R), "iz-gizli") + tikla("g-16", 172, 104, 192, 62, dizi(16, 176, 108, R), "iz-gizli") + grup("g-dik", f"<rect x='178' y='200' width='{math.pi * R:.1f}' height='{R}' fill='{SARI}' stroke='{KOYU}' stroke-width='2'/>", "iz-gizli")
         + SY("e-8", 268, 94, "8 dilim", ACIK, 16) + SY("e-16", 268, 184, "16 dilim", ACIK, 16) + SY("e-son", 256, 276, "çok çok ince dilimler", SARI, 16) + soru("alan = 27 cm²", "16 dilime kes, diz", s=32) + pisi(*PB))
B1 = {"baslik": "Kes ve diz", "sahne": S1, "adimlar": [
    ad("Dairenin alanı, çemberin içinde kalan bütün bölgedir. Bu yuvarlak şekli nasıl ölçeriz?", vurgu=["t-duz"]),
    ad("Daireyi 8 eş dilime keselim. Dilimleri bir yukarı, bir aşağı dizelim.", kapa=["t-duz"], ac=["t-kes", "g-8", "e-8"], vurgu=["g-8"]),
    ad("Bu kez 16 dilime keselim. Dilimler inceldi, kenarlar düzleşmeye başladı.", ac=["g-16", "e-16"], vurgu=["g-16"]),
    ad("Dilimler çok çok incelirse şekil dikdörtgene döner. Hiçbir parçayı atmadık, alan hep aynı.", ac=["g-dik", "e-son"], vurgu=["g-dik"]),
    ad("Akılda kalsın: Daireyi dilimleyip dizince alanı değişmez.", vurgu=["t-kes", "g-dik"]),
    ad("Şimdi sıra sende.", kapa=["t-kes", "g-8", "g-16", "g-dik", "e-8", "e-16", "e-son"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 2, "soru": "Hangisi dikdörtgene daha çok benziyor? Dokun.", "hedef": "g-16", "dokun": ["g-8", "g-16"]},
  "sor": {"soru": "Yeni şeklin alanı kaç cm²?", "secenekler": ["27 cm²", "16 cm²"], "dogru": 0, "ipucu": "Kesip dizerken parça attık mı, parça ekledik mi?"}}

# 2. bölüm: dikdörtgenin kenarları
W = round(math.pi * R, 1)
S2 = svg("Daire ve ondan oluşan dikdörtgen; dikdörtgenin üst kenarı mavi, alt kenarı turuncu, kısa kenarı yeşil", grup("t-d", daire(84, 104, R, "#46527e") + yayc(84, 104, R, -90, 90, MAV, 7) + yayc(84, 104, R, 90, 270, TUR, 7) + hat(84, 104, 84, 48, YES, 5) + T_(98, 84, "r", YES, 22))
         + grup("t-dik", f"<rect x='182' y='76' width='{W}' height='{R}' fill='#46527e'/>" + hat(182, 132, 182 + W, 132, TUR, 7)) + tikla("k-uzun", 216, 62, 140, 26, hat(182, 76, 182 + W, 76, MAV, 7)) + tikla("k-kisa", 166, 92, 28, 34, hat(182, 80, 182, 128, YES, 7))
         + SY("e-r", 158, 112, "r", YES, 24) + SY("e-pr", 272, 56, "π · r", MAV, 24) + SY("e-f1", 200, 184, "alan = π · r · r", ACIK, 28) + SY("e-f2", 200, 226, "= π · r²", SARI, 32) + soru("r = 6 cm", s=42) + pisi(*PB))
B2 = {"baslik": "İki kenarı bulalım", "sahne": S2, "adimlar": [
    ad("Dilimler dik duruyordu. Bu yüzden dikdörtgenin yeşil kenarı, dairenin yarıçapı kadar.", ac=["e-r"], vurgu=["k-kisa", "e-r"]),
    ad("Çemberin yarısı üst kenara, yarısı alt kenara dizildi. Renklerine bak.", vurgu=["k-uzun", "t-d"]),
    ad("Çemberin uzunluğu 2 · π · r idi. Yarısı π · r eder.", ac=["e-pr"], vurgu=["e-pr"]),
    ad("Dikdörtgenin alanı, iki kenarın çarpımı: π · r · r.", ac=["e-f1"], vurgu=["e-f1"]),
    ad("r · r yerine kısaca r² yazarız. Bu, r sayısını kendisiyle çarp demek.", ac=["e-f2"], vurgu=["e-f2"]),
    ad("Akılda kalsın: Dairenin alanı = π · r².", vurgu=["e-f2"]),
    ad("Şimdi sıra sende. Yarıçap 6 santimetre. Pi sayısını 3 al.", kapa=["t-d", "t-dik", "k-uzun", "k-kisa", "e-r", "e-pr", "e-f1", "e-f2"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 3], "ara": {"sonra": 3, "soru": "Hangi kenar yarıçap kadar? Dokun.", "hedef": "k-kisa", "dokun": ["k-uzun", "k-kisa"]},
  "sor": {"soru": "Dairenin alanını hangi işlem verir?", "secenekler": ["3 · 6 · 2", "3 · 6 · 6"], "dogru": 1, "ipucu": "r² yazısı r ile neyi çarp diyordu?"}}

# 3. bölüm: önce yarıçap
S3 = svg("Yarıçapı ve çapı çizilmiş daire", grup("t-d", daire(102, 130, 82, "#46527e") + "<circle cx='102' cy='130' r='5' fill='#f5f6fa'/>") + tikla("c-cap", 24, 119, 156, 24, hat(21, 130, 183, 130, TUR, 6)) + tikla("c-yar", 88, 52, 28, 46, hat(102, 130, 102, 48, YES, 6))
         + SY("e-ad", 288, 50, "r = 10 cm", YES, 24) + SY("e-h1", 288, 88, "3 · 10 · 10", ACIK, 25) + SY("e-h2", 288, 124, "= 300 cm²", SARI, 27)
         + SY("e-c1", 288, 50, "çap = 12 cm", TUR, 24) + SY("e-c2", 288, 90, "r = 12 ÷ 2 = 6", YES, 24) + SY("e-c3", 288, 130, "3 · 6 · 6", ACIK, 25) + SY("e-c4", 288, 166, "= 108 cm²", SARI, 27) + soru("çap = 8 cm", s=42) + pisi(*PB))
B3 = {"baslik": "Önce hangi uzunluk?", "sahne": S3, "adimlar": [
    ad("Merkezden çembere giden çizgi yarıçaptır. Çap, merkezden geçip iki yanda çembere değer.", vurgu=["c-yar", "c-cap"]),
    ad("Yarıçap 10 santimetre olsun. Pi sayısını 3 alalım. Alan 3 · 10 · 10 = 300 cm² olur.", ac=["e-ad", "e-h1", "e-h2"], vurgu=["e-h1", "e-h2"]),
    ad("Bu kez soruda çap verilmiş: 12 santimetre. Kuralda çap yok, yarıçap var.", kapa=["e-ad", "e-h1", "e-h2"], ac=["e-c1"], vurgu=["c-cap", "e-c1"]),
    ad("Önce çapın yarısını al: 6 santimetre.", ac=["e-c2"], vurgu=["c-yar", "e-c2"]),
    ad("Sonra alanı bul: 3 · 6 · 6 = 108 cm².", ac=["e-c3", "e-c4"], vurgu=["e-c3", "e-c4"]),
    ad("Akılda kalsın: Soruda çap verilirse önce 2'ye böl, yarıçapı bul.", vurgu=["e-c2"]),
    ad("Şimdi sıra sende. Çap 8 santimetre. Pi sayısını 3 al.", kapa=["t-d", "c-cap", "c-yar", "e-c1", "e-c2", "e-c3", "e-c4"], ac=["soruOrn"]),
  ], "ozet": [2, 3, 4], "ara": {"sonra": 1, "soru": "Çap hangi renkte? Çizgisine dokun.", "hedef": "c-cap", "dokun": ["c-cap", "c-yar"]},
  "sor": {"soru": "Dairenin alanı kaç cm²?", "secenekler": ["192 cm²", "48 cm²"], "dogru": 1, "ipucu": "8 sayısı yarıçap mı? Kurala hangi uzunluk yazılıyordu?"}}

# 4. bölüm: alandan yarıçapa
S4 = svg("Alanı bilinen dairenin yarıçapı aranıyor", grup("t-d", daire(84, 110, 64, "#46527e") + hat(84, 110, 148, 110, YES, 5) + T_(116, 100, "r = ?", YES, 19) + T_(84, 142, "75 cm²", SARI, 22)) + SY("e-1", 272, 62, "3 · r · r = 75", ACIK, 25) + SY("e-2", 272, 104, "r · r = 25", ACIK, 25) + SY("e-3", 272, 146, "r = 5 cm", SARI, 28)
         + sec(("n-4", "n-5", "n-8"), 206, ("4", "5", "8"), 64, x0=60, s=22) + soru("alan = 12 cm²", s=38) + pisi(*PB))
B4 = {"baslik": "Geri geri gidelim", "sahne": S4, "adimlar": [
    ad("Şimdi alan belli, yarıçap gizli. Alan 75 cm². Pi sayısını 3 alalım.", ac=["e-1"], vurgu=["t-d", "e-1"]),
    ad("Önce 3 ile çarpmayı geri alalım. 75 ÷ 3 = 25 eder.", ac=["e-2"], vurgu=["e-2"]),
    ad("Hangi sayı kendisiyle çarpılınca 25 yapar? Kutulara bak.", ac=["n-4", "n-5", "n-8"], vurgu=["n-4", "n-5", "n-8"]),
    ad("5 · 5 = 25. Demek ki yarıçap 5 santimetre.", kapa=["n-4", "n-5", "n-8"], ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Alandan yarıçapa giderken önce π sayısına (3'e) böl, sonra karesi bu olan sayıyı bul.", vurgu=["e-2", "e-3"]),
    ad("Şimdi sıra sende. Pi sayısını yine 3 al.", kapa=["t-d", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 2, "soru": "Karesi 25 olan sayı hangisi? Dokun.", "hedef": "n-5", "dokun": ["n-4", "n-5", "n-8"]},
  "sor": {"soru": "Yarıçap kaç cm?", "secenekler": ["2 cm", "4 cm"], "dogru": 0, "ipucu": "3'e böldün mü? Çıkan sayı hâlâ r · r, henüz r değil."}}
IZLE = {"baslik": "Pisi daireyi dikdörtgene çeviriyor", "karesiz": ["Yarıçap 2 Katına Çıkarsa"],
        "hap": [{"i": 1, "c": "Dairenin alanı = {π · r²|2 · π · r}."}, {"i": 2, "c": "Soruda çap verilirse önce {2'ye böl|2 ile çarp}, yarıçapı bul."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Kes ve Diz": {"bolum": 0, "kadar": 4, "vurgu": ["g-dik"], "klip": [1, 4]}, "Uzun ve Kısa Kenar": {"bolum": 1, "kadar": 3, "vurgu": ["k-kisa", "e-pr"], "klip": [0, 3]},
                    "Dairenin Alanı": {"bolum": 1, "kadar": 5, "vurgu": ["e-f2"], "klip": [3, 6]}, "Çap Verilirse": {"bolum": 2, "kadar": 4, "vurgu": ["e-c2"], "klip": [2, 5]}, "Alandan Yarıçapa": {"bolum": 3, "kadar": 4, "vurgu": ["e-3"], "klip": [0, 4]}}}
