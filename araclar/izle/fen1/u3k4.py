# Fen u3k4 — Kanın Yapısı ve Görevleri · İzle verisi (kitap s. 107)
# Kaynak cümleler (s. 107; sayfanın başı [s. 106] işaretinden sonra): kanın tanımı, Kanın Görevleri (5 madde),
# kan = kan plazması + kan hücreleri, Görsel 3.2.3 (plazma, akyuvar, alyuvar, kan pulcukları).
# William Harvey'in Bilgi Bankası (aynı sayfa) bilerek alınmadı (Kemal'in kararı: kan dolaşımı konusu, u3k3'te İbnü'n Nefîs var).
# Görsel basitleştirmeler (kitap dışı, anlatımda iddia edilmez): hücre şekilleri (çukur disk alyuvar, loblu çekirdekli akyuvar),
# plazmanın sarı rengi, akyuvarın mikroba gidip onu yok etmesi, pıhtının ağ gibi görünmesi, damarın koldan seçilmesi.
import os, random, runpy

U3 = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "u3k3.py"))
_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
etiket, yazi = U3["etiket"], U3["yazi"]

# ---------- Damarın içi (ayrıntı birimi; ekran = 7 × (birim − (106.43, 118.57))) ----------
TX, TY, OL = 106.43, 118.57, 7
AYR_DEFS = (
    "<linearGradient id='plz' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f7dc8a'/><stop offset='.5' stop-color='#f0c85e'/><stop offset='1' stop-color='#e2ad45'/></linearGradient>"
    "<radialGradient id='dvg' cx='135' cy='140' r='34' gradientUnits='userSpaceOnUse'><stop offset='.62' stop-color='#1b2340' stop-opacity='0'/><stop offset='.9' stop-color='#161c38' stop-opacity='.85'/><stop offset='1' stop-color='#141a33' stop-opacity='.97'/></radialGradient>"
)


def aly(x, y, yan=False, ac=0):
    if yan:
        return f"<g transform='translate({x} {y}) rotate({ac})'><ellipse rx='2.2' ry='.85' fill='#c8283a' stroke='#8e1626' stroke-width='.12'/><ellipse rx='1.6' ry='.3' fill='#e8566a' opacity='.7'/></g>"
    return (f"<g transform='translate({x} {y})'><circle r='2.2' fill='#c8283a' stroke='#8e1626' stroke-width='.12'/><circle r='1.05' fill='#a01e2e'/>"
            "<circle cx='-.9' cy='-.9' r='.45' fill='#ff9aa5' opacity='.6'/></g>")


def aky(x, y):
    return (f"<g transform='translate({x} {y})'><circle r='2.8' fill='#eef0ff' stroke='#b9b4e6' stroke-width='.2'/>"
            "<circle cx='-.8' cy='-.3' r='.8' fill='#8e6ccf'/><circle cx='.3' cy='.5' r='.8' fill='#8e6ccf'/><circle cx='.9' cy='-.4' r='.75' fill='#8e6ccf'/></g>")


def pul(x, y):
    return (f"<g transform='translate({x} {y})'><circle r='1.5' fill='transparent'/>"
            "<path d='M-.6,-.2 L-.1,-.65 L.55,-.35 L.6,.3 L0,.65 L-.55,.35 Z' fill='#d9b3ff' stroke='#a77de0' stroke-width='.1'/></g>")


# Hücre yerleri: sabit olanlar (etiketler bunları gösterir) + belirli tohumla rastgele (her üretimde aynı)
_AKY = [(120, 146), (156, 145)]
_ALY_SABIT = [(143, 147)]
_PUL_SABIT = [(134, 135.5)]
_BOS = (127, 130, 135, 134.2)        # plazma etiketinin gösterdiği boş yer
_r = random.Random(7)
_yer = [(x, y, 3.2) for x, y in _AKY] + [(x, y, 2.6) for x, y in _ALY_SABIT] + [(x, y, 1.2) for x, y in _PUL_SABIT]
_alyler, _puller = list(_ALY_SABIT), list(_PUL_SABIT)


