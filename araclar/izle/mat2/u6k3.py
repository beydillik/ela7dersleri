# Matematik 2. dönem u6k3 — Denk Oran · İzle verisi (kitap s. 47–50)
# Kitaptan: aynı tatta limonata (s. 47), 2 mavi 5 sarı kova boya (s. 48), yatay ve dikey çarpımsal ilişki, çift sayı doğrusu (s. 49), en sade oran ve satır toplama (s. 50).
# Sayılar yer yer değiştirildi (limonata 2 : 3, kumaş 3 m 240 TL). Kitap dışı: "ikisine de 1 eklersek tat bozulur" örneği (3 : 4, 2 : 3'ten ekşi).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_oran.py")).items() if not k.startswith("__")})

# 1. bölüm: aynı tat
def tarif(id_, y, l, b, cls=""):
    return tikla(id_, 24, y - 22, 322, 44, f"<rect x='24' y='{y - 22}' width='322' height='44' rx='10' fill='#26315a'/>" + dizi(limon, l, 44, y, 27) + dizi(bardak, b, 176, y, 25), cls)
SEC = "#3a4a86"
def secen(id_, x, l, b): return tikla(id_, x, 128, 108, 94, f"<rect x='{x}' y='128' width='108' height='94' rx='12' fill='{SEC}'/>" + limon(x + 18, 156, 9) + yazi(None, x + 36, 162, f"{l} limon", ACIK, 15, "", "start") + bardak(x + 18, 194, .8) + yazi(None, x + 33, 200, f"{b} bardak", ACIK, 15, "", "start"))
S1 = svg("Limonata tarifleri: limon ve su miktarları", grup("bas", yazi(None, 84, 30, "limon", SOLUK, 15) + yazi(None, 240, 30, "su", SOLUK, 15)) + tarif("t-1", 62, 2, 3) + tarif("t-2", 116, 4, 6, "iz-gizli")
         + yazi("e-denk", 186, 176, "2 : 3 = 4 : 6", SARI, 26, "iz-gizli") + tarif("t-3", 220, 3, 4, "iz-gizli") + yazi("y-x", 322, 229, "✗", KIR, 26, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "<rect x='92' y='30' width='216' height='62' rx='12' fill='#26315a'/>" + yazi(None, 200, 54, "tarif", SARI, 16) + limon(118, 74, 9) + yazi(None, 160, 80, "2 limon", ACIK, 16) + bardak(212, 74, .7) + yazi(None, 262, 80, "5 bardak", ACIK, 16)
         + secen("q-a", 18, 4, 7) + secen("q-b", 146, 5, 8) + secen("q-c", 274, 4, 10) + "</g>" + kay("y-p1", *PB, 372, 170, 388, 220) + kay("y-p2", 372, 170, *PB, 388, 220) + pisi(*PB))
B1 = {"baslik": "Aynı tatta limonata", "sahne": S1, "adimlar": [
    ad("Bir sürahi limonata için iki limon ve üç bardak su kullandık. Tadı çok güzel oldu.", vurgu=["t-1"]),
    ad("Daha çok yapalım: dört limon, altı bardak su. İki miktar da iki katına çıktı.", ac=["t-2"], vurgu=["t-2"]),
    ad("Tat değişmedi! İki bölü üç ile dört bölü altı, denk oranlardır.", ac=["e-denk"], vurgu=["e-denk"], yol=["y-p1"]),
    ad("Peki ilk tarifte ikisine de birer tane ekleseydik? Üç limon, dört bardak su. Bu daha ekşi olur.", ac=["t-3", "y-x"], vurgu=["t-3"]),
    ad("Akılda kalsın: Denk oran için çarp ya da böl. Aynı sayıyı eklemek oranı bozar.", vurgu=["e-denk"]),
    ad("Şimdi sıra sende. Yeni bir tarifimiz ve üç karışımımız var.", kapa=["bas", "t-1", "t-2", "t-3", "e-denk", "y-x"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 3, "soru": "Hangisinin tadı ötekilerden farklı? Dokun.", "hedef": "t-3", "dokun": ["t-1", "t-2", "t-3"], "gizle": ["y-x", "e-denk"]},
  "sor": {"soru": "Tarifle aynı tadı veren karışıma dokun.", "hedef": "q-c", "ad": "4 limon, 10 bardak su", "ipucu": "“Daha çok yapalım” diye başlayan cümleyi hatırla."}}

# 2. bölüm: tablo (yatay = sıra boyunca, dikey = yukarıdan aşağı; kitap s. 49)
TX, TY, TW, TH = 112, 96, 66, 48
def sut(id_, i, a, b, cls="", renk=ACIK): return grup(id_, hucre(TX + i * TW, TY, TW, TH, a, renk) + hucre(TX + i * TW, TY + TH, TW, TH, b, renk), cls)
bas2 = lambda a, b, r1, r2: hucre(20, TY, 92, TH, a, r1, "#303c6b", 17) + hucre(20, TY + TH, 92, TH, b, r2, "#303c6b", 17)
mx = lambda i: TX + i * TW + TW / 2
yo = lambda y, dy, ty: yayok(mx(0), y, mx(1) - 6, y, 0, dy, KIR) + yazi(None, mx(.5), ty, "× 3", KIR, 19)
S2 = svg("Boya tablosu: mavi ve sarı kovalar", grup("bas", bas2("mavi", "sarı", MAV, "#ffe066")) + sut("s-1", 0, "2", "5") + sut("s-2", 1, "6", "15", "iz-gizli") + sut("s-3", 2, "8", "20", "iz-gizli", SARI)
         + tikla("o-ust", mx(0) - 14, 42, 92, 50, yo(92, -34, 64), "iz-gizli") + tikla("o-alt", mx(0) - 14, 196, 92, 56, yo(196, 34, 238), "iz-gizli")
         + yazi("e-yat", 268, 74, "yatay ilişki", KIR, 18, "iz-gizli")
         + yazi("y-top", mx(1), 82, "2 + 6 = 8", SARI, 18, "iz-gizli") + yazi("y-top2", mx(1), 218, "5 + 15 = 20", SARI, 18, "iz-gizli")
         + tikla("o-dik", 314, 98, 82, 92, yayok(316, 116, 316, 174, 30, 0, "#c3a6ff") + yazi(None, 366, 152, "× 2,5", "#c3a6ff", 18), "iz-gizli") + yazi("e-dik", 336, 210, "dikey ilişki", "#c3a6ff", 18, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'><g transform='translate(70 0)'>" + bas2("limon", "su", "#ffe066", MAV) + hucre(TX, TY, TW, TH, "3") + hucre(TX, TY + TH, TW, TH, "4") + hucre(TX + TW, TY, TW, TH, "15") + hucre(TX + TW, TY + TH, TW, TH, "?", SARI) + "</g></g>" + pisi(*PB))
B2 = {"baslik": "Tabloda iki yol", "sahne": S2, "adimlar": [
    ad("Yeşil boya için iki kova mavi, beş kova sarı karıştırdık. Aynı renkten daha çok lazım.", vurgu=["s-1"]),
    ad("Yan yana bakalım. Mavi üç katına çıkarsa sarı da üç katına çıkar: altı ve on beş.", ac=["s-2", "o-ust", "o-alt"], vurgu=["o-ust", "o-alt"]),
    ad("Buna yatay ilişki diyoruz. İki sırayı da aynı sayıyla çarptık.", ac=["e-yat"], vurgu=["e-yat"]),
    ad("Denk iki oranı toplamak da olur. Mavileri kendi arasında, sarıları kendi arasında toplarız. Sekiz mavi, yirmi sarı yine aynı rengi verir.", kapa=["o-ust", "o-alt", "e-yat"], ac=["s-3", "y-top", "y-top2"], vurgu=["s-3"]),
    ad("Şimdi yukarıdan aşağı bakalım. Sarı her sütunda mavinin iki buçuk katı. Bu da dikey ilişki.", kapa=["y-top", "y-top2"], ac=["o-dik", "e-dik"], vurgu=["o-dik"]),
    ad("Akılda kalsın: Denk oranlarda dikey kat hiç değişmez.", vurgu=["e-dik"]),
    ad("Şimdi sıra sende. Bu kez limonata tablosunda bir sayı eksik.", kapa=["bas", "s-1", "s-2", "s-3", "o-dik", "e-dik"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 1, "soru": "Mavi ve sarının üç katı hangi sütunda?", "hedef": "s-2", "dokun": ["s-1", "s-2"]},
  "sor": {"soru": "Soru işaretinin yerine hangi sayı gelir?", "secenekler": ["16", "20"], "dogru": 1, "ipucu": "“Yan yana bakalım” diye başlayan cümleyi hatırla."}}
B2["sahne"] = B2["sahne"].replace("<g id='s-1'>", "<g id='s-1' data-tik='1'>").replace("<g id='s-2' class='iz-gizli'>", "<g id='s-2' class='iz-gizli' data-tik='1'>")

# 3. bölüm: çift sayı doğrusu (1 m = 52 birim)
X3, B3_, Y1, Y2 = 84, 52, 110, 180
xm = lambda m: X3 + m * B3_
def es_(id_, m, tl, cls="iz-gizli"): return grup(id_, cizik(xm(m), Y1) + cizik(xm(m), Y2) + f"<path d='M{xm(m)},{Y1 + 10} V{Y2 - 10}' stroke='{SOLUK}' stroke-width='2' stroke-dasharray='4 5'/>" + yazi(None, xm(m), Y1 - 14, str(m), MAV, 18), cls) + tikla(f"f-{m}", xm(m) - 24, Y2 + 10, 48, 28, yazi(None, xm(m), Y2 + 30, tl, TUR, 18), cls)
S3 = svg("Çift sayı doğrusu: kumaşın uzunluğu ve fiyatı", grup("dg", dogru(X3, 366, Y1) + dogru(X3, 366, Y2) + cizik(X3, Y1) + cizik(X3, Y2) + yazi(None, X3, Y1 - 14, "0", MAV, 18) + yazi(None, X3, Y2 + 30, "0", TUR, 18) + yazi(None, 40, Y1 + 6, "metre", MAV, 17) + yazi(None, 40, Y2 + 6, "TL", TUR, 17))
         + es_("n-3", 3, "240") + es_("n-1", 1, "80") + es_("n-5", 5, "400")
         + grup("o-bol", yayok(xm(3), 78, xm(1) + 6, 78, 0, -30, KIR) + yazi(None, xm(2), 50, "÷ 3", KIR, 19) + yayok(xm(3), 220, xm(1) + 6, 220, 0, 30, KIR) + yazi(None, xm(2), 258, "÷ 3", KIR, 19), "iz-gizli")
         + grup("o-carp", yayok(xm(1), 78, xm(5) - 6, 78, 0, -44, YES) + yazi(None, xm(3), 44, "× 5", YES, 19) + yayok(xm(1), 220, xm(5) - 6, 220, 0, 44, YES) + yazi(None, xm(3), 264, "× 5", YES, 19), "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + dogru(X3, 366, Y1) + dogru(X3, 366, Y2) + yazi(None, 40, Y1 + 6, "şişe", MAV, 17) + yazi(None, 40, Y2 + 6, "TL", TUR, 17)
         + "".join(cizik(x, Y1) + cizik(x, Y2) + yazi(None, x, Y1 - 14, a, MAV, 18) + yazi(None, x, Y2 + 30, b, c, 18) for x, a, b, c in ((X3, "0", "0", TUR), (204, "2", "?", SARI), (324, "4", "60", TUR))) + "</g>" + pisi(*PB))
B3 = {"baslik": "İki doğru, tek adım", "sahne": S3, "adimlar": [
    ad("Alt alta iki sayı doğrusu çizelim. Üstte kumaşın uzunluğu, altta fiyatı var. İkisi de sıfırdan başlar.", vurgu=["dg"]),
    ad("Üç metre kumaş iki yüz kırk lira. Bu iki sayıyı aynı hizaya yazarız.", ac=["n-3", "f-3"], vurgu=["n-3", "f-3"]),
    ad("Bir metreyi bulmak için ikisini de üçe böleriz: seksen lira.", ac=["n-1", "f-1", "o-bol"], vurgu=["o-bol"]),
    ad("Beş metre için bir metreden başlarız. İkisini de beşle çarparız: dört yüz lira.", kapa=["o-bol"], ac=["n-5", "f-5", "o-carp"], vurgu=["o-carp"]),
    ad("Akılda kalsın: Üst doğruda ne yaparsan alt doğruda da aynısını yap.", vurgu=["o-carp"]),
    ad("Şimdi sıra sende. Dört şişe su altmış lira.", kapa=["dg", "n-1", "n-3", "n-5", "f-1", "f-3", "f-5", "o-carp"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 3, "soru": "Bir metre kumaşın fiyatına dokun.", "hedef": "f-1", "dokun": ["f-1", "f-3", "f-5"], "gizle": ["o-carp"]},
  "sor": {"soru": "2 şişe su kaç liradır?", "secenekler": ["58 lira", "30 lira"], "dogru": 1, "ipucu": "“Akılda kalsın” sözümüzü iki doğruda da uygula."}}

# 4. bölüm: en sade oran (12 kalem, 8 silgi → 4 paket)
def paket(i): x = 28 + i * 76; return dizi(kucukkalem, 3, x + 14, 74, 20) + dizi(silgi, 2, x + 22, 108, 24)
S4 = svg("12 kalem ve 8 silgi eş paketlere ayrılıyor", grup("esya", "".join(paket(i) for i in range(4))) + grup("p2", "".join(f"<rect x='{24 + i * 152}' y='48' width='144' height='78' rx='12' fill='none' stroke='{KIR}' stroke-width='3' stroke-dasharray='8 6'/>" for i in range(2)), "iz-gizli")
         + grup("p4", "".join(f"<rect x='{27 + i * 76}' y='48' width='66' height='78' rx='12' fill='none' stroke='{SARI}' stroke-width='3'/>" for i in range(4)), "iz-gizli")
         + yazi("o-1", 70, 180, "12 : 8", ACIK, 25) + grup("o-2", yazi(None, 122, 180, "=", SOLUK, 23) + yazi(None, 168, 180, "6 : 4", KIR, 25), "iz-gizli") + grup("o-3", yazi(None, 216, 180, "=", SOLUK, 23) + yazi(None, 262, 180, "3 : 2", SARI, 27), "iz-gizli")
         + yazi("e-ad", 176, 228, "en sade hâli: 3 : 2", ACIK, 20, "iz-gizli") + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 120, "20 : 15", ACIK, 46) + yazi(None, 200, 170, "= ? : ?", SARI, 34) + "</g>" + pisi(*PB))
B4 = {"baslik": "Paketleri küçült", "sahne": S4, "adimlar": [
    ad("On iki kalem ve sekiz silgi var. Kalemin silgiye oranı on iki bölü sekiz.", vurgu=["o-1"]),
    ad("Eş paketler yapalım. İkisini de ikiye bölersek altı bölü dört olur.", ac=["p2", "o-2"], vurgu=["o-2"]),
    ad("Bir daha ikiye bölelim: üç bölü iki. Artık birden başka ortak bölen yok.", kapa=["p2"], ac=["p4", "o-3"], vurgu=["o-3"]),
    ad("En küçük tam sayılara ulaştık. Bu, oranın en sade hâlidir.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Akılda kalsın: İki sayıyı da aynı sayıya böl. Birden başka ortak bölen kalmayınca dur.", vurgu=["o-3"]),
    ad("Şimdi sıra sende. Bu oranı sen sadeleştir.", kapa=["esya", "p4", "o-1", "o-2", "o-3", "e-ad"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "sor": {"soru": "20 : 15 oranının en sade hâli hangisidir?", "secenekler": ["4 : 3", "10 : 5"], "dogru": 0, "ipucu": "Eş paketler yaparken iki sayıya da ne yaptığımızı hatırla."}}
IZLE = {"baslik": "Pisi karıştırıyor: aynı tat, aynı renk",
        "hap": [{"i": 1, "c": "İki sayıya da aynı sayıyı {eklemek|çarpmak} oranı bozar."}, {"i": 5, "c": "En sade oranda sayılar {aralarında asaldır|birbirine eşittir}."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Denk Oran": {"bolum": 0, "kadar": 3, "vurgu": ["e-denk"], "klip": [0, 3]},
                    "Eklemek Oranı Bozar": {"bolum": 0, "kadar": 4, "vurgu": ["t-3"], "klip": [2, 5]},
                    "Yatay İlişki": {"bolum": 1, "kadar": 3, "vurgu": ["o-ust", "o-alt"], "klip": [0, 3]},
                    "Denk Oranları Topla": {"bolum": 1, "kadar": 4, "vurgu": ["s-3"], "klip": [2, 4]},
                    "Dikey İlişki": {"bolum": 1, "kadar": 5, "vurgu": ["o-dik"], "klip": [3, 6]},
                    "Çift Sayı Doğrusu": {"bolum": 2, "kadar": 4, "vurgu": ["o-carp"], "klip": [0, 5]},
                    "En Sade Oran": {"bolum": 3, "kadar": 4, "vurgu": ["o-3"], "klip": [0, 5]}}}
