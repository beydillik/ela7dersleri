# Sosyal u3k6 — Rönesans, Reform ve Aydınlanma · İzle verisi (kitap s. 116–121; konu s. 116–121)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 116: Rönesans 14 ve 16. yüzyıllar arası; düşünce, sanat, edebiyat, bilim ve teknik; İtalya'da başladı, Fransa, Almanya, İngiltere; kilisenin
#          baskısıyla oluşan düşüncelerden sıyrılıp akıl ve bilim; nedenler: Haçlı saldırıları sırasında Müslümanlardan öğrenilen matbaa, kitaplar,
#          okuma imkânı; Eski Roma, Yunan ve İslam dünyasının bilimsel eserleri; İstanbul'un fethiyle Doğu Roma'dan kaçan bilim insanları ve eserler;
#          zenginleşen burjuvanın desteği; büyük seyahatlerle kilisenin bazı düşüncelerinin yanlış anlaşılması.
#   s. 117: sanatın, kültür ve bilimin yeniden canlandığı dönem; gözlem ve deneye dayalı düşünme; Leonardo da Vinci, Michelangelo resim ve heykel;
#          Galileo, Kopernik evren ve doğa; Avrupa'yı modern çağa taşıyan dönüşüm; sonuçlar: bilim, sanat, edebiyat, düşünce ve eğitimde gelişme;
#          akıl, deney, gözlem, modern bilimlerin temelleri; hümanizm (insan merkezli), bireyin değeri; kilisenin etkisi azaldı, özgür düşünce;
#          matbaa yaygınlaştı, bilgiye ulaşmak kolaylaştı, eğitim; Reform ve Aydınlanma'ya zemin.
#   s. 118: Osmanlı Rönesans gelişmelerini takip etti; askerî ve teknik alanda yenilik; 17. yüzyıldan itibaren ıslahat düşüncesi; haritacılık,
#          astronomi, matematik, tıp; topçuluk ve mühendislik; minyatür, süsleme. Reform: 16. yüzyıl, kilisenin bozulmuş düzeni ve din görevlilerinin
#          baskısı; Katolik Kilisesi din, eğitim, bilim, siyaset; din görevlilerinin çıkarı → güven sarsıldı; aforoz, enterdi, endüljans; Hristiyanlığı
#          asıl kaynaklarına döndürmek; nedenler: Rönesans'la sorgulama, matbaa → kutsal kitaplar, kilise zengin halk yoksul.
#   s. 119: Martin Luther, din adamı, Almanya; kilise aforoz etmek istedi; 1517 Wittenberg Kilisesi'nin kapısına bildiri; halk desteği, Avrupa'ya
#          yayıldı, özellikle Fransa ve İngiltere; sonuçlar: baskı azaldı, düşünce ve inanç özgürlüğü; yeni mezhepler, mezhep savaşları; kilisenin
#          eğitimdeki etkisi azaldı, bilim ve sanat; Papa'nın siyasi gücü azaldı, kralların otoritesi güçlendi.
#   s. 120: Reform Osmanlı'yı doğrudan etkilemedi; farklı din ve mezheplerin barış içinde yaşaması; gayrimüslimler özgür; mezhep savaşları →
#          Avrupa'nın siyasi birliği zayıfladı → yeni Haçlı birliği bir süre engellendi → ilerleyiş kolaylaştı. Aydınlanma: Rönesans ve Reform bilim
#          ve düşünceyi geliştirdi; 17 ve 18. yüzyıllar; akıl, gözlem, deney; bilimsel yöntem; felsefe, fizik, astronomi, matematik; Newton, Kant,
#          Montesquieu; özgürlük, eşitlik, demokrasi → Fransız İhtilali; akılcı ve deneysel düşüncenin teknik araçlara uygulanması → Sanayi İnkılabı;
#          Osmanlı yeterince takip edemedi, askerî ve teknik ıslahatlar, kalıcı devlet politikası olmadı, başarı sağlanamadı.
# Bilerek alınmayanlar: "Hangisi daha belirleyici", "3-2-1" tablosu, soru hazırlama, neden–sonuç cümlesi, haber metni ve tablo etkinlikleri;
#   s. 121 Sanayi İnkılabı (u3k7).
# Kitap dışı basitleştirmeler:
#   Avrupa haritası çok kaba; ülkeler elips lekelerle kabaca gösterilir. Kişiler yüzsüz simge figür; haç, kilise sembolleri ve gerçek eserler
#   (tablolar, heykeller) çizilmez: sanat palet ve kaide üstünde soyut biçimle, bilim teleskop ve gezegen yörüngesiyle gösterilir.
#   Aforoz (çemberin dışına itilen kişi), enterdi (çarpı işaretli köy) ve endüljans (para ve belge) simgeleri yalnız gösterim.

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})

PA = gorunum(-11, 45, 59, 33.5, 0, 400, 24, 300)


