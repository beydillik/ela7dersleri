# Matematik 2. dönem u9k5 — Alan Problemleri · İzle verisi (kitap s. 195, 199–206; 1 Ocak 2027)
# Kitaptan: altıgeni iki yamuğa ayırma (s. 195, 199), 8 m ve 6 m yarıçaplı bahçe yolu 84 m² (s. 200), mısır kutusu AB = 10, CD = 8, EF = 18 cm (s. 201), köşeye bağlı koyun (s. 203), uzunluklar 2 katına çıkınca alan (s. 201).
# Kitap dışı: altıgenin ölçüleri, 6 m ip ve bahçenin ortasındaki büyük kulübe (kitaptaki kulübe duvara bitişiktir), 3 cm'lik kare; bölüm soruları. π = 3.
# "Kaç Tane Gerekir?" kavramının animasyonu yok (karesiz): kendi çizimiyle kalır.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_gez.py")).items() if not k.startswith("__")})

# 1. bölüm: altıgen = iki yamuk (1 br = 24)
g = 24; x0, y0 = 40, 48
ust = [(x0 + 2 * g, y0), (x0 + 6 * g, y0), (x0 + 8 * g, y0 + 3 * g), (x0, y0 + 3 * g)]; alt_ = [(x0, y0 + 3 * g), (x0 + 8 * g, y0 + 3 * g), (x0 + 6 * g, y0 + 6 * g), (x0 + 2 * g, y0 + 6 * g)]
ev = f"<polygon points='110,216 110,128 190,62 270,128 270,216' fill='{MAV}' stroke='{KOYU}' stroke-width='2.4'/>"
kes_ = lambda id_, p, q: grup(id_, alan(p, q, 24) + cizgi(p, q, KOYU, 5, True), "", True)
ads = [ad("Bu altıgenin alanını bulmak istiyoruz. Ama altıgen için bir kural bilmiyoruz.", vurgu=["d-ust", "d-alt"]),
       ad("Ortasından bir çizgi çizelim.", ac=["c-orta"], vurgu=["c-orta"]),
       ad("Çizgiden ayırdık. İki yamuk çıktı! Yamuğun kuralını biliyoruz.", kapa=["c-orta"], sinif={"d-ust": "+b", "d-alt": "+b"}, vurgu=["d-ust", "d-alt"]),
       ad("Üstteki yamuk: 4 artı 8, 12. Yarısı 6. Yükseklik 3. 6 çarpı 3, 18.", ac=["e-olc", "e-18"], vurgu=["d-ust"]),
       ad("Alttaki de aynı, 18. Toplarsak altıgenin alanı 36 birimkare.", ac=["e-18b", "e-36"], vurgu=["d-alt", "e-36"]),
       ad("Akılda kalsın: Böl, parçaları bul, topla.", vurgu=["d-ust", "d-alt"]),
       ad("Şimdi sıra sende. Bu ev biçimini de bildiğimiz şekillere ayıralım.", kapa=["t-izg", "d-ust", "d-alt", "e-olc", "e-18", "e-18b", "e-36"], ac=["soruOrn"])]
B1 = bolum("Altıgeni bölelim", "Kareli zeminde altıgen, ortadan iki yamuğa ayrılıyor",
     grup("t-izg", izgara(x0 - g, y0 - g, 10, 9, g)) + kayan("d-ust", pol(ust, MAV), b=(1, 0, 0, 1, 0, -12)) + kayan("d-alt", pol(alt_, TUR), b=(1, 0, 0, 1, 0, 18))
     + grup("c-orta", cizgi((x0 - 8, y0 + 3 * g), (x0 + 8 * g + 8, y0 + 3 * g), KIR, 5), "iz-gizli")
     + grup("e-olc", yazi(None, x0 + 4 * g, 54, "4", KOYU, 18) + yazi(None, x0 + 4 * g, y0 + 3 * g - 18, "8", KOYU, 18) + cizgi((x0 + 2 * g + 6, y0 - 12), (x0 + 2 * g + 6, y0 + 3 * g - 12), KOYU, 2.4, True) + yazi(None, x0 + 2 * g + 18, y0 + 30, "3", KOYU, 18), "iz-gizli")
     + yazi("e-18", 318, 88, "18", MAV, 30, "iz-gizli") + yazi("e-18b", 318, 168, "+ 18", TUR, 30, "iz-gizli") + yazi("e-36", 318, 216, "= 36 br²", SARI, 26, "iz-gizli")
     + orn(ev, kes_("q-yat", (110, 128), (270, 128)), kes_("q-dik", (190, 62), (190, 216)), kes_("q-cap", (110, 216), (270, 128))),
     ads, {1: (262, 120), 3: (318, 48), 4: (318, 256)}, [0, 2, 4],
     {"soru": "Evi bir üçgen ve bir dikdörtgene hangi çizgi ayırır? Dokun.", "hedef": "q-yat", "ad": "çatının altından geçen yatay çizgi", "ipucu": "Çizginin iki yanında kalan parçaları gözünde canlandır."})

