# Matematik 2. dönem u6k1 — Kaç Fazla, Kaç Katı? · İzle verisi (kitap s. 38–40)
# Kitaptan: dinozor 15 m ve zürafa 2,5 m (s. 38), kalemler 5 ve 15 cm (s. 39), fideler 8→12 ve 12→16 cm (s. 40). Kitap dışı: mavi kalem ("3 katı kadar fazla" için), soru örnekleri.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_oran.py")).items() if not k.startswith("__")})
Z, X0 = 20, 44   # 1 m = 20 birim
def boyun(x, y, w, renk, bas):
    """Yatay uzanan boyun: şerit + ucunda baş (baş ölçüye girmez)."""
    b = (f"<ellipse cx='{x + w + 13}' cy='{y + 11}' rx='15' ry='10' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/><circle cx='{x + w + 17}' cy='{y + 8}' r='2.4' fill='{KOYU}'/>" if bas == "d" else
         f"<path d='M{x + w + 4},{y + 2} l-1,-11 M{x + w + 12},{y + 2} l1,-11' stroke='{renk}' stroke-width='3.4' stroke-linecap='round'/><ellipse cx='{x + w + 13}' cy='{y + 12}' rx='14' ry='9' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/><circle cx='{x + w + 15}' cy='{y + 9}' r='2.2' fill='{KOYU}'/>")
    return b + serit(x, y, w, 24, renk, 1, 3)
DN = lambda id_, y: tikla(id_, X0 - 6, y - 32, 338, 62, boyun(X0, y, 15 * Z, YES, "d") + yazi(None, X0, y - 13, "dinozor boynu: 15 m", ACIK, 16, "", "start"))
ZR = lambda id_, y: tikla(id_, X0 - 6, y - 38, 92, 68, boyun(X0, y, 2.5 * Z, TUR, "z") + yazi(None, X0, y - 17, "zürafa: 2,5 m", ACIK, 16, "", "start"))

