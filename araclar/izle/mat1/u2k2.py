# Matematik u2k2 — Prizma ve Açınımı · İzle verisi ("Pisi gösteriyor"; 10 Aralık 2026)
# Sözler u2k2 kavram kartlarıyla birebir: dikdörtgenler prizması, yüz-ayrıt-köşe, 6-12-8 (s. 128; 6-12-8 sayıları EBA 6. sınıf, konu dosyasındaki karar),
# karşılıklı yüzler eş, 3 çift eş yüz, eş yüzler aynı renk (s. 128), kes düz aç, yüzey açınımı (s. 125–128), birden fazla açınım (s. 128),
# açınım kapanır mı: 6 yüz, eşler karşılıklı, binme yok; aralarında tek yüz olan iki yüz karşılıklı gelir (s. 127–128).
# Kitap dışı görsel dil: yüzlerin kutudan açınıma kayması (afin geçiş), yüzü karşısına kaydırarak eşliği göstermek. Ölçüler kitap dışı.
# 2. ve 3. bölüm Beceri Atölyesi "Üç çift yüz" becerisinde "▶ Önce izle" olarak da oynar (ders.json → beceriler yuzey.izle).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_t2.py")).items() if not k.startswith("__")})

PB = (370, 268)
A, B, C = 120, 60, 70          # kutu: en, boy (derinlik), yükseklik (piksel)
D = B / 2
KX, KY = 46, 222               # kutunun ön-alt-sol köşesi
SR, SM, SP = YUZ               # sarı (üst-alt), mavi (ön-arka), pembe (sağ-sol)


def kutu_m(ad, x=KX, y=KY):
    """Kutu üzerindeki yüzün matrisi (birim kare → eğik izdüşümde yüz)."""
    return {"on": mat(A, 0, 0, -C, x, y), "arka": mat(A, 0, 0, -C, x + D, y - D),
            "ust": mat(A, 0, D, -D, x, y - C), "alt": mat(A, 0, D, -D, x, y),
            "sag": mat(D, -D, 0, -C, x + A, y), "sol": mat(D, -D, 0, -C, x, y)}[ad]


def hac_m(ad, nx, ny, k):
    """Haç açınım: üst, ön, alt, arka alt alta; ön'ün solunda sol, sağında sağ. (nx, ny) üst yüzün sol-üst köşesi, k ölçek."""
    a, b, c = A * k, B * k, C * k
    return {"on": mat(a, 0, 0, -c, nx, ny + b + c), "ust": mat(a, 0, 0, -b, nx, ny + b), "alt": mat(a, 0, 0, b, nx, ny + b + c),
            "arka": mat(a, 0, 0, c, nx, ny + 2 * b + c), "sol": mat(-b, 0, 0, -c, nx, ny + b + c), "sag": mat(b, 0, 0, -c, nx + a, ny + b + c)}[ad]


def serit_m(ad, nx, ny, k):
    """1-4-1 açınım: sol, ön, sağ, arka yan yana; üst ön'ün üstünde, alt altında. (nx, ny) sol yüzün sol kenarı, üst yüzün üst kenarı."""
    a, b, c = A * k, B * k, C * k
    y = ny + b + c
    return {"sol": mat(-b, 0, 0, -c, nx + b, y), "on": mat(a, 0, 0, -c, nx + b, y), "sag": mat(b, 0, 0, -c, nx + b + a, y),
            "arka": mat(-a, 0, 0, -c, nx + 2 * b + 2 * a, y), "ust": mat(a, 0, 0, -b, nx + b, ny + b), "alt": mat(a, 0, 0, b, nx + b, y)}[ad]


RENK = {"on": SM, "arka": SM, "ust": SR, "alt": SR, "sag": SP, "sol": SP}
GIZLI_ONCE = ["arka", "alt", "sol"]          # arkada kalan yüzler önce çizilir
GORUNEN = ["on", "ust", "sag"]


def kutu_yuzleri(id_, hedef, cls=""):
    """Altı yüz: kutudan (a) açınıma (b). hedef(ad) → b matrisi."""
    c = f" class='{cls}'" if cls else ""
    return f"<g id='{id_}'{c}>" + "".join(afin(f"{id_}-{ad}", kutu_m(ad), hedef(ad), RENK[ad]) for ad in GIZLI_ONCE + GORUNEN) + "</g>"