# 2. bölüm: bahçe yolu (1 m = 11)
m8, m6 = 88, 66
halka = f"<path fill-rule='evenodd' d='M28,118 a{m8},{m8} 0 1 0 {2 * m8},0 a{m8},{m8} 0 1 0 -{2 * m8},0 Z M50,118 a{m6},{m6} 0 1 0 {2 * m6},0 a{m6},{m6} 0 1 0 -{2 * m6},0 Z' fill='#f3e6c8' stroke='{KOYU}' stroke-width='2'/>"
cic = daire(116, 118, m6, "#3f9d63", 1, 2) + "".join(f"<circle cx='{116 + r * math.cos(t):.0f}' cy='{118 + r * math.sin(t):.0f}' r='6' fill='{c}'/>" for r, t, c in ((20, .4, KIR), (22, 2.6, SARI), (44, 1.5, KIR), (46, 3.6, "#ffffff"), (44, 5.4, SARI), (26, 4.6, "#ffffff"), (50, .2, "#ffffff"), (50, 2.5, KIR)))
ads = [ad("Yuvarlak bir bahçe. Ortası çiçeklik, çevresi yürüyüş yolu.", vurgu=["d-yol", "d-cic"]),
       ad("Bahçenin yarıçapı 8 metre. Çiçekliğin yarıçapı 6 metre.", ac=["e-r"], vurgu=["e-r"]),
       ad("Bütün bahçe: 3 çarpı 8 çarpı 8, 192 metrekare.", ac=["e-192"], vurgu=["e-192"]),
       ad("Çiçeklik: 3 çarpı 6 çarpı 6, 108 metrekare. Onu bütünden çıkaralım.", kapa=["e-r"], sinif={"d-cic": "+b"}, ac=["e-108"], vurgu=["d-cic", "e-108"]),
       ad("Geriye yalnız yol kaldı: 192 eksi 108, 84 metrekare.", ac=["e-84"], vurgu=["d-yol", "e-84"]),
       ad("Akılda kalsın: Ortası boşsa bütünden boşluğu çıkar.", vurgu=["d-yol"]),
       ad("Şimdi sıra sende. Bu da ortası boş bir resim çerçevesi.", kapa=["d-yol", "d-cic", "e-192", "e-108", "e-84"], ac=["soruOrn"])]
B2 = bolum("Çiçekliğin çevresi", "Yarıçapı 8 metre olan bahçenin içinde yarıçapı 6 metre olan çiçeklik",
     grup("d-yol", halka) + kayan("d-cic", cic, b=(.62, 0, 0, .62, 230, -2))
     + grup("e-r", cizgi((116, 118), (116 + m8, 118), KOYU, 4) + cizgi((116, 118), (116 - m6 * .7, 118 - m6 * .71), "#ffffff", 4) + yazi(None, 226, 124, "8 m", ACIK, 19, "", "start") + yazi(None, 100, 80, "6 m", "#ffffff", 17), "iz-gizli")
     + yazi("e-192", 116, 240, "3 · 8 · 8 = 192", ACIK, 19, "iz-gizli") + yazi("e-108", 302, 138, "3 · 6 · 6 = 108", "#8ce0aa", 19, "iz-gizli") + yazi("e-84", 176, 274, "192 − 108 = 84 m²", SARI, 23, "iz-gizli")
     + orn(f"<path fill-rule='evenodd' d='M110,50 h150 v150 h-150 Z M140,80 h90 v90 h-90 Z' fill='{TUR}' stroke='{KOYU}' stroke-width='2'/>", kose(110, 260, 216, ACIK), yazi(None, 185, 242, "10 cm", ACIK, 19), yazi(None, 185, 130, "içi 6 cm", ACIK, 18)),
     ads, {2: (226, 234), 3: (302, 168), 4: (40, 266)}, [2, 3, 4],
     {"soru": "Kare çerçevenin alanı hangi işlemle bulunur?", "secenekler": ["100 + 36", "100 − 36"], "dogru": 1, "ipucu": "Resmin duracağı boş yer, çerçevenin alanına girer mi?"},
     {"sonra": 2, "soru": "Alanını aradığımız yürüyüş yolu nerede? Dokun.", "hedef": "d-yol", "dokun": ["d-yol", "d-cic"]})

