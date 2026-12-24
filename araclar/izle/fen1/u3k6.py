# Fen u3k6 — Dolaşım Sisteminin Sağlığı · İzle verisi (kitap s. 113–115)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 113: Etkinlik Noktası-9, Mehmet örnek olayı (yağlı ve tuzlu yemek → baş ağrısı, sağlık kuruluşu, damar rahatsızlığı,
#           az hareket + yağlı/tuzlu/hazır gıda, doktorun önerileri: bu yaşam tarzından uzak durmak, yeteri kadar su,
#           az yağlı, az tuzlu, taze ve sağlıklı yiyecek, sporu hayatın parçası yapmak; uymazsa ciddi sağlık sorunları).
#   s. 114: dolaşım sistemi hayati öneme sahip; sağlığı yaşam kalitesini doğrudan etkiler; uyku düzeni, yeterli ve dengeli beslenme,
#           sosyal ve sportif faaliyetler olumlu; teknoloji bağımlılığı olumsuz.
#   s. 115: çocuklar 8–10, yetişkinler 7–9 saat; su, meyve, sebze, tam tahıl, sağlıklı yağlar (zeytinyağı, ceviz yağı, fındık yağı),
#           protein ağırlıklı besinler; hazır gıda, aşırı şeker ve tuzdan kaçınma; spor kanı hızlı dolaştırır → organlara daha fazla
#           oksijen ve besin; sosyal ve sportif faaliyetler stresten uzak tutar; uzun ekran süresi → hareketsizlik → kalbi ve
#           kan dolaşımını olumsuz etkiler; ekran süresini kısaltmak ya da düzenli aralıklarla kısa yürüyüş; Bağlantı Noktası
#           (çevrede rahatsızlık yaşayanlar olabilir, sağlığa özen göstermek, çevredekileri uyarmak).
# Bilerek alınmayanlar (Kemal'in onayı): performans görevi (s. 114), Etkinlik Noktası-10'un grup adımları, s. 116'daki Özgür
#   örneği (kan bağışı, u3k5) ve "sigara ve alkol" maddesi (testte zaten var).
# Kitap dışı basitleştirmeler (anlatımda iddia edilmez): Zeynep ve Can adları, bölüm sorularındaki durumlar (9 saat uyku,
#   televizyon izleyen baba), oturan çocukta kanın "yavaş" akması (yalnız resimde, karşılaştırma için), besinlerin görünüşü
#   (protein ağırlıklı besin olarak yumurta ve fasulye yalnız resimde), damar daralması çizilmez (kitap yalnız "damar rahatsızlığı" der).
import os, runpy

U5 = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "u3k5.py"))
kisi, yazi, akis, kalp, yatak = U5["kisi"], U5["yazi"], U5["akis"], U5["kalp"], U5["yatak"]
_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
_TEN = "#f2c9a5"


def svg(aria, ic):
    return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{aria}'>" + _ZEMIN + ic + "</svg>"


def g(id_, ic, gizli=True, tik=False, sinif=""):
    c = " ".join(x for x in (("iz-gizli" if gizli else ""), sinif) if x)
    return f"<g id='{id_}'" + (f" class='{c}'" if c else "") + (" data-tik='1'" if tik else "") + f">{ic}</g>"


def kalp_b(id_, x, y, s=2.4, gizli=False):
    """Atan kalp (iz-atis ile kasılır); iz-iyi / iz-kotu ile parlar."""
    return g(id_, kalp(x, y, s, "#ff4d6d") + f"<ellipse cx='{x - 4 * s}' cy='{y - 6 * s}' rx='{2 * s}' ry='{1.2 * s}' fill='#fff' opacity='.35'/>", gizli)


def carpi(x, y, r=16):
    return f"<path d='M{x - r},{y - r} L{x + r},{y + r} M{x + r},{y - r} L{x - r},{y + r}' stroke='#ff6b6b' stroke-width='5' stroke-linecap='round'/>"


def oturan(x, y, govde="#4f7cff", sac="#5a3a22", s=1.0, sandalye=True, kol="one"):
    """Sandalyede oturan kişi, sağa bakar; ayaklar (x, y)'de."""
    sc = f" scale({s})" if s != 1 else ""
    sn = ("<rect x='-20' y='-26' width='30' height='4' rx='2' fill='#8a6a4a'/><rect x='-22' y='-56' width='4' height='34' rx='2' fill='#8a6a4a'/>"
          "<path d='M-18,-22 L-18,0 M8,-22 L8,0' stroke='#8a6a4a' stroke-width='3'/>") if sandalye else ""
    kollar = ("<path d='M-4,-46 L8,-38 L20,-40' stroke='{0}' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>" if kol == "one"
              else "<path d='M-4,-46 L-2,-30' stroke='{0}' stroke-width='4' fill='none' stroke-linecap='round'/>").format(_TEN)
    return (f"<g transform='translate({x} {y}){sc}'>" + sn +
            "<path d='M-6,-27 L12,-27 L12,0' stroke='#2c3866' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='M-14,-28 L-12,-50 Q-11,-54 -6,-54 L0,-54 Q4,-54 4,-50 L4,-28 Z' fill='{govde}'/>" + kollar +
            f"<circle cx='-5' cy='-63' r='8.5' fill='{_TEN}'/><path d='M-13.5,-64 C-14,-73 4,-73 3.5,-64 C1,-68 -11,-68 -13.5,-64 Z' fill='{sac}'/>"
            "<circle cx='-1' cy='-63' r='1.1' fill='#1b2340'/><circle cx='-6' cy='-63' r='1.1' fill='#1b2340'/></g>")