def kutu_cizgi(id_="cizgi", x=KX, y=KY, cls=""):
    c = f" class='{cls}'" if cls else ""
    return (f"<g id='{id_}'{c}><path d='M{x + D:.0f} {y - D:.0f} H{x + A + D:.0f} M{x + D:.0f} {y - D:.0f} V{y - C - D:.0f} M{x + D:.0f} {y - D:.0f} L{x} {y}' "
            f"stroke='{SOLUK}' stroke-width='1.5' stroke-dasharray='4 3' fill='none'/>"
            f"<path d='M{x} {y} H{x + A} V{y - C} H{x} Z M{x} {y - C} L{x + D:.0f} {y - C - D:.0f} H{x + A + D:.0f} L{x + A} {y - C} "
            f"M{x + A + D:.0f} {y - C - D:.0f} V{y - D:.0f} L{x + A} {y}' stroke='{ACIK}' stroke-width='2' fill='none' stroke-linejoin='round'/></g>")


def kutu_statik(x=KX, y=KY, id_="kutu", renkli=True, k=1.0, cls=""):
    """Duran kutu (renkli yüzler + çizgiler), ölçekli."""
    a, b, c_ = A * k, B * k, C * k; d = b / 2
    on = [(x, y), (x + a, y), (x + a, y - c_), (x, y - c_)]
    ust = [(x, y - c_), (x + a, y - c_), (x + a + d, y - c_ - d), (x + d, y - c_ - d)]
    sag = [(x + a, y), (x + a + d, y - d), (x + a + d, y - c_ - d), (x + a, y - c_)]
    r = (SM, SR, SP) if renkli else ("#33406e", "#3f4f86", "#283258")
    cl = f" class='{cls}'" if cls else ""
    return f"<g id='{id_}'{cl}>" + poly(on, r[0], ACIK, 2) + poly(ust, r[1], ACIK, 2) + poly(sag, r[2], ACIK, 2) + "</g>"


# ---------- 1. bölüm: Dikdörtgenler prizması: yüz, ayrıt, köşe ----------
X0, Y0 = 120, 226
def nokta(id_, x, y):
    return f"<g id='{id_}' data-tik='1'><circle cx='{x:.0f}' cy='{y:.0f}' r='16' fill='#ffffff' fill-opacity='0.01'/><circle cx='{x:.0f}' cy='{y:.0f}' r='7' fill='{SARI}' stroke='#1b2340' stroke-width='2'/></g>"