# 3. bölüm: mısır kutusu (1 cm = 10)
cx, ty = 120, 90
yar = f"<path d='M{cx - 50},{ty} a50,50 0 0 1 100,0 Z' fill='{SARI}' stroke='{KOYU}' stroke-width='2.4'/>"
yam = pol([(cx - 50, ty), (cx + 50, ty), (cx + 40, ty + 130), (cx - 40, ty + 130)], KIR)
ads = [ad("Bu, bir mısır kutusunun önü. Üstü yarım daire, altı yamuk.", vurgu=["d-yar", "d-yam"]),
       ad("Yarım dairenin düz kenarı 10 santimetre. Bu düz kenar çaptır. Yarıçap yarısı, 5.", sinif={"d-yar": "+b"}, ac=["e-cap"], vurgu=["d-yar"]),
       ad("Önce bütün daire: 3 çarpı 5 çarpı 5, 75. Yarısını alalım: otuz yedi buçuk.", ac=["e-yd"], vurgu=["e-yd"]),
       ad("Kutunun bütün boyu 18. Bunun 5'i yarım dairenin. Yamuğun yüksekliği 13.", ac=["e-boy"], vurgu=["e-boy"]),
       ad("Yamuk 117 santimetrekare. Toplam yüz elli dört buçuk.", ac=["e-top"], vurgu=["d-yam", "e-top"]),
       ad("Akılda kalsın: Her parçanın ölçüsünü kendi üzerinde bul, sonra topla.", vurgu=["d-yar", "d-yam"]),
       ad("Şimdi sıra sende. Yarım daire biçiminde bir pencere var.", kapa=["d-yar", "d-yam", "e-cap", "e-yd", "e-boy", "e-top"], ac=["soruOrn"])]
B3 = bolum("Mısır kutusunun önü", "Üstte yarım daire, altta yamuk olan kutu",
     grup("d-yam", yam) + kayan("d-yar", yar, b=(1, 0, 0, 1, 0, -14)) + grup("e-cap", kose(cx - 50, cx + 50, 82, ACIK) + yazi(None, cx + 86, 90, "10 cm", ACIK, 17), "iz-gizli")
     + yazi("e-yd", 284, 58, "75 ÷ 2 = 37,5", SARI, 21, "iz-gizli") + grup("e-boy", f"<path d='M44,26 V76 M44,90 V220 M36,26 h16 M36,76 h16 M36,90 h16 M36,220 h16' stroke='{ACIK}' stroke-width='3'/>" + yazi(None, 24, 58, "5", ACIK, 19) + yazi(None, 22, 160, "13", ACIK, 19), "iz-gizli")
     + grup("e-top", yazi(None, 284, 130, "(10 + 8) ÷ 2 · 13", ACIK, 19) + yazi(None, 284, 156, "= 117", KIR, 21) + yazi(None, 286, 206, "37,5 + 117 = 154,5", SARI, 19), "iz-gizli")
     + orn(f"<path d='M90,180 a100,100 0 0 1 200,0 Z' fill='#9fd0ff' stroke='{ACIK}' stroke-width='5'/><path d='M190,80 V180' stroke='{ACIK}' stroke-width='5'/>", kose(90, 290, 202, SARI), yazi(None, 190, 230, "20 cm", SARI, 22)),
     ads, {1: (262, 124), 2: (284, 84), 3: (74, 246), 4: (286, 236)}, [0, 1, 4],
     {"soru": "Pencerenin yarıçapı kaç santimetre?", "secenekler": ["20 cm", "10 cm"], "dogru": 1, "ipucu": "Düz kenarın adı neydi?"},
     {"sonra": 2, "soru": "Yamuk olan parça hangisi? Dokun.", "hedef": "d-yam", "dokun": ["d-yar", "d-yam"]})

