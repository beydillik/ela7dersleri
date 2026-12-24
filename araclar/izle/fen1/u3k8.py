# Fen u3k8 — Solunum Sağlığı ve Bağımlılık · İzle verisi (kitap s. 123, 125, 126, 128)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 123: Etkinlik Noktası-13, Elif örnek olayı (yoğun araç trafiği ve fabrikalar hava kirliliğine yol açar; bu kirlilik solunum
#           sistemi sağlığını olumsuz etkiler; nefes darlığı, öksürük gibi rahatsızlıklar).
#   s. 125: bağımlılığın tanımı; kontrolsüz kullanılan her madde ya da yapılan her davranış bağımlılık oluşturabilir; "dikkat
#           edilmelidir" listesi: aşırı kilodan kaçınma, besinleri yeterli ve dengeli alma → diyaframın hareketi kolaylaşır,
#           soluk alış-verişi rahatlar; spor nefes alıp verme ihtiyacını artırır → akciğerleri ve solunum kaslarını güçlendirir;
#           temiz havada yürüyüş ya da egzersiz, kirli ve tozlu ortamlardan uzak durma, kapalı mekânları havalandırma.
#           (Kitap metninde liste "Aşırı kilo" maddesiyle başlıyor; PDF olmadığı için baştaki maddeler doğrulanamadı, kullanılmadı.)
#   s. 126: bağımlılık yapıcı maddeler solunum ve dolaşım sistemi rahatsızlıklarına yol açabilir; sosyal çevre ve aile ilişkileri;
#           Hilâl-i Ahdar (Birinci Dünya Savaşı, Dr. Mazhar Osman Uzman ve arkadaşları, 5 Mart 1920, "yeşil hilal", bugün Yeşilay);
#           1–7 Mart Yeşilay Haftası (bağımlılıkla mücadeleye dikkat çekmek için); tütün, teknoloji, kumar bağımlılığı;
#           Yeşilay Danışmanlık Merkezi (ücretsiz); aile hekimi, devlet hastanelerinin psikiyatri poliklinikleri; aile ve çevre
#           desteği; Yeşil Dedektör; ALO 171 Sigara Bırakma Danışma Hattı.
#   s. 128: Neler Öğrendik? D/Y doğruları: tütün ürünlerinden uzak durmak, güzel kokan kimyasal maddeleri rahatlıkla koklamamak,
#           ağızdan değil burundan nefes almak, tozlu ortamda maske, kapalı ortamları belirli aralıklarla havalandırmak.
# Bilerek alınmayanlar (Kemal'in onayı): Elif'in hikâyesi (metinli test sorusunun ve bir test sorusunun cevabı; hava kirliliği
#   genel bir şehir sahnesiyle anlatılır), iki performans görevi, Etkinlik Noktası-13/14'ün grup adımları, "tartışınız" soruları,
#   s. 128 labirent, Yeşilay logosu (yalnız yazı), Dr. Mazhar Osman Uzman'ın resmi, Dumansız Hava Sahası Denetim Sistemi ayrıntısı.
# Önceki konudan / genel bilgi: bölüm 1 adım 1 ("büyük şehirlerde çok sayıda araç vardır", genel bilgi) ve adım 3 ("burnumuzdan
#   akciğerlerimize kadar gider", u3k7 solunum yolu). Sahnedeki "davranış (ör. teknoloji)" etiketi kitabın Yeşilay çalışma
#   alanlarından (teknoloji bağımlılığı, s. 126) türetildi.
# Kitap dışı basitleştirmeler (anlatımda iddia edilmez): kirli havanın gri parçacık olarak gösterilmesi, akciğerin grileşmesi,
#   aile bağlarının yeşil/kırmızı çizgiyle gösterilmesi, bölüm 3 sorusundaki gözlük ve kulaklık (çeldirici eşyalar), tütünün
#   yasak işareti içinde sigara simgesiyle gösterilmesi (sigara içen kimse çizilmez).
import os, runpy

_D = os.path.dirname(os.path.abspath(__file__))
U6 = runpy.run_path(os.path.join(_D, "u3k6.py"))
U7 = runpy.run_path(os.path.join(_D, "u3k7.py"))
kisi, yazi, kalp, kosan, carpi = U6["kisi"], U6["yazi"], U6["kalp"], U6["kosan"], U6["carpi"]
_su, _ekmek, _yumurta, _sise, _sebze = U6["_su"], U6["_ekmek"], U6["_yumurta"], U6["_sise"], U6["_sebze"]
_G_SAG, _G_SOL, _KABURGA = U7["_G_SAG"], U7["_G_SOL"], U7["_KABURGA"]
_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
_TEN = "#f2c9a5"


def svg(aria, ic):
    return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{aria}'>" + _ZEMIN + ic + "</svg>"


def g(id_, ic, gizli=True, tik=False, sinif=""):
    c = " ".join(x for x in (("iz-gizli" if gizli else ""), sinif) if x)
    return f"<g id='{id_}'" + (f" class='{c}'" if c else "") + (" data-tik='1'" if tik else "") + f">{ic}</g>"


def tik_isaret(x, y, r=10):
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='#57d68d'/>"
            f"<path d='M{x - r * .45},{y} L{x - r * .1},{y + r * .4} L{x + r * .5},{y - r * .35}' stroke='#0f2a1c' stroke-width='2.6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")


def govde(x, y, s=1.0):
    """Önden bakan gövde silüeti (baş + gövde); (x, y) boynun altı."""
    return (f"<g transform='translate({x} {y}) scale({s})'><circle cx='0' cy='-20' r='16' fill='{_TEN}'/>"
            "<path d='M-3,-20 L-1,-14 L-4,-13' stroke='#c98f6a' stroke-width='1.6' fill='none' stroke-linecap='round'/>"
            "<circle cx='-6' cy='-23' r='1.6' fill='#1b2340'/><circle cx='6' cy='-23' r='1.6' fill='#1b2340'/>"
            "<path d='M-30,8 Q-30,0 -20,0 L20,0 Q30,0 30,8 L34,160 L-34,160 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/></g>")