B1 = svg("Dikdörtgenler prizması: yüz, ayrıt, köşe",
         kutu_statik(X0, Y0, "kutu", renkli=False)
         + f"<g id='f-on' class='iz-gizli'>{poly([(X0, Y0), (X0 + A, Y0), (X0 + A, Y0 - C), (X0, Y0 - C)], '#6fb3ff', ACIK, 2, ' fill-opacity=' + chr(39) + '0.55' + chr(39))}</g>"
         + kutu_cizgi("gizliC", X0, Y0)
         + f"<line id='y-ayrit' class='iz-gizli' x1='{X0 + A}' y1='{Y0}' x2='{X0 + A}' y2='{Y0 - C}' stroke='{SARI}' stroke-width='6' stroke-linecap='round'/>"
         + f"<circle id='y-kose' class='iz-gizli' cx='{X0 + A + D:.0f}' cy='{Y0 - C - D:.0f}' r='7' fill='{SARI}' stroke='#1b2340' stroke-width='2'/>"
         + yazi("e-yuz", X0 + A / 2, Y0 + 22, "yüz", "#6fb3ff", 14, "iz-gizli") + yazi("e-ayrit", X0 + A - 8, Y0 - C / 2 + 5, "ayrıt", SARI, 14, "iz-gizli", "end")
         + yazi("e-kose", X0 + A + D + 12, Y0 - C - D - 6, "köşe", SARI, 14, "iz-gizli", "start")
         + yazi("y-say", 200, 40, "6 yüz · 12 ayrıt · 8 köşe", SARI, 18, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + nokta("q-yuz", X0 + A / 2, Y0 - C / 2) + nokta("q-ayrit", X0 + A / 2, Y0 - C)
         + nokta("q-kose", X0, Y0) + "</g>"
         + kay("y-p1", *PB, 330, 226, 390, 290) + kay("y-p2", 330, 226, *PB, 390, 290)
         + pisi(*PB))

BOLUM1 = {
    "baslik": "Yüz, ayrıt, köşe",
    "sahne": B1,
    "adimlar": [
        ad("Merhaba, ben Pisi! Ayakkabı kutusunu düşün. Altı yüzünün hepsi dikdörtgen. Böyle cisme dikdörtgenler prizması denir.", vurgu=["kutu"]),
        ad("Prizmanın düz yüzeylerine yüz denir. İşte ön yüzü.", vurgu=["f-on"], ac=["f-on", "e-yuz"]),
        ad("İki yüzün birleştiği çizgiye ayrıt denir.", kapa=["f-on"], ac=["y-ayrit", "e-ayrit"], vurgu=["y-ayrit"], yol=["y-p1"]),
        ad("Ayrıtların buluştuğu noktaya köşe denir.", ac=["y-kose", "e-kose"], vurgu=["y-kose"]),
        ad("Dikdörtgenler prizmasının altı yüzü, on iki ayrıtı ve sekiz köşesi vardır.", ac=["y-say"], vurgu=["y-say"]),
        ad("Akılda kalsın: Altı yüz, on iki ayrıt, sekiz köşe.", vurgu=["kutu"]),
        ad("Şimdi sıra sende. Kutunun üstündeki üç sarı noktaya dikkatle bak.", kapa=["y-ayrit", "y-kose", "y-say"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 2, 3],
    "ara": {"sonra": 3, "soru": "Sarı işaretlerden hangisi köşeyi gösteriyor? Dokun.", "hedef": "y-kose", "dokun": ["y-kose", "y-ayrit"]},
    "sor": {"soru": "Bir ayrıtın ortasında duran sarı noktaya dokun.", "hedef": "q-ayrit", "ad": "ön yüzün üst ayrıtındaki nokta",
            "ipucu": "Ayrıtın ne olduğunu söyleyen cümleyi hatırla."},
}

# ---------- 2. bölüm: Karşılıklı yüzler eş ----------
B2 = svg("Karşılıklı yüzler eştir: 3 çift eş yüz",
         f"<g id='hedefler'>{poly([(KX + D, KY - D), (KX + A + D, KY - D), (KX + A + D, KY - C - D), (KX + D, KY - C - D)], 'none', SOLUK, 1.5, ' stroke-dasharray=' + chr(39) + '4 3' + chr(39))}</g>"
         + kutu_statik(KX, KY, "kutu")
         + kutu_cizgi("cizgi", KX, KY)
         + afin("kOn", kutu_m("on"), kutu_m("arka"), SM, "iz-gizli", 2, " fill-opacity='0.7'") + afin("kUst", kutu_m("ust"), kutu_m("alt"), SR, "iz-gizli", 2, " fill-opacity='0.7'") + afin("kSag", kutu_m("sag"), kutu_m("sol"), SP, "iz-gizli", 2, " fill-opacity='0.7'")
         + yazi("y-on", 300, 80, "ön = arka", SM, 16, "iz-gizli") + yazi("y-ust", 300, 112, "üst = alt", SR, 16, "iz-gizli") + yazi("y-sag", 300, 144, "sağ = sol", SP, 16, "iz-gizli")
         + yazi("y-cift", 300, 186, "6 yüz = 3 çift eş yüz", SARI, 15, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, KX + A + D / 2, KY - C / 2 - D / 2 + 4, "12", "#1b2340", 13) + yazi(None, KX + A + D / 2, KY - C / 2 - D / 2 + 18, "cm²", "#1b2340", 10) + "</g>"
         + kay("y-p1", *PB, 360, 230, 395, 260) + pisi(*PB))
BOLUM2 = {
    "baslik": "Karşılıklı yüzler eş",
    "sahne": B2,
    "adimlar": [
        ad("Kutunun karşılıklı duran iki yüzü birbirine eştir. Bakalım!", vurgu=["kutu"]),
        ad("Ön yüzü arkaya kaydıralım. Arka yüzün yerine tam oturdu: ön ile arka eş.", ac=["kOn", "y-on"], sinif={"kOn": "+b"}),
        ad("Üst yüzü aşağı indirelim: üst ile alt da eş.", kapa=["kOn"], ac=["kUst", "y-ust"], sinif={"kUst": "+b"}),
        ad("Sağ yüzü sola kaydıralım: sağ ile sol da eş.", kapa=["kUst"], ac=["kSag", "y-sag"], sinif={"kSag": "+b"}),
        ad("Altı yüz, üç çift eş yüz eder. Eş yüzleri aynı renkle boyarız.", kapa=["kSag"], ac=["y-cift"], vurgu=["y-cift"]),
        ad("Akılda kalsın: Karşılıklı yüzler eş, üç çift eş yüz.", vurgu=["y-on", "y-ust", "y-sag"]),
        ad("Şimdi sıra sende. Sağ yüzün üstüne alanını yazdık.", kapa=["kOn", "kUst", "kSag", "y-cift"], ac=["soruOrn"], yol=["y-p1"]),
    ],
    "ozet": [1, 3, 4],
    "sor": {"soru": "Sağ yüzünün alanı 12 cm² olan kutunun sol yüzünün alanı kaç cm²?", "secenekler": ["12 cm²", "24 cm²"], "dogru": 0,
            "ipucu": "Karşılıklı yüzlerden söz eden cümleyi hatırla."},
}

# ---------- 3. bölüm: Kes, düz aç: yüzey açınımı ----------
HX, HY, HK = 214, 22, 0.8
hac = lambda ad: hac_m(ad, HX, HY, HK)
KESIK = [((KX + A, KY - C), (KX + A + D, KY - C - D)), ((KX + D, KY - C - D), (KX + A + D, KY - C - D)), ((KX, KY - C), (KX + D, KY - C - D)),
         ((KX + A + D, KY - C - D), (KX + A + D, KY - D)), ((KX + A, KY), (KX + A + D, KY - D))]
B3 = svg("Kutuyu kesip düz açınca yüzey açınımı çıkar",
         kutu_yuzleri("kutu", hac) + kutu_cizgi("cizgi", KX, KY)
         + "<g id='y-kes' class='iz-gizli'>" + "".join(f"<line x1='{a[0]:.0f}' y1='{a[1]:.0f}' x2='{b[0]:.0f}' y2='{b[1]:.0f}' stroke='{SARI}' stroke-width='4' stroke-dasharray='7 5' stroke-linecap='round'/>" for a, b in KESIK) + "</g>"
         + f"<g id='y-esler' class='iz-gizli'><rect x='{HX - 3}' y='{HY + 48 - 3}' width='102' height='62' rx='4' fill='none' stroke='{SARI}' stroke-width='4' stroke-dasharray='8 5'/>"
         + f"<rect x='{HX - 3}' y='{HY + 152 - 3}' width='102' height='62' rx='4' fill='none' stroke='{SARI}' stroke-width='4' stroke-dasharray='8 5'/></g>"
         + yazi("e-acinim", 106, 70, "yüzey açınımı", SARI, 15, "iz-gizli") + yazi("y-alti", 106, 96, "6 dikdörtgen", SARI, 15, "iz-gizli")
         + kay("y-p1", *PB, 100, 270, 240, 300) + pisi(*PB))

BOLUM3 = {
    "baslik": "Kes, düz aç",
    "sahne": B3,
    "adimlar": [
        ad("Kutuyu bazı ayrıtlarından keselim. Sarı çizgiler kesilecek ayrıtlardan bazılarını gösteriyor.", ac=["y-kes"], vurgu=["y-kes"]),
        ad("Şimdi kutuyu düz açalım.", kapa=["y-kes", "cizgi"], sinif={"kutu": "+b"}, yol=["y-p1"]),
        ad("Düz açınca altı dikdörtgen çıktı. Buna yüzey açınımı denir.", ac=["e-acinim", "y-alti"], vurgu=["kutu"]),
        ad("Eş yüzler aynı renkte: ön ile arka, üst ile alt, sağ ile sol.", ac=["y-esler"], vurgu=["y-esler"]),
        ad("Kutuyu açınca yüzler kaybolmaz: kutunun bütün yüzleri açınımda yan yana durur.", kapa=["y-esler"], vurgu=["kutu"]),
        ad("Akılda kalsın: Kes, düz aç. Altı dikdörtgen.", vurgu=["y-alti"]),
        ad("Şimdi sıra sende."),
    ],
    "ozet": [1, 2, 5],
    "sor": {"soru": "Açınımı elde etmek için kutuyu nereden keseriz?", "secenekler": ["Yüzlerinin ortasından", "Bazı ayrıtlarından"], "dogru": 1,
            "ipucu": "Kesilecek yerleri gösteren sarı çizgilerden söz eden cümleyi hatırla."},
}

# ---------- 4. bölüm: Kapat ve başka açınım ----------
SX, SY, SK = 136, 84, 0.7
ser = lambda ad: serit_m(ad, SX, SY, SK)
B4 = svg("Bir kutunun birden fazla açınımı vardır",
         kutu_yuzleri("kutu", hac) + kutu_yuzleri("kutu2", ser, "iz-gizli")
         + yazi("y-bicim", 180, 268, "Biçim değişti, yüzler aynı", SARI, 14, "iz-gizli")
         + kay("y-p1", *PB, 60, 60, 300, 40) + kay("y-p2", 60, 60, *PB, 60, 280)
         + pisi(*PB))

BOLUM4 = {
    "baslik": "Başka bir açınım",
    "sahne": B4,
    "adimlar": [
        ad("Kutuyu bir kez daha açalım.", sinif={"kutu": "+b"}, yol=["y-p1"]),
        ad("Açınımı geri katlayınca kutu yeniden kapanır.", sinif={"kutu": "-b"}),
        ad("Şimdi kutuyu başka ayrıtlarından keselim. Başka bir açınım çıkar.", kapa=["kutu"], ac=["kutu2"], sinif={"kutu2": "+b"}),
        ad("Biçim değişti, ama yüzler aynı: yine altı dikdörtgen, yine üç çift eş yüz.", ac=["y-bicim"], vurgu=["kutu2"]),
        ad("Yani bir kutunun birden fazla açınımı vardır.", vurgu=["kutu2"]),
        ad("Akılda kalsın: Biçim değişir, yüzler aynı kalır.", vurgu=["y-bicim"]),
        ad("Şimdi sıra sende.", yol=["y-p2"]),
    ],
    "ozet": [2, 3, 5],
    "sor": {"soru": "Can'ın açınımında 2 sarı yüz var. Deniz aynı kutuyu başka ayrıtlarından kesip açtı. Deniz'in açınımında kaç sarı yüz olur?", "secenekler": ["2", "4"], "dogru": 0,
            "ipucu": "Açınımın biçimi değişince neyin aynı kaldığını söyleyen cümleyi hatırla."},
}


# ---------- 5. bölüm: Açınım kapanır mı? ----------
def kare(id_, x, y, w, h, renk, no, cls=""):
    c = f" class='{cls}'" if cls else ""
    return (f"<g id='{id_}'{c}><rect x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{h:.0f}' fill='{renk}' stroke='#1b2340' stroke-width='1.8'/>"
            + yazi(None, x + w / 2, y + h / 2 + 5, str(no), "#1b2340", 14) + "</g>")


a5, b5, c5 = 56, 34, 40          # şerit açınım: 1 (a×c), 2 (b×c), 3 (a×c), 4 (b×c); 5 ve 6 ikinin üstünde ve altında (b×a)
N1X, N1Y = 26, 96
net1 = (kare("n1", N1X, N1Y, a5, c5, SM, 1) + kare("n2", N1X + a5, N1Y, b5, c5, SP, 2) + kare("n3", N1X + a5 + b5, N1Y, a5, c5, SM, 3)
        + kare("n4", N1X + 2 * a5 + b5, N1Y, b5, c5, SP, 4) + kare("n5", N1X + a5, N1Y - a5, b5, a5, SR, 5) + kare("n6", N1X + a5, N1Y + c5, b5, a5, SR, 6))
kars = ("<g id='y-kars' class='iz-gizli'>" + yazi(None, 300, 110, "1 ↔ 3", SARI, 18) + yazi(None, 300, 138, "2 ↔ 4", SARI, 18)
        + yazi(None, 300, 160, "karşılıklı gelir", SARI, 12) + "</g>")
s = 30
net2 = "<g id='net2' class='iz-gizli'>" + "".join(kare(f"m{i}", 228 + i * s, 210, s, s, TEAL, i + 1) for i in range(5)) + kare("m6", 228 + 2 * s, 210 - s, s, s, TEAL, 6) + "</g>"
binme = (f"<g id='y-bin' class='iz-gizli'><rect x='226' y='208' width='{s + 4}' height='{s + 4}' fill='none' stroke='#ff6b6b' stroke-width='4'/>"
         f"<rect x='{226 + 4 * s}' y='208' width='{s + 4}' height='{s + 4}' fill='none' stroke='#ff6b6b' stroke-width='4'/>"
         + yazi(None, 228 + 2.5 * s, 266, "1 ile 5 üst üste biner", "#ff8f8f", 13) + "</g>")
# soru: geçerli açınım, gösterilenden farklı yerleşim (üst kapak 2. yüzde, alt kapak 4. yüzde)
q = 0.45
qa, qb, qc = A * q, B * q, C * q
QX, QY = 120, 120
qnet = ("<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 50, "Yeni açınım", "#c9d3f2", 13)
        + kare("o1", QX, QY, qb, qc, SP, "") + kare("o2", QX + qb, QY, qa, qc, SM, "") + kare("o3", QX + qb + qa, QY, qb, qc, SP, "")
        + kare("o4", QX + 2 * qb + qa, QY, qa, qc, SM, "") + kare("o5", QX + qb, QY - qb, qa, qb, SR, "") + kare("o6", QX + 2 * qb + qa, QY + qc, qa, qb, SR, "") + "</g>")
B5 = svg("Açınım kapanır mı? 6 yüz, eşler karşılıklı, binme yok",
         f"<g id='net1'>{net1}</g>" + kars + net2 + binme
         + yazi("y-sart", 200, 291, "6 yüz · eşler karşılıklı · binme yok", SARI, 13, "iz-gizli")
         + qnet + kay("y-p1", *PB, 370, 70, 395, 180) + kay("y-p2", 370, 70, *PB, 395, 180) + pisi(*PB))

BOLUM5 = {
    "baslik": "Açınım kapanır mı?",
    "sahne": B5,
    "adimlar": [
        ad("Her açınım kapanıp kutu olur mu? Üç şarta bakarız.", vurgu=["net1"]),
        ad("Birinci şart: altı yüz olmalı. Bu açınımda altı yüz var.", vurgu=["net1"]),
        ad("Bir sırada aralarında tek yüz varsa, kapanınca karşılıklı gelirler: bir ile üç, iki ile dört.", ac=["y-kars"], vurgu=["n1", "n3"]),
        ad("İkinci şart: eş yüzler karşılıklı gelmeli. Bir ile üç aynı büyüklükte, iki ile dört de.", vurgu=["n2", "n4"]),
        ad("Üçüncü şart: hiçbir yüz başka bir yüzün üstüne binmemeli. Bu açınımda beş yüz yan yana.", ac=["net2"], vurgu=["net2"], yol=["y-p1"]),
        ad("Katlayınca bir ile beş üst üste biner. Bu açınım kapanmaz.", ac=["y-bin"], vurgu=["y-bin"]),
        ad("Akılda kalsın: Altı yüz, eşler karşılıklı, binme yok.", ac=["y-sart"], vurgu=["y-sart"]),
        ad("Şimdi sıra sende. Yeni açınıma dikkatle bak.", kapa=["net1", "y-kars", "net2", "y-bin", "y-sart"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [2, 5, 6],
    "ara": {"sonra": 5, "soru": "Kapanınca kutu olan açınım hangisi? Dokun.", "hedef": "net1", "dokun": ["net1", "net2"], "gizle": ["y-bin", "y-kars"]},
    "sor": {"soru": "Bu açınım kapanınca bir kutu olur mu?", "secenekler": ["Olmaz, iki yüz üst üste biner.", "Olur, kapanınca kutu olur."], "dogru": 1,
            "ipucu": "Üç şartı söyleyen cümleyi hatırla: yüz sayısı, eş yüzler, binme."},
}

IZLE = {
    "baslik": "Pisi gösteriyor: prizma ve açınımı",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 4, "c": "Bir kutunun {birden fazla|yalnız bir} açınımı olabilir."},
            {"i": 5, "c": "Açınım kapanınca eş yüzler {karşılıklı|yan yana} gelmeli, yüzler üst üste binmemeli."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4, BOLUM5],
    "kartlar": {
        "Dikdörtgenler Prizması": {"bolum": 0, "kadar": 1, "vurgu": ["kutu"], "klip": [0, 1]},
        "Yüz, Ayrıt, Köşe": {"bolum": 0, "kadar": 4, "vurgu": ["y-ayrit", "y-kose"], "klip": [1, 5]},
        "Karşılıklı Yüzler Eştir": {"bolum": 1, "kadar": 3, "vurgu": ["kSag", "y-on", "y-ust", "y-sag"], "klip": [1, 5]},
        "Yüzey Açınımı": {"bolum": 2, "kadar": 3, "vurgu": ["kutu"], "klip": [0, 3]},
        "Birden Fazla Açınım": {"bolum": 3, "kadar": 4, "vurgu": ["kutu2"], "klip": [2, 5]},
        "Açınım Kapanır mı?": {"bolum": 4, "kadar": 6, "vurgu": ["net2", "y-bin"], "klip": [2, 7]},
    },
}