def _koy(n, r, liste):
    deneme = 0
    while n and deneme < 4000:
        deneme += 1
        x, y = round(_r.uniform(108, 162), 1), round(_r.uniform(131.6 + r * .4, 148.4 - r * .4), 1)
        if _BOS[0] - r < x < _BOS[2] + r and _BOS[1] - r < y < _BOS[3] + r: continue
        if 146 < x < 153 and 133 < y < 139: continue          # mikrobun yeri
        if any((x - a) ** 2 + (y - b) ** 2 < (r + c + .3) ** 2 for a, b, c in _yer): continue
        _yer.append((x, y, r)); liste.append((x, y)); n -= 1


_koy(17, 2.4, _alyler)
_koy(7, .9, _puller)
_PLZ_MAD = [(112, 132, "#ffd166"), (125, 149, "#9aa3b8"), (131, 132.2, "#57d68d"), (138, 149, "#ff9ff3"), (147, 131.5, "#ffd166"),
            (153, 149, "#57d68d"), (160, 131.8, "#9aa3b8"), (117, 140, "#ff9ff3"), (129, 132.6, "#ffd166"), (133, 131.4, "#9aa3b8")]


def detay(ek=""):
    """Damarın içi: koyu zemin, duvarlar, plazma, hücreler; ek = sahneye özgü ögeler (aynı birimde)."""
    return (
        "<rect x='98' y='108' width='76' height='64' fill='#1b2340'/>"
        "<rect x='98' y='124' width='76' height='4.6' fill='#2c3866'/><rect x='98' y='151.4' width='76' height='4.6' fill='#2c3866'/>"
        "<rect id='duvar-u' x='98' y='128.2' width='76' height='2' fill='#b8283a'/><rect id='duvar-a' x='98' y='149.8' width='76' height='2' fill='#b8283a'/>"
        "<rect x='98' y='128.2' width='76' height='.5' fill='#ff8a95' opacity='.5'/><rect x='98' y='151.3' width='76' height='.5' fill='#7e1f2a' opacity='.6'/>"
        "<rect id='plazma' data-tik='1' x='98' y='130.2' width='76' height='19.6' fill='url(#plz)'/>"
        "<g id='plzmad' class='iz-gizli'>" + "".join(f"<circle cx='{x}' cy='{y}' r='.35' fill='{c}'/>" for x, y, c in _PLZ_MAD) + "</g>"
        "<g id='pulcuk' data-tik='1'>" + "".join(pul(x, y) for x, y in _puller) + "</g>"
        "<g id='alyuvar' data-tik='1'>" + "".join(aly(x, y, i % 4 == 2, (i * 37) % 70 - 35) for i, (x, y) in enumerate(_alyler))
        + "<g id='a1' class='iz-gizli' transform='translate(108 140.6)'>" + aly(0, 0)
        + "<g id='o2' class='iz-gizli'><circle cx='-1.4' cy='-2.4' r='.5' fill='#ff4d5e' stroke='#fff' stroke-width='.1'/><circle cx='.6' cy='-2.6' r='.5' fill='#ff4d5e' stroke='#fff' stroke-width='.1'/>"
        "<circle cx='2.3' cy='-1.4' r='.5' fill='#ff4d5e' stroke='#fff' stroke-width='.1'/></g></g></g>"
        "<g id='akyuvar' data-tik='1'>" + "".join(aky(x, y) for x, y in _AKY)
        + "<g id='ak1' class='iz-gizli' transform='translate(116 137)'><circle r='3.1' fill='#ffd166' opacity='.35'/>" + aky(0, 0) + "</g></g>"
        + ek +
        "<rect x='98' y='108' width='76' height='64' fill='url(#dvg)'/>"
    )


