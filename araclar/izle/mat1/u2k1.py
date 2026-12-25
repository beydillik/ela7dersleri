# Matematik u2k1 — Cisimlerin Farklı Yönlerden Görünümleri · İzle verisi ("Pisi gösteriyor"; 10 Aralık 2026)
# Sözler u2k1 kavram kartlarıyla ve Beceri Atölyesi "Önden bak, kareleri say" kartıyla birebir: altı yön (s. 121–122), yön kâğıdı (s. 121),
# görünüm kare gösterir / her sütunda kareleri say (s. 120–121), öndeki küp arkasındakini saklar, üstteki küp havada duramaz (s. 119–120),
# üstten görünümde ön taraf aşağıda, sağdan bakınca ön taraf solda (s. 121), ön-arka dikey, üst-alt yatay doğruya göre simetrik (s. 122).
# Kitap dışı görsel dil: yüzlerin görünüm ızgarasına kayması (afin geçiş) ve "öndeki sırayı öne çekmek"; yapılar ve sayılar kitap dışı.
# Bölümler Beceri Atölyesi'nde "▶ Önce izle" olarak da oynar (ders.json → beceriler gorunum.izle).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_t2.py")).items() if not k.startswith("__")})

PB = (370, 268)   # Pisi'nin köşesi


def kopya_on(h, x0, y0, s, gx, gy, g, id_="onKop"):
    """Önden görünen her karenin kopyası: öndeki küpün ön yüzünden ızgaraya kayar."""
    I, J = len(h[0]), len(h)
    out = ""
    for i in range(I):
        for r in range(max(h[j][i] for j in range(J))):
            j = min(j for j in range(J) if h[j][i] > r)
            out += afin(None, m_on(i, j, r, x0, y0, s), m_hucre(i, r, gx, gy, g), KUP[1])
    return f"<g id='{id_}' class='iz-gizli'>{out}</g>"


def kopya_ust(h, x0, y0, s, gx, gy, g, id_="ustKop"):
    out = ""
    for j, sat in enumerate(h):
        for i, n in enumerate(sat):
            if n: out += afin(None, m_ust(i, j, n - 1, x0, y0, s), m_hucre(i, j, gx, gy, g), KUP[0])
    return f"<g id='{id_}' class='iz-gizli'>{out}</g>"


def kopya_yan(h, x0, y0, s, gx, gy, g, id_="yanKop"):
    out = ""
    for j, sat in enumerate(h):
        for r in range(max(sat)):
            i = max(i for i in range(len(sat)) if sat[i] > r)
            out += afin(None, m_yan(i, j, r, x0, y0, s), m_hucre(j, r, gx, gy, g), KUP[2])
    return f"<g id='{id_}' class='iz-gizli'>{out}</g>"


def soru_grid(id_, C, cx, gy, g):
    return izgara_orta(C, cx, gy, g, id_=id_, tik=True)


# ---------- 1. bölüm: Altı yön ----------
H1 = [[1, 2], [1, 1]]
X1, Y1, S1 = 160, 190, 40
KAGIT = [(128, 202), (248, 202), (308, 142), (188, 142)]
B1 = svg("Altı yönden bakış: ön, arka, sağ, sol, üst, alt",
         poly(KAGIT, "#2b355c", "#9aa3bf", 1.5, " stroke-dasharray='5 4'") + yazi("y-kon", 188, 218, "ÖN", SOLUK, 12)
         + f"<g id='yapi'>{yapi(H1, X1, Y1, S1)}</g>"
         + "<g id='oklar'>"
         + ok("ok-on", 200, 292, 200, 240, cls="iz-gizli", tik=True) + ok("ok-arka", 352, 66, 312, 106, cls="iz-gizli", tik=True)
         + ok("ok-sag", 388, 172, 330, 172, cls="iz-gizli", tik=True) + ok("ok-sol", 36, 172, 112, 172, cls="iz-gizli", tik=True)
         + ok("ok-ust", 236, 16, 236, 70, cls="iz-gizli", tik=True) + ok("ok-alt", 330, 292, 290, 222, renk="#ffd166", cls="iz-gizli", tik=True)
         + "</g>"
         + yazi("e-on", 222, 284, "Ön", SARI, 13, "iz-gizli") + yazi("e-arka", 360, 58, "Arka", SARI, 13, "iz-gizli")
         + yazi("e-sag", 372, 160, "Sağ", SARI, 13, "iz-gizli") + yazi("e-sol", 40, 160, "Sol", SARI, 13, "iz-gizli", "start")
         + yazi("e-ust", 258, 30, "Üst", SARI, 13, "iz-gizli") + yazi("e-alt", 352, 284, "Alt", SARI, 13, "iz-gizli")
         + kay("y-p1", *PB, 160, 266, 260, 300) + kay("y-p2", 160, 266, 352, 214, 300, 280) + kay("y-p3", 352, 214, 186, 40, 330, 60) + kay("y-p4", 186, 40, *PB, 395, 160)
         + pisi(*PB))