# 1. bölüm: kaç fazla
S1 = svg("Dinozor ve zürafanın boyun uzunlukları", DN("b-d", 66) + ZR("b-z", 146)
         + tikla("fark", X0 + 92, 132, 246, 44, f"<rect x='{X0 + 50}' y='146' width='250' height='24' rx='3' fill='none' stroke='{SARI}' stroke-width='2.6' stroke-dasharray='7 5'/>", "iz-gizli")
         + yazi("e-islem", 200, 214, "15 − 2,5 = 12,5 m", SARI, 24, "iz-gizli") + yazi("e-ad", 176, 256, "toplamsal karşılaştırma", ACIK, 19, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + serit(40, 90, 280, 30, MAV) + yazi(None, 180, 80, "mavi: 20 cm", ACIK, 18) + serit(40, 170, 112, 30, KIR) + yazi(None, 96, 160, "kırmızı: 8 cm", ACIK, 18) + "</g>"
         + kay("y-p1", *PB, 340, 206, 384, 240) + kay("y-p2", 340, 206, *PB, 384, 240) + pisi(*PB))
B1 = {"baslik": "Uzun boyunlar yarışıyor", "sahne": S1, "adimlar": [
    ad("İki uzun boynu karşılaştıralım. Dinozorun boynu on beş metre, zürafanınki iki buçuk metre.", vurgu=["b-d", "b-z"]),
    ad("İlk sorumuz şu: Dinozorun boynu ne kadar daha uzun? Aradaki boşluğa bak.", ac=["fark"], vurgu=["fark"]),
    ad("Farkı çıkarmayla buluruz. On beşten iki buçuk çıkarsa on iki buçuk metre kalır.", ac=["e-islem"], vurgu=["e-islem"], yol=["y-p1"]),
    ad("Ne kadar fazla ya da ne kadar az diye sorarsak, toplamsal karşılaştırma yaparız.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Akılda kalsın: Kaç fazla sorusunda iki sayının farkını alırız.", vurgu=["e-islem"]),
    ad("Şimdi sıra sende. İki şeridin uzunluğu üstünde yazıyor.", kapa=["b-d", "b-z", "fark", "e-islem", "e-ad"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 1, "soru": "Aradaki farkı gösteren yere dokun.", "hedef": "fark", "dokun": ["fark", "b-d", "b-z"]},
  "sor": {"soru": "Mavi şerit, kırmızı şeritten ne kadar uzun?", "secenekler": ["28 cm", "12 cm"], "dogru": 1, "ipucu": "Çıkarmadan söz eden cümleyi hatırla."}}

# 2. bölüm: kaç katı
kopya = "".join(serit(X0 + i * 50, 146, 50, 24, TUR if i == 0 else "#ffc078", 1, 3) + yazi(None, X0 + i * 50 + 25, 164, str(i + 1), KOYU, 16) for i in range(6))
K = 26
kareli = lambda x, y, n, renk: serit(x, y, n * K, 28, renk, n, 3)
S2 = svg("Zürafanın boynu dinozorun boynuna altı kez sığıyor", grup("b-d", boyun(X0, 66, 15 * Z, YES, "d") + yazi(None, X0, 53, "dinozor boynu: 15 m", ACIK, 16, "", "start"))
         + grup("b-z", boyun(X0, 146, 50, TUR, "z") + yazi(None, X0, 129, "zürafa: 2,5 m", ACIK, 16, "", "start"))
         + grup("alti", yazi(None, X0, 134, "zürafanın boynu, yan yana", ACIK, 16, "", "start") + kopya, "iz-gizli")
         + yazi("e-islem", 200, 214, "15 ÷ 2,5 = 6 katı", SARI, 24, "iz-gizli") + yazi("e-ad", 176, 256, "çarpımsal karşılaştırma", ACIK, 19, "iz-gizli")
         + grup("e-iki", yazi(None, 44, 222, "kaç fazla?  →  çıkar", ACIK, 21, "", "start") + yazi(None, 44, 258, "kaç katı?  →  böl", SARI, 21, "", "start"), "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 40, 42, "mavi şerit", ACIK, 16, "", "start") + kareli(40, 50, 2, MAV)
         + "".join(tikla(i, 32, y - 8, 300, 44, kareli(40, y, n, "#cfe0ff")) for i, y, n in (("m-a", 112, 6), ("m-b", 172, 8), ("m-c", 232, 4))) + "</g>"
         + kay("y-p1", *PB, 340, 206, 384, 240) + kay("y-p2", 340, 206, *PB, 384, 240) + pisi(*PB))
B2 = {"baslik": "Kaç kez sığar?", "sahne": S2, "adimlar": [
    ad("Aynı iki boyna başka bir soru soralım: Dinozorun boynu, zürafanınkinin kaç katı?", vurgu=["b-d", "b-z"]),
    ad("Zürafanın boynunu yan yana dizelim. Tam altı tane sığdı!", kapa=["b-z"], ac=["alti"], vurgu=["alti"]),
    ad("Bunu bölmeyle buluruz. On beş bölü iki buçuk, altı eder. Yani altı katı.", ac=["e-islem"], vurgu=["e-islem"], yol=["y-p1"]),
    ad("Kaç katı ya da kaçta kaçı diye sorarsak, çarpımsal karşılaştırma yaparız.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Akılda kalsın: Kaç fazla için çıkar, kaç katı için böl.", kapa=["e-islem", "e-ad"], ac=["e-iki"], vurgu=["e-iki"]),
    ad("Şimdi sıra sende. Üstte küçük mavi bir şerit var. Altındaki üç şeridi incele.", kapa=["b-d", "alti", "e-iki"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 4], "sor": {"soru": "Mavi şeridin 4 katı uzunluğundaki şeride dokun.", "hedef": "m-b", "ad": "8 kareli şerit", "ipucu": "Boyunları yan yana dizdiğimiz cümleyi hatırla."}}

# 3. bölüm: kaçta kaçı, katı kadar fazla (1 cm = 15 birim)
C = 15; X3 = 36
S3 = svg("Yeşil, sarı ve mavi kalemin uzunlukları", tikla("k-y", 30, 34, 170, 52, yazi(None, X3, 46, "yeşil: 5 cm", ACIK, 16, "", "start") + kalem(X3, 54, 5 * C, 26, YES))
         + tikla("k-s", 30, 98, 300, 56, yazi(None, X3, 112, "sarı: 15 cm", ACIK, 16, "", "start") + kalem(X3, 120, 15 * C, 26, "#ffe066"))
         + grup("bol3", "".join(f"<path d='M{X3 + i * 5 * C},116 v34' stroke='{KIR}' stroke-width='3'/>" for i in (1, 2)) + yazi(None, 330, 139, "3 katı", SARI, 19))
         + grup("ucte", serit(X3, 120, 5 * C, 26, YES, 1, 2) + yazi(None, 262, 73, "sarının üçte biri", SARI, 19), "iz-gizli")
         + tikla("k-m", 30, 172, 340, 56, yazi(None, X3, 186, "mavi: 20 cm", ACIK, 16, "", "start") + kalem(X3, 194, 20 * C, 26, MAV), "iz-gizli")
         + grup("y-ek", serit(X3, 194, 5 * C, 26, YES, 1, 2) + kose(X3 + 5 * C, X3 + 20 * C, 234) + yazi(None, 222, 262, "3 katı kadar fazlası", SARI, 18), "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(f"<path d='M50,{y} h{w}' stroke='#f3e6c8' stroke-width='9' stroke-linecap='round'/><path d='M50,{y} h{w}' stroke='#b08850' stroke-width='9' stroke-dasharray='2 9'/>" + yazi(None, 46, y - 16, t, ACIK, 18, "", "start") for y, w, t in ((100, 70, "kısa ip: 2 m"), (180, 280, "uzun ip: 8 m"))) + "</g>"
         + kay("y-p1", *PB, 350, 78, 392, 170) + kay("y-p2", 350, 78, *PB, 392, 170) + pisi(*PB))
B3 = {"baslik": "Kalemlere iki yönden bak", "sahne": S3, "adimlar": [
    ad("Yeşil kalem beş, sarı kalem on beş santimetre. Sarı kalem, yeşilin üç katı.", vurgu=["bol3"]),
    ad("Şimdi tersten bakalım. Yeşil kalem de sarı kalemin üçte biri kadardır.", ac=["ucte"], vurgu=["ucte"], yol=["y-p1"]),
    ad("Dikkat! “Üç katı” ile “üç katı kadar fazla” aynı şey değildir.", kapa=["ucte"], vurgu=["bol3"], yol=["y-p2"]),
    ad("Mavi kalem, yeşilden üç katı kadar fazla. Beşin üstüne on beş ekledik: yirmi santimetre.", ac=["k-m", "y-ek"], vurgu=["y-ek"]),
    ad("Akılda kalsın: “Katı kadar fazla” sözünü görünce kendisini de eklemeyi unutma.", vurgu=["y-ek"]),
    ad("Şimdi sıra sende. Biri kısa, biri uzun iki ip var.", kapa=["k-y", "k-s", "k-m", "bol3", "y-ek"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 3, "soru": "Yeşilin tam üç katı olan kaleme dokun.", "hedef": "k-s", "dokun": ["k-s", "k-m", "k-y"], "gizle": ["bol3", "y-ek"]},
  "sor": {"soru": "Kısa ip, uzun ipin kaçta kaçıdır?", "secenekler": ["[[1/4]]'i", "[[1/6]]'i"], "dogru": 0, "ipucu": "“Tersten bakalım” diye başlayan yeri hatırla."}}

# 4. bölüm: fideler (1 cm = 10 birim)
T4 = 226
def sutun(x, h, renk): return f"<rect x='{x}' y='{T4 - h * 10}' width='34' height='{h * 10}' rx='3' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/>" + yazi(None, x + 17, T4 - h * 10 - 7, str(h), ACIK, 16)
def fide(id_, x, a, b, ad_): return tikla(id_, x - 10, 40, 104, 212, sutun(x, a, "#8bc34a") + sutun(x + 40, b, TUR) + yazi(None, x + 37, T4 + 20, ad_, ACIK, 17))
eksen = f"<path d='M44,50 V{T4} H350' stroke='{SOLUK}' stroke-width='2.6' fill='none' stroke-linecap='round'/>" + yazi(None, 40, 36, "boy (cm)", SOLUK, 14, "", "start")
def fidan(id_, x, a, b):
    s = 9; yap = lambda cx, h: f"<path d='M{cx},190 V{190 - h * s}' stroke='#8bc34a' stroke-width='6' stroke-linecap='round'/><ellipse cx='{cx - 8}' cy='{190 - h * s + 4}' rx='9' ry='5' fill='#8bc34a' transform='rotate(25 {cx - 8} {190 - h * s + 4})'/><ellipse cx='{cx + 8}' cy='{190 - h * s + 4}' rx='9' ry='5' fill='#8bc34a' transform='rotate(-25 {cx + 8} {190 - h * s + 4})'/>"
    return tikla(id_, x - 48, 56, 100, 176, yap(x - 24, a) + yap(x + 24, b) + f"<path d='M{x - 42},191 h86' stroke='#b08850' stroke-width='5' stroke-linecap='round'/>" + yazi(None, x, 220, f"{a} cm → {b} cm", ACIK, 15))
S4 = svg("Fesleğen ve nane fidelerinin boyları", grup("eks", eksen) + fide("f-f", 74, 8, 12, "fesleğen") + fide("f-n", 218, 12, 16, "nane")
         + grup("y-art", yazi(None, 111, 272, "+4 cm", SARI, 19) + yazi(None, 255, 272, "+4 cm", SARI, 19), "iz-gizli")
         + yazi("y-k1", 111, 272, "1,5 katı", SARI, 19, "iz-gizli") + yazi("y-k2", 260, 272, "1,5 kattan az", SARI, 19, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + fidan("q-a", 74, 9, 12) + fidan("q-b", 200, 3, 6) + fidan("q-c", 326, 5, 8) + "</g>"
         + pisi(*PB))
B4 = {"baslik": "Eşit uzayan iki fide", "sahne": S4, "adimlar": [
    ad("İki fidenin bir haftadaki değişimine bakalım. Yeşil sütun ilk boy, turuncu sütun bir hafta sonraki boy.", vurgu=["f-f", "f-n"]),
    ad("Fesleğen sekizden on ikiye, nane on ikiden on altıya çıktı. İkisi de dört santimetre uzadı.", ac=["y-art"], vurgu=["y-art"]),
    ad("Bir de kaç katına çıktıklarına bakalım. On iki bölü sekiz: Fesleğen bir buçuk katına çıktı.", kapa=["y-art"], ac=["y-k1"], vurgu=["y-k1"]),
    ad("Nanede on altıyı on ikiye böleriz. Bir buçuktan az çıkar. Kendi boyuna göre fesleğen daha çok uzadı.", ac=["y-k2"], vurgu=["y-k2"]),
    ad("Akılda kalsın: Artış aynı olsa bile kat farklı olabilir.", vurgu=["y-k1", "y-k2"]),
    ad("Şimdi sıra sende. Üç fidanın da ilk ve son boyu altında yazıyor.", kapa=["eks", "f-f", "f-n", "y-k1", "y-k2"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 1, "soru": "Başlangıçta kısa olan fide hangisi? Dokun.", "hedef": "f-f", "dokun": ["f-f", "f-n"]},
  "sor": {"soru": "Hangi fidan ilk boyunun 2 katına çıktı? Dokun.", "hedef": "q-b", "ad": "3 cm'den 6 cm'ye çıkan fidan", "ipucu": "Bölme yaptığımız iki cümleyi hatırla."}}
IZLE = {"baslik": "Pisi ölçüyor: kaç fazla, kaç katı?",
        "hap": [{"i": 0, "c": "Kaç fazla sorusunda {çıkarma|bölme} yaparız."}, {"i": 1, "c": "Kaç katı sorusunda {bölme|çıkarma} yaparız."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Toplamsal Karşılaştırma": {"bolum": 0, "kadar": 4, "vurgu": ["e-islem"], "klip": [0, 4]},
                    "Çarpımsal Karşılaştırma": {"bolum": 1, "kadar": 4, "vurgu": ["e-islem"], "klip": [0, 4]},
                    "Sözden İlişkiyi Tanı": {"bolum": 1, "kadar": 5, "vurgu": ["e-iki"], "klip": [2, 5]},
                    "Kaçta Kaçı?": {"bolum": 2, "kadar": 2, "vurgu": ["ucte"], "klip": [0, 2]},
                    "Katı mı, Katı Kadar Fazla mı?": {"bolum": 2, "kadar": 4, "vurgu": ["y-ek"], "klip": [2, 5]},
                    "Aynı Artış, Farklı Kat": {"bolum": 3, "kadar": 4, "vurgu": ["y-k1", "y-k2"], "klip": [0, 5]}}}