def nota(y=294, x=392, anc="end"):
    return lbl("c-harita", x, y, ["Harita çok sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc=anc)


def kitap(x, y, s=1.0, renk="#c0563a"):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-12,-8 L0,-5 L12,-8 L12,8 L0,11 L-12,8 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"
            f"<path d='M0,-5 L0,11' stroke='#1b2340' stroke-width='1'/><path d='M-12,8 L0,11 L12,8 L12,10 L0,13 L-12,10 Z' fill='{renk}'/>"
            "<path d='M-9,-3 L-3,-1.5 M-9,1 L-3,2.5 M3,-1.5 L9,-3 M3,2.5 L9,1' stroke='#9aa4b8' stroke-width='1'/></g>")


def matbaa(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-16' width='28' height='4' fill='#6b4a2b'/><path d='M-12,-12 L-12,12 M12,-12 L12,12' stroke='#6b4a2b' stroke-width='3'/>"
            "<path d='M0,-12 L0,-4' stroke='#3d2b1f' stroke-width='2'/><rect x='-8' y='-4' width='16' height='5' fill='#9aa4b8' stroke='#1b2340' stroke-width='.8'/>"
            "<rect x='-10' y='3' width='20' height='3' fill='#f4f6fb' stroke='#1b2340' stroke-width='.6'/><rect x='-14' y='6' width='28' height='4' fill='#6b4a2b'/></g>")


def sutun(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-11' y='-16' width='22' height='4' fill='#e9dcb5' stroke='#1b2340' stroke-width='.8'/>"
            "<rect x='-7' y='-12' width='14' height='22' fill='#f4ecd4' stroke='#1b2340' stroke-width='.8'/><path d='M-3,-11 L-3,9 M1,-11 L1,9 M4.5,-11 L4.5,9' stroke='#c9b98a' stroke-width='1'/>"
            "<rect x='-11' y='10' width='22' height='4' fill='#e9dcb5' stroke='#1b2340' stroke-width='.8'/></g>")


def palet(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-13,2 C-15,-10 0,-15 10,-8 C16,-3 10,4 4,2 C0,1 1,8 -4,9 C-9,10 -12,7 -13,2 Z' fill='#e9cfa8' stroke='#1b2340' stroke-width='1'/>"
            "<circle cx='-7' cy='-4' r='2.2' fill='#e03131'/><circle cx='-1' cy='-8' r='2.2' fill='#ffd166'/><circle cx='6' cy='-5' r='2.2' fill='#2b8a3e'/><circle cx='-8' cy='3' r='2.2' fill='#1971c2'/></g>")


def heykel(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-10' y='6' width='20' height='8' fill='#c9d3f2' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-6,6 Q-8,-6 0,-7 Q8,-6 6,6 Z' fill='#eef1f7' stroke='#1b2340' stroke-width='.8'/><circle cy='-11' r='4.5' fill='#eef1f7' stroke='#1b2340' stroke-width='.8'/></g>")


def teleskop(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-12,4 L10,-8 L12,-4 L-10,8 Z' fill='#9aa4b8' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M0,2 L-6,14 M0,2 L6,14 M0,2 L0,14' stroke='#6b4a2b' stroke-width='1.6'/></g>")


def gunes(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><ellipse rx='16' ry='7' fill='none' stroke='#9fb0e0' stroke-width='1' stroke-dasharray='2 2'/>"
            "<circle r='4.5' fill='#ffd166' stroke='#c99a06'/><circle cx='15' cy='-2.5' r='2.4' fill='#4dabf7'/></g>")


def bina(x, y, s=1.0, id_=None, gizli=False, renk="#e9dcb5"):
    i = f" id='{id_}'" if id_ else ""
    c = " class='iz-gizli'" if gizli else ""
    return (f"<g{i}{c} transform='translate({x} {y}) scale({s})'><rect x='-16' y='-14' width='32' height='18' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-18,-14 L0,-24 L18,-14 Z' fill='#9c5b2e' stroke='#1b2340' stroke-width='1'/><rect x='8' y='-34' width='8' height='20' fill='" + renk + "' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M7,-34 L12,-40 L17,-34 Z' fill='#9c5b2e' stroke='#1b2340' stroke-width='1'/><path d='M-4,4 L-4,-6 Q0,-10 4,-6 L4,4' fill='#6b4a2b'/></g>")


def kandil(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><circle r='16' fill='#ffd166' fill-opacity='.25'/><circle r='10' fill='#ffd166' fill-opacity='.35'/>"
            "<path d='M-9,6 Q0,14 9,6 L6,2 L-6,2 Z' fill='#c99a06' stroke='#1b2340' stroke-width='1'/><path d='M0,2 Q-4,-4 0,-10 Q4,-4 0,2 Z' fill='#ff922b'/></g>")


def disli(x, y, s=1.0):
    dis = "".join(f"<rect x='-2.5' y='-13' width='5' height='6' fill='#9aa4b8' transform='rotate({a})'/>" for a in range(0, 360, 45))
    return (f"<g transform='translate({x} {y}) scale({s})'>{dis}<circle r='9' fill='#9aa4b8' stroke='#1b2340' stroke-width='1'/>"
            "<circle r='3.5' fill='#1b2340'/></g>")


def top(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-14,-2 L10,-8 L12,-3 L-12,4 Z' fill='#5c677d' stroke='#1b2340' stroke-width='1'/>"
            "<circle cx='-4' cy='6' r='6' fill='none' stroke='#6b4a2b' stroke-width='2.4'/></g>")


def kart(id_, x, y, w, h, renk="#ffd166", gizli=True, tik=False, ic=""):
    c = " class='iz-gizli'" if gizli else ""
    t = " data-tik='1'" if tik else ""
    return f"<g id='{id_}'{c}{t}><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='#1b2340' fill-opacity='.9' stroke='{renk}' stroke-width='1.5'/>{ic}</g>"


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700'>{s}</text>"


# ---------- Bölüm 1: Rönesans ve nedenleri ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Rönesans'>" + _ZEMIN
    + dunya(PA, "k61")
    + leke(PA, "r-ita", 12.6, 42.6, 2.6, 2.6, "#ffd166", op=".75", gizli=False)
    + leke(PA, "r-fra", 2.5, 46.6, 3.6, 2.6, "#ffd166", op=".55")
    + leke(PA, "r-alm", 10.5, 51, 3.2, 2.2, "#ffd166", op=".55")
    + leke(PA, "r-ing", -1.6, 52.6, 1.8, 2.2, "#ffd166", op=".55")
    + "<g id='yayil' class='iz-gizli'>" + ok(PA, "o1", [(11, 44.2), (6.5, 45.8), (3.5, 46.6)], renk="#fff", w=2.2, gizli=False)
    + ok(PA, "o2", [(12, 44.6), (11.3, 47.5), (10.6, 50)], renk="#fff", w=2.2, gizli=False)
    + ok(PA, "o3", [(3, 47.8), (1, 50), (-1, 52)], renk="#fff", w=2.2, gizli=False) + "</g>"
    + ok(PA, "bilgin", [(28.98, 41.01), (22, 40.2), (17, 40.8), (14, 41.8)], renk="#b8ffd6", w=2.6)
    + sehir(PA, "c-ist", 28.98, 41.01, "İstanbul", dy=-8, gizli=False, boy=10)
    + "</g>"
    + bant("RÖNESANS")
    + lbl("e-ita", 168, 214, ["İtalya"], boy=12, renk="#fff")
    + lbl("e-ulke", 120, 124, ["Fransa · Almanya · İngiltere"], boy=10.5, renk="#ffd166")
    + kutu("tanim", 200, 34, 192, ["14 ve 16. yüzyıllar arası", "düşünce · sanat · bilim · teknik", "büyük değişimler"], boy=10.5)
    + kutu("akil", 200, 34, 192, ["kilisenin baskısından sıyrılıp", "akla ve bilime önem"], renk="#b8ffd6", boy=10.5)
    + kart("matbaa", 8, 218, 92, 72, ic=matbaa(32, 246, 1.0) + kitap(70, 246, .9) + yazi(54, 282, "matbaa → kitap"))
    + kart("eser", 104, 218, 92, 72, ic=sutun(130, 246, .9) + kitap(166, 248, .8, "#2b8a3e") + yazi(150, 282, "eski eserler"))
    + lbl("e-bilgin", 296, 164, ["İstanbul’un fethi: Doğu Roma’dan", "kaçan bilim insanları eser getirdi"], boy=10, renk="#b8ffd6")
    + kart("burjuva", 200, 218, 192, 72, renk="#ffd166", ic=kese(226, 246) + gemi(262, 250, 1.0) + yazi(286, 240, "burjuvanın desteği", anc="start", boy=9.5)
           + yazi(286, 256, "seyahatler:", anc="start", boy=9.5) + yazi(286, 270, "kiliseye güven azaldı", anc="start", renk="#ff9f9f", boy=9.5))
    + nota(38, 8, "start")
    + "</svg>"
)

# ---------- Bölüm 2: Rönesans'ın sonuçları ----------
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Rönesansın sonuçları'>" + _ZEMIN
    + "<rect x='0' y='0' width='400' height='300' rx='22' fill='#24305a'/>"
    + bant("RÖNESANS’IN SONUÇLARI")
    + kutu("canli", 60, 36, 280, ["Sanat, kültür ve bilim", "yeniden canlandı"], renk="#ffd166", boy=11)
    + kart("sanat", 12, 92, 118, 92, renk="#ffd166", ic=palet(44, 128, 1.3) + heykel(96, 128, 1.2) + yazi(71, 164, "resim · heykel", "#ffd166")
           + yazi(71, 177, "da Vinci · Michelangelo", boy=8.5))
    + kart("bilim", 141, 92, 118, 92, renk="#9fd8ff", ic=teleskop(176, 128, 1.2) + gunes(222, 126, 1.0) + yazi(200, 164, "evren · doğa", "#9fd8ff")
           + yazi(200, 177, "Galileo · Kopernik", boy=8.5))
    + kart("deney", 270, 92, 118, 92, renk="#b8ffd6", ic="<circle cx='300' cy='128' r='11' fill='#f4f6fb' stroke='#1b2340'/><circle cx='300' cy='128' r='5' fill='#1971c2'/>"
           + "<path d='M346,112 L346,128 L338,144 L362,144 L354,128 L354,112 Z' fill='#b8ffd6' fill-opacity='.4' stroke='#f4f6fb' stroke-width='1.4'/>"
           + yazi(329, 164, "gözlem · deney", "#b8ffd6") + yazi(329, 177, "modern bilimin temeli", boy=8.5))
    + kart("hum", 12, 194, 118, 92, renk="#ffd166", ic=kisi(71, 248, "#e9a23b", 1.25) + "<circle cx='71' cy='230' r='26' fill='none' stroke='#ffd166' stroke-width='1.5' stroke-dasharray='3 3'/>"
           + yazi(71, 268, "hümanizm", "#ffd166") + yazi(71, 281, "insan merkezli düşünce", boy=8.5))
    + kart("kilise", 141, 194, 118, 92, renk="#ff9f9f", ic=bina(200, 238, .8, renk="#c9d3f2") + "<path d='M224,220 L224,246 M218,240 L224,248 L230,240' stroke='#ff6b6b' stroke-width='2.4' fill='none'/>"
           + yazi(200, 268, "kilisenin etkisi azaldı", "#ff9f9f", boy=9) + yazi(200, 281, "özgür düşünce güçlendi", boy=8.5))
    + kart("egitim", 270, 194, 118, 92, renk="#9fd8ff", ic=kitap(310, 232, 1.1) + kitap(346, 236, 1.0, "#1971c2")
           + yazi(329, 268, "bilgiye ulaşmak kolay", "#9fd8ff", boy=9) + yazi(329, 281, "eğitimde ilerleme", boy=8.5))
    + kutu("zemin", 60, 36, 280, ["Reform hareketlerine ve", "Aydınlanma Çağı’na zemin hazırladı"], renk="#b8ffd6", boy=11)
    + "</svg>"
)

# ---------- Bölüm 3: Reform ve nedenleri ----------
_aforoz = ("<circle cx='62' cy='238' r='22' fill='none' stroke='#9fb0e0' stroke-width='1.6' stroke-dasharray='3 3'/>"
           + kisi(55, 246, "#5c677d", .55) + kisi(68, 246, "#5c677d", .55) + kisi(62, 236, "#5c677d", .5) + kisi(96, 252, "#c0563a", .6)
           + "<path d='M84,240 L90,244' stroke='#ff6b6b' stroke-width='2'/>")
_enterdi = (koy(196, 252, "kk") + "<path d='M176,224 L216,258 M216,224 L176,258' stroke='#ff6b6b' stroke-width='3.4' stroke-linecap='round'/>")
_endul = ("<rect x='306' y='222' width='24' height='32' rx='2' fill='#f4ecd4' stroke='#1b2340'/><path d='M310,230 L326,230 M310,236 L326,236 M310,242 L322,242' stroke='#9aa4b8'/>"
          + "".join(f"<circle cx='{x}' cy='{y}' r='5' fill='#ffd166' stroke='#7e5a10'/>" for x, y in ((342, 250), (350, 244), (346, 236))))
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Reform hareketleri'>" + _ZEMIN
    + "<rect x='0' y='0' width='400' height='300' rx='22' fill='#24305a'/><rect x='0' y='196' width='400' height='104' fill='#2b3a6b'/>"
    + bina(200, 150, 2.0, id_="kilise")
    + "<g id='zengin' class='iz-gizli'>" + kese(250, 150) + kese(262, 156) + kese(240, 158) + "</g>"
    + kisi(160, 186, "#7d4fb0", 1.0, "kep", id_="gorevli", gizli=True)
    + "<g id='yoksul' class='iz-gizli'>" + kisi(60, 186, "#8a7f6a", .9) + kisi(84, 188, "#8a7f6a", .85) + kisi(330, 186, "#8a7f6a", .9) + kisi(354, 188, "#8a7f6a", .85) + "</g>"
    + kart("aforoz", 12, 206, 118, 84, renk="#ff9f9f", tik=True, ic=_aforoz)
    + kart("enterdi", 141, 206, 118, 84, renk="#ff9f9f", tik=True, ic=_enterdi)
    + kart("endul", 270, 206, 118, 84, renk="#ff9f9f", tik=True, ic=_endul)
    + bant("REFORM HAREKETLERİ")
    + kutu("tanim", 60, 34, 280, ["Reform: kilisenin bozulmuş düzenine karşı", "başlatılan dinî yenilik hareketleri"], renk="#ffd166", boy=10.5)
    + kutu("guc", 60, 34, 280, ["Katolik Kilisesi’nin gücü:", "din · eğitim · bilim · siyaset"], renk="#9fd8ff", boy=10.5)
    + lbl("e-aforoz", 71, 284, ["aforoz"], boy=10.5, renk="#ffd166")
    + lbl("e-enterdi", 200, 284, ["enterdi"], boy=10.5, renk="#ffd166")
    + lbl("e-endul", 329, 284, ["endüljans"], boy=10.5, renk="#ffd166")
    + kutu("neden", 60, 34, 280, ["Rönesans → sorgulama", "matbaa → kutsal kitaplar çoğaldı"], renk="#b8ffd6", boy=10.5)
    + lbl("e-yoksul", 200, 98, ["kilise zengin · halk yoksul"], boy=11, renk="#ff9f9f")
    + "</svg>"
)