BOLUM1 = {
    "baslik": "Altı yön",
    "sahne": B1,
    "adimlar": [
        ad("Merhaba, ben Pisi! Bu yapıyı eş küplerden yaptık. Ona altı farklı yönden bakabiliriz.", vurgu=["yapi"]),
        ad("Yapı bir kâğıdın üstünde. Kâğıtta ön taraf yazıyor. Böylece herkes ön deyince aynı tarafı anlar.", vurgu=["y-kon"]),
        ad("Önden ve arkadan bakabiliriz. Ön ile arka karşı karşıyadır.", ac=["ok-on", "ok-arka", "e-on", "e-arka"], vurgu=["ok-on", "ok-arka"], yol=["y-p1"]),
        ad("Sağdan ve soldan da bakabiliriz. Sağ ile sol karşı karşıyadır.", ac=["ok-sag", "ok-sol", "e-sag", "e-sol"], vurgu=["ok-sag", "ok-sol"], yol=["y-p2"]),
        ad("Üstten ve alttan da bakabiliriz. Alttan bakmak için yapıyı kaldırmamız gerekir.", ac=["ok-ust", "ok-alt", "e-ust", "e-alt"], vurgu=["ok-ust", "ok-alt"], yol=["y-p3"]),
        ad("Akılda kalsın: Altı yön var. Ön ile arka, sağ ile sol, üst ile alt.", vurgu=["oklar"]),
        ad("Şimdi sıra sende. Okların yazıları kalkıyor, dikkatle bak.", yol=["y-p4"]),
    ],
    "ozet": [2, 3, 5],
    "ara": {"sonra": 4, "soru": "Yapıya tepeden bakan ok hangisi? Dokun.", "hedef": "ok-ust", "dokun": ["ok-ust", "ok-arka", "ok-sag", "ok-sol"]},
    "sor": {"soru": "Yapıya soldan bakan oka dokun.", "hedef": "ok-sol", "ad": "soldaki ok",
            "ipucu": "Yapının önünde durduğunu düşün: sol elin hangi tarafta kalıyor?"},
}

# ---------- 2. bölüm: Önden görünüm: her sütunda kareleri say ----------
H2 = [[1, 2, 1], [1, 1, 3]]
X2, Y2, S2, GX2, GY2, G2 = 40, 236, 32, 250, 236, 30
Q2 = [[2, 1, 0], [1, 1, 1]]
B2 = svg("Önden görünüm: her sütunda kareleri say",
         f"<g id='yapi'>{yapi(H2, X2, Y2, S2)}</g>"
         + f"<g id='duvar' class='iz-gizli'><rect x='234' y='128' width='122' height='120' rx='10' fill='#ffffff' fill-opacity='0.04' stroke='#3a4570' stroke-width='1.5' stroke-dasharray='5 4'/>"
         + yazi(None, 295, 268, "Önden görünüm", SOLUK, 12) + "</g>"
         + kopya_on(H2, X2, Y2, S2, GX2, GY2, G2)
         + yazi("l-s1", 265, 200, "1", SARI, 15, "iz-gizli") + yazi("l-s2", 295, 170, "2", SARI, 15, "iz-gizli") + yazi("l-s3", 325, 140, "3", SARI, 15, "iz-gizli")
         + yazi("y-top", 200, 34, "1 + 2 + 3 = 6 kare", SARI, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 30, "Yeni yapı", "#c9d3f2", 13) + yapi(Q2, 28, 210, 28, pre="q")
         + soru_grid("q-ust", gor(Q2, "ust"), 210, 210, 18) + soru_grid("q-on", gor(Q2, "on"), 290, 210, 18) + soru_grid("q-sag", gor(Q2, "sag"), 362, 210, 18) + "</g>"
         + kay("y-p1", *PB, 104, 274, 240, 300) + kay("y-p2", 104, 274, *PB, 240, 300)
         + pisi(*PB))

