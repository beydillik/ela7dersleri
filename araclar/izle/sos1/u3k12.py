# Sosyal u3k12 — Sanat, Günlük Hayat, Vakıflar ve Ahilik · İzle verisi (kitap s. 145–151; konu s. 145–152)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 145: sanat dinî değerler, gelenekler ve estetik anlayış çerçevesinde; fethedilen yerlerin kültürleri + kendi gelenekleri → Doğu ve Batı
#          etkilerini taşıyan özgün kimlik; en önemli alan mimari; camiler, köprüler, kervansaraylar, çeşmeler; Mimar Sinan, Süleymaniye ve Selimiye;
#          teknik, estetik ve mühendislik katkısı.
#   s. 146: süsleme sanatları: çini, tezhip, minyatür, hat; hat güzel yazı, Kur'an-ı Kerim ve resmî belgelerin yazımında; minyatürde tarihî olaylar
#          ve saray hayatı; halıcılık, ebru, ahşap oyma, bakırcılık günlük hayatta; Mehter Takımı ordunun resmî müzik topluluğu, Türk müziğinin
#          gelişmesinde önemli rol. Kaynak D: Mozart Osmanlı dönemi Türk müziğinden etkilendi; Türk Marşı.
#   s. 147: günlük hayat dinî inançlar, gelenekler ve yaşanılan yere göre; şehir, köy, oba; yardımlaşma, saygı, komşuluk; şehirde cami, çarşı, mahalle;
#          farklı inançlar huzur içinde; meddah, Karagöz, orta oyunu; Ramazan, bayramlar, düğünler, şenlikler; çocukların yetiştirilmesinden anne ve baba
#          birlikte sorumlu; misafir güler yüzle; yer sofrası, önce büyükler; yemekten önce ve sonra eller yıkanır; israf yok; çorba, pilav, et ve sebze
#          yemekleri, şerbet; sabah erken; bedesten; Ahilik ve lonca kuralları; köylerde tarım ve hayvancılık; konargöçerler yaylak ve kışlak arasında
#          hayvancılık, zamanla yerleşik hayat.
#   s. 148: vakıf: mal veya mülkü toplum yararına süresiz bağışlamak; satılamaz, devredilemez, miras bırakılamaz; İslam'ın yardımlaşma ve dayanışma
#          ilkeleri; yoksullar, eğitim, sağlık, sosyal hizmet; Selçuklu temeli, Osmanlı altın çağ; cami, medrese, darüşşifa, imarethane, han, köprü,
#          kervansaray; giderler dükkân, tarla, bahçe gelirlerinden; devlet hazinesine yük olmadan süreklilik; yüzyıllarca ayakta. Fakirler, hastalar,
#          öğrenciler, yolcular; hayvanların beslenmesi ve çevrenin korunması için bile vakıflar.
#   s. 149: ilginç vakıflar (leylekleri koruyan, göl temizleyen, kitapları tamir eden…); din, dil, ırk, cinsiyet ayrımı yok → birlik, beraberlik,
#          sosyal adalet; "Vakıf Medeniyeti". Kaynak F: Ahilik XIII.–XIX. yüzyıllar, meslek ve ahlak; güzel ahlak, doğruluk, kardeşlik, yardımseverlik;
#          kurucu Ahi Evran; meslek, ahlaki ve dinî eğitim bir arada; kalite ve helal kazanç; Bacıyan-ı Rum ile kadınlar da meslek sahibi.
#   s. 150: ahiler kazançlarını fakir ve kimsesizlerle paylaştı, sosyal güvenlik kurumu gibi; kurallar: eli açık, merhametli, sofrası açık, kapısı açık,
#          gözü kapalı, dili kapalı. Ahi teşkilatı başta yalnız Müslüman esnaf; Hristiyan ve Yahudilerin ticarete katılması, ticaretin gelişmesi, şehirlerin
#          büyümesi, nüfus artışı → yetersiz, yerini lonca teşkilatına bıraktı; loncalar aynı meslek grubundaki esnaf ve sanatkârlar, devlet denetiminde;
#          demirciler, bakırcılar, ayakkabıcılar; görevler: dayanışma, üretimi düzenleme, kalite denetimi, fiyat kontrolü.
#   s. 151: İslam'ın yardımlaşma, dayanışma, adalet, merhamet değerleri; medreseler, camiler, darüşşifalar, külliyeler, vakıflar. Kaynak G: Üsküdar'da
#          Sadaka Taşı: yatsıya giderken para bırakılır; ihtiyacı olanlar camiden en son çıkar, bir miktar alır; kimse hepsini almazdı, ertesi günün
#          ekmek parası yeterdi.
# Bilerek alınmayanlar: s. 146 hat etkinliği ve Fetih Marşı karekodu, s. 147 artırılmış gerçeklik içeriği, s. 148 senaryo etkinliği, Kaynak E'nin
#   sözü (vakıf beşik…), s. 149 Vakıflar Genel Müdürlüğü Bilgi Kutusu, s. 150 karekod videosu ve sorular, s. 151 tarih bilinci paragrafı ve sorular,
#   s. 152 hikâye etkinliği.
# Kitap dışı basitleştirmeler:
#   Bütün kişiler yüzsüz simge figür. Hat çizimi gerçek bir yazı değildir (yalnız kıvrımlı çizgiler); çini, tezhip, minyatür örnekleri temsilîdir.
#   Mehter figürlerinin çalgıları ve Sadaka Taşı'nın şekli yalnız resimde. Anlatımda "XIII.–XIX. yüzyıl" sözle.

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
            f"paint-order='stroke' stroke-linejoin='round'>{s}</text>")


def kart(id_, x, y, w, h, renk, ic, satirlar, gizli=True):
    c = " class='iz-gizli'" if gizli else ""
    t = "".join(yazi(x + w / 2, y + h - 8 - 11 * (len(satirlar) - 1 - i), s_, renk if i == 0 else "#fff", 9) for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}'{c}><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='9' fill='#1b2340' fill-opacity='.9' stroke='{renk}'/>{ic}{t}</g>"


def cami(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'>"
            + "".join(f"<rect x='{a - 2.5}' y='-80' width='5' height='80' fill='#f4ecd4' stroke='#1b2340' stroke-width='.8'/>"
                      f"<path d='M{a - 3},-80 L{a},-92 L{a + 3},-80 Z' fill='#7fb3c2' stroke='#1b2340' stroke-width='.8'/>" for a in (-38, 38))
            + "<rect x='-30' y='-34' width='60' height='34' fill='#f4ecd4' stroke='#1b2340'/><path d='M-20,-34 Q-20,-60 0,-62 Q20,-60 20,-34 Z' fill='#7fb3c2' stroke='#1b2340'/>"
            + "<path d='M-30,-34 Q-30,-44 -22,-44 Q-14,-44 -14,-34 Z M14,-34 Q14,-44 22,-44 Q30,-44 30,-34 Z' fill='#9aa4b8' stroke='#1b2340'/></g>")


