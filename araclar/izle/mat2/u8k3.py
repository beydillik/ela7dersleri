# Matematik 2. dönem u8k3 — Sayıyla Çarpma ve Dağılma · İzle verisi (kitap s. 102–105)
# Kitaptan: 2x · 5 = 10x (s. 103), 4(a + 3) (s. 105, Uygulayalım 7), bisiklet ve kask kiralama (s. 104), 2x − (x − 1) (s. 105). Alan modelinin 4'e a + 3 bahçesi ve süt kolileri bizimdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})

# 1. bölüm: 2x · 5
koli = lambda i: f"<rect x='{16 + i * 74}' y='48' width='68' height='74' rx='8' fill='#8a6d3b' fill-opacity='.45' stroke='#d9b36c' stroke-width='2.4'/>" + karo(23 + i * 74, 62, 25, "x", MAV, 46, 18) + karo(52 + i * 74, 62, 25, "x", MAV, 46, 18)
S1 = svg("Beş koli, her kolide iki şişe süt", grup("k-1", koli(0)) + grup("k-5", "".join(koli(i) for i in range(1, 5)), "iz-gizli") + yazi("t-1", 50, 146, "2x", MAV, 24)
         + yazi("e-1", 176, 178, "2x · 5 = 2 · 5 · x = 10x", SARI, 25, "iz-gizli") + yazi("e-2", 176, 222, "sayıyı sayıyla çarp", ACIK, 20, "iz-gizli") + yazi("e-3", 176, 250, "harf aynen kalır", ACIK, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, "3a · 4 = ?", ACIK, 44) + "</g>" + pisi(*PB))
