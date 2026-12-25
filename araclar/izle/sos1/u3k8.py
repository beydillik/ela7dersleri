# Sosyal u3k8 — Lale Devri ve Nizâm-ı Cedîd · İzle verisi (kitap s. 125–127; konu s. 125–127)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 125: Lale Devri 1718 Pasarofça Antlaşması – 1730 Patrona Halil İsyanı; adını İstanbul'da büyük ilgiyle yetiştirilen lalelerden aldı;
#          III. Ahmed Batı ile yakın ilişkilere öncülük eden yenilikçi padişah, kültür, sanat, bilimde Batı örnek; sadrazam Nevşehirli Damat
#          İbrahim Paşa yenileşmeyi destekledi; sanat, mimari, eğitim; imar faaliyetleri hız kazandı. Kaynak B: kütüphaneler, çeşmeler, köşkler,
#          bahçeler; Sultan III. Ahmed Çeşmesi; Muşkara → Nevşehir; Damat İbrahim Paşa ilim ve sanat çevrelerini destekledi, yeni kütüphaneler;
#          1727 İbrahim Müteferrika ilk Türk matbaası, kitap basımı hızlandı, bilgiye erişim kolaylaştı; Yirmisekiz Mehmed Çelebi Efendi Fransa'ya
#          elçi, bilimsel, kültürel, teknik gelişmeleri rapor; Osmanlı yöneticileri Batı'daki ilerlemeleri yakından tanıdı.
#   s. 126: Bilgi Kutusu: yangınlara karakollardaki askerler ve halk; ahşap ev çok, yetersiz; 1720 Tulumbacılar Ocağı ilk itfaiye; çiçek aşısı.
#          XVIII. yüzyılın sonu: eski güç kaybı, askerî ve idari gerileme; III. Selim köklü reformlar; Avrupa'yı takip, kapsamlı yenileşmeyle
#          güvence; Nizâm-ı Cedîd (Yeni Düzen); amaç tüm kurumlarda disiplin ve düzen; eğitim, diplomasi, ekonomi, kültür.
#   s. 127: Kaynak C: disiplinini yitiren Yeniçeri Ocağı'nın yanında Avrupa usulü yeni ordu, Nizâm-ı Cedîd Ordusu; modern silahlar; topçu,
#          humbaracı, lağımcı ocakları; donanma, tersaneler, yeni gemiler; Kara Mühendishanesi, subay, tercüme; İrâd-ı Cedîd Hazinesi, yeni
#          vergiler; yerli üretim için Azatlı'da kumaş, Beykoz'da kâğıt fabrikaları; Londra, Paris, Berlin, Viyana ilk daimî elçilikler; Batı izlendi.
# Bilerek alınmayanlar: s. 126 "önemli gördüğüm iki gelişme" tablosu, s. 127 Venn şeması etkinliği (Kısa Cevap ve Hatırla ve Tekrarla ile
#   örtüşüyor), s. 135 Kaynak G (matbaa girişimi ve muhalefet; u3k9'un sayfa aralığında, Lale Devri'ne ait etkinlik).
# Kitap dışı basitleştirmeler:
#   Padişah, sadrazam, elçi, asker ve itfaiyeciler yüzsüz simge figür; taç, tuğra, sancak gibi semboller yok.
#   Çeşme, köşk, kütüphane, matbaa, tulumba, tersane çizimleri şematik; Sultan III. Ahmed Çeşmesi'nin biçimi gerçeğe benzemez.
#   Avrupa haritası çok kaba; ülke yerleri yalnız gösterim (elçinin yolu düz ok).
#   Anlatımda Roma rakamı XII'yi geçince sözle: "On sekizinci yüzyıl".

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
            f"paint-order='stroke' stroke-linejoin='round'>{s}</text>")


def lale(x, y, renk="#e8455a", s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,0 L0,-16' stroke='#2f9e44' stroke-width='2'/>"
            "<path d='M0,-6 Q-7,-10 -6,-16 Q-2,-11 0,-8' fill='#2f9e44'/>"
            f"<path d='M-5,-16 Q-6,-27 -2,-25 L0,-29 L2,-25 Q6,-27 5,-16 Q0,-12 -5,-16 Z' fill='{renk}' stroke='#1b2340' stroke-width='.7'/></g>")