def kopru(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-40' y='-4' width='80' height='10' fill='#2b5d8e'/>"
            "<path d='M-40,-4 L-40,-18 L40,-18 L40,-4 L28,-4 Q14,-22 0,-4 Q-14,-22 -28,-4 Z' fill='#d8c99c' stroke='#1b2340'/></g>")


def kervansaray(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-34' y='-30' width='68' height='30' fill='#d8c99c' stroke='#1b2340'/>"
            "<path d='M-10,0 L-10,-18 Q0,-28 10,-18 L10,0 Z' fill='#6b4a2b'/><rect x='-34' y='-34' width='68' height='4' fill='#b8a77a'/></g>")


def cesme(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-30' width='28' height='30' fill='#f4ecd4' stroke='#1b2340'/>"
            "<path d='M-18,-30 L18,-30 L12,-38 L-12,-38 Z' fill='#7d8bb8' stroke='#1b2340'/><path d='M-7,-6 L-7,-18 Q0,-25 7,-18 L7,-6 Z' fill='#9fd8ff'/>"
            "<path d='M0,-12 L0,-2' stroke='#2b5d8e' stroke-width='1.5'/></g>")


def davul(x, y, s=1.0):
    return f"<g transform='translate({x} {y}) scale({s})'><ellipse cx='0' cy='-14' rx='9' ry='6' fill='#c0563a' stroke='#1b2340'/><path d='M8,-22 L14,-30' stroke='#6b4a2b' stroke-width='2'/></g>"


def zurna(x, y, s=1.0):
    return f"<g transform='translate({x} {y}) scale({s})'><path d='M2,-30 L14,-14 L18,-12 L16,-9 L12,-12 Z' fill='#d9a441' stroke='#1b2340' stroke-width='.8'/></g>"


def ev(x, y, s=1.0, renk="#e9dcb5"):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-22' width='28' height='22' fill='{renk}' stroke='#1b2340'/>"
            "<rect x='-17' y='-30' width='34' height='9' fill='#e9dcb5' stroke='#1b2340'/><path d='M-20,-30 L0,-42 L20,-30 Z' fill='#c0563a' stroke='#1b2340'/>"
            "<rect x='-10' y='-27' width='6' height='5' fill='#5c677d'/><rect x='4' y='-27' width='6' height='5' fill='#5c677d'/></g>")


def cadir(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-22,0 Q-20,-22 0,-28 Q20,-22 22,0 Z' fill='#6b4a2b' stroke='#1b2340'/>"
            "<path d='M-5,0 L0,-12 L5,0 Z' fill='#1b2340'/></g>")


def koyun(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><ellipse cx='0' cy='-6' rx='8' ry='5' fill='#f4f6fb' stroke='#1b2340' stroke-width='.6'/>"
            "<circle cx='8' cy='-8' r='3' fill='#2d2d3a'/><path d='M-4,-2 L-4,2 M4,-2 L4,2' stroke='#2d2d3a' stroke-width='1.2'/></g>")


def para(x, y, s=1.0):
    return f"<g transform='translate({x} {y}) scale({s})'><circle r='5' fill='#ffd166' stroke='#7e5a10' stroke-width='1'/><circle r='2' fill='none' stroke='#7e5a10' stroke-width='.8'/></g>"


# ---------- Bölüm 1: Sanat ve mimari ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlı sanatı ve mimarisi'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + kutu("cerceve", 60, 34, 280, ["sanat: dinî değerler · gelenekler", "estetik anlayış"], renk="#ffd166", boy=10.5)
    + "<g id='birles' class='iz-gizli'>"
    + "<path d='M40,170 L170,170 M160,162 L172,170 L160,178' stroke='#9fd8ff' stroke-width='3.5' fill='none'/>" + yazi(90, 160, "fethedilen yerlerin kültürleri", "#9fd8ff", 9)
    + "<path d='M360,170 L230,170 M240,162 L228,170 L240,178' stroke='#b8ffd6' stroke-width='3.5' fill='none'/>" + yazi(310, 160, "kendi gelenekleri", "#b8ffd6", 9)
    + "<circle cx='200' cy='170' r='26' fill='#c99a06' fill-opacity='.35' stroke='#ffd166' stroke-width='2'/>" + yazi(200, 166, "özgün", "#ffd166", 10) + yazi(200, 179, "kimlik", "#ffd166", 10)
    + "</g>"
    + "<g id='dogubati' class='iz-gizli'>" + yazi(70, 210, "DOĞU", "#9fd8ff", 13) + yazi(330, 210, "BATI", "#b8ffd6", 13)
    + "<path d='M96,206 L172,190 M304,206 L228,190' stroke='#ffd166' stroke-width='2' stroke-dasharray='4 3'/></g>"
    + "<g id='mimari' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='y-cami'>" + cami(70, 236, .9) + yazi(70, 254, "camiler", boy=9.5) + "</g>"
    + "<g id='y-kopru'>" + kopru(165, 236, .9) + yazi(165, 254, "köprüler", boy=9.5) + "</g>"
    + "<g id='y-kerv'>" + kervansaray(252, 236, .9) + yazi(252, 254, "kervansaraylar", boy=9.5) + "</g>"
    + "<g id='y-cesme'>" + cesme(340, 236, 1.0) + yazi(340, 254, "çeşmeler", boy=9.5) + "</g>"
    + "</g>"
    + "<g id='sinan' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='mimar'>" + kisi(60, 232, "#5c677d", 1.4, "kavuk", ek="<path d='M10,-20 L22,-6 L10,-6 Z' fill='none' stroke='#ffd166' stroke-width='1.6'/>") + yazi(60, 254, "Mimar Sinan", boy=10.5) + "</g>"
    + "<g id='sul'>" + cami(170, 232, 1.3) + yazi(170, 254, "Süleymaniye", "#ffd166", 10) + "</g>"
    + "<g id='sel'>" + cami(300, 232, 1.4) + yazi(300, 254, "Selimiye (Edirne)", "#ffd166", 10) + "</g>"
    + "</g>"
    + kutu("katki", 60, 34, 280, ["teknik · estetik · mühendislik", "açısından önemli katkılar"], renk="#b8ffd6", boy=10.5)
    + bant("SANAT VE MİMARİ")
    + "</svg>"
)

