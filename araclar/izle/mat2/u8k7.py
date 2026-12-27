# Matematik 2. dönem u8k7 — İki Tarafta Bilinmeyen ve Kesirli Denklem · İzle verisi (kitap s. 122–126)
# Kitaptan: 9 + 4x = 24 − x (s. 123), hakem ve takım problemi (k − 4) ÷ 2 = 7 (s. 124), mavi ve yeşil karton x/3 + x/5 = 48 (s. 125, 126). Terazideki 3x + 2 = x + 10 bizimdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})
soru = lambda t, s=36: "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, t, ACIK, s) + "</g>"

# 1. bölüm: 3x + 2 = x + 10
S1 = svg("Sol kefede üç kutu ve 2 kilogram, sağ kefede bir kutu ve 10 kilogram", grup("t-bar", kefeler(100)) + grup("b-1", kutu(26, 66)) + grup("b-2", kutu(62, 66) + kutu(98, 66)) + tikla("b-iki", 136, 58, 38, 42, karo(138, 70, 34, "2", TUR, 28, 17)) + tikla("b-x", 220, 58, 40, 42, kutu(224, 66)) + tikla("b-on", 270, 48, 60, 52, karo(272, 54, 56, "10", TUR, 44, 20))
         + grup("c-iki", capraz(26, 66, 32, 32) + capraz(224, 66, 32, 32), "iz-gizli")
         + yazi("e-1", 176, 176, "3x + 2 = x + 10", ACIK, 26, "iz-gizli") + yazi("e-2", 176, 210, "2x + 2 = 10", ACIK, 26, "iz-gizli") + yazi("e-3", 176, 248, "2x = 8,  x = 4", SARI, 27, "iz-gizli") + soru("5x = 2x + 12") + pisi(*PB))
