# Matematik u1k6 — Tam Sayılarla Toplama ve Çıkarma · İzle verisi ("Pisi çözüyor"; 6 Aralık 2026)
# Matematik'te anlatım kitaba bağlı değildir (hibrit yaklaşım, ela-ders-defteri bölüm 8): sözler Beceri Atölyesi'ndeki Pisi'nin kural kartıyla
# birebir (★ İşaret sayının parçasıdır, işaretsiz sayı artıdır · 1 Çıkarma varsa toplamaya çevir · 2 İşaretler aynıysa topla, işareti koru ·
# 3 İşaretler farklıysa işaretsiz bak, büyükten küçüğü çıkar, büyüğün işaretini koy). Kural ve örnekler u1k6 konusundaki kitap kurallarıyla aynı
# (s. 65, 66, 69); örnek sayılar kitap dışı. Bu bölümler Beceri Atölyesi'nde "▶ Önce izle" ve "Önce birlikte bakalım" olarak da oynar
# (ders.json → beceri.izle).
# Pisi sahnenin içinde hareket eder (kapsülü yapıştırır, okla aşağı iner, sayı doğrusunda zıplar): kök svg'de data-robot='ic' → köşedeki robot gizli.
# Kitap dışı görsel dil: "sayı kapsülü" (işaret sayıya yapışık) ve soluk "gizli artı" Beceri Atölyesi'ndeki gösterimle aynı.

NEG, POS, ZER, OPC, SOLUK = "#6fb3ff", "#ffa26b", "#f2c14e", "#e6ebf7", "#9aa6c8"
FONT = "font-family='Lexend, Baloo 2, sans-serif' font-weight='800'"
LY, PY = 262, 237          # sayı doğrusu çizgisi ve Pisi'nin merkez yüksekliği
M = "−"                    # gerçek eksi (U+2212)


def X(v):
    return 200 + 18 * v


def renk(v):
    return NEG if v < 0 else POS if v > 0 else ZER


def yazi(id_, x, y, t, fill, size=34, cls="", ek=""):
    i = f" id='{id_}'" if id_ else ""
    c = f" class='{cls}'" if cls else ""
    return f"<text{i}{c} x='{x:.0f}' y='{y:.0f}' text-anchor='middle' {FONT} font-size='{size}' fill='{fill}'{ek}>{t}</text>"


def sayi(pre, cx, base, v, size=34, par=False, gizli_arti=False, arti_acik=False, kap=None):
    """İşaret + rakam (+ parantez). kap: None (kapsül yok) / 'gizli' / 'acik'. Kimlikler: k<pre> kapsül, <pre>-i işaret, <pre>-n rakam."""
    cw, r = .6 * size, renk(v)
    isaretli = v < 0 or gizli_arti or arti_acik
    yarim = cw + (.32 * size if par else 0) + .42 * size
    s = ""
    if kap:
        s += (f"<rect id='k{pre}'{'' if kap == 'acik' else ' class=' + chr(39) + 'iz-gizli' + chr(39)} x='{cx - yarim:.0f}' y='{base - .95 * size:.0f}' "
              f"width='{2 * yarim:.0f}' height='{1.3 * size:.0f}' rx='{.62 * size:.0f}' fill='{r}' fill-opacity='.16' stroke='{r}' stroke-width='2.5'/>")
    if par:
        s += yazi(None, cx - cw - .12 * size, base, "(", r, size) + yazi(None, cx + cw + .12 * size, base, ")", r, size)
    if v < 0:
        s += yazi(f"{pre}-i", cx - cw / 2, base, M, r, size)
    elif arti_acik:
        s += yazi(f"{pre}-i", cx - cw / 2, base, "+", r, size)
    elif gizli_arti:
        s += yazi(f"{pre}-i", cx - cw / 2, base, "+", SOLUK, size, "iz-gizli")
    s += yazi(f"{pre}-n", cx + cw / 2 if isaretli else cx, base, str(abs(v)), r, size)
    return s


