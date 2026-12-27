# Matematik 2. dönem u8k2 — Cebirsel İfadelerde Toplama ve Çıkarma · İzle verisi (kitap s. 98–102)
# Kitaptan: barınağa 4 ve 3 paket mama (s. 98), 3a + 5b + a (s. 99), robotun ileri geri hareketi ve a − (−b) (s. 99, 100), terzinin kumaşı (s. 100), değişme özelliği (s. 102). Bölüm soruları bizimdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})

# 1. bölüm: mama paketleri
def paket(x, y, r=MAV): return f"<path d='M{x + 3},{y} h32 l-3,8 v38 a5,5 0 0 1 -5,5 h-16 a5,5 0 0 1 -5,-5 v-38 Z' fill='{r}' stroke='{KOYU}' stroke-width='1.6'/><path d='M{x + 6},{y + 8} h26' stroke='{KOYU}' stroke-width='1.6'/>" + yazi(None, x + 19, y + 36, "x", KOYU, 21)
S1 = svg("Dört paket ve üç paket mama", grup("p-4", "".join(paket(22 + i * 46, 40) for i in range(4)) + yazi(None, 110, 122, "4x", MAV, 26)) + grup("p-3", "".join(paket(230 + i * 46, 40) for i in range(3)) + yazi(None, 296, 122, "3x", MAV, 26), "iz-gizli")
         + grup("e-top", f"<path d='M24,144 v10 H362 v-10' stroke='{SARI}' stroke-width='3' fill='none'/>" + yazi(None, 190, 186, "4x + 3x = 7x", SARI, 30), "iz-gizli") + yazi("e-kat", 176, 226, "4 + 3 = 7, harf aynı: x", ACIK, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(paket(44 + i * 54, 70) for i in range(6)) + "".join(capraz(44 + i * 54, 66, 38, 58) for i in (4, 5)) + yazi(None, 200, 180, "6x − 2x = ?", ACIK, 32) + "</g>" + pisi(*PB))
B1 = {"baslik": "Kaç paket mama?", "sahne": S1, "adimlar": [
    ad("Deniz barınağa 4 paket kedi maması götürdü. Bir paketin kütlesini bilmiyoruz, ona x diyelim. Hepsi 4x eder.", vurgu=["p-4"]),
    ad("Ertesi gün 3 paket daha götürdü. Bu da 3x eder.", ac=["p-3"], vurgu=["p-3"]),
    ad("Paketleri sayalım: 4 artı 3, 7 paket. Yani 4x + 3x = 7x.", ac=["e-top"], vurgu=["e-top"]),
    ad("Paketlerin sayısını topladık. Paketin üstündeki harf değişmedi.", ac=["e-kat"], vurgu=["e-kat"]),
    ad("Akılda kalsın: Benzer terimleri toplarken katsayıları topla, harfi aynen yaz.", vurgu=["e-kat"]),
    ad("Şimdi sıra sende. 6 paketten 2 tanesi verildi.", kapa=["p-4", "p-3", "e-top", "e-kat"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "sor": {"soru": "6x − 2x kaçtır?", "secenekler": ["4", "4x"], "dogru": 1, "ipucu": "Kaç paket kaldı ve her paketin üstünde ne yazıyor?"}}

# 2. bölüm: 3a + 5b + a
W = 32
S2 = svg("3a artı 5b artı a ifadesinin karoları", tikla("k-3a", 14, 40, 112, 74, karolar(3, 18, 44, W, "a") + yazi(None, 70, 106, "3a", MAV, 23)) + tikla("k-5b", 132, 40, 184, 74, karolar(5, 136, 44, W, "b", TUR) + yazi(None, 224, 106, "5b", TUR, 23)) + tikla("k-a", 326, 40, 60, 74, karo(340, 44, W, "a") + yazi(None, 356, 106, "a", MAV, 23))
         + yazi(None, 129, 104, "+", ACIK, 20) + yazi(None, 326, 104, "+", ACIK, 20)
         + grup("s-a", karolar(4, 18, 136, W, "a"), "iz-gizli") + grup("s-b", karolar(5, 176, 136, W, "b", TUR), "iz-gizli") + yazi("e-4a", 88, 204, "3a + 1a = 4a", MAV, 22, "iz-gizli") + yazi("e-5b", 264, 204, "5b", TUR, 23, "iz-gizli")
         + yazi("e-son", 176, 252, "en sade hâli: 4a + 5b", SARI, 24, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + karolar(2, 30, 70, W, "x") + karolar(3, 122, 70, W, "y", TUR) + karolar(4, 250, 70, W, "x") + yazi(None, 200, 160, "2x + 3y + 4x = ?", ACIK, 30) + "</g>" + pisi(*PB))
B2 = {"baslik": "Harfleri ayır", "sahne": S2, "adimlar": [
    ad("Şu ifadeye bakalım: 3a + 5b + a. Karolarla üç terim görüyoruz.", vurgu=["k-3a", "k-5b", "k-a"]),
    ad("Terimlerin yerini değiştirince toplam değişmez. Benzer olanları yan yana getirelim.", ac=["s-a", "s-b"], vurgu=["s-a"]),
    ad("Tek başına duran a, 1a demektir. 3a + 1a = 4a.", ac=["e-4a"], vurgu=["s-a"]),
    ad("a ile b benzer terim değil. Bu yüzden 5b aynen kalır.", ac=["e-5b"], vurgu=["s-b"]),
    ad("Akılda kalsın: Yalnız benzer terimler birleşir. Ötekiler aynen yazılır.", ac=["e-son"], vurgu=["e-son"]),
    ad("Şimdi sıra sende. Bu kez harfler x ve y.", kapa=["k-3a", "k-5b", "k-a", "s-a", "s-b", "e-4a", "e-5b", "e-son"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 4], "ara": {"sonra": 1, "soru": "3a ile benzer olan terime dokun.", "hedef": "k-a", "dokun": ["k-5b", "k-a"], "gizle": ["s-a", "s-b"]},
  "sor": {"soru": "2x + 3y + 4x ifadesinin en sade hâli hangisidir?", "secenekler": ["6x + 3y", "9xy"], "dogru": 0, "ipucu": "Karoları harflerine göre ayır. Farklı harfler birleşiyor muydu?"}}

# 3. bölüm: robot (başlangıç 50; a = 230 piksel, b = 90 piksel)
rb = lambda x, y: f"<g><rect x='{x - 13}' y='{y - 40}' width='26' height='20' rx='5' fill='#c9d2ea' stroke='{KOYU}' stroke-width='1.6'/><circle cx='{x - 5}' cy='{y - 30}' r='3' fill='{KOYU}'/><circle cx='{x + 5}' cy='{y - 30}' r='3' fill='{KOYU}'/><path d='M{x},{y - 40} v-7' stroke='#c9d2ea' stroke-width='3'/><circle cx='{x}' cy='{y - 49}' r='3.5' fill='{SARI}'/><rect x='{x - 10}' y='{y - 19}' width='20' height='15' rx='3' fill='#9fb0d8' stroke='{KOYU}' stroke-width='1.6'/><circle cx='{x - 6}' cy='{y - 3}' r='4' fill='#59627f'/><circle cx='{x + 6}' cy='{y - 3}' r='4' fill='#59627f'/></g>"
okd = lambda x1, x2, y, r: f"<path d='M{x1},{y} H{x2 + (-8 if x2 > x1 else 8)}' stroke='{r}' stroke-width='7' stroke-linecap='round'/><polygon points='{x2},{y} {x2 + (-14 if x2 > x1 else 14)},{y - 9} {x2 + (-14 if x2 > x1 else 14)},{y + 9}' fill='{r}'/>"
S3 = svg("Robotun düz çizgide ileri ve geri hareketi", grup("yer", dogru(26, 360, 90) + cizik(50, 90) + yazi(None, 50, 116, "başlangıç", SOLUK, 14))
         + grup("r-0", rb(50, 88)) + grup("r-1", rb(280, 88), "iz-gizli") + grup("r-2", rb(190, 88), "iz-gizli")
         + tikla("y-a", 50, 122, 230, 40, okd(50, 280, 140, MAV) + yazi(None, 120, 166, "a ileri", MAV, 18), "iz-gizli") + tikla("y-b", 186, 166, 96, 36, okd(280, 190, 180, TUR) + yazi(None, 316, 186, "b geri", TUR, 18), "iz-gizli")
         + yazi("e-1", 176, 226, "a − b = a + (−b)", ACIK, 26, "iz-gizli") + yazi("e-2", 176, 262, "a − (−b) = a + b", SARI, 26, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, "5x − (−2x)", ACIK, 42) + "</g>" + pisi(*PB))
B3 = {"baslik": "Robot ileri, robot geri", "sahne": S3, "adimlar": [
    ad("Oyuncak robot başlangıçtan a birim ileri gitti.", kapa=["r-0"], ac=["r-1", "y-a"], vurgu=["y-a"]),
    ad("Sonra b birim geri geldi. Şimdi başlangıca göre a − b birim ötede.", kapa=["r-1"], ac=["r-2", "y-b"], vurgu=["y-b"]),
    ad("Geri gelmek, eksi b eklemek demektir. Bu yüzden a − b ile a + (−b) aynıdır.", ac=["e-1"], vurgu=["e-1"]),
    ad("Peki eksi b çıkarırsak? Eksi b'nin tersi artı b'dir. a − (−b) = a + b olur.", ac=["e-2"], vurgu=["e-2"]),
    ad("Akılda kalsın: Bir terimi çıkarmak, onun ters işaretlisini eklemektir.", vurgu=["e-1", "e-2"]),
    ad("Şimdi sıra sende. Burada eksi 2x çıkarılıyor.", kapa=["yer", "r-2", "y-a", "y-b", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 4], "ara": {"sonra": 1, "soru": "Eksi işareti hangi hareketi anlatıyor? Dokun.", "hedef": "y-b", "dokun": ["y-a", "y-b"]},
  "sor": {"soru": "5x − (−2x) hangisine eşittir?", "secenekler": ["5x − 2x", "5x + 2x"], "dogru": 1, "ipucu": "Çıkarılan terim eksi 2x. Onun ters işaretlisi nedir?"}}

# 4. bölüm: terzinin kumaşı (x karosu 78, 1 metre 28)
kx = [22 + i * 82 for i in range(3)] + [268, 300]
kr = lambda i, y=48: karo(kx[i], y, 78 if i < 3 else 28, "x" if i < 3 else "1", MAV if i < 3 else TUR, 44, 20)
S4 = svg("3x artı 2 metre kumaştan x artı 1 metre kesiliyor", grup("kal", "".join(kr(i) for i in (0, 1, 3))) + grup("kes", kr(2) + kr(4)) + grup("c-kes", capraz(kx[2], 48, 78, 44) + capraz(kx[4], 48, 28, 44), "iz-gizli") + yazi("t-1", 176, 34, "3x + 2 metre", ACIK, 19)
         + yazi("e-1", 176, 128, "kalan: 2x + 1", SARI, 26, "iz-gizli") + yazi("e-2", 176, 172, "(3x + 2) − (x + 1)", ACIK, 25, "iz-gizli") + grup("e-3", parca(54, 210, [("= 3x + 2", ACIK, 116), ("− x", KIR, 56), ("− 1", KIR, 50)], 25), "iz-gizli") + yazi("e-4", 176, 250, "= 2x + 1", SARI, 25, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, "(5a + 4) − (2a + 1)", ACIK, 34) + "</g>" + pisi(*PB))
B4 = {"baslik": "Terzinin kumaşı", "sahne": S4, "adimlar": [
    ad("Terzinin 3x + 2 metre kumaşı var: üç tane x metre, iki tane 1 metre.", vurgu=["kal", "kes"]),
    ad("Bunun x + 1 metresini kullandı. Yani hem bir x hem bir 1 metre gitti.", ac=["c-kes"], vurgu=["c-kes"]),
    ad("Geriye 2x + 1 metre kaldı.", ac=["e-1"], vurgu=["kal"]),
    ad("İşlemle de aynı. Parantezin içindeki iki terim de çıkar: Eksi x ve eksi 1.", ac=["e-2", "e-3", "e-4"], vurgu=["e-3"]),
    ad("Akılda kalsın: Bir parantezi çıkarırken içindeki her terimi çıkarırız.", vurgu=["e-3"]),
    ad("Şimdi sıra sende. Bu kez harf a.", kapa=["kal", "kes", "c-kes", "t-1", "e-1", "e-2", "e-3", "e-4"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 4], "ara": {"sonra": 1, "soru": "Terzinin elinde hangi parçalar kaldı? Dokun.", "hedef": "kal", "dokun": ["kal", "kes"]},
  "sor": {"soru": "(5a + 4) − (2a + 1) kaçtır?", "secenekler": ["3a + 5", "3a + 3"], "dogru": 1, "ipucu": "Kumaştan bir uzun, bir de kısa parça gitmişti. Burada neler gidiyor?"}}
IZLE = {"baslik": "Pisi terimleri topluyor",
        "hap": [{"i": 1, "c": "{Benzer|Farklı} terimler birleşir, ötekiler aynen yazılır."}, {"i": 4, "c": "Bir terimi çıkarmak, onun {ters|aynı} işaretlisini eklemektir."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Benzerleri Topla, Çıkar": {"bolum": 0, "kadar": 3, "vurgu": ["e-top"], "klip": [0, 4]},
                    "Farklı Harfler Birleşmez": {"bolum": 1, "kadar": 4, "vurgu": ["s-b"], "klip": [2, 4]},
                    "En Sade Hâl": {"bolum": 1, "kadar": 5, "vurgu": ["e-son"], "klip": [0, 4]},
                    "Toplamanın Özellikleri": {"bolum": 1, "kadar": 2, "vurgu": ["s-a", "s-b"], "klip": [0, 2]},
                    "Çıkarmak, Tersini Eklemek": {"bolum": 2, "kadar": 4, "vurgu": ["e-1", "e-2"], "klip": [0, 4]},
                    "Parantezi Çıkarma": {"bolum": 3, "kadar": 4, "vurgu": ["e-3"], "klip": [0, 4]}}}
