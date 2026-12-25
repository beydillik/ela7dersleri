# Matematik u2k4 — Hacim ve Birim Küp · İzle verisi ("Pisi dolduruyor"; 17 Aralık 2026)
# Sözler u2k4 kavram kartlarıyla: hacim = uzayda kapladığı yer (s. 136), kapla = yüzey alanı / doldur = hacim, eş nesnelerle ölçme (s. 135–136),
# boşluk bırakmayan birim (s. 138), birim küp (s. 138), birim küp sayısı = hacim, br³ (s. 138). Ölçüler ve kutular kitap dışı.
# "Kat" yerine hep "katman" (u2k5'te "2 katına çıkar" ile karışmasın). 5. bölüm Beceri "Katman katman" 1. seviyesinin "▶ Önce izle"si (ders.json: "u2k4:4").
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hacim.py")).items() if not k.startswith("__")})

# ---------- 1. Hacim: kapladığı yer ----------
S, X, Y = 40, 60, 236
B1 = svg("Kutu küplerle doluyor: hacim, kapladığı yer",
         tel("kutu", 3 * S, 2 * S, 2 * S, X, Y)
         + dusen("k1", 3, 2, 0, X, Y, S, ALTIN) + dusen("k2", 3, 2, 1, X, Y, S)
         + yazi("y-hacim", 200, 46, "hacim = kapladığı yer", SARI, 18, "iz-gizli")
         + grup("kucuk", kutu_dolu(50, 40, 40, 262, 200) + yazi(None, 292, 222, "küçük kutu", SOLUK, 12), cls="iz-gizli")
         + grup("soruOrn",
                f"<g id='q-a' data-tik='1'>{kutu_dolu(34, 34, 110, 44, 226)}</g><g id='q-b' data-tik='1'>{kutu_dolu(90, 90, 92, 128, 226)}</g><g id='q-c' data-tik='1'>{kutu_dolu(84, 40, 24, 280, 226)}</g>", cls="iz-gizli")
         + kay("y-p1", *PB, 330, 262, 350, 290) + kay("y-p2", 330, 262, *PB, 350, 290) + pisi(*PB))