def kapsul(id_, cx, base, v, size=28, par=False):
    """Görünür kapsül (sonuç): tek grup, vurgulanınca parlar."""
    return f"<g id='{id_}'>" + sayi(id_ + "s", cx, base, v, size, par=par, kap="acik") + "</g>"


def op(id_, x, base, t, size=34, fill=OPC):
    return yazi(id_, x, base, "−" if t == "-" else t, fill, size)


def tik(id_, x, base, w, ic, size=34):
    """Dokunulabilir öge (bölüm sorusu): görünmez dokunma alanı + içerik."""
    return (f"<g id='{id_}' data-tik='1'><rect x='{x - w / 2:.0f}' y='{base - size:.0f}' width='{w:.0f}' height='{size * 1.3:.0f}' rx='8' "
            f"fill='#ffffff' fill-opacity='0'/>{ic}</g>")


def dogru(noktalar=()):
    """Sayı doğrusu −9 … 9 (sıfır altın; eksiler mavi, artılar turuncu). noktalar: [(id, v)] başta gizli."""
    s = (f"<g id='sd'><line x1='{X(-9) - 16}' y1='{LY}' x2='{X(9) + 16}' y2='{LY}' stroke='#c9d3f2' stroke-width='3' stroke-linecap='round'/>"
         f"<path d='M{X(-9) - 22},{LY} l9,-6 v12 z M{X(9) + 22},{LY} l-9,-6 v12 z' fill='#c9d3f2'/>")
    for v in range(-9, 10):
        c = ZER if v == 0 else "#c9d3f2"
        s += f"<line x1='{X(v)}' y1='{LY - 6}' x2='{X(v)}' y2='{LY + 6}' stroke='{c}' stroke-width='{3 if v == 0 else 2}'/>"
        lc = ZER if v == 0 else "#9fc8ff" if v < 0 else "#ffc39e"
        s += f"<text x='{X(v)}' y='{LY + 21}' text-anchor='middle' {FONT} font-size='10' fill='{lc}'>{M + str(-v) if v < 0 else v}</text>"
    s += "</g>"
    for id_, v in noktalar:
        s += f"<circle id='{id_}' class='iz-gizli' cx='{X(v)}' cy='{LY}' r='6.5' fill='{renk(v)}' stroke='#1b2340' stroke-width='2'/>"
    return s


# Pisi (ders.json bot.svg'nin içi, 64×64 → ≈34 px; merkez 0,0)
PISI_IC = ("<circle cx='32' cy='32' r='32' fill='#1f9e8f'/><path d='M14 30 L12 10 L27 21z M50 30 L52 10 L37 21z' fill='#f2a65a'/>"
           "<path d='M15.5 26 L14.5 14 L23.5 21z M48.5 26 L49.5 14 L40.5 21z' fill='#ffd7b0'/><ellipse cx='32' cy='36' rx='20' ry='18' fill='#f2a65a'/>"
           "<path d='M24 20 q2 4 0 7 M32 18 v7 M40 20 q-2 4 0 7' stroke='#d9803a' stroke-width='2.2' fill='none' stroke-linecap='round'/>"
           "<ellipse cx='32' cy='43' rx='11' ry='8' fill='#fff3e6'/><circle cx='24.5' cy='34' r='4.6' fill='#fff'/><circle cx='39.5' cy='34' r='4.6' fill='#fff'/>"
           "<circle cx='25.3' cy='34.6' r='2.6' fill='#16302c'/><circle cx='38.7' cy='34.6' r='2.6' fill='#16302c'/><circle cx='26.1' cy='33.6' r='.9' fill='#fff'/>"
           "<circle cx='39.5' cy='33.6' r='.9' fill='#fff'/><path d='M29.8 40 h4.4 l-2.2 2.6z' fill='#e8590c'/>"
           "<path d='M32 42.6 v2 M32 44.6 q-3 2.4 -5.5 .6 M32 44.6 q3 2.4 5.5 .6' stroke='#16302c' stroke-width='1.4' fill='none' stroke-linecap='round'/>"
           "<path d='M8 40 h11 M8 44 h11 M45 40 h11 M45 44 h11' stroke='#fff3e6' stroke-width='1.3' stroke-linecap='round'/>")


