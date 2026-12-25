# Sosyal u3k7 — Sanayi İnkılabı ve Fransız İhtilali · İzle verisi (kitap s. 121–124; konu s. 121–124)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 121: XVIII. yüzyılın ikinci yarısında İngiltere; en büyük ekonomik ve toplumsal değişimlerden; bilimsel buluşlar ve teknik yenilikler;
#          James Watt buhar makinesi; küçük atölyelerde el emeği → makineli fabrikalar; daha fazla ve ucuz mal; ticaret, şehirler hızla büyüdü;
#          buharlı makineler tren, gemi, dokuma tezgâhı; kırsaldan şehre göç, işçi sınıfı; ağır çalışma koşulları, sosyal sorunlar; ham madde ve
#          pazar ihtiyacı; kömür, demir, pamuk, kauçuk; İngiltere, Fransa → Afrika, Asya, Amerika'ya sömürgecilik hızlandı.
#   s. 122: Sanayi İnkılabı Osmanlı'yı ekonomik alanda olumsuz etkiledi; seri ve ucuz üretim el tezgâhları ve küçük imalathaneleri zor durumda
#          bıraktı; yerli üretim azaldı, imalathaneler kapandı; işsizlik arttı, ekonomi zayıfladı; siyasi ve askerî güç de etkilendi.
#   s. 123: Fransız İhtilali 1789, halkın monarşi (krallık) yönetimine karşı ayaklanması; savaş harcamaları ekonomiyi zayıflattı; soylular ve din
#          görevlileri vergi vermezken yük halkta; kralların halktan uzak yaşamı; Aydınlanma'nın özgürlük, eşitlik, adalet düşünceleri; XVI. Louis
#          yeni vergiler; 14 Temmuz 1789 Bastille → başlangıç; kralın yetkileri sınırlandı, halk egemenliği; İnsan ve Yurttaş Hakları Bildirgesi:
#          özgür ve kanun önünde eşit, insan hakları yasal güvencede; fikirler birçok ülkeye yayıldı; milliyetçilik → çok milletli imparatorluklarda
#          bağımsızlık hareketleri, parçalanma, yeni devletler; Bilgi Kutusu: "her millete bir devlet", ortak kültür, dil, geçmiş.
#   s. 124: Kaynak A: milliyetçilik çok uluslu Osmanlı'da şiddetle hissedildi, özellikle Balkanlardaki gayrimüslimler, milliyetçi iç isyanlar,
#          dağılma ve parçalanma hızlandı; Osmanlı adalet, eşitlik, özgürlük, demokrasi fikirlerinden etkilendi; devleti bir arada tutmak için:
#          1839 Tanzimat Fermanı (can ve mal güvenliği), 1856 Islahat Fermanı (gayrimüslimlere devlet memurluğu, kendi okulları), 1876 Kanun-i Esasi,
#          meşrutiyet, Meclis-i Mebusan, halkın yönetime katılması; farklı milletleri bir arada tutmak zorlaştı.
# Bilerek alınmayanlar: s. 122 boşluk doldurma etkinliği (Hatırla ve Tekrarla ile örtüşüyor), "Yazınız" soruları, s. 123 "en önemli sonuç",
#   s. 124 etkinlik tablosu, s. 124 sonundaki yenileşme girişi (u3k8).
# Kitap dışı basitleştirmeler:
#   Atölye, fabrika, tren, gemi, dokuma tezgâhı ve Bastille çizimleri şematik; ucuz malların gemiyle Osmanlı çarşısına gelişi yalnız gösterim.
#   Kral, soylu, din görevlisi ve halk yüzsüz simge figür; taç, bayrak, haç gibi semboller yok ("Kral" yazısı ve mor giysi).
#   Ham madde noktaları ve okları yalnız gösterim: kitap hangi ham maddenin nereden geldiğini söylemez (ad yazılmaz, "kabaca gösteriyoruz").
#   Osmanlı ve Balkan haritası çok kaba; isyan işaretleri belirli bir isyanı göstermez. Anlatımda Roma rakamı sözle: "On Altıncı Louis".

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
            f"paint-order='stroke' stroke-linejoin='round'>{s}</text>")


def atolye(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-26' y='-26' width='52' height='30' fill='#e9dcb5' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-30,-26 L0,-42 L30,-26 Z' fill='#c0563a' stroke='#1b2340' stroke-width='1'/>"
            "<rect x='-18' y='-18' width='16' height='14' fill='#6b4a2b'/><path d='M-17,-11 L-3,-11 M-10,-18 L-10,-4' stroke='#e9c23b' stroke-width='1'/>"
            + kisi(10, 4, "#8a7f6a", .6) + "</g>")


def fabrika(x, y, s=1.0, duman=True):
    d = ("<g class='iz-kipir'><circle cx='14' cy='-62' r='6' fill='#9aa4b8' fill-opacity='.7'/><circle cx='22' cy='-70' r='8' fill='#9aa4b8' fill-opacity='.55'/>"
         "<circle cx='30' cy='-80' r='9' fill='#9aa4b8' fill-opacity='.4'/></g>") if duman else ""
    return (f"<g transform='translate({x} {y}) scale({s})'>{d}<rect x='8' y='-56' width='12' height='40' fill='#8a5a44' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-34,4 L-34,-22 L-20,-32 L-20,-22 L-6,-32 L-6,-22 L8,-32 L8,-22 L34,-22 L34,4 Z' fill='#b0543c' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{a}' y='-14' width='8' height='8' fill='#ffd166'/>" for a in (-28, -14, 0, 14, 24)) + "</g>")