def cesme(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-24' y='-34' width='48' height='34' fill='#efe6cf' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-30,-34 L30,-34 L24,-42 L-24,-42 Z' fill='#5c8f9e' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-28,-42 Q0,-58 28,-42' fill='#7fb3c2' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-12,0 L-12,-18 Q0,-30 12,-18 L12,0' fill='#c9b98f' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M0,-12 L0,-6' stroke='#9fd8ff' stroke-width='2'/><ellipse cx='0' cy='-2' rx='8' ry='2' fill='#9fd8ff'/></g>")


def kosk(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-22' y='-26' width='44' height='26' fill='#f4ecd4' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-28,-26 L0,-40 L28,-26 Z' fill='#b0543c' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{a}' y='-20' width='8' height='12' rx='4' fill='#7fb3c2'/>" for a in (-16, -4, 8)) + "</g>")


def kutuphane(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-22' y='-30' width='44' height='30' fill='#e9dcb5' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-26,-30 Q0,-46 26,-30 Z' fill='#7d8bb8' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{a}' y='-22' width='5' height='16' fill='{c}'/>" for a, c in ((-14, '#c0563a'), (-8, '#2f9e6e'), (-2, '#d9a441'), (4, '#4f7cff'), (10, '#c0563a')))
            + "</g>")


def kitap(x, y, renk="#c0563a"):
    return (f"<g transform='translate({x} {y})'><rect x='-7' y='-9' width='14' height='18' rx='1.5' fill='{renk}' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-4,-4 L4,-4 M-4,0 L4,0' stroke='#f4ecd4' stroke-width='1'/></g>")


def matbaa(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-26' y='-8' width='52' height='8' fill='#6b4a2b' stroke='#1b2340'/>"
            "<path d='M-20,-8 L-20,-50 M20,-8 L20,-50' stroke='#6b4a2b' stroke-width='5'/><rect x='-24' y='-54' width='48' height='7' fill='#6b4a2b' stroke='#1b2340'/>"
            "<path d='M0,-47 L0,-30' stroke='#9aa4b8' stroke-width='3'/><rect x='-14' y='-30' width='28' height='6' fill='#5c677d' stroke='#1b2340'/>"
            "<path d='M-14,-40 L14,-40' stroke='#9aa4b8' stroke-width='2.5'/><rect x='-12' y='-16' width='24' height='8' fill='#f4f6fb' stroke='#1b2340' stroke-width='.8'/></g>")


def ev(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-16' y='-26' width='32' height='26' fill='#a8743f' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<path d='M-16,{a} L16,{a}' stroke='#7e5228' stroke-width='1'/>" for a in (-20, -14, -8))
            + "<path d='M-20,-26 L0,-38 L20,-26 Z' fill='#7e5228' stroke='#1b2340' stroke-width='1'/><rect x='-5' y='-12' width='10' height='12' fill='#4a321c'/></g>")


def alev(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,0 C-12,-4 -10,-18 -4,-26 C-3,-18 2,-18 2,-24 C8,-16 12,-6 0,0 Z' fill='#ff7b2e'/>"
            "<path d='M0,-2 C-5,-4 -5,-11 -1,-15 C0,-10 3,-10 3,-13 C6,-8 5,-3 0,-2 Z' fill='#ffd166'/></g>")


def tulumba(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-16' width='28' height='16' rx='3' fill='#c0392b' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-20,-20 L20,-20' stroke='#6b4a2b' stroke-width='3'/><path d='M0,-16 L0,-20' stroke='#6b4a2b' stroke-width='3'/>"
            "<path d='M14,-8 Q30,-10 34,-26' fill='none' stroke='#5c677d' stroke-width='3'/>"
            "<path d='M34,-26 Q38,-36 44,-40 M34,-26 Q40,-34 48,-34' fill='none' stroke='#9fd8ff' stroke-width='2' stroke-linecap='round'/></g>")


def top_(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-18,-10 L14,-16 L16,-8 L-16,-2 Z' fill='#3d4556' stroke='#1b2340' stroke-width='1'/>"
            "<circle cx='-6' cy='-2' r='7' fill='#6b4a2b' stroke='#1b2340' stroke-width='1'/><circle cx='-6' cy='-2' r='2' fill='#1b2340'/></g>")


def nizam(x, y, s=.8):
    """Nizâm-ı Cedîd askeri: koyu mavi giysi, omuzda tüfek (şematik)."""
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M8,-46 L14,4' stroke='#3d2b1f' stroke-width='2.4'/></g>"
            + kisi(x, y, "#2b4c8c", s, "kep"))


def yeniceri(x, y, s=.8, egik=0):
    return f"<g transform='rotate({egik} {x} {y})'>" + kisi(x, y, "#b0543c", s, "kavuk") + "</g>"


# ---------- Bölüm 1: Lale Devri ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Lale Devri'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='216' width='400' height='84' fill='#3a6b3a'/>"
    + bant("LALE DEVRİ · 1718–1730")
    # zaman şeridi
    + "<g id='serit'><path d='M44,62 L356,62' stroke='#c9d3f2' stroke-width='3' stroke-linecap='round'/>"
    + "<rect id='t-bar' x='60' y='57' width='280' height='10' rx='5' fill='#e8455a' fill-opacity='.85'/></g>"
    + "<g id='t1718' class='iz-gizli'><circle cx='60' cy='62' r='6' fill='#ffd166' stroke='#1b2340'/>" + yazi(60, 48, "1718", "#ffd166", 12)
    + yazi(60, 84, "Pasarofça Antlaşması", boy=10) + "</g>"
    + "<g id='t1730' class='iz-gizli'><circle cx='340' cy='62' r='6' fill='#ffd166' stroke='#1b2340'/>" + yazi(340, 48, "1730", "#ffd166", 12)
    + yazi(340, 84, "Patrona Halil İsyanı", boy=10) + "</g>"
    # lale bahçesi
    + "<g id='lale' class='iz-gizli'>" + "".join(lale(x, y, c, .95) for x, y, c in (
        (24, 262, "#e8455a"), (44, 270, "#ffd166"), (64, 260, "#c86bd6"), (84, 272, "#e8455a"), (104, 262, "#ff9f43"), (124, 270, "#e8455a"),
        (276, 262, "#ffd166"), (296, 272, "#e8455a"), (316, 262, "#c86bd6"), (336, 270, "#ff9f43"), (356, 262, "#e8455a"), (376, 272, "#ffd166")))
    + yazi(74, 292, "İstanbul'da laleler", "#ffd166", 10) + "</g>"
    # kişiler
    + "<g id='ahmed' class='iz-gizli'>" + kisi(150, 206, "#7d4fb0", 1.25, "kavuk") + "</g>"
    + lbl("y-ahmed", 150, 226, ["III. Ahmed", "padişah"], boy=10, renk="#fff")
    + "<g id='ibrahim' class='iz-gizli'>" + kisi(250, 206, "#2f6f9e", 1.2, "kavuk") + "</g>"
    + lbl("y-ibr", 250, 226, ["Nevşehirli Damat", "İbrahim Paşa · sadrazam"], boy=10, renk="#fff")
    + kutu("bati", 104, 94, 192, ["Batı örnek alındı", "kültür · sanat · bilim"], renk="#ffd166", boy=10.5)
    + kutu("imar", 104, 94, 192, ["sanat · mimari · eğitim", "imar faaliyetleri hızlandı"], renk="#b8ffd6", boy=10.5)
    + "</svg>"
)