def akciger(x, y, s=1.0):
    """İki akciğer + soluk borusu; (x, y) soluk borusunun üstü."""
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,0 L0,30 M0,30 C-3,36 -8,38 -12,40 M0,30 C3,36 8,38 12,40' stroke='#cfe8f5' stroke-width='4' fill='none' stroke-linecap='round'/>"
            "<path d='M-5,32 C-16,24 -28,30 -30,48 C-32,74 -30,104 -26,124 C-16,128 -8,126 -5,120 Z' fill='#e88b9b' stroke='#c9637a' stroke-width='1.4'/>"
            "<path d='M5,32 C16,24 28,30 30,48 C32,74 30,104 26,124 C16,128 8,126 5,120 Z' fill='#e88b9b' stroke='#c9637a' stroke-width='1.4'/></g>")


# =====================================================================================================================
# Sahne 1: şehir — yoğun araç trafiği ve fabrikalar havayı kirletir
# =====================================================================================================================
def _araba(x, y, renk):
    return (f"<g transform='translate({x} {y})'><path d='M-26,0 L-26,-10 Q-26,-14 -22,-14 L-14,-14 L-8,-24 L12,-24 L20,-14 L24,-14 Q28,-14 28,-10 L28,0 Z' fill='{renk}'/>"
            "<path d='M-6,-21 L-1,-21 L-1,-15 L-11,-15 Z M2,-21 L10,-21 L16,-15 L2,-15 Z' fill='#bfe3ff'/>"
            "<circle cx='-14' cy='0' r='6' fill='#1b2340' stroke='#9fb0e0' stroke-width='2'/><circle cx='16' cy='0' r='6' fill='#1b2340' stroke='#9fb0e0' stroke-width='2'/></g>")


def _bulut(x, y, s, renk="#8a93ad", op=".85"):
    return (f"<g transform='translate({x} {y}) scale({s})' opacity='{op}'><circle cx='-14' cy='4' r='12' fill='{renk}'/><circle cx='2' cy='-4' r='15' fill='{renk}'/>"
            f"<circle cx='18' cy='4' r='11' fill='{renk}'/><rect x='-26' y='4' width='54' height='12' rx='6' fill='{renk}'/></g>")