BOLUM2 = {
    "baslik": "Önden görünüm",
    "sahne": B2,
    "adimlar": [
        ad("Bu yapıya önden bakalım. Gördüğümüz her küpün yalnız ön yüzünü görürüz.", ac=["onKop"], vurgu=["onKop"], yol=["y-p1"]),
        ad("Bu yüzler kare görünür. Kareleri bir duvara taşıyalım.", ac=["duvar"], sinif={"onKop": "+b"}),
        ad("Soldaki sütunda bir kare, ortada iki kare, sağda üç kare var.", ac=["l-s1", "l-s2", "l-s3"], vurgu=["l-s1", "l-s2", "l-s3"]),
        ad("Sağdaki uzun kule arkada duruyor, ama önden yine görünür. Her sütunda en yüksek kuleyi sayarız.", vurgu=["c211", "c212"]),
        ad("Bir artı iki artı üç: önden altı kare görünür. Görünüm, gördüğümüz karelerin çizimidir.", ac=["y-top"], vurgu=["y-top"]),
        ad("Akılda kalsın: Önden bak, her sütunda kareleri say.", vurgu=["onKop"]),
        ad("Şimdi sıra sende. Yeni yapıya ve üç çizime dikkatle bak.", kapa=["yapi", "duvar", "onKop", "l-s1", "l-s2", "l-s3", "y-top"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 3, 5],
    "ara": {"sonra": 3, "soru": "Arkada olduğu hâlde önden görünen kule hangisi? Dokun.", "hedef": "c212", "dokun": ["c212", "c101", "c010", "c200"], "es": {"c211": "c212", "c210": "c212", "c100": "c101", "c000": "c200"}},
    "sor": {"soru": "Yeni yapının önden görünümüne dokun.", "hedef": "q-on", "ad": "ortadaki çizim",
            "ipucu": "Her sütunda en yüksek kuleyi saymaktan söz eden cümleyi hatırla."},
}

# ---------- 3. bölüm: Saklanan küpler ----------
H3 = [[2, 1], [2, 2]]
X3, Y3, S3 = 60, 226, 36
Q3 = [[1, 2], [2, 1]]
KAY3 = "onSira' class='iz-afin' style='--a:translate(0px,0px);--b:translate(-40px,40px)"
B3 = svg("Saklanan küpler: öndeki küp arkasındakini saklar",
         f"<g id='yapi'>{yapi(H3, X3, Y3, S3, sira_grup={0: KAY3, 1: 'arkaSira'})}</g>"
         + izgara(gor(H3, "on"), 272, 168, 26, id_="gGrid", cls="iz-gizli") + yazi("e-grid", 298, 188, "Önden görünüm", SOLUK, 12, "iz-gizli")
         + f"<g id='y-alt' class='iz-gizli'><path d='M196 150 Q190 176 158 188' fill='none' stroke='{SARI}' stroke-width='3' stroke-linecap='round'/>"
         + "<polygon points='156,189 164,180 167,191' fill='#f2c14e'/>" + yazi(None, 226, 142, "altında küp var", SARI, 12) + "</g>"
         + yazi("y-say", 290, 236, "2 + 1 + 2 + 2 = 7 küp", SARI, 15, "iz-gizli") + yazi("y-fark", 290, 260, "7 − 4 = 3 küp saklı", SARI, 15, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 36, "Yeni yapı", "#c9d3f2", 13) + yapi(Q3, 140, 220, 40, pre="q") + "</g>"
         + kay("y-p1", *PB, 372, 108, 395, 190) + kay("y-p2", 372, 108, *PB, 395, 190)
         + pisi(*PB))

BOLUM3 = {
    "baslik": "Saklanan küpler",
    "sahne": B3,
    "adimlar": [
        ad("Tek yönden bakmak yanıltabilir. Bu yapıya önden bakınca dört kare görürüz.", ac=["gGrid", "e-grid"], vurgu=["gGrid"]),
        ad("Peki yapıda kaç küp var? Öndeki sırayı biraz öne çekelim.", sinif={"onSira": "+b"}, yol=["y-p1"]),
        ad("Arkada saklanan küpler varmış! Öndeki küp, arkasındaki küpü saklar.", vurgu=["arkaSira"]),
        ad("Sırayı geri itelim. Üstteki küp havada duramaz: altında onu taşıyan bir küp vardır.", sinif={"onSira": "-b"}, ac=["y-alt"], vurgu=["c111"]),
        ad("Küpleri kule kule sayalım: iki, bir, iki, iki. Yedi küp var. Önden ise dört kare görünür.", ac=["y-say"], vurgu=["y-say"]),
        ad("Yedi eksi dört: üç küp saklı. Akılda kalsın: Arkada ve altta küp olabilir.", ac=["y-fark"], vurgu=["y-fark"]),
        ad("Şimdi sıra sende. Yeni yapıya dikkatle bak, kule kule say.", kapa=["yapi", "gGrid", "e-grid", "y-alt", "y-say", "y-fark"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 2, 5],
    "ara": {"sonra": 2, "soru": "Hangi sıranın bütün küpleri önden görünür? Dokun.", "hedef": "onSira", "dokun": ["onSira", "arkaSira"]},
    "sor": {"soru": "Yeni yapıya önden bakınca kaç küp görünmez?", "secenekler": ["2", "1"], "dogru": 0,
            "ipucu": "Bütün küpleri ve önden görünen kareleri saymaktan söz eden cümleyi hatırla."},
}

# ---------- 4. bölüm: Üstten ve sağdan görünüm ----------
H4 = [[2, 0, 1], [1, 1, 1]]
X4, Y4, S4 = 40, 236, 32
GXU, GYU, GXS, GYS, G4 = 186, 150, 316, 150, 24
Q4 = [[1, 2, 0], [0, 1, 1]]
B4 = svg("Üstten ve sağdan görünüm",
         f"<g id='yapi'>{yapi(H4, X4, Y4, S4)}</g>"
         + yazi("y-ust", 222, 88, "Üstten görünüm", SOLUK, 12, "iz-gizli") + yazi("y-sag", 342, 88, "Sağdan görünüm", SOLUK, 12, "iz-gizli")
         + kopya_ust(H4, X4, Y4, S4, GXU, GYU, G4) + kopya_yan(H4, X4, Y4, S4, GXS, GYS, G4)
         + yazi("l-onu", 222, 170, "ön", SARI, 13, "iz-gizli") + yazi("l-ons", 308, 140, "ön", SARI, 13, "iz-gizli", "end")
         + "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 30, "Yeni yapı", "#c9d3f2", 13) + yapi(Q4, 36, 214, 30, pre="q")
         + soru_grid("q-alt", gor(Q4, "alt"), 216, 214, 16) + soru_grid("q-on", gor(Q4, "on"), 290, 214, 16) + soru_grid("q-ust", gor(Q4, "ust"), 362, 214, 16) + "</g>"
         + kay("y-p1", *PB, 150, 40, 300, 60) + kay("y-p2", 150, 40, 196, 214, 230, 120) + kay("y-p3", 196, 214, *PB, 290, 290)
         + pisi(*PB))

BOLUM4 = {
    "baslik": "Üstten ve sağdan",
    "sahne": B4,
    "adimlar": [
        ad("Şimdi yapıya üstten bakalım. Üstten her kulenin yalnız en üstteki küpünü görürüz.", ac=["ustKop"], vurgu=["ustKop"], yol=["y-p1"]),
        ad("Üst yüzleri bir kâğıda yatıralım. Üst üste duran küpler tek kare görünür.", sinif={"ustKop": "+b"}, ac=["y-ust"]),
        ad("Dikkat: üstten görünümde yapının ön tarafı aşağıda kalır.", ac=["l-onu"], vurgu=["l-onu"]),
        ad("Şimdi sağdan bakalım. Ben de yapının sağına geçiyorum.", ac=["yanKop"], vurgu=["yanKop"], yol=["y-p2"]),
        ad("Sağdan görünümde ön taraf çizimin solunda kalır. Her sırada en yüksek kuleyi sayarız.", sinif={"yanKop": "+b"}, ac=["y-sag", "l-ons"], vurgu=["l-ons"]),
        ad("Akılda kalsın: Üstten görünümde ön taraf aşağıda, sağdan görünümde ön taraf solda.", vurgu=["ustKop", "yanKop"]),
        ad("Şimdi sıra sende. Yeni yapıya ve üç çizime dikkatle bak.", kapa=["yapi", "ustKop", "yanKop", "y-ust", "y-sag", "l-onu", "l-ons"], ac=["soruOrn"], yol=["y-p3"]),
    ],
    "ozet": [1, 2, 4],
    "ara": {"sonra": 4, "soru": "Ön tarafı solda kalan görünüm hangisi? Dokun.", "hedef": "yanKop", "dokun": ["yanKop", "ustKop"], "es": {"y-sag": "yanKop", "y-ust": "ustKop"}},
    "sor": {"soru": "Yeni yapının üstten görünümüne dokun.", "hedef": "q-ust", "ad": "sağdaki çizim",
            "ipucu": "Üstten bakınca ön tarafın nerede kaldığını söyleyen cümleyi hatırla."},
}

# ---------- 5. bölüm: Karşılıklı görünümler: ayna ----------
C5 = [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (2, 1)]
T5 = [(0, 0), (1, 0), (2, 0), (0, 1)]
QT = frozenset([(0, 0), (1, 0), (2, 0), (0, 1)])
QT_ayna = frozenset((2 - c, r) for c, r in QT)
QT_ters = frozenset((c, 1 - r) for c, r in QT)
kop5 = "".join(afin(None, m_hucre(c, r, 50, 170, 28), m_hucre(2 - c, r, 266, 170, 28), TEAL) for c, r in C5)
kop5b = "".join(afin(None, m_hucre(c, r, 60, 268, 20), m_hucre(c, 1 - r, 160, 268, 20), "#ffa26b") for c, r in T5)
B5 = svg("Karşılıklı görünümler simetriktir: arka önün aynası",
         izgara(C5, 50, 170, 28, id_="onG") + yazi("y-on", 92, 190, "Önden", SOLUK, 12)
         + f"<g id='ayna' class='iz-gizli'><line x1='200' y1='70' x2='200' y2='182' stroke='#c9d3f2' stroke-width='2' stroke-dasharray='6 5'/>" + yazi(None, 200, 62, "ayna", "#c9d3f2", 11) + "</g>"
         + f"<g id='kopya' class='iz-gizli'>{kop5}</g>" + yazi("y-arka", 308, 190, "Arkadan", SOLUK, 12, "iz-gizli")
         + yazi("y-sol", 200, 40, "Sol da sağın aynasıdır.", SARI, 14, "iz-gizli")
         + f"<g id='ustG' class='iz-gizli'>{izgara(T5, 60, 268, 20, renk='#ffa26b')}" + yazi(None, 90, 286, "Üstten", SOLUK, 11) + "</g>"
         + f"<g id='kopya2' class='iz-gizli'>{kop5b}</g>" + yazi("y-ua", 190, 286, "Alttan", SOLUK, 11, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + izgara_orta(QT, 200, 120, 26, renk="#ffa26b") + yazi(None, 200, 140, "Üstten görünüm", SOLUK, 12)
         + izgara_orta(QT_ters, 110, 236, 22, id_="q-alt", tik=True, renk="#ffa26b") + izgara_orta(QT, 200, 236, 22, id_="q-ayni", tik=True, renk="#ffa26b") + izgara_orta(QT_ayna, 290, 236, 22, id_="q-ayna", tik=True, renk="#ffa26b") + "</g>"
         + kay("y-p1", *PB, 262, 236, 330, 290) + kay("y-p2", 262, 236, *PB, 330, 290)
         + pisi(*PB))

BOLUM5 = {
    "baslik": "Ayna: arka, sol, alt",
    "sahne": B5,
    "adimlar": [
        ad("Bu, bir yapının önden görünümü. Arkaya geçip baksaydık ne görürdük?", vurgu=["onG"]),
        ad("Arkadan bakınca sağ ile sol yer değiştirir. Görünümü dikey bir aynada çeviririz.", ac=["ayna", "kopya"], sinif={"kopya": "+b"}, yol=["y-p1"]),
        ad("Sağdaki kareler sola, soldakiler sağa geçti. Aşağı yukarı değişmedi. İşte arkadan görünüm.", ac=["y-arka"], vurgu=["kopya"]),
        ad("Sol ile sağ da böyledir: soldan görünüm, sağdan görünümün aynasıdır.", ac=["y-sol"], vurgu=["y-sol"]),
        ad("Üst ile alt ise yatay bir doğruya göre simetrik. Alttan bakınca ön ile arka yer değiştirir.", ac=["ustG", "kopya2", "y-ua"], sinif={"kopya2": "+b"}),
        ad("Akılda kalsın: Arka, önün aynası. Alt, üstün yatay aynası.", vurgu=["kopya", "kopya2"]),
        ad("Şimdi sıra sende. Üstteki çizime ve alttaki üç çizime dikkatle bak.", kapa=["onG", "y-on", "ayna", "kopya", "y-arka", "y-sol", "ustG", "kopya2", "y-ua"], ac=["soruOrn"], yol=["y-p2"]),
    ],
    "ozet": [1, 2, 4],
    "ara": {"sonra": 3, "soru": "Arkaya geçince gördüğümüz çizim hangisi? Dokun.", "hedef": "kopya", "dokun": ["kopya", "onG"], "gizle": ["y-arka", "y-on", "y-sol"]},
    "sor": {"soru": "Üstten görünümü bu olan yapının alttan görünümüne dokun.", "hedef": "q-alt", "ad": "soldaki çizim",
            "ipucu": "Üst ile altın hangi doğruya göre simetrik olduğunu söyleyen cümleyi hatırla."},
}

assert len({gor(Q2, "on"), gor(Q2, "ust"), gor(Q2, "sag")}) == 3
assert len({gor(Q4, "on"), gor(Q4, "ust"), gor(Q4, "alt")}) == 3
assert len({QT, QT_ayna, QT_ters}) == 3
assert sum(map(sum, Q3)) - len(gor(Q3, "on")) == 2 and sum(map(sum, H3)) == 7 and len(gor(H3, "on")) == 4 and len(gor(H2, "on")) == 6

IZLE = {
    "baslik": "Pisi gösteriyor: cisimlerin farklı yönlerden görünümleri",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "Öndeki küp arkasındakini {saklar|gösterir}; tek yönden bakmak yanıltabilir."},
            {"i": 3, "c": "Üstten görünümde ön taraf {aşağıda|yukarıda} kalır."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3, BOLUM4, BOLUM5],
    "kartlar": {
        "Altı Yön": {"bolum": 0, "kadar": 5, "vurgu": ["oklar"], "klip": [2, 5]},
        "Görünüm Kare Gösterir": {"bolum": 1, "kadar": 3, "vurgu": ["onKop"], "klip": [0, 3]},
        "Saklanan Küpler": {"bolum": 2, "kadar": 3, "vurgu": ["arkaSira"], "klip": [1, 4]},
        "Görünümü Çizme": {"bolum": 3, "kadar": 3, "vurgu": ["ustKop"], "klip": [0, 3]},
        "Karşılıklı Görünümler Simetrik": {"bolum": 4, "kadar": 3, "vurgu": ["kopya"], "klip": [0, 3]},
        "Görünümden Yapıya": {"bolum": 3, "kadar": 5, "vurgu": ["ustKop", "yanKop"], "klip": [1, 5]},
    },
}