# ---------- Bölüm 4: Luther ve Reform'un sonuçları ----------
_wit = PA(12.65, 51.87)
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Martin Luther'>" + _ZEMIN
    + dunya(PA, "k64")
    + leke(PA, "r-alm", 10.5, 51, 3.2, 2.2, "#b8ffd6", op=".6", gizli=False)
    + leke(PA, "r-fra", 2.5, 46.6, 3.6, 2.6, "#b8ffd6", op=".55")
    + leke(PA, "r-ing", -1.6, 52.6, 1.8, 2.2, "#b8ffd6", op=".55")
    + "<g id='yayil' class='iz-gizli'>" + ok(PA, "o1", [(10, 50), (6.5, 48.5), (3.8, 47.2)], renk="#fff", w=2.2, gizli=False)
    + ok(PA, "o2", [(9.5, 52.2), (5, 53.5), (0, 53)], renk="#fff", w=2.2, gizli=False)
    + ok(PA, "o3", [(13.5, 50), (20, 48), (25, 47)], renk="#fff", w=2.2, gizli=False) + "</g>"
    + sehir(PA, "e-wit", 12.65, 51.87, "Wittenberg", dx=6, dy=-8, yildiz=True, boy=10)
    + "</g>"
    + bant("MARTIN LUTHER VE REFORM")
    + lbl("e-alm", 150, 138, ["Almanya"], boy=12, renk="#fff")
    + "<g id='luther' class='iz-gizli'><rect x='8' y='190' width='100' height='100' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#ffd166'/>"
    + kisi(40, 262, "#3d2b1f", 1.2) + "<rect x='64' y='214' width='34' height='44' rx='3' fill='#9c5b2e' stroke='#1b2340'/>"
    + "<rect id='bildiri' class='iz-gizli' x='71' y='222' width='20' height='26' fill='#f4f6fb' stroke='#1b2340'/>"
    + "<text x='58' y='280' text-anchor='middle' fill='#fff' font-size='10' font-weight='700'>Martin Luther</text></g>"
    + lbl("e-1517", 58, 184, ["1517 · bildiri"], boy=10.5, renk="#ffd166")
    + lbl("e-aforoz", 300, 52, ["Kilise Luther’i aforoz etmek istedi."], boy=10, renk="#ff9f9f")
    + lbl("e-fra", 120, 196, ["Fransa"], boy=11, renk="#fff")
    + lbl("e-ing", 56, 124, ["İngiltere"], boy=11, renk="#fff")
    + kutu("s1", 196, 196, 196, ["Sonuçlar", "kilisenin baskısı azaldı", "düşünce ve inanç özgürlüğü"], renk="#b8ffd6", boy=10.5)
    + kutu("s2", 196, 196, 196, ["Sonuçlar", "yeni mezhepler", "mezhep savaşları"], renk="#ff9f9f", boy=10.5)
    + kutu("s3", 196, 196, 196, ["Sonuçlar", "Papa’nın siyasi gücü azaldı", "kralların otoritesi güçlendi"], renk="#ffd166", boy=10.5)
    + nota(38, 8, "start")
    + "</svg>"
)