def kosan(x, y, renk="#57d68d", s=1.0, adim=1.0):
    """Koşan (adim=1) ya da yürüyen (adim≈.55) çocuk, sağa doğru; ayaklar (x, y) çevresinde."""
    sc = f" scale({s})" if s != 1 else ""
    a = adim
    return (f"<g transform='translate({x} {y}){sc}'>"
            f"<path d='M0,-24 L{-12 * a},-10 L{-20 * a},0 M0,-24 L{12 * a},-12 L{10 * a},0' stroke='#2c3866' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='M{3 * a},-50 L0,-24' stroke='{renk}' stroke-width='11' stroke-linecap='round'/>"
            f"<path d='M{3 * a},-46 L{-10 * a},-36 L{-16 * a},-42 M{3 * a},-46 L{14 * a},-38 L{20 * a},-46' stroke='{_TEN}' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<circle cx='{5 * a}' cy='-61' r='8.5' fill='{_TEN}'/><path d='M{5 * a - 8.5},-62 C{5 * a - 9},-71 {5 * a + 9},-71 {5 * a + 8.5},-62 C{5 * a + 6},-66 {5 * a - 6},-66 {5 * a - 8.5},-62 Z' fill='#3b2a1e'/>"
            f"<circle cx='{5 * a + 4}' cy='-61' r='1.1' fill='#1b2340'/></g>")


# ---------- Sahne 1: Mehmet ----------
def _su(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-12,-16 L12,-16 L9,18 L-9,18 Z' fill='none' stroke='#c9e6ff' stroke-width='2.5'/>"
            "<path d='M-10.5,-4 L10.5,-4 L8.6,16 L-8.6,16 Z' fill='#5ab0ff'/></g>")


def _paket(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-15,-18 L-10,-23 L-5,-18 L0,-23 L5,-18 L10,-23 L15,-18 L16,18 L-16,18 Z' fill='#f4a261'/>"
            "<text x='0' y='5' text-anchor='middle' fill='#7a2e0e' font-size='9' font-weight='700'>hazır</text></g>")


def _sebze(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><circle cx='-6' cy='4' r='10' fill='#e63946'/><path d='M-6,-6 C-6,-10 -3,-12 0,-13' stroke='#6ab04c' stroke-width='2.5' fill='none'/>"
            "<path d='M6,14 L10,-6' stroke='#f4a261' stroke-width='7' stroke-linecap='round'/><path d='M10,-6 L6,-14 M10,-6 L14,-13' stroke='#6ab04c' stroke-width='2.5' stroke-linecap='round'/></g>")


def _koltuk(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-20' y='-14' width='40' height='14' rx='5' fill='#6b7394'/>"
            "<rect x='-22' y='-28' width='44' height='16' rx='6' fill='#7d86a8'/><rect x='-26' y='-18' width='8' height='20' rx='3' fill='#5a6283'/>"
            "<rect x='18' y='-18' width='8' height='20' rx='3' fill='#5a6283'/><path d='M-14,2 L-14,8 M14,2 L14,8' stroke='#5a6283' stroke-width='3'/></g>")


def _spor(x, y, s=1.0):
    return f"<g transform='translate({x} {y}) scale({s})'>" + kosan(0, 26, s=.62) + "</g>"


MEHMET = svg("Mehmet'in örnek olayı ve doktorun önerileri",
    kalp_b("bkalp", 200, 38, 1.8)
    + yazi("l-dolasim", 200, 70, ["Dolaşım sistemi"], boy=12, renk="#c9d3f2")
    # Mehmet ve masa
    + g("mehmet", kisi(112, 262, govde="#4f7cff", sac="#2b1d14", s=1.55), gizli=False)
    + "<rect x='52' y='250' width='124' height='8' rx='3' fill='#8a6a4a'/><path d='M60,258 L60,290 M168,258 L168,290' stroke='#8a6a4a' stroke-width='5'/>"
    + g("tabak", "<g transform='translate(0 26)'><ellipse cx='112' cy='220' rx='30' ry='7' fill='#f1f3f9'/><ellipse cx='104' cy='214' rx='13' ry='6' fill='#b5651d'/>"
        "<rect x='91' y='210' width='26' height='3' fill='#6ab04c'/><path d='M120,218 L126,204 M125,218 L132,206 M130,218 L136,208' stroke='#f2c14e' stroke-width='3.5' stroke-linecap='round'/>"
        "<rect x='150' y='206' width='9' height='14' rx='3' fill='#e9edf7'/><circle cx='152' cy='209' r='.9' fill='#6b7394'/><circle cx='156' cy='209' r='.9' fill='#6b7394'/></g>", gizli=False)
    + g("agri", "<path d='M80,170 L90,176 L84,180 L94,188' stroke='#ffd166' stroke-width='3' fill='none' stroke-linejoin='round'/>"
        "<path d='M144,170 L134,176 L140,180 L130,188' stroke='#ffd166' stroke-width='3' fill='none' stroke-linejoin='round'/>", sinif="iz-dalga")
    + yazi("l-mehmet", 112, 296, ["Mehmet"], boy=12, renk="#c9d3f2")
    + yazi("l-agri", 40, 182, ["şiddetli", "baş ağrısı"], boy=12, renk="#ffd166", kalin=True, ara=15)
    # doktor
    + g("doktor", kisi(312, 262, govde="#57a0ff", sac="#3a3a3a", s=1.55, onluk=True))
    + yazi("l-doktor", 312, 296, ["Doktor"], boy=12, renk="#c9d3f2")
    + yazi("l-damar", 236, 196, ["damar", "rahatsızlığı"], boy=12, renk="#ff9aa5", kalin=True, ara=15)
    # yaşam tarzı (sol üst)
    + g("i-koltuk", _koltuk(46, 124)) + yazi("l-koltuk", 46, 140, ["Az hareket"], boy=11)
    + g("i-paket", _paket(122, 104)) + yazi("l-paket", 122, 140, ["Yağlı, tuzlu,", "hazır gıda"], boy=11, ara=13)
    + g("x-yasam", carpi(46, 108, 15) + carpi(122, 104, 15))
    # doktorun önerileri (sağ üst)
    + g("i-su", _su(246, 104)) + yazi("l-su", 246, 140, ["Yeterli", "su"], boy=11, ara=13)
    + g("i-sebze", _sebze(312, 104)) + yazi("l-sebze", 312, 140, ["Taze, az yağlı,", "az tuzlu"], boy=11, ara=13)
    + g("i-spor", _spor(372, 104)) + yazi("l-spor", 372, 140, ["Spor"], boy=11)
)