# 3. bölüm ögeleri: mikrop, hareket yolları
EK_HUCRE = (
    "<g id='mikrop' class='iz-gizli' transform='translate(150 136)'><circle r='1.5' fill='#5bbf4a' stroke='#2f7a24' stroke-width='.15'/>"
    + "".join(f"<line x1='0' y1='0' x2='{dx}' y2='{dy}' stroke='#2f7a24' stroke-width='.2' transform='translate({dx * .6} {dy * .6})'/>" for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
    + "<circle cx='-.4' cy='-.3' r='.25' fill='#2f7a24'/><circle cx='.5' cy='.4' r='.2' fill='#2f7a24'/></g>"
    "<path id='y-a1' d='M108,140.6 C122,139 132,142 146,140 C152,139.4 158,140 164,140.6' fill='none' stroke='none'/>"
    "<path id='y-ak1' d='M116,137 C124,136 136,138 147.6,136.2' fill='none' stroke='none'/>"
    # 4. bölüm: yara, sızıntı, pulcukların toplanması, pıhtı
    "<g id='yirtik' class='iz-gizli'><path d='M132.6,149.6 L133.6,151.6 L134.4,150.4 L135.4,152 L136.2,150.6 L137.4,151.8 L137.4,152.6 L132.6,152.6 Z' fill='#1b2340'/>"
    "<path d='M132.6,149.8 L133.6,151.6 L134.4,150.4 L135.4,152 L136.2,150.6 L137.4,151.8' fill='none' stroke='#ff8a95' stroke-width='.25'/></g>"
    "<g id='sizinti' class='iz-gizli iz-damla'>"
    + "".join(f"<circle class='dm' cx='{x}' cy='151.6' r='.7' fill='#c8283a' style='--dx:{dx}px;--dy:5px'/>" for x, dx in ((134, -.6), (135.2, 0), (136.4, .7)))
    + "</g>"
    "<path id='y-pul' d='M127,141 C130,145 133,148.6 135,149.6' fill='none' stroke='none'/>"
    "<g id='pultop' class='iz-gizli' transform='translate(127 141)'>" + pul(-1.2, -.6) + pul(.4, -1.2) + pul(1.1, .5) + pul(-.6, .9) + "</g>"
    "<g id='pihti' class='iz-gizli'><path d='M132.4,149.4 L137.6,152.2 M132.6,152.2 L137.4,149.4 M133,150.8 L137,150.8 M135,149 L135,153' stroke='#f2d0ff' stroke-width='.22'/>"
    + pul(133.2, 150.2) + pul(134.8, 151.6) + pul(136.6, 150) + pul(135.6, 149.6) + pul(133.8, 152) + "</g>"
)


def _ekran(id_, x1, y1, x2, y2, tx, ty, satirlar, boy=14):
    t = "".join(f"<text x='{tx}' y='{ty + 16 * i}' text-anchor='middle' fill='#fff' font-size='{boy}' font-weight='700'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.5'/>{t}</g>"


def ek(x, y):  # ayrıntı birimi → ekran
    return round((x - TX) * OL, 1), round((y - TY) * OL, 1)


_px, _py = ek(131, 131.8)
_ax, _ay = ek(143, 147)
_kx, _ky = ek(120, 146)
_ux, _uy = ek(134, 135.5)
_yx, _yy = ek(135, 153)
EKRAN = (
    _ekran("l-plz", 104, 40, _px - 4, _py - 6, 64, 38, ["Plazma"])
    + yazi("l-su", 64, 58, ["büyük kısmı su"], boy=12, renk="#c9d3f2")
    + _ekran("l-huc", 326, 46, _ax + 4, _ay - 14, 334, 38, ["Kan hücreleri"])
    + _ekran("l-pul", 200, 42, _ux, _uy - 6, 200, 32, ["Kan pulcukları"])
    + _ekran("l-aly", 300, 250, _ax + 6, _ay + 14, 312, 266, ["Alyuvar"])
    + _ekran("l-aky", 70, 250, _kx, _ky + 18, 64, 266, ["Akyuvar"])
    + yazi("l-cok", 312, 284, ["en çok sayıda"], boy=12, renk="#ffd166", kalin=True)
    + yazi("l-az", 64, 284, ["en az sayıda"], boy=12, renk="#ffd166", kalin=True)
    + "<g id='l-mad' class='iz-gizli'>" + "".join(f"<circle cx='{x}' cy='292' r='3' fill='{c}'/><text x='{x + 6}' y='296' fill='#fff' font-size='11'>{t}</text>"
                                                   for x, c, t in ((128, "#ffd166", "besin"), (172, "#9aa3b8", "atık"), (208, "#57d68d", "enzim"), (252, "#ff9ff3", "hormon"))) + "</g>"
    + _ekran("l-yara", 296, 262, _yx + 8, _yy + 6, 316, 276, ["Zedelenen yer"])
    + _ekran("l-pihti", 108, 262, _yx - 8, _yy + 4, 86, 276, ["Pıhtı"])
)

# ---------- Sahne 1–2: vücut → koldaki damarın içi (kamera) ----------
_IKON = {
    "g-tasi": (335, 84, "<circle r='16' fill='#2a3a70' stroke='#7d9bff' stroke-width='1.5'/><circle cx='-6' cy='2' r='3.5' fill='#ff4d5e'/><circle cx='1' cy='-5' r='3.5' fill='#ffd166'/><circle cx='6' cy='4' r='3.5' fill='#57d68d'/>",
               ["Besin, oksijen,", "hormon taşır"]),
    "g-atik": (335, 160, "<circle r='16' fill='#2a3a70' stroke='#9aa3b8' stroke-width='1.5'/><circle cx='-6' cy='0' r='3' fill='#9aa3b8'/><circle cx='-1' cy='-6' r='3' fill='#9aa3b8'/><path d='M0,4 L10,4 M6,0 L10,4 L6,8' stroke='#fff' stroke-width='2' fill='none' stroke-linecap='round'/>",
               ["Atıkları", "taşır"]),
    "g-pihti": (62, 84, "<circle r='16' fill='#2a3a70' stroke='#d9b3ff' stroke-width='1.5'/><rect x='-11' y='-4.5' width='22' height='9' rx='4.5' fill='#f2c9a5' transform='rotate(-35)'/><rect x='-3.5' y='-3.5' width='7' height='7' rx='1' fill='#e8a98a' transform='rotate(-35)'/>",
                ["Kan kaybını", "önler"]),
    "g-koru": (62, 160, "<circle r='16' fill='#2a3a70' stroke='#eef0ff' stroke-width='1.5'/><path d='M0,-10 L8,-6 L8,1 C8,6 4,9 0,11 C-4,9 -8,6 -8,1 L-8,-6 Z' fill='#eef0ff'/><path d='M-3.5,0 L-1,3 L4,-3' stroke='#2f9e6e' stroke-width='2' fill='none' stroke-linecap='round'/>",
               ["Mikroplara", "karşı korur"]),
    "g-isi": (62, 236, "<circle r='16' fill='#2a3a70' stroke='#ffb36b' stroke-width='1.5'/><rect x='-2.5' y='-11' width='5' height='15' rx='2.5' fill='#fff'/><circle cy='6' r='5' fill='#ff6b6b'/><rect x='-1.2' y='-4' width='2.4' height='9' fill='#ff6b6b'/>",
              ["Vücut sıcaklığını", "düzenler"]),
}
IKONLAR = "".join(
    f"<g id='{k}' class='iz-gizli'><g transform='translate({x} {y})'>{svg}</g></g><g id='gy{k[1:]}' class='iz-gizli'>"
    + "".join(f"<text x='{x}' y='{y + 32 + 15 * i}' text-anchor='middle' fill='#fff' font-size='12'>{t}</text>" for i, t in enumerate(satir)) + "</g>"
    for k, (x, y, svg, satir) in _IKON.items())
GY = ["gy" + k[1:] for k in _IKON]   # simge yazıları

KAN = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kan: görevleri ve damarın içi'>"
    + U3["KALP_DEFS"].replace("</defs>", AYR_DEFS + "</defs>") + _ZEMIN
    + f"<g id='kamera' class='iz-kamera' style='--yakin: scale({OL}) translate(-{TX}px, -{TY}px)'>" + U3["GOVDE_IC"]
    + "<g id='dic' class='iz-gizli'>" + detay() + "</g>"
    + "<circle id='buyutec' class='iz-gizli' cx='136' cy='140' r='7' fill='none' stroke='#ffd166' stroke-width='1.4'/></g>"
    + yazi("t-kan", 322, 40, ["KAN"], boy=22, renk="#ffd166", kalin=True)
    + IKONLAR + EKRAN + "</svg>"
)

HUCRE = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kan hücreleri: alyuvar, akyuvar, kan pulcukları'>"
    "<defs>" + AYR_DEFS + "</defs>" + _ZEMIN
    + f"<g transform='scale({OL}) translate(-{TX} -{TY})'>" + detay(EK_HUCRE) + "</g>"
    + EKRAN + "</svg>"
)

