# Matematik 2. dönem u7k4 — Ayrık ve Ayrık Olmayan Olaylar · İzle verisi (kitap s. 85–87)
# Kitaptan: 12 forma numarası (s. 85), altı zekâ oyunu ve mangala (s. 86), 16 katlı iş merkezi (s. 87). Kitap dışı: iki halkalı gösterim (1'den 10'a sayılar) ve soru örnekleri.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_olasilik.py")).items() if not k.startswith("__")})
forma = lambda x, y, t, r="#e4eaff": f"<path d='M{x - 9},{y - 16} L{x - 20},{y - 9} L{x - 15},{y + 1} L{x - 11},{y - 2} V{y + 17} H{x + 11} V{y - 2} L{x + 15},{y + 1} L{x + 20},{y - 9} L{x + 9},{y - 16} Q{x},{y - 9} {x - 9},{y - 16} Z' fill='{r}' stroke='{KOYU}' stroke-width='1.4'/>" + yazi(None, x, y + 10, t, KOYU, 14)

# 1. bölüm: formalar, ortak çıktı yok
TEKF, CIFT = (1, 5, 7, 9, 11, 15, 17, 19), (8, 10, 12, 14)
dz = lambda L, x, y, n, d=46, r="#e4eaff": "".join(forma(x + (i % n) * d, y + (i // n) * 44, str(t), r) for i, t in enumerate(L))
kap = lambda id_, x, w, ad_, L, n, renk: tikla(id_, x, 40, w, 134, f"<rect x='{x}' y='40' width='{w}' height='134' rx='16' fill='{renk}' fill-opacity='.14' stroke='{renk}' stroke-width='3'/>" + yazi(None, x + w / 2, 62, ad_, renk, 17) + dz(L, x + 28, 92, n), "iz-gizli")
S1 = svg("Tek ve çift numaralı formalar", grup("hepsi", dz((1, 5, 7, 8, 9, 10, 11, 12, 14, 15, 17, 19), 86, 72, 6)) + kap("k-tek", 16, 206, "tek sayı", TEKF, 4, MAV) + kap("k-cift", 256, 112, "çift sayı", CIFT, 2, TUR)
         + yazi("e-ortak", 190, 212, "ortak çıktı: yok", SARI, 21, "iz-gizli") + yazi("e-ad", 176, 250, "ayrık olaylar", ACIK, 22, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(zar(60 + i * 56, 120, i + 1) for i in range(6)) + yazi(None, 200, 184, "sayı küpü atılıyor", ACIK, 18) + "</g>" + pisi(*PB))
B1 = {"baslik": "Forma seçimi", "sahne": S1, "adimlar": [
    ad("Zeynep on iki formadan birini rastgele seçecek. Örnek uzayımız bu on iki numara.", vurgu=["hepsi"]),
    ad("Birinci olay, tek sayı seçilmesi. Bu olayın sekiz çıktısı var.", kapa=["hepsi"], ac=["k-tek"], vurgu=["k-tek"]),
    ad("İkinci olay, çift sayı seçilmesi. Bunun da dört çıktısı var.", ac=["k-cift"], vurgu=["k-cift"]),
    ad("İki yerde birden bulunan forma var mı? Hayır. Ortak çıktı yok.", ac=["e-ortak"], vurgu=["e-ortak"]),
    ad("Akılda kalsın: Ortak çıktısı olmayan olaylara ayrık olaylar denir.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Sayı küpünde iki olaya bakacağız.", kapa=["k-tek", "k-cift", "e-ortak", "e-ad"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 2, "soru": "On iki numaralı forma hangi olayda? Dokun.", "hedef": "k-cift", "dokun": ["k-tek", "k-cift"]},
  "sor": {"soru": "“2'den küçük gelmesi” ile “4'ten büyük gelmesi” ayrık mıdır?", "secenekler": ["Evet, ayrıktır.", "Hayır, ortak çıktı var."], "dogru": 0, "ipucu": "Formalarda iki kutuya da bakıp ne aradığımızı hatırla."}}

# 2. bölüm: asansör (1–16)
ASAL, TEKS, DORT = (2, 3, 5, 7, 11, 13), tuple(range(1, 17, 2)), (4, 8, 12, 16)
kx, ky = lambda n: 48 + ((n - 1) % 8) * 40, lambda n: 60 + ((n - 1) // 8) * 58
hal = lambda id_, L, renk, k, cls="iz-gizli": grup(id_, "".join(f"<rect x='{kx(n) - k}' y='{ky(n) - k}' width='{2 * k}' height='{2 * k}' rx='7' fill='none' stroke='{renk}' stroke-width='3.4'/>" for n in L), cls)
S2 = svg("16 katlı binanın asansör düğmeleri", grup("kat", "".join(f"<circle cx='{kx(n)}' cy='{ky(n)}' r='12' fill='#e4eaff'/>" + yazi(None, kx(n), ky(n) + 5, str(n), KOYU, 14) for n in range(1, 17)))
         + grup("ortak", "".join(f"<circle cx='{kx(n)}' cy='{ky(n)}' r='12' fill='{SARI}'/>" + yazi(None, kx(n), ky(n) + 5, str(n), KOYU, 14) for n in ASAL if n % 2), "iz-gizli")
         + hal("o-asal", ASAL, MAV, 14) + hal("o-dort", DORT, TUR, 18) + hal("o-tek", TEKS, TUR, 18)
         + yazi("t-asal", 40, 168, "mavi: asal sayı", MAV, 17, "iz-gizli", "start") + yazi("t-dort", 200, 168, "turuncu: 4'ün katı", TUR, 17, "iz-gizli", "start") + yazi("t-tek", 200, 168, "turuncu: tek sayı", TUR, 17, "iz-gizli", "start")
         + yazi("e-1", 176, 212, "ortak çıktı yok: ayrık", ACIK, 21, "iz-gizli") + yazi("e-2", 176, 212, "ortak: 3, 5, 7, 11, 13", SARI, 21, "iz-gizli") + yazi("e-3", 176, 248, "ayrık olmayan olaylar", ACIK, 21, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(tikla(f"q-{n}", 80 + ((n - 1) % 3) * 90 - 28, 86 + ((n - 1) // 3) * 90 - 28, 56, 56, zar(80 + ((n - 1) % 3) * 90, 86 + ((n - 1) // 3) * 90, n, 27)) for n in range(1, 7)) + "</g>" + pisi(*PB))
B2 = {"baslik": "Asansör hangi katta?", "sahne": S2, "adimlar": [
    ad("On altı katlı bir binadayız. Asansör rastgele bir katta duracak. Asal sayılı katları mavi çerçeveye alalım.", ac=["o-asal", "t-asal"], vurgu=["o-asal"]),
    ad("Dördün katı olan katlar turuncu olsun. İki çerçevesi olan kat yok. Bu olaylar ayrık.", ac=["o-dort", "t-dort", "e-1"], vurgu=["o-dort"]),
    ad("Şimdi turuncuyu değiştirelim: tek sayılı katlar. Bak, bazı katların iki çerçevesi var!", kapa=["o-dort", "t-dort", "e-1"], ac=["o-tek", "t-tek"], vurgu=["o-tek"]),
    ad("Üç, beş, yedi, on bir ve on üç hem asal hem tek. Bunlar ortak çıktılar.", ac=["ortak", "e-2"], vurgu=["ortak"]),
    ad("Akılda kalsın: Bir tane bile ortak çıktı varsa olaylar ayrık değildir.", ac=["e-3"], vurgu=["e-3"]),
    ad("Şimdi sıra sende. Sayı küpünün altı yüzüne bak.", kapa=["kat", "ortak", "o-asal", "o-tek", "t-asal", "t-tek", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [1, 3, 4], "sor": {"soru": "“Tek sayı” ile “4'ten büyük sayı” olaylarının ortak çıktısına dokun.", "hedef": "q-5", "ad": "5", "ipucu": "İki çerçevesi birden olan katları nasıl bulduğumuzu hatırla."}}

# 3. bölüm: iki halka (1–10)
say = lambda L, r=ACIK: "".join(yazi(None, x, y, str(t), r, 21) for t, x, y in L)
S3 = svg("İki halkada çift sayılar ve beşten büyük sayılar", grup("t-ad", yazi(None, 100, 30, "çift", MAV, 18) + yazi(None, 262, 30, "beşten büyük", TUR, 18)) + tikla("h-sol", 44, 44, 84, 150, halka(134, 120, 78, MAV)) + tikla("h-sag", 228, 44, 84, 150, halka(222, 120, 78, TUR))
         + grup("n-sol", say(((2, 92, 104), (4, 92, 150))), "iz-gizli") + grup("n-sag", say(((7, 268, 104), (9, 268, 150))), "iz-gizli") + tikla("n-orta", 146, 60, 64, 120, say(((6, 178, 94), (8, 178, 128), (10, 178, 162)), SARI), "iz-gizli")
         + grup("n-dis", say(((1, 336, 90), (3, 336, 126), (5, 336, 162)), SOLUK), "iz-gizli") + yazi("e-ortak", 178, 232, "ortada: ortak çıktılar", SARI, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 100, 30, "4'ün katı", MAV, 18) + yazi(None, 262, 30, "7'den büyük", TUR, 18) + halka(134, 120, 78, MAV) + halka(222, 120, 78, TUR) + tikla("q-sol", 60, 66, 76, 108, "") + tikla("q-orta", 148, 60, 60, 120, "") + tikla("q-sag", 220, 66, 76, 108, "")
         + f"<rect x='150' y='214' width='56' height='46' rx='10' fill='{SARI}'/>" + yazi(None, 178, 246, "8", KOYU, 28) + "</g>" + pisi(*PB))
B3 = {"baslik": "İki halka", "sahne": S3, "adimlar": [
    ad("Birden ona kadar bir sayı seçiyoruz. Her olay için bir halka çizelim: çift sayılar ve beşten büyük sayılar.", vurgu=["h-sol", "h-sag"]),
    ad("İki ve dört yalnız çift. Yedi ve dokuz yalnız beşten büyük.", ac=["n-sol", "n-sag"], vurgu=["n-sol", "n-sag"]),
    ad("Altı, sekiz ve on, her iki olaya da uyuyor. Onları iki halkanın kesiştiği yere yazarız.", ac=["n-orta", "e-ortak"], vurgu=["n-orta"]),
    ad("Bir, üç ve beş hiçbirine uymuyor. Halkaların dışında kalır.", ac=["n-dis"], vurgu=["n-dis"]),
    ad("Akılda kalsın: Halkaların kesiştiği yer boşsa olaylar ayrıktır. Doluysa ayrık değildir.", vurgu=["n-orta"]),
    ad("Şimdi sıra sende. Halkaların adı değişti. Sarı karttaki sekizi yerleştir.", kapa=["t-ad", "h-sol", "h-sag", "n-sol", "n-sag", "n-orta", "n-dis", "e-ortak"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 4], "sor": {"soru": "8 sayısı hangi bölgeye yazılır? Dokun.", "hedef": "q-orta", "ad": "iki halkanın kesiştiği yer", "ipucu": "Altı, sekiz ve on için yaptığımız kontrolü bu halkalarla yap."}}

# 4. bölüm: olay ve tümleyeni
OYUN = ("reversi", "santranç", "pentago", "surakarta", "dama")
kutu_ = lambda x, y, w, t, r: f"<rect x='{x}' y='{y}' width='{w}' height='34' rx='9' fill='{r}' stroke='{KOYU}' stroke-width='1.5'/>" + yazi(None, x + w / 2, y + 23, t, KOYU, 17)
S4 = svg("Mangala seçilmesi ve mangala dışında bir oyun seçilmesi", tikla("a-m", 18, 56, 118, 130, f"<rect x='18' y='56' width='118' height='130' rx='16' fill='{MAV}' fill-opacity='.14' stroke='{MAV}' stroke-width='3'/>" + kutu_(28, 104, 98, "mangala", MAV))
         + tikla("a-d", 150, 56, 234, 130, f"<rect x='150' y='56' width='234' height='130' rx='16' fill='{TUR}' fill-opacity='.14' stroke='{TUR}' stroke-width='3'/>" + "".join(kutu_(160 + (i % 2) * 110, 66 + (i // 2) * 39, 104, t, TUR) for i, t in enumerate(OYUN)), "iz-gizli")
         + yazi("t-1", 77, 44, "mangala", MAV, 17) + yazi("t-2", 267, 44, "mangala değil", TUR, 17, "iz-gizli") + yazi("e-1", 176, 218, "ortak çıktı yok: ayrık", SARI, 20, "iz-gizli") + yazi("e-2", 176, 250, "birlikte: örnek uzay", ACIK, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + torba(110, 50, 180, 150) + "".join(top(x, y, c, 15) for x, y, c in ((160, 100, KIR), (206, 92, YES), (246, 108, MAV), (150, 146, MAV), (194, 140, KIR), (238, 154, YES))) + "</g>" + pisi(*PB))
B4 = {"baslik": "Mangala mı, başka bir oyun mu?", "sahne": S4, "adimlar": [
    ad("Ege altı zekâ oyunundan birini rastgele seçecek. Bir olay, mangala seçmesi olsun.", vurgu=["a-m"]),
    ad("Bu olayın tümleyeni, mangala dışında bir oyun seçmesi. Beş çıktısı var.", ac=["a-d", "t-2"], vurgu=["a-d"]),
    ad("Bir oyun hem mangala hem mangala dışı olamaz. Ortak çıktı yok.", ac=["e-1"], vurgu=["e-1"]),
    ad("İkisini birleştirince altı oyunun hepsi tamamlanıyor.", ac=["e-2"], vurgu=["a-m", "a-d"]),
    ad("Akılda kalsın: Bir olay ile tümleyeni her zaman ayrıktır.", vurgu=["e-1"]),
    ad("Şimdi sıra sende. Torbada kırmızı, mavi ve yeşil toplar var.", kapa=["a-m", "a-d", "t-1", "t-2", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 4], "ara": {"sonra": 2, "soru": "Mangala seçmenin tümleyeni hangi kutuda? Dokun.", "hedef": "a-d", "dokun": ["a-m", "a-d"]},
  "sor": {"soru": "Kırmızı top çekme olayının tümleyeni hangisidir?", "secenekler": ["Yalnız mavi top çekme", "Mavi ya da yeşil top çekme"], "dogru": 1, "ipucu": "Mangala dışında kaç oyunu aldığımızı hatırla."}}
IZLE = {"baslik": "Pisi ortak çıktı arıyor",
        "hap": [{"i": 1, "c": "Ortak çıktısı {olmayan|olan} olaylara ayrık olaylar denir."}, {"i": 4, "c": "Bir olay ile tümleyeni her zaman {ayrıktır|eşit olasılıklıdır}."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Çıktıları Yan Yana Yaz": {"bolum": 0, "kadar": 3, "vurgu": ["k-tek", "k-cift"], "klip": [0, 3]},
                    "Ayrık Olaylar": {"bolum": 0, "kadar": 5, "vurgu": ["e-ad"], "klip": [2, 5]},
                    "Ayrık Olmayan Olaylar": {"bolum": 1, "kadar": 4, "vurgu": ["ortak"], "klip": [2, 5]},
                    "İki Halka": {"bolum": 2, "kadar": 3, "vurgu": ["n-orta"], "klip": [0, 5]},
                    "Olay ve Tümleyeni": {"bolum": 3, "kadar": 3, "vurgu": ["a-m", "a-d"], "klip": [0, 5]}}}