def pisi(x, y):
    return f"<g id='pisi' transform='translate({x:.0f} {y:.0f})'><g transform='translate(-17 -17) scale(.53)'>{PISI_IC}</g></g>"


def zipla(id_, a, b):
    """Sayı doğrusunda a'dan b'ye birim birim zıplama yolu (görünmez)."""
    d, adim = f"M{X(a)},{PY}", 1 if b > a else -1
    for v in range(a, b, adim):
        n = v + adim
        d += f" Q{(X(v) + X(n)) / 2:.0f},{PY - 24} {X(n)},{PY}"
    return f"<path id='{id_}' d='{d}' fill='none' stroke='none'/>"


def kay(id_, x1, y1, x2, y2, cx=None, cy=None):
    """Pisi'nin süzülme yolu (görünmez, tek eğri)."""
    cx = (x1 + x2) / 2 if cx is None else cx
    cy = (y1 + y2) / 2 if cy is None else cy
    return f"<path id='{id_}' d='M{x1:.0f},{y1:.0f} Q{cx:.0f},{cy:.0f} {x2:.0f},{y2:.0f}' fill='none' stroke='none'/>"


def svg(etiket, ic):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{etiket}' data-robot='ic'>"
            "<rect width='400' height='300' rx='22' fill='#1b2340'/>" + ic + "</svg>")


def ad(s, **k):
    a = {"s": s}
    for x in ("ac", "kapa", "vurgu"):
        if k.get(x): a[x] = list(k[x])
    if k.get("sinif"): a["sinif"] = k["sinif"]
    if k.get("yol"): a["yol"] = {"n": "pisi", "p": list(k["yol"])}
    return a


# ---------- 1. bölüm: İşaret sayının parçası (−4 − 5) ----------
B1 = svg("Eksi dört eksi beş: sayının işareti ve işlem işareti",
         sayi("a", 130, 68, -4, kap="gizli") + op("op1", 200, 68, "-") + sayi("b", 262, 68, 5)
         + yazi("y-isr", 130, 24, "sayının işareti", NEG, 13, "iz-gizli")
         + yazi("y-op", 200, 104, "işlem işareti", OPC, 13, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 128, "Yeni işlem", "#c9d3f2", 12)
         + tik("q-8", 120, 166, 34, yazi(None, 120, 166, "8", POS))
         + tik("q-op", 172, 166, 34, op(None, 172, 166, "-"))
         + yazi(None, 228, 166, "(", NEG) + tik("q-isr", 246, 166, 28, yazi(None, 246, 166, M, NEG)) + yazi(None, 267, 166, "3", NEG) + yazi(None, 284, 166, ")", NEG)
         + "</g>"
         + dogru([("d-m4", -4)])
         + kay("y-p1", 200, PY, 78, 58, 96, 170) + kay("y-p2a", 78, 58, X(0), PY, 70, 200) + zipla("y-p2b", 0, -4)
         + pisi(X(0), PY))

BOLUM1 = {
    "baslik": "İşaret sayının parçası",
    "sahne": B1,
    "adimlar": [
        ad("Bu işleme bak: eksi dört eksi beş. İçinde iki tane eksi var. İkisi aynı işi mi yapıyor?", vurgu=["a-i", "op1"]),
        ad("Sayının hemen önündeki işaret, o sayının parçasıdır. Pisi eksiyi dörde yapıştırıyor: eksi dört.", yol=["y-p1"], ac=["ka", "y-isr"], vurgu=["ka"]),
        ad("Artık eksi dört tek bir sayı. Sayı doğrusunda sıfırın solunda, dört adım uzakta.", yol=["y-p2a", "y-p2b"], ac=["d-m4"], vurgu=["d-m4"]),
        ad("Ortadaki eksi iki sayının arasında duruyor. O bir işlem işaretidir: çıkarma yapılacak demek.", ac=["y-op"], vurgu=["op1"]),
        ad("Akılda kalsın: Sayının önündeki işaret sayının parçası. Aradaki işaret işlem işareti.", vurgu=["ka", "op1"]),
        ad("Şimdi sıra sende. Yeni işleme dikkatle bak.", kapa=["y-isr", "y-op"], ac=["soruOrn"]),
    ],
    "ozet": [1, 3, 4],
    "ara": {"sonra": 3, "soru": "Çıkarma yapılacağını gösteren eksi hangisi? Dokun.", "hedef": "op1", "dokun": ["op1", "a-i"], "gizle": ["y-op", "y-isr"]},
    "sor": {"soru": f"8 {M} ({M}3) işleminde sayının işareti olan eksiye dokun.", "hedef": "q-isr", "ad": "üçün önündeki eksi",
            "ipucu": "Sayının parçası olan işaretten söz eden cümleyi hatırla."},
}