# ---------- Sahne 2: Uyku ----------
UYKU = svg("Düzenli uyku: çocuklar ve yetişkinler kaç saat uyumalı",
    # pencere, ay ve yıldızlar
    "<rect x='28' y='26' width='104' height='80' rx='8' fill='#0f1530' stroke='#9fb0e0' stroke-width='3'/><path d='M80,26 L80,106 M28,66 L132,66' stroke='#9fb0e0' stroke-width='2'/>"
    "<path d='M108,38 A14,14 0 1 0 118,60 A11,11 0 1 1 108,38 Z' fill='#ffd166'/>"
    "<circle cx='46' cy='44' r='1.6' fill='#fff'/><circle cx='62' cy='54' r='1.2' fill='#fff'/><circle cx='48' cy='88' r='1.4' fill='#fff'/><circle cx='96' cy='92' r='1.2' fill='#fff'/>"
    # yatak ve uyuyan çocuk
    + yatak(168, 120, 190)
    + g("uyuyan", "<circle cx='188' cy='128' r='10' fill='" + _TEN + "'/><path d='M178,126 C178,114 198,114 198,124 C194,120 182,120 178,126 Z' fill='#5a3a22'/>"
        "<path d='M184,130 Q186,132 188,130 M191,130 Q193,132 195,130' stroke='#1b2340' stroke-width='1.1' fill='none'/>"
        "<path d='M198,124 L352,124 Q358,124 358,130 L358,142 L198,142 Q194,136 198,124 Z' fill='#4f7cff'/><path d='M212,124 L212,142 M260,124 L260,142' stroke='#3a5fd0' stroke-width='1.5'/>", gizli=False)
    + g("zzz", "<text x='212' y='104' fill='#c9d3f2' font-size='14' font-weight='700'>Z</text><text x='226' y='92' fill='#c9d3f2' font-size='12' font-weight='700'>z</text>"
        "<text x='238' y='82' fill='#c9d3f2' font-size='10' font-weight='700'>z</text>", gizli=False, sinif="iz-yavas")
    + kalp_b("ukalp", 318, 66, 2.0, gizli=True)
    + yazi("l-dinlen", 318, 104, ["Vücut dinlenir"], boy=12, renk="#c9d3f2")
    # saat çizelgesi
    + g("s-cocuk", kisi(46, 222, govde="#ff9ff3", sac="#5a3a22", kiz=True, s=.8)
        + "<rect x='76' y='190' width='160' height='22' rx='11' fill='#2c3866'/><rect id='b-cocuk' x='76' y='190' width='160' height='22' rx='11' fill='#57d68d' opacity='.85'/>")
    + yazi("l-cocuk", 156, 206, ["Çocuklar: 8–10 saat"], boy=13, kalin=True, renk="#0f2a1c")
    + g("s-yetiskin", kisi(46, 282, govde="#57a0ff", sac="#2b1d14", s=.95)
        + "<rect x='76' y='252' width='160' height='22' rx='11' fill='#2c3866'/><rect x='76' y='252' width='144' height='22' rx='11' fill='#5ab0ff' opacity='.85'/>")
    + yazi("l-yetiskin", 150, 268, ["Yetişkinler: 7–9 saat"], boy=13, kalin=True, renk="#0f1d3a")
    + yazi("l-gun", 156, 182, ["Günde ne kadar uyumalı?"], boy=12, renk="#c9d3f2")
)

# ---------- Sahne 3: Beslenme ----------
def _ekmek(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-14,14 L-14,-4 C-20,-6 -20,-18 -8,-18 L8,-18 C20,-18 20,-6 14,-4 L14,14 Z' fill='#c58a4a'/>"
            "<path d='M-10,10 L-10,-4 C-14,-6 -14,-14 -6,-14 L6,-14 C14,-14 14,-6 10,-4 L10,10 Z' fill='#e2b778'/>"
            + "".join(f"<circle cx='{a}' cy='{b}' r='1' fill='#8a5a2a'/>" for a, b in ((-4, -6), (3, -2), (-2, 4), (5, 6), (-6, 2))) + "</g>")