# ---------- Bölüm 2: İmar ve Avrupa ile ilişkiler ----------
PE = gorunum(-11, 45, 59, 33.5, 0, 400, 24, 300)


def ulke(id_, lon, lat, rx, ry):
    (x, y), (x2, y2) = PE(lon, lat), PE(lon + rx, lat - ry)
    return (f"<ellipse id='{id_}' data-tik='1' cx='{x:.1f}' cy='{y:.1f}' rx='{abs(x2 - x):.1f}' ry='{abs(y2 - y):.1f}' fill='#ffd166' fill-opacity='.55' "
            "stroke='#5a4a2a' stroke-width='1'/>")


_ist, _par = PE(28.98, 41.01), PE(2.35, 48.85)
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='İmar ve Avrupa ile ilişkiler'>" + _ZEMIN
    + dunya(PE, "k82")
    + ulke("r-fra", 2.5, 46.6, 3.6, 2.6) + ulke("r-isp", -3.8, 40.2, 4.2, 2.4) + ulke("r-avs", 15.0, 47.7, 3.2, 1.7) + ulke("r-ing", -1.6, 52.6, 1.6, 1.6)
    + sehir(PE, "c-ist", 28.98, 41.01, "İstanbul", dy=14, gizli=False, boy=10.5)
    + ok(gorunum(0, 400, 0, 300, 0, 400, 0, 300), "elci-ok", [(_ist[0] - 4, _ist[1] - 4), (180, 150), (_par[0] + 22, _par[1] + 12)], renk="#fff", w=2.6)
    + "</g>"
    + lbl("e-fra", PE(2.5, 46.6)[0], PE(2.5, 46.6)[1] + 4, ["Fransa"], boy=11, renk="#fff")
    + kutu("rapor", 204, 30, 188, ["Avrupa'daki gelişmeler", "bilim · kültür · teknik", "→ rapor et"], renk="#ffd166", boy=10.5)
    + kutu("tani", 204, 30, 188, ["Osmanlı yöneticileri", "Batı'daki ilerlemeleri", "yakından tanıdı"], renk="#b8ffd6", boy=10.5)
    + lbl("c-harita", 8, 294, ["Harita çok sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="start")
    # İstanbul'da imar (başta görünür; haritanın üstünü örter)
    + "<g id='imar'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a6b3a'/>"
    + "<g id='kutup' class='iz-gizli'>" + kutuphane(56, 226, 1.3) + yazi(56, 244, "kütüphane", boy=10) + "</g>"
    + "<g id='cesme' class='iz-gizli'>" + cesme(150, 226, 1.4) + yazi(150, 244, "çeşme", boy=10) + "</g>"
    + "<g id='kosk' class='iz-gizli'>" + kosk(250, 226, 1.3) + yazi(250, 244, "köşk", boy=10) + "</g>"
    + "<g id='bahce' class='iz-gizli'>" + "".join(lale(x, 236, c, .8) for x, c in ((318, "#e8455a"), (334, "#ffd166"), (350, "#c86bd6"), (366, "#e8455a"), (382, "#ff9f43")))
    + "<circle cx='350' cy='196' r='18' fill='#2f9e44'/><path d='M350,214 L350,226' stroke='#6b4a2b' stroke-width='4'/>" + yazi(350, 260, "bahçe", boy=10) + "</g>"
    + lbl("e-cesme", 150, 274, ["Sultan III. Ahmed Çeşmesi"], boy=10.5, renk="#ffd166")
    + kutu("nev", 12, 34, 220, ["Muşkara yeniden imar edildi", "→ Nevşehir"], renk="#b8ffd6", boy=10.5)
    + "</g>"
    + bant("İMAR VE AVRUPA İLE İLİŞKİLER")
    + "</svg>"
)

# ---------- Bölüm 3: Matbaa ve Tulumbacılar Ocağı ----------
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Matbaa ve Tulumbacılar Ocağı'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='230' width='400' height='70' fill='#3a4a3a'/>"
    + "<path d='M200,30 L200,292' stroke='#5c6aa0' stroke-width='1.5' stroke-dasharray='4 4'/>"
    + bant("MATBAA VE TULUMBACILAR OCAĞI")
    + "<g id='matbaa' class='iz-gizli'>" + matbaa(70, 230, 1.5) + "</g>"
    + lbl("e-1727", 70, 52, ["1727 · İbrahim Müteferrika", "ilk Türk matbaası"], boy=10.5, renk="#ffd166")
    + "<g id='kitaplar' class='iz-gizli'>" + "".join(kitap(x, y, c) for x, y, c in (
        (128, 220, "#c0563a"), (146, 220, "#2f9e6e"), (164, 220, "#4f7cff"), (137, 200, "#d9a441"), (155, 200, "#c0563a"), (146, 180, "#2f9e6e")))
    + "</g>"
    + lbl("y-kitap", 100, 262, ["kitap basımı hızlandı", "bilgiye erişim kolaylaştı"], boy=10, renk="#fff")
    + kutu("kutup", 16, 34, 172, ["Damat İbrahim Paşa:", "yeni kütüphaneler"], renk="#b8ffd6", boy=10.5)
    + "<g id='evler' class='iz-gizli'>" + ev(236, 230, 1.1) + ev(282, 230, 1.0) + ev(326, 230, 1.15) + ev(372, 230, 1.0) + "</g>"
    + lbl("e-ahsap", 334, 262, ["ahşap evler çok"], boy=10.5, renk="#ffd166")
    + "<g id='alev' class='iz-gizli iz-kipir'>" + alev(282, 196, 1.2) + alev(326, 190, 1.4) + alev(304, 204, .9) + "</g>"
    + "<g id='halk' class='iz-gizli'>" + kisi(222, 286, "#8a7f6a", .65) + kisi(240, 288, "#4f7cff", .65, "kep") + kisi(258, 286, "#8a7f6a", .65)
    + yazi(232, 250, "askerler ve halk", boy=9.5) + "</g>"
    + kutu("yetmez", 212, 34, 180, ["büyük yangınlarda", "müdahale yetersiz"], renk="#ff9f9f", boy=10.5)
    + "<g id='tulumba' class='iz-gizli'>" + tulumba(262, 290, 1.1) + kisi(236, 290, "#c0392b", .6) + kisi(288, 290, "#c0392b", .6) + "</g>"
    + kutu("ocak", 212, 34, 180, ["1720 · Tulumbacılar Ocağı", "ilk itfaiye teşkilatı"], renk="#ffd166", boy=10.5)
    + kutu("asi", 212, 34, 180, ["sağlık alanında:", "çiçek aşısı yaygınlaştı"], renk="#b8ffd6", boy=10.5)
    + "</svg>"
)