# ---------- 2. bölüm: Gizli artı (−4 − 5 → (−4) − (+5)) ----------
B2 = svg("Eksi dört eksi beş: beşin gizli artısı",
         sayi("a", 130, 68, -4, kap="acik") + op("op1", 200, 68, "-") + sayi("b", 262, 68, 5, gizli_arti=True, kap="gizli")
         + "<g id='r2' class='iz-gizli'>" + sayi("a2", 112, 144, -4, 30, par=True) + op(None, 200, 144, "-", 30)
         + sayi("b2", 286, 144, 5, 30, par=True, arti_acik=True) + "</g>"
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 112, "Yeni işlem", "#c9d3f2", 12)
         + tik("q-6", 130, 156, 56, sayi("q6", 130, 156, -6))
         + tik("q-op", 200, 156, 34, op(None, 200, 156, "+"))
         + tik("q-3", 262, 156, 34, yazi(None, 262, 156, "3", POS))
         + "</g>"
         + dogru([("d-p5", 5)])
         + kay("y-p1", X(0), PY, 318, 58, 330, 170) + kay("y-p2a", 318, 58, X(0), PY, 330, 200) + zipla("y-p2b", 0, 5)
         + pisi(X(0), PY))

BOLUM2 = {
    "baslik": "Gizli artı",
    "sahne": B2,
    "adimlar": [
        ad("Şimdi beşe bakalım. Beşin kendi işareti var mı? Beşe yapışık bir işaret yok, yazılmamış.", vurgu=["b-n"]),
        ad("Önünde işaret olmayan sayı artıdır. Beş demek, artı beş demek. Bu artı gizlidir.", yol=["y-p1"], ac=["b-i", "kb"], vurgu=["kb"]),
        ad("Parantez, sayıyı işaretiyle birlikte korur. İşlemi şöyle de yazabiliriz: parantez içinde eksi dört, eksi, parantez içinde artı beş.", ac=["r2"], vurgu=["r2"]),
        ad("Sayı doğrusunda artı beş, sıfırın sağında. Artı sağa, eksi sola.", yol=["y-p2a", "y-p2b"], ac=["d-p5"], vurgu=["d-p5"]),
        ad("Akılda kalsın: İşaretsiz sayı artıdır. Ortadaki eksi yine işlem işareti.", vurgu=["kb", "op1"]),
        ad("Şimdi sıra sende. Yeni işleme dikkatle bak.", kapa=["r2"], ac=["soruOrn"]),
    ],
    "ozet": [1, 2, 4],
    "sor": {"soru": f"{M}6 + 3 işleminde gizli artısı olan sayıya dokun.", "hedef": "q-3", "ad": "üç",
            "ipucu": "Gizli artıdan söz eden cümleyi hatırla."},
}