def _sise(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-4' y='-26' width='8' height='6' rx='1' fill='#3a5a2a'/>"
            "<path d='M-4,-20 L4,-20 L4,-12 C12,-8 12,-4 12,0 L12,16 Q12,20 8,20 L-8,20 Q-12,20 -12,16 L-12,0 C-12,-4 -12,-8 -4,-12 Z' fill='#cdd96a' stroke='#8a9a2a' stroke-width='1.5'/>"
            "<circle cx='0' cy='6' r='5' fill='#6a8a2a'/></g>")


def _ceviz(x, y):
    return (f"<g transform='translate({x} {y})'><ellipse rx='11' ry='10' fill='#a0703a'/><path d='M0,-10 L0,10' stroke='#6e4a22' stroke-width='1.5'/>"
            "<path d='M-7,-5 Q-3,-2 -7,2 Q-3,5 -7,7 M7,-5 Q3,-2 7,2 Q3,5 7,7' stroke='#6e4a22' stroke-width='1.2' fill='none'/></g>")


def _findik(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M0,-10 C8,-10 10,0 8,6 C6,11 -6,11 -8,6 C-10,0 -8,-10 0,-10 Z' fill='#b9783a'/>"
            "<path d='M-8,-4 C-4,-8 4,-8 8,-4 L6,-11 L-6,-11 Z' fill='#d8b47a'/></g>")


def _yumurta(x, y):
    return f"<g transform='translate({x} {y})'><ellipse rx='10' ry='13' fill='#f6efe2'/><ellipse cx='-3' cy='-5' rx='3' ry='4' fill='#fff' opacity='.7'/></g>"


def _fasulye(x, y):
    return (f"<g transform='translate({x} {y})'>"
            + "".join(f"<path transform='translate({a} {b}) rotate({r})' d='M-6,0 C-6,-5 6,-5 6,0 C6,3 2,2 0,4 C-2,2 -6,3 -6,0 Z' fill='#8a2a2a'/>" for a, b, r in ((-5, -4, 10), (5, 2, -20), (-3, 7, 30)))
            + "</g>")


def _cips(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-16,-22 L16,-22 L18,22 L-18,22 Z' fill='#ff6b6b'/><path d='M-16,-22 L-12,-26 L-8,-22 L-4,-26 L0,-22 L4,-26 L8,-22 L12,-26 L16,-22' fill='#ff6b6b'/>"
            "<ellipse cx='0' cy='2' rx='9' ry='6' fill='#f2c14e'/><text x='0' y='18' text-anchor='middle' fill='#fff' font-size='8' font-weight='700'>CİPS</text></g>")


def _seker(x, y):
    return (f"<g transform='translate({x} {y})'>"
            + "".join(f"<rect x='{a}' y='{b}' width='12' height='12' rx='2' fill='#ffffff' stroke='#c9d3f2' stroke-width='1'/>" for a, b in ((-14, -2), (-1, -2), (-8, -14)))
            + "</g>")


def _tuzluk(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-9,-10 L9,-10 L11,16 L-11,16 Z' fill='#e9edf7'/><path d='M-9,-10 C-9,-18 9,-18 9,-10 Z' fill='#9fb0e0'/>"
            "<circle cx='-3' cy='-14' r='1' fill='#1b2340'/><circle cx='3' cy='-14' r='1' fill='#1b2340'/><circle cx='0' cy='-16' r='1' fill='#1b2340'/>"
            "<text x='0' y='8' text-anchor='middle' fill='#6b7394' font-size='8' font-weight='700'>T</text></g>")


BESLENME = svg("Kalp ve damar sağlığı için beslenme",
    yazi("h-tercih", 120, 30, ["Tercih et"], boy=14, renk="#57d68d", kalin=True)
    + "<rect x='254' y='14' width='134' height='268' rx='14' fill='#2a1f3a' stroke='#ff6b6b' stroke-width='2' stroke-dasharray='6 5'/>"
    + yazi("h-kacin", 321, 34, ["Kaçın"], boy=14, renk="#ff9aa5", kalin=True)
    + g("su", _su(46, 84, 1.15), gizli=False, tik=True) + yazi("l-su", 46, 126, ["Su"], boy=12)
    + g("taze", "<g transform='translate(118 84)'>" + _sebze(0, 0, 1.2) + "</g>", gizli=False, tik=True) + yazi("l-taze", 118, 126, ["Meyve, sebze"], boy=12)
    + g("tahil", _ekmek(196, 86), gizli=False, tik=True) + yazi("l-tahil", 196, 126, ["Tam tahıl"], boy=12)
    + g("yaglar", _sise(36, 194) + _ceviz(76, 206) + _findik(104, 206), gizli=False, tik=True)
    + yazi("l-yag", 70, 240, ["Sağlıklı yağlar"], boy=12)
    + yazi("l-yag2", 70, 256, ["zeytin, ceviz, fındık yağı"], boy=10, renk="#c9d3f2")
    + g("protein", _yumurta(174, 198) + _fasulye(204, 206), gizli=False, tik=True)
    + yazi("l-prot", 190, 240, ["Protein ağırlıklı"], boy=12)
    + g("hazir", _cips(292, 92), gizli=False, tik=True) + yazi("l-hazir", 292, 134, ["Hazır gıda"], boy=12)
    + g("seker", _seker(352, 94), gizli=False, tik=True) + yazi("l-seker", 352, 134, ["Aşırı şeker"], boy=12)
    + g("tuz", _tuzluk(321, 200), gizli=False, tik=True) + yazi("l-tuz", 321, 238, ["Aşırı tuz"], boy=12)
    + g("x-kacin", carpi(292, 92, 22) + carpi(352, 92, 18) + carpi(321, 200, 18))
)

