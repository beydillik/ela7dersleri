# Matematik u2k6 — Hacim Ölçme Birimleri · İzle verisi ("Pisi basamaklarda"; 17 Aralık 2026). Kısa: 4 bölüm.
# Sözler u2k6 kavram kartlarıyla (s. 144–146): koli 1 m, kutu 1 dm → 1000 kutu (s. 145); üst basamaktan alta × 1000, alttan üste ÷ 1000 (s. 146).
# Kitap dışı: küp şeker örneği, 2,5 m³ ve 3500 dm³ dışındaki sayılar, 4. bölümün kutuları. 1. ve 2. bölüm Beceri "Birim basamakları" 1. seviyesinin,
# 3. bölüm 2. seviyesinin "▶ Önce izle"si.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_birim.py")).items() if not k.startswith("__")})

# ---------- 1. Koliye kaç kutu sığar? ----------
S, X, Y = 15, 48, 262
A = 10 * S
B1 = svg("Ayrıtı 1 metre olan koli, ayrıtı 1 desimetre olan 1000 kutuyla dolar",
         grup("sira", blok(10, 1, 1, X, Y, S, ALTIN), kayma(0, -50), kayma(0, 0), "iz-gizli")
         + grup("kat", blok(10, 10, 1, X, Y, S, ALTIN), kayma(0, -50), kayma(0, 0), "iz-gizli")
         + grup("dolu", blok(10, 10, 9, X, Y - S, S), kayma(0, -24), kayma(0, 0), "iz-gizli")
         + tel("koli", A, A, A, X, Y)
         + yazi("m-en", X + A / 2, Y + 20, "1 m", EN, 15) + yazi("d-en", X + A / 2, Y + 20, "10 dm", EN, 15, "iz-gizli")
         + yazi("m-yuk", X - 6, Y - A / 2, "1 m", YUK, 15, hiza="end") + yazi("d-yuk", X - 4, Y - A / 2, "10", YUK, 15, "iz-gizli", "end")
         + grup("kutu", blok(1, 1, 1, 318, 120, S, ALTIN) + yazi(None, 328, 142, "1 dm³", ALTIN[0], 15), cls="iz-gizli")
         + yazi("y-m3", 328, 72, "1 m³", ACIK, 17, "iz-gizli")
         + yazi("y-kat", 330, 222, "10 · 10 = 100", SARI, 15, "iz-gizli") + yazi("y-hep", 330, 194, "100 · 10 = 1000", KUP[0], 15, "iz-gizli")
         + yazi("y-for", 200, 26, "1 m³ = 1000 dm³", SARI, 19, "iz-gizli")
         + kay("y-p1", *PB, 290, 246, 330, 290) + kay("y-p2", 290, 246, *PB, 330, 290) + pisi(*PB))
BOLUM1 = {
    "baslik": "Koliye kaç kutu sığar?", "sahne": B1,
    "adimlar": [
        ad("Bu büyük bir koli. Her ayrıtı bir metre. Hacmi bir metreküp.", ac=["y-m3"], vurgu=["koli", "y-m3"]),
        ad("Bu da küçük bir kutu. Her ayrıtı bir desimetre. Hacmi bir desimetreküp.", ac=["kutu"], vurgu=["kutu"]),
        ad("Bir metre on desimetre eder. Demek ki bir kenara on kutu dizilir.", kapa=["m-en", "m-yuk"], ac=["d-en", "d-yuk", "sira"], sinif={"sira": "+b"}, vurgu=["d-en"]),
        ad("Tabana böyle on sıra sığar: on çarpı on, yüz kutu. Bu bir katman.", ac=["kat", "y-kat"], sinif={"kat": "+b"}, vurgu=["y-kat"], yol=["y-p1"]),
        ad("Üst üste on katman sığar: yüz çarpı on, bin kutu.", ac=["dolu", "y-hep"], sinif={"dolu": "+b"}, vurgu=["y-hep"]),
        ad("Bir metreküp, bin desimetreküp. Üç ayrıtı da çarptık, bu yüzden on değil, bin.", ac=["y-for"], vurgu=["y-for"]),
        ad("Akılda kalsın: Hacimde on çarpı on çarpı on, bin.", vurgu=["y-for"]),
        ad("Şimdi sıra sende. Soruyu dikkatle oku.", kapa=["dolu", "kat", "sira", "y-kat", "y-hep", "y-for"], yol=["y-p2"]),
    ],
    "ozet": [2, 3, 4, 5],
    "ara": {"sonra": 4, "soru": "Tabana dizdiğimiz yüz kutu hangisi? Dokun.", "hedef": "kat", "dokun": ["kat", "dolu", "kutu"], "gizle": ["y-kat", "y-hep"]},
    "sor": {"soru": "Koliye yalnız 5 katman kutu dizdik. Kolide kaç kutu var?", "secenekler": ["500", "50"], "dogru": 0,
            "ipucu": "Bir katmanda kaç kutu olduğunu söyleyen cümleyi hatırla."},
}

