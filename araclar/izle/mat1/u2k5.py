# Matematik u2k5 — Dikdörtgenler Prizmasının Hacmi · İzle verisi ("Pisi sayıyor"; 17 Aralık 2026)
# Sözler u2k5 kavram kartlarıyla: katman, Ahmet'in prizması 10 · 3 = 30 (s. 139), taban alanı × yükseklik, hangi yüz taban olursa aynı (s. 140),
# aynı hacim farklı prizma (s. 141; kitapta 18 küp, burada 12), küp ve kare prizma, br · br · br (s. 142), ayrıt 2 katına çıkınca (s. 143).
# "Kat" yalnız "iki katına çıkmak" anlamında; küp dizilişi hep "katman". 1. ve 2. bölüm Beceri "Katman katman" 2. ve 3. seviyesinin "▶ Önce izle"si.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hacim.py")).items() if not k.startswith("__")})

# ---------- 1. Katman ----------
S, X, Y = 34, 36, 246
B1 = svg("Ahmet'in prizması: bir katman 10 küp, 3 katman 30 küp",
         tel("kutu", 5 * S, 2 * S, 3 * S, X, Y)
         + grup("r2", kupler(5, 1, X, Y, S, 0, ALTIN, j0=1), kayma(0, -50), kayma(0, 0), "iz-gizli") + grup("r1", kupler(5, 1, X, Y, S, 0, ALTIN), kayma(0, -50), kayma(0, 0), "iz-gizli")
         + dusen("k2", 5, 2, 1, X, Y, S, yuk=60) + dusen("k3", 5, 2, 2, X, Y, S, yuk=50)
         + yazi("y-sira", 318, 240, "5 · 2 = 10", SARI, 17, "iz-gizli") + yazi("y-kat", 318, 220, "bir katman", SARI, 13, "iz-gizli")
         + yazi("y-uc", 318, 160, "3 katman", KUP[0], 16, "iz-gizli") + yazi("y-top", 200, 62, "10 · 3 = 30 birim küp", SARI, 19, "iz-gizli")
         + grup("soruOrn", kupler(3, 2, 130, 236, 36, 0, ALTIN) + tel("tel2", 108, 72, 144, 130, 236) + yazi(None, 334, 130, "4 katman", YUK, 16) + yazi(None, 334, 150, "sığar", YUK, 13), cls="iz-gizli")
         + kay("y-p1", *PB, 300, 110, 372, 150) + kay("y-p2", 300, 110, *PB, 372, 150) + pisi(*PB))