# ---------- Bölüm 4: III. Selim ve Nizâm-ı Cedîd ----------
_alanlar = [("ordu", 40), ("eğitim", 104), ("diplomasi", 176), ("ekonomi", 254), ("kültür", 324)]
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='III. Selim ve Nizâm-ı Cedîd'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='196' width='400' height='104' fill='#3a4a3a'/>"
    + bant("III. SELİM VE NİZÂM-I CEDÎD")
    + kutu("gerile", 12, 34, 200, ["18. yüzyılın sonu:", "Osmanlı eski gücünü kaybetti"], renk="#ff9f9f", boy=10.5)
    + "<g id='denge' class='iz-gizli'><rect x='252' y='84' width='34' height='106' fill='#7d8bb8' stroke='#1b2340'/>"
    + "<rect x='322' y='140' width='34' height='50' fill='#2f9e6e' stroke='#1b2340'/>" + yazi(269, 76, "Avrupalı", boy=9.5) + yazi(269, 204, "devletler", boy=9.5)
    + yazi(339, 132, "Osmanlı", boy=9.5) + "<path d='M339,104 L339,124 M332,116 L339,126 L346,116' stroke='#ff6b6b' stroke-width='2.6' fill='none'/>"
    + yazi(304, 224, "askerî ve idari gerileme", "#ff9f9f", 10) + "</g>"
    + "<g id='selim' class='iz-gizli'>" + kisi(110, 186, "#7d4fb0", 1.3, "kavuk") + yazi(110, 204, "III. Selim", boy=11) + "</g>"
    + kutu("nc", 12, 34, 200, ["Nizâm-ı Cedîd", "= Yeni Düzen"], renk="#ffd166", boy=11.5)
    + "<g id='alan' class='iz-gizli'>" + "".join(
        f"<g><rect x='{x - 30}' y='238' width='60' height='26' rx='8' fill='#1b2340' fill-opacity='.9' stroke='{'#ffd166' if i == 0 else '#b8ffd6'}'/>"
        + yazi(x, 255, ad, '#ffd166' if i == 0 else '#fff', 10) + "</g>" for i, (ad, x) in enumerate(_alanlar))
    + "</g>"
    + lbl("e-tum", 200, 284, ["devletin tüm kurumlarında disiplin ve düzen"], boy=10, renk="#b8ffd6")
    + "</svg>"
)