_BINALAR = "".join(
    f"<rect x='{x}' y='{y}' width='{w}' height='{244 - y}' fill='#33406f' stroke='#41508a' stroke-width='1.5'/>"
    + "".join(f"<rect x='{x + 5 + i * 10}' y='{yy}' width='5' height='7' fill='#ffd166' opacity='.55'/>"
              for i in range((w - 6) // 10) for yy in range(y + 8, 236, 16))
    for x, y, w in ((16, 132, 36), (54, 104, 30), (86, 150, 40)))
_FABRIKA = ("<path d='M130,244 L130,190 L152,176 L152,190 L174,176 L174,190 L196,176 L196,190 L236,190 L236,244 Z' fill='#4a5680' stroke='#5d6a99' stroke-width='1.5'/>"
            "<rect x='202' y='120' width='14' height='70' fill='#5d6a99'/><rect x='220' y='136' width='12' height='54' fill='#5d6a99'/>"
            "<rect x='202' y='126' width='14' height='5' fill='#ff6b6b'/><rect x='220' y='142' width='12' height='5' fill='#ff6b6b'/>"
            + "".join(f"<rect x='{x}' y='206' width='12' height='12' fill='#ffd166' opacity='.5'/>" for x in (140, 162, 184, 210)))
_YOL = ("<rect x='10' y='244' width='240' height='40' fill='#262d48'/>"
        + "".join(f"<rect x='{x}' y='262' width='16' height='3' fill='#c9d3f2' opacity='.6'/>" for x in range(18, 246, 30)))

SEHIR = svg("Şehirde araç trafiği ve fabrikalar havayı kirletir; kirli hava akciğerlere gider",
    _BINALAR + g("fabrika", _FABRIKA, gizli=False) + _YOL
    + g("arac", _araba(56, 276, "#ff6b6b") + _araba(150, 276, "#5ab0ff") + _araba(222, 276, "#f2c14e"), gizli=False)
    + g("egzoz", _bulut(22, 268, .45) + _bulut(116, 268, .45) + _bulut(188, 268, .45), sinif="iz-kipir")
    + g("duman", _bulut(214, 98, .9) + _bulut(186, 70, 1.1) + _bulut(140, 52, 1.2) + _bulut(236, 112, .7), sinif="iz-yavas")
    + g("pus", "<rect x='10' y='20' width='240' height='224' rx='12' fill='#8a93ad' opacity='.22'/>")
    + yazi("l-trafik", 130, 298, ["Yoğun araç trafiği"], boy=12, renk="#c9d3f2", kalin=True)
    + yazi("l-fabrika", 183, 238, ["Fabrika"], boy=12, renk="#1b2340", kalin=True)
    + yazi("l-kirli", 70, 40, ["Hava kirliliği"], boy=14, renk="#ffd166", kalin=True)
    # sağ panel: kişi ve akciğerler
    + "<path d='M258,24 L258,288' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
    + govde(326, 80) + g("akc1", akciger(326, 82, 1.0), gizli=False)
    + g("akc1-kir", "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#5b6178'/>" for x, y, r in
                            ((310, 140, 3), (300, 162, 2.5), (314, 178, 3.2), (306, 196, 2.4), (342, 146, 2.8), (350, 170, 3), (338, 188, 2.6), (346, 200, 2.2))))
    + "<path id='y-kirli' d='M200,60 C240,30 290,40 326,66 L326,104 L310,150' fill='none' stroke='none'/>"
    + "<g id='parca' class='iz-gizli' transform='translate(200 60)'><circle r='4' fill='#6b7394'/><circle cx='-8' cy='4' r='3' fill='#6b7394'/>"
    "<circle cx='7' cy='6' r='2.5' fill='#6b7394'/><circle cx='2' cy='-8' r='2.5' fill='#6b7394'/></g>"
    + g("oksur", "<path d='M344,58 L356,54 M346,64 L360,64 M344,70 L356,74' stroke='#ffd166' stroke-width='2.6' stroke-linecap='round'/>", sinif="iz-dalga")
    + yazi("l-sorun", 326, 262, ["nefes darlığı,", "öksürük"], boy=12, renk="#ff9aa5", kalin=True, ara=15)
)

# =====================================================================================================================
# Sahne 2: dengeli beslenme, diyafram ve spor
# =====================================================================================================================
_TABAK = ("<ellipse cx='84' cy='108' rx='66' ry='54' fill='#e9edf7'/><ellipse cx='84' cy='108' rx='54' ry='43' fill='none' stroke='#c9d3f2' stroke-width='2'/>"
          + _ekmek(60, 92) + _yumurta(106, 86) + _sebze(64, 128) + f"<g transform='translate(106 128) scale(.75)'>{_sise(0, 0)}</g>")
_TARTI = ("<rect x='26' y='222' width='56' height='36' rx='8' fill='#c9d3f2'/><circle cx='54' cy='236' r='10' fill='#1b2340'/>"
          "<path d='M54,236 L61,230' stroke='#ff6b6b' stroke-width='2.5' stroke-linecap='round'/><rect x='34' y='250' width='40' height='4' rx='2' fill='#9fb0e0'/>")
_GOGUS_KUCUK = ("<g transform='translate(112 52) scale(.62)'>"
                "<path d='M140,30 Q140,18 154,18 L246,18 Q260,18 260,30 L266,240 L134,240 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
                "<g class='akc-sis'>" + _KABURGA
                + f"<g id='akc2'><path d='{_G_SAG}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.4'/><path d='{_G_SOL}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.4'/></g>"
                "<path d='M200,0 L200,64 C196,72 186,78 176,84 M200,64 C204,72 214,78 224,84' stroke='#cfe8f5' stroke-width='7' fill='none' stroke-linecap='round'/></g>"
                "<path id='dyf2' class='dyf' d='M132,226 C160,178 240,178 268,226' stroke='#d4704f' stroke-width='8' fill='none' stroke-linecap='round'/></g>")
_AGAC = ("<rect x='362' y='150' width='10' height='50' fill='#8a6a4a'/><circle cx='367' cy='132' r='26' fill='#3fa34d'/>"
         "<circle cx='352' cy='146' r='16' fill='#4cbf5c'/><circle cx='382' cy='146' r='15' fill='#4cbf5c'/>")

BESLEN = svg("Dengeli beslenme diyaframın hareketini kolaylaştırır; spor akciğerleri güçlendirir",
    g("tabak", _TABAK, gizli=False)
    + g("su", _su(170, 98, .95), gizli=False)
    + yazi("l-dengeli", 98, 30, ["Yeterli ve dengeli"], boy=14, renk="#57d68d", kalin=True)
    + yazi("l-besin", 98, 180, ["karbonhidrat, protein, yağ,", "vitamin, su, mineral"], boy=11, renk="#c9d3f2", ara=14)
    + g("kilo", _TARTI) + g("x-kilo", carpi(54, 240, 22))
    + yazi("l-kilo", 54, 282, ["aşırı kilodan kaçın"], boy=11, renk="#ff9aa5", kalin=True)
    + g("gs", _GOGUS_KUCUK, gizli=False)
    + yazi("l-dyf", 236, 208, ["Diyafram"], boy=12, renk="#ffb38a", kalin=True)
    + yazi("l-rahat", 236, 224, ["rahat hareket eder"], boy=11, renk="#57d68d")
    + g("park", _AGAC + "<path d='M300,252 L396,252' stroke='#3fa34d' stroke-width='4' stroke-linecap='round'/>")
    + g("kosan", kosan(330, 252, renk="#57d68d", s=1.2), sinif="iz-kipir")
    + yazi("l-temiz", 366, 98, ["temiz hava"], boy=11, renk="#9ad1ff")
    + yazi("l-ihtiyac", 236, 248, ["nefes ihtiyacı artar"], boy=12, renk="#ffd166", kalin=True)
    + yazi("l-guc", 236, 272, ["Akciğerler ve solunum", "kasları güçlenir"], boy=12, renk="#57d68d", kalin=True, ara=15)
)

# =====================================================================================================================
# Sahne 3: temiz hava — havalandırma, tozlu ortamda maske, burundan nefes, kimyasal koklamamak
# =====================================================================================================================
_PEN_KAPALI = ("<rect x='62' y='44' width='86' height='78' fill='#1b2340'/><rect x='62' y='44' width='43' height='78' fill='#2f3a66' stroke='#c9d3f2' stroke-width='3'/>"
               "<rect x='105' y='44' width='43' height='78' fill='#2f3a66' stroke='#c9d3f2' stroke-width='3'/>")
_PEN_ACIK = ("<rect x='62' y='44' width='86' height='78' fill='#5ab0ff' opacity='.55'/><circle cx='88' cy='70' r='10' fill='#ffd166'/>"
             "<circle cx='126' cy='106' r='14' fill='#3fa34d'/><rect x='124' y='112' width='4' height='10' fill='#8a6a4a'/>"
             "<path d='M62,44 L46,52 L46,130 L62,122 Z M148,44 L164,52 L164,130 L148,122 Z' fill='#2f3a66' stroke='#c9d3f2' stroke-width='3' stroke-linejoin='round'/>"
             "<rect x='62' y='44' width='86' height='78' fill='none' stroke='#c9d3f2' stroke-width='3'/>")


def _maske_ikon(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-16,-8 Q0,-14 16,-8 L14,8 Q0,16 -14,8 Z' fill='#e9f6ff' stroke='#9ad1ff' stroke-width='1.5'/>"
            "<path d='M-12,-3 L12,-3 M-12,3 L12,3' stroke='#9ad1ff' stroke-width='1'/>"
            "<path d='M-16,-6 C-24,-8 -24,6 -15,6 M16,-6 C24,-8 24,6 15,6' stroke='#e9f6ff' stroke-width='1.6' fill='none'/></g>")


def _gozluk(x, y):
    return (f"<g transform='translate({x} {y})'><circle cx='-9' cy='0' r='7.5' fill='#5ab0ff' fill-opacity='.35' stroke='#c9d3f2' stroke-width='2.4'/>"
            "<circle cx='9' cy='0' r='7.5' fill='#5ab0ff' fill-opacity='.35' stroke='#c9d3f2' stroke-width='2.4'/>"
            "<path d='M-2,-1 Q0,-3 2,-1 M-16,-2 L-21,-6 M16,-2 L21,-6' stroke='#c9d3f2' stroke-width='2.2' fill='none' stroke-linecap='round'/></g>")


def _kulaklik(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-13,4 L-13,-2 A13,13 0 0 1 13,-2 L13,4' stroke='#c9d3f2' stroke-width='3' fill='none'/>"
            "<rect x='-18' y='0' width='9' height='14' rx='3' fill='#ff6b6b'/><rect x='9' y='0' width='9' height='14' rx='3' fill='#ff6b6b'/></g>")


def _sprey(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-9' y='-8' width='18' height='30' rx='4' fill='#c77dff'/><rect x='-5' y='-15' width='10' height='7' fill='#9fb0e0'/>"
            "<rect x='-2' y='-19' width='9' height='4' fill='#9fb0e0'/><path d='M10,-18 L22,-24 M10,-17 L24,-17 M10,-16 L22,-10' stroke='#e9d5ff' stroke-width='1.6' stroke-linecap='round'/>"
            "<circle cx='0' cy='6' r='4' fill='#fff' opacity='.6'/></g>")


def _profil(x, y):
    """Yandan yüz; burundan giren hava oku."""
    return (f"<g transform='translate({x} {y})'><path d='M18,-22 C2,-24 -6,-12 -6,-2 L-12,4 L-6,6 L-6,12 Q-6,20 6,20 L18,20 Z' fill='{_TEN}'/>"
            "<path d='M18,-22 C30,-26 34,-6 26,8 C24,16 20,20 18,20 Z' fill='#5a3a22'/><circle cx='2' cy='-6' r='1.6' fill='#1b2340'/>"
            "<path d='M-2,13 L4,13' stroke='#a35a4a' stroke-width='1.6' stroke-linecap='round'/></g>")


ODA = svg("Kapalı yeri havalandır, tozlu ortamda maske kullan, burundan nefes al, kimyasal koklama",
    # sol üst: oda
    "<rect x='14' y='14' width='184' height='164' rx='12' fill='#26305a'/>"
    + g("pen-kapali", _PEN_KAPALI, gizli=False) + g("pen-acik", _PEN_ACIK)
    + g("bayat", "".join(f"<circle cx='{x}' cy='{y}' r='2.6' fill='#8a93ad'/>" for x, y in
                         ((30, 140), (52, 152), (78, 146), (104, 156), (134, 142), (160, 152), (182, 140), (44, 98), (176, 96), (30, 60), (182, 64))),
        gizli=False, sinif="iz-yavas")
    + g("taze", "".join(f"<path class='iz-akis' d='M{x},{y} L{x2},{y2}' stroke='#9ad1ff' stroke-width='3' stroke-linecap='round'/>" for x, y, x2, y2 in
                        ((90, 126, 70, 160), (105, 126, 105, 166), (120, 126, 140, 160))))
    + yazi("l-havalandir", 106, 172, ["belirli aralıklarla havalandır"], boy=11, renk="#9ad1ff", kalin=True)
    + yazi("l-oda", 106, 32, ["Kapalı yer"], boy=12, renk="#c9d3f2")
    # sağ üst: tozlu ortam
    + "<rect x='206' y='14' width='182' height='164' rx='12' fill='#3a3248'/>"
    + g("toz", "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#b9986a' opacity='.8'/>" for x, y, r in
                       ((226, 60, 3), (240, 96, 2.4), (252, 132, 3.2), (232, 150, 2.2), (262, 70, 2.6), (330, 60, 3), (320, 120, 2.4), (340, 150, 3),
                        (276, 40, 2.2), (316, 36, 2.6), (248, 116, 2), (334, 92, 2.2))), sinif="iz-kipir")
    + g("cocuk", kisi(288, 170, govde="#f4a261", sac="#3b2a1e", s=2.0), gizli=False)
    + g("maskeli", _maske_ikon(288, 105, .62))
    + yazi("l-toz", 232, 34, ["tozlu ortam"], boy=12, renk="#e2c49a", kalin=True, anc="start")
    + yazi("l-maske", 230, 112, ["maske"], boy=12, renk="#9ad1ff", kalin=True)
    + g("maske", _maske_ikon(360, 54, 1.0), gizli=False, tik=True)
    + g("gozluk", _gozluk(360, 100), gizli=False, tik=True)
    + g("kulaklik", _kulaklik(360, 140), gizli=False, tik=True)
    # alt: iki kural kartı
    + g("k-burun", "<rect x='14' y='188' width='184' height='100' rx='12' fill='#22304f' stroke='#57d68d' stroke-width='2'/>"
        + _profil(70, 240) + "<path d='M36,224 L56,236' stroke='#9ad1ff' stroke-width='3' stroke-linecap='round'/><path d='M49,236 L57,237 L54,229' stroke='#9ad1ff' stroke-width='3' fill='none' stroke-linecap='round'/>"
        + tik_isaret(176, 206))
    + yazi("l-burun", 140, 236, ["Burundan", "nefes al"], boy=13, renk="#8ff0b4", kalin=True, ara=16)
    + yazi("l-agiz", 140, 274, ["ağızdan değil"], boy=11, renk="#c9d3f2")
    + g("k-koku", "<rect x='206' y='188' width='182' height='100' rx='12' fill='#22304f' stroke='#ff6b6b' stroke-width='2'/>"
        + _sprey(244, 244) + carpi(244, 240, 20))
    + yazi("l-koku", 318, 230, ["Güzel kokan", "kimyasalları", "koklama"], boy=12, renk="#ff9aa5", kalin=True, ara=15)
)