# ---------- 3. bölüm: Aynı işaret: topla, işareti koru ((−3) + (−4)) ----------
B3 = svg("Eksi üç artı eksi dört: işaretler aynı",
         sayi("a", 115, 68, -3, par=True, kap="gizli") + op("op1", 200, 68, "+") + sayi("b", 285, 68, -4, par=True, kap="gizli")
         + "<g id='r2' class='iz-gizli'>" + yazi(None, 200, 110, "işaretsiz bak = mutlak değer", "#c9d3f2", 12)
         + f"<text x='125' y='140' text-anchor='middle' {FONT} font-size='24' fill='{OPC}'><tspan fill='{NEG}'>|{M}3|</tspan> = 3</text>"
         + f"<text x='275' y='140' text-anchor='middle' {FONT} font-size='24' fill='{OPC}'><tspan fill='{NEG}'>|{M}4|</tspan> = 4</text></g>"
         + "<g id='r3' class='iz-gizli'>" + yazi("r3-t", 140, 186, "3 + 4 = 7", OPC, 24) + yazi(None, 222, 186, "→", "#c9d3f2", 24)
         + kapsul("kR", 285, 188, -7) + "</g>"
         + dogru([("d-m3", -3), ("d-m7", -7)])
         + kay("y-p1", X(0), PY, 200, 22, 250, 120) + kay("y-p2", 200, 22, X(-3), PY, 30, 110) + zipla("y-p3", -3, -7)
         + pisi(X(0), PY))

BOLUM3 = {
    "baslik": "Aynı işaret: topla",
    "sahne": B3,
    "adimlar": [
        ad("Kural: İşaretler aynıysa topla, işareti koru. Örnek: eksi üç artı eksi dört.", vurgu=["a-i", "b-i"]),
        ad("Pisi sayıları kapsüle koyuyor: eksi üç ve eksi dört. İkisinin de işareti eksi, yani aynı!", yol=["y-p1"], ac=["ka", "kb"], vurgu=["ka", "kb"]),
        ad("Şimdi işaretsiz bak: üç ve dört. İşaretsiz bakmak, mutlak değere bakmak demektir.", ac=["r2"], vurgu=["r2"]),
        ad("Üç artı dört, yedi. Ortak işareti koru: sonuç eksi yedi.", ac=["r3"], vurgu=["kR"]),
        ad("Sayı doğrusunda da bakalım. Pisi eksi üçten başlıyor.", yol=["y-p2"], ac=["d-m3"], vurgu=["d-m3"]),
        ad("Eksi dört eklemek, dört adım sola gitmek demek. Bir, iki, üç, dört: eksi yedi!", yol=["y-p3"], ac=["d-m7"], vurgu=["d-m7"]),
        ad("Akılda kalsın: İşaretler aynıysa topla, işareti koru.", vurgu=["kR"]),
    ],
    "ozet": [1, 3, 6],
    "ara": {"sonra": 3, "soru": "Eksi üç artı eksi dördün sonucu hangisi? Dokun.", "hedef": "kR", "dokun": ["kR", "ka", "kb", "r3-t"]},
    "sor": {"soru": f"({M}6) + ({M}2) kaçtır?", "secenekler": [f"{M}4", f"{M}8"], "dogru": 1,
            "ipucu": "İşaretler aynı olunca ne yapıldığını söyleyen cümleyi hatırla."},
}

# ---------- 4. bölüm: Farklı işaret: büyükten küçüğü çıkar ((−7) + 3) ----------
B4 = svg("Eksi yedi artı üç: işaretler farklı",
         sayi("a", 125, 68, -7, par=True, kap="gizli") + op("op1", 200, 68, "+") + sayi("b", 268, 68, 3, gizli_arti=True, kap="gizli")
         + "<g id='r2' class='iz-gizli'>" + yazi(None, 200, 110, "işaretsiz bak: büyükten küçüğü çıkar", "#c9d3f2", 12)
         + yazi(None, 200, 140, "7 − 3 = 4", OPC, 24) + "</g>"
         + "<g id='r3' class='iz-gizli'>" + yazi("r3-t", 138, 184, "büyüğün işareti: eksi", NEG, 13) + yazi(None, 238, 186, "→", "#c9d3f2", 24)
         + kapsul("kR", 290, 188, -4) + "</g>"
         + "<g id='r4' class='iz-gizli'>" + yazi(None, 200, 124, "Sola ne kadar, sağa o kadar", "#c9d3f2", 12)
         + f"<text x='200' y='164' text-anchor='middle' {FONT} font-size='28' fill='{OPC}'><tspan fill='{NEG}'>({M}3)</tspan> + <tspan fill='{POS}'>3</tspan> = <tspan fill='{ZER}'>0</tspan></text></g>"
         + dogru([("d-m7", -7), ("d-m4", -4), ("d-m3", -3), ("d-0", 0)])
         + kay("y-p1", X(0), PY, 200, 22, 250, 120) + kay("y-p2", 200, 22, X(-7), PY, 20, 100) + zipla("y-p3", -7, -4)
         + kay("y-p4a", X(-4), PY, X(-3), PY) + zipla("y-p4b", -3, 0)
         + pisi(X(0), PY))

