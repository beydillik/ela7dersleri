# Din Kültürü 2. dönem u4k1 — Cahiliye Dönemi ve İlk Vahiy · İzle verisi (kitap s. 124–125)
# Kaynak: s. 124 (doğum, sütanne, anne, dede, amca; Cahiliye Dönemi; Muhammedülemin; Hira, 610 Ramazan, Kadir Gecesi, Cebrail, "Oku!", Alak 1–5), s. 125 (eve dönüş, Hz. Hatice'nin sözü, Varaka; "Oku!" emrinin tekrarı ilmin önemi).
# Peygamber, melek ve sahabe çizilmez; evler ve dağ temsilîdir. "İnziva" → "yalnız kalmak" (Kitap Sözlüğü s. 197'ye göre sadeleştirildi).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_mekke.py")).items() if not k.startswith("__")})

def evy(id_, x, renk, ad, yas): return g(id_, koy(tasev(renk, True), x, 236, 1.45), alan=(x - 42, 164, 84, 76)) + e(id_, x, 258, ad, 13.5) + e(id_ + "y", x, 152, yas, 14, SARI)
EV = sahne("Büyüdüğü evler", g("kabe", koy(kabe(), 200, 236, 1.5)) + g("dogum", koy(yaprak("571", "Mekke"), 312, 220, 1.35)) +
    evy("sut", 52, "#f0dcae", ["sütannesi", "Halime"], "0–4 yaş") + evy("anne", 151, "#e8b98a", ["annesi", "Amine"], "4–6 yaş") + evy("dede", 249, "#cfd9b0", ["dedesi", "Abdülmuttalib"], "6–8 yaş") + evy("amca", 348, "#c9c3e6", ["amcası", "Ebu Talib"], "8–25 yaş")
    + bant("BÜYÜDÜĞÜ EVLER"), yer=236, gok=GOK, cim=KUM)

def cerceve(x): return f"<rect x='{x}' y='40' width='118' height='128' rx='12' fill='#33406e' stroke='#7d8bb8' stroke-width='2'/>"
CAH = sahne("Cahiliye Dönemi", g("mekke", koy(tasev(), 52, 272, 1.1) + koy(tasev("#d9bd8c"), 118, 272, 1.1) + koy(kabe(), 200, 272, 1.05) + koy(tasev("#d9bd8c"), 286, 272, 1.1) + koy(tasev(), 350, 272, 1.1), gizli=False)
    + g("putlar", cerceve(12) + koy(put(), 42, 142, 1.35) + koy(put(), 78, 142, 1.35) + koy(fal(), 106, 144, .8)) + e("put", 71, 162, "putlar, fal")
    + g("guc", cerceve(141) + koy(kisi(0, 0, "#a3343c"), 176, 144, 2) + koy(kisi(0, 0, "#8fa3d8"), 214, 144, .95) + koy(kisi(0, 0, "#8fa3d8"), 240, 144, .95)) + e("guc", 200, 162, "zayıfı ezme")
    + g("kabile", cerceve(270) + koy(cadir("#e6b0a0"), 301, 142, .95) + koy(cadir("#a9c4e6"), 357, 142, .95) + "<path d='M333,62 L321,86 H331 L323,110 L342,80 H332 L340,62 Z' fill='#ffd166' stroke='#1b2340' stroke-width='1.4'/>") + e("kabile", 329, 162, "kabile kavgası")
    + g("emin", koy(isinlar(30, 42, 16), 200, 102) + koy(emanet(), 200, 118, 1.2) + plaka(200, 184, "Muhammedülemin", 170, SARI, 16))
    + bant("CAHİLİYE DÖNEMİ"), yer=262, gok="#46507a", cim="#b89460")