B1 = {"baslik": "İki kefede de kutu", "sahne": S1, "adimlar": [
    ad("Terazi dengede. Sol kefede üç eş kutu ve 2 kilogram var. Her kutu x kilogram.", vurgu=["b-1", "b-2", "b-iki"]),
    ad("Sağ kefede bir kutu ve 10 kilogram var. Bu kez iki tarafta da x var.", ac=["e-1"], vurgu=["b-x", "b-on"]),
    ad("İki kefeden de birer kutu alalım. Denge bozulmaz. Sağda x kalmadı.", ac=["c-iki", "e-2"], vurgu=["c-iki"]),
    ad("Kalanı biliyorsun: 2 çıkar, 2'ye böl. x = 4.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Harfli terimleri bir tarafta, sayıları öteki tarafta topla.", vurgu=["e-3"]),
    ad("Şimdi sıra sende. Sağ tarafta x kalmasın.", kapa=["t-bar", "b-1", "b-2", "b-iki", "b-x", "b-on", "c-iki", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 1, "soru": "Sağ kefede bilinmeyen kütle hangisi? Dokun.", "hedef": "b-x", "dokun": ["b-x", "b-on"]},
  "sor": {"soru": "İki taraftan da 2x çıkarırsak hangisi kalır?", "secenekler": ["7x = 12", "3x = 12"], "dogru": 1, "ipucu": "5x'i 5 kutu gibi düşün. 2 kutu alınca kaç kutu kalır?"}}

# 2. bölüm: 9 + 4x = 24 − x
S2 = svg("9 artı 4x eşittir 24 eksi x denklemi", tikla("i-9", 56, 46, 34, 44, yazi(None, 72, 82, "9", TUR, 32)) + grup("i-4x", yazi(None, 128, 82, "+ 4x", MAV, 32)) + yazi("t-es", 186, 82, "=", ACIK, 32) + grup("i-24", yazi(None, 226, 82, "24", TUR, 32)) + tikla("i-x", 254, 46, 56, 44, yazi(None, 282, 82, "− x", MAV, 32))
         + grup("o-x", yayok(284, 48, 134, 48, 0, -44, MAV) + yazi(None, 212, 18, "+ x", MAV, 20), "iz-gizli") + grup("o-9", yayok(74, 96, 228, 96, 0, 40, TUR) + yazi(None, 150, 140, "− 9", TUR, 20), "iz-gizli")
         + yazi("e-1", 176, 176, "4x + x = 24 − 9", ACIK, 26, "iz-gizli") + yazi("e-2", 176, 210, "5x = 15", ACIK, 26, "iz-gizli") + yazi("e-3", 176, 246, "x = 3", SARI, 28, "iz-gizli") + soru("7 + 2x = 19 − x") + pisi(*PB))
B2 = {"baslik": "Terimler taşınıyor", "sahne": S2, "adimlar": [
    ad("Şimdi terazi olmadan bakalım: 9 + 4x = 24 − x. Harfliler mavi, sayılar turuncu.", vurgu=["i-4x", "i-x"]),
    ad("Harflileri solda toplayacağız. Sayıları sağda toplayacağız.", vurgu=["i-9", "i-24"]),
    ad("Sağdaki eksi x, sola artı x olarak geçer.", ac=["o-x"], vurgu=["o-x"]),
    ad("Soldaki 9, sağa eksi 9 olarak geçer.", ac=["o-9", "e-1"], vurgu=["o-9"]),
    ad("4x + x, 5x eder. 24 − 9, 15 eder. Yani x = 3.", ac=["e-2", "e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Öteki tarafa geçen terimin işareti değişir.", vurgu=["o-x", "o-9"]),
    ad("Şimdi sıra sende.", kapa=["i-9", "i-4x", "t-es", "i-24", "i-x", "o-x", "o-9", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 3], "ara": {"sonra": 1, "soru": "Hangi terim sağ tarafa geçecek? Dokun.", "hedef": "i-9", "dokun": ["i-9", "i-x"]},
  "sor": {"soru": "Harfliler solda, sayılar sağda toplanınca hangisi olur?", "secenekler": ["2x + x = 19 − 7", "2x − x = 19 + 7"], "dogru": 0, "ipucu": "Taraf değiştiren iki terim hangileri? Her birinin işaretine ne olur?"}}

# 3. bölüm: hakemler ve takımlar (18 kişi: 4 + 7 + 7; 1 kişi = 18 px)
kisi_ = lambda x, r: f"<circle cx='{x + 8}' cy='66' r='5' fill='{r}'/><path d='M{x + 1},90 v-9 a7,7 0 0 1 14,0 v9 Z' fill='{r}'/>"
S3 = svg("Sınıf mevcudu: 4 hakem ve yedişer kişilik iki takım", tikla("h-4", 14, 52, 74, 64, f"<rect x='16' y='54' width='70' height='42' rx='6' fill='#26315a'/>" + "".join(kisi_(18 + i * 17, YES) for i in range(4)) + yazi(None, 51, 114, "4", YES, 18))
         + tikla("h-7", 96, 52, 262, 64, f"<rect x='98' y='54' width='126' height='42' rx='6' fill='#26315a'/><rect x='232' y='54' width='126' height='42' rx='6' fill='#26315a'/>" + "".join(kisi_(102 + i * 17, MAV) + kisi_(236 + i * 17, TUR) for i in range(7)) + yazi(None, 161, 114, "7", MAV, 18) + yazi(None, 295, 114, "7", TUR, 18))
         + grup("t-k", kose(16, 358, 40, SARI) + yazi(None, 187, 28, "sınıf: k öğrenci", SARI, 19))
         + grup("e-1", kesr(116, 156, "k − 4", "2", ACIK, 25, 74) + yazi(None, 192, 165, "= 7", ACIK, 27), "iz-gizli") + yazi("e-2", 176, 214, "k − 4 = 14", ACIK, 26, "iz-gizli") + yazi("e-3", 176, 250, "k = 18", SARI, 29, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + kesr(170, 120, "k − 1", "3", ACIK, 38, 112) + yazi(None, 270, 133, "= 5", ACIK, 38) + "</g>" + pisi(*PB))
B3 = {"baslik": "Hakemler ve takımlar", "sahne": S3, "adimlar": [
    ad("Sınıfta k öğrenci var. Öğretmen 4 öğrenciyi hakem yaptı.", vurgu=["t-k", "h-4"]),
    ad("Kalanlar iki eş takıma ayrıldı. Her takımda 7 öğrenci var.", vurgu=["h-7"]),
    ad("Kalan k − 4 kişi. Bunu 2'ye bölünce 7 ediyor.", ac=["e-1"], vurgu=["e-1"]),
    ad("Bölmenin tersi çarpma. İki tarafı 2 ile çarpalım: k − 4 = 14.", ac=["e-2"], vurgu=["e-2"]),
    ad("Hakemleri de geri ekleyelim: k = 18.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Bir tarafın hepsi bölünüyorsa önce paydayla çarp.", vurgu=["e-1", "e-2"]),
    ad("Şimdi sıra sende.", kapa=["h-4", "h-7", "t-k", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 1, "soru": "k − 4 kişiyi gösteren bölüme dokun.", "hedef": "h-7", "dokun": ["h-4", "h-7"]},
  "sor": {"soru": "Bu denklemde önce ne yaparız?", "secenekler": ["İki tarafı 3 ile çarparız.", "İki tarafı 3'e böleriz."], "dogru": 0, "ipucu": "Sol tarafta kesir çizgisi hangi işlemi anlatıyor? Tersi ne?"}}

# 4. bölüm: x/3 + x/5 = 48 (ölçek: 90 cm = 270 px, 1 cm = 3 px)
S4 = svg("Üçe bölünmüş mavi karton, beşe bölünmüş yeşil karton", grup("s-m", serit(40, 30, 270, 26, MAV, 3)) + grup("s-y", serit(40, 66, 270, 26, YES, 5)) + yazi("t-x", 334, 68, "x cm", SARI, 18)
         + grup("p-iki", serit(40, 108, 90, 26, MAV) + serit(130, 108, 54, 26, YES) + kose(40, 184, 146, SARI) + yazi(None, 222, 152, "48 cm", SARI, 19), "iz-gizli")
         + grup("e-1", kesr(94, 184, "x", "3", MAV, 23, 26) + yazi(None, 124, 192, "+", ACIK, 23) + kesr(154, 184, "x", "5", YES, 23, 26) + yazi(None, 214, 192, "= 48", ACIK, 24), "iz-gizli") + grup("e-15", yazi(None, 40, 192, "15 ·", KIR, 23) + "<path d='M78,162 q-12,22 0,44 M170,162 q12,22 0,44' stroke='" + KIR + "' stroke-width='3.4' fill='none' stroke-linecap='round'/>" + yazi(None, 278, 192, "· 15", KIR, 23), "iz-gizli")
         + yazi("e-2", 160, 240, "5x + 3x = 720", ACIK, 24, "iz-gizli") + yazi("e-3", 160, 272, "8x = 720,  x = 90", SARI, 24, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + kesr(110, 120, "x", "2", ACIK, 38, 44) + yazi(None, 160, 133, "+", ACIK, 38) + kesr(210, 120, "x", "3", ACIK, 38, 44) + yazi(None, 296, 133, "= 10", ACIK, 38) + "</g>" + pisi(*PB))
B4 = {"baslik": "Mavi ve yeşil karton", "sahne": S4, "adimlar": [
    ad("Aynı boyda iki karton var. Uzunlukları x santimetre. Maviyi 3, yeşili 5 eş parçaya böldük.", vurgu=["s-m", "s-y"]),
    ad("Birer parçayı yan yana koyduk. Toplam 48 santimetre oldu.", ac=["p-iki"], vurgu=["p-iki"]),
    ad("x'in üçte biri ile beşte birinin toplamı 48. Denklemde iki payda var.", ac=["e-1"], vurgu=["e-1"]),
    ad("Hem 3'ün hem 5'in katı olan 15 ile iki tarafı çarpalım. Parantezi açınca paydalar gider.", ac=["e-15"], vurgu=["e-15"]),
    ad("Artık 5x + 3x = 720. Yani 8x = 720 ve x = 90 santimetre.", ac=["e-2", "e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: İki tarafı paydaların ortak katıyla çarpınca paydalar gider.", vurgu=["e-15"]),
    ad("Şimdi sıra sende. Paydalar 2 ve 3.", kapa=["s-m", "s-y", "t-x", "p-iki", "e-1", "e-15", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "sor": {"soru": "Paydalar gitsin diye iki tarafı hangi sayıyla çarparız?", "secenekler": ["5", "6"], "dogru": 1, "ipucu": "Bu sayı iki paydaya da kalansız bölünmeli."}}
IZLE = {"baslik": "Pisi x'leri topluyor",
        "hap": [{"i": 0, "c": "Harfli terimleri {bir|iki} tarafta, sayıları öteki tarafta topla."}, {"i": 1, "c": "Öteki tarafa geçen terimin {işareti|harfi} değişir."}],
        "karesiz": ["Önce Parantezi Aç"],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Harfliler Bir Tarafa": {"bolum": 0, "kadar": 3, "vurgu": ["c-iki"], "klip": [0, 4]},
                    "İşaret Değiştirerek Geçer": {"bolum": 1, "kadar": 4, "vurgu": ["o-x", "o-9"], "klip": [0, 5]},
                    "Kesirli Denklem": {"bolum": 2, "kadar": 4, "vurgu": ["e-1", "e-2"], "klip": [2, 4]},
                    "Hepsi Bölünüyorsa": {"bolum": 2, "kadar": 3, "vurgu": ["e-1"], "klip": [0, 5]},
                    "Paydaları Yok Et": {"bolum": 3, "kadar": 5, "vurgu": ["e-15"], "klip": [0, 5]}}}