BOLUM4 = {
    "baslik": "Farklı işaret: çıkar",
    "sahne": B4,
    "adimlar": [
        ad("İşaretler farklıysa ne olur? Örnek: eksi yedi artı üç.", vurgu=["a-i", "b-n"]),
        ad("Pisi kapsülleri yapıyor: eksi yedi ve artı üç. Üçün artısı gizliydi. İşaretler farklı!", yol=["y-p1"], ac=["ka", "kb", "b-i"], vurgu=["ka", "kb"]),
        ad("İşaretsiz bak ve büyükten küçüğü çıkar: yedi eksi üç, dört.", ac=["r2"], vurgu=["r2"]),
        ad("Büyüğün işaretini koy. İşaretsiz bakınca büyük olan yedi, onun işareti eksi. Sonuç eksi dört.", ac=["r3"], vurgu=["ka", "kR"]),
        ad("Sayı doğrusunda: Pisi eksi yediden başlıyor, üç adım sağa zıplıyor. Eksi dörde geldi.", yol=["y-p2", "y-p3"], ac=["d-m7", "d-m4"], vurgu=["d-m4"]),
        ad("Bir de şuna bak: eksi üç artı üç. Sola ne kadar gidersen sağa da o kadar gelirsin: sıfır.",
           kapa=["r2", "r3", "d-m7", "d-m4"], ac=["r4", "d-m3", "d-0"], yol=["y-p4a", "y-p4b"], vurgu=["r4"]),
        ad("Akılda kalsın: İşaretler farklıysa işaretsiz bak, büyükten küçüğü çıkar. Büyüğün işaretini koy.", vurgu=["ka", "kb"]),
    ],
    "ozet": [2, 3, 6],
    "ara": {"sonra": 3, "soru": "Sonucun işaretini hangi sayı belirledi? Dokun.", "hedef": "ka", "dokun": ["ka", "kb"], "gizle": ["r3-t"]},
    "sor": {"soru": f"({M}2) + 9 kaçtır?", "secenekler": ["+7", f"{M}7"], "dogru": 0,
            "ipucu": "Sonucun işaretini nereden aldığımızı söyleyen cümleyi hatırla."},
}

# ---------- 5. bölüm: Çıkarmayı çevir ((−4) − (+5) → (−4) + (−5)) ----------
B5 = svg("Eksi dört eksi artı beş: çıkarmayı toplamaya çevir",
         sayi("a", 112, 68, -4, par=True, kap="acik") + op("op1", 200, 68, "-") + sayi("b", 286, 68, 5, par=True, arti_acik=True, kap="acik")
         + "<g id='okA' class='iz-gizli'><path d='M352,56 V126' stroke='#ffd166' stroke-width='4' stroke-linecap='round'/>"
         + "<path d='M342,118 L352,134 L362,118 Z' fill='#ffd166'/>" + yazi(None, 326, 98, "çevir", "#ffd166", 12) + "</g>"
         + "<g id='r2' class='iz-gizli'>"
         + f"<rect x='186' y='112' width='28' height='38' rx='8' fill='#ffd166' fill-opacity='.22'/>"
         + f"<rect x='{286 - 9 - 10}' y='112' width='22' height='38' rx='8' fill='#ffd166' fill-opacity='.22'/>"
         + sayi("a2", 112, 140, -4, 30, par=True) + op("r2-op", 200, 140, "+", 30) + sayi("b2", 286, 140, -5, 30, par=True) + "</g>"
         + "<g id='r3' class='iz-gizli'>" + yazi(None, 140, 186, "4 + 5 = 9", OPC, 24) + yazi(None, 222, 186, "→", "#c9d3f2", 24)
         + kapsul("kR", 285, 188, -9) + "</g>"
         + dogru([("d-m4", -4), ("d-m9", -9)])
         + kay("y-p1", 378, 52, 378, 132) + kay("y-p2", 378, 132, X(-4), PY, 330, 250) + zipla("y-p3", -4, -9)
         + pisi(378, 52))

