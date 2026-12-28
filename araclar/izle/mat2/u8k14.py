# Matematik 2. dönem u8k14 — Algoritma: Sözde Kod ve Akış Şeması · İzle verisi (kitap s. 158–166)
# Kitaptan: şemadaki şekiller (s. 158–160), taksi ücreti 80 TL ve 15(x − 1) (s. 160), baba 38 / çocukların toplamı 24 döngüsü (s. 158), iki otobüs 6 ve 42 (s. 161, 162).
# Kitap dışı: şekillerin adları tek tek söylenir (kitap yalnız çizer), 1. bölümdeki "x · 3" örneği ve bölüm soruları.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_akis.py")).items() if not k.startswith("__")})
etk = lambda id_, y, t, r=ACIK: yazi(id_, 262, y + 6, t, r, 19, "iz-gizli")
soru = lambda t, s=30: "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, t, ACIK, s) + "</g>"

# 1. bölüm: şekillerin dili
XA = 106
S1 = svg("Beş adımlı akış şeması: başla, x gir, x çarpı 3, yazdır, bitir", grup("t-ok", "".join(oklu((XA, y), (XA, y + 20)) for y in (45, 99, 153, 207)))
         + tikla("s-bas", XA - 65, 8, 130, 38, oval(XA, 27, "Başla")) + tikla("s-gir", XA - 70, 63, 140, 36, paralel(XA, 81, "x gir", 136)) + tikla("s-is", XA - 70, 117, 140, 36, islem(XA, 135, "x · 3", 130)) + tikla("s-yaz", XA - 65, 171, 130, 36, belge(XA, 189, "Yazdır", 124)) + tikla("s-bit", XA - 65, 224, 130, 38, oval(XA, 243, "Bitir"))
         + etk("e-1", 27, "oval: başla, bitir", YES) + etk("e-2", 81, "veri gir", MAV) + etk("e-3", 135, "işlem yap", TUR) + etk("e-4", 189, "sonucu yazdır", "#f3e6c8")
         + grup("n-5", yazi(None, 206, 88, "5", SARI, 24), "iz-gizli") + grup("n-15", yazi(None, 210, 142, "15", SARI, 24), "iz-gizli") + "<g id='soruOrn' class='iz-gizli'>" + oval(200, 130, "?", 130, 50, 26) + "</g>" + pisi(*PB))