def buhar(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-16' y='-8' width='22' height='16' rx='4' fill='#5c677d' stroke='#1b2340' stroke-width='1'/>"
            "<rect x='-12' y='-16' width='6' height='8' fill='#3d4556'/><circle cx='14' cy='0' r='9' fill='none' stroke='#9aa4b8' stroke-width='3'/>"
            "<path d='M6,0 L14,0' stroke='#9aa4b8' stroke-width='2'/><g class='iz-kipir'><circle cx='-9' cy='-22' r='4' fill='#c9d3f2' fill-opacity='.7'/></g></g>")


def tren(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-18' y='-12' width='22' height='14' fill='#2b5d8e' stroke='#1b2340'/><rect x='4' y='-18' width='12' height='20' fill='#2b5d8e' stroke='#1b2340'/>"
            "<rect x='-14' y='-20' width='5' height='8' fill='#3d4556'/>" + "".join(f"<circle cx='{a}' cy='4' r='4' fill='#1b2340'/>" for a in (-12, -2, 10))
            + "<path d='M-24,8 L22,8' stroke='#9aa4b8' stroke-width='1.5'/></g>")


def tezgah(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-14' width='28' height='4' fill='#6b4a2b'/><path d='M-12,-10 L-12,8 M12,-10 L12,8' stroke='#6b4a2b' stroke-width='3'/>"
            + "".join(f"<path d='M{a},-10 L{a},4' stroke='#e9c23b' stroke-width='1'/>" for a in (-8, -4, 0, 4, 8)) + "<rect x='-10' y='0' width='20' height='5' fill='#c0563a'/></g>")


def koli(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-7' y='-6' width='14' height='12' fill='#d9a441' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-7,-2 L7,-2 M0,-6 L0,6' stroke='#7e5a10' stroke-width='.8'/></g>")


def sehirler(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'>" + "".join(f"<rect x='{a}' y='{-h}' width='12' height='{h}' fill='#7d8bb8' stroke='#1b2340' stroke-width='.8'/>"
                                                                   for a, h in ((-30, 28), (-16, 40), (-2, 22), (12, 34), (26, 26))) + "</g>")


def ferman(x, y, renk="#f4ecd4"):
    return (f"<g transform='translate({x} {y})'><rect x='-14' y='-18' width='28' height='34' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            "<rect x='-17' y='-21' width='34' height='5' rx='2.5' fill='#c99a06'/><rect x='-17' y='14' width='34' height='5' rx='2.5' fill='#c99a06'/>"
            "<path d='M-9,-8 L9,-8 M-9,-2 L9,-2 M-9,4 L5,4' stroke='#9aa4b8' stroke-width='1.2'/></g>")


def kale(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-36' y='-30' width='72' height='34' fill='#8d8778' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{a - 7}' y='-46' width='14' height='50' fill='#9c968a' stroke='#1b2340' stroke-width='1'/>" for a in (-36, -12, 12, 36))
            + "<path d='M-6,4 L-6,-12 Q0,-18 6,-12 L6,4' fill='#3d2b1f'/></g>")


# ---------- Bölüm 1: Sanayi İnkılabı ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sanayi İnkılabı'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='196' width='400' height='104' fill='#3a4a3a'/>"
    + bant("SANAYİ İNKILABI")
    + "<g id='atolye'>" + atolye(80, 196, 1.3) + yazi(80, 214, "küçük atölye · el emeği", boy=10) + "</g>"
    + "<g id='fabrika' class='iz-gizli'>" + fabrika(290, 196, 1.4) + yazi(290, 214, "makineli fabrika", boy=10.5, renk="#ffd166") + "</g>"
    + "<g id='atolye-sonuk' class='iz-gizli'><rect x='30' y='120' width='100' height='100' fill='#24305a' fill-opacity='.6'/></g>"
    + kutu("ing", 12, 34, 176, ["İngiltere · 18. yüzyılın", "ikinci yarısı"], renk="#ffd166", boy=10.5)
    + "<g id='watt' class='iz-gizli'><rect x='196' y='34' width='196' height='60' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#b8ffd6'/>"
    + buhar(228, 66, 1.2) + yazi(318, 58, "James Watt", "#b8ffd6", 10.5) + yazi(318, 74, "buhar makinesi", boy=10) + "</g>"
    + "<g id='mal' class='iz-gizli'>" + "".join(koli(x, y) for x, y in ((236, 236), (252, 236), (268, 236), (244, 224), (260, 224), (284, 236), (300, 236), (292, 224)))
    + yazi(270, 260, "daha fazla ve ucuz mal", "#ffd166", 10.5) + "</g>"
    + "<g id='buyuk' class='iz-gizli'>" + sehirler(360, 196, 1.0) + yazi(356, 278, "ticaret · büyüyen şehirler", boy=9.5, anc="end") + "</g>"
    + "<g id='kullanim' class='iz-gizli'><rect x='12' y='228' width='176' height='62' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#9fd8ff'/>"
    + tren(44, 256, 1.0) + gemi(100, 258, 1.2) + tezgah(152, 256, 1.0) + yazi(100, 284, "tren · gemi · dokuma tezgâhı", "#9fd8ff", 9.5) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 2: İşçi sınıfı, ham madde ve sömürgecilik ----------