# 4. bölüm: köşeye bağlı koyun (1 m = 15; ip 6 m = 90)
ox, oy, r = 130, 128, 90
koy = "<g id='koyun' transform='translate(%d %d)'><ellipse cx='0' cy='0' rx='15' ry='11' fill='#ffffff' stroke='#8a8fa5' stroke-width='1.5'/><circle cx='-13' cy='-5' r='6.5' fill='#3a3f55'/><circle cx='-15' cy='-6' r='1.4' fill='#fff'/><path d='M-6,10 v7 M6,10 v7' stroke='#3a3f55' stroke-width='3'/></g>" % (ox + r, oy)
cey = lambda a1, a2: sek(ox, oy, r, a1, a2, "#57b36a", 1, "#57b36a", .85)
yol_ = lambda id_, a1, a2: f"<path id='{id_}' d='M{nok(ox, oy, r, a1)[0]:.1f},{nok(ox, oy, r, a1)[1]:.1f} A{r},{r} 0 0 0 {nok(ox, oy, r, a2)[0]:.1f},{nok(ox, oy, r, a2)[1]:.1f}' fill='none' stroke='none'/>"
ip = lambda id_, a, cls="iz-gizli": grup(id_, cizgi((ox, oy), nok(ox, oy, r, a), "#ffd98a", 3.5), cls)
def git(s, p, **k): a = ad(s, **k); a["yol"] = {"n": "koyun", "p": [p]}; return a
ads = [ad("Bir koyun, kulübenin dış köşesine 6 metrelik iple bağlı.", vurgu=["i-0", "t-kul"]),
       git("İp gergin. Koyun dönünce bir yay çizdi. Demek ki ipin boyu, dairenin yarıçapı.", "y-1", kapa=["i-0"], ac=["d-1", "i-1"], vurgu=["i-1"]),
       git("Bir çeyrek daha döndü.", "y-2", kapa=["i-1"], ac=["d-2", "i-2"], vurgu=["d-2"]),
       git("Bir çeyrek daha döndü ve kulübenin duvarına geldi. İçeri giremez.", "y-3", kapa=["i-2"], ac=["d-3", "i-3"], vurgu=["t-kul"]),
       ad("Üç çeyrek döndü: 270 derece. Bu, dairenin dörtte üçü.", ac=["e-270"], vurgu=["d-1", "d-2", "d-3"]),
       ad("Bütün daire 3 çarpı 6 çarpı 6, 108. Dörtte üçü 81 metrekare.", ac=["e-81"], vurgu=["e-81"]),
       ad("Akılda kalsın: İpin boyu yarıçaptır. Köşe, dönüşü keser.", vurgu=["i-3", "t-kul"]),
       ad("Şimdi sıra sende. Koyun bu kez boş bir çayırda, tek başına duran bir kazığa bağlı.", kapa=["t-kul", "koyun", "d-1", "d-2", "d-3", "i-3", "e-270", "e-81"], ac=["soruOrn"])]
B4 = bolum("Koyun nereye kadar gider?", "Kulübenin köşesine 6 metre iple bağlı koyun ve otlayabildiği alan",
     grup("d-1", cey(0, 90), "iz-gizli") + grup("d-2", cey(270, 360), "iz-gizli") + grup("d-3", cey(180, 270), "iz-gizli")
     + grup("t-kul", f"<rect x='{ox}' y='{oy}' width='120' height='112' fill='#b5651d' stroke='{KOYU}' stroke-width='3'/><path d='M{ox},{oy} l120,112 M{ox + 120},{oy} l-120,112' stroke='#8a4a12' stroke-width='3'/>" + yazi(None, ox + 60, oy + 62, "kulübe", "#ffffff", 18))
     + ip("i-0", 90, "") + ip("i-1", 0) + ip("i-2", 270) + ip("i-3", 180) + yol_("y-1", 90, 0) + yol_("y-2", 0, -90) + yol_("y-3", -90, -180) + koy
     + yazi("e-270", 318, 60, "270°", SARI, 28, "iz-gizli") + grup("e-81", yazi(None, 318, 96, "108 · 3/4", ACIK, 19) + yazi(None, 318, 124, "= 81 m²", SARI, 22), "iz-gizli")
     + orn(f"<rect x='40' y='30' width='300' height='210' rx='14' fill='#2f6b45'/><circle cx='190' cy='135' r='7' fill='#b5651d' stroke='{KOYU}' stroke-width='2'/>", cizgi((190, 135), (256, 135), "#ffd98a", 3.5), koy.replace("id='koyun' ", "").replace(f"{ox + r} {oy}", "262 135"), yazi(None, 190, 168, "kazık", "#ffffff", 16)),
     ads, {}, [1, 3, 4, 5],
     {"soru": "Koyunun otlayabildiği yer nasıl bir şekil olur?", "secenekler": ["Tam daire", "Yarım daire"], "dogru": 0, "ipucu": "Bu çayırda koyunun dönüşünü kesen bir duvar var mı?"})