IZLE = {
    "baslik": "Kanın içine yolculuk",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Kan; besin, oksijen ve hormon taşır, {atıkları|hücreleri} uzaklaştırır."},
            {"i": 5, "c": "Alyuvar en çok, {akyuvar|kan pulcuğu} en az bulunan hücredir."}],
    "bolumler": [
        {
            "baslik": "Kan ve görevleri",
            "sahne": KAN,
            "adimlar": [
                {"s": "Kalbin pompaladığı kan, vücudunda hiç durmadan dolaşır.",
                 "ac": ["damarlar", "gkan"], "sinif": {"kalp": "+iz-atis"}, "yol": {"n": "gkan", "p": ["y-gkan"]}, "isaret": "kalp"},
                {"s": "Kan, vücutta madde taşınmasından sorumlu, kırmızı renkli bir sıvıdır. Yaşamımızın devamı için hayati önem taşır.",
                 "ac": ["t-kan"], "vurgu": ["t-kan"], "isaret": "t-kan"},
                {"s": "Kan, hücrelere besin, oksijen ve hormon gibi maddeleri taşır.", "ac": ["g-tasi", "gy-tasi"], "vurgu": ["g-tasi"]},
                {"s": "Hücrelerde oluşan atık maddeleri de ilgili organlara taşır.", "ac": ["g-atik", "gy-atik"], "vurgu": ["g-atik"]},
                {"s": "Yaralanmalarda pıhtılaşmayı sağlayarak kan kaybını önler.", "ac": ["g-pihti", "gy-pihti"], "vurgu": ["g-pihti"]},
                {"s": "Vücudu mikroplara karşı korur ve vücut sıcaklığını düzenler.", "ac": ["g-koru", "g-isi", "gy-koru", "gy-isi"], "vurgu": ["g-koru", "g-isi"], "isaret": "g-koru"},
                {"s": "Akılda kalsın: Kan taşır, kan kaybını önler, mikroplara karşı korur ve vücut sıcaklığını düzenler.",
                 "kapa": GY, "vurgu": ["g-tasi", "g-atik", "g-pihti", "g-koru", "g-isi"], "isaret": "t-kan"},
            ],
            "ozet": [1, 2, 4, 6],
            "ara": {"sonra": 4, "soru": "Kan kaybını önleyen görev hangisi? Dokun.", "hedef": "g-pihti", "dokun": ["g-tasi", "g-atik", "g-pihti"], "gizle": ["gy-tasi", "gy-atik", "gy-pihti"]},
            "sor": {"soru": "Kan hücrelere hangi maddeleri taşır?",
                    "secenekler": ["Oksijen ve besin", "Safra ve tükürük"], "dogru": 0,
                    "ipucu": "Hücrelerin yaşamak için neye ihtiyaç duyduğunu düşün."},
        },
        {
            "baslik": "Kanın içinde neler var?",
            "sahne": KAN,
            "bas": {"ac": ["damarlar", "t-kan"]},
            "adimlar": [
                {"s": "Kanın içinde neler var? Koldaki bir damarın içine yakından bakalım.",
                 "ac": ["buyutec"], "isaret": "buyutec", "sure": 2600},
                {"s": "İşte damarın içi. Kan, kan plazması ve kan hücrelerinden oluşur.",
                 "sinif": {"kamera": "+yakin"}, "kapa": ["t-kan", "buyutec"], "ac": ["dic", "l-plz", "l-huc"],
                 "vurgu": ["l-plz", "l-huc"], "isaret": "plazma", "sure": 4600},
                {"s": "Plazma, kanın sıvı kısmıdır. Büyük bir miktarını su oluşturur.", "ac": ["l-su"], "vurgu": ["plazma", "l-plz"], "isaret": "l-plz"},
                {"s": "Plazmanın içinde besinler, atık maddeler, enzimler ve hormonlar bulunur.",
                 "ac": ["plzmad", "l-mad"], "vurgu": ["plzmad", "l-mad"], "isaret": "l-mad"},
                {"s": "Kan hücreleri yapı ve görevlerine göre üç gruba ayrılır: alyuvar, akyuvar ve kan pulcukları.",
                 "kapa": ["l-plz", "l-su", "l-huc"], "ac": ["l-aly", "l-aky", "l-pul"], "vurgu": ["alyuvar", "akyuvar", "pulcuk"], "isaret": "l-aly"},
                {"s": "Akılda kalsın: Kan, plazma ve kan hücrelerinden oluşur.", "ac": ["l-plz"], "kapa": ["plzmad"], "vurgu": ["plazma", "l-plz"], "isaret": "plazma"},
            ],
            "tekrarSahne": 2,   # kendi başlangıç sahnesi vücut: Ara Durak sorusu damar içi sahnesinde
            "ozet": [1, 2, 3, 5],
            "ara": {"sonra": 2, "soru": "Kan hücreleri hangileri? Birine dokun.", "hedef": "alyuvar", "dokun": ["plazma", "alyuvar"], "es": {"akyuvar": "alyuvar", "pulcuk": "alyuvar"}},
            "sor": {"soru": "Atık maddelerin ve enzimlerin bulunduğu kısma dokun.", "hedef": "plazma", "ad": "Plazma",
                    "ipucu": "Kan iki bölümden oluşuyordu. Kan hücrelerinin dışında kalan bölümü düşün."},
        },
        {
            "baslik": "Alyuvar ve akyuvar",
            "sahne": HUCRE,
            "bas": {"ac": ["plzmad"]},
            "adimlar": [
                {"s": "Önce alyuvarlar. Kana kırmızı rengi veren hücreler alyuvarlardır.", "ac": ["l-aly"], "vurgu": ["alyuvar", "l-aly"], "isaret": "l-aly"},
                {"s": "Alyuvarlar, kanda sayısı en fazla olan hücrelerdir. Bak, her yerde onlar var.", "ac": ["l-cok"], "vurgu": ["alyuvar", "l-cok"], "isaret": "alyuvar"},
                {"s": "Alyuvarlar oksijen ve karbon dioksit taşır.",
                 "ac": ["a1", "o2"], "vurgu": ["a1"], "yol": {"n": "a1", "p": ["y-a1"]}},
                {"s": "Akyuvarlar ise beyaz kan hücreleridir. Kanda en az sayıda bulunan hücreler akyuvarlardır.",
                 "kapa": ["a1", "l-cok", "l-aly"], "ac": ["l-aky", "l-az"], "vurgu": ["akyuvar", "l-aky", "l-az"], "isaret": "l-aky"},
                {"s": "Akyuvarlar, vücudun mikroplara karşı savunmasında görevlidir.",
                 "kapa": ["l-az"], "ac": ["mikrop", "ak1"], "vurgu": ["mikrop"], "yol": {"n": "ak1", "p": ["y-ak1"]}, "isaret": "mikrop"},
                {"s": "Akılda kalsın: Alyuvar en çok sayıda bulunur ve oksijen taşır. Akyuvar en az sayıda bulunur ve vücudu korur.",
                 "kapa": ["mikrop", "ak1"], "ac": ["l-aly", "l-cok", "l-az"], "vurgu": ["l-aly", "l-aky"], "isaret": "l-aky"},
            ],
            "ozet": [0, 3, 4, 5],
            "ara": {"sonra": 2, "soru": "Alyuvar hangisiydi? Dokun.", "hedef": "alyuvar", "dokun": ["alyuvar", "akyuvar", "pulcuk"], "es": {"a1": "alyuvar"}},
            "sor": {"soru": "Vücudun mikroplara karşı savunmasında görevli hücreye dokun.", "hedef": "akyuvar", "ad": "Akyuvar",
                    "ipucu": "Animasyonda mikroba doğru giden hücreyi hatırla."},
        },
        {
            "baslik": "Kan pulcukları",
            "sahne": HUCRE,
            "bas": {"ac": ["plzmad"]},
            "adimlar": [
                {"s": "Kan hücrelerinin üçüncü grubu kan pulcuklarıdır.", "ac": ["l-pul"], "vurgu": ["pulcuk", "l-pul"], "isaret": "l-pul"},
                {"s": "Diyelim ki kolun kesildi. Damarın duvarı zedelenir ve kan dışarı akmaya başlar.",
                 "kapa": ["l-pul"], "ac": ["yirtik", "sizinti", "l-yara"], "vurgu": ["l-yara"], "isaret": "yirtik"},
                {"s": "Kan pulcukları, zedelenen yerde damarların iç yüzeyinde pıhtılaşır.",
                 "ac": ["pultop"], "vurgu": ["pultop"], "yol": {"n": "pultop", "p": ["y-pul"]}, "isaret": "yirtik"},
                {"s": "Pıhtı, zedelenen kısmı tıkar ve kan kaybını önler.",
                 "kapa": ["sizinti", "pultop", "l-yara"], "ac": ["pihti", "l-pihti"], "vurgu": ["pihti", "l-pihti"], "isaret": "pihti"},
                {"s": "Böylece kanın üç hücresini tanıdın: alyuvar, akyuvar ve kan pulcukları.",
                 "kapa": ["l-pihti"], "ac": ["l-aly", "l-aky", "l-pul"], "vurgu": ["alyuvar", "akyuvar", "pulcuk"], "isaret": "l-pul"},
                {"s": "Akılda kalsın: Kan pulcukları pıhtılaşarak kan kaybını önler.", "vurgu": ["pihti", "l-pul"], "isaret": "pihti"},
            ],
            "ozet": [1, 2, 3, 5],
            "ara": {"sonra": 2, "soru": "Zedelenen yerde hangileri toplandı? Dokun.", "hedef": "pultop", "dokun": ["pultop", "alyuvar", "akyuvar"], "es": {"pulcuk": "pultop"}},
            "sor": {"soru": "Pıhtı, zedelenen yerde ne yapar?",
                    "secenekler": ["Zedelenen kısmı tıkar", "Oksijen taşır"], "dogru": 0,
                    "ipucu": "Pıhtı oluşunca yaradan dışarı akan kana ne oldu? Hatırla."},
        },
    ],
    "kartlar": {
        "Kan": {"bolum": 0, "kadar": 2, "vurgu": ["t-kan", "damarlar"], "klip": [0, 2]},
        "Kanın Görevleri": {"bolum": 0, "kadar": 6, "vurgu": ["g-tasi", "g-atik", "g-pihti", "g-koru", "g-isi"], "klip": [2, 7]},
        "Plazma": {"bolum": 1, "kadar": 4, "vurgu": ["plazma", "l-plz"], "klip": [1, 4]},
        "Alyuvar": {"bolum": 2, "kadar": 3, "vurgu": ["alyuvar", "l-aly"], "klip": [0, 3]},
        "Akyuvar": {"bolum": 2, "kadar": 5, "vurgu": ["akyuvar", "l-aky"], "klip": [3, 5]},
        "Kan Pulcukları": {"bolum": 3, "kadar": 4, "vurgu": ["pihti", "l-pihti"], "klip": [1, 4]},
    },
}