PD = gorunum(-100, 120, 64, -45, 0, 400, 24, 300)
HM = [((-55, -8), "pamuk"), ((20, 2), "kauçuk"), ((80, 25), "pamuk"), ((25, -25), "demir"), ((-82, 40), "kömür")]
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='İşçi sınıfı ve ham madde'>" + _ZEMIN
    + "<g id='kent'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='196' width='400' height='104' fill='#3a4a3a'/>"
    + koy(70, 200, "c-koy") + yazi(70, 222, "kırsal alan", boy=10)
    + "<g id='c-sehir'>" + fabrika(300, 196, 1.3) + sehirler(360, 196, .8) + "</g>" + yazi(306, 222, "şehir · fabrika", boy=10)
    + ok(gorunum(0, 400, 0, 300, 0, 400, 0, 300), "goc", [(110, 180), (180, 170), (240, 178)], renk="#ffd166", w=3)
    + "<g id='isci' class='iz-gizli'>" + "".join(kisi(x, 276, "#5c677d", .8, "kep") for x in (230, 256, 282, 308, 334))
    + yazi(282, 294, "işçi sınıfı", "#ffd166", 11) + "</g>"
    + "<g id='agir' class='iz-gizli'><rect x='12' y='236' width='180' height='54' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#ff9f9f'/>"
    + yazi(102, 256, "ağır çalışma koşulları", "#ff9f9f", 10.5) + yazi(102, 274, "→ sosyal sorunlar", "#fff", 10.5) + "</g></g>"
    + "<g id='harita' class='iz-gizli'>" + dunya(PD, "k72")
    + "".join(ok(PD, f"o{i}", [p, ((p[0] + 10) / 2, (p[1] + 50) / 2), (8, 49)], renk="#ffd166", w=2.2, gizli=False) for i, (p, _) in enumerate(HM))
    + "".join(f"<circle cx='{PD(*p)[0]:.1f}' cy='{PD(*p)[1]:.1f}' r='5' fill='#d9a441' stroke='#1b2340'/>" for p, _ in HM)
    + "</g>"
    + lbl("e-kita", 200, 290, ["Afrika · Asya · Amerika: ham madde kaynakları"], boy=10.5, renk="#ffd166")
    + lbl("e-avr", 140, 92, ["İngiltere · Fransa"], boy=11, renk="#b8ffd6")
    + "</g>"
    + bant("İŞÇİ SINIFI VE HAM MADDE")
    + kutu("ihtiyac", 196, 34, 196, ["üretim arttı →", "ham madde ve pazar ihtiyacı"], renk="#ffd166", boy=10.5)
    + kutu("somur", 196, 34, 196, ["sömürgecilik faaliyetleri", "hızlandı"], renk="#ff9f9f", boy=10.5)
    + "</svg>"
)

# ---------- Bölüm 3: Sanayi İnkılabı ve Osmanlı ----------
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sanayi İnkılabı ve Osmanlı'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='150' width='400' height='60' fill='#2b5d8e'/><rect y='210' width='400' height='90' fill='#3a4a3a'/>"
    + "<rect y='96' width='130' height='54' fill='#3a4a3a'/>"
    + fabrika(66, 150, 1.0) + yazi(66, 120, "Avrupa", "#b8ffd6", 11)
    + "<g id='seri' class='iz-gizli'>" + "".join(koli(x, 142) for x in (96, 110, 124)) + yazi(66, 170, "seri · ucuz üretim", "#ffd166", 10) + "</g>"
    + "<path id='y-mal' d='M120,182 L300,182' fill='none' stroke='none'/>"
    + "<g id='mal' class='iz-gizli' transform='translate(120 182)'>" + gemi(0, 0, 1.3) + koli(-6, -8, .8) + koli(6, -8, .8) + "</g>"
    + "<g id='carsi'>" + "".join(f"<g transform='translate({x} 262)'><rect x='-26' y='-34' width='52' height='38' fill='#e9dcb5' stroke='#1b2340'/>"
                                 f"<path d='M-30,-34 L0,-48 L30,-34 Z' fill='#c0563a' stroke='#1b2340'/></g>" for x in (180, 250, 320))
    + tezgah(180, 252, 1.1) + tezgah(250, 252, 1.1) + tezgah(320, 252, 1.1) + yazi(250, 292, "Osmanlı: el tezgâhları · küçük imalathaneler", "#fff", 9.5) + "</g>"
    + "<g id='kapali' class='iz-gizli'>" + "".join(f"<g transform='translate({x} 246)'><rect x='-22' y='-22' width='44' height='26' fill='#5c677d' stroke='#1b2340'/>"
                                                  + "".join(f"<path d='M-22,{yy} L22,{yy}' stroke='#3d4556' stroke-width='1.4'/>" for yy in (-16, -10, -4)) + "</g>"
                                                  for x in (180, 320)) + "</g>"
    + "<g id='issiz' class='iz-gizli'>" + kisi(40, 282, "#8a7f6a", .75) + kisi(64, 284, "#8a7f6a", .7) + kisi(88, 282, "#8a7f6a", .75)
    + yazi(64, 230, "işsizlik arttı", "#ff9f9f", 10.5) + "</g>"
    + bant("SANAYİ İNKILABI VE OSMANLI")
    + kutu("olumsuz", 196, 34, 196, ["Osmanlı ekonomisi", "olumsuz etkilendi"], renk="#ff9f9f", boy=10.5)
    + kutu("guc", 196, 34, 196, ["ekonomi zayıfladı →", "siyasi ve askerî güç azaldı"], renk="#ff9f9f", boy=10.5)
    + lbl("e-zor", 250, 140, ["yerli üretim zor durumda"], boy=10.5, renk="#ffd166")
    + "</svg>"
)