# 5. bölüm: uzunluklar 2 katına (1 cm = 27)
b_ = 81; sx, sy = 60, 44
kr = lambda id_, i, j, c, cls="iz-gizli": grup(id_, f"<rect x='{sx + i * b_}' y='{sy + j * b_}' width='{b_}' height='{b_}' fill='{c}' stroke='{KOYU}' stroke-width='2.5'/>" + yazi(None, sx + (i + .5) * b_, sy + (j + .5) * b_ + 9, "9", KOYU, 26), cls)
ads = [ad("Bu karenin kenarı 3 santimetre. Alanı 3 çarpı 3, 9 santimetrekare.", ac=["e-3"], vurgu=["k-1"]),
       ad("Önce enini 2 katına çıkaralım. Yanına bir kare daha sığdı.", ac=["k-2"], kapa=["e-3"], vurgu=["k-2"]),
       ad("Şimdi boyunu da 2 katına çıkaralım. Alta iki kare daha geldi.", ac=["k-3", "k-4"], vurgu=["k-3", "k-4"]),
       ad("Artık içinde dört kare var. 4 çarpı 9, 36 santimetrekare.", ac=["e-36", "e-6"], vurgu=["e-36"]),
       ad("Akılda kalsın: Hem en hem boy büyür. Alan, uzunluktan daha hızlı artar.", vurgu=["k-1", "k-2", "k-3", "k-4"]),
       ad("Şimdi sıra sende. Bu kez her kenarı 3 katına çıkaralım.", kapa=["k-1", "k-2", "k-3", "k-4", "e-36", "e-6"], ac=["soruOrn"])]
B5 = bolum("Her kenar iki katına çıkınca", "Kenarı 3 santimetre olan kare ve kenarı 6 santimetre olan kare",
     kr("k-1", 0, 0, MAV, "") + kr("k-2", 1, 0, TUR) + kr("k-3", 0, 1, TUR) + kr("k-4", 1, 1, TUR) + grup("e-3", yazi(None, sx + b_ / 2, 34, "3 cm", ACIK, 18) + yazi(None, 176, 92, "3 cm", ACIK, 18), "iz-gizli")
     + grup("e-6", kose(sx, sx + 2 * b_, 222, ACIK) + yazi(None, sx + b_, 248, "6 cm", ACIK, 19), "iz-gizli") + grup("e-36", yazi(None, 304, 112, "4 · 9", ACIK, 26) + yazi(None, 304, 150, "= 36 cm²", SARI, 26), "iz-gizli")
     + orn(f"<rect x='40' y='112' width='44' height='44' fill='{MAV}' stroke='{KOYU}' stroke-width='2'/>", yayok(96, 134, 158, 134, 0, -18, SARI), yazi(None, 127, 104, "3 kat", SARI, 18), f"<rect x='176' y='68' width='132' height='132' fill='#26315a' stroke='{TUR}' stroke-width='4' stroke-dasharray='8 6'/>", yazi(None, 242, 144, "?", TUR, 36)),
     ads, {1: (262, 84), 2: (262, 166), 3: (304, 182)}, [0, 1, 2, 3],
     {"soru": "Büyük karenin içine kaç tane küçük kare sığar?", "secenekler": ["3", "9"], "dogru": 1, "ipucu": "Önce yan yana kaç tane, sonra alt alta kaç sıra sığar?"},
     {"sonra": 1, "soru": "Başta elimizde olan kare hangisi? Dokun.", "hedef": "k-1", "dokun": ["k-1", "k-2"]})
IZLE = {"baslik": "Pisi şekilleri parçalıyor", "karesiz": ["Kaç Tane Gerekir?"],
        "hap": [{"i": 0, "c": "Karışık şekli {bildiğin|bilmediğin} şekillere ayır."}, {"i": 4, "c": "Alanları bölmeden önce birimleri {aynı|farklı} yap."}],
        "bolumler": [B1, B2, B3, B4, B5],
        "kartlar": {"Parçala": {"bolum": 0, "kadar": 3, "vurgu": ["d-ust", "d-alt"], "klip": [0, 5]},
                    "Büyükten Küçüğü Çıkar": {"bolum": 1, "kadar": 5, "vurgu": ["d-yol"], "klip": [0, 5]},
                    "Yarım ve Çeyrek Daire": {"bolum": 2, "kadar": 3, "vurgu": ["d-yar"], "klip": [1, 3]},
                    "Şekilleri Birleştir": {"bolum": 2, "kadar": 5, "vurgu": ["d-yar", "d-yam"], "klip": [0, 5]},
                    "Köşeye Bağlı İp": {"bolum": 3, "kadar": 5, "vurgu": ["d-1", "d-2", "d-3"], "klip": [0, 6]},
                    "Uzunluklar 2 Katına Çıkarsa": {"bolum": 4, "kadar": 4, "vurgu": ["e-36"], "klip": [0, 4]}}}