# =====================================================================================================================
# Sahne 4: bağımlılık — tanım, madde ve davranış, solunum ve dolaşım, aile ve çevre
# =====================================================================================================================
_YASAK = ("<circle cx='0' cy='0' r='24' fill='#f1f3f9' stroke='#e63946' stroke-width='5'/>"
          "<rect x='-17' y='-4' width='26' height='8' fill='#fff' stroke='#9fb0e0' stroke-width='1'/><rect x='9' y='-4' width='8' height='8' fill='#f4a261'/>"
          "<path d='M-17,-17 L17,17' stroke='#e63946' stroke-width='5' stroke-linecap='round'/>")
_TELEFON = ("<rect x='-12' y='-20' width='24' height='40' rx='4' fill='#2f3a66' stroke='#c9d3f2' stroke-width='2'/>"
            "<rect x='-8' y='-14' width='16' height='24' fill='#5ab0ff' opacity='.7'/><circle cx='0' cy='15' r='2' fill='#c9d3f2'/>")

BAGIM = svg("Bağımlılık: bırakmak istese de bırakamamak; solunum ve dolaşım sistemine, aile ve çevre ilişkilerine zarar",
    yazi("l-tanim", 200, 28, ["Zarar verse de bir maddeyi", "almaya devam etmek"], boy=13, renk="#fff", kalin=True, ara=16)
    + yazi("l-birakamaz", 200, 72, ["Bırakmak istese de bırakamaz"], boy=13, renk="#ffd166", kalin=True)
    # sol: madde ve davranış
    + g("madde", f"<g transform='translate(70 128)'>{_YASAK}</g>")
    + g("dongu", "<circle cx='70' cy='128' r='34' stroke='#ffd166' stroke-width='3' fill='none' stroke-dasharray='6 5'/>", sinif="iz-yavas")
    + yazi("l-madde", 70, 178, ["madde", "(tütün ürünleri)"], boy=11, renk="#c9d3f2", ara=13)
    + g("davranis", f"<g transform='translate(70 226)'>{_TELEFON}</g>")
    + yazi("l-davranis", 70, 264, ["davranış", "(ör. teknoloji)"], boy=11, renk="#c9d3f2", ara=13)
    # orta: vücut
    + govde(200, 124, .8) + g("akc4", akciger(200, 126, .78), gizli=False)
    + g("kalp4", kalp(210, 178, 1.5, "#ff4d6d"), gizli=False)
    + yazi("l-sistem", 200, 270, ["solunum ve", "dolaşım sistemi"], boy=11, renk="#ff9aa5", kalin=True, ara=13)
    # sağ: aile ve çevre
    + kisi(296, 214, govde="#57a0ff", sac="#2b1d14", s=1.2) + kisi(336, 214, govde="#ff9ff3", sac="#5a3a22", kiz=True, s=1.0)
    + kisi(372, 214, govde="#57d68d", sac="#3a3a3a", s=1.15)
    + g("bag-iyi", "<path d='M304,156 Q320,140 332,162 M342,162 Q356,140 366,156' stroke='#57d68d' stroke-width='3' fill='none' stroke-linecap='round'/>", gizli=False)
    + g("bag-kotu", "<path d='M304,156 Q312,146 318,150 M326,154 Q330,156 332,162 M342,162 Q348,148 352,148 M360,148 Q364,150 366,156' stroke='#ff6b6b' stroke-width='3' fill='none' stroke-linecap='round'/>")
    + yazi("l-iliski", 334, 242, ["aile ve çevreyle", "ilişkiler"], boy=11, renk="#c9d3f2", ara=13)
    + "<path d='M134,90 L134,284 M266,90 L266,284' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
)