BOLUM1 = {
    "baslik": "Katman", "sahne": B1,
    "adimlar": [
        ad("Ahmet prizmanın tabanına birim küp diziyor. En öndeki sırada beş küp var.", ac=["r1"], sinif={"r1": "+b"}, vurgu=["kutu"]),
        ad("Arkasına bir sıra daha. Beş çarpı iki, on küp. Tabana dizilen bu küplere bir katman denir.", ac=["r2", "y-sira", "y-kat"], sinif={"r2": "+b"}, vurgu=["y-sira"]),
        ad("Üstüne ikinci katman geldi. O da on küp.", ac=["k2"], sinif={"k2": "+b"}, yol=["y-p1"]),
        ad("Üçüncü katmanla prizma doldu. Üç katman var.", ac=["k3", "y-uc"], sinif={"k3": "+b"}, vurgu=["y-uc"]),
        ad("Bir katmanda on küp, üç katman: on çarpı üç, otuz birim küp.", ac=["y-top"], vurgu=["y-top"]),
        ad("Akılda kalsın: Bir katman çarpı katman sayısı.", vurgu=["y-sira", "y-uc"]),
        ad("Şimdi sıra sende. Bu kutunun tabanında altı küplük bir katman var.", kapa=["kutu", "r1", "r2", "k2", "k3", "y-sira", "y-kat", "y-uc", "y-top"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 3, 4],
    "ara": {"sonra": 4, "soru": "En son yerleştirdiğimiz katman hangisi? Dokun.", "hedef": "k3", "dokun": ["k3", "k2", "r1"], "es": {"r2": "r1"}},
    "sor": {"soru": "Bir katmanda 6 küp var. Kutu 4 katmanla doluyor. Kutuya kaç küp sığar?", "secenekler": ["24", "10"], "dogru": 0,
            "ipucu": "Ahmet'in bütün küpleri nasıl bulduğunu söyleyen cümleyi hatırla."},
}

# ---------- 2. Küpleri saymadan: ayrıtları çarp ----------
B2 = svg("Taban alanı çarpı yükseklik: 5 · 2 · 3 = 30",
         grup("kupler", kupler(5, 2, X + 14, Y - 6, S, 0, ALTIN) + kupler(5, 2, X + 14, Y - 6, S, 1) + kupler(5, 2, X + 14, Y - 6, S, 2))
         + grup("taban", poly(yuzler(5 * S, 2 * S, 3 * S, X + 14, Y - 6)["taban"], ALTIN[1], "#1b2340", 1.6, " fill-opacity='0.75'"), cls="iz-gizli")
         + tel("kutu", 5 * S, 2 * S, 3 * S, X + 14, Y - 6, "iz-gizli") + olcu("o-", 5 * S, 2 * S, 3 * S, X + 14, Y - 6, ("5 br", "2 br", "3 br"))
         + yazi("y-taban", 318, 150, "5 · 2 = 10 br²", SARI, 16, "iz-gizli") + yazi("y-tad", 318, 130, "taban alanı", SARI, 13, "iz-gizli")
         + yazi("y-hac", 324, 190, "10 · 3 = 30 br³", KUP[0], 16, "iz-gizli") + yazi("y-for", 200, 52, "en · boy · yükseklik", SARI, 19, "iz-gizli")
         + grup("soruOrn", kutu_dolu(128, 96, 64, 120, 220) + olcu("s-", 128, 96, 64, 120, 220, ("4 br", "3 br", "2 br"), cls=""), cls="iz-gizli")
         + kay("y-p1", *PB, 318, 92, 390, 180) + kay("y-p2", 318, 92, *PB, 390, 180) + pisi(*PB))
BOLUM2 = {
    "baslik": "Ayrıtları çarp", "sahne": B2,
    "adimlar": [
        ad("Küpleri kaldıralım, yalnız kutu kalsın. Ayrıtları beş, iki ve üç birim.", kapa=["kupler"], ac=["kutu", "o-en", "o-boy", "o-yuk"], vurgu=["o-en", "o-boy", "o-yuk"]),
        ad("Tabanın iki ayrıtını çarpalım: beş çarpı iki, on. Bu taban alanı. Tabana da on küp dizmiştik: sayı aynı.", ac=["taban", "y-taban", "y-tad"], vurgu=["y-taban"]),
        ad("Yükseklik üç birim: demek ki üç katman sığar.", vurgu=["o-yuk"], yol=["y-p1"]),
        ad("Taban alanı çarpı yükseklik: on çarpı üç, otuz birimküp.", ac=["y-hac"], vurgu=["y-hac"]),
        ad("Üç ayrıtı çarpmış olduk. Başka bir yüzü taban seçsek de sonuç yine otuz çıkar.", vurgu=["kutu"]),
        ad("Akılda kalsın: Hacim, en çarpı boy çarpı yükseklik.", ac=["y-for"], vurgu=["y-for"]),
        ad("Şimdi sıra sende. Yeni kutunun ayrıtlarına dikkatle bak.", kapa=["kutu", "taban", "o-en", "o-boy", "o-yuk", "y-taban", "y-tad", "y-hac", "y-for"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 3, 5],
    "ara": {"sonra": 2, "soru": "Kaç katman sığacağını hangi ayrıt söyler? Dokun.", "hedef": "o-yuk", "dokun": ["o-yuk", "o-en", "o-boy"]},
    "sor": {"soru": "Bu kutuya alttan üste kaç katman birim küp sığar?", "secenekler": ["4 katman", "2 katman"], "dogru": 1,
            "ipucu": "Kaç katman sığdığını hangi ayrıttan anladığımızı söyleyen cümleyi hatırla."},
}

# ---------- 3. Küp ve birimküp ----------
C3, CX, CY = 38, 50, 244
B3 = svg("Küpün hacmi: 3 · 3 · 3 = 27 birimküp",
         grup("kup1", kupler(3, 3, CX, CY, C3, 0, ALTIN)) + grup("kup2", kupler(3, 3, CX, CY, C3, 1) + kupler(3, 3, CX, CY, C3, 2))
         + olcu("o-", 114, 114, 114, CX, CY, ("3 br", "3 br", "3 br"))
         + yazi("y-tab", 308, 170, "3 · 3 = 9", SARI, 17, "iz-gizli") + yazi("y-hac", 308, 140, "9 · 3 = 27", KUP[0], 17, "iz-gizli")
         + yazi("y-us", 308, 108, "3³ = 27", SARI, 20, "iz-gizli") + yazi("y-br", 200, 44, "br · br · br = br³", ACIK, 18, "iz-gizli")
         + grup("kprizma", kupler(2, 2, 90, 246, 34, 0, ALTIN) + "".join(kupler(2, 2, 90, 246, 34, k) for k in (1, 2, 3)) + yazi(None, 280, 150, "kare prizma", ACIK, 15) + yazi(None, 280, 174, "2 · 2 · 4 = 16 br³", SARI, 16), cls="iz-gizli")
         + grup("soruOrn", kupler(2, 2, 140, 222, 52, 0, ALTIN) + kupler(2, 2, 140, 222, 52, 1) + olcu("s-", 104, 104, 104, 140, 222, ("2 br", "2 br", "2 br"), cls=""), cls="iz-gizli")
         + kay("y-p1", *PB, 356, 60, 392, 170) + kay("y-p2", 356, 60, *PB, 392, 170) + pisi(*PB))
BOLUM3 = {
    "baslik": "Küp ve birimküp", "sahne": B3,
    "adimlar": [
        ad("Bu bir küp: eni, boyu ve yüksekliği eşit. Hepsi üç birim.", ac=["o-en", "o-boy", "o-yuk"], vurgu=["o-en", "o-boy", "o-yuk"]),
        ad("Taban üç çarpı üç, dokuz. Üç katman var: dokuz çarpı üç, yirmi yedi.", ac=["y-tab", "y-hac"], vurgu=["y-hac"]),
        ad("Üç tane üç çarpıldı. Kısaca üç üssü üç yazarız.", ac=["y-us"], vurgu=["y-us"], yol=["y-p1"]),
        ad("Birim de üç kere yazılır: birim çarpı birim çarpı birim, birimküp. Üstteki küçük üç bunu söyler.", ac=["y-br"], vurgu=["y-br"]),
        ad("Tabanı kare olan prizmada da yol aynı: iki çarpı iki çarpı dört, on altı birimküp.", kapa=["kup1", "kup2", "o-en", "o-boy", "o-yuk", "y-tab", "y-hac", "y-us"], ac=["kprizma"], vurgu=["kprizma"]),
        ad("Akılda kalsın: Küpte aynı sayı üç kere yazılır ve çarpılır.", vurgu=["y-br"]),
        ad("Şimdi sıra sende. Bu küpün her ayrıtı iki birim.", kapa=["kprizma", "y-br"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 3, 5],
    "ara": {"sonra": 2, "soru": "Üç tane üçün çarpımının kısa yazılışı hangisi? Dokun.", "hedef": "y-us", "dokun": ["y-us", "y-tab", "y-hac"]},
    "sor": {"soru": "Ayrıtı 2 br olan bu küpün hacmi kaçtır?", "secenekler": ["8 br³", "6 br³"], "dogru": 0,
            "ipucu": "Küpte üç ayrıtla ne yaptığımızı söyleyen cümleyi hatırla."},
}

# ---------- 4. Aynı hacim, farklı prizma ----------
E4, EX, EY = 40, 42, 232
B4 = svg("12 küple iki farklı prizma: hacim değişmez",
         grup("sol", kupler(3, 2, EX, EY, E4, 0, ALTIN)) + grup("sag", kupler(3, 2, EX, EY, E4, 0, KUP, i0=3), kayma(0, 0), kayma(-3 * E4, -E4))
         + yazi("y-bir", 200, 48, "6 · 2 · 1 = 12", SARI, 19, "iz-gizli") + yazi("y-iki", 200, 76, "3 · 2 · 2 = 12", KUP[0], 19, "iz-gizli")
         + yazi("y-ayni", 284, 130, "yine 12 küp", SARI, 16, "iz-gizli")
         + kay("y-p1", *PB, 330, 190, 380, 220) + kay("y-p2", 330, 190, *PB, 380, 220) + pisi(*PB))
BOLUM4 = {
    "baslik": "Aynı hacim, farklı prizma", "sahne": B4,
    "adimlar": [
        ad("On iki eş küpümüz var. Bir sırada altı küp, iki sıra, tek katman.", vurgu=["sol", "sag"]),
        ad("Altı çarpı iki çarpı bir, on iki.", ac=["y-bir"], vurgu=["y-bir"]),
        ad("Şimdi yeşil küpleri sarıların üstüne taşıyorum.", sinif={"sag": "+b"}, yol=["y-p1"]),
        ad("Yeni prizma: üç çarpı iki çarpı iki. Yine on iki.", ac=["y-iki"], vurgu=["y-iki"]),
        ad("Küp eklemedik, küp çıkarmadık. Şekil değişti ama hacim değişmedi.", ac=["y-ayni"], vurgu=["y-ayni"]),
        ad("Akılda kalsın: Şekil değişir, küp sayısı aynı.", vurgu=["sol", "sag"]),
        ad("Şimdi sıra sende.", kapa=["y-ayni", "y-bir", "y-iki"], yol=["y-p2"]),
    ],
    "ozet": [2, 3, 4],
    "ara": {"sonra": 3, "soru": "Yerini değiştirdiğimiz küpler hangileri? Dokun.", "hedef": "sag", "dokun": ["sag", "sol"]},
    "sor": {"soru": "Bu küplerin hepsini tek sıra yan yana dizip uzun bir prizma yapsak hacmi ne olur?", "secenekler": ["Büyür", "Aynı kalır"], "dogru": 1,
            "ipucu": "Küp ekleyip eklemediğimizi söyleyen cümleyi hatırla."},
}

# ---------- 5. Ayrıt iki katına çıkınca ----------
F, FX, FY = 37, 40, 244
B5 = svg("Her ayrıt iki katına çıkınca hacim de her seferinde iki katına çıkar: 2, 4, 8, 16",
         grup("arka", "".join(kupler(4, 1, FX, FY, F, k, KUP, j0=1) for k in (0, 1)), kayma(40, -40), kayma(0, 0), "iz-gizli")
         + grup("ilk", kupler(2, 1, FX, FY, F, 0, ALTIN)) + grup("ust", kupler(2, 1, FX, FY, F, 1), kayma(0, -50), kayma(0, 0), "iz-gizli")
         + grup("yan", "".join(kupler(2, 1, FX, FY, F, k, KUP, i0=2) for k in (0, 1)), kayma(50, 0), kayma(0, 0), "iz-gizli")
         + yazi("y-0", 318, 226, "2 küp", ALTIN[0], 16) + yazi("y-1", 316, 198, "yükseklik 2 katı → 4", YUK, 14, "iz-gizli") + yazi("y-2", 316, 170, "en 2 katı → 8", EN, 14, "iz-gizli")
         + yazi("y-3", 316, 142, "boy 2 katı → 16", BOY, 14, "iz-gizli") + yazi("y-sekiz", 200, 58, "2 · 2 · 2 = 8 katı", SARI, 20, "iz-gizli")
         + kay("y-p1", *PB, 340, 92, 392, 180) + kay("y-p2", 340, 92, *PB, 392, 180) + pisi(*PB))
BOLUM5 = {
    "baslik": "Ayrıt iki katına çıkınca", "sahne": B5,
    "adimlar": [
        ad("Küçük bir prizma: içinde iki birim küp var. Ayrıtlarını tek tek iki katına çıkaralım.", vurgu=["ilk"]),
        ad("Önce yalnız yükseklik. İki küp dört oldu: hacim de iki katına çıktı.", ac=["ust", "y-1"], sinif={"ust": "+b"}, vurgu=["y-1"]),
        ad("Sonra eni. Dört küp sekiz oldu: yine iki katı.", ac=["yan", "y-2"], sinif={"yan": "+b"}, vurgu=["y-2"], yol=["y-p1"]),
        ad("En son boyu. Sekiz küp on altı oldu: yine iki katı.", ac=["arka", "y-3"], sinif={"arka": "+b"}, vurgu=["y-3"]),
        ad("Üç ayrıt da iki katına çıkınca hacim, iki çarpı iki çarpı iki, sekiz katına çıktı. İkiden on altıya!", ac=["y-sekiz"], vurgu=["y-sekiz"]),
        ad("Akılda kalsın: Bir ayrıt iki katına çıkarsa hacim de iki katına çıkar.", vurgu=["y-1"]),
        ad("Şimdi sıra sende. Soruyu dikkatle oku.", kapa=["y-1", "y-2", "y-3", "y-sekiz", "y-0", "arka", "yan", "ust", "ilk"], yol=["y-p2"]),
    ],
    "ozet": [1, 4, 5],
    "ara": {"sonra": 2, "soru": "Eni büyüyünce eklenen küpler hangileri? Dokun.", "hedef": "yan", "dokun": ["yan", "ust", "ilk"]},
    "sor": {"soru": "Hacmi 10 br³ olan bir prizmanın yalnız boyu 2 katına çıkarıldı. Yeni hacmi kaçtır?", "secenekler": ["80 br³", "20 br³"], "dogru": 1,
            "ipucu": "Yalnız yükseklik değiştiğinde hacme ne olduğunu söyleyen cümleyi hatırla."},
}

IZLE = {
    "baslik": "Pisi sayıyor: prizmanın hacmi",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Hacim = {taban alanı|taban çevresi} × yükseklik = a · b · c."},
            {"i": 2, "c": "Hangi yüz taban olursa olsun hacim {aynı|farklı} çıkar."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4, BOLUM5],
    "kartlar": {
        "Katman": {"bolum": 0, "kadar": 5, "vurgu": ["y-top"], "klip": [1, 5]},
        "Hacim Formülü": {"bolum": 1, "kadar": 4, "vurgu": ["y-hac"], "klip": [1, 5]},
        "Kare Prizma ve Küp": {"bolum": 2, "kadar": 3, "vurgu": ["y-us"], "klip": [0, 3]},
        "Hacim Birimi br³": {"bolum": 2, "kadar": 4, "vurgu": ["y-br"], "klip": [2, 4]},
        "Aynı Hacim, Farklı Prizma": {"bolum": 3, "kadar": 5, "vurgu": ["sol", "sag"], "klip": [1, 5]},
        "Ayrıt Değişince Hacim": {"bolum": 4, "kadar": 5, "vurgu": ["y-sekiz"], "klip": [1, 5]},
    },
}