# ---------- Sahne 4: Spor (oturan ve koşan çocuk; altta damarları) ----------
_DS = "M24,236 L146,236"
_DK = "M226,236 L348,236"


def _tup(id_, d, x1, x2, sinif):
    return (f"<rect x='{x1}' y='226' width='{x2 - x1}' height='20' rx='10' fill='#5a1620' stroke='#b8283a' stroke-width='2'/>"
            + g(id_, akis(d, 3, "#ff4d5e", "1") + akis(d.replace("236", "231"), 1.6, "#ff8a95", ".8") + akis(d.replace("236", "241"), 1.6, "#ff8a95", ".8"),
                gizli=False, sinif=sinif))


def _organ(id_, x, y):
    return g(id_, f"<circle cx='{x}' cy='{y}' r='15' fill='#3b4a80' stroke='#9fb0e0' stroke-width='1.5'/><circle cx='{x + 3}' cy='{y - 2}' r='5' fill='#7d89c9'/>", gizli=False)


SPOR = svg("Spor yapınca kan daha hızlı dolaşır",
    g("oturan", oturan(98, 196, govde="#ff9ff3", sac="#5a3a22", s=1.25)
      + "<rect x='112' y='150' width='44' height='4' rx='2' fill='#8a6a4a'/><path d='M120,154 L120,196 M150,154 L150,196' stroke='#8a6a4a' stroke-width='3'/>",
      gizli=False, tik=True)
    + g("kosan", kosan(300, 196, s=1.3), gizli=False, tik=True)
    + g("duran", kisi(206, 196, govde="#f4a261", sac="#3a3a3a", s=1.25), gizli=False, tik=True)
    + "<path d='M240,198 L360,198' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
    + _tup("d-sol", _DS, 14, 156, "iz-agir") + _organ("o-sol", 166, 236)
    + _tup("d-sag", _DK, 216, 358, "iz-agir") + _organ("o-sag", 368, 236)
    + g("o2", "".join(f"<circle class='dm' cx='{x}' cy='{y}' r='3' fill='{c}' style='--dx:{dx}px;--dy:0px'/>"
                      for x, y, c, dx in ((326, 232, "#ff4d5e", 26), (318, 240, "#ffd166", 32), (334, 238, "#ff4d5e", 22), (322, 234, "#ffd166", 30))), sinif="iz-damla")
    + yazi("l-damar", 85, 272, ["damar"], boy=12, renk="#c9d3f2")
    + yazi("l-hizli", 287, 272, ["Kan hızlı dolaşır"], boy=13, renk="#ffd166", kalin=True)
    + yazi("l-o2", 330, 210, ["oksijen, besin"], boy=11, renk="#ffd166")
    + yazi("l-organ", 166, 222, ["organ"], boy=11, renk="#c9d3f2", anc="middle")
    + g("stres", "<path d='M276,70 C264,70 264,52 278,52 C278,38 302,34 308,46 C320,40 332,52 326,62 C334,68 328,78 318,76 L284,76 C278,76 276,74 276,70 Z' fill='#6b7394'/>"
        "<path d='M300,76 L294,90 L302,88 L296,102' stroke='#ffd166' stroke-width='3' fill='none' stroke-linejoin='round'/>")
    + yazi("l-stres", 256, 62, ["stres"], boy=12, renk="#c9d3f2", anc="end")
    + kalp_b("skalp", 360, 66, 1.6, gizli=True)
    + yazi("l-sos", 200, 30, ["Sosyal ve sportif faaliyetler"], boy=13, renk="#57d68d", kalin=True)
)

# ---------- Sahne 5: Ekran ve çevremiz ----------
_TV = ("<rect x='336' y='104' width='54' height='38' rx='4' fill='#2f3a66' stroke='#c9d3f2' stroke-width='2.5'/>"
       "<rect x='341' y='109' width='44' height='28' rx='2' fill='#5ab0ff' opacity='.6'/><path d='M356,142 L352,154 L374,154 L370,142' fill='#c9d3f2'/>")