# ---------- Bölüm 5: Nizâm-ı Cedîd Ordusu ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Nizâm-ı Cedîd Ordusu'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='150' width='400' height='84' fill='#3a4a3a'/><rect y='234' width='400' height='66' fill='#2b5d8e'/>"
    + bant("NİZÂM-I CEDÎD ORDUSU")
    + "<g id='yenic'>" + yeniceri(40, 200, .8, -8) + yeniceri(66, 204, .8, 6) + yeniceri(90, 198, .8, -4) + yeniceri(114, 214, .75, 10) + "</g>"
    + lbl("e-yenic", 66, 146, ["Yeniçeri Ocağı", "disiplinini yitirdi"], boy=10, renk="#ff9f9f")
    + "<g id='ordu' class='iz-gizli'>" + "".join(nizam(x, y) for y in (196, 226) for x in (172, 198, 224, 250)) + "</g>"
    + lbl("e-ordu", 212, 146, ["Nizâm-ı Cedîd Ordusu", "Avrupa usulü eğitim"], boy=10, renk="#ffd166")
    + kutu("silah", 12, 34, 180, ["askerler", "modern silahlarla donatıldı"], renk="#b8ffd6", boy=10.5)
    + "<g id='top' class='iz-gizli'>" + top_(312, 210, 1.3) + top_(352, 222, 1.1) + "</g>"
    + kutu("ocaklar", 204, 34, 188, ["topçu · humbaracı · lağımcı", "ocakları yeniden düzenlendi"], renk="#ffd166", boy=10.5)
    + "<g id='tersane' class='iz-gizli'><rect x='12' y='240' width='86' height='26' fill='#8d8778' stroke='#1b2340'/>"
    + "<path d='M12,240 L55,226 L98,240 Z' fill='#6b4a2b' stroke='#1b2340'/>" + yazi(55, 258, "tersane", boy=10)
    + gemi(150, 270, 1.4) + gemi(210, 274, 1.2) + gemi(266, 270, 1.4) + "</g>"
    + lbl("y-donanma", 200, 294, ["tersaneler yenilendi · yeni gemiler"], boy=10, renk="#fff")
    + "</svg>"
)

# ---------- Bölüm 6: III. Selim'in diğer yenilikleri ----------
def karo(id_, x, y, baslik, satirlar, renk, cizim=""):
    t = "".join(yazi(x + 90, y + 40 + 14 * i, s, "#fff", 10) for i, s in enumerate(satirlar))
    return (f"<g id='{id_}' class='iz-gizli'><rect x='{x}' y='{y}' width='180' height='{26 + 14 * len(satirlar) + 14}' rx='10' fill='#1b2340' fill-opacity='.92' stroke='{renk}'/>"
            + yazi(x + 90, y + 20, baslik, renk, 11) + t + cizim + "</g>")


S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='III. Selim’in diğer yenilikleri'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/>"
    + bant("III. SELİM'İN DİĞER YENİLİKLERİ")
    + karo("t-egitim", 12, 34, "Eğitim", ["Kara Mühendishanesi", "subay yetiştirildi"], "#9fd8ff")
    + lbl("e-tercume", 102, 116, ["Avrupa dillerinden", "bilimsel eserler tercüme edildi"], boy=9.5, renk="#c9d3f2")
    + karo("t-hazine", 208, 34, "Ekonomi", ["İrâd-ı Cedîd Hazinesi", "yeni vergiler"], "#ffd166", kese(368, 52))
    + karo("t-fab", 12, 162, "Fabrikalar", ["Azatlı: kumaş", "Beykoz: kâğıt"], "#b8ffd6")
    + karo("t-elci", 208, 162, "Diplomasi: ilk daimî elçilikler", ["Londra · Paris", "Berlin · Viyana"], "#e6dcff")
    + lbl("e-izle", 298, 248, ["Batı'daki gelişmeler", "yakından izlendi"], boy=9.5, renk="#c9d3f2")
    + "<g id='selim2'>" + kisi(200, 292, "#7d4fb0", .9, "kavuk") + "</g>"
    + "</svg>"
)