# =====================================================================================================================
# Sahne 5: Yeşilay ve destek
# =====================================================================================================================
_TAKVIM = ("<rect x='24' y='218' width='76' height='70' rx='8' fill='#f1f3f9'/><rect x='24' y='218' width='76' height='20' rx='8' fill='#2e9d5b'/>"
           "<rect x='24' y='230' width='76' height='8' fill='#2e9d5b'/><text x='62' y='233' text-anchor='middle' fill='#fff' font-size='12' font-weight='700'>MART</text>"
           "<text x='62' y='274' text-anchor='middle' fill='#1b2340' font-size='24' font-weight='700'>1–7</text>")
_HASTANE = ("<rect x='-28' y='-20' width='56' height='40' fill='#e9edf7'/><rect x='-6' y='4' width='12' height='16' fill='#5ab0ff'/>"
            "<rect x='-6' y='-16' width='12' height='12' fill='#ff6b6b'/><rect x='-2' y='-20' width='4' height='20' fill='#fff'/><rect x='-10' y='-12' width='20' height='4' fill='#fff'/>"
            + "".join(f"<rect x='{x}' y='-12' width='8' height='8' fill='#9fb0e0'/>" for x in (-24, 16)))

YESIL = svg("Yeşilay: Hilâl-i Ahdar, Yeşilay Haftası, danışmanlık; ALO 171, Yeşil Dedektör, hastane, aile desteği",
    g("tarih", "<rect x='16' y='16' width='176' height='40' rx='8' fill='#3a3248'/>"
        "<text x='104' y='33' text-anchor='middle' fill='#e2c49a' font-size='12' font-weight='700'>Birinci Dünya Savaşı</text>"
        "<text x='104' y='49' text-anchor='middle' fill='#e2c49a' font-size='10'>bağımlılık yapıcı maddeler</text>")
    + g("vakif", "<rect x='16' y='66' width='176' height='76' rx='10' fill='#1f6b43' stroke='#57d68d' stroke-width='2'/>"
        "<text x='104' y='86' text-anchor='middle' fill='#c8f5d8' font-size='12'>5 Mart 1920</text>"
        "<text x='104' y='108' text-anchor='middle' fill='#fff' font-size='16' font-weight='700'>Hilâl-i Ahdar</text>"
        "<text x='104' y='126' text-anchor='middle' fill='#c8f5d8' font-size='10'>Dr. Mazhar Osman Uzman</text>"
        "<text x='104' y='137' text-anchor='middle' fill='#c8f5d8' font-size='10'>ve arkadaşları</text>")
    + yazi("l-anlam", 104, 162, ["= yeşil hilal"], boy=13, renk="#8ff0b4", kalin=True)
    + g("yesilay", "<rect x='40' y='174' width='128' height='30' rx='15' fill='#2e9d5b'/>"
        "<text x='104' y='194' text-anchor='middle' fill='#fff' font-size='15' font-weight='700'>Bugün: Yeşilay</text>")
    + g("takvim", _TAKVIM)
    + yazi("l-hafta", 150, 248, ["Yeşilay", "Haftası"], boy=13, renk="#8ff0b4", kalin=True, ara=16)
    + "<path d='M200,16 L200,288' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
    + g("merkez", "<rect x='210' y='16' width='176' height='70' rx='10' fill='#22304f' stroke='#57d68d' stroke-width='2'/>"
        "<text x='298' y='34' text-anchor='middle' fill='#fff' font-size='11' font-weight='700'>Yeşilay Danışmanlık</text>"
        "<text x='298' y='48' text-anchor='middle' fill='#fff' font-size='11' font-weight='700'>Merkezi · ücretsiz destek</text>"
        + "".join(f"<rect x='{x}' y='58' width='{w}' height='20' rx='10' fill='#2e9d5b'/><text x='{x + w / 2}' y='72' text-anchor='middle' fill='#fff' font-size='10'>{t}</text>"
                  for x, w, t in ((216, 44, "tütün"), (264, 64, "teknoloji"), (332, 48, "kumar"))))
    + yazi("l-bakanlik", 288, 102, ["Sağlık Bakanlığı"], boy=11, renk="#9ad1ff", kalin=True)
    + g("telefon", "<g transform='translate(240 130)'>" + _TELEFON + "</g>"
        "<text x='240' y='126' text-anchor='middle' fill='#fff' font-size='9' font-weight='700'>171</text>")
    + yazi("l-alo", 240, 168, ["ALO 171"], boy=13, renk="#ffd166", kalin=True)
    + yazi("l-alo2", 240, 182, ["sigara bırakma"], boy=10, renk="#c9d3f2")
    + g("dedektor", "<g transform='translate(336 130)'>" + _TELEFON + "</g>"
        "<circle cx='336' cy='126' r='6' fill='#57d68d'/><path d='M336,118 L336,112 M342,120 L346,116 M330,120 L326,116' stroke='#57d68d' stroke-width='1.6'/>")
    + yazi("l-dedektor", 336, 168, ["Yeşil Dedektör"], boy=12, renk="#8ff0b4", kalin=True)
    + yazi("l-dedektor2", 336, 182, ["yasak alanda ihbar"], boy=10, renk="#c9d3f2")
    + g("hastane", "<g transform='translate(244 226)'>" + _HASTANE + "</g>")
    + yazi("l-hastane", 244, 260, ["aile hekimi,", "devlet hastanesi"], boy=10, renk="#c9d3f2", ara=12)
    + g("aile", kisi(306, 244, govde="#57a0ff", sac="#2b1d14", s=.95) + kisi(334, 244, govde="#ff9ff3", sac="#5a3a22", kiz=True, s=.85)
        + "<path d='M314,220 L324,222' stroke='" + _TEN + "' stroke-width='4' stroke-linecap='round'/>" + kalp(320, 200, .9, "#ff6b81"))
    + yazi("l-aile", 320, 262, ["aile ve çevre", "destek olur"], boy=10, renk="#c9d3f2", ara=12)
)