# ---------- 2. Basamaklar ----------
P0 = (b_ust(0)[0], b_ust(0)[1] - 17)
KONT = ("<path d='M28 190 H92 V234 H28 Z' fill='#d9480f' stroke='#1b2340' stroke-width='2'/><path d='M38 194 V230 M49 194 V230 M60 194 V230 M71 194 V230 M82 194 V230' stroke='#8f2f0a' stroke-width='3'/>")
B2 = svg("Hacim birimleri basamakları: m³, dm³, cm³, mm³",
         basamaklar(["m³", "dm³", "cm³", "mm³"]) + gecis("y-c", "× 1000", CARP) + gecis("y-b", "÷ 1000", BOL)
         + grup("kont", KONT + yazi(None, 60, 256, "konteyner", ACIK, 12), cls="iz-gizli")
         + grup("seker", blok(1, 1, 1, 210, 246, 16, ("#ffffff", "#eef1f8", "#c9d0e2")) + yazi(None, 220, 262, "küp şeker", ACIK, 12), cls="iz-gizli")
         + yazi("y-as", 262, 34, "aşağı: çarp, sayı büyür", CARP, 15, "iz-gizli") + yazi("y-yu", 262, 58, "yukarı: böl, sayı küçülür", BOL, 15, "iz-gizli")
         + hop("i1", 0, 1) + hop("g1", 1, 0) + pisi(*P0))
BOLUM2 = {
    "baslik": "Birim basamakları", "sahne": B2,
    "adimlar": [
        ad("Hacim birimleri büyükten küçüğe dizilir: metreküp, desimetreküp, santimetreküp, milimetreküp.", vurgu=["b0", "b1", "b2", "b3"]),
        ad("Büyük hacme büyük birim: yük konteyneri metreküple. Küçük hacme küçük birim: küp şeker santimetreküple.", ac=["kont", "seker"], vurgu=["kont", "seker"]),
        ad("Bir basamak aşağı iniyorum. Birim küçüldü; aynı yeri doldurmak için daha çok küp gerekir.", yol=["i1"], vurgu=["b1"]),
        ad("Bu yüzden sayı büyür: her basamakta bin ile çarparız.", ac=["y-c1", "y-c2", "y-c3", "y-as"], vurgu=["y-as"]),
        ad("Şimdi yukarı çıkıyorum. Birim büyüdü, daha az küp yeter. Her basamakta bine böleriz.", kapa=["y-c1", "y-c2", "y-c3"], ac=["y-b1", "y-b2", "y-b3", "y-yu"], yol=["g1"], vurgu=["y-yu"]),
        ad("Akılda kalsın: Aşağı inince çarp, yukarı çıkınca böl.", vurgu=["y-as", "y-yu"]),
        ad("Şimdi sıra sende. Birimlerin yerine dikkatle bak.", kapa=["y-b1", "y-b2", "y-b3", "y-as", "y-yu"]),
    ],
    "ozet": [2, 3, 4, 5],
    "ara": {"sonra": 1, "soru": "Küp şekerin hacmini hangi birimle ölçeriz? Dokun.", "hedef": "b2", "dokun": ["b2", "b0", "b1", "b3"], "gizle": ["seker", "kont"]},
    "sor": {"soru": "Bir hacmi mm³'ten cm³'e çevirince yazdığımız sayı ne olur?", "secenekler": ["Büyür", "Küçülür"], "dogru": 1,
            "ipucu": "Pisi'nin basamak değiştirdiği cümleleri hatırla."},
}

# ---------- 3. Virgül üç kez kayar ----------
VX, VY, VA = 110, 178, 56     # ilk rakamın ortası, taban çizgisi, aralık


def rakam(id_, n, t, cls="", renk=ACIK): return yazi(id_, VX + n * VA, VY, t, renk, 46, cls)


