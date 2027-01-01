# Matematik 2. dönem u6k7 — Yüzde Problemleri · İzle verisi (kitap s. 64–65, 67; 1 Ocak 2027)
# Kitaptan: Nur'un %75'i 9 soru (s. 64), 80 ton suyun 28 tonu (s. 65), 200'ün %30'u, 24 000 TL'lik bilgisayarda %15 indirim ve zam (s. 67).
# Kitap dışı: 200'ün su deposu olarak anlatılması, yüzde şeridi çizimi ve bölüm soruları. Şerit ölçekli: %1 = 2,8 birim (5. bölümde 2,4).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_gez.py")).items() if not k.startswith("__")})
X0, K, BOS = 40, 2.8, "#3a4a86"
px = lambda y: X0 + y * K
def uclar(y, sol="%0", sag="%100", k=K): return yazi(None, X0 - 8, y, sol, SOLUK, 15) + yazi(None, X0 + 100 * k, y, sag, MAV, 17)
def boluk(y, h, adim, son=100, k=K): return "".join(f"<path d='M{X0 + i * k:.1f},{y} v{h}' stroke='{KOYU}' stroke-width='2'/>" for i in range(adim, son, adim))

# 1. bölüm: bütün %100; parçayı bulma (200'ün %30'u)
ads = [ad("Bu şerit bütünü gösteriyor. Bütün, her zaman yüzde yüzdür.", ac=["e-uc"], vurgu=["s-bos"]),
       ad("Depoda 200 litre su var. O zaman yüzde yüzün üstüne 200 yazarız.", ac=["e-200"], vurgu=["e-200"]),
       ad("Bu suyun yüzde otuzu bahçeye gidecek. Önce şeridi on eş parçaya bölelim.", ac=["c-on"], vurgu=["c-on"]),
       ad("Bir parça yüzde on. 200 bölü 10, yani 20 litre.", ac=["d-bir", "e-20"], vurgu=["d-bir"]),
       ad("Yüzde otuz için üç parça doldurduk. 3 çarpı 20, 60 litre.", sinif={"d-uc": "+b"}, ac=["e-60"], vurgu=["d-uc", "e-60"]),
       ad("Akılda kalsın: Önce yüzde onu bul, sonra çarp.", vurgu=["d-bir", "d-uc"]),
       ad("Şimdi sıra sende. Bu kez bütün 400 lira. Şerit yine on eş parça.", kapa=["s-bos", "c-on", "d-bir", "d-uc", "e-uc", "e-200", "e-20", "e-60"], ac=["soruOrn"])]
B1 = bolum("Su deposu", "Yüzde şeridi: bütün 200 litre, yüzde otuzu 60 litre",
     grup("s-bos", serit(X0, 90, 280, 50, BOS)) + uzar("d-uc", serit(X0, 90, 84, 50, TUR), X0) + grup("d-bir", serit(X0, 90, 28, 50, TUR), "iz-gizli") + grup("c-on", boluk(90, 50, 10), "iz-gizli")
     + grup("e-uc", uclar(164), "iz-gizli") + yazi("e-200", px(100), 78, "200 L", ACIK, 20, "iz-gizli") + grup("e-20", yazi(None, px(5), 78, "20 L", TUR, 17) + yazi(None, px(12), 164, "%10", TUR, 15), "iz-gizli")
     + grup("e-60", kose(px(0), px(30), 184, TUR) + yazi(None, px(15), 212, "%30", TUR, 20) + yazi(None, px(60), 214, "3 · 20 = 60 L", SARI, 25), "iz-gizli")
     + orn(serit(X0, 90, 280, 50, BOS, 10), serit(X0, 90, 28, 50, TUR), yazi(None, px(100), 78, "400 TL", ACIK, 20), uclar(164), yazi(None, px(5), 78, "?", TUR, 24)),
     ads, {1: (268, 68), 2: (180, 62), 3: (98, 68), 4: (124, 62)}, [0, 3, 4],
     {"soru": "Turuncu parça kaç liradır?", "secenekler": ["40 lira", "10 lira"], "dogru": 0, "ipucu": "Su deposunda bir parçanın kaç litre olduğunu nasıl bulmuştuk?"})