IZLE = {
    "baslik": "Nefesini koru",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Dengeli beslenmek {diyaframın|gırtlağın} hareketini kolaylaştırır."},
            {"i": 5, "c": "Yeşilay ve ALO {171|112} bağımlılıkla mücadelede yardım eder."}],
    "bolumler": [
        {
            "baslik": "Hava kirliliği",
            "sahne": SEHIR,
            "adimlar": [
                {"s": "Büyük şehirlerde yollarda çok sayıda araç vardır. Şehirlerde fabrikalar da bulunur.",
                 "ac": ["l-trafik", "l-fabrika"], "vurgu": ["arac", "fabrika"], "isaret": "arac"},
                {"s": "Yoğun araç trafiği ve fabrikalar hava kirliliğine yol açar.",
                 "ac": ["egzoz", "duman", "pus", "l-kirli"], "vurgu": ["duman"], "isaret": "duman"},
                {"s": "Kirli havayı soluduğumuzda bu hava burnumuzdan akciğerlerimize kadar gider.",
                 "ac": ["parca"], "yol": {"n": "parca", "p": ["y-kirli"]}, "isaret": "parca", "sure": 4200},
                {"s": "Hava kirliliği, solunum sistemi sağlığını olumsuz etkiler. Nefes darlığı ve öksürük gibi rahatsızlıklara yol açabilir.",
                 "ac": ["akc1-kir", "oksur", "l-sorun"], "kapa": ["parca"], "sinif": {"akc1": "+iz-kotu"}, "vurgu": ["akc1"], "isaret": "akc1"},
                {"s": "Akılda kalsın: Yoğun araç trafiği ve fabrikalar hava kirliliğine yol açar.",
                 "kapa": ["l-sorun", "oksur"], "sinif": {"akc1": "-iz-kotu"}, "vurgu": ["arac", "fabrika"], "isaret": "fabrika"},
            ],
            "ozet": [1, 3, 4],
            "ara": {"sonra": 2, "soru": "Kirli hava nefesle nereye kadar gidiyordu? Dokun.", "hedef": "akc1", "dokun": ["akc1", "arac", "fabrika"], "gizle": ["parca"]},
            "sor": {"soru": "Hava kirliliği hangi sistemimizin sağlığını olumsuz etkiler?",
                    "secenekler": ["Solunum sistemi", "Sindirim sistemi"], "dogru": 0,
                    "ipucu": "Kirli havanın vücudumuzda gittiği yolu hatırla."},
        },
        {
            "baslik": "Dengeli beslenme ve spor",
            "sahne": BESLEN,
            "adimlar": [
                {"s": "Öğünlerde karbonhidrat, protein, yağ, vitamin, su ve mineral içeren besinleri yeterli ve dengeli almalıyız.",
                 "ac": ["l-dengeli", "l-besin"], "vurgu": ["tabak", "su"], "isaret": "tabak"},
                {"s": "Aşırı kilo almaktan da kaçınmalıyız.",
                 "ac": ["kilo", "x-kilo", "l-kilo"], "vurgu": ["kilo"], "isaret": "kilo"},
                {"s": "Böylece diyaframın hareketi kolaylaşır, soluk alıp verme rahatlar.",
                 "ac": ["l-dyf", "l-rahat"], "kapa": ["kilo", "x-kilo", "l-kilo"], "sinif": {"gs": "+iz-nefes"}, "vurgu": ["dyf2"], "isaret": "dyf2", "sure": 4200},
                {"s": "Temiz havada yürüyüş ya da egzersiz yapmalıyız. Spor yapmak, vücudun nefes alıp verme ihtiyacını artırır.",
                 "ac": ["park", "kosan", "l-temiz", "l-ihtiyac"], "kapa": ["l-rahat"], "sinif": {"gs": "-iz-nefes +iz-nefes-h"}, "vurgu": ["kosan"], "isaret": "kosan"},
                {"s": "Bu durum, akciğerleri ve solunumda görevli kasları güçlendirir.",
                 "ac": ["l-guc"], "kapa": ["l-ihtiyac"], "sinif": {"akc2": "+iz-iyi"}, "vurgu": ["akc2", "dyf2"], "isaret": "akc2"},
                {"s": "Akılda kalsın: Dengeli beslen ve spor yap; akciğerlerin ve solunum kasların güçlensin.",
                 "kapa": ["l-guc", "l-temiz"], "sinif": {"gs": "-iz-nefes-h +iz-nefes"}, "vurgu": ["tabak", "kosan"], "isaret": "kosan"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 2, "soru": "Dengeli beslenince hareketi kolaylaşan kas hangisi? Dokun.", "hedef": "dyf2", "dokun": ["dyf2", "tabak", "su"]},
            "sor": {"soru": "Spor yaparken vücudun nefes alıp verme ihtiyacı ne olur?",
                    "secenekler": ["Artar", "Azalır"], "dogru": 0,
                    "ipucu": "Spor yapan çocuğun akciğerleri nasıl çalışıyordu? Hatırla."},
        },
        {
            "baslik": "Temiz hava",
            "sahne": ODA,
            "adimlar": [
                {"s": "Uzun süre vakit geçirdiğimiz kapalı yerleri belirli aralıklarla havalandırmalıyız.",
                 "ac": ["l-oda", "pen-acik", "taze", "l-havalandir"], "kapa": ["pen-kapali", "bayat"], "vurgu": ["pen-acik"], "isaret": "pen-acik", "sure": 3600},
                {"s": "Kirli ve tozlu ortamlardan uzak durmalıyız.",
                 "ac": ["toz", "l-toz"], "vurgu": ["toz"], "isaret": "cocuk"},
                {"s": "Tozlu bir ortamda bulunmamız gerekirse akciğerlerimizi korumak için maske kullanmalıyız.",
                 "ac": ["maskeli", "l-maske"], "vurgu": ["maskeli"], "isaret": "maskeli"},
                {"s": "Burnumuzdan nefes almalıyız. Ağızdan nefes almak doğru değildir.",
                 "ac": ["k-burun", "l-burun", "l-agiz"], "vurgu": ["k-burun"], "isaret": "k-burun"},
                {"s": "Güzel kokan kimyasal maddeleri de rahatça koklamamalıyız.",
                 "ac": ["k-koku", "l-koku"], "vurgu": ["k-koku"], "isaret": "k-koku"},
                {"s": "Akılda kalsın: Kapalı yeri havalandır, burnundan nefes al, kimyasalları koklama.",
                 "kapa": ["maskeli", "l-maske"], "vurgu": ["pen-acik", "k-burun"], "isaret": "pen-acik"},
            ],
            "ozet": [0, 2, 3],
            "ara": {"sonra": 2, "soru": "Odaya temiz hava nereden giriyor? Dokun.", "hedef": "pen-acik", "dokun": ["pen-acik", "toz", "cocuk"], "gizle": ["taze"]},
            "sor": {"soru": "Tozlu ortamdaki çocuğun akciğerlerini koruması için takması gereken eşyaya dokun.", "hedef": "maske", "ad": "Maske",
                    "ipucu": "Kuark tozlu ortamı anlatırken çocuğun yüzüne ne gelmişti? Hatırla."},
        },
        {
            "baslik": "Bağımlılık",
            "sahne": BAGIM,
            "adimlar": [
                {"s": "Bağımlılık; bir maddenin ruhsal, fiziksel ya da sosyal sorunlara yol açmasına rağmen alınmaya devam edilmesidir.",
                 "ac": ["l-tanim", "madde", "l-madde"], "vurgu": ["l-tanim"], "isaret": "madde"},
                {"s": "Bağımlı kişi, bırakmak istese de bırakamaz.",
                 "ac": ["l-birakamaz", "dongu"], "vurgu": ["l-birakamaz"], "isaret": "dongu"},
                {"s": "Kontrolü sağlanmadan kullanılan her madde ya da yapılan her davranış bağımlılık oluşturabilir.",
                 "ac": ["davranis", "l-davranis"], "vurgu": ["madde", "davranis"], "isaret": "davranis"},
                {"s": "Bağımlılık yapıcı maddeler, solunum ve dolaşım sistemi rahatsızlıklarına yol açabilir.",
                 "ac": ["l-sistem"], "sinif": {"akc4": "+iz-kotu", "kalp4": "+iz-kotu"}, "vurgu": ["akc4", "kalp4"], "isaret": "akc4"},
                {"s": "Bağımlılık insanları yalnız fiziksel ve ruhsal olarak etkilemez. Aileleriyle ve çevreleriyle ilişkilerini de olumsuz etkiler.",
                 "ac": ["bag-kotu", "l-iliski"], "kapa": ["bag-iyi"], "vurgu": ["bag-kotu"], "isaret": "bag-kotu"},
                {"s": "Akılda kalsın: Bağımlılık, bırakmak istese de bırakamamaktır.",
                 "kapa": ["bag-kotu", "l-iliski", "l-sistem"], "ac": ["bag-iyi"], "sinif": {"akc4": "-iz-kotu", "kalp4": "-iz-kotu"},
                 "vurgu": ["l-birakamaz"], "isaret": "l-birakamaz"},
            ],
            "ozet": [1, 3, 4],
            "ara": {"sonra": 2, "soru": "Bağımlılık yapan madde hangisi? Dokun.", "hedef": "madde", "dokun": ["madde", "davranis"]},
            "sor": {"soru": "Bağımlılık neleri olumsuz etkiler?",
                    "secenekler": ["Yalnız vücudumuzu", "Vücudumuzu ve ilişkilerimizi"], "dogru": 1,
                    "ipucu": "Sağdaki insanlar arasındaki çizgilere ne olmuştu? Hatırla."},
        },
        {
            "baslik": "Yeşilay ve destek",
            "sahne": YESIL,
            "adimlar": [
                {"s": "Birinci Dünya Savaşı sırasında bağımlılık yapıcı maddeler toplum içinde yaygınlaşmaya başlamıştı.",
                 "ac": ["tarih"], "vurgu": ["tarih"], "isaret": "tarih"},
                {"s": "Dr. Mazhar Osman Uzman ve arkadaşları, 5 Mart 1920'de Hilâl-i Ahdar adıyla bir vakıf kurdu.",
                 "ac": ["vakif"], "vurgu": ["vakif"], "isaret": "vakif"},
                {"s": "Hilâl-i Ahdar, yeşil hilal anlamına gelir. Bu vakıf bugün Yeşilay adıyla çalışıyor.",
                 "ac": ["l-anlam", "yesilay"], "vurgu": ["yesilay"], "isaret": "yesilay"},
                {"s": "Her yıl 1–7 Mart tarihleri, bağımlılıkla mücadeleye dikkat çekmek için Yeşilay Haftası olarak kutlanır.",
                 "ac": ["takvim", "l-hafta"], "vurgu": ["takvim"], "isaret": "takvim"},
                {"s": "Yeşilay; tütün, teknoloji ve kumar bağımlılığı gibi alanlarda çalışır. Ücretsiz destek için Danışmanlık Merkezi'ni kurmuştur.",
                 "ac": ["merkez"], "vurgu": ["merkez"], "isaret": "merkez"},
                {"s": "Sağlık Bakanlığının da uygulamaları var: Sigarayı bırakmak için ALO 171 aranır. Yasak alanda tütün kullanımı Yeşil Dedektör ile bildirilir.",
                 "ac": ["l-bakanlik", "telefon", "l-alo", "l-alo2", "dedektor", "l-dedektor", "l-dedektor2"], "vurgu": ["telefon", "dedektor"], "isaret": "telefon"},
                {"s": "Bağımlı kişiler aile hekimlerinden ve devlet hastanelerinden destek alabilir. Aileleri ve çevreleri de onlara destek olmalıdır.",
                 "ac": ["hastane", "l-hastane", "aile", "l-aile"], "vurgu": ["hastane", "aile"], "isaret": "aile"},
                {"s": "Akılda kalsın: Yeşilay 1920'de Hilâl-i Ahdar adıyla kuruldu. Sigarayı bırakmak için ALO 171 aranır.",
                 "kapa": ["l-anlam", "l-alo2", "l-dedektor2", "merkez"], "vurgu": ["vakif", "telefon"], "isaret": "vakif"},
            ],
            "ozet": [2, 3, 5],
            "ara": {"sonra": 4, "soru": "Bağımlılıktan kurtulmak isteyen nereye başvurur? Dokun.", "hedef": "merkez", "dokun": ["tarih", "takvim", "merkez"], "es": {"yesilay": "merkez", "vakif": "merkez"}},
            "sor": {"soru": "Yeşilay Haftası her yıl neye dikkat çekmek için kutlanır?",
                    "secenekler": ["Kan bağışına", "Bağımlılıkla mücadeleye"], "dogru": 1,
                    "ipucu": "Yeşilay hangi konuda çalışan bir kuruluştu? Hatırla."},
        },
    ],
    "kartlar": {
        "Hava Kirliliği": {"bolum": 0, "kadar": 2, "vurgu": ["arac", "fabrika", "duman"], "klip": [0, 4]},
        "Dengeli Beslenme": {"bolum": 1, "kadar": 3, "vurgu": ["tabak", "dyf2"], "klip": [0, 3]},
        "Spor ve Temiz Hava": {"bolum": 1, "kadar": 5, "vurgu": ["kosan", "akc2"], "klip": [3, 5]},
        "Havalandırma ve Maske": {"bolum": 2, "kadar": 3, "vurgu": ["pen-acik", "maskeli"], "klip": [0, 3]},
        "Bağımlılık": {"bolum": 3, "kadar": 3, "vurgu": ["l-tanim", "l-birakamaz"], "klip": [0, 5]},
        "Yeşilay": {"bolum": 4, "kadar": 5, "vurgu": ["yesilay", "takvim", "merkez"], "klip": [1, 5]},
        "Destek Hatları": {"bolum": 4, "kadar": 7, "vurgu": ["telefon", "dedektor", "hastane", "aile"], "klip": [5, 7]},
    },
}