B1 = {"baslik": "Şekillerin dili", "sahne": S1, "adimlar": [
    ad("Bir işi bitiren sıralı adımlara algoritma denir. Bunu oklu şekillerle çizersek akış şeması olur.", vurgu=["t-ok"]),
    ad("Oval şekil başla ya da bitir der. Yana yatık şekil veri girer.", ac=["e-1", "e-2"], vurgu=["s-bas", "s-gir", "s-bit"]),
    ad("Dikdörtgende işlem yapılır. Altı dalgalı şekil sonucu yazdırır.", ac=["e-3", "e-4"], vurgu=["s-is", "s-yaz"]),
    ad("Okları izleyelim. x yerine 5 girelim. İşlemden sonra 15 olur, yazdırılır, biter.", kapa=["e-1", "e-2", "e-3", "e-4"], ac=["n-5", "n-15"], vurgu=["n-5", "n-15"]),
    ad("Akılda kalsın: Algoritmanın adımları sırayla ve açık olmalıdır.", vurgu=["t-ok"]),
    ad("Şimdi sıra sende.", kapa=["t-ok", "s-bas", "s-gir", "s-is", "s-yaz", "s-bit", "n-5", "n-15"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 2, "soru": "x hangi şekilde veriliyor? Dokun.", "hedef": "s-gir", "dokun": ["s-bas", "s-gir", "s-is", "s-yaz"]},
  "sor": {"soru": "Bu şekle hangisi yazılır?", "secenekler": ["Sayıyı 2 ile çarp.", "Başla."], "dogru": 1, "ipucu": "Şemanın en üstünde ve en altında hangi şekil vardı?"}}

# 2. bölüm: karar, taksi
S2 = svg("Taksi ücreti akış şeması: x, 1 sayısından küçük mü", grup("s-x", oklu((110, 45), (110, 62)) + paralel(110, 27, "yol: x km", 140)) + tikla("s-sor", 40, 60, 140, 78, baklava(110, 99, "x &lt; 1 mi?", 142, 74))
         + tikla("o-evet", 184, 66, 66, 48, oklu((181, 99), (244, 99)) + yazi(None, 210, 86, "Evet", YES, 18)) + grup("s-80", islem(300, 99, "80 TL", 108))
         + tikla("o-hayir", 62, 138, 96, 38, oklu((110, 136), (110, 172)) + yazi(None, 80, 160, "Hayır", KIR, 18)) + grup("s-15", islem(130, 192, "80 + 15 · (x − 1)", 184, 38, 19))
         + yazi("e-1", 300, 146, "x = 0,5", ACIK, 21, "iz-gizli") + grup("e-2", yazi(None, 176, 238, "x = 5: 80 + 15 · 4", ACIK, 22) + yazi(None, 176, 268, "= 140 TL", SARI, 25), "iz-gizli") + soru("x = 0,8 km", 40) + pisi(*PB))
B2 = {"baslik": "Yol ikiye ayrılıyor", "sahne": S2, "adimlar": [
    ad("Bu şema taksi ücretini buluyor. Açılış 80 lira. İlk kilometreden sonra her kilometre 15 lira.", vurgu=["s-x"]),
    ad("Köşeli baklava şekli bir soru sorar. Cevap evetse bir yola, hayırsa öteki yola gideriz.", vurgu=["s-sor", "o-evet", "o-hayir"]),
    ad("Yarım kilometre gidersek cevap evet. Ücret yalnız 80 lira.", ac=["e-1"], vurgu=["o-evet", "s-80"]),
    ad("5 kilometre gidersek cevap hayır. İlk kilometreyi çıkar, 4 kaldı: 140 lira.", ac=["e-2"], vurgu=["s-15", "e-2"]),
    ad("Akılda kalsın: Baklava şeklinde soru vardır, yol evet ve hayır diye ayrılır.", vurgu=["s-sor"]),
    ad("Şimdi sıra sende. Taksiyle 0,8 kilometre gittin.", kapa=["s-x", "s-sor", "o-evet", "s-80", "o-hayir", "s-15", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 2, "soru": "3 kilometre gidersek hangi yola sapılır? Dokun.", "hedef": "o-hayir", "dokun": ["o-evet", "o-hayir"]},
  "sor": {"soru": "Kaç lira ödersin?", "secenekler": ["80 lira", "95 lira"], "dogru": 0, "ipucu": "Önce baklavadaki soruyu cevapla: Yol 1 kilometreden kısa mı?"}}

# 3. bölüm: döngü, baba ve çocuklar
def satir(id_, a, b, c, renk=ACIK, cls="iz-gizli"): return grup(id_, "".join(yazi(None, x, 78, str(t), renk, 27) for x, t in ((232, a), (292, b), (346, c))), cls)
S3 = svg("Babanın yaşı, çocukların yaşları toplamı ve yıl sayan döngü", grup("t-bas", yazi(None, 232, 40, "baba", MAV, 16) + yazi(None, 292, 40, "çocuklar", TUR, 16) + yazi(None, 346, 40, "yıl", YES, 16) + f"<path d='M202,50 H368' stroke='{SOLUK}' stroke-width='2'/>")
         + tikla("s-ilk", 26, 10, 144, 40, paralel(98, 30, "38, 24, yıl 0", 146, 36, 15)) + tikla("s-art", 26, 72, 144, 60, islem(98, 91, "baba + 1", 144, 26, 15) + islem(98, 116, "çocuklar + 2, yıl + 1", 144, 26, 13)) + tikla("s-esit", 26, 148, 144, 70, baklava(98, 184, "eşit mi?", 138, 66)) + tikla("s-yaz", 40, 240, 116, 36, belge(98, 258, "Yılı yazdır", 116, 34, 15))
         + grup("t-ok", oklu((98, 48), (98, 76)) + oklu((98, 129), (98, 150)) + oklu((98, 217), (98, 240)) + yazi(None, 124, 233, "Evet", YES, 15)) + grup("o-don", oklu((29, 184), (12, 184), (12, 103), (25, 103), renk=KIR, w=4) + yazi(None, 42, 152, "Hayır", KIR, 15), "")
         + satir("r-0", 38, 24, 0, cls="") + satir("r-1", 39, 26, 1) + satir("r-2", 40, 28, 2) + satir("r-14", 52, 52, 14, SARI) + yazi("e-1", 286, 130, "14 yıl sonra eşit", SARI, 21, "iz-gizli") + yazi("e-2", 286, 170, "38 + x = 24 + 2x", ACIK, 21, "iz-gizli") + yazi("e-3", 286, 200, "x = 14", ACIK, 21, "iz-gizli") + soru("sayı = 7 → her turda + 3", 27) + pisi(*PB))
B3 = {"baslik": "Dönüp duran adımlar", "sahne": S3, "adimlar": [
    ad("Baba 38 yaşında. İki çocuğun yaşları toplamı 24. Kaç yıl sonra eşit olurlar?", vurgu=["s-ilk", "r-0"]),
    ad("Bir yıl geçsin. Baba 1 yaş büyür. İki çocuk var, toplam 2 artar.", kapa=["r-0"], ac=["r-1"], vurgu=["s-art", "r-1"]),
    ad("Eşit mi? Hayır. Ok bizi yukarı, artırma adımına götürür. Aynı adımları yeniden yaparız.", vurgu=["s-esit", "o-don"]),
    ad("Bu dönüşe döngü denir. İkinci yıl 40 ve 28. Hâlâ eşit değil, yine dön.", kapa=["r-1"], ac=["r-2"], vurgu=["o-don", "r-2"]),
    ad("Böyle döne döne 14 yıl geçti. İkisi de 52 oldu. Cevap evet, döngü bitti. Yazılan sayı 14.", kapa=["r-2"], ac=["r-14", "e-1"], vurgu=["r-14", "s-yaz"]),
    ad("Denklemle de aynı sonuç çıkar.", ac=["e-2", "e-3"], vurgu=["e-2"]),
    ad("Akılda kalsın: Döngü, koşul sağlanana kadar aynı adımları tekrarlar.", vurgu=["o-don"]),
    ad("Şimdi sıra sende. Sayı 7 ile başlıyor. Her turda 3 ekleniyor. Sayı 13 olunca duruyoruz.", kapa=["t-bas", "s-ilk", "s-art", "s-esit", "s-yaz", "t-ok", "o-don", "r-14", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 3, "soru": "Cevap hayır olunca hangi kutuya döneriz? Dokun.", "hedef": "s-art", "dokun": ["s-ilk", "s-art", "s-yaz"], "gizle": ["o-don"]},
  "sor": {"soru": "Kaç tur yapılır?", "secenekler": ["3 tur", "2 tur"], "dogru": 1, "ipucu": "Birinci turdan sonra sayı 10 olur. Koşul sağlandı mı?"}}

# 4. bölüm: değişkenin değeri, iki otobüs
def otobus(x, y, renk): return f"<rect x='{x}' y='{y}' width='132' height='64' rx='12' fill='{renk}' stroke='{KOYU}' stroke-width='2'/><rect x='{x + 12}' y='{y + 9}' width='108' height='34' rx='5' fill='{KOYU}'/><circle cx='{x + 32}' cy='{y + 66}' r='11' fill='#c9d2ea' stroke='{KOYU}' stroke-width='3'/><circle cx='{x + 100}' cy='{y + 66}' r='11' fill='#c9d2ea' stroke='{KOYU}' stroke-width='3'/>"
def dg(id_, a, b, cls="iz-gizli"): return grup(id_, yazi(None, 91, 72, str(a), MAV, 27) + yazi(None, 279, 72, str(b), TUR, 27), cls)
S4 = svg("İki otobüs: x ve y öğrenci sayıları", tikla("b-x", 25, 34, 132, 80, otobus(25, 38, MAV)) + tikla("b-y", 213, 34, 132, 80, otobus(213, 38, TUR)) + grup("t-ad", yazi(None, 91, 26, "x", MAV, 24) + yazi(None, 279, 26, "y", TUR, 24)) + dg("r-0", 6, 42, "") + dg("r-1", 12, 36) + dg("r-2", 24, 24)
         + grup("o-6", oklu((210, 84), (161, 84), renk=SARI, w=4) + yazi(None, 185, 72, "6", SARI, 24), "iz-gizli") + grup("o-12", oklu((210, 84), (161, 84), renk=SARI, w=4) + yazi(None, 185, 72, "12", SARI, 24), "iz-gizli")
         + yazi("e-0", 185, 154, "6 ve 42", ACIK, 24, "iz-gizli") + yazi("e-1", 185, 190, "1. tur: 12 ve 36", ACIK, 24, "iz-gizli") + yazi("e-2", 185, 226, "2. tur: 24 ve 24", SARI, 26, "iz-gizli") + soru("x = 5,  y = 15", 38) + pisi(*PB))
B4 = {"baslik": "Değeri değişen harfler", "sahne": S4, "adimlar": [
    ad("Mavi otobüste x, turuncu otobüste y öğrenci var. Başta x 6, y ise 42.", ac=["e-0"], vurgu=["b-x", "b-y"]),
    ad("Kural şu: Az olan otobüs, çok olandan kendi sayısı kadar öğrenci alır.", ac=["o-6"], vurgu=["o-6"]),
    ad("6 öğrenci geçti. x artık 12, y artık 36. Eski değerler silindi.", kapa=["r-0", "o-6"], ac=["r-1", "e-1"], vurgu=["b-x", "b-y", "e-1"]),
    ad("Eşit değil, bir tur daha. Bu kez 12 öğrenci geçer.", ac=["o-12"], vurgu=["o-12"]),
    ad("İkisi de 24 oldu. Eşitler, dururuz.", kapa=["r-1", "o-12"], ac=["r-2", "e-2"], vurgu=["e-2"]),
    ad("Akılda kalsın: Harfe yeni değer verilince eski değeri silinir.", vurgu=["b-x", "b-y"]),
    ad("Şimdi sıra sende. Aynı kuralı bir kez uygula.", kapa=["b-x", "b-y", "t-ad", "r-2", "e-0", "e-1", "e-2"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 2, "soru": "Şimdi hangi otobüsten öğrenci inecek? Dokun.", "hedef": "b-y", "dokun": ["b-x", "b-y"]},
  "sor": {"soru": "Bir turdan sonra x ve y kaç olur?", "secenekler": ["x = 10, y = 10", "x = 10, y = 15"], "dogru": 0, "ipucu": "Öğrenciler y'den x'e geçiyor. İki sayı da değişir mi?"}}
IZLE = {"baslik": "Pisi okları izliyor", "karesiz": ["Hatayı Bul", "Sözde Kod"],
        "hap": [{"i": 2, "c": "Baklava şeklinde {soru|sonuç} vardır, yol evet ve hayır diye ayrılır."}, {"i": 4, "c": "Harfe yeni değer verilince eski değeri {silinir|saklanır}."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Algoritma": {"bolum": 0, "kadar": 1, "vurgu": ["t-ok"], "klip": [0, 2]},
                    "Akış Şeması": {"bolum": 0, "kadar": 3, "vurgu": ["s-gir", "s-is"], "klip": [0, 4]},
                    "Karar": {"bolum": 1, "kadar": 2, "vurgu": ["s-sor"], "klip": [1, 5]},
                    "Döngü": {"bolum": 2, "kadar": 3, "vurgu": ["o-don"], "klip": [0, 5]},
                    "Değişkenin Yeni Değeri": {"bolum": 3, "kadar": 3, "vurgu": ["e-1"], "klip": [0, 4]}}}