BOLUM5 = {
    "baslik": "Çıkarmayı çevir",
    "sahne": B5,
    "adimlar": [
        ad("Şu işleme bakalım: eksi dört eksi beş. Beşin gizli artısını da yazdık. Burada çıkarma var.", vurgu=["op1"]),
        ad("Çıkarma varsa toplamaya çevir. Pisi okla aşağı iniyor.", ac=["okA"], yol=["y-p1"], vurgu=["okA"]),
        ad("Çıkarma toplama olur. Çıkarmadan sonraki sayının işareti değişir: artı beş, eksi beş olur.", ac=["r2"], vurgu=["r2-op", "b2-i"]),
        ad("Şimdi işaretler aynı: topla, işareti koru. Dört artı beş, dokuz. Sonuç eksi dokuz.", ac=["r3"], vurgu=["kR"]),
        ad("Sayı doğrusunda: eksi dörtten başla, beş adım sola zıpla. Eksi dokuz!", yol=["y-p2", "y-p3"], ac=["d-m4", "d-m9"], vurgu=["d-m9"]),
        ad("Akılda kalsın: Önce çıkarmayı çevir, sonra işaretlere bak.", vurgu=["okA"]),
    ],
    "ozet": [1, 2, 5],
    "ara": {"sonra": 3, "soru": "İşlemin toplamaya çevrilmiş hâli hangisi? Dokun.", "hedef": "r2", "dokun": ["r2", "ka", "op1", "kb"], "gizle": ["okA"]},
    "sor": {"soru": f"6 {M} ({M}2) toplamaya çevrilince hangisi olur?", "secenekler": [f"6 + ({M}2)", "6 + (+2)"], "dogru": 1,
            "ipucu": "Çevirince çıkarmadan sonraki sayıya ne olduğunu söyleyen cümleyi hatırla."},
}

IZLE = {
    "baslik": "Pisi çözüyor: tam sayılarla toplama ve çıkarma",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Aynı işaret: mutlak değerleri {topla|çıkar}, ortak işareti koru."},
            {"i": 2, "c": "Farklı işaret: büyükten küçüğü çıkar, {büyüğün|küçüğün} işaretini koy."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4, BOLUM5],
    "kartlar": {
        "Toplama Bir Yolculuktur": {"bolum": 1, "kadar": 4, "vurgu": ["pisi", "d-p5"], "klip": [3, 4]},
        "Aynı İşaret: Topla, İşareti Koru": {"bolum": 2, "kadar": 4, "vurgu": ["kR"], "klip": [1, 4]},
        "Farklı İşaret: Çıkar, Büyüğün İşareti": {"bolum": 3, "kadar": 4, "vurgu": ["kR"], "klip": [1, 4]},
        "Ters İşaretliler Toplanınca 0": {"bolum": 3, "kadar": 6, "vurgu": ["r4"], "klip": [5, 6]},
        "Önce Mutlak Değer": {"bolum": 2, "kadar": 3, "vurgu": ["r2"], "klip": [2, 3]},
        "Çıkarma = Tersiyle Toplama": {"bolum": 4, "kadar": 3, "vurgu": ["r2"], "klip": [1, 3]},
        "Aradaki Eksi Çıkarmadır": {"bolum": 1, "kadar": 3, "vurgu": ["op1", "r2"], "klip": [1, 3]},
    },
}