BOLUM1 = {
    "baslik": "Hacim: kapladığı yer", "sahne": B1,
    "adimlar": [
        ad("Merhaba, ben Pisi! Bu kutunun içi boş. Haydi içini eş küplerle dolduralım.", vurgu=["kutu"]),
        ad("Küpler önce kutunun tabanına diziliyor.", ac=["k1"], sinif={"k1": "+b"}, yol=["y-p1"]),
        ad("Üstüne de küpler gelince kutu tamamen doldu.", ac=["k2"], sinif={"k2": "+b"}),
        ad("Bir cismin uzayda kapladığı yere o cismin hacmi denir.", ac=["y-hacim"], vurgu=["y-hacim"]),
        ad("Yanına küçük bir kutu koyalım. Hacmi büyük olan kutuya daha çok şey sığar.", ac=["kucuk"], vurgu=["kucuk"]),
        ad("Akılda kalsın: Hacim, kapladığı yer.", vurgu=["y-hacim"]),
        ad("Şimdi sıra sende. Üç kutuya dikkatle bak.", kapa=["kutu", "k1", "k2", "kucuk", "y-hacim"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [2, 3, 5],
    "sor": {"soru": "İçine en çok şey sığan kutuya dokun.", "hedef": "q-b", "ad": "ortadaki kutu",
            "ipucu": "Hacmi büyük olan kutudan söz eden cümleyi hatırla. Yalnız yüksekliğine bakma: enine ve boyuna da bak."},
}

# ---------- 2. Kapla mı, doldur mu? ----------
S2, X2, Y2 = 40, 46, 230
fy = yuzler(3 * S2, 2 * S2, 2 * S2, X2, Y2)
kagit = lambda i, ad_, r: grup(i, poly(fy[ad_], r, "#ffffff", 2), cls="iz-gizli")
B2 = svg("Aynı kutu: kaplamak yüzey alanı, doldurmak hacim",
         tel("kutu", 3 * S2, 2 * S2, 2 * S2, X2, Y2)
         + grup("kupler", kupler(3, 2, X2, Y2, S2, 0, ALTIN) + kupler(3, 2, X2, Y2, S2, 1), cls="iz-gizli")
         + kagit("p-on", "on", "#ff8fab") + kagit("p-ust", "ust", "#ffc2d1") + kagit("p-sag", "sag", "#e0607e")
         + grup("y-kapla", yazi(None, 300, 74, "kapla", "#ff8fab", 18) + yazi(None, 300, 96, "yüzey alanı · br²", "#ffc2d1", 14), cls="iz-gizli")
         + grup("y-doldur", yazi(None, 300, 140, "doldur", "#9fe6cf", 18) + yazi(None, 300, 162, "hacim · br³", "#9fe6cf", 14), cls="iz-gizli")
         + yazi("y-tuzak", 200, 272, "“uzayda kapladığı yer” = hacim", SARI, 16, "iz-gizli")
         + kay("y-p1", *PB, 262, 222, 330, 190) + kay("y-p2", 262, 222, *PB, 330, 290) + pisi(*PB))
BOLUM2 = {
    "baslik": "Kapla mı, doldur mu?", "sahne": B2,
    "adimlar": [
        ad("Bu kutuyla iki ayrı iş yapacağız. Önce yüzlerini kâğıtla kaplayalım.", ac=["p-on", "p-ust", "p-sag"], vurgu=["kutu"]),
        ad("Kâğıt yalnız yüzleri örttü. Kaplamak için yüzey alanını buluruz. Birimi birimkare.", ac=["y-kapla"], vurgu=["y-kapla"], yol=["y-p1"]),
        ad("Şimdi kâğıdı kaldıralım, aynı kutunun içini küplerle dolduralım.", kapa=["p-on", "p-ust", "p-sag"], ac=["kupler"]),
        ad("Doldurmak için hacmini buluruz. Birimi birimküp.", ac=["y-doldur"], vurgu=["y-doldur"]),
        ad("Dikkat, bir tuzak söz var! Bir cismin uzayda kapladığı yer, hacmidir. Kâğıtla kaplamak değildir.", ac=["y-tuzak"], vurgu=["y-tuzak"]),
        ad("Akılda kalsın: Kapla, yüzey alanı. Doldur, hacim.", vurgu=["y-kapla", "y-doldur"]),
        ad("Şimdi sıra sende.", kapa=["y-kapla", "y-doldur", "y-tuzak", "kupler"], yol=["y-p2"]),
    ],
    "ozet": [1, 3, 5],
    "ara": {"sonra": 4, "soru": "Havuza ne kadar su gireceğini hangisi söyler? Dokun.", "hedef": "y-doldur", "dokun": ["y-doldur", "y-kapla"], "gizle": ["y-tuzak"]},
    "sor": {"soru": "Tahta bir sandığın bütün yüzleri boyanacak. Boyanacak yeri bulmak için neyi hesaplarız?", "secenekler": ["Yüzey alanını", "Hacmini"], "dogru": 0,
            "ipucu": "Kâğıdın nereyi örttüğünü söyleyen cümleyi hatırla. Boya nereye sürülür?"},
}

# ---------- 3. Aynı nesneyle ölç ----------
# İki cam kutuya önden bakılıyor (ikisi de bir küp derinliğinde): sol 4 × 3 küplük, sağ 4 × 4 küplük
Q = 30
LX, RX, GY = 34, 206, 232
cam = lambda i, x, w, h: f"<rect id='{i}' x='{x - 3}' y='{GY - h - 3}' width='{w + 6}' height='{h + 6}' rx='3' fill='#141b33' stroke='{ACIK}' stroke-width='2.5'/>"
bilye = "".join(f"<circle cx='{LX + Q / 2 + i * Q}' cy='{GY - Q / 2 - r * Q}' r='14.4' fill='#f2a65a' stroke='#1b2340' stroke-width='1.4'/>" for r in range(3) for i in range(4))
blok = "".join(f"<rect x='{RX + i * 2 * Q}' y='{GY - (r + 1) * Q}' width='{2 * Q}' height='{Q}' fill='#8aa4ff' stroke='#1b2340' stroke-width='1.6'/>" for r in range(4) for i in range(2))
kare_ = lambda x, n: "".join(f"<rect x='{x + i * Q}' y='{GY - (r + 1) * Q}' width='{Q}' height='{Q}' fill='{KUP[1]}' stroke='#1b2340' stroke-width='1.6'/>" for r in range(n) for i in range(4))
bosluk_ = "".join(f"<circle cx='{LX + i * Q}' cy='{GY - r * Q}' r='5' fill='#ff6b6b'/>" for r in range(1, 3) for i in range(1, 4))
B3 = svg("İki cam kutu: aynı eş küplerle ölçülünce karşılaştırılabilir",
         cam("kutuL", LX, 4 * Q, 3 * Q) + cam("kutuR", RX, 4 * Q, 4 * Q)
         + grup("bilye", bilye) + grup("blok", blok)
         + grup("bosluk", bosluk_, cls="iz-gizli") + grup("kupL", kare_(LX, 3), cls="iz-gizli") + grup("kupR", kare_(RX, 4), cls="iz-gizli")
         + yazi("y-l1", LX + 60, GY + 24, "12 bilye", "#f2a65a", 15) + yazi("y-r1", RX + 60, GY + 24, "8 blok", "#8aa4ff", 15)
         + yazi("y-l2", LX + 60, GY + 24, "12 küp", KUP[0], 15, "iz-gizli") + yazi("y-r2", RX + 60, GY + 24, "16 küp", KUP[0], 15, "iz-gizli")
         + yazi("y-soru", 200, 44, "12 bilye, 8 blok: hangisi büyük?", SARI, 16, "iz-gizli") + yazi("y-ayni", 200, 44, "aynı küple doldur, say", SARI, 16, "iz-gizli")
         + kay("y-p1", *PB, 366, 90, 392, 180) + kay("y-p2", 366, 90, *PB, 392, 180) + pisi(*PB))
BOLUM3 = {
    "baslik": "Aynı nesneyle ölç", "sahne": B3,
    "adimlar": [
        ad("İki cam kutuya önden bakıyoruz. Birine on iki bilye, öbürüne sekiz blok sığdı.", vurgu=["kutuL", "kutuR"]),
        ad("On iki, sekizden büyük. Ama bilye ile blok aynı değil. Bu sayılarla kutuları karşılaştıramayız.", ac=["y-soru"], vurgu=["y-soru"], yol=["y-p1"]),
        ad("Üstelik bilyelerin arasında boşluk kaldı.", ac=["bosluk"], vurgu=["bosluk"]),
        ad("Şimdi iki kutuyu da aynı eş küplerle dolduralım. Küplerin arasında hiç boşluk kalmadı.", kapa=["bilye", "blok", "bosluk", "y-l1", "y-r1", "y-soru"], ac=["kupL", "kupR"]),
        ad("Birinci kutuya on iki, ikinci kutuya on altı küp sığdı. İkinci kutunun hacmi daha büyükmüş.", ac=["y-l2", "y-r2"], vurgu=["y-r2"]),
        ad("Bilyelerin arasında boşluk kalmıştı, küplerin arasında kalmadı. Hacim ölçmeye küp daha uygundur.", vurgu=["kupL", "kupR"]),
        ad("Akılda kalsın: İki kutuyu da aynı küple doldur, say.", ac=["y-ayni"], vurgu=["y-ayni"]),
        ad("Şimdi sıra sende.", kapa=["y-ayni", "kupR", "y-r2"], yol=["y-p2"]),
    ],
    "ozet": [1, 4, 6],
    "ara": {"sonra": 4, "soru": "Uzayda daha çok yer kaplayan kutu hangisi? Dokun.", "hedef": "kutuR", "dokun": ["kutuR", "kutuL"], "es": {"kupR": "kutuR", "kupL": "kutuL", "y-r2": "kutuR", "y-l2": "kutuL"}},
    "sor": {"soru": "Soldaki kutu küçük küplerle dolu. İki kutuyu karşılaştırmak istiyoruz. Sağdaki kutuyu neyle doldurmalıyız?", "secenekler": ["Daha iri küplerle", "Aynı küçük küplerle"], "dogru": 1,
            "ipucu": "Bilye ile blok saydığımızda neden karşılaştıramadığımızı söyleyen cümleyi hatırla."},
}

# ---------- 4. Birim küp ----------
BS, BX, BY = 90, 60, 214
B4 = svg("Birim küp: her ayrıtı 1 birim, hacmi 1 birimküp",
         grup("birim", kutu_dolu(BS, BS, BS, BX, BY, (KUP[1], KUP[0], KUP[2]))) + olcu("o-", BS, BS, BS, BX, BY, ("1 br", "1 br", "1 br"))
         + yazi("y-bir", 300, 90, "hacmi 1 br³", SARI, 18, "iz-gizli") + yazi("y-oku", 300, 112, "birimküp", ACIK, 14, "iz-gizli")
         + grup("dort", kupler(2, 1, 232, 224, 34, 0, ALTIN) + kupler(2, 1, 232, 224, 34, 1) + yazi(None, 276, 248, "4 küp → 4 br³", KUP[0], 14), cls="iz-gizli")
         + grup("soruOrn", kupler(3, 2, 120, 214, 44, 0, ALTIN) + yazi(None, 204, 244, "6 birim küp", ACIK, 14), cls="iz-gizli")
         + kay("y-p1", *PB, 216, 60, 320, 30) + kay("y-p2", 216, 60, *PB, 320, 30) + pisi(*PB))
BOLUM4 = {
    "baslik": "Birim küp", "sahne": B4,
    "adimlar": [
        ad("Herkes farklı küp kullanırsa yine karışır. Bu yüzden hepimiz aynı küpü kullanırız: birim küp.", vurgu=["birim"]),
        ad("Birim küpün eni bir birim, boyu bir birim, yüksekliği de bir birimdir.", ac=["o-en", "o-boy", "o-yuk"], vurgu=["o-en", "o-boy", "o-yuk"]),
        ad("Bu küpün hacmi bir birimküptür. Kısaca yazarken sağ üste küçük bir üç koyarız.", ac=["y-bir", "y-oku"], vurgu=["y-bir"], yol=["y-p1"]),
        ad("Bir prizmaya kaç birim küp sığıyorsa hacmi o kadar birimküptür. Dört küp, dört birimküp.", ac=["dort"], vurgu=["dort"]),
        ad("Akılda kalsın: Birim küpün her ayrıtı bir birim.", vurgu=["birim"]),
        ad("Şimdi sıra sende. Bu prizmada altı birim küp var.", kapa=["birim", "o-en", "o-boy", "o-yuk", "y-bir", "y-oku", "dort"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 3, 4],
    "ara": {"sonra": 2, "soru": "Birim küpün yüksekliğini hangisi gösteriyor? Dokun.", "hedef": "o-yuk", "dokun": ["o-yuk", "o-en", "o-boy"]},
    "sor": {"soru": "Bu prizmanın hacmi nasıl yazılır?", "secenekler": ["6 br²", "6 br³"], "dogru": 1,
            "ipucu": "Bir birim küpün hacmini nasıl yazdığımızı söyleyen cümleyi hatırla."},
}

# ---------- 5. Katman katman say ----------
K, KX5, KY5 = 34, 52, 248
B5 = svg("Prizmayı katmanlarına ayırıp sayalım: 4 · 2 = 8, 8 · 2 = 16",
         grup("alt", kupler(4, 2, KX5, KY5, K, 0, ALTIN)) + grup("ust", kupler(4, 2, KX5, KY5, K, 1), kayma(0, 0), kayma(0, -62))
         + yazi("y-sira", 300, 236, "4 · 2 = 8", SARI, 18, "iz-gizli") + yazi("y-ust8", 300, 144, "8 küp daha", KUP[0], 16, "iz-gizli")
         + yazi("y-top", 300, 60, "8 · 2 = 16 küp", SARI, 18, "iz-gizli") + yazi("y-br", 300, 84, "hacmi 16 br³", ACIK, 15, "iz-gizli")
         + grup("soruOrn", kupler(3, 3, 110, 214, 38, 0, ALTIN) + kupler(3, 3, 110, 214, 38, 1), cls="iz-gizli")
         + kay("y-p1", *PB, 362, 190, 392, 230) + kay("y-p2", 362, 190, *PB, 392, 230) + pisi(*PB))
BOLUM5 = {
    "baslik": "Katman katman say", "sahne": B5,
    "adimlar": [
        ad("Bu prizmada kaç birim küp var? Tek tek sayarsak arkadakileri unutabiliriz.", vurgu=["alt", "ust"]),
        ad("Prizmayı katmanlarına ayıralım. Üstteki katmanı kaldırıyorum.", sinif={"ust": "+b"}, yol=["y-p1"]),
        ad("Tabandaki katman: bir sırada dört küp, önden arkaya iki sıra. Dört çarpı iki, sekiz küp.", ac=["y-sira"], vurgu=["alt", "y-sira"]),
        ad("Üstteki katman da aynı: sekiz küp daha.", ac=["y-ust8"], vurgu=["ust"]),
        ad("İki katman var: sekiz çarpı iki, on altı küp. Hacmi on altı birimküp.", sinif={"ust": "-b"}, kapa=["y-ust8"], ac=["y-top", "y-br"], vurgu=["y-top"]),
        ad("Akılda kalsın: Önce bir katman, sonra kaç katman.", vurgu=["y-sira", "y-top"]),
        ad("Şimdi sıra sende. Yeni prizmanın sarı katmanına dikkatle bak.", kapa=["alt", "ust", "y-sira", "y-top", "y-br"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [2, 4, 5],
    "ara": {"sonra": 3, "soru": "Prizmanın tabanındaki katman hangisi? Dokun.", "hedef": "alt", "dokun": ["alt", "ust"]},
    "sor": {"soru": "Sarı katmanda kaç küp var? Önden arkaya 3 sıra var.", "secenekler": ["9 küp", "6 küp"], "dogru": 0,
            "ipucu": "Bir katmandaki küpleri nasıl bulduğumuzu söyleyen cümleyi hatırla: bir sıradaki küp ve sıra sayısı."},
}

IZLE = {
    "baslik": "Pisi dolduruyor: hacim ve birim küp",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "Hacmi, kutuyu {boşluksuz|yarıya kadar} dolduran eş nesneleri sayarak ölçeriz."},
            {"i": 5, "c": "Sığan birim küp sayısı = {hacim|yüzey alanı} (br³). Saklı küpleri de say."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4, BOLUM5],
    "kartlar": {
        "Hacim": {"bolum": 0, "kadar": 4, "vurgu": ["k1", "k2"], "klip": [1, 5]},
        "Kaplamak mı, Doldurmak mı?": {"bolum": 1, "kadar": 4, "vurgu": ["kupler"], "klip": [0, 4]},
        "Eş Nesnelerle Ölçme": {"bolum": 2, "kadar": 5, "vurgu": ["y-l2", "y-r2"], "klip": [0, 5]},
        "Birim Küp": {"bolum": 3, "kadar": 2, "vurgu": ["birim"], "klip": [0, 3]},
        "Birim Küp Cinsinden Hacim": {"bolum": 4, "kadar": 5, "vurgu": ["y-br"], "klip": [1, 5]},
        "Daha Uygun Birim": {"bolum": 2, "kadar": 3, "vurgu": ["bosluk"], "klip": [2, 6]},
    },
}