# ---------- Bölüm 2: Süsleme sanatları ve müzik ----------
_cini = "".join(f"<rect x='{x}' y='{y}' width='16' height='16' fill='#2b6f8e' stroke='#9fd8ff' stroke-width='.8'/><circle cx='{x + 8}' cy='{y + 8}' r='3.5' fill='#e8455a'/>"
                for x in (34, 50, 66, 82) for y in (88, 104))
_tezhip = ("<g transform='translate(148 104)'><circle r='18' fill='none' stroke='#ffd166' stroke-width='2'/>"
           + "".join(f"<path transform='rotate({a})' d='M0,-16 Q6,-8 0,0 Q-6,-8 0,-16 Z' fill='#c99a06'/>" for a in range(0, 360, 45)) + "<circle r='4' fill='#2b6f8e'/></g>")
_minyatur = ("<g transform='translate(250 104)'><rect x='-26' y='-20' width='52' height='38' fill='#f4ecd4' stroke='#c99a06' stroke-width='2'/>"
             "<path d='M-22,14 L22,14' stroke='#7fb3c2' stroke-width='3'/>" + kisi(-10, 12, "#c0563a", .5) + kisi(6, 12, "#2f6f9e", .5)
             + "<path d='M14,-14 L22,-14 L22,0 L14,0 Z' fill='#d8c99c'/></g>")
_hat = ("<g transform='translate(348 104)'><rect x='-26' y='-20' width='52' height='38' fill='#f4ecd4' stroke='#1b2340'/>"
        "<path d='M-18,6 Q-10,-16 -2,4 Q6,-12 14,4 M-14,-6 L-8,-12 M10,-14 Q16,-4 18,8' fill='none' stroke='#1b2340' stroke-width='2.4' stroke-linecap='round'/></g>")
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Süsleme sanatları ve müzik'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='susleme' class='iz-gizli'>"
    + kart("ss-cini", 24, 76, 82, 84, "#9fd8ff", _cini, ["çini"], gizli=False)
    + kart("ss-tez", 112, 76, 74, 84, "#ffd166", _tezhip, ["tezhip"], gizli=False)
    + kart("ss-min", 194, 76, 112, 84, "#e6dcff", _minyatur, ["minyatür"], gizli=False)
    + kart("ss-hat", 314, 76, 70, 84, "#b8ffd6", _hat, ["hat"], gizli=False)
    + "</g>"
    + kutu("hat-k", 60, 168, 280, ["hat: güzel yazı · Kur'an-ı Kerim ve", "resmî belgelerin yazımında"], renk="#b8ffd6", boy=10.5)
    + kutu("min-k", 60, 168, 280, ["minyatür: tarihî olaylar", "ve saray hayatı"], renk="#e6dcff", boy=10.5)
    + kutu("gunluk", 60, 168, 280, ["günlük hayatta: halıcılık · ebru", "ahşap oyma · bakırcılık"], renk="#ffd166", boy=10.5)
    + "<g id='mehter' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "".join(kisi(x, 232, "#b0543c", 1.1, "kavuk", ek=(davul(0, 0) if i % 2 == 0 else zurna(0, 0))) for i, x in enumerate((60, 110, 160, 210)))
    + yazi(135, 254, "Mehter Takımı", "#ffd166", 11)
    + "<g id='nota' class='iz-gizli iz-kipir'>" + "".join(f"<g transform='translate({x} {y})'><ellipse cx='0' cy='0' rx='5' ry='3.6' fill='#ffd166' transform='rotate(-20)'/>"
                                                       "<path d='M4,-1 L4,-20' stroke='#ffd166' stroke-width='1.6'/></g>" for x, y in ((280, 150), (304, 132), (328, 152), (352, 136)))
    + kisi(316, 232, "#2f6f9e", 1.1, "sapka") + yazi(316, 254, "Mozart · Türk Marşı", "#9fd8ff", 10) + "</g>"
    + "</g>"
    + kutu("mehter-k", 12, 34, 260, ["ordunun resmî müzik topluluğu", "Türk müziğinin gelişmesinde rol"], renk="#ffd166", boy=10.5)
    + bant("SÜSLEME SANATLARI VE MÜZİK")
    + "</svg>"
)