IZLE = {
    "baslik": "Lale Devri ve Nizâm-ı Cedîd",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "1720 Tulumbacılar Ocağı, 1727 ilk Türk {matbaası|elçiliği}."},
            {"i": 4, "c": "Nizâm-ı Cedîd Ordusu {Avrupa|Yeniçeri} usullerine göre eğitildi."}],
    "bolumler": [
        {
            "baslik": "Lale Devri",
            "sahne": S1,
            "adimlar": [
                {"s": "Lale Devri, 1718'de Pasarofça Antlaşması ile başlayıp 1730'da Patrona Halil İsyanı ile sona eren dönemdir.",
                 "ac": ["t1718", "t1730"], "vurgu": ["t-bar"], "isaret": "t-bar"},
                {"s": "Dönem adını, o yıllarda İstanbul'da büyük bir ilgiyle yetiştirilen lalelerden aldı.",
                 "ac": ["lale"], "vurgu": ["lale"], "isaret": "lale"},
                {"s": "Sultan III. Ahmed, Osmanlı Devleti'nin Batı ile daha yakın ilişkiler kurmasına öncülük eden yenilikçi bir padişahtır.",
                 "ac": ["ahmed", "y-ahmed"], "vurgu": ["ahmed"], "isaret": "ahmed"},
                {"s": "Onun döneminde kültür, sanat ve bilim alanlarında Batı örnek alınarak yenilikler başladı.",
                 "ac": ["bati"], "vurgu": ["bati"], "isaret": "bati"},
                {"s": "Dönemin sadrazamı Nevşehirli Damat İbrahim Paşa da bu yenileşme çalışmalarını destekledi.",
                 "ac": ["ibrahim", "y-ibr"], "vurgu": ["ibrahim"], "isaret": "ibrahim"},
                {"s": "Sanat, mimari ve eğitimde önemli gelişmeler oldu. İstanbul başta olmak üzere birçok şehirde imar faaliyetleri hız kazandı.",
                 "kapa": ["bati"], "ac": ["imar"], "vurgu": ["imar"], "isaret": "imar"},
                {"s": "Akılda kalsın: Lale Devri 1718 ile 1730 arasıdır; bu dönemde Batı örnek alındı.",
                 "kapa": ["imar", "y-ibr"], "vurgu": ["t-bar", "lale"], "isaret": "t-bar"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 4, "soru": "Padişah III. Ahmed hangisi? Dokun.", "hedef": "ahmed", "dokun": ["ahmed", "ibrahim", "lale"], "gizle": ["y-ahmed", "y-ibr"]},
            "sor": {"soru": "Lale Devri'nde Batı örnek alınarak yapılan yenileşme çalışmalarını destekleyen sadrazam kimdi?",
                    "secenekler": ["Yirmisekiz Mehmed Çelebi", "Nevşehirli Damat İbrahim Paşa"], "dogru": 1,
                    "ipucu": "Dönemin sadrazamından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "İmar ve Avrupa ile ilişkiler",
            "sahne": S2,
            "adimlar": [
                {"s": "Lale Devri'nde imar faaliyetleri öne çıktı. İstanbul'da kütüphaneler, çeşmeler, köşkler ve bahçeler yapıldı.",
                 "ac": ["kutup", "cesme", "kosk", "bahce"], "isaret": "cesme"},
                {"s": "Sultan III. Ahmed Çeşmesi, dönemin mimari anlayışını yansıtan en güzel örneklerden biridir.",
                 "ac": ["e-cesme"], "vurgu": ["cesme"], "isaret": "cesme"},
                {"s": "Damat İbrahim Paşa, doğduğu yer olan Muşkara'yı yeniden imar ettirdi ve burayı Nevşehir adıyla şehir hâline getirdi.",
                 "ac": ["nev"], "vurgu": ["nev"], "isaret": "nev"},
                {"s": "Bu dönemde Osmanlı Devleti, Avrupa ile ilişkilerini de geliştirdi.",
                 "kapa": ["imar"], "isaret": "c-ist"},
                {"s": "Yirmisekiz Mehmed Çelebi Efendi, elçi olarak Fransa'ya gönderildi.",
                 "ac": ["elci-ok", "e-fra"], "vurgu": ["r-fra"], "isaret": "r-fra"},
                {"s": "Ondan Avrupa'daki bilimsel, kültürel ve teknik gelişmeleri rapor etmesi istendi.",
                 "ac": ["rapor"], "vurgu": ["rapor"], "isaret": "rapor"},
                {"s": "Böylece Osmanlı yöneticileri Batı'daki ilerlemeleri yakından tanıma fırsatı buldu.",
                 "kapa": ["rapor"], "ac": ["tani"], "vurgu": ["tani"], "isaret": "tani"},
                {"s": "Akılda kalsın: Lale Devri'nde İstanbul'da imar arttı ve Avrupa ile ilişkiler gelişti.",
                 "kapa": ["elci-ok", "e-fra"], "vurgu": ["tani"], "isaret": "c-ist"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 2, "soru": "III. Ahmed'in adını taşıyan yapı hangisi? Dokun.", "hedef": "cesme", "dokun": ["cesme", "kutup", "kosk", "bahce"]},
            "sor": {"soru": "Yirmisekiz Mehmed Çelebi'nin elçi olarak gönderildiği ülkeye dokun.",
                    "hedef": "r-fra", "ad": "Fransa",
                    "ipucu": "Elçinin hangi ülkeye gittiğinden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Matbaa ve Tulumbacılar Ocağı",
            "sahne": S3,
            "adimlar": [
                {"s": "1727'de İbrahim Müteferrika ilk Türk matbaasını açtı.",
                 "ac": ["matbaa", "e-1727"], "vurgu": ["matbaa"], "isaret": "matbaa"},
                {"s": "Matbaa sayesinde kitap basımı hızlandı ve bilgiye erişim kolaylaştı.",
                 "ac": ["kitaplar", "y-kitap"], "vurgu": ["kitaplar"], "isaret": "kitaplar"},
                {"s": "Damat İbrahim Paşa bilim ve sanat çevrelerini destekledi, İstanbul'da yeni kütüphaneler kurdurdu.",
                 "kapa": ["e-1727"], "ac": ["kutup"], "vurgu": ["kutup"], "isaret": "kutup"},
                {"s": "Lale Devri'ne kadar yangınlara karakollardaki askerler ve halk müdahale ediyordu.",
                 "ac": ["evler", "alev", "halk"], "isaret": "halk"},
                {"s": "Ancak İstanbul'da ahşap ev çok olduğu için büyük yangınlarda bu müdahaleler yetersiz kalıyordu.",
                 "ac": ["e-ahsap", "yetmez"], "vurgu": ["evler"], "isaret": "evler"},
                {"s": "Bu nedenle 1720'de Osmanlı Devleti'nin ilk itfaiye teşkilatı olan Tulumbacılar Ocağı kuruldu.",
                 "kapa": ["yetmez", "e-ahsap", "halk", "alev"], "ac": ["tulumba", "ocak"], "vurgu": ["tulumba"], "isaret": "tulumba"},
                {"s": "Sağlık alanında ise çiçek aşısı uygulaması yaygınlaştı.",
                 "kapa": ["ocak"], "ac": ["asi"], "vurgu": ["asi"], "isaret": "asi"},
                {"s": "Akılda kalsın: Lale Devri'nde matbaa açıldı ve ilk itfaiye teşkilatı kuruldu.",
                 "kapa": ["asi", "y-kitap"], "vurgu": ["matbaa", "tulumba"], "isaret": "matbaa"},
            ],
            "ozet": [0, 3, 5],
            "ara": {"sonra": 3, "soru": "Kitap basılan yer hangisiydi? Dokun.", "hedef": "matbaa", "dokun": ["matbaa", "kutup", "evler"], "es": {"kitaplar": "matbaa"}, "gizle": ["y-kitap"]},
            "sor": {"soru": "Matbaanın açılmasıyla ne kolaylaştı?",
                    "secenekler": ["Bilgiye erişim kolaylaştı", "Yangınlar daha çabuk söndürüldü"], "dogru": 0,
                    "ipucu": "Matbaanın sağladığı faydadan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "III. Selim ve Nizâm-ı Cedîd",
            "sahne": S4,
            "adimlar": [
                {"s": "On sekizinci yüzyılın sonlarına doğru Osmanlı Devleti eski gücünü kaybetmişti.",
                 "ac": ["gerile"], "vurgu": ["gerile"], "isaret": "gerile"},
                {"s": "Avrupalı devletler karşısında askerî ve idari alanlarda gerileme yaşıyordu.",
                 "ac": ["denge"], "vurgu": ["denge"], "isaret": "denge"},
                {"s": "Bunun üzerine Sultan III. Selim, devleti yeniden güçlendirmek için köklü reformlara yöneldi.",
                 "ac": ["selim"], "vurgu": ["selim"], "isaret": "selim"},
                {"s": "Padişah Avrupa'daki gelişmeleri yakından izliyordu. Devletin geleceğini ancak kapsamlı bir yenileşmeyle güvenceye alabileceğine inanıyordu.",
                 "isaret": "selim"},
                {"s": "III. Selim'in başlattığı bu yenilik çalışmalarına Nizâm-ı Cedîd, yani Yeni Düzen denir.",
                 "kapa": ["gerile"], "ac": ["nc"], "vurgu": ["nc"], "isaret": "nc"},
                {"s": "Amacı yalnızca orduda değil, devletin tüm kurumlarında disiplin ve düzen sağlamaktı.",
                 "ac": ["alan", "e-tum"], "vurgu": ["alan"], "isaret": "alan"},
                {"s": "Bu yüzden yenilikler askerî alanla sınırlı kalmadı; eğitim, diplomasi, ekonomi ve kültür alanlarına da yayıldı.",
                 "kapa": ["e-tum"], "vurgu": ["alan"], "isaret": "alan"},
                {"s": "Akılda kalsın: III. Selim'in yenilik çalışmalarına Nizâm-ı Cedîd, yani Yeni Düzen denir.",
                 "vurgu": ["nc", "selim"], "isaret": "nc"},
            ],
            "ozet": [0, 4, 5],
            "ara": {"sonra": 5, "soru": "Padişah hangi alanları düzeltmek istedi? Birine dokun.", "hedef": "alan", "dokun": ["alan", "nc", "selim"]},
            "sor": {"soru": "III. Selim, devletin geleceğini nasıl güvenceye alabileceğine inanıyordu?",
                    "secenekler": ["Yalnız orduyu güçlendirerek", "Kapsamlı bir yenileşme hareketiyle"], "dogru": 1,
                    "ipucu": "Padişahın neye inandığından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Nizâm-ı Cedîd Ordusu",
            "sahne": S5,
            "adimlar": [
                {"s": "Askerî alanda Yeniçeri Ocağı disiplinini yitirmişti.",
                 "ac": ["e-yenic"], "vurgu": ["yenic"], "isaret": "yenic"},
                {"s": "Yeniçeri Ocağı'nın yanında, Avrupa usullerine göre eğitilen yeni bir ordu kuruldu.",
                 "ac": ["ordu"], "vurgu": ["ordu"], "isaret": "ordu"},
                {"s": "Bu orduya, yeniliklerin genel adı olan Nizâm-ı Cedîd Ordusu adı verildi.",
                 "ac": ["e-ordu"], "vurgu": ["ordu"], "isaret": "e-ordu"},
                {"s": "Askerler modern silahlarla donatıldı.",
                 "ac": ["silah"], "vurgu": ["silah"], "isaret": "silah"},
                {"s": "Topçu, humbaracı ve lağımcı ocakları yeniden düzenlendi.",
                 "kapa": ["silah"], "ac": ["top", "ocaklar"], "vurgu": ["top"], "isaret": "top"},
                {"s": "Donanma güçlendirildi; tersaneler yenilendi ve yeni gemiler inşa edildi.",
                 "kapa": ["ocaklar"], "ac": ["tersane", "y-donanma"], "vurgu": ["tersane"], "isaret": "tersane"},
                {"s": "Akılda kalsın: Nizâm-ı Cedîd Ordusu, Yeniçeri Ocağı'nın yanında kurulan yeni ordudur.",
                 "kapa": ["y-donanma", "tersane"], "vurgu": ["ordu"], "isaret": "ordu"},
            ],
            "ozet": [1, 2, 5],
            "ara": {"sonra": 3, "soru": "Modern silahlarla donatılan askerler hangileri? Dokun.", "hedef": "ordu", "dokun": ["ordu", "yenic"], "gizle": ["silah"]},
            "sor": {"soru": "Donanmayı güçlendirmek için neler yapıldı?",
                    "secenekler": ["Tersaneler yenilendi, yeni gemiler yapıldı", "Donanma Yeniçeri Ocağı'na bağlandı"], "dogru": 0,
                    "ipucu": "Donanmadan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "III. Selim'in diğer yenilikleri",
            "sahne": S6,
            "adimlar": [
                {"s": "Eğitim alanında Kara Mühendishanesi gibi okullar açıldı ve subaylar yetiştirildi.",
                 "ac": ["t-egitim"], "vurgu": ["t-egitim"], "isaret": "t-egitim"},
                {"s": "Avrupa dillerinden bilimsel eserler tercüme edildi.",
                 "ac": ["e-tercume"], "isaret": "e-tercume"},
                {"s": "Yeniliklerin giderlerini karşılamak için İrâd-ı Cedîd Hazinesi kuruldu. Ordunun ve yeniliklerin masrafları yeni vergilerle karşılandı.",
                 "ac": ["t-hazine"], "vurgu": ["t-hazine"], "isaret": "t-hazine"},
                {"s": "Yerli üretimi artırmak için İstanbul Azatlı'da kumaş, Beykoz'da kâğıt fabrikaları kuruldu.",
                 "ac": ["t-fab"], "vurgu": ["t-fab"], "isaret": "t-fab"},
                {"s": "III. Selim ilk daimî elçilikleri Londra, Paris, Berlin ve Viyana'da açtırdı.",
                 "ac": ["t-elci"], "vurgu": ["t-elci"], "isaret": "t-elci"},
                {"s": "Böylece Batı'daki siyasi, askerî ve bilimsel gelişmeler yakından izlendi.",
                 "ac": ["e-izle"], "isaret": "e-izle"},
                {"s": "Akılda kalsın: III. Selim'in yenilikleri eğitimden ekonomiye ve diplomasiye kadar uzandı.",
                 "kapa": ["e-tercume", "e-izle"], "vurgu": ["t-egitim", "t-hazine", "t-fab", "t-elci"], "isaret": "selim2"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 3, "soru": "Yeniliklerin parası nereden sağlandı? Dokun.", "hedef": "t-hazine", "dokun": ["t-egitim", "t-hazine", "t-fab"]},
            "sor": {"soru": "Azatlı ve Beykoz'daki fabrikalar hangi amaçla kuruldu?",
                    "secenekler": ["Subay yetiştirmek için", "Yerli üretimi artırmak için"], "dogru": 1,
                    "ipucu": "Kumaş ve kâğıt fabrikalarından söz eden cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Lale Devri": {"bolum": 0, "kadar": 2, "vurgu": ["t-bar", "lale"], "klip": [0, 2]},
        "Batı ile Yakın İlişkiler": {"bolum": 1, "kadar": 6, "vurgu": ["r-fra", "elci-ok"], "klip": [3, 7]},
        "İlk Türk Matbaası": {"bolum": 2, "kadar": 3, "vurgu": ["matbaa", "kitaplar"], "klip": [0, 3]},
        "Tulumbacılar Ocağı": {"bolum": 2, "kadar": 6, "vurgu": ["tulumba"], "klip": [3, 7]},
        "Nizâm-ı Cedîd": {"bolum": 3, "kadar": 7, "vurgu": ["nc", "alan"], "klip": [0, 7]},
        "Nizâm-ı Cedîd Ordusu": {"bolum": 4, "kadar": 6, "vurgu": ["ordu", "tersane"], "klip": [0, 6]},
        "III. Selim'in Diğer Yenilikleri": {"bolum": 5, "kadar": 6, "vurgu": ["t-egitim", "t-hazine", "t-fab", "t-elci"], "klip": [0, 6]},
    },
}