# ---------- Bölüm 5: Aydınlanma Çağı ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Aydınlanma Çağı'>" + _ZEMIN
    + "<rect x='0' y='0' width='400' height='300' rx='22' fill='#24305a'/>"
    + "<g id='isik' class='iz-gizli'><circle cx='200' cy='118' r='70' fill='#ffd166' fill-opacity='.10'/><circle cx='200' cy='118' r='44' fill='#ffd166' fill-opacity='.14'/></g>"
    + kandil(200, 118, 2.0)
    + bant("AYDINLANMA ÇAĞI")
    + lbl("e-onceki", 200, 48, ["Rönesans + Reform → bilim ve düşünce gelişti"], boy=10.5, renk="#fff")
    + lbl("e-yuzyil", 200, 186, ["17 ve 18. yüzyıllar"], boy=12, renk="#ffd166")
    + "<g id='yol3' class='iz-gizli'>"
    + "".join(f"<g transform='translate({x} 74)'><circle r='15' fill='#1b2340' stroke='#ffd166' stroke-width='1.5'/>{ic}</g>"
              + yazi(x, 102, ad, "#ffd166", 10.5) for x, ad, ic in (
                  (70, "akıl", "<path d='M-7,3 Q-9,-8 0,-8 Q9,-8 7,3 Q3,6 0,9 Q-3,6 -7,3 Z' fill='#f4a6c0'/>"),
                  (110, "gözlem", "<circle r='6' fill='#f4f6fb'/><circle r='3' fill='#1971c2'/>"),
                  (290, "deney", "<path d='M-3,-8 L-3,-1 L-8,7 L8,7 L3,-1 L3,-8 Z' fill='#b8ffd6' fill-opacity='.5' stroke='#f4f6fb'/>"),
                  (330, "yöntem", "<path d='M-6,-6 L6,-6 M-6,0 L6,0 M-6,6 L3,6' stroke='#f4f6fb' stroke-width='2'/>")))
    + "</g>"
    + lbl("e-alan", 200, 206, ["felsefe · fizik · astronomi · matematik"], boy=10.5, renk="#9fd8ff")
    + "<g id='kisiler' class='iz-gizli'>" + "".join(kisi(x, 160, r, .8, "sapka") + yazi(x, 172, ad, boy=9) for x, ad, r in
                                                     ((52, "Newton", "#1971c2"), (100, "Kant", "#2b8a3e"), (348, "Montesquieu", "#7d4fb0"))) + "</g>"
    + kutu("kavram", 12, 218, 186, ["özgürlük · eşitlik · demokrasi", "→ Fransız İhtilali’ne zemin"], renk="#ffd166", boy=10.5)
    + "<g id='sanayi' class='iz-gizli'><rect x='206' y='218' width='186' height='72' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#b8ffd6'/>"
    + disli(232, 252, 1.1) + disli(254, 266, .7)
    + yazi(328, 240, "akıl ve deney", "#fff", 10) + yazi(328, 254, "teknik araçlara uygulandı", "#fff", 9.5) + yazi(328, 270, "→ Sanayi İnkılabı", "#b8ffd6", 10.5) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 6: Osmanlı'ya etkileri ----------