# ---------- Bölüm 3: Günlük hayat ----------
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlı Devleti nde günlük hayat'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + kutu("deger", 60, 34, 280, ["yardımlaşma · saygı · komşuluk", "her zaman ön planda"], renk="#ffd166", boy=10.5)
    + "<g id='sehir'>" + cami(200, 236, .8) + ev(110, 236) + ev(150, 236, .9, "#d8c99c") + ev(290, 236, .9) + ev(330, 236)
    + "<g transform='translate(60 236)'><path d='M-24,0 L-24,-22 L24,-22 L24,0 Z' fill='#d8c99c' stroke='#1b2340'/><path d='M-28,-22 L28,-22 L22,-32 L-22,-32 Z' fill='#c0563a'/></g>"
    + yazi(200, 254, "cami · çarşı · mahalle", boy=10) + "</g>"
    + "<g id='eglence' class='iz-gizli'><rect x='240' y='96' width='140' height='96' rx='10' fill='#1b2340' fill-opacity='.92' stroke='#e6dcff'/>"
    + "<rect x='256' y='106' width='108' height='60' fill='#f4ecd4' stroke='#6b4a2b' stroke-width='3'/>"
    + "<path d='M282,160 L284,138 L276,128 M284,138 L294,134 M330,160 L330,140 L340,130 M330,140 L320,136' stroke='#1b2340' stroke-width='3' fill='none'/>"
    + yazi(310, 184, "meddah · Karagöz · orta oyunu", "#e6dcff", 8.5) + "</g>"
    + kutu("ozel", 12, 96, 210, ["Ramazan · bayramlar", "düğünler · şenlikler"], renk="#b8ffd6", boy=10.5)
    + "<g id='evici' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#3a2f2a'/><rect y='236' width='400' height='64' fill='#7a3b2e'/>"
    + "<ellipse cx='200' cy='238' rx='96' ry='14' fill='#c99a06' stroke='#7e5a10'/>"
    + "".join(f"<circle cx='{x}' cy='234' r='7' fill='#f4ecd4' stroke='#1b2340' stroke-width='.6'/>" for x in (160, 200, 240))
    + "<g id='buyuk'>" + kisi(110, 236, "#5c677d", 1.1, "kavuk") + kisi(290, 236, "#6b5a8a", 1.1) + "</g>"
    + "<g id='cocuk' class='iz-gizli'>" + kisi(150, 270, "#4f7cff", .8) + kisi(250, 270, "#c86bd6", .8) + "</g>"
    + "<g id='ibrik' class='iz-gizli'><path d='M352,230 L352,206 Q352,196 362,196 Q372,196 372,206 L372,230 Z' fill='#b8743f' stroke='#1b2340'/>"
    + "<path d='M352,206 Q340,204 338,194' stroke='#b8743f' stroke-width='3' fill='none'/></g>"
    + "</g>"
    + kutu("aile", 12, 34, 260, ["çocukların yetiştirilmesinden", "anne ve baba birlikte sorumlu"], renk="#ffd166", boy=10.5)
    + kutu("sofra", 12, 34, 290, ["yer sofrası · önce büyükler oturur", "eller yıkanır · israf edilmez"], renk="#b8ffd6", boy=10.5)
    + "<g id='cars' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='bedesten'><rect x='20' y='170' width='110' height='66' fill='#d8c99c' stroke='#1b2340'/>"
    + "".join(f"<path d='M{a - 12},170 Q{a},150 {a + 12},170 Z' fill='#9aa4b8' stroke='#1b2340'/>" for a in (40, 75, 110))
    + "<path d='M64,236 L64,206 Q75,196 86,206 L86,236 Z' fill='#6b4a2b'/>" + yazi(75, 254, "bedesten", "#ffd166", 10) + "</g>"
    + "<g id='koy'>" + ev(176, 236, .8) + "<path d='M150,236 L230,236 L222,226 L158,226 Z' fill='#e9c23b'/>"
    + "".join(f"<path d='M{a},226 L{a},212' stroke='#c99a06' stroke-width='1.6'/>" for a in range(160, 222, 8)) + koyun(214, 236)
    + yazi(190, 254, "köy: tarım · hayvancılık", boy=9.5) + "</g>"
    + "<g id='oba'><path d='M270,170 L300,120 L330,170 Z M318,170 L346,132 L380,170 Z' fill='#5c677d' stroke='#1b2340'/><path d='M292,134 L300,120 L308,134 Z' fill='#f4f6fb'/>"
    + cadir(300, 236, .8) + cadir(350, 236, .7) + koyun(326, 234, .9)
    + "<path id='yk' class='iz-gizli iz-akis' d='M320,206 Q322,186 330,176' fill='none' stroke='#ffd166' stroke-width='2'/>"
    + yazi(330, 254, "konargöçer", boy=9.5) + "</g>"
    + "</g>"
    + kutu("dur", 12, 34, 290, ["esnaf Ahilik ve lonca kurallarına", "göre dürüstçe ticaret yaptı"], renk="#ffd166", boy=10.5)
    + kutu("yay", 12, 34, 290, ["yaylak ve kışlak arasında", "gidip gelerek hayvancılık"], renk="#b8ffd6", boy=10.5)
    + bant("GÜNLÜK HAYAT")
    + "</svg>"
)

# ---------- Bölüm 4: Vakıflar ----------
_yapi = [("cami", 40), ("medrese", 100), ("darüşşifa", 160), ("imarethane", 220), ("han", 280), ("köprü", 340)]
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Vakıflar'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='bagis'>" + kisi(60, 232, "#2d6a4f", 1.3, "kavuk") + "<g transform='translate(130 232)'><rect x='-22' y='-28' width='44' height='28' fill='#d8c99c' stroke='#1b2340'/>"
    + "<path d='M-26,-28 L26,-28 L20,-38 L-20,-38 Z' fill='#c0563a'/></g>" + yazi(95, 254, "malını bağışlar", boy=10) + "</g>"
    + "<path id='ok1' class='iz-gizli iz-akis' d='M160,210 L240,210' stroke='#ffd166' stroke-width='3' fill='none'/>"
    + "<g id='toplum' class='iz-gizli'>" + "".join(kisi(x, 232, c, .9) for x, c in ((272, "#8a7f6a"), (300, "#4f7cff"), (328, "#c86bd6"), (356, "#2f9e6e"))) + yazi(314, 254, "toplum yararına · süresiz", "#b8ffd6", 9.5) + "</g>"
    + kutu("kural", 60, 34, 280, ["vakıf malı satılamaz · devredilemez", "miras bırakılamaz"], renk="#ff9f9f", boy=10.5)
    + kutu("amac", 60, 34, 280, ["yoksullara yardım · eğitim", "sağlık · sosyal hizmet"], renk="#b8ffd6", boy=10.5)
    + kutu("cag", 60, 34, 280, ["temelini Selçuklular attı", "Osmanlı'da altın çağını yaşadı"], renk="#ffd166", boy=10.5)
    + "<g id='yapilar' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "".join(f"<g><rect x='{x - 26}' y='172' width='52' height='40' fill='#e9dcb5' stroke='#1b2340'/><path d='M{x - 30},172 L{x},156 L{x + 30},172 Z' fill='#7d8bb8' stroke='#1b2340'/>"
              + yazi(x, 228, ad, "#fff", 8.5) + "</g>" for ad, x in _yapi)
    + "<g id='gelir' class='iz-gizli'>" + "".join(f"<g><rect x='{x - 24}' y='254' width='48' height='26' rx='6' fill='#1b2340' stroke='#ffd166'/>" + yazi(x, 271, t, "#ffd166", 9) + "</g>"
                                                  for x, t in ((100, "dükkân"), (200, "tarla"), (300, "bahçe")))
    + "<g class='iz-kipir'>" + "".join(para(x, 240) for x in (120, 180, 220, 280)) + "</g></g>"
    + "</g>"
    + kutu("hazine", 60, 34, 280, ["devlet hazinesine yük olmadan", "hizmetler sürekli · yüzyıllarca ayakta"], renk="#b8ffd6", boy=10)
    + "<g id='ilginc' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/>"
    + kart("v-ley", 20, 84, 110, 80, "#b8ffd6", "<g transform='translate(75 120)'><ellipse cx='0' cy='0' rx='14' ry='8' fill='#f4f6fb' stroke='#1b2340'/><path d='M10,-4 L22,-14' stroke='#f4f6fb' stroke-width='3'/>"
           "<path d='M22,-14 L30,-12' stroke='#ff9f43' stroke-width='2'/><path d='M-4,8 L-6,22 M4,8 L4,22' stroke='#ff9f43' stroke-width='1.6'/></g>", ["leylekleri koruyan"], gizli=False)
    + kart("v-gol", 145, 84, 110, 80, "#9fd8ff", "<g transform='translate(200 122)'><ellipse rx='30' ry='12' fill='#2b5d8e'/><path d='M-14,-2 Q-8,-6 -2,-2 M4,2 Q10,-2 16,2' stroke='#9fd8ff' fill='none'/></g>",
           ["göl temizleyen"], gizli=False)
    + kart("v-kit", 270, 84, 110, 80, "#ffd166", "<g transform='translate(325 120)'><path d='M-14,-10 L0,-6 L14,-10 L14,8 L0,12 L-14,8 Z' fill='#2f9e6e' stroke='#1b2340'/><path d='M0,-6 L0,12' stroke='#1b2340'/></g>",
           ["kitapları tamir eden"], gizli=False)
    + "".join(kisi(x, 260, c, .9) for x, c in ((90, "#8a7f6a"), (140, "#4f7cff"), (190, "#c86bd6"), (240, "#2f9e6e"), (290, "#b0543c")))
    + kutu("ayrim", 80, 176, 240, ["din, dil, ırk, cinsiyet", "ayrımı yapılmadı"], renk="#b8ffd6", boy=10.5)
    + "</g>"
    + kutu("med", 60, 34, 280, ["Osmanlı Devleti:", "“Vakıf Medeniyeti”"], renk="#ffd166", boy=11)
    + bant("VAKIFLAR")
    + "</svg>"
)