# 2. bölüm: bütünü bulma (%75'i 9 soru)
ads = [ad("Nur sınavda soruların yüzde yetmiş beşini doğru yaptı. Bu, 9 soru.", ac=["e-9"], vurgu=["d-dolu", "e-9"]),
       ad("Sınavda kaç soru vardı? Yani bütünü arıyoruz.", ac=["e-soru"], vurgu=["e-soru"]),
       ad("Mavi kısım üç eş parça. 9 bölü 3, bir parça 3 soru. Bu, yüzde yirmi beş.", ac=["c-3", "e-3"], vurgu=["d-dolu"]),
       ad("Yüzde yüz, dört parça eder. 4 çarpı 3, 12 soru.", kapa=["e-soru"], ac=["d-son", "e-12"], vurgu=["d-son", "e-12"]),
       ad("Akılda kalsın: Kolay bir yüzdeye in, sonra yüzde yüze çık.", vurgu=["e-3", "e-12"]),
       ad("Şimdi sıra sende. Bir kitabın yüzde sekseni okundu. Bu, 120 sayfa.", kapa=["s-bos", "d-bos", "d-dolu", "d-son", "c-3", "e-9", "e-3", "e-12", "e-uc"], ac=["soruOrn"])]
B2 = bolum("Kaç soru vardı?", "Yüzde yetmiş beşi dolu şerit: 9 soru, bütün 12 soru",
     grup("s-bos", serit(X0, 90, 280, 50, BOS)) + grup("d-bos", f"<rect x='{px(75)}' y='90' width='70' height='50' fill='{BOS}' stroke='{KOYU}' stroke-width='1.6'/>") + grup("d-dolu", serit(X0, 90, 210, 50, MAV)) + grup("d-son", serit(px(75), 90, 70, 50, "#9fd0ff"), "iz-gizli")
     + grup("c-3", boluk(90, 50, 25, 75), "iz-gizli") + grup("e-uc", uclar(164) + yazi(None, px(75), 164, "%75", MAV, 17))
     + grup("e-9", kose(px(0), px(75), 72, MAV) + yazi(None, px(37.5), 60, "9 soru", MAV, 20), "iz-gizli") + yazi("e-soru", px(100), 80, "?", SARI, 30, "iz-gizli")
     + grup("e-3", "".join(yazi(None, px(12.5 + 25 * i), 122, "3", KOYU, 22) for i in range(3)) + yazi(None, px(25), 164, "%25", TUR, 17) + yazi(None, px(22), 206, "9 ÷ 3 = 3", TUR, 22), "iz-gizli")
     + grup("e-12", yazi(None, px(87.5), 122, "3", KOYU, 22) + yazi(None, px(75), 206, "4 · 3 = 12", SARI, 24), "iz-gizli")
     + orn(serit(X0, 90, 280, 50, BOS), serit(X0, 90, 224, 50, MAV, 4), uclar(164), yazi(None, px(80), 164, "%80", MAV, 17), yazi(None, px(40), 78, "120 sayfa", MAV, 20), yazi(None, px(100), 80, "?", SARI, 28)),
     ads, {0: (56, 36), 1: (358, 70), 2: (110, 236), 3: (250, 236)}, [0, 2, 3],
     {"soru": "%20'nin kaç sayfa olduğunu bulmak için ne yaparız?", "secenekler": ["120'yi 4 ile çarparız.", "120'yi 4'e böleriz."], "dogru": 1, "ipucu": "Kolay yüzde, mavi kısımdan küçük mü, büyük mü?"},
     {"sonra": 1, "soru": "Nur'un doğru yapamadığı sorular şeritte nerede? Dokun.", "hedef": "d-bos", "dokun": ["d-bos", "d-dolu"]})

# 3. bölüm: indirim (24 000 TL, %15)
ads = [ad("Bir bilgisayar yirmi dört bin lira. Mağaza yüzde on beş indirim yapıyor.", ac=["e-24"], vurgu=["d-kal", "d-ind"]),
       ad("Yüzde onu iki bin dört yüz. Yüzde beşi bunun yarısı, bin iki yüz lira.", ac=["c-ind", "e-hes"], vurgu=["d-ind"]),
       ad("Toplayalım: üç bin altı yüz lira. İndirim tutarı bu.", ac=["e-36"], vurgu=["e-36"]),
       ad("İndirim tutarını eski fiyattan çıkaralım. Kırmızı parça gitti.", sinif={"d-indg": "+b"}, vurgu=["d-ind"]),
       ad("Şeritte kalan kısmı öderiz: yirmi bin dört yüz lira.", ac=["e-20"], vurgu=["d-kal", "e-20"]),
       ad("Kısa yol: Yüzde yüzden on beş çıkınca yüzde seksen beş kalır. Doğrudan onu hesaplarız.", ac=["e-85"], vurgu=["e-85"]),
       ad("Akılda kalsın: İndirimi bul, sonra eski fiyattan çıkar.", vurgu=["d-ind"]),
       ad("Şimdi sıra sende. 600 liralık montta yüzde yirmi beş indirim var.", kapa=["d-kal", "d-indg", "c-ind", "e-24", "e-hes", "e-36", "e-20", "e-85"], ac=["soruOrn"])]