def virgul(id_, n, cls=""):
    """Virgül: n. rakamın arkasında (n = 0 ilk rakam)."""
    c = f" class='{cls}'" if cls else ""
    return f"<g id='{id_}'{c} transform='translate({VX + n * VA + VA / 2:.0f} {VY})'><circle cx='0' cy='-2' r='6' fill='{SARI}'/><path d='M6 -2 q0 12 -10 16 q5 -8 -2 -13z' fill='{SARI}'/></g>"


def vhop(id_, a, b):
    x1, x2 = VX + a * VA + VA / 2, VX + b * VA + VA / 2
    return kay(id_, x1, VY, x2, VY, (x1 + x2) / 2, VY + 50)


def vad(s, n, p, **k):
    a = ad(s, **k); a["yol"] = {"n": n, "p": p}; return a


B3 = svg("2,5 · 1000 = 2500: virgül sağa üç kez kayar",
         grup("ok1", yazi(None, 200, 66, "m³ → dm³", ACIK, 19), cls="iz-gizli") + grup("ok2", yazi(None, 200, 66, "dm³ → m³", ACIK, 19), cls="iz-gizli")
         + yazi("y-c", 200, 94, "aşağı: × 1000", CARP, 17, "iz-gizli") + yazi("y-b", 200, 94, "yukarı: ÷ 1000", BOL, 17, "iz-gizli")
         + rakam("r0", 0, "2") + rakam("u0", 0, "3", "iz-gizli") + rakam("r1", 1, "5") + rakam("s1", 2, "0", "iz-gizli", KUP[0]) + rakam("s2", 3, "0", "iz-gizli", KUP[0])
         + virgul("v1", 0) + virgul("v2", 3, "iz-gizli")
         + yazi("y-son", 180, 256, "2,5 m³ = 2500 dm³", SARI, 18, "iz-gizli") + yazi("y-son2", 180, 256, "3500 dm³ = 3,5 m³", SARI, 18, "iz-gizli")
         + vhop("h1", 0, 1) + vhop("h2", 1, 2) + vhop("h3", 2, 3) + vhop("k1", 3, 2) + vhop("k2", 2, 1) + vhop("k3", 1, 0)
         + yazi("soruOrn", 200, 160, "1,2 dm³ = ? cm³", ACIK, 28, "iz-gizli") + pisi(*PB))
BOLUM3 = {
    "baslik": "Virgül üç kez kayar", "sahne": B3,
    "adimlar": [
        ad("İki virgül beş metreküp kaç desimetreküp? Bir basamak aşağı iniyoruz.", ac=["ok1"], vurgu=["ok1"]),
        ad("Aşağı inince bin ile çarparız. Binde üç sıfır var: virgül sağa üç kez kayar.", ac=["y-c"], vurgu=["y-c"]),
        vad("Bir, iki, üç. Boş kalan yerlere sıfır yazarız.", "v1", ["h1", "h2", "h3"], ac=["s1", "s2"]),
        ad("İki bin beş yüz desimetreküp. Birim küçüldü, sayı büyüdü.", ac=["y-son"], kapa=["v1"], vurgu=["y-son"]),
        ad("Şimdi tersi: üç bin beş yüz desimetreküp. Yukarı çıkıyoruz, bine böleriz.", kapa=["r0", "ok1", "y-c", "y-son"], ac=["u0", "ok2", "y-b", "v2"], vurgu=["y-b"]),
        vad("Virgül en sondaydı, sola üç kez kaydı: üç virgül beş metreküp. Sondaki sıfırlar gerekmez.", "v2", ["k1", "k2", "k3"], kapa=["s1", "s2"], ac=["y-son2"]),
        ad("Akılda kalsın: Çarpınca sağa, bölünce sola; hacimde her basamak için üç kez.", vurgu=["y-son2"]),
        ad("Şimdi sıra sende. Yeni bir sayı geliyor.", kapa=["u0", "r1", "v2", "ok2", "y-b", "y-son2"], ac=["soruOrn"]),
    ],
    "ozet": [1, 2, 3, 6],
    "ara": {"sonra": 3, "soru": "Virgülün kaç kez kayacağını hangisi söyler? Dokun.", "hedef": "y-c", "dokun": ["y-c", "r0", "r1", "s1"], "es": {"s2": "s1"}, "gizle": ["y-son"]},
    "sor": {"soru": "1,2 dm³ kaç cm³'tür?", "secenekler": ["1200 cm³", "12 cm³"], "dogru": 0,
            "ipucu": "Virgülün kaç kez kaydığını söyleyen cümleyi hatırla."},
}