# ---------- Bölüm 5: Ahilik ----------
_kural = [("eli açık", "cömert"), ("sofrası açık", "ikramı bol"), ("kapısı açık", "misafirperver"),
          ("gözü kapalı", "kusur görmez"), ("dili kapalı", "gıybetten uzak"), ("merhametli", "şefkatli")]
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Ahilik'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + kutu("tanim", 60, 34, 280, ["Ahilik: halkı meslekte ve", "ahlakta yetiştiren örgütlenme"], renk="#ffd166", boy=10.5)
    + kutu("ahlak", 60, 34, 280, ["güzel ahlak · doğruluk", "kardeşlik · yardımseverlik"], renk="#b8ffd6", boy=10.5)
    + "<g id='evran' class='iz-gizli'>" + kisi(70, 232, "#2d6a4f", 1.5, "kavuk") + yazi(70, 254, "Ahi Evran", "#ffd166", 11) + "</g>"
    + "<g id='atolye' class='iz-gizli'>" + kisi(170, 232, "#8a5a44", 1.1, "kavuk") + kisi(214, 232, "#4f7cff", .9)
    + "<g transform='translate(270 222)'><rect x='-24' y='-4' width='48' height='14' fill='#6b4a2b' stroke='#1b2340'/><path d='M-10,-4 L-10,-18 M-16,-18 L-4,-18' stroke='#9aa4b8' stroke-width='3'/></g>"
    + yazi(214, 254, "meslek + ahlak + dinî eğitim", boy=9.5) + "</g>"
    + kutu("helal", 120, 100, 268, ["üretimde kalite", "ve helal kazanç"], renk="#9fd8ff", boy=10.5)
    + "<g id='baci' class='iz-gizli'>" + kisi(336, 232, "#c86bd6", 1.2, ek="<path d='M-8,-34 Q0,-44 8,-34 L8,-26 L-8,-26 Z' fill='#e6dcff'/>")
    + yazi(336, 254, "Bacıyan-ı Rum", "#e6dcff", 10) + "</g>"
    + kutu("baci-k", 120, 100, 268, ["Anadolu Bacıları:", "kadınlar da meslek sahibi oldu"], renk="#e6dcff", boy=10.5)
    + kutu("paylas", 120, 100, 268, ["kazancı fakir ve kimsesizlerle", "paylaştı → sosyal güvenlik gibi"], renk="#b8ffd6", boy=10)
    + "<g id='kurallar' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/>"
    + "".join(f"<g><rect x='{20 + (i % 3) * 124}' y='{64 + (i // 3) * 92}' width='112' height='80' rx='10' fill='#1b2340' stroke='{'#b8ffd6' if i < 3 else '#ffd166' if i < 5 else '#e6dcff'}'/>"
              + yazi(76 + (i % 3) * 124, 100 + (i // 3) * 92, a, "#fff", 11) + yazi(76 + (i % 3) * 124, 120 + (i // 3) * 92, f"({b})", "#c9d3f2", 9) + "</g>"
              for i, (a, b) in enumerate(_kural))
    + "</g>"
    + bant("AHİLİK")
    + "</svg>"
)

# ---------- Bölüm 6: Lonca ve Sadaka Taşı ----------
S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Lonca ve Sadaka Taşı'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='ahi'>" + "".join(kisi(x, 232, "#8a5a44", .95, "kavuk") for x in (40, 72, 104)) + yazi(72, 254, "Ahi esnafı", boy=10) + "</g>"
    + "<g id='yeni' class='iz-gizli'>" + kisi(146, 232, "#2f6f9e", .95, "sapka") + kisi(178, 232, "#6b5a8a", .95) + kisi(210, 232, "#c0563a", .95, "sapka")
    + yazi(178, 254, "yeni esnaf", boy=10) + "</g>"
    + kutu("buyu", 12, 34, 290, ["ticaret gelişti · şehirler büyüdü", "nüfus arttı → Ahilik yetersiz kaldı"], renk="#ff9f9f", boy=10)
    + "<g id='lonca' class='iz-gizli'><rect x='236' y='120' width='150' height='116' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#ffd166'/>"
    + yazi(311, 142, "LONCALAR", "#ffd166", 12)
    + "".join(f"<g><rect x='248' y='{150 + i * 26}' width='126' height='20' rx='6' fill='#3e4c85'/>" + yazi(311, 164 + i * 26, t, "#fff", 9.5) + "</g>"
              for i, t in enumerate(("demirciler", "bakırcılar", "ayakkabıcılar"))) + "</g>"
    + kutu("lonca-k", 12, 34, 290, ["aynı meslekteki esnaf ve sanatkârlar", "devlet denetimi altında"], renk="#ffd166", boy=10)
    + kutu("gorev", 12, 34, 290, ["dayanışma · üretimi düzenleme", "kalite denetimi · fiyat kontrolü"], renk="#b8ffd6", boy=10)
    + "<g id='taskisim' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#141b33'/><rect y='236' width='400' height='64' fill='#2a3550'/>"
    + "<circle cx='350' cy='60' r='14' fill='#f4ecd4'/>" + cami(80, 236, .8)
    + "<g id='tas'><path d='M196,236 L196,170 Q210,156 224,170 L224,236 Z' fill='#9aa4b8' stroke='#1b2340'/><ellipse cx='210' cy='176' rx='7' ry='4' fill='#1b2340'/></g>"
    + yazi(210, 254, "Sadaka Taşı (Üsküdar)", "#ffd166", 10)
    + "<g id='birak' class='iz-gizli'>" + kisi(170, 236, "#5c677d", 1.0, "kavuk") + para(204, 168, .9) + "</g>"
    + "<g id='al' class='iz-gizli'>" + kisi(250, 236, "#8a7f6a", 1.0) + para(216, 170, .9) + "</g>"
    + "</g>"
    + kutu("deg", 12, 34, 290, ["yardımlaşma · dayanışma · adalet", "merhamet → vakıf, darüşşifa, külliye"], renk="#b8ffd6", boy=10)
    + kutu("yeter", 200, 96, 190, ["kimse paranın hepsini", "almayı düşünmezdi"], renk="#ffd166", boy=10)
    + bant("LONCA VE SADAKA TAŞI")
    + "</svg>"
)