B3 = bolum("Kırmızı parça gidiyor", "24 000 liralık şeritten yüzde on beşlik indirim parçasının ayrılması",
     grup("d-kal", serit(X0, 80, 238, 50, TUR)) + kayan("d-indg", grup("d-ind", serit(px(85), 80, 42, 50, KIR)) + grup("c-ind", f"<path d='M{px(95):.1f},80 v50' stroke='{KOYU}' stroke-width='2'/>", "iz-gizli"), b=(1, 0, 0, 1, 0, 76))
     + grup("e-24", kose(px(0), px(100), 60, ACIK) + yazi(None, px(50), 48, "24 000 TL", ACIK, 20), "iz-gizli") + grup("e-hes", yazi(None, X0, 196, "%10 → 2400", ACIK, 18, "", "start") + yazi(None, X0, 222, "%5 → 1200", ACIK, 18, "", "start"), "iz-gizli")
     + yazi("e-36", X0, 250, "%15 → 3600 TL", KIR, 20, "iz-gizli", "start") + yazi("e-20", px(42), 112, "20 400 TL", KOYU, 23, "iz-gizli") + yazi("e-85", px(42), 158, "ödenen: %85", SARI, 19, "iz-gizli")
     + orn(serit(X0, 90, 210, 50, TUR), serit(px(75), 90, 70, 50, KIR), kose(px(0), px(100), 70, ACIK), yazi(None, px(50), 58, "600 TL", ACIK, 20), yazi(None, px(87.5), 166, "150 TL", KIR, 20), yazi(None, px(87.5), 188, "indirim", KIR, 16)),
     ads, {1: (200, 200), 2: (222, 240), 3: (256, 180), 4: (200, 190)}, [1, 2, 3, 4],
     {"soru": "Kasada kaç lira öderiz?", "secenekler": ["150 lira", "450 lira"], "dogru": 1, "ipucu": "Kırmızı parça gidince şeritte ne kaldığını hatırla."},
     {"sonra": 3, "soru": "Cebimizden çıkacak para hangi parça? Dokun.", "hedef": "d-kal", "dokun": ["d-kal", "d-ind"]})

# 4. bölüm: yüzde kaçı (80 ton suyun 28 tonu)
ads = [ad("Bir tesise 80 ton kirli su geldi. 28 tonu arıtıldı.", ac=["e-80", "e-28"], sinif={"d-su": "+b"}, vurgu=["d-su"]),
       ad("Parçayı da bütünü de biliyoruz. Bu kez yüzdeyi arıyoruz.", ac=["e-yuz"], vurgu=["e-yuz"]),
       ad("Parçayı bütüne bölelim. 28 bölü 80, sıfır virgül otuz beş.", ac=["e-bol"], vurgu=["e-bol"]),
       ad("100 ile çarpalım: 35. Suyun yüzde otuz beşi arıtılmış.", kapa=["e-yuz"], ac=["e-carp", "e-35"], vurgu=["e-35"]),
       ad("Akılda kalsın: Parçayı bütüne böl, 100 ile çarp.", vurgu=["e-bol", "e-carp"]),
       ad("Şimdi sıra sende. 40 koltuklu otobüste 10 yolcu var. Koltukların yüzde kaçı dolu?", kapa=["s-bos", "d-su", "e-80", "e-28", "e-uc", "e-bol", "e-carp", "e-35"], ac=["soruOrn"])]
B4 = bolum("Yüzde kaçı temizlendi?", "80 tonluk şeridin 28 tonluk kısmı dolu",
     grup("s-bos", serit(X0, 90, 280, 50, "#8a7a5a")) + uzar("d-su", serit(X0, 90, 98, 50, MAV), X0) + grup("e-uc", uclar(164)) + yazi("e-80", px(100), 78, "80 ton", ACIK, 19, "iz-gizli") + yazi("e-28", px(17.5), 78, "28 ton", MAV, 19, "iz-gizli")
     + yazi("e-yuz", px(35), 166, "%?", SARI, 24, "iz-gizli") + yazi("e-35", px(35), 166, "%35", SARI, 24, "iz-gizli") + yazi("e-bol", 180, 210, "28 ÷ 80 = 0,35", ACIK, 24, "iz-gizli") + yazi("e-carp", 180, 246, "0,35 · 100 = 35", SARI, 24, "iz-gizli")
     + orn("".join(f"<rect x='{X0 + (i % 10) * 28}' y='{70 + (i // 10) * 32}' width='22' height='24' rx='6' fill='{MAV if i < 10 else BOS}' stroke='{KOYU}' stroke-width='1.5'/>" for i in range(40)), yazi(None, 180, 230, "40 koltuk, 10 yolcu", ACIK, 20)),
     ads, {1: (170, 184), 2: (60, 214), 3: (60, 250)}, [0, 2, 3],
     {"soru": "Hangi işlemle başlarız?", "secenekler": ["10 ÷ 40", "40 ÷ 10"], "dogru": 0, "ipucu": "Otobüste parça hangisi, bütün hangisi?"})