EKRAN = svg("Uzun ekran süresi ve kısa yürüyüşler",
    # Can masada bilgisayar başında
    "<rect x='52' y='168' width='96' height='6' rx='3' fill='#8a6a4a'/><path d='M60,174 L60,224 M140,174 L140,224' stroke='#8a6a4a' stroke-width='4'/>"
    + g("bilg", "<rect x='96' y='138' width='40' height='28' rx='3' fill='#2f3a66' stroke='#c9d3f2' stroke-width='2'/><rect x='100' y='142' width='32' height='20' fill='#5ab0ff' opacity='.6'/>"
        "<path d='M92,166 L140,166' stroke='#c9d3f2' stroke-width='3' stroke-linecap='round'/>", gizli=False)
    + g("can-otur", oturan(70, 224, govde="#4f7cff", sac="#2b1d14", s=1.1), gizli=False)
    + g("can-yuru", kosan(44, 284, renk="#4f7cff", s=1.05, adim=.55))
    + "<path id='y-yuru' d='M44,284 L176,284' fill='none' stroke='none'/>"
    + g("saat", "<circle cx='42' cy='70' r='22' fill='#f1f3f9' stroke='#9fb0e0' stroke-width='3'/><path d='M42,70 L42,54 M42,70 L54,76' stroke='#1b2340' stroke-width='3.5' stroke-linecap='round'/>")
    + yazi("l-uzun", 42, 108, ["saatlerce"], boy=12, renk="#ffd166", kalin=True)
    + kalp_b("ekalp", 120, 64, 1.7)
    + yazi("l-hareketsiz", 100, 300 - 6, ["hareketsiz"], boy=12, renk="#ff9aa5", kalin=True)
    + yazi("l-yuru", 100, 294, ["kısa yürüyüş"], boy=12, renk="#57d68d", kalin=True)
    + yazi("l-kisalt", 120, 108, ["ekranı kısalt"], boy=12, renk="#57d68d", kalin=True)
    # baba koltukta televizyon izliyor
    + "<path d='M200,170 L200,124' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
    + g("baba", "<rect x='232' y='186' width='84' height='26' rx='8' fill='#6b7394'/><rect x='228' y='160' width='92' height='30' rx='10' fill='#7d86a8'/>"
        + oturan(272, 212, govde="#57a0ff", sac="#3a3a3a", s=1.15, sandalye=False, kol="yan") + _TV, gizli=False)
    + yazi("l-baba", 274, 236, ["Can'ın babası"], boy=12, renk="#c9d3f2")
    + g("balon", "<path d='M214,40 L384,40 Q392,40 392,48 L392,76 Q392,84 384,84 L262,84 L248,98 L250,84 L214,84 Q206,84 206,76 L206,48 Q206,40 214,40 Z' fill='#f1f3f9'/>"
        "<text x='299' y='58' text-anchor='middle' fill='#1b2340' font-size='12' font-weight='700'>Baba, hadi kısa bir</text>"
        "<text x='299' y='74' text-anchor='middle' fill='#1b2340' font-size='12' font-weight='700'>yürüyüş yapalım!</text>")
)