# ---------- Bölüm 4: Fransız İhtilali'nin nedenleri ----------
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Fransız İhtilali'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='210' width='400' height='90' fill='#3a4a3a'/>"
    + bant("FRANSIZ İHTİLALİ · 1789")
    + "<g id='kral'>" + kisi(60, 150, "#7d4fb0", 1.3) + yazi(60, 166, "Kral", boy=10.5) + "</g>"
    + "<g id='savas' class='iz-gizli'>" + kese(104, 132) + "<path d='M96,140 L124,152' stroke='#ff6b6b' stroke-width='2'/>" + yazi(114, 108, "savaş harcamaları", "#ff9f9f", 9.5) + "</g>"
    + "<g id='ayricalik' class='iz-gizli'>" + kisi(188, 150, "#2b8a3e", 1.1, "sapka") + kisi(226, 150, "#3d2b1f", 1.1, "kep")
    + yazi(207, 166, "soylular · din görevlileri", boy=9.5) + yazi(207, 180, "vergi vermiyor", "#b8ffd6", 10) + "</g>"
    + "<g id='halk' class='iz-gizli'>" + kisi(300, 262, "#8a7f6a", 1.0) + kisi(330, 264, "#8a7f6a", .95) + kisi(360, 262, "#8a7f6a", 1.0)
    + "<g transform='translate(330 210)'><path d='M-26,0 L26,0 L20,18 L-20,18 Z' fill='#9c5b2e' stroke='#1b2340'/>" + yazi(0, 13, "vergi", "#fff", 10) + "</g>"
    + yazi(330, 290, "halk: ağır vergi yükü", "#ff9f9f", 10) + "</g>"
    + kutu("fikir", 12, 34, 220, ["Aydınlanma düşünceleri:", "özgürlük · eşitlik · adalet"], renk="#ffd166", boy=10.5)
    + kutu("yenivergi", 196, 34, 196, ["XVI. Louis: krizi çözmek için", "yeni vergiler koymak istedi"], renk="#ff9f9f", boy=10.5)
    + "<g id='bastille' class='iz-gizli'>" + kale(110, 266, 1.0)
    + "".join(kisi(x, 292, "#8a7f6a", .55) for x in (60, 76, 144, 160)) + yazi(110, 214, "Bastille Hapishanesi", "#ffd166", 10.5) + "</g>"
    + lbl("e-tarih", 110, 196, ["14 Temmuz 1789"], boy=12, renk="#fff")
    + lbl("e-uzak", 60, 196, ["halktan uzak"], boy=10, renk="#c9d3f2")
    + "</svg>"
)