# 5. bölüm: zam (ölçek 2,4)
Z = 2.4; zx = lambda y: X0 + y * Z
ads = [ad("Aynı bilgisayara bu kez yüzde on beş zam geldi.", ac=["e-24"], vurgu=["d-esk"]),
       ad("Zam tutarı da aynı hesapla bulunur: üç bin altı yüz lira.", ac=["d-zamg", "e-36"], vurgu=["d-zam"]),
       ad("Bu kez çıkarmıyoruz, ekliyoruz. Kırmızı parça şeride eklendi, şerit uzadı.", sinif={"d-zamg": "+b"}, kapa=["e-36"], vurgu=["d-zam"]),
       ad("Yeni fiyat yirmi yedi bin altı yüz lira.", ac=["e-27"], vurgu=["e-27"]),
       ad("Akılda kalsın: İndirimde şerit kısalır, zamda şerit uzar.", vurgu=["d-esk", "d-zam"]),
       ad("Şimdi sıra sende. Bir bilete yüzde yirmi zam geldi.", kapa=["d-esk", "d-zamg", "e-24", "e-27"], ac=["soruOrn"])]
B5 = bolum("Şerit uzuyor", "24 000 liralık şeride yüzde on beşlik zam parçasının eklenmesi",
     grup("d-esk", serit(X0, 90, 240, 50, TUR)) + kayan("d-zamg", grup("d-zam", serit(zx(100), 90, 36, 50, KIR)), (1, 0, 0, 1, 0, 78), cls="iz-gizli")
     + grup("e-24", kose(zx(0), zx(100), 70, ACIK) + yazi(None, zx(50), 58, "24 000 TL = %100", ACIK, 19), "iz-gizli") + yazi("e-36", zx(96), 200, "%15 → 3600 TL", KIR, 20, "iz-gizli", "end")
     + grup("e-27", kose(zx(0), zx(115), 160, SARI) + yazi(None, zx(57.5), 190, "27 600 TL", SARI, 24) + yazi(None, zx(57.5), 218, "eski fiyatın %115'i", ACIK, 18), "iz-gizli")
     + orn(serit(X0, 90, 240, 50, TUR), serit(zx(100), 90, 48, 50, KIR), yazi(None, zx(50), 122, "eski fiyat: %100", KOYU, 20), yazi(None, zx(110), 122, "%20", KOYU, 18), kose(zx(0), zx(120), 160, SARI), yazi(None, zx(60), 192, "yeni fiyat: %?", SARI, 22)),
     ads, {1: (342, 192), 3: (62, 200)}, [1, 2, 3],
     {"soru": "Yeni fiyat, eski fiyatın yüzde kaçıdır?", "secenekler": ["%20'si", "%120'si"], "dogru": 1, "ipucu": "Zamda şeridin boyuna ne olduğunu hatırla."})
IZLE = {"baslik": "Pisi yüzde şeridinde",
        "hap": [{"i": 2, "c": "Bütünü bulmak için kolay bir yüzdeye in, sonra {%100'e|%10'a} çık."}, {"i": 5, "c": "Zamda bulduğun tutarı eski fiyata {ekle|böl}."}],
        "bolumler": [B1, B2, B3, B4, B5],
        "kartlar": {"Bütün, %100": {"bolum": 0, "kadar": 2, "vurgu": ["s-bos", "e-200"], "klip": [0, 2]},
                    "Parçayı Bulma": {"bolum": 0, "kadar": 5, "vurgu": ["d-uc"], "klip": [1, 6]},
                    "Bütünü Bulma": {"bolum": 1, "kadar": 4, "vurgu": ["e-12"], "klip": [0, 5]},
                    "Yüzde Kaçı?": {"bolum": 3, "kadar": 4, "vurgu": ["e-35"], "klip": [0, 5]},
                    "İndirimli Fiyat": {"bolum": 2, "kadar": 5, "vurgu": ["d-kal"], "klip": [0, 5]},
                    "Kalan Yüzdeden Git": {"bolum": 2, "kadar": 6, "vurgu": ["e-85"], "klip": [3, 6]},
                    "Zam": {"bolum": 4, "kadar": 4, "vurgu": ["d-zam"], "klip": [0, 5]}}}