IZLE = {
    "baslik": "Kalbini ve damarlarını koru",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Çocuklar günde {8–10|4–5} saat uyumalıdır."},
            {"i": 3, "c": "Spor, kanın {hızlı|yavaş} dolaşmasını sağlar ve stresi azaltır."}],
    "bolumler": [
        {
            "baslik": "Mehmet'in hikâyesi",
            "sahne": MEHMET,
            "adimlar": [
                {"s": "Dolaşım sistemi yaşamımız için hayati öneme sahiptir. Onun sağlığı, yaşam kaliteni doğrudan etkiler.",
                 "ac": ["l-dolasim"], "sinif": {"bkalp": "+iz-atis"}, "vurgu": ["bkalp"], "isaret": "bkalp"},
                {"s": "Mehmet'i tanıyalım. Akşam yemeğinde çok yağlı ve tuzlu yiyecekler yedi. Sonra başının şiddetli bir şekilde ağrıdığını fark etti.",
                 "ac": ["agri", "l-agri", "l-mehmet"], "kapa": ["l-dolasim"], "vurgu": ["tabak"], "isaret": "tabak"},
                {"s": "Hemen sağlık kuruluşuna gitti. Doktor, testlerden sonra dolaşım sistemiyle ilgili bir damar rahatsızlığı olduğunu söyledi.",
                 "ac": ["doktor", "l-doktor", "l-damar"], "kapa": ["l-agri"], "sinif": {"bkalp": "+iz-kotu"}, "vurgu": ["l-damar"], "isaret": "doktor"},
                {"s": "Doktor, Mehmet'in yaşam tarzını sordu. Mehmet gün içinde çok hareket etmiyordu. Genellikle çok yağlı, tuzlu ve hazır gıdalar yiyordu.",
                 "ac": ["i-koltuk", "l-koltuk", "i-paket", "l-paket"], "vurgu": ["i-koltuk", "i-paket"], "isaret": "i-paket"},
                {"s": "Doktor, bu yaşam tarzından uzak durmasını söyledi. Yeteri kadar su içmeli; az yağlı, az tuzlu, taze ve sağlıklı yiyecekler yemeli.",
                 "ac": ["x-yasam", "i-su", "l-su", "i-sebze", "l-sebze"], "kapa": ["agri", "l-damar"], "vurgu": ["i-su", "i-sebze"], "isaret": "i-su"},
                {"s": "Sporu da hayatının bir parçası hâline getirmeli. Yoksa dolaşım sistemiyle ilgili ciddi sağlık sorunları yaşayabilir.",
                 "ac": ["i-spor", "l-spor"], "sinif": {"bkalp": "-iz-kotu +iz-iyi"}, "vurgu": ["i-spor"], "isaret": "i-spor"},
                {"s": "Akılda kalsın: Ne yediğin ve nasıl yaşadığın, kalbini ve damarlarını etkiler.",
                 "kapa": ["l-koltuk", "l-paket", "l-su", "l-sebze", "l-spor"], "vurgu": ["bkalp"], "isaret": "bkalp"},
            ],
            "ozet": [2, 4, 5],
            "ara": {"sonra": 3, "soru": "Mehmet'in hareketsizliğini gösteren hangisi? Dokun.", "hedef": "i-koltuk", "dokun": ["i-koltuk", "i-paket", "tabak"]},
            "sor": {"soru": "Doktor, testlerden sonra Mehmet'e nasıl bir rahatsızlığı olduğunu söyledi?",
                    "secenekler": ["Damar rahatsızlığı", "Mide rahatsızlığı"], "dogru": 0,
                    "ipucu": "Mehmet'in rahatsızlığı hangi sistemle ilgiliydi? Hatırla."},
        },
        {
            "baslik": "Düzenli uyku",
            "sahne": UYKU,
            "adimlar": [
                {"s": "Uyku düzeni, dolaşım sisteminin sağlığını olumlu etkiler. Uyurken vücudumuz dinlenir.",
                 "ac": ["ukalp", "l-dinlen"], "sinif": {"ukalp": "+iz-atis"}, "vurgu": ["uyuyan"], "isaret": "uyuyan"},
                {"s": "Vücudun dinlenmesi için çocukların günde 8 ile 10 saat uyuması gerekir.",
                 "ac": ["s-cocuk", "l-cocuk", "l-gun"], "vurgu": ["s-cocuk", "l-cocuk"], "isaret": "l-cocuk"},
                {"s": "Yetişkinlerin ise günde 7 ile 9 saat uyuması gerekir.",
                 "ac": ["s-yetiskin", "l-yetiskin"], "vurgu": ["s-yetiskin", "l-yetiskin"], "isaret": "l-yetiskin"},
                {"s": "Düzenli uyku, dolaşım sisteminin sağlığı açısından çok önemlidir.",
                 "sinif": {"ukalp": "+iz-iyi"}, "vurgu": ["ukalp"], "isaret": "ukalp"},
                {"s": "Akılda kalsın: Çocuklar günde 8 ile 10 saat uyur.",
                 "kapa": ["l-cocuk", "l-yetiskin", "l-gun"], "vurgu": ["s-cocuk"], "isaret": "s-cocuk"},
            ],
            "ozet": [1, 2, 4],
            "ara": {"sonra": 2, "soru": "Günde daha uzun uyuması gereken kim? Dokun.", "hedef": "s-cocuk", "dokun": ["s-cocuk", "s-yetiskin"]},
            "sor": {"soru": "Zeynep 7. sınıfa gidiyor ve bu gece 7 saat uyudu. Bir çocuk için bu uyku süresi yeterli mi?",
                    "secenekler": ["Evet, yeterli", "Hayır, az"], "dogru": 1,
                    "ipucu": "Çocukların günde kaç saat uyuması gerekiyordu? 7 bu aralıkta mı?"},
        },
        {
            "baslik": "Kalbe iyi gelen besinler",
            "sahne": BESLENME,
            "adimlar": [
                {"s": "Kalp ve damar sağlığın için yeterli miktarda su içmelisin.",
                 "ac": ["h-tercih", "l-su"], "vurgu": ["su"], "isaret": "su"},
                {"s": "Meyve, sebze ve tam tahıllı gıdalar yemelisin.",
                 "ac": ["l-taze", "l-tahil"], "vurgu": ["taze", "tahil"], "isaret": "taze"},
                {"s": "Zeytinyağı, ceviz yağı, fındık yağı gibi sağlıklı yağları da tercih etmelisin.",
                 "ac": ["l-yag", "l-yag2"], "vurgu": ["yaglar"], "isaret": "yaglar"},
                {"s": "Protein ağırlıklı besinler de kalp ve damarlarına iyi gelir.",
                 "ac": ["l-prot"], "vurgu": ["protein"], "isaret": "protein"},
                {"s": "Hazır gıdalardan, aşırı şeker ve tuz kullanımından ise kaçınmalısın.",
                 "ac": ["h-kacin", "l-hazir", "l-seker", "l-tuz", "x-kacin"], "vurgu": ["hazir", "seker", "tuz"], "isaret": "hazir"},
                {"s": "Akılda kalsın: Su iç, taze ve dengeli beslen; hazır gıdadan, aşırı şeker ve tuzdan kaçın.",
                 "kapa": ["l-yag", "l-yag2"], "vurgu": ["su", "taze", "hazir"], "isaret": "taze"},
            ],
            "ozet": [2, 4, 5],
            "ara": {"sonra": 3, "soru": "Protein ağırlıklı besinler hangileriydi? Dokun.", "hedef": "protein", "dokun": ["taze", "tahil", "protein"]},
            "sor": {"soru": "Kalbine ve damarlarına iyi gelen sağlıklı yağlara dokun.", "hedef": "yaglar", "ad": "Sağlıklı yağlar",
                    "ipucu": "Kuark sağlıklı yağları sayarken hangi besinler parlamıştı? Hatırla."},
        },
        {
            "baslik": "Spor ve sosyal faaliyetler",
            "sahne": SPOR,
            "adimlar": [
                {"s": "Bir çocuk oturuyor, biri ayakta duruyor, biri koşuyor. Altta oturan ve koşan çocuğun damarındaki kanı görüyorsun.",
                 "ac": ["l-damar", "l-organ"], "vurgu": ["d-sol", "d-sag"], "isaret": "d-sol"},
                {"s": "Spor yapmak, kanın vücutta hızlı dolaşmasını sağlar.",
                 "ac": ["l-hizli"], "sinif": {"d-sag": "-iz-agir +iz-hizli"}, "vurgu": ["kosan"], "isaret": "kosan", "sure": 3600},
                {"s": "Böylece organlara daha fazla oksijen ve besin iletilir.",
                 "ac": ["o2", "l-o2"], "vurgu": ["o-sag"], "isaret": "o-sag"},
                {"s": "Sosyal ve sportif faaliyetler de önemlidir. Bu faaliyetler kişiyi stresten uzak tutar.",
                 "ac": ["l-sos", "stres", "l-stres"], "vurgu": ["stres"], "isaret": "stres"},
                {"s": "Stres uzaklaşınca kalp ve damar sağlığı korunur.",
                 "kapa": ["stres", "l-stres"], "ac": ["skalp"], "sinif": {"skalp": "+iz-atis +iz-iyi"}, "vurgu": ["skalp"], "isaret": "skalp"},
                {"s": "Akılda kalsın: Spor yapınca kan hızlı dolaşır, organlara daha çok oksijen ve besin gider.",
                 "kapa": ["o2", "l-o2", "l-hizli", "l-sos", "skalp"], "sinif": {"d-sag": "-iz-hizli +iz-agir"}, "vurgu": ["kosan"], "isaret": "kosan"},
            ],
            "ozet": [1, 2, 5],
            "ara": {"sonra": 2, "soru": "Hangi damarda kan daha yavaş akıyor? Dokun.", "hedef": "d-sol", "dokun": ["d-sol", "d-sag"], "es": {"oturan": "d-sol", "kosan": "d-sag"}},
            "sor": {"soru": "Organlarına daha fazla oksijen ve besin iletilen çocuğa dokun.", "hedef": "kosan", "ad": "Koşan çocuk",
                    "ipucu": "Kanın hızlı dolaşmasını hangi davranış sağlıyordu? Hatırla."},
        },
        {
            "baslik": "Ekran ve çevremiz",
            "sahne": EKRAN,
            "adimlar": [
                {"s": "Can saatlerdir bilgisayar başında. Uzun süre ekran başında vakit geçirmek hareketsiz kalmaya neden olur.",
                 "ac": ["saat", "l-uzun", "l-hareketsiz"], "vurgu": ["bilg"], "isaret": "bilg"},
                {"s": "Bu durum kalbi ve kan dolaşımını olumsuz etkiler. Dolaşım sistemi rahatsızlıklarına yol açar.",
                 "sinif": {"ekalp": "+iz-kotu"}, "vurgu": ["ekalp"], "isaret": "ekalp"},
                {"s": "Teknoloji bağımlılığının da dolaşım sistemi sağlığına olumsuz etkileri vardır.",
                 "vurgu": ["bilg", "ekalp"], "isaret": "bilg"},
                {"s": "Ne yapmalı? Ekran karşısında geçirdiğin süreyi kısaltmalı ya da düzenli aralıklarla kısa yürüyüşler yapmalısın.",
                 "kapa": ["can-otur", "l-hareketsiz", "l-uzun", "saat"], "ac": ["can-yuru", "l-yuru", "l-kisalt"],
                 "sinif": {"ekalp": "-iz-kotu +iz-iyi +iz-atis"}, "yol": {"n": "can-yuru", "p": ["y-yuru"]}, "isaret": "can-yuru"},
                {"s": "Çevrende dolaşım sistemi rahatsızlığı yaşayan insanlar olabilir. Kendi sağlığına özen göster, çevrendekileri de uyar.",
                 "ac": ["l-baba", "balon"], "vurgu": ["balon"], "isaret": "balon"},
                {"s": "Akılda kalsın: Ekran süreni kısalt, aralarda kısa yürüyüş yap.",
                 "kapa": ["balon", "l-yuru", "l-kisalt"], "vurgu": ["can-yuru"], "isaret": "can-yuru"},
            ],
            "ozet": [0, 3, 4],
            "ara": {"sonra": 2, "soru": "Can'ı hareketsiz bırakan neydi? Dokun.", "hedef": "bilg", "dokun": ["bilg", "saat", "ekalp"]},
            "sor": {"soru": "Can'ın babası saatlerdir televizyon izliyor. Can, babasının dolaşım sistemi sağlığı için ne yapabilir?",
                    "secenekler": ["Ona yanına atıştırmalık getirebilir", "Onu uyarıp kısa bir yürüyüşe davet edebilir"], "dogru": 1,
                    "ipucu": "Uzun süre ekran karşısında kalan biri için iki şey önerilmişti. Hangisi hareket ettirir?"},
        },
    ],
    "kartlar": {
        "Sağlıklı Dolaşım": {"bolum": 0, "kadar": 1, "vurgu": ["bkalp", "l-dolasim"], "klip": [0, 1]},
        "Düzenli Uyku": {"bolum": 1, "kadar": 3, "vurgu": ["s-cocuk", "l-cocuk"], "klip": [0, 4]},
        "Dengeli Beslenme": {"bolum": 2, "kadar": 5, "vurgu": ["su", "taze", "tahil", "yaglar", "protein", "hazir"], "klip": [0, 5]},
        "Spor ve Sosyal Faaliyetler": {"bolum": 3, "kadar": 3, "vurgu": ["kosan", "o-sag"], "klip": [1, 5]},
        "Uzun Ekran Süresi": {"bolum": 4, "kadar": 2, "vurgu": ["bilg", "ekalp"], "klip": [0, 4]},
        "Yağlı, Tuzlu ve Hazır Gıdalar": {"bolum": 0, "kadar": 4, "vurgu": ["i-paket", "i-koltuk"], "klip": [1, 5]},
    },
}