S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlıya etkileri'>" + _ZEMIN
    + "<rect x='0' y='0' width='400' height='300' rx='22' fill='#24305a'/>"
    + bant("AVRUPA’DAKİ DEĞİŞİMLER VE OSMANLI")
    + kart("k-ron", 8, 34, 124, 256, renk="#ffd166", gizli=False, ic=yazi(70, 52, "Rönesans", "#ffd166", 12))
    + kart("k-ref", 138, 34, 124, 256, renk="#9fd8ff", gizli=False, ic=yazi(200, 52, "Reform", "#9fd8ff", 12))
    + kart("k-ayd", 268, 34, 124, 256, renk="#b8ffd6", gizli=False, ic=yazi(330, 52, "Aydınlanma", "#b8ffd6", 12))
    + "<g id='takip' class='iz-gizli'>" + yazi(70, 72, "Osmanlı yakından", boy=9.5) + yazi(70, 85, "takip etti", boy=9.5) + "</g>"
    + "<g id='islahat' class='iz-gizli'><rect x='16' y='94' width='108' height='34' rx='7' fill='#ffd166' fill-opacity='.2' stroke='#ffd166'/>"
    + yazi(70, 108, "17. yüzyıldan itibaren", "#fff", 9) + yazi(70, 122, "ıslahat düşüncesi", "#ffd166", 10) + "</g>"
    + "<g id='alanlar' class='iz-gizli'>" + gunes(40, 150, .9) + teleskop(96, 150, .9) + yazi(70, 176, "harita · astronomi", boy=9) + yazi(70, 188, "matematik · tıp", boy=9)
    + top(70, 214, 1.1) + yazi(70, 240, "topçuluk · mühendislik", boy=9) + palet(70, 262, .8) + yazi(70, 284, "minyatür · süsleme", boy=8.5) + "</g>"
    + "<g id='baris' class='iz-gizli'>" + yazi(200, 72, "doğrudan etkilemedi", "#fff", 9.5)
    + "".join(kisi(x, 128, r, .75) for x, r in ((168, "#c0563a"), (188, "#2b8a3e"), (208, "#1971c2"), (228, "#7d4fb0")))
    + yazi(200, 142, "farklı din ve mezhepler", boy=9) + yazi(200, 154, "barış içinde", boy=9) + "</g>"
    + "<g id='hacli' class='iz-gizli'><rect x='146' y='166' width='108' height='70' rx='7' fill='#9fd8ff' fill-opacity='.15' stroke='#9fd8ff'/>"
    + yazi(200, 182, "mezhep savaşları →", "#fff", 9) + yazi(200, 196, "yeni Haçlı birliği", "#9fd8ff", 9.5) + yazi(200, 210, "bir süre engellendi", "#9fd8ff", 9.5) + "</g>"
    + "<g id='ilerle' class='iz-gizli'>" + yazi(200, 256, "Osmanlı’nın Avrupa’daki", boy=9) + yazi(200, 268, "ilerleyişi kolaylaştı", "#b8ffd6", 9.5) + "</g>"
    + "<g id='geri' class='iz-gizli'>" + yazi(330, 72, "Avrupa’da bilim ve", boy=9) + yazi(330, 84, "teknoloji hızla gelişti", boy=9)
    + "<rect x='286' y='118' width='14' height='30' fill='#5c677d'/><rect x='360' y='98' width='14' height='50' fill='#b8ffd6'/>"
    + yazi(293, 160, "Osmanlı", boy=8.5) + yazi(367, 160, "Avrupa", boy=8.5) + yazi(330, 178, "yeterince takip edemedi", "#ff9f9f", 9) + "</g>"
    + "<g id='kalici' class='iz-gizli'><rect x='276' y='194' width='108' height='60' rx='7' fill='#ff9f9f' fill-opacity='.15' stroke='#ff9f9f'/>"
    + yazi(330, 210, "askerî, teknik ıslahat", boy=9) + yazi(330, 224, "kalıcı politika olmadı", "#ff9f9f", 9) + yazi(330, 238, "→ başarı sağlanamadı", "#ff9f9f", 9) + "</g>"
    + "</svg>"
)