HIRA = sahne("Nur Dağı ve Hira Mağarası", yildiz(((36, 60, 1.6), (90, 44, 2), (150, 72, 1.4), (300, 48, 1.8), (372, 90, 1.6), (340, 130, 1.4), (30, 120, 1.4))) + koy(ay(), 60, 66, .95)
    + koy(dag(300, 200, "#8f7048"), 236, 262) + "<g id='magara' data-tik='1'><rect x='206' y='96' width='70' height='62' fill='#fff' fill-opacity='0'/>" + koy(magara(), 240, 150, 1.15) + "</g>" + g("isik", koy(isinlar(34, 48, 16), 240, 134) + koy(magara(True), 240, 150, 1.15))
    + g("kabe", koy(kabe(), 52, 280, .85), gizli=False, alan=(16, 214, 70, 70)) + g("ev", koy(tasev("#d9bd8c"), 350, 282, .95), gizli=False, alan=(318, 232, 64, 54))
    + e("nur", 330, 196, "Nur Dağı", 15) + e("hira", 172, 110, ["Hira", "Mağarası"], 15) + g("gun", koy(yaprak("610", "Ramazan"), 64, 190, 1.35) + plaka(66, 212, "Kadir Gecesi", 112, SARI, 14))
    + g("oku", koy(balon("#fff", T(0, -15, "Oku!", 17, KOYU)), 330, 112, 1.5))
    + g("sure", koy(kitap("#2f9e6e"), 176, 262, 1.7) + plaka(176, 224, "Alak suresi 1–5", 134)) + g("kalem", koy(kalem(), 220, 262, 1.15))
    + g("iki", koy(balon("#fff", T(0, -15, "Oku!", 17, KOYU)), 330, 112, 1.5) + koy(balon("#ffe9a8", T(0, -15, "Oku!", 17, KOYU)), 330, 176, 1.5))
    + bant("İLK EMİR"), yer=262, gok=GECE, cim="#6e5a3a")

DES = sahne("Evdeki destek", yildiz(((40, 60, 1.6), (120, 46, 1.8), (220, 60, 1.5), (300, 44, 1.8), (372, 74, 1.5))) + koy(ay(), 356, 66, .8)
    + g("ev", koy(tasev("#e8cfa0", True), 96, 262, 2.5), gizli=False, alan=(26, 146, 140, 118)) + g("ortu", koy(ortu(), 226, 262, 1.5), alan=(172, 218, 106, 48))
    + g("soz", f"<path d='M170,48 H384 Q392,48 392,56 V104 Q392,112 384,112 H196 L160,138 L178,112 H170 Q162,112 162,104 V56 Q162,48 170,48 Z' fill='#fff' stroke='{KOYU}' stroke-width='1.6'/>" + T(277, 74, "Allah hiçbir zaman", 16, KOYU) + T(277, 96, "seni utandırıp üzmez.", 16, KOYU))
    + g("dogru", koy(balon("#9fd8ff", koy(tikli(0, 0, 9), 0, -21)), 206, 204, 1.2), alan=(172, 156, 68, 52)) + g("yoksul", koy(ekmek(), 284, 200, 1.5), alan=(252, 162, 64, 46)) + g("misafir", koy(kapi(), 358, 202, 1.25), alan=(334, 152, 48, 56))
    + e("dogru", 204, 228, ["doğru", "konuşmak"], 13) + e("yoksul", 284, 228, ["yoksulu", "kayırmak"], 12.5) + e("misafir", 358, 228, ["misafiri", "ağırlamak"], 12.5)
    + g("varaka", koy(tasev("#cfd9b0", True), 316, 262, 2.1)) + g("kitaplar", koy(kitap("#c0453f"), 230, 262, 1.3) + koy(kitap("#2f7fb8"), 230, 236, 1.3)) + e("varaka", 316, 284, "Varaka bin Nevfel", 14)
    + bant("EVDEKİ DESTEK"), yer=262, gok=GECE, cim="#6e5a3a")