# ---------- 4. Önce aynı birim ----------
KX, KY, KA, KB, KC = 70, 226, 200, 60, 40
B4 = svg("Ayrıtları 1 m, 3 dm ve 20 cm olan kutu: önce hepsi dm",
         grup("kutu", kutu_dolu(KA, KB, KC, KX, KY)) + olcu("o-", KA, KB, KC, KX, KY, ("1 m", "3 dm", "20 cm"), size=16) + olcu("d-", KA, KB, KC, KX, KY, ("10 dm", "3 dm", "2 dm"), size=16)
         + yazi("y-kar", 200, 60, "m, dm, cm: birimler karışık", CARP, 17, "iz-gizli") + yazi("y-ayni", 200, 60, "hepsi dm", SARI, 18, "iz-gizli")
         + yazi("y-car", 200, 96, "10 · 3 · 2 = 60 dm³", KUP[0], 20, "iz-gizli")
         + grup("soruOrn", kutu_dolu(90, 45, 135, 130, 244) + olcu("s-", 90, 45, 135, 130, 244, ("2 dm", "1 dm", "30 cm"), cls="", size=16), cls="iz-gizli") + pisi(*PB))
BOLUM4 = {
    "baslik": "Önce aynı birim", "sahne": B4,
    "adimlar": [
        ad("Bu kutunun ayrıtları bir metre, üç desimetre ve yirmi santimetre.", ac=["o-en", "o-boy", "o-yuk"], vurgu=["o-en", "o-boy", "o-yuk"]),
        ad("Birimler karışık. Böyle çarparsak sonuç yanlış çıkar.", ac=["y-kar"], vurgu=["y-kar"]),
        ad("Önce hepsini desimetre yapalım. Bir metre on desimetre, yirmi santimetre iki desimetre.", kapa=["o-en", "o-boy", "o-yuk", "y-kar"], ac=["d-en", "d-boy", "d-yuk", "y-ayni"], vurgu=["d-en", "d-yuk"]),
        ad("Şimdi çarp: on çarpı üç çarpı iki, altmış desimetreküp.", ac=["y-car"], vurgu=["y-car"]),
        ad("Akılda kalsın: Önce aynı birim, sonra çarp.", vurgu=["y-ayni", "y-car"]),
        ad("Şimdi sıra sende. Yeni kutunun ayrıtlarına dikkatle bak.", kapa=["kutu", "d-en", "d-boy", "d-yuk", "y-ayni", "y-car"], ac=["soruOrn"]),
    ],
    "ozet": [1, 2, 3],
    "ara": {"sonra": 2, "soru": "Birimi hiç değişmeyen ayrıt hangisi? Dokun.", "hedef": "d-boy", "dokun": ["d-boy", "d-en", "d-yuk"]},
    "sor": {"soru": "Bu kutunun hacmi kaç dm³'tür?", "secenekler": ["60 dm³", "6 dm³"], "dogru": 1,
            "ipucu": "Birimler karışıkken önce ne yaptığımızı söyleyen cümleyi hatırla."},
}

IZLE = {
    "baslik": "Pisi basamaklarda: hacim birimleri",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Büyük hacimler {büyük|küçük} birimle, küçük hacimler küçük birimle ölçülür."},
            {"i": 3, "c": "Basamakta aşağı inerken {× 1000|× 10}, yukarı çıkarken ÷ 1000."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4],
    "kartlar": {
        "Metreküp": {"bolum": 0, "kadar": 1, "vurgu": ["koli"], "klip": [0, 2]},
        "Hangi Birim Uygun?": {"bolum": 1, "kadar": 2, "vurgu": ["kont", "seker"], "klip": [0, 2]},
        "1\u00a0m³ = 1000\u00a0dm³": {"bolum": 0, "kadar": 6, "vurgu": ["y-for"], "klip": [2, 6]},
        "Hacim Basamakları": {"bolum": 1, "kadar": 4, "vurgu": ["y-as"], "klip": [2, 6]},
        "Büyükten Küçüğe: Çarp": {"bolum": 2, "kadar": 4, "vurgu": ["y-son"], "klip": [0, 4]},
        "Küçükten Büyüğe: Böl": {"bolum": 2, "kadar": 6, "vurgu": ["y-son2"], "klip": [4, 6]},
        "Önce Birimleri Eşitle": {"bolum": 3, "kadar": 4, "vurgu": ["y-car"], "klip": [1, 4]},
    },
}