IZLE = {
    "baslik": "Sanat, Günlük Hayat, Vakıflar ve Ahilik",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "Mehter Takımı {ordunun|loncaların} resmî müzik topluluğuydu."},
            {"i": 5, "c": "Ahilik Ahi Evran'ın kurduğu meslek ve ahlak örgütüdür; yerini {loncalara|vakıflara} bıraktı."}],
    "bolumler": [
        {
            "baslik": "Sanat ve mimari",
            "sahne": S1,
            "adimlar": [
                {"s": "Osmanlı Devleti'nde sanat; dinî değerler, gelenekler ve estetik anlayış çerçevesinde gelişti.",
                 "ac": ["cerceve"], "vurgu": ["cerceve"], "isaret": "cerceve"},
                {"s": "Osmanlı sanatı, fethedilen yerlerdeki farklı kültürleri kendi gelenekleriyle birleştirdi ve özgün bir kimlik kazandı.",
                 "kapa": ["cerceve"], "ac": ["birles"], "vurgu": ["birles"], "isaret": "birles"},
                {"s": "Bu yüzden Osmanlı sanatı hem Doğu hem de Batı etkilerini taşır.",
                 "ac": ["dogubati"], "vurgu": ["dogubati"], "isaret": "dogubati"},
                {"s": "Osmanlı sanatının en önemli alanlarından biri mimaridir. Camiler, köprüler, kervansaraylar ve çeşmeler en güzel örneklerdendir.",
                 "kapa": ["dogubati", "birles"], "ac": ["mimari"], "vurgu": ["y-cami", "y-kopru", "y-kerv", "y-cesme"], "isaret": "y-kopru"},
                {"s": "Mimar Sinan, yaptığı Süleymaniye ve Selimiye Camileriyle Osmanlı mimarisine önemli katkılar sağladı.",
                 "ac": ["sinan"], "vurgu": ["mimar", "sul", "sel"], "isaret": "mimar"},
                {"s": "Bu katkılar teknik, estetik ve mühendislik açısından önemlidir.",
                 "ac": ["katki"], "vurgu": ["katki"], "isaret": "katki"},
                {"s": "Akılda kalsın: Osmanlı sanatının en önemli alanlarından biri mimaridir.",
                 "kapa": ["katki"], "vurgu": ["sel"], "isaret": "sel"},
            ],
            "ozet": [1, 3, 4],
            "ara": {"sonra": 3, "soru": "İnsanların su aldığı yapı hangisi? Dokun.", "hedef": "y-cesme", "dokun": ["y-cami", "y-kopru", "y-kerv", "y-cesme"]},
            "sor": {"soru": "Osmanlı sanatı hangi etkileri taşır?",
                    "secenekler": ["Yalnız Doğu etkilerini", "Hem Doğu hem Batı etkilerini"], "dogru": 1,
                    "ipucu": "Osmanlı sanatının özgün kimliğinden söz eden cümleleri hatırla."},
        },
        {
            "baslik": "Süsleme sanatları ve müzik",
            "sahne": S2,
            "adimlar": [
                {"s": "Osmanlı'da süsleme sanatları da çok ilerledi. En yaygın olanları çini, tezhip, minyatür ve hat sanatıdır.",
                 "ac": ["susleme"], "vurgu": ["ss-cini", "ss-tez", "ss-min", "ss-hat"], "isaret": "ss-cini"},
                {"s": "Güzel yazı yazma sanatı olan hat, özellikle Kur'an-ı Kerim ve resmî belgelerin yazımında kullanıldı.",
                 "ac": ["hat-k"], "vurgu": ["ss-hat"], "isaret": "ss-hat"},
                {"s": "Minyatürlerde ise tarihî olaylar ve saray hayatı resmedildi.",
                 "kapa": ["hat-k"], "ac": ["min-k"], "vurgu": ["ss-min"], "isaret": "ss-min"},
                {"s": "Halıcılık, ebru, ahşap oyma ve bakırcılık da günlük hayatta sıkça kullanılan sanat dallarıdır.",
                 "kapa": ["min-k"], "ac": ["gunluk"], "vurgu": ["gunluk"], "isaret": "gunluk"},
                {"s": "Osmanlı ordusunun resmî müzik topluluğu Mehter Takımı'dır.",
                 "kapa": ["gunluk"], "ac": ["mehter"], "vurgu": ["mehter"], "isaret": "mehter"},
                {"s": "Mehter Takımı, Türk müziğinin gelişmesinde önemli bir rol oynadı.",
                 "ac": ["mehter-k"], "vurgu": ["mehter-k"], "isaret": "mehter-k"},
                {"s": "Ünlü besteci Mozart da Osmanlı dönemi Türk müziğinden etkilendi. Türk Marşı buna bir örnektir.",
                 "kapa": ["mehter-k"], "ac": ["nota"], "vurgu": ["nota"], "isaret": "nota"},
                {"s": "Akılda kalsın: Mehter Takımı Osmanlı ordusunun resmî müzik topluluğudur.",
                 "vurgu": ["mehter"], "isaret": "mehter"},
            ],
            "ozet": [0, 1, 4],
            "ara": {"sonra": 3, "soru": "Tarihî olayların resmedildiği sanat hangisi? Dokun.", "hedef": "ss-min", "dokun": ["ss-cini", "ss-tez", "ss-min", "ss-hat"], "gizle": ["gunluk"]},
            "sor": {"soru": "Hat sanatı özellikle nerede kullanıldı?",
                    "secenekler": ["Kur'an-ı Kerim ve resmî belgelerin yazımında", "Kumaşların boyanmasında"], "dogru": 0,
                    "ipucu": "Güzel yazı yazma sanatından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Günlük hayat",
            "sahne": S3,
            "adimlar": [
                {"s": "Osmanlı'da günlük hayat dinî inançlara, geleneklere ve yaşanılan yere göre şekillendi. Yardımlaşma, saygı ve komşuluk hep önemliydi.",
                 "ac": ["deger"], "vurgu": ["deger"], "isaret": "deger"},
                {"s": "Şehirlerde yaşam cami, çarşı ve mahalle etrafında kuruldu. Farklı inançlara sahip insanlar huzur içinde bir arada yaşadı.",
                 "kapa": ["deger"], "vurgu": ["sehir"], "isaret": "sehir"},
                {"s": "İnsanlar meddah, Karagöz ve orta oyunu izledi. Ramazan ayı, bayramlar, düğünler ve şenlikler özel günlerdi.",
                 "ac": ["eglence", "ozel"], "vurgu": ["eglence"], "isaret": "eglence"},
                {"s": "Ailede çocukların yetiştirilmesinden anne ve baba birlikte sorumluydu.",
                 "kapa": ["eglence", "ozel"], "ac": ["evici", "cocuk", "aile"], "vurgu": ["cocuk"], "isaret": "cocuk"},
                {"s": "Yemekler yere kurulan sofralarda yenir, sofraya önce büyükler otururdu. Eller yıkanır, israf edilmezdi.",
                 "kapa": ["aile"], "ac": ["sofra", "ibrik"], "vurgu": ["buyuk"], "isaret": "buyuk"},
                {"s": "Şehirlerde ticaretin kalbi bedesten denilen korunaklı çarşılarda atardı. Esnaf dürüstçe ticaret yapardı.",
                 "kapa": ["sofra", "evici"], "ac": ["cars", "dur"], "vurgu": ["bedesten"], "isaret": "bedesten"},
                {"s": "Halkın büyük bölümünün yaşadığı köylerde geçim kaynağı tarım ve hayvancılıktı.",
                 "kapa": ["dur"], "vurgu": ["koy"], "isaret": "koy"},
                {"s": "Konargöçer topluluklar yaylak ve kışlak arasında gidip gelerek hayvancılık yaptı, zamanla yerleşik hayata geçti.",
                 "ac": ["yay", "yk"], "vurgu": ["oba"], "isaret": "oba"},
                {"s": "Akılda kalsın: Osmanlı'da günlük hayat şehirde, köyde ve obada farklıydı.",
                 "kapa": ["yay", "yk"], "vurgu": ["bedesten", "koy", "oba"], "isaret": "koy"},
            ],
            "ozet": [1, 4, 7],
            "ara": {"sonra": 6, "soru": "Halkın çoğu nerede yaşıyordu? Dokun.", "hedef": "koy", "dokun": ["koy", "bedesten", "oba"]},
            "sor": {"soru": "Konargöçer topluluklar nasıl yaşardı?",
                    "secenekler": ["Bedestende ticaret yaparak", "Yaylak ve kışlak arasında gidip gelerek hayvancılıkla"], "dogru": 1,
                    "ipucu": "Konargöçer topluluklardan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Vakıflar",
            "sahne": S4,
            "adimlar": [
                {"s": "Vakıf, kişinin malını ya da mülkünü toplum yararına kullanılmak üzere süresiz olarak bağışlamasıdır.",
                 "ac": ["ok1", "toplum"], "vurgu": ["bagis"], "isaret": "bagis"},
                {"s": "Vakfedilen mallar satılamaz, devredilemez ve miras bırakılamaz.",
                 "ac": ["kural"], "vurgu": ["kural"], "isaret": "kural"},
                {"s": "Vakıflar, yoksullara yardım etmek, eğitim, sağlık ve sosyal hizmetler sunmak için kuruldu.",
                 "kapa": ["kural"], "ac": ["amac"], "vurgu": ["amac"], "isaret": "amac"},
                {"s": "Vakıf anlayışının temelini Selçuklular attı. Osmanlı Devleti zamanında altın çağını yaşadı.",
                 "kapa": ["amac"], "ac": ["cag"], "vurgu": ["cag"], "isaret": "cag"},
                {"s": "Cami, medrese, darüşşifa, imarethane, han ve köprü gibi yapılar vakıflar yoluyla halkın hizmetine sunuldu.",
                 "kapa": ["cag"], "ac": ["yapilar"], "isaret": "yapilar"},
                {"s": "Bu yapıların giderleri, vakfa bağışlanan dükkân, tarla ve bahçe gibi yerlerin gelirlerinden karşılandı.",
                 "ac": ["gelir"], "vurgu": ["gelir"], "isaret": "gelir"},
                {"s": "Böylece hizmetler devlet hazinesine yük olmadan sürdü; vakıf eserleri yüzyıllarca ayakta kaldı.",
                 "ac": ["hazine"], "vurgu": ["hazine"], "isaret": "hazine"},
                {"s": "Hayvanların beslenmesi ve çevrenin korunması için bile vakıflar kuruldu. Vakıflardan herkes ayrım yapılmadan yararlandı.",
                 "kapa": ["hazine", "yapilar"], "ac": ["ilginc", "ayrim"], "vurgu": ["v-ley", "v-gol"], "isaret": "v-ley"},
                {"s": "Akılda kalsın: Bu yüzden Osmanlı Devleti Vakıf Medeniyeti olarak da anılır.",
                 "ac": ["med"], "vurgu": ["med"], "isaret": "med"},
            ],
            "ozet": [0, 5, 7],
            "ara": {"sonra": 2, "soru": "Bağışlanan maldan kimler yararlandı? Dokun.", "hedef": "toplum", "dokun": ["bagis", "toplum"]},
            "sor": {"soru": "Vakıf sistemi sayesinde hizmetler nasıl sürdürüldü?",
                    "secenekler": ["Devlet hazinesine yük olmadan", "Halktan ek vergi alınarak"], "dogru": 0,
                    "ipucu": "Vakıf eserlerinin yüzyıllarca ayakta kalmasından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Ahilik",
            "sahne": S5,
            "adimlar": [
                {"s": "Ahilik, Anadolu'da on üçüncü ve on dokuzuncu yüzyıllar arasında halkı meslekte ve ahlakta yetiştiren bir örgütlenmeydi.",
                 "ac": ["tanim"], "vurgu": ["tanim"], "isaret": "tanim"},
                {"s": "Ahilikte güzel ahlak, doğruluk, kardeşlik ve yardımseverlik bir aradaydı.",
                 "kapa": ["tanim"], "ac": ["ahlak"], "vurgu": ["ahlak"], "isaret": "ahlak"},
                {"s": "Ahi teşkilatının kurucusu Ahi Evran'dır.",
                 "kapa": ["ahlak"], "ac": ["evran"], "vurgu": ["evran"], "isaret": "evran"},
                {"s": "Ahilikte meslek eğitimi ile ahlaki ve dinî eğitim birlikte verildi. Üretimde kalite ve helal kazanç esastı.",
                 "ac": ["atolye", "helal"], "vurgu": ["atolye"], "isaret": "atolye"},
                {"s": "Bacıyan-ı Rum, yani Anadolu Bacıları sayesinde kadınların da meslek sahibi olması sağlandı.",
                 "kapa": ["helal"], "ac": ["baci", "baci-k"], "vurgu": ["baci"], "isaret": "baci"},
                {"s": "Ahiler kazançlarını fakirler ve kimsesizlerle paylaştı; bir tür sosyal güvenlik kurumu gibi çalıştı.",
                 "kapa": ["baci-k"], "ac": ["paylas"], "vurgu": ["paylas"], "isaret": "paylas"},
                {"s": "Ahilere göre iyi bir esnafın eli, sofrası ve kapısı açık; gözü ve dili kapalı olmalı. Merhametli de olmalıydı.",
                 "kapa": ["paylas"], "ac": ["kurallar"], "isaret": "kurallar"},
                {"s": "Akılda kalsın: Ahilik, esnafa hem meslek hem ahlak öğretti.",
                 "kapa": ["kurallar", "baci"], "vurgu": ["evran", "atolye"], "isaret": "evran"},
            ],
            "ozet": [0, 2, 5],
            "ara": {"sonra": 4, "soru": "Esnafın yetiştirildiği yer hangisi? Dokun.", "hedef": "atolye", "dokun": ["atolye", "evran", "baci"]},
            "sor": {"soru": "Bacıyan-ı Rum sayesinde ne sağlandı?",
                    "secenekler": ["Çocukların okula gitmesi", "Kadınların da meslek sahibi olması"], "dogru": 1,
                    "ipucu": "Anadolu Bacılarından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Lonca ve Sadaka Taşı",
            "sahne": S6,
            "adimlar": [
                {"s": "Ahi teşkilatı başlangıçta yalnız Müslüman esnaflardan oluşuyordu.",
                 "vurgu": ["ahi"], "isaret": "ahi"},
                {"s": "Zamanla Hristiyanlar ve Yahudiler de ticarete katıldı. Ticaret gelişti, şehirler büyüdü, nüfus arttı.",
                 "ac": ["yeni", "buyu"], "vurgu": ["yeni"], "isaret": "yeni"},
                {"s": "Ahi teşkilatı bazı yönlerden yetersiz kaldı ve yerini lonca teşkilatına bıraktı.",
                 "kapa": ["buyu"], "ac": ["lonca"], "vurgu": ["lonca"], "isaret": "lonca"},
                {"s": "Loncalar, aynı meslekteki esnaf ve sanatkârların devlet denetimi altında kurduğu meslek örgütleriydi.",
                 "ac": ["lonca-k"], "vurgu": ["lonca-k"], "isaret": "lonca-k"},
                {"s": "Loncalar esnaf arasında dayanışmayı sağlar, üretimi düzenler, kaliteyi denetler ve fiyatları kontrol ederdi.",
                 "kapa": ["lonca-k"], "ac": ["gorev"], "vurgu": ["gorev"], "isaret": "gorev"},
                {"s": "İslam dininin yardımlaşma, dayanışma, adalet ve merhamet değerleri Osmanlı toplumunda da kendini gösterdi.",
                 "kapa": ["gorev"], "ac": ["deg"], "vurgu": ["deg"], "isaret": "deg"},
                {"s": "Üsküdar'daki bazı mahallelerde Sadaka Taşı vardı. İnsanlar yatsı namazına giderken taşın kovuğuna biraz para bırakırdı.",
                 "kapa": ["deg"], "ac": ["taskisim", "birak"], "vurgu": ["tas"], "isaret": "tas"},
                {"s": "İhtiyacı olanlar camiden en son çıkar, taştan bir miktar para alırdı. Ertesi günün ekmek parası onlara yeterdi.",
                 "kapa": ["birak"], "ac": ["al", "yeter"], "vurgu": ["al"], "isaret": "al"},
                {"s": "Akılda kalsın: Osmanlı toplumunda yardımlaşma ve dayanışma çok önemliydi.",
                 "kapa": ["yeter"], "vurgu": ["tas"], "isaret": "tas"},
            ],
            "ozet": [2, 3, 7],
            "ara": {"sonra": 3, "soru": "Ticarete sonradan katılanlar hangileri? Dokun.", "hedef": "yeni", "dokun": ["ahi", "yeni", "lonca"]},
            "sor": {"soru": "Sadaka Taşı'ndan para alan ihtiyaç sahipleri ne kadar alırdı?",
                    "secenekler": ["Ertesi günün ekmek parasına yetecek kadar", "Taştaki paranın hepsini"], "dogru": 0,
                    "ipucu": "İhtiyacı olanların camiden en son çıktığını söyleyen cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Osmanlı Mimarisi": {"bolum": 0, "kadar": 6, "vurgu": ["mimar", "sul", "sel"], "klip": [3, 6]},
        "Süsleme Sanatları": {"bolum": 1, "kadar": 3, "vurgu": ["ss-cini", "ss-tez", "ss-min", "ss-hat"], "klip": [0, 4]},
        "Mehter Takımı": {"bolum": 1, "kadar": 6, "vurgu": ["mehter"], "klip": [4, 7]},
        "Günlük Hayat": {"bolum": 2, "kadar": 7, "vurgu": ["bedesten", "koy"], "klip": [1, 7]},
        "Vakıf": {"bolum": 3, "kadar": 7, "vurgu": ["gelir", "hazine"], "klip": [0, 7]},
        "Ahilik": {"bolum": 4, "kadar": 4, "vurgu": ["evran", "atolye"], "klip": [2, 7]},
        "Lonca": {"bolum": 5, "kadar": 5, "vurgu": ["lonca", "gorev"], "klip": [2, 5]},
    },
}