IZLE = {
    "baslik": "İlk vahiy nasıl geldi?",
    "hap": [{"i": 1, "c": "Cahiliye Dönemi'nde insanlar {putlara|krallara} tapıyordu."}, {"i": 3, "c": "İlk vahiy {Hira|Sevr} Mağarası'nda geldi."}],
    "bolumler": [
        {"baslik": "Büyüdüğü evler", "sahne": EV, "adimlar": [
            {"s": "Hazreti Muhammed, 571 yılında Mekke'de doğdu. Babası Abdullah, o doğmadan önce vefat etmişti.", "ac": ["kabe", "dogum"], "vurgu": ["dogum"], "isaret": "dogum"},
            {"s": "Dört yaşına kadar sütannesi Halime'nin yanında kaldı.", "kapa": ["kabe", "dogum"], "ac": ["sut", "e-sut", "e-suty"], "vurgu": ["sut"], "isaret": "sut"},
            {"s": "Sonra annesi Amine ile yaşadı. Altı yaşına geldiğinde annesini de kaybetti.", "ac": ["anne", "e-anne", "e-anney"], "vurgu": ["anne"], "isaret": "anne"},
            {"s": "Sekiz yaşına kadar dedesi Abdülmuttalib'in yanında kaldı.", "ac": ["dede", "e-dede", "e-dedey"], "vurgu": ["dede"], "isaret": "dede"},
            {"s": "Dedesi de vefat edince, amcası Ebu Talib'in yanına geçti. Orada yirmi beş yaşına kadar kaldı.", "ac": ["amca", "e-amca", "e-amcay"], "vurgu": ["amca"], "isaret": "amca"},
            {"s": "Akılda kalsın: Yetim doğdu, annesini de küçük yaşta kaybetti. Ama yakınları onu yalnız bırakmadı.", "isaret": "t-bas"}],
         "ozet": [0, 3, 4],
         "ara": {"sonra": 3, "soru": "Dedesinin evi hangisi? Dokun.", "hedef": "dede", "dokun": ["sut", "anne", "dede"]},
         "sor": {"soru": "Hz. Muhammed en uzun süre kimin yanında kaldı?", "secenekler": ["Amcasının", "Dedesinin"], "dogru": 0, "ipucu": "Yirmi beş yaşından söz eden cümleyi hatırla."}},
        {"baslik": "Cahiliye Dönemi", "sahne": CAH, "adimlar": [
            {"s": "Hazreti Muhammed'in peygamberliğinden önceki döneme Cahiliye Dönemi denir.", "vurgu": ["mekke"], "isaret": "mekke"},
            {"s": "İnsanlar Allah'ın birliği inancını bırakmış, putlara tapıyordu. Falcılık da yaygındı.", "ac": ["putlar", "e-put"], "vurgu": ["putlar"], "isaret": "putlar"},
            {"s": "Güçlüler zayıfları eziyordu. Kadınlara ve kız çocuklarına değer verilmiyordu.", "ac": ["guc", "e-guc"], "vurgu": ["guc"], "isaret": "guc"},
            {"s": "Hırsızlık sık görülüyordu. Kabileler birbiriyle kavga ediyordu.", "ac": ["kabile", "e-kabile"], "vurgu": ["kabile"], "isaret": "kabile"},
            {"s": "Hazreti Muhammed bu alışkanlıklardan rahatsızdı. O, Muhammedülemin, yani Güvenilir Muhammed olarak bilinirdi.", "kapa": ["putlar", "e-put", "guc", "e-guc", "kabile", "e-kabile"], "ac": ["emin"], "vurgu": ["emin"], "isaret": "emin"},
            {"s": "Akılda kalsın: Haksızlığın yaygın olduğu bir dönemde o, güzel ahlakıyla tanındı.", "kapa": ["emin"], "isaret": "t-bas"}],
         "ozet": [0, 1, 4],
         "ara": {"sonra": 3, "soru": "Allah'ın birliğinin unutulduğunu hangisi gösteriyor? Dokun.", "hedef": "putlar", "dokun": ["putlar", "guc", "kabile"]},
         "sor": {"soru": "Bu dönemde kabileler arasında ne sık görülüyordu?", "secenekler": ["Yardımlaşma", "Kavga"], "dogru": 1, "ipucu": "Hırsızlıktan söz eden cümleyi hatırla."}},
        {"baslik": "İlk emir", "sahne": HIRA, "adimlar": [
            {"s": "Hazreti Muhammed, Cahiliye alışkanlıklarından rahatsızdı. Bu yüzden sık sık Nur Dağı'ndaki Hira Mağarası'na çekilirdi.", "ac": ["e-nur", "e-hira"], "vurgu": ["magara"], "isaret": "magara"},
            {"s": "610 yılının Ramazan ayında, Kadir Gecesi'nde vahiy meleği Cebrail geldi.", "ac": ["gun", "isik"], "vurgu": ["gun"], "isaret": "gun"},
            {"s": "Ona, oku, dedi. Hazreti Muhammed'in Allah'ın elçisi olduğunu bildirdi.", "ac": ["oku"], "vurgu": ["oku"], "isaret": "oku"},
            {"s": "Sonra Alak suresinin ilk beş ayetini iletti. Bu, ilk vahiydir.", "kapa": ["gun"], "ac": ["sure"], "vurgu": ["sure"], "isaret": "sure"},
            {"s": "Bu ayetlerde Allah için şöyle denir: O, kalemle yazmayı öğretendir, insana bilmediğini öğretendir.", "ac": ["kalem"], "vurgu": ["kalem"], "isaret": "kalem"},
            {"s": "Ayetlerde oku emri iki kez geçer. Bu, ilmin, yani bilginin önemini gösterir.", "kapa": ["oku"], "ac": ["iki"], "vurgu": ["iki"], "isaret": "iki"},
            {"s": "Akılda kalsın: Kur'an'ın ilk emri, oku emridir.", "kapa": ["iki", "sure", "kalem"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 5],
         "ara": {"sonra": 2, "soru": "Oku emri nerede geldi? Dokun.", "hedef": "magara", "dokun": ["magara", "kabe", "ev"], "gizle": ["isik", "oku", "gun"]},
         "sor": {"soru": "Oku emrinin iki kez geçmesi neyin önemini gösterir?", "secenekler": ["İlmin", "Ticaretin"], "dogru": 0, "ipucu": "Oku emrinin tekrarından söz eden cümleyi hatırla."}},
        {"baslik": "Evdeki destek", "sahne": DES, "adimlar": [
            {"s": "Hazreti Muhammed çok heyecanlandı ve korktu. Hemen evine gitti.", "vurgu": ["ev"], "isaret": "ev"},
            {"s": "Eşi Hazreti Hatice'den üzerini örtmesini istedi. Uyanınca başından geçenleri ona anlattı.", "ac": ["ortu"], "vurgu": ["ortu"], "isaret": "ortu"},
            {"s": "Hazreti Hatice ona, Allah hiçbir zaman seni utandırıp üzmez, dedi.", "kapa": ["ortu"], "ac": ["soz"], "vurgu": ["soz"], "isaret": "soz"},
            {"s": "Çünkü sen doğru konuşursun, yoksulları kayırırsın, misafirleri ağırlarsın, diye ekledi.", "ac": ["dogru", "yoksul", "misafir", "e-dogru", "e-yoksul", "e-misafir"], "vurgu": ["dogru", "yoksul", "misafir"], "isaret": "yoksul"},
            {"s": "Sonra onu Varaka bin Nevfel'e götürdü. Varaka, ilahi kitapları bilen biriydi.", "kapa": ["soz", "dogru", "yoksul", "misafir", "e-dogru", "e-yoksul", "e-misafir"], "ac": ["varaka", "kitaplar", "e-varaka"], "vurgu": ["kitaplar"], "isaret": "varaka"},
            {"s": "Varaka, gelen meleğin peygamberlere vahiy getiren Cebrail olduğunu söyledi.", "vurgu": ["varaka"], "isaret": "varaka"},
            {"s": "Akılda kalsın: Zor anlarda bize inanan bir yakınımız, en büyük destektir.", "kapa": ["e-varaka"], "isaret": "t-bas"}],
         "ozet": [0, 2, 5],
         "ara": {"sonra": 3, "soru": "Yoksullara yardımı hangisi anlatıyor? Dokun.", "hedef": "yoksul", "dokun": ["dogru", "yoksul", "misafir"]},
         "sor": {"soru": "Varaka, mağarada gelenin kim olduğunu söyledi?", "secenekler": ["Bir yolcu", "Cebrail"], "dogru": 1, "ipucu": "Peygamberlere vahiy getirenden söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Çocukluğu ve Gençliği": {"bolum": 0, "kadar": 5, "vurgu": [], "klip": [0, 5]},
        "Cahiliye Dönemi": {"bolum": 1, "kadar": 4, "vurgu": ["putlar"], "klip": [0, 4]},
        "Muhammedülemin": {"bolum": 1, "kadar": 5, "vurgu": ["emin"], "klip": [3, 5]},
        "Hira Mağarası": {"bolum": 2, "kadar": 1, "vurgu": ["magara"], "klip": [0, 2]},
        "İlk Vahiy": {"bolum": 2, "kadar": 4, "vurgu": ["sure"], "klip": [1, 4]},
        "“Oku!” Emri": {"bolum": 2, "kadar": 6, "vurgu": ["iki"], "klip": [4, 6]},
        "Hz. Hatice'nin Desteği": {"bolum": 3, "kadar": 4, "vurgu": ["soz"], "klip": [2, 6]},
    },
}