IZLE = {
    "baslik": "Rönesans, Reform ve Aydınlanma",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Matbaa kitapları {çoğalttı|azalttı}; bilgiye ulaşmak kolaylaştı."},
            {"i": 5, "c": "Osmanlı askerî ve teknik {ıslahatlar|keşifler} yaptı ama bunlar kalıcı olamadı."}],
    "bolumler": [
        {
            "baslik": "Rönesans",
            "sahne": S1,
            "adimlar": [
                {"s": "Rönesans, on dördüncü ve on altıncı yüzyıllar arasında Avrupa'da yaşanan bir dönemdir. Bu dönemde düşünce, sanat, bilim ve teknikte büyük değişimler oldu.",
                 "ac": ["tanim"], "vurgu": ["tanim"], "isaret": "tanim"},
                {"s": "Rönesans İtalya'da başladı ve kısa sürede Fransa, Almanya, İngiltere gibi ülkelere yayıldı. Ülkeleri kabaca gösteriyoruz.",
                 "kapa": ["tanim"], "ac": ["e-ita", "yayil", "r-fra", "r-alm", "r-ing", "e-ulke"], "vurgu": ["r-ita"], "isaret": "e-ita"},
                {"s": "İnsanlar kilisenin baskısıyla oluşan düşüncelerden sıyrıldı, akla ve bilime önem vermeye başladı.",
                 "ac": ["akil"], "vurgu": ["akil"], "isaret": "akil"},
                {"s": "Rönesans'ın ortaya çıkmasında birçok etken vardı. Müslümanlardan öğrenilen matbaa sayesinde kitaplar çoğaldı, halkın okuma imkânı arttı.",
                 "kapa": ["akil", "e-ulke"], "ac": ["matbaa"], "vurgu": ["matbaa"], "isaret": "matbaa"},
                {"s": "Eski Roma ve Yunan medeniyetleri ile İslam dünyasına ait bilimsel eserler yeniden incelendi.",
                 "ac": ["eser"], "vurgu": ["eser"], "isaret": "eser"},
                {"s": "İstanbul'un fethiyle Doğu Roma'dan kaçan bilim insanları, getirdikleri eserlerle Avrupa'da bilimin gelişmesine katkıda bulundu.",
                 "ac": ["bilgin", "e-bilgin"], "vurgu": ["e-bilgin"], "isaret": "bilgin"},
                {"s": "Zenginleşen burjuva sınıfı sanata ve bilime destek verdi. Büyük seyahatler, kilisenin bazı düşüncelerinin yanlış olduğunu gösterdi.",
                 "kapa": ["e-bilgin"], "ac": ["burjuva"], "vurgu": ["burjuva"], "isaret": "burjuva"},
                {"s": "Akılda kalsın: Rönesans İtalya'da başladı; insanlar akla ve bilime yöneldi.",
                 "kapa": ["bilgin"], "vurgu": ["r-ita"], "isaret": "e-ita"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 3, "soru": "Rönesans İtalya'dan nereye yayıldı? Birine dokun.", "hedef": "r-fra", "dokun": ["r-fra", "r-ita"], "es": {"r-alm": "r-fra", "r-ing": "r-fra"}, "gizle": ["yayil", "o1", "o2", "o3"]},
            "sor": {"soru": "İstanbul'un fethi Rönesans'a nasıl katkı sağladı?",
                    "secenekler": ["Avrupalılara yeni ticaret yolları açıldı", "Doğu Roma'dan kaçan bilim insanları eserler getirdi"], "dogru": 1,
                    "ipucu": "İstanbul'un fethinden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Rönesans'ın sonuçları",
            "sahne": S2,
            "adimlar": [
                {"s": "Rönesans, Avrupa'da sanatın, kültürün ve bilimin yeniden canlandığı önemli bir dönemdir.",
                 "ac": ["canli"], "vurgu": ["canli"], "isaret": "canli"},
                {"s": "Leonardo da Vinci ve Michelangelo gibi ünlü sanatçılar resim ve heykel alanında önemli eserler ortaya koydu.",
                 "ac": ["sanat"], "vurgu": ["sanat"], "isaret": "sanat"},
                {"s": "Galileo ve Kopernik gibi bilim insanları evren ve doğayı anlamaya yönelik çalışmalar yaptı.",
                 "ac": ["bilim"], "vurgu": ["bilim"], "isaret": "bilim"},
                {"s": "İnsan aklı, gözlem ve deney öne çıktı; modern bilimlerin temelleri atıldı.",
                 "ac": ["deney"], "vurgu": ["deney"], "isaret": "deney"},
                {"s": "Hümanizm, yani insan merkezli düşünce yayıldı ve bireyin değeri vurgulandı.",
                 "ac": ["hum"], "vurgu": ["hum"], "isaret": "hum"},
                {"s": "Kilisenin toplum üzerindeki etkisi azaldı, özgür düşünce ortamı güçlendi.",
                 "ac": ["kilise"], "vurgu": ["kilise"], "isaret": "kilise"},
                {"s": "Matbaanın yaygınlaşmasıyla bilgiye ulaşmak kolaylaştı, eğitimde ilerleme sağlandı.",
                 "ac": ["egitim"], "vurgu": ["egitim"], "isaret": "egitim"},
                {"s": "Rönesans, Reform hareketleri ve Aydınlanma Çağı gibi gelişmelere zemin hazırladı.",
                 "kapa": ["canli"], "ac": ["zemin"], "vurgu": ["zemin"], "isaret": "zemin"},
                {"s": "Akılda kalsın: Rönesans, Avrupa'yı modern çağa taşıyan büyük bir dönüşümdü.",
                 "kapa": ["sanat", "zemin"], "vurgu": ["hum", "deney"], "isaret": "hum"},
            ],
            "ozet": [3, 4, 7],
            "ara": {"sonra": 4, "soru": "Ünlü sanatçılar hangi kartta? Dokun.", "hedef": "sanat", "dokun": ["sanat", "bilim", "deney", "hum"]},
            "sor": {"soru": "Rönesans hangi gelişmelere zemin hazırladı?",
                    "secenekler": ["İstanbul'un fethine ve coğrafi keşiflere", "Reform hareketlerine ve Aydınlanma Çağı'na"], "dogru": 1,
                    "ipucu": "Rönesans'ın sonuçlarını sayarken söylenen son cümleyi hatırla."},
        },
        {
            "baslik": "Reform hareketleri",
            "sahne": S3,
            "adimlar": [
                {"s": "Reform hareketleri, on altıncı yüzyılda Avrupa'da kilisenin bozulmuş düzenine karşı başlatılan dinî yenilik hareketleridir.",
                 "ac": ["tanim"], "vurgu": ["kilise"], "isaret": "tanim"},
                {"s": "Katolik Kilisesi yüzyıllar boyunca yalnız dinde değil eğitim, bilim ve siyasette de büyük güç sahibiydi.",
                 "kapa": ["tanim"], "ac": ["guc"], "vurgu": ["guc"], "isaret": "guc"},
                {"s": "Zamanla din görevlilerinin kendi çıkarları için hareket etmesi kiliseye olan güveni sarstı.",
                 "kapa": ["guc"], "ac": ["gorevli", "zengin"], "vurgu": ["gorevli"], "isaret": "gorevli"},
                {"s": "Kilisenin yanlış uygulamalarından biri aforozdu: kişinin dinden çıkarılması.",
                 "ac": ["aforoz", "e-aforoz"], "vurgu": ["aforoz"], "isaret": "aforoz"},
                {"s": "Enterdi, bir bölge halkının dinî haklardan mahrum bırakılmasıydı.",
                 "ac": ["enterdi", "e-enterdi"], "vurgu": ["enterdi"], "isaret": "enterdi"},
                {"s": "Endüljans ise günahların bağışlanması için para karşılığında verilen belgeydi. Bu uygulamalar insanların tepkisine neden oldu.",
                 "ac": ["endul", "e-endul"], "vurgu": ["endul"], "isaret": "endul"},
                {"s": "Rönesans ile kilisenin öğretileri sorgulandı. Matbaa kutsal kitapları çoğalttı, halk yanlış uygulamaları fark etti.",
                 "ac": ["neden"], "vurgu": ["neden"], "isaret": "neden"},
                {"s": "Kilise zenginleşirken halkın yoksulluk içinde yaşaması da tepkiye yol açtı.",
                 "kapa": ["neden"], "ac": ["yoksul", "e-yoksul"], "vurgu": ["zengin"], "isaret": "e-yoksul"},
                {"s": "Akılda kalsın: Reform, kilisenin yanlış uygulamalarına karşı başlayan dinî yenilik hareketidir.",
                 "kapa": ["e-yoksul"], "vurgu": ["kilise"], "isaret": "kilise"},
            ],
            "ozet": [0, 5, 6],
            "ara": {"sonra": 5, "soru": "Kişinin dinden çıkarılmasını gösteren hangisi? Dokun.", "hedef": "aforoz", "dokun": ["aforoz", "enterdi", "endul"]},
            "sor": {"soru": "Bir bölge halkının dinî haklardan mahrum bırakılmasını gösteren resme dokun.",
                    "hedef": "enterdi", "ad": "Enterdi",
                    "ipucu": "Bu uygulama tek bir kişiyi değil, bir yerde yaşayan herkesi etkiliyordu. Hatırla."},
        },
        {
            "baslik": "Martin Luther",
            "sahne": S4,
            "adimlar": [
                {"s": "Reform hareketleri ilk olarak Martin Luther adlı bir din adamının öncülüğünde Almanya'da başladı.",
                 "ac": ["luther", "e-alm"], "vurgu": ["r-alm"], "isaret": "luther"},
                {"s": "Luther, kilisenin yanlış uygulamalarına karşı düşüncelerini halka duyurdu. Kilise onu aforoz etmek istedi.",
                 "ac": ["e-aforoz"], "isaret": "e-aforoz"},
                {"s": "Luther 1517'de kiliseyi eleştiren bir bildiriyi Wittenberg Kilisesi'nin kapısına astı.",
                 "kapa": ["e-aforoz"], "ac": ["bildiri", "e-1517", "e-wit"], "vurgu": ["bildiri", "e-wit"], "isaret": "e-wit"},
                {"s": "Bildirideki fikirler halktan büyük destek gördü ve kısa sürede Avrupa'ya yayıldı.",
                 "ac": ["yayil"], "isaret": "yayil"},
                {"s": "Luther'in düşünceleri özellikle Fransa ve İngiltere'de etkili oldu. Ülkeleri kabaca gösteriyoruz.",
                 "ac": ["r-fra", "r-ing", "e-fra", "e-ing"], "vurgu": ["r-fra", "r-ing"], "isaret": "e-fra"},
                {"s": "Sonuçta Katolik Kilisesi'nin baskısı azaldı, düşünce ve inanç özgürlüğü güçlendi.",
                 "kapa": ["e-fra", "e-ing"], "ac": ["s1"], "vurgu": ["s1"], "isaret": "s1"},
                {"s": "Avrupa'da yeni mezhepler ortaya çıktı ve mezhep savaşları yaşandı.",
                 "kapa": ["s1"], "ac": ["s2"], "vurgu": ["s2"], "isaret": "s2"},
                {"s": "Kilisenin eğitim üzerindeki etkisi azaldı. Papa'nın siyasi gücü azaldı, kralların otoritesi güçlendi.",
                 "kapa": ["s2"], "ac": ["s3"], "vurgu": ["s3"], "isaret": "s3"},
                {"s": "Akılda kalsın: Reform, Luther'in 1517'deki bildirisiyle Almanya'da başladı.",
                 "kapa": ["s3", "r-fra", "r-ing", "yayil"], "vurgu": ["e-wit", "bildiri"], "isaret": "e-wit"},
            ],
            "ozet": [2, 4, 6],
            "ara": {"sonra": 4, "soru": "Martin Luther hangi ülkedeydi? Dokun.", "hedef": "r-alm", "dokun": ["r-alm", "r-fra", "r-ing"], "gizle": ["yayil", "o1", "o2", "o3"]},
            "sor": {"soru": "Luther'in düşünceleri özellikle hangi ülkelerde etkili oldu?",
                    "secenekler": ["İspanya ve Portekiz'de", "Fransa ve İngiltere'de"], "dogru": 1,
                    "ipucu": "Luther'in düşüncelerinin etkili olduğu ülkeler haritada renklenmişti. Hatırla."},
        },
        {
            "baslik": "Aydınlanma Çağı",
            "sahne": S5,
            "adimlar": [
                {"s": "Rönesans ve Reform hareketleri bilim ve düşüncenin gelişmesini sağladı. Sonunda akla ve bilime dayalı yeni bir düşünce anlayışı ortaya çıktı.",
                 "ac": ["e-onceki", "isik"], "isaret": "e-onceki"},
                {"s": "On yedinci ve on sekizinci yüzyıllarda Avrupa'da yaşanan bu döneme Aydınlanma Çağı denir.",
                 "ac": ["e-yuzyil"], "vurgu": ["e-yuzyil"], "isaret": "e-yuzyil"},
                {"s": "Bu dönemde doğru bilgiye akıl, gözlem ve deney yoluyla ulaşılabileceği savunuldu. Bilimsel yöntem önem kazandı.",
                 "kapa": ["e-onceki"], "ac": ["yol3"], "vurgu": ["yol3"], "isaret": "yol3"},
                {"s": "Felsefe, fizik, astronomi ve matematik gibi alanlarda önemli ilerlemeler yaşandı.",
                 "ac": ["e-alan"], "isaret": "e-alan"},
                {"s": "Isaac Newton, Immanuel Kant ve Montesquieu gibi bilim ve düşünce insanları döneme yön verdi.",
                 "ac": ["kisiler"], "vurgu": ["kisiler"], "isaret": "kisiler"},
                {"s": "Özgürlük, eşitlik ve demokrasi gibi kavramlar önem kazandı ve Fransız İhtilali'ne zemin hazırladı.",
                 "ac": ["kavram"], "vurgu": ["kavram"], "isaret": "kavram"},
                {"s": "Akılcı ve deneysel düşüncenin teknik araçlara uygulanması, Sanayi İnkılabı'nın en önemli temellerinden birini oluşturdu.",
                 "ac": ["sanayi"], "vurgu": ["sanayi"], "isaret": "sanayi"},
                {"s": "Akılda kalsın: Aydınlanma Çağı'nda akıl, gözlem ve deney öne çıktı.",
                 "kapa": ["sanayi", "e-alan"], "vurgu": ["yol3"], "isaret": "yol3"},
            ],
            "ozet": [1, 2, 5],
            "ara": {"sonra": 4, "soru": "Döneme yön veren düşünürler hangileri? Dokun.", "hedef": "kisiler", "dokun": ["kisiler", "yol3"]},
            "sor": {"soru": "Akılcı ve deneysel düşüncenin teknik araçlara uygulanması hangi gelişmenin temellerinden biri oldu?",
                    "secenekler": ["Sanayi İnkılabı'nın", "Reform hareketlerinin"], "dogru": 0,
                    "ipucu": "Aydınlanma'nın sonuçlarını sayan cümleleri hatırla."},
        },
        {
            "baslik": "Osmanlı'ya etkileri",
            "sahne": S6,
            "adimlar": [
                {"s": "Osmanlı Devleti, Rönesans ile başlayan bilimsel ve teknik gelişmeleri yakından takip etti.",
                 "ac": ["takip"], "vurgu": ["k-ron"], "isaret": "takip"},
                {"s": "On yedinci yüzyıldan itibaren Osmanlı'da yenilik, yani ıslahat düşüncesi önem kazandı.",
                 "ac": ["islahat"], "vurgu": ["islahat"], "isaret": "islahat"},
                {"s": "Haritacılık, astronomi, matematik ve tıp alanındaki gelişmeler izlendi. Topçuluk ve mühendislikte yenilik ihtiyacı doğdu.",
                 "ac": ["alanlar"], "vurgu": ["alanlar"], "isaret": "alanlar"},
                {"s": "Reform hareketleri ise Osmanlı'yı doğrudan etkilemedi. Osmanlı, farklı din ve mezheplerden insanların barış içinde yaşamasına önem veriyordu.",
                 "ac": ["baris"], "vurgu": ["k-ref"], "isaret": "baris"},
                {"s": "Avrupa'daki mezhep savaşları, Osmanlı'ya karşı yeni bir Haçlı birliğinin kurulmasını bir süre engelledi.",
                 "ac": ["hacli"], "vurgu": ["hacli"], "isaret": "hacli"},
                {"s": "Bu durum Osmanlı'nın Avrupa'daki ilerleyişini kolaylaştırdı.",
                 "ac": ["ilerle"], "isaret": "ilerle"},
                {"s": "Aydınlanma ile Avrupa'da bilim ve teknoloji hızla gelişti. Osmanlı bu gelişmeleri yeterince takip edemedi.",
                 "ac": ["geri"], "vurgu": ["k-ayd"], "isaret": "geri"},
                {"s": "Askerî ve teknik ıslahatlar yapıldı ama kalıcı bir devlet politikası olmadığı için istenen başarı sağlanamadı.",
                 "ac": ["kalici"], "vurgu": ["kalici"], "isaret": "kalici"},
                {"s": "Akılda kalsın: Avrupa'daki değişimler Osmanlı'da ıslahat düşüncesini doğurdu.",
                 "kapa": ["hacli", "ilerle"], "vurgu": ["islahat"], "isaret": "islahat"},
            ],
            "ozet": [1, 3, 6],
            "ara": {"sonra": 4, "soru": "Osmanlı'yı doğrudan etkilemeyen hangisiydi? Dokun.", "hedef": "k-ref", "dokun": ["k-ron", "k-ref", "k-ayd"], "gizle": ["baris", "hacli", "takip"]},
            "sor": {"soru": "Avrupa'daki mezhep savaşları Osmanlı Devleti'ni nasıl etkiledi?",
                    "secenekler": ["Yeni bir Haçlı birliğinin kurulmasını bir süre engelledi", "Osmanlı topraklarında da mezhep savaşları başlattı"], "dogru": 0,
                    "ipucu": "Mezhep savaşlarından söz eden cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Rönesans": {"bolum": 0, "kadar": 3, "vurgu": ["r-ita", "akil"], "klip": [0, 3]},
        "Rönesans'ın Nedenleri": {"bolum": 0, "kadar": 7, "vurgu": ["matbaa", "eser", "burjuva"], "klip": [3, 7]},
        "Rönesans'ın Sonuçları": {"bolum": 1, "kadar": 7, "vurgu": ["hum", "deney"], "klip": [1, 8]},
        "Reform": {"bolum": 2, "kadar": 6, "vurgu": ["endul", "aforoz", "enterdi"], "klip": [0, 7]},
        "Martin Luther": {"bolum": 3, "kadar": 3, "vurgu": ["bildiri", "e-wit"], "klip": [0, 5]},
        "Aydınlanma Çağı": {"bolum": 4, "kadar": 6, "vurgu": ["yol3", "kavram"], "klip": [0, 7]},
        "Osmanlı'ya Etkileri": {"bolum": 5, "kadar": 8, "vurgu": ["islahat", "baris"], "klip": [0, 8]},
    },
}