B1 = {"baslik": "Beş koli süt", "sahne": S1, "adimlar": [
    ad("Bir kolide 2 şişe süt var. Her şişe x litre. Yani bir kolide 2x litre süt var.", vurgu=["k-1"]),
    ad("Şimdi 5 koli olsun. Bu, 5 tane 2x demektir.", ac=["k-5"], vurgu=["k-1", "k-5"]),
    ad("Şişeleri sayarsak 2 · 5 = 10 şişe. Hepsi 10x litre eder.", ac=["e-1"], vurgu=["e-1"]),
    ad("Katsayıyı 5 ile çarptık. x harfi aynen kaldı.", ac=["e-2", "e-3"], vurgu=["e-2"]),
    ad("Akılda kalsın: Bir terimi sayıyla çarparken katsayıyı çarp, harfi aynen yaz.", vurgu=["e-2", "e-3"]),
    ad("Şimdi sıra sende.", kapa=["k-1", "k-5", "t-1", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "sor": {"soru": "3a · 4 kaçtır?", "secenekler": ["7a", "12a"], "dogru": 1, "ipucu": "4 kolinin her birinde 3 şişe olduğunu düşün."}}

# 2. bölüm: alan modeli 4 · (a + 3)
S2 = svg("Kenarları 4 ve a artı 3 olan bahçe", tikla("d-a", 60, 54, 170, 110, f"<rect x='60' y='54' width='170' height='110' fill='{MAV}' stroke='{KOYU}' stroke-width='2'/>") + tikla("d-3", 230, 54, 96, 110, f"<rect x='230' y='54' width='96' height='110' fill='{TUR}' stroke='{KOYU}' stroke-width='2'/>")
         + yazi("t-4", 40, 116, "4", ACIK, 24) + yazi("t-a", 145, 44, "a", MAV, 24) + yazi("t-3", 278, 44, "3", TUR, 24) + yazi("t-art", 230, 42, "+", ACIK, 20)
         + yazi("e-a", 145, 118, "4a", KOYU, 32, "iz-gizli") + yazi("e-b", 278, 118, "12", KOYU, 32, "iz-gizli") + yazi("e-1", 176, 208, "4 · (a + 3) = 4a + 12", SARI, 27, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, "5(x + 2) = ?", ACIK, 42) + "</g>" + pisi(*PB))
B2 = {"baslik": "Bahçenin alanı", "sahne": S2, "adimlar": [
    ad("Bir bahçenin kısa kenarı 4 metre, uzun kenarı a + 3 metre. Alanı 4 · (a + 3).", vurgu=["t-4", "t-a", "t-3"]),
    ad("Bahçeyi iki parçaya ayırıp ölçelim. Mavi parça için 4 ile a çarpılır.", vurgu=["d-a"]),
    ad("Mavi parçanın alanı 4a. Turuncu parçanın alanı 4 · 3 = 12.", ac=["e-a", "e-b"], vurgu=["d-3"]),
    ad("Toplam alan 4a + 12. Dıştaki 4, içerideki iki terimle de çarpıldı.", ac=["e-1"], vurgu=["e-1"]),
    ad("Akılda kalsın: Parantezin dışındaki sayı, içerideki her terimle ayrı ayrı çarpılır.", vurgu=["e-1"]),
    ad("Şimdi sıra sende. İçerideki iki terimi de unutma.", kapa=["d-a", "d-3", "t-4", "t-a", "t-3", "t-art", "e-a", "e-b", "e-1"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 3], "ara": {"sonra": 1, "soru": "Alanı 4 · 3 olan parçaya dokun.", "hedef": "d-3", "dokun": ["d-a", "d-3"]},
  "sor": {"soru": "5(x + 2) hangisine eşittir?", "secenekler": ["5x + 10", "5x + 2"], "dogru": 0, "ipucu": "Bahçenin iki parçasının alanını da nasıl bulduğumuzu hatırla."}}

# 3. bölüm: bisiklet ve kask
bis = lambda x, y: f"<g fill='none' stroke='{MAV}' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'><circle cx='{x - 22}' cy='{y}' r='14'/><circle cx='{x + 22}' cy='{y}' r='14'/><path d='M{x - 22},{y} L{x - 8},{y - 22} H{x + 14} L{x + 22},{y} M{x - 8},{y - 22} L{x},{y} H{x - 22} M{x},{y} L{x + 14},{y - 22} L{x + 11},{y - 31} h8 M{x - 13},{y - 27} h10'/></g>"
kas = lambda x, y: f"<path d='M{x - 22},{y} a22,20 0 0 1 44,0 Z' fill='{TUR}' stroke='{KOYU}' stroke-width='1.6'/><path d='M{x - 8},{y - 3} v-13 M{x + 4},{y - 3} v-14' stroke='{KOYU}' stroke-width='2.4'/><path d='M{x - 16},{y} q16,20 32,0' stroke='{TUR}' stroke-width='2.4' fill='none'/>"
S3 = svg("Bisiklet 100 lira, kask 50 lira", grup("g-bis", bis(110, 72) + yazi(None, 110, 112, "100 TL", MAV, 20)) + grup("g-kas", kas(270, 72) + yazi(None, 270, 112, "50 TL", TUR, 20)) + yazi("t-art", 190, 74, "+", ACIK, 26)
         + yazi("e-1", 176, 148, "(100 + 50) · n = 150n", ACIK, 23, "iz-gizli") + grup("e-2", parca(54, 180, [("100n", MAV, 66), ("+", ACIK, 20), ("50n", TUR, 60), ("= 150n", ACIK, 98)], 23), "iz-gizli")
         + yazi("e-3", 176, 222, "(150 − 25) · n", ACIK, 23, "iz-gizli") + yazi("e-4", 176, 254, "150n − 25n = 125n", SARI, 23, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, "6(k − 5) = ?", ACIK, 42) + "</g>" + pisi(*PB))
B3 = {"baslik": "Bisiklet ve kask", "sahne": S3, "adimlar": [
    ad("Bir saatlik kirada bisiklet 100 lira, kask 50 lira. Bir kişi 150 lira öder.", vurgu=["g-bis", "g-kas"]),
    ad("Arkadaş grubu n kişi. Birinci yol: Bir kişinin parasını n ile çarp. 150n eder.", ac=["e-1"], vurgu=["e-1"]),
    ad("İkinci yol: Bütün bisikletler 100n, bütün kasklar 50n. Toplamı yine 150n.", ac=["e-2"], vurgu=["e-2"]),
    ad("Sağlam getirene 25 lira geri veriliyor. Çıkarmada da iki yol aynı: 150n − 25n = 125n.", ac=["e-3", "e-4"], vurgu=["e-3", "e-4"]),
    ad("Akılda kalsın: Çarpma, çıkarma üzerine de dağılır. Aradaki eksi yerinde kalır.", vurgu=["e-4"]),
    ad("Şimdi sıra sende. Parantezin içinde çıkarma var.", kapa=["g-bis", "g-kas", "t-art", "e-1", "e-2", "e-3", "e-4"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 2, "soru": "50n bütün grup için neyin ücreti? Dokun.", "hedef": "g-kas", "dokun": ["g-bis", "g-kas"]},
  "sor": {"soru": "6(k − 5) hangisine eşittir?", "secenekler": ["6k − 5", "6k − 30"], "dogru": 1, "ipucu": "Dıştaki sayı kaç terimle çarpılıyordu? Aradaki işaret değişti mi?"}}

# 4. bölüm: 2x − (x − 1)
S4 = svg("2x eksi parantez içinde x eksi 1", grup("i-1", parca(74, 82, [("2x", ACIK, 50), ("−", KIR, 34), ("(", ACIK, 20), ("x", MAV, 34), ("−", TUR, 34), ("1", TUR, 26), (")", ACIK, 20)], 36))
         + grup("y-bir", yazi(None, 141, 30, "−1 ile çarp", KIR, 18), "iz-gizli") + grup("o-1", yayok(141, 56, 194, 50, 0, -14, KIR), "iz-gizli") + grup("o-2", yayok(141, 56, 250, 50, 0, -34, KIR), "iz-gizli")
         + yazi("e-1", 176, 126, "(−1) · x = −x", MAV, 23, "iz-gizli") + yazi("e-2", 176, 160, "(−1) · (−1) = +1", TUR, 23, "iz-gizli") + grup("e-3", parca(60, 206, [("2x", ACIK, 40), ("− x", MAV, 50), ("+ 1", TUR, 50), ("= x + 1", SARI, 100)], 27), "iz-gizli") + yazi("e-4", 176, 250, "içerideki işaretler değişti", ACIK, 19, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, "−(3 − y) = ?", ACIK, 42) + "</g>" + pisi(*PB))
B4 = {"baslik": "Parantezin önünde eksi", "sahne": S4, "adimlar": [
    ad("Şu ifadede parantezin önünde yalnız eksi var. Bu, parantezi eksi 1 ile çarpmak demektir.", ac=["y-bir"], vurgu=["y-bir"]),
    ad("Önce x: Eksi 1 çarpı x, eksi x eder.", ac=["o-1", "e-1"], vurgu=["e-1"]),
    ad("Sonra eksi 1: Eksi 1 çarpı eksi 1, artı 1 eder.", ac=["o-2", "e-2"], vurgu=["e-2"]),
    ad("Elimizde 2x − x + 1 kaldı. Benzerleri birleştirince x + 1 olur.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Parantezin önünde eksi varsa içerideki her terimin işareti değişir.", ac=["e-4"], vurgu=["e-4"]),
    ad("Şimdi sıra sende.", kapa=["i-1", "y-bir", "o-1", "o-2", "e-1", "e-2", "e-3", "e-4"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "sor": {"soru": "−(3 − y) hangisine eşittir?", "secenekler": ["−3 + y", "−3 − y"], "dogru": 0, "ipucu": "Parantezin içinde kaç terim var? Her birinin işareti ne olur?"}}
IZLE = {"baslik": "Pisi parantezi açıyor",
        "hap": [{"i": 0, "c": "Bir terimi sayıyla çarparken {katsayıyı|harfi} çarp, harfi aynen yaz."}, {"i": 1, "c": "Dıştaki sayı, içerideki {her|ilk} terimle çarpılır."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Katsayıyla Çarpma": {"bolum": 0, "kadar": 3, "vurgu": ["e-1"], "klip": [0, 4]},
                    "Dağılma Özelliği": {"bolum": 1, "kadar": 4, "vurgu": ["e-1"], "klip": [0, 4]},
                    "Çıkarmada Dağılma": {"bolum": 2, "kadar": 4, "vurgu": ["e-4"], "klip": [2, 4]},
                    "İki Yol, Aynı Sonuç": {"bolum": 2, "kadar": 3, "vurgu": ["e-1", "e-2"], "klip": [0, 2]},
                    "Eksiyi Dağıtma": {"bolum": 3, "kadar": 4, "vurgu": ["e-1", "e-2"], "klip": [0, 4]}}}