# ---------- Bölüm 5: İhtilalin sonuçları ----------
PF = gorunum(-11, 45, 59, 33.5, 0, 400, 24, 300)
_imp = [(13.5, 50), (17, 50.5), (22, 49.5), (25, 47.5), (26.5, 45.5), (23, 44.5), (19.5, 45), (16, 45.8), (13.8, 46.4), (12.5, 48)]
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='İhtilalin sonuçları'>" + _ZEMIN
    + dunya(PF, "k75")
    + leke(PF, "r-fra", 2.5, 46.6, 3.6, 2.6, "#ffd166", op=".7", gizli=False)
    + "<g id='yayil' class='iz-gizli'>" + "".join(ok(PF, f"o{i}", [(4, 47.5), m, s], renk="#fff", w=2.2, gizli=False) for i, (m, s) in enumerate(
        (((8, 50), (12, 52.5)), ((9, 46), (14, 44)), ((1, 51), (-1.5, 53)), ((0, 44), (-4, 41)), ((10, 48.5), (18, 48))))) + "</g>"
    + alan(PF, "imp", _imp, renk="#b886d9", op=".55")
    + "<g id='parca' class='iz-gizli'>" + "".join(f"<path d='{yol_d(PF, pp)}' fill='none' stroke='#1b2340' stroke-width='2' stroke-dasharray='4 3'/>" for pp in (
        [(17, 50.5), (19, 47.5), (23, 44.5)], [(13.8, 46.4), (19, 47.5), (25, 47.5)])) + "</g>"
    + "</g>"
    + bant("FRANSIZ İHTİLALİ’NİN SONUÇLARI")
    + lbl("e-fra", 96, 190, ["Fransa"], boy=11, renk="#fff")
    + kutu("yetki", 196, 34, 196, ["kralın yetkileri sınırlandı", "halk egemenliği güç kazandı"], renk="#b8ffd6", boy=10.5)
    + "<g id='bildirge' class='iz-gizli'><rect x='8' y='204' width='190' height='86' rx='9' fill='#1b2340' fill-opacity='.92' stroke='#ffd166'/>"
    + ferman(36, 246) + yazi(124, 224, "İnsan ve Yurttaş", "#ffd166", 10.5) + yazi(124, 238, "Hakları Bildirgesi", "#ffd166", 10.5) + "</g>"
    + lbl("e-esit", 124, 260, ["özgür ve kanun önünde eşit", "insan hakları güvencede"], boy=9.5, renk="#fff")
    + lbl("e-fikir", 296, 120, ["eşitlik · özgürlük · adalet", "birçok ülkeye yayıldı"], boy=10, renk="#fff")
    + kutu("milli", 204, 196, 188, ["Milliyetçilik", "“her millete bir devlet”", "ortak dil · kültür · geçmiş"], renk="#ffd166", boy=10.5)
    + kutu("bagimsiz", 204, 196, 188, ["farklı milletlerin yaşadığı", "imparatorluklarda", "bağımsızlık hareketleri"], renk="#ff9f9f", boy=10.5)
    + lbl("e-imp", 300, 108, ["çok milletli imparatorluk", "(gösteriyoruz)"], boy=9.5, renk="#e6dcff")
    + lbl("e-yeni", 300, 286, ["bazıları parçalandı → yeni devletler"], boy=10, renk="#ffd166")
    + lbl("c-harita", 8, 38, ["Harita çok sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="start")
    + "</svg>"
)

# ---------- Bölüm 6: Fransız İhtilali ve Osmanlı ----------
PO = gorunum(17, 45, 47, 35.5, 0, 400, 24, 300)
_osm = [(19.4, 40.4), (19.0, 42.1), (18.1, 42.65), (17, 44.2), (17.5, 45.5), (21, 45.6), (22.8, 44.6), (26.5, 44.2), (28.6, 44.5), (28.8, 44.5),
        (28.6, 43.8), (28.0, 43.2), (27.8, 42.6), (28.1, 41.6), (29.1, 41.2), (31.4, 41.3), (33.8, 42.0), (35.9, 41.7), (40, 41), (45, 41), (45, 35),
        (36.2, 36.6), (34.6, 36.8), (32.8, 36.03), (30.5, 36.6), (28.3, 36.8), (27.2, 37.9), (26.2, 39.4), (26.1, 40.6), (24, 40.9), (22.5, 40), (21, 39)]
_balkan = [(19.4, 40.4), (19.0, 42.1), (18.1, 42.65), (17, 44.2), (17.5, 45.5), (21, 45.6), (22.8, 44.6), (26.5, 44.2), (28.6, 44.5), (28.6, 43.8),
           (28.0, 43.2), (27.8, 42.6), (28.0, 41.6), (26.3, 41.0), (24, 40.9), (22.5, 40), (21, 39)]
S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Fransız İhtilali ve Osmanlı'>" + _ZEMIN
    + harita(PO, "k76")
    + alan(PO, "r-osm", _osm, op=".5", gizli=False)
    + denizler(PO)
    + alan(PO, "r-balkan", _balkan, renk="#ffd166", op=".45")
    + "<g id='isyan' class='iz-gizli iz-kipir'>" + "".join(
        f"<path transform='translate({PO(lo, la)[0]:.1f} {PO(lo, la)[1]:.1f})' d='M-2,-9 L5,-1 L0,0 L3,9 L-5,0 L0,-1 Z' fill='#ff6b6b' stroke='#1b2340' stroke-width='.8'/>"
        for lo, la in ((20.5, 44.5), (22.5, 42.5), (24.5, 43.4), (22, 40.6), (26.5, 42.6))) + "</g>"
    + sehir(PO, "c-ist", 28.98, 41.01, "İstanbul", dy=-8, gizli=False, boy=10)
    + "</g>"
    + bant("FRANSIZ İHTİLALİ VE OSMANLI")
    + lbl("e-balkan", 92, 120, ["Balkanlar"], boy=12, renk="#fff")
    + lbl("e-cok", 300, 132, ["çok uluslu Osmanlı"], boy=11, renk="#b8ffd6")
    + lbl("e-isyan", 92, 236, ["gayrimüslim topluluklar:", "milliyetçi isyanlar"], boy=10, renk="#ff9f9f")
    + lbl("e-dagil", 300, 150, ["dağılma süreci hızlandı"], boy=10.5, renk="#ff9f9f")
    + kutu("amac", 196, 34, 196, ["devleti bir arada tutmak için", "yenilikler"], renk="#ffd166", boy=10.5)
    + "<g id='f1' class='iz-gizli'>" + ferman(226, 214) + yazi(226, 252, "1839", "#ffd166", 10.5) + yazi(226, 266, "Tanzimat", boy=9.5) + "</g>"
    + "<g id='f2' class='iz-gizli'>" + ferman(296, 214) + yazi(296, 252, "1856", "#ffd166", 10.5) + yazi(296, 266, "Islahat", boy=9.5) + "</g>"
    + "<g id='f3' class='iz-gizli'>" + ferman(366, 214, "#e6dcff") + yazi(366, 252, "1876", "#ffd166", 10.5) + yazi(366, 266, "Kanun-i Esasi", boy=9) + "</g>"
    + lbl("e-f1", 296, 288, ["herkesin can ve mal güvenliği"], boy=10, renk="#fff")
    + lbl("e-f2", 296, 288, ["gayrimüslimlere yeni haklar"], boy=10, renk="#fff")
    + lbl("e-f3", 296, 288, ["meşrutiyet · Meclis-i Mebusan"], boy=10, renk="#fff")
    + lbl("e-zor", 296, 288, ["farklı milletleri bir arada tutmak zorlaştı"], boy=10, renk="#ff9f9f")
    + lbl("c-harita", 392, 294, ["Harita çok sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end").replace("x='392.0' y='294.0' text-anchor='end'", "x='8.0' y='294.0' text-anchor='start'")
    + "</svg>"
)

IZLE = {
    "baslik": "Sanayi İnkılabı ve Fransız İhtilali",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "Şehirlere göç arttı, {işçi|soylu} sınıfı ortaya çıktı."},
            {"i": 3, "c": "Ham madde ve pazar ihtiyacı sömürgeciliği {hızlandırdı|yavaşlattı}."}],
    "bolumler": [
        {
            "baslik": "Sanayi İnkılabı",
            "sahne": S1,
            "adimlar": [
                {"s": "On sekizinci yüzyılın ikinci yarısında İngiltere'de Sanayi İnkılabı başladı. Bu, tarihteki en büyük ekonomik ve toplumsal değişimlerden biridir.",
                 "vurgu": ["ing"], "ac": ["ing"], "isaret": "ing"},
                {"s": "Bilimsel buluşlar ve teknik yenilikler önemli rol oynadı. James Watt'ın buhar makinesini geliştirmesi üretimi büyük ölçüde değiştirdi.",
                 "kapa": ["ing"], "ac": ["watt"], "vurgu": ["watt"], "isaret": "watt"},
                {"s": "Küçük atölyelerde el emeğine dayalı üretim, yerini makinelerin kullanıldığı fabrikalara bıraktı.",
                 "ac": ["fabrika", "atolye-sonuk"], "vurgu": ["fabrika"], "isaret": "fabrika"},
                {"s": "Çoğalan fabrikalar sayesinde kısa sürede daha fazla ve ucuz mal üretildi.",
                 "ac": ["mal"], "vurgu": ["mal"], "isaret": "mal"},
                {"s": "Bu durum ticaretin gelişmesine ve şehirlerin hızla büyümesine neden oldu.",
                 "ac": ["buyuk"], "vurgu": ["buyuk"], "isaret": "buyuk"},
                {"s": "Buharlı makineler daha sonra tren, gemi ve dokuma tezgâhlarında da kullanılmaya başlandı.",
                 "kapa": ["atolye", "atolye-sonuk"], "ac": ["kullanim"], "vurgu": ["kullanim"], "isaret": "kullanim"},
                {"s": "Akılda kalsın: Sanayi İnkılabı İngiltere'de başladı; atölyelerin yerini fabrikalar aldı.",
                 "kapa": ["kullanim", "watt"], "ac": ["ing", "atolye", "atolye-sonuk"], "vurgu": ["fabrika"], "isaret": "fabrika"},
            ],
            "ozet": [1, 2, 3],
            "ara": {"sonra": 3, "soru": "Yerini fabrikaya bırakan yer hangisi? Dokun.", "hedef": "atolye", "dokun": ["atolye", "fabrika"], "es": {"atolye-sonuk": "atolye"}},
            "sor": {"soru": "Buharlı makineler daha sonra nerelerde de kullanılmaya başlandı?",
                    "secenekler": ["Tren, gemi ve dokuma tezgâhlarında", "Pusula ve haritacılıkta"], "dogru": 0,
                    "ipucu": "Buharlı makinelerin fabrika dışında kullanıldığı yerleri sayan cümleyi hatırla."},
        },
        {
            "baslik": "İşçi sınıfı ve ham madde",
            "sahne": S2,
            "adimlar": [
                {"s": "Sanayi İnkılabı yalnızca üretimi değil, toplumu da değiştirdi. Kırsal alanlardan şehirlere göçler arttı.",
                 "ac": ["goc"], "isaret": "goc"},
                {"s": "Fabrikalarda çalışan işçi sınıfı ortaya çıktı.",
                 "ac": ["isci"], "vurgu": ["isci"], "isaret": "isci"},
                {"s": "Çalışma koşulları ağır olduğu için sosyal sorunlar da yaşandı.",
                 "ac": ["agir"], "vurgu": ["agir"], "isaret": "agir"},
                {"s": "Üretim arttıkça fabrikaların ham madde ve pazar ihtiyacı da arttı.",
                 "kapa": ["agir"], "ac": ["ihtiyac"], "vurgu": ["ihtiyac"], "isaret": "ihtiyac"},
                {"s": "Avrupa'daki fabrikalar kömür, demir, pamuk ve kauçuk gibi ham maddelere büyük ölçüde ihtiyaç duydu. Kaynakları kabaca gösteriyoruz.",
                 "kapa": ["kent"], "ac": ["harita"], "isaret": "harita"},
                {"s": "İngiltere ve Fransa gibi güçlü Avrupa devletleri ham madde aradı. Ham maddesi zengin Afrika, Asya ve Amerika'da sömürgecilik faaliyetlerini hızlandırdılar.",
                 "kapa": ["ihtiyac"], "ac": ["somur", "e-kita", "e-avr"], "vurgu": ["somur"], "isaret": "e-avr"},
                {"s": "Akılda kalsın: Üretim arttıkça ham madde arayışı da arttı; bu durum sömürgeciliği hızlandırdı.",
                 "kapa": ["e-kita"], "vurgu": ["somur"], "isaret": "somur"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 2, "soru": "Göç nereden başladı? Dokun.", "hedef": "c-koy", "dokun": ["c-koy", "c-sehir"], "gizle": ["goc"]},
            "sor": {"soru": "Fabrikalarda çalışma koşulları ağır olunca ne yaşandı?",
                    "secenekler": ["Şehirlerden köylere göç başladı", "Sosyal sorunlar yaşandı"], "dogru": 1,
                    "ipucu": "Çalışma koşullarından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Sanayi İnkılabı ve Osmanlı",
            "sahne": S3,
            "adimlar": [
                {"s": "Sanayi İnkılabı Osmanlı Devleti'ni özellikle ekonomik alanda olumsuz etkiledi.",
                 "ac": ["olumsuz"], "vurgu": ["olumsuz"], "isaret": "olumsuz"},
                {"s": "Avrupa'daki fabrikalarda makinelerle seri ve ucuz üretim yapılıyordu.",
                 "ac": ["seri"], "vurgu": ["seri"], "isaret": "seri"},
                {"s": "Bu üretim, Osmanlı'daki el tezgâhlarına ve küçük imalathanelere dayalı üretimi zor duruma düşürdü.",
                 "ac": ["mal", "e-zor"], "yol": {"n": "mal", "p": ["y-mal"]}, "sure": 4500, "isaret": "mal"},
                {"s": "Avrupa'dan gelen ucuz mallar yerli üretimin azalmasına ve birçok imalathanenin kapanmasına yol açtı.",
                 "kapa": ["e-zor"], "ac": ["kapali"], "vurgu": ["kapali"], "isaret": "kapali"},
                {"s": "Bu durum işsizliğin artmasına ve Osmanlı ekonomisinin zayıflamasına neden oldu.",
                 "ac": ["issiz"], "vurgu": ["issiz"], "isaret": "issiz"},
                {"s": "Ekonomideki gerileme siyasi ve askerî gücü de etkiledi; Osmanlı, Avrupalı devletler karşısında daha da güç kaybetti.",
                 "kapa": ["olumsuz"], "ac": ["guc"], "vurgu": ["guc"], "isaret": "guc"},
                {"s": "Akılda kalsın: Avrupa'nın ucuz malları Osmanlı'daki yerli üretimi zor duruma düşürdü.",
                 "kapa": ["issiz", "guc"], "vurgu": ["mal", "kapali"], "isaret": "mal"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 3, "soru": "Ucuz mallar yüzünden kapanan yerler hangileri? Dokun.", "hedef": "carsi", "dokun": ["carsi", "seri", "mal"], "es": {"kapali": "carsi"}},
            "sor": {"soru": "Yerli üretim azalıp imalathaneler kapanınca Osmanlı'da ne arttı?",
                    "secenekler": ["İşsizlik", "Avrupa'ya yapılan satışlar"], "dogru": 0,
                    "ipucu": "Ucuz mallar gelince Osmanlı'da nelerin değiştiğini hatırla."},
        },
        {
            "baslik": "Fransız İhtilali",
            "sahne": S4,
            "adimlar": [
                {"s": "Fransız İhtilali, 1789'da Fransa'da halkın monarşi, yani krallık yönetimine karşı başlattığı büyük bir ayaklanmadır.",
                 "vurgu": ["kral"], "isaret": "kral"},
                {"s": "On sekizinci yüzyılda kralların uzun savaşlar için yaptığı harcamalar Fransa'nın ekonomisini zayıflatmıştı.",
                 "ac": ["savas"], "vurgu": ["savas"], "isaret": "savas"},
                {"s": "Buna rağmen soylular ve din görevlileri vergi vermiyordu. Vergi yükü büyük ölçüde halkın üzerindeydi.",
                 "ac": ["ayricalik", "halk"], "vurgu": ["halk"], "isaret": "halk"},
                {"s": "Kralların halktan uzak yaşaması ve Aydınlanma ile yayılan özgürlük, eşitlik, adalet düşünceleri halkın değişim isteğini artırdı.",
                 "ac": ["e-uzak", "fikir"], "vurgu": ["fikir"], "isaret": "fikir"},
                {"s": "Kral On Altıncı Louis, ekonomik krizi çözmek için yeni vergiler koymak isteyince halkın tepkisi arttı.",
                 "kapa": ["fikir", "e-uzak"], "ac": ["yenivergi"], "vurgu": ["yenivergi"], "isaret": "yenivergi"},
                {"s": "14 Temmuz 1789'da halk Bastille Hapishanesini ele geçirdi. Bu olay Fransız İhtilali'nin başlangıcı kabul edilir.",
                 "kapa": ["savas", "kral"], "ac": ["bastille", "e-tarih"], "vurgu": ["bastille"], "isaret": "bastille"},
                {"s": "Akılda kalsın: Fransız İhtilali 1789'da Bastille Hapishanesinin ele geçirilmesiyle başladı.",
                 "kapa": ["yenivergi"], "vurgu": ["e-tarih", "bastille"], "isaret": "e-tarih"},
            ],
            "ozet": [2, 4, 5],
            "ara": {"sonra": 3, "soru": "Uzun savaşlara para harcayan kimdi? Dokun.", "hedef": "kral", "dokun": ["kral", "ayricalik", "halk"], "es": {"savas": "kral"}},
            "sor": {"soru": "Kral On Altıncı Louis ekonomik krizi çözmek için ne yapmak istedi?",
                    "secenekler": ["Yeni bir savaş başlatmak", "Yeni vergiler koymak"], "dogru": 1,
                    "ipucu": "Kralın krizi çözmek için istediği şeyi hatırla."},
        },
        {
            "baslik": "İhtilalin sonuçları",
            "sahne": S5,
            "adimlar": [
                {"s": "İhtilal sürecinde kralın yetkileri sınırlandırıldı. Halk egemenliğine dayalı yönetim anlayışı güç kazandı.",
                 "ac": ["yetki", "e-fra"], "vurgu": ["yetki"], "isaret": "yetki"},
                {"s": "İhtilalin önemli sonuçlarından biri İnsan ve Yurttaş Hakları Bildirgesi'nin yayımlanmasıdır.",
                 "ac": ["bildirge"], "vurgu": ["bildirge"], "isaret": "bildirge"},
                {"s": "Bu bildirgeyle insanların özgür ve kanun önünde eşit olduğu kabul edildi, insan hakları yasal güvence altına alındı.",
                 "ac": ["e-esit"], "vurgu": ["e-esit"], "isaret": "e-esit"},
                {"s": "Eşitlik, özgürlük ve adalet düşünceleri yalnız Fransa'da kalmadı, birçok ülkeye yayıldı.",
                 "kapa": ["yetki"], "ac": ["yayil", "e-fikir"], "vurgu": ["r-fra"], "isaret": "e-fikir"},
                {"s": "Milliyetçilik, her millete bir devlet anlayışıdır. Ortak dili, kültürü ve geçmişi olan toplulukların kendi yönetimini kurmasını savunur.",
                 "kapa": ["e-fikir"], "ac": ["milli"], "vurgu": ["milli"], "isaret": "milli"},
                {"s": "Milliyetçilik, farklı milletlerin bir arada yaşadığı imparatorluklarda bağımsızlık hareketlerine yol açtı.",
                 "kapa": ["milli"], "ac": ["imp", "e-imp", "bagimsiz"], "vurgu": ["imp"], "isaret": "imp"},
                {"s": "Bu süreçte bazı imparatorluklar parçalandı ve yerlerine yeni devletler kuruldu.",
                 "ac": ["parca", "e-yeni"], "vurgu": ["parca"], "isaret": "parca"},
                {"s": "Akılda kalsın: Fransız İhtilali insan hakları ve milliyetçilik düşüncelerini yaydı.",
                 "kapa": ["bagimsiz", "e-imp", "e-yeni"], "vurgu": ["bildirge", "r-fra"], "isaret": "bildirge"},
            ],
            "ozet": [1, 4, 6],
            "ara": {"sonra": 4, "soru": "İnsanları eşit sayan belge hangisi? Dokun.", "hedef": "bildirge", "dokun": ["bildirge", "milli"]},
            "sor": {"soru": "Milliyetçilik akımı hangi devletlerde bağımsızlık hareketlerine yol açtı?",
                    "secenekler": ["Farklı milletlerin bir arada yaşadığı imparatorluklarda", "Tek bir milletten oluşan devletlerde"], "dogru": 0,
                    "ipucu": "Milliyetçiliğin yol açtığı sonucu anlatan cümleyi hatırla."},
        },
        {
            "baslik": "Fransız İhtilali ve Osmanlı",
            "sahne": S6,
            "adimlar": [
                {"s": "Fransız İhtilali'nin yaydığı milliyetçilik akımı, çok uluslu Osmanlı ülkesinde şiddetle hissedildi.",
                 "ac": ["e-cok"], "vurgu": ["r-osm"], "isaret": "e-cok"},
                {"s": "Milliyetçilik özellikle Balkanlarda yaşayan gayrimüslim toplulukları etkiledi. Osmanlı milliyetçi isyanlarla karşılaştı.",
                 "ac": ["r-balkan", "e-balkan", "isyan", "e-isyan"], "vurgu": ["r-balkan"], "isaret": "e-balkan"},
                {"s": "Böylece devletin dağılma ve parçalanma süreci daha da hızlandı.",
                 "kapa": ["e-cok"], "ac": ["e-dagil"], "isaret": "e-dagil"},
                {"s": "Osmanlı, adalet, eşitlik, özgürlük ve demokrasi fikirlerinden de etkilendi. Devleti bir arada tutmak için bazı yenilikler yaptı.",
                 "kapa": ["e-dagil"], "ac": ["amac"], "vurgu": ["amac"], "isaret": "amac"},
                {"s": "1839'da Tanzimat Fermanı ilan edildi ve herkesin can ve mal güvenliğinin korunacağı açıklandı.",
                 "ac": ["f1", "e-f1"], "vurgu": ["f1"], "isaret": "f1"},
                {"s": "1856'da Islahat Fermanı ile gayrimüslimlere devlet memuru olabilme, kendi okullarını açabilme gibi yeni haklar verildi.",
                 "kapa": ["e-f1"], "ac": ["f2", "e-f2"], "vurgu": ["f2"], "isaret": "f2"},
                {"s": "1876'da Kanun-i Esasi ilan edildi, meşrutiyete geçildi ve Meclis-i Mebusan açıldı. Böylece halk yönetime katıldı.",
                 "kapa": ["e-f2"], "ac": ["f3", "e-f3"], "vurgu": ["f3"], "isaret": "f3"},
                {"s": "Ancak farklı milletleri bir arada tutmak zamanla zorlaştı.",
                 "kapa": ["e-f3"], "ac": ["e-zor"], "vurgu": ["e-zor"], "isaret": "e-zor"},
                {"s": "Akılda kalsın: Milliyetçilik Osmanlı'da isyanlara yol açtı; Osmanlı Tanzimat, Islahat ve Kanun-i Esasi ile yenilikler yaptı.",
                 "kapa": ["amac", "e-zor"], "vurgu": ["f1", "f2", "f3"], "isaret": "f2"},
            ],
            "ozet": [1, 3, 6],
            "ara": {"sonra": 3, "soru": "Milliyetçi isyanlar nerede çıktı? Dokun.", "hedef": "r-balkan", "dokun": ["r-balkan", "r-osm"], "gizle": ["isyan"]},
            "sor": {"soru": "Osmanlı, Tanzimat, Islahat ve Kanun-i Esasi gibi yenilikleri hangi amaçla yaptı?",
                    "secenekler": ["Yeni sömürgeler kazanmak için", "Devleti bir arada tutmak için"], "dogru": 1,
                    "ipucu": "Tanzimat Fermanı'ndan hemen önce söylenen cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Sanayi İnkılabı": {"bolum": 0, "kadar": 5, "vurgu": ["fabrika", "watt"], "klip": [0, 6]},
        "İşçi Sınıfı": {"bolum": 1, "kadar": 3, "vurgu": ["isci", "agir"], "klip": [0, 3]},
        "Ham Madde ve Pazar": {"bolum": 1, "kadar": 6, "vurgu": ["somur", "harita"], "klip": [3, 6]},
        "Sanayi İnkılabı ve Osmanlı": {"bolum": 2, "kadar": 5, "vurgu": ["mal", "kapali"], "klip": [1, 6]},
        "Fransız İhtilali": {"bolum": 3, "kadar": 6, "vurgu": ["bastille", "e-tarih"], "klip": [0, 6]},
        "İhtilalin Sonuçları": {"bolum": 4, "kadar": 7, "vurgu": ["bildirge", "imp"], "klip": [0, 7]},
        "Fransız İhtilali ve Osmanlı": {"bolum": 5, "kadar": 7, "vurgu": ["f1", "f2", "f3"], "klip": [0, 7]},
    },
}
