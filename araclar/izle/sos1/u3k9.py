# Sosyal u3k9 — II. Mahmud, Tanzimat, Sanayileşme ve Türk Modası · İzle verisi (kitap s. 128–133; konu s. 128–135)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 128: II. Mahmud 1808'de tahta çıktı; idari, askerî, sosyal, ekonomik yenilikler; modern devlet teşkilatı; bozulan kurumları tamamen
#          yenilemeyi tercih etti. Kaynak Ç: yeniçeriler sık sık isyan; 1826 Yeniçeri Ocağı kaldırıldı, Vaka-i Hayriye (Hayırlı Olay); çağın
#          koşullarına uygun Asâkir-i Mansûre-i Muhammediye; Divan → nazırlıklar (bakanlıklar), işler bölümlere ayrıldı, daha düzenli; ilk nüfus
#          sayımı, posta teşkilatı, karantina ve sağlık; 1831 Takvim-i Vekayi ilk resmî gazete, devlet kararları halka; Mekteb-i Maârif-i Adliyye
#          (memur), Cerrahhane ve Mekteb-i Tıbbiye (doktor), Mekteb-i Harbiye (subay), Muzıka-yi Hümâyun (askerî müzik); fes, ceket, pantolon
#          devlet görevlilerine zorunlu; fiyat listeleri, şehirlerde düzen ve güvenlik.
#   s. 129: Abdülmecid zamanında devam; iç düzeni iyileştirmek ve Avrupa devletlerinin baskısını azaltmak; 3 Kasım 1839 Mustafa Reşid Paşa,
#          Tanzimat Fermanı (Gülhane-i Hatt-ı Hümâyunu); yönetim, hukuk, askerlik, ekonomi, toplum; temel hak ve güvenceler → halkın devlete
#          güven ve bağlılığı. Kaynak D: padişah ilk kez kendi yetkilerini kendi eliyle sınırladı; Meclis-i Maârif-i Umûmiye; Tercümân-ı Ahvâl,
#          Tasvîr-i Efkâr özel gazeteler.
#   s. 130: ekonomi tarım ve küçük atölyelerde el emeği; seri üretilen ucuz, bol Avrupa malları pazarlara girdi; esnaf rekabet edemedi, atölyeleri
#          kapattı; Batı'daki fabrikalaşma modeli örnek; sanayi mektepleri (terzilik, dokumacılık, demircilik, deri işleri); tekstil, cam, çini,
#          kâğıt, fişek fabrikaları; sermaye, teknoloji, nitelikli iş gücü eksikliği ve yetersiz ulaşım ağları tam başarıyı engelledi.
#   s. 133: XVIII. yüzyılda Avrupa'da Osmanlı'ya ilgi; "Türk Modası" sanat ve kültür akımı; ressamlar günlük yaşamı ve saray kültürünü işledi;
#          saray odaları çini, halı ve desenlerle süslendi; Türk kıyafetleri moda; kahve kültürü yayıldı, kahve içilen mekânlar sosyal alan;
#          mimari: kubbe, minare benzeri kule, sivri kemer; Belvedere Sarayı (Viyana). Kaynak F: çatılar Türk çadırlarından, kubbeler Türk
#          askerlerinin miğferlerinden esinlenerek yapıldı.
# Bilerek alınmayanlar: s. 128 "en dikkat çekici yenilik sizce", s. 129 Kaynak D'nin "charte" açıklaması ve askere almada eşitlik, s. 129 kavram
#   etkinliği, s. 130 Kaynak E (yabancı makine ve ustalarla kumaş) ve karekod videoları, s. 131–132 sınıflama ve forum etkinlikleri, s. 133
#   "sebepleri neler olabilir", s. 134 performans görevi, s. 135 Kaynak G (Lale Devri matbaa girişimi) ve "Ben devlet yöneticisi olsaydım".
# Kitap dışı basitleştirmeler:
#   Padişah, paşa, görevli, esnaf ve ressam yüzsüz simge figür; taç, tuğra, sancak yok. Okul, divan, nazırlık, fabrika, saray çizimleri şematik.
#   Kıyafet sorusundaki kavuklu ve Avrupa şapkalı görevliler yalnız çeldirici (kitap bunlardan söz etmez).
#   Belvedere Sarayı'nın çizimi gerçeğine benzemez; çadır çatı ve miğfer kubbe benzetmesi kitaptaki Kaynak F'den.
#   Anlatımda Roma rakamı XII'yi geçince sözle: "On sekizinci yüzyıl".

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
            f"paint-order='stroke' stroke-linejoin='round'>{s}</text>")


def bina(x, y, w, h, renk="#e9dcb5", cati="#7d8bb8", s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='{-w / 2}' y='{-h}' width='{w}' height='{h}' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            f"<path d='M{-w / 2 - 5},{-h} L0,{-h - 14} L{w / 2 + 5},{-h} Z' fill='{cati}' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{a - 3}' y='{-h + 8}' width='6' height='10' fill='#5c677d'/>" for a in range(int(-w / 2) + 8, int(w / 2) - 4, 12)) + "</g>")


def ferman(x, y, s=1.0, renk="#f4ecd4"):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-18' width='28' height='34' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            "<rect x='-17' y='-21' width='34' height='5' rx='2.5' fill='#c99a06'/><rect x='-17' y='14' width='34' height='5' rx='2.5' fill='#c99a06'/>"
            "<path d='M-9,-8 L9,-8 M-9,-2 L9,-2 M-9,4 L5,4' stroke='#9aa4b8' stroke-width='1.2'/></g>")


def koli(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-7' y='-6' width='14' height='12' fill='#d9a441' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-7,-2 L7,-2 M0,-6 L0,6' stroke='#7e5a10' stroke-width='.8'/></g>")


def tezgah(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-14' y='-14' width='28' height='4' fill='#6b4a2b'/><path d='M-12,-10 L-12,8 M12,-10 L12,8' stroke='#6b4a2b' stroke-width='3'/>"
            + "".join(f"<path d='M{a},-10 L{a},4' stroke='#e9c23b' stroke-width='1'/>" for a in (-8, -4, 0, 4, 8)) + "<rect x='-10' y='0' width='20' height='5' fill='#c0563a'/></g>")


def fabrika(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><g class='iz-kipir'><circle cx='14' cy='-62' r='6' fill='#9aa4b8' fill-opacity='.7'/>"
            "<circle cx='22' cy='-71' r='8' fill='#9aa4b8' fill-opacity='.5'/></g><rect x='8' y='-56' width='12' height='40' fill='#8a5a44' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-34,4 L-34,-22 L-20,-32 L-20,-22 L-6,-32 L-6,-22 L8,-32 L8,-22 L34,-22 L34,4 Z' fill='#b0543c' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{a}' y='-14' width='8' height='8' fill='#ffd166'/>" for a in (-28, -14, 0, 14, 24)) + "</g>")


def ressam(x, y):
    return (kisi(x, y, "#2d6a4f", .9, "sapka")
            + f"<g transform='translate({x + 34} {y})'><path d='M-14,0 L0,-52 L14,0 M0,-52 L0,0' stroke='#6b4a2b' stroke-width='2' fill='none'/>"
            "<rect x='-20' y='-50' width='40' height='30' fill='#f4ecd4' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-14,-26 Q-6,-44 0,-26 Z' fill='#7fb3c2'/><circle cx='8' cy='-38' r='4' fill='#e9cfa8'/><path d='M4,-34 L4,-24 L12,-24 L12,-34 Z' fill='#c0563a'/></g>")


def fincan(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-8,-10 L8,-10 L6,0 L-6,0 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M8,-8 Q13,-6 8,-3' fill='none' stroke='#1b2340' stroke-width='1'/><ellipse cx='0' cy='1' rx='10' ry='2.2' fill='#f4f6fb' stroke='#1b2340' stroke-width='.8'/>"
            "<path d='M-2,-14 Q-4,-18 -1,-21 M3,-14 Q1,-18 4,-21' fill='none' stroke='#c9d3f2' stroke-width='1.2'/></g>")


# ---------- Bölüm 1: II. Mahmud ve Vaka-i Hayriye ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='II. Mahmud ve Vaka-i Hayriye'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='206' width='400' height='94' fill='#3a4a3a'/>"
    + bant("II. MAHMUD")
    + "<g id='mahmud'>" + kisi(60, 200, "#7d4fb0", 1.3) + yazi(60, 218, "II. Mahmud", boy=11) + "</g>"
    + lbl("e-1808", 60, 236, ["1808'de tahta çıktı"], boy=10.5, renk="#ffd166")
    + kutu("alan", 120, 34, 270, ["idari · askerî · sosyal · ekonomik", "alanlarda yenilikler"], renk="#ffd166", boy=10.5)
    + "<g id='yenile' class='iz-gizli'>" + bina(190, 196, 64, 40, "#8d8778", "#5c677d")
    + "<path d='M164,150 L216,192 M216,150 L164,192' stroke='#ff6b6b' stroke-width='3.5'/>" + yazi(190, 216, "bozulan kurum", "#ff9f9f", 10)
    + "<path d='M232,176 L262,176 M254,169 L264,176 L254,183' stroke='#ffd166' stroke-width='3' fill='none'/>"
    + bina(318, 196, 70, 46, "#f4ecd4", "#2f9e6e") + yazi(318, 216, "tamamen yeni", "#b8ffd6", 10) + "</g>"
    + "<g id='yenic' class='iz-gizli'>" + "".join(f"<g transform='rotate({r} {x} 196)'>" + kisi(x, 196, "#b0543c", .85, "kavuk") + "</g>"
                                                   for x, r in ((176, -10), (206, 8), (236, -6), (266, 10)))
    + "</g>"
    + "<g id='isyan' class='iz-gizli iz-kipir'>" + "".join(
        f"<path transform='translate({x} {y})' d='M-2,-9 L5,-1 L0,0 L3,9 L-5,0 L0,-1 Z' fill='#ff6b6b' stroke='#1b2340' stroke-width='.8'/>"
        for x, y in ((160, 140), (222, 130), (282, 142))) + yazi(222, 112, "sık sık isyan", "#ff9f9f", 10.5) + "</g>"
    + "<g id='kaldir' class='iz-gizli'><path d='M160,140 L284,206 M284,140 L160,206' stroke='#ff6b6b' stroke-width='4' stroke-linecap='round'/></g>"
    + kutu("vh", 120, 34, 270, ["1826 · Vaka-i Hayriye", "= Hayırlı Olay"], renk="#ffd166", boy=11)
    + "<g id='yeniordu' class='iz-gizli'>" + "".join(kisi(x, y, "#2b4c8c", .75, "kep") for y in (196, 232) for x in (186, 214, 242, 270, 298, 326)) + "</g>"
    + lbl("e-ordu", 256, 270, ["Asâkir-i Mansûre-i Muhammediye"], boy=10.5, renk="#b8ffd6")
    + "</svg>"
)

# ---------- Bölüm 2: Yönetimde yenilikler ----------
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Yönetimde yenilikler'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='176' width='400' height='124' fill='#3a4a3a'/>"
    + bant("YÖNETİMDE YENİLİKLER")
    + "<g id='divan'>" + bina(90, 172, 120, 60, "#8d8778", "#5c677d") + "".join(kisi(x, 166, "#6b5a8a", .55, "kavuk") for x in (52, 72, 92, 112, 132))
    + yazi(90, 192, "Divan", boy=11) + "</g>"
    + "<g id='divan-x' class='iz-gizli'><path d='M36,100 L144,180 M144,100 L36,180' stroke='#ff6b6b' stroke-width='3.5' stroke-linecap='round'/></g>"
    + "<g id='nazir' class='iz-gizli'>" + "".join(bina(x, 172, 40, 34, "#f4ecd4", c) for x, c in ((214, "#2f9e6e"), (262, "#4f7cff"), (310, "#c0563a"), (358, "#d9a441")))
    + yazi(286, 192, "nazırlıklar (bakanlıklar)", "#ffd166", 11) + "</g>"
    + "<g id='nufus' class='iz-gizli'><rect x='22' y='212' width='108' height='72' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#b8ffd6'/>"
    + "<rect x='32' y='228' width='22' height='28' fill='#f4ecd4' stroke='#1b2340'/><path d='M36,236 L50,236 M36,242 L50,242 M36,248 L46,248' stroke='#5c677d'/>"
    + kisi(72, 256, "#8a7f6a", .5) + kisi(88, 256, "#4f7cff", .5) + kisi(104, 256, "#8a7f6a", .5) + kisi(120, 256, "#c86bd6", .45)
    + yazi(76, 276, "ilk nüfus sayımı", "#b8ffd6", 10) + "</g>"
    + "<g id='posta' class='iz-gizli'><rect x='146' y='212' width='108' height='72' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#9fd8ff'/>"
    + "<rect x='180' y='226' width='40' height='26' fill='#f4ecd4' stroke='#1b2340'/><path d='M180,226 L200,242 L220,226' fill='none' stroke='#1b2340'/>"
    + yazi(200, 266, "posta teşkilatı", "#9fd8ff", 10) + yazi(200, 279, "karantina · sağlık", "#fff", 9.5) + "</g>"
    + "<g id='gazete' class='iz-gizli'><rect x='270' y='212' width='108' height='72' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#ffd166'/>"
    + "<rect x='300' y='222' width='48' height='34' fill='#f4ecd4' stroke='#1b2340'/><rect x='304' y='226' width='40' height='6' fill='#5c677d'/>"
    + "<path d='M304,238 L322,238 M304,244 L322,244 M304,250 L322,250 M326,238 L344,238 M326,244 L344,244 M326,250 L344,250' stroke='#9aa4b8'/>"
    + yazi(324, 268, "1831 · Takvim-i Vekayi", "#ffd166", 9.5) + yazi(324, 280, "ilk resmî gazete", "#fff", 9.5) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 3: Okullar ve günlük yaşam ----------
def okul(id_, x, ad, ne, renk):
    t = "".join(yazi(x, 80 + 11 * i, a, renk, 8.5) for i, a in enumerate(ad))
    return (f"<g id='{id_}' class='iz-gizli'><rect x='{x - 46}' y='30' width='92' height='86' rx='9' fill='#1b2340' fill-opacity='.9' stroke='{renk}'/>"
            + bina(x, 64, 40, 18, "#f4ecd4", renk, .9) + t + yazi(x, 80 + 11 * len(ad) + 2, ne, "#fff", 9.5) + "</g>")


S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Okullar ve günlük yaşam'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + bant("OKULLAR VE GÜNLÜK YAŞAM")
    + okul("o1", 52, ["Mekteb-i Maârif-i", "Adliyye"], "memur", "#b8ffd6")
    + okul("o2", 150, ["Cerrahhane ve", "Mekteb-i Tıbbiye"], "doktor", "#9fd8ff")
    + okul("o3", 248, ["Mekteb-i Harbiye"], "subay", "#ffd166")
    + okul("o4", 346, ["Muzıka-yi Hümâyun"], "askerî müzik", "#e6dcff")
    + "<g id='kiyafet' class='iz-gizli'>"
    + kisi(110, 268, "#6b5a8a", 1.6, "kavuk", id_="p-kavuk", tik=True)
    + kisi(200, 268, "#2d2d3a", 1.6, "fes", id_="p-fes", tik=True,
           ek="<path d='M-5,0 L-5,-10 M5,0 L5,-10' stroke='#1b2340' stroke-width='2'/><path d='M0,-24 L0,-8' stroke='#9aa4b8' stroke-width='1'/>")
    + kisi(290, 268, "#7a5c3a", 1.6, "sapka", id_="p-sapka", tik=True)
    + yazi(170, 140, "devlet görevlileri", "#c9d3f2", 10.5) + "</g>"
    + lbl("e-fes", 200, 290, ["fes · ceket · pantolon zorunlu"], boy=10.5, renk="#ffd166")
    + kutu("fiyat", 252, 124, 140, ["fiyat listeleri", "düzen ve güvenlik"], renk="#b8ffd6", boy=10)
    + "</svg>"
)

# ---------- Bölüm 4: Tanzimat Fermanı ----------
_alan4 = [("yönetim", 36), ("hukuk", 104), ("askerlik", 172), ("ekonomi", 240), ("toplum", 304)]
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Tanzimat Fermanı'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='206' width='400' height='94' fill='#3a4a3a'/>"
    + bant("TANZİMAT FERMANI · 1839")
    + "<g id='abd'>" + kisi(52, 196, "#7d4fb0", 1.2, "fes") + yazi(52, 214, "Abdülmecid", boy=10.5) + "</g>"
    + kutu("amac", 100, 34, 292, ["amaç: iç düzeni iyileştirmek", "Avrupa devletlerinin baskısını azaltmak"], renk="#ffd166", boy=10.5)
    + "<g id='ferman' class='iz-gizli'>" + ferman(170, 160, 1.9) + yazi(170, 214, "3 Kasım 1839", "#ffd166", 11) + "</g>"
    + "<g id='mrp' class='iz-gizli'>" + kisi(272, 196, "#2f6f9e", 1.1, "fes") + yazi(272, 214, "Mustafa Reşid Paşa", boy=9.5) + "</g>"
    + lbl("e-gul", 170, 232, ["Gülhane-i Hatt-ı Hümâyunu"], boy=10.5, renk="#fff")
    + "<g id='sinir' class='iz-gizli'><circle cx='52' cy='168' r='44' fill='none' stroke='#ff9f9f' stroke-width='2' stroke-dasharray='5 4'/>"
    + "<circle cx='52' cy='168' r='30' fill='none' stroke='#ffd166' stroke-width='2.5'/></g>"
    + kutu("sinir-k", 100, 34, 292, ["padişah ilk kez kendi yetkilerini", "kendi eliyle sınırladı"], renk="#ff9f9f", boy=10.5)
    + "<g id='halk' class='iz-gizli'>" + "".join(kisi(x, 288, c, .7) for x, c in ((300, "#8a7f6a"), (322, "#4f7cff"), (344, "#c86bd6"), (366, "#2f9e6e")))
    + "<path transform='translate(0 10)' d='M333,214 L351,220 L349,238 Q342,248 333,252 Q324,248 317,238 L315,220 Z' fill='#2f9e6e' stroke='#1b2340'/>"
    + "<path transform='translate(0 10)' d='M325,232 L331,238 L342,226' stroke='#fff' stroke-width='2.4' fill='none'/>" + yazi(340, 232, "temel hak ve güvenceler", "#b8ffd6", 9.5) + "</g>"
    + kutu("yeni", 100, 34, 292, ["Meclis-i Maârif-i Umûmiye: eğitim işleri", "özel gazeteler: Tercümân-ı Ahvâl"], renk="#9fd8ff", boy=10)
    + "<g id='alan4' class='iz-gizli'>" + "".join(
        f"<g><rect x='{x - 30}' y='256' width='60' height='24' rx='8' fill='#1b2340' fill-opacity='.9' stroke='#b8ffd6'/>" + yazi(x, 272, ad, "#fff", 9.5) + "</g>"
        for ad, x in _alan4) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 5: Sanayileşme çabaları ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sanayileşme çabaları'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='170' width='400' height='130' fill='#3a4a3a'/>"
    + bant("SANAYİLEŞME ÇABALARI")
    + "<g id='eski'>"
    + "".join(f"<g transform='translate({x} 236)'><rect x='-28' y='-36' width='56' height='40' fill='#e9dcb5' stroke='#1b2340'/>"
              f"<path d='M-32,-36 L0,-50 L32,-36 Z' fill='#c0563a' stroke='#1b2340'/></g>" for x in (220, 288, 356))
    + tezgah(220, 226, 1.1) + tezgah(288, 226, 1.1) + tezgah(356, 226, 1.1)
    + yazi(288, 262, "küçük atölyeler · el emeği", boy=10) + "</g>"
    + "<g id='kapali' class='iz-gizli'>" + "".join(f"<g transform='translate({x} 218)'><rect x='-24' y='-16' width='48' height='22' fill='#5c677d' stroke='#1b2340'/>"
                                                  + "".join(f"<path d='M-24,{yy} L24,{yy}' stroke='#3d4556' stroke-width='1.4'/>" for yy in (-10, -4, 2)) + "</g>"
                                                  for x in (220, 356)) + "</g>"
    + "<g id='avrupa'><rect x='0' y='96' width='120' height='74' fill='#2b5d8e'/>" + yazi(56, 116, "Avrupa malları", "#9fd8ff", 10.5) + "</g>"
    + "<path id='y-mal' d='M30,160 L250,160' fill='none' stroke='none'/>"
    + "<g id='mal' class='iz-gizli' transform='translate(30 160)'>" + "".join(koli(dx, -2, .9) for dx in (-14, 0, 14)) + koli(-7, -12, .9) + koli(7, -12, .9) + "</g>"
    + lbl("e-ucuz", 160, 146, ["seri üretilmiş · ucuz · bol"], boy=10.5, renk="#ffd166")
    + "<g id='fab' class='iz-gizli'>" + fabrika(90, 250, 1.3) + yazi(90, 272, "Osmanlı fabrikası", "#b8ffd6", 10.5) + "</g>"
    + kutu("model", 12, 34, 220, ["Batı'daki fabrikalaşma modeli", "örnek alındı"], renk="#b8ffd6", boy=10.5)
    + kutu("mektep", 196, 34, 196, ["sanayi mektepleri: terzilik,", "dokumacılık, demircilik, deri"], renk="#9fd8ff", boy=10)
    + kutu("urun", 196, 34, 196, ["fabrikalar: tekstil · cam", "çini · kâğıt · fişek"], renk="#ffd166", boy=10.5)
    + "<g id='engel' class='iz-gizli'>" + "".join(
        f"<g><rect x='{x}' y='{y}' width='164' height='22' rx='7' fill='#4a1f2a' stroke='#ff9f9f'/>" + yazi(x + 82, y + 15, t, "#ff9f9f", 10) + "</g>"
        for (x, y), t in (((220, 132), "sermaye eksik"), ((220, 160), "teknoloji eksik"), ((220, 188), "nitelikli iş gücü eksik"), ((220, 216), "ulaşım ağları yetersiz")))
    + "</g>"
    + "</svg>"
)

# ---------- Bölüm 6: Türk Modası ----------
def belvedere(x, y, s=1.5):
    kubbe = lambda cx, cy, r: (f"<path d='M{cx - r},{cy} Q{cx - r},{cy - r * 1.4} {cx},{cy - r * 1.6} Q{cx + r},{cy - r * 1.4} {cx + r},{cy} Z' fill='#5c8f9e' stroke='#1b2340'/>"
                               f"<path d='M{cx},{cy - r * 1.6} L{cx},{cy - r * 2.1}' stroke='#c99a06' stroke-width='1.5'/>")
    cadir = lambda cx, cy, w: f"<path d='M{cx - w},{cy} Q{cx - w * .3},{cy - 8} {cx},{cy - 22} Q{cx + w * .3},{cy - 8} {cx + w},{cy} Z' fill='#7fb3c2' stroke='#1b2340'/>"
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-90' y='-40' width='180' height='40' fill='#f4ecd4' stroke='#1b2340'/>"
            + "".join(f"<path d='M{a - 6},0 L{a - 6},-20 Q{a},-30 {a + 6},-20 L{a + 6},0' fill='#c9d3f2' stroke='#1b2340' stroke-width='.8'/>" for a in (-70, -46, -22, 22, 46, 70))
            + "<g id='catilar'>" + cadir(-55, -40, 34) + cadir(55, -40, 34) + "</g>"
            + "<g id='kubbeler'>" + kubbe(-90, -40, 12) + kubbe(90, -40, 12) + kubbe(0, -40, 20) + "</g></g>")


S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Türk Modası'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + "<g id='ressam' class='iz-gizli'>" + ressam(40, 220) + yazi(56, 238, "Avrupalı ressam", boy=9.5) + "</g>"
    + "<g id='oda' class='iz-gizli'><rect x='132' y='122' width='100' height='96' fill='#e9dcb5' stroke='#1b2340'/>"
    + "".join(f"<rect x='{x}' y='{y}' width='14' height='14' fill='#2b6f8e' stroke='#9fd8ff' stroke-width='.8'/><circle cx='{x + 7}' cy='{y + 7}' r='3' fill='#e8455a'/>"
              for x in (138, 156, 174, 192, 210) for y in (128, 146))
    + "<rect x='146' y='196' width='72' height='18' fill='#b0543c' stroke='#ffd166'/><path d='M150,205 L214,205' stroke='#ffd166' stroke-dasharray='3 3'/>"
    + yazi(182, 238, "çini · halı · desen", boy=9.5) + "</g>"
    + "<g id='kiyafet' class='iz-gizli'>" + kisi(262, 220, "#c0563a", 1.0, ek="<path d='M-11,0 L-6,-24 L6,-24 L11,0' fill='none' stroke='#ffd166' stroke-width='1.6'/>")
    + yazi(262, 238, "Türk kıyafeti", boy=9.5) + "</g>"
    + "<g id='kahve' class='iz-gizli'><rect x='296' y='154' width='96' height='64' rx='8' fill='#1b2340' fill-opacity='.9' stroke='#d9a441'/>"
    + fincan(320, 196, 1.3) + fincan(352, 200, 1.0) + kisi(376, 214, "#2d6a4f", .55, "sapka") + yazi(344, 238, "kahve kültürü", "#d9a441", 9.5) + "</g>"
    + "<g id='belv' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + belvedere(200, 226) + yazi(200, 246, "Belvedere Sarayı · Viyana", "#ffd166", 11) + "</g>"
    + kutu("ilgi", 12, 34, 230, ["18. yüzyıl: Avrupa'da", "Osmanlı'ya ilgi arttı"], renk="#ffd166", boy=10.5)
    + kutu("tm", 12, 34, 230, ["Türk Modası", "sanat ve kültür akımı"], renk="#ffd166", boy=11)
    + kutu("mimari", 12, 34, 260, ["mimaride: kubbeler · minare benzeri", "kuleler · sivri kemerler"], renk="#b8ffd6", boy=10)
    + lbl("e-cadir", 200, 94, ["çatılar ← Türk çadırları"], boy=11, renk="#fff")
    + lbl("y-migfer", 200, 278, ["kubbeler ← Türk askerlerinin miğferleri"], boy=10.5, renk="#fff")
    + bant("AVRUPA'DA TÜRK MODASI")
    + "</svg>"
)

IZLE = {
    "baslik": "II. Mahmud, Tanzimat, Sanayileşme ve Türk Modası",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "Divan kaldırıldı, {nazırlıklar|medreseler} kuruldu; 1831'de Takvim-i Vekayi çıktı."},
            {"i": 3, "c": "3 Kasım 1839 Tanzimat Fermanı: padişah kendi yetkilerini {sınırladı|artırdı}."}],
    "bolumler": [
        {
            "baslik": "II. Mahmud ve Vaka-i Hayriye",
            "sahne": S1,
            "adimlar": [
                {"s": "Sultan II. Mahmud 1808'de tahta çıktı.",
                 "ac": ["e-1808"], "vurgu": ["mahmud"], "isaret": "mahmud"},
                {"s": "Devleti yeniden güçlendirmek ve çağın gelişmelerine ayak uydurmak istedi. Bunun için idari, askerî, sosyal ve ekonomik alanlarda yenilikler yaptı.",
                 "ac": ["alan"], "vurgu": ["alan"], "isaret": "alan"},
                {"s": "Bozulan kurumları tamamen yenilemeyi tercih etti.",
                 "ac": ["yenile"], "vurgu": ["yenile"], "isaret": "yenile"},
                {"s": "II. Mahmud tahta çıktığında devletin düzeni bozulmuştu; yeniçeriler sık sık isyan eder hâle gelmişti.",
                 "kapa": ["alan", "yenile", "e-1808"], "ac": ["yenic", "isyan"], "vurgu": ["yenic"], "isaret": "isyan"},
                {"s": "1826'da II. Mahmud Yeniçeri Ocağı'nı kaldırdı. Bu olaya Vaka-i Hayriye, yani Hayırlı Olay denir.",
                 "kapa": ["isyan"], "ac": ["kaldir", "vh"], "vurgu": ["vh"], "isaret": "vh"},
                {"s": "Yeniçerilerin yerine Asâkir-i Mansûre-i Muhammediye adlı yeni bir ordu kuruldu. Bu ordu çağın koşullarına uygun ve düzenliydi.",
                 "kapa": ["yenic", "kaldir"], "ac": ["yeniordu", "e-ordu"], "vurgu": ["yeniordu"], "isaret": "yeniordu"},
                {"s": "Akılda kalsın: II. Mahmud 1826'da Yeniçeri Ocağı'nı kaldırdı; buna Vaka-i Hayriye denir.",
                 "vurgu": ["vh"], "isaret": "vh"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 3, "soru": "Sık sık isyan edenler kimlerdi? Dokun.", "hedef": "yenic", "dokun": ["yenic", "mahmud"], "gizle": ["isyan"]},
            "sor": {"soru": "Yeniçerilerin yerine kurulan Asâkir-i Mansûre-i Muhammediye nasıl bir orduydu?",
                    "secenekler": ["Yalnız denizde savaşan bir ordu", "Çağın koşullarına uygun, yeni ve düzenli bir ordu"], "dogru": 1,
                    "ipucu": "Yeniçerilerin yerine kurulan ordudan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Yönetimde yenilikler",
            "sahne": S2,
            "adimlar": [
                {"s": "II. Mahmud döneminde yönetim alanında da önemli yenilikler yapıldı.",
                 "vurgu": ["divan"], "isaret": "divan"},
                {"s": "Divan teşkilatı kaldırıldı, yerine nazırlıklar, yani bakanlıklar kuruldu.",
                 "ac": ["divan-x", "nazir"], "vurgu": ["nazir"], "isaret": "nazir"},
                {"s": "Böylece devlet işleri bölümlere ayrıldı ve daha düzenli yürütülmeye başlandı.",
                 "kapa": ["divan", "divan-x"], "vurgu": ["nazir"], "isaret": "nazir"},
                {"s": "Bu dönemde ilk kez nüfus sayımı yapıldı.",
                 "ac": ["nufus"], "vurgu": ["nufus"], "isaret": "nufus"},
                {"s": "Posta teşkilatı kuruldu; karantina ve sağlık hizmetleri düzenlendi.",
                 "ac": ["posta"], "vurgu": ["posta"], "isaret": "posta"},
                {"s": "1831'de Takvim-i Vekayi adlı ilk resmî gazete çıkarıldı ve devlet kararları halka duyuruldu.",
                 "ac": ["gazete"], "vurgu": ["gazete"], "isaret": "gazete"},
                {"s": "Akılda kalsın: Divan'ın yerini nazırlıklar aldı; ilk resmî gazete Takvim-i Vekayi'dir.",
                 "vurgu": ["nazir", "gazete"], "isaret": "gazete"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 4, "soru": "Ülkede kaç kişi yaşadığını öğrenmek için ne yapıldı? Dokun.", "hedef": "nufus", "dokun": ["nufus", "posta", "nazir"]},
            "sor": {"soru": "Divan yerine nazırlıklar kurulunca devlet işleri nasıl yürütüldü?",
                    "secenekler": ["Bölümlere ayrıldı, daha düzenli yürütüldü", "Hepsi tek bir mecliste toplandı"], "dogru": 0,
                    "ipucu": "Nazırlıklar kurulduktan sonra devlet işlerinin nasıl yürüdüğünden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Okullar ve günlük yaşam",
            "sahne": S3,
            "adimlar": [
                {"s": "Eğitim alanında devlet memuru yetiştirmek için Mekteb-i Maârif-i Adliyye açıldı.",
                 "ac": ["o1"], "vurgu": ["o1"], "isaret": "o1"},
                {"s": "Doktor yetiştirmek için Cerrahhane ve Mekteb-i Tıbbiye açıldı.",
                 "ac": ["o2"], "vurgu": ["o2"], "isaret": "o2"},
                {"s": "Subay yetiştirmek için Mekteb-i Harbiye, askerî müzik eğitimi için Muzıka-yi Hümâyun kuruldu.",
                 "ac": ["o3", "o4"], "vurgu": ["o3", "o4"], "isaret": "o3"},
                {"s": "Bu dönemde günlük yaşamda da bazı değişiklikler yapıldı.",
                 "ac": ["kiyafet"], "isaret": "kiyafet"},
                {"s": "Devlet görevlileri için fes, ceket ve pantolon gibi kıyafetler zorunlu hâle getirildi.",
                 "ac": ["e-fes"], "vurgu": ["p-fes"], "isaret": "p-fes"},
                {"s": "Halkın ihtiyaçları için fiyat listeleri hazırlandı; şehirlerde düzen ve güvenlik ön planda tutuldu.",
                 "ac": ["fiyat"], "vurgu": ["fiyat"], "isaret": "fiyat"},
                {"s": "Akılda kalsın: II. Mahmud memur, doktor ve subay yetiştirmek için okullar açtı.",
                 "kapa": ["fiyat", "e-fes"], "vurgu": ["o1", "o2", "o3"], "isaret": "o2"},
            ],
            "ozet": [0, 2, 4],
            "ara": {"sonra": 3, "soru": "Devlet dairesinde çalışacaklar hangi okulda yetişti? Dokun.", "hedef": "o1", "dokun": ["o1", "o2", "o3", "o4"]},
            "sor": {"soru": "II. Mahmud Dönemi'nde devlet görevlileri için zorunlu olan kıyafeti giyen görevliye dokun.",
                    "hedef": "p-fes", "ad": "Fes, ceket ve pantolon giyen görevli",
                    "ipucu": "Devlet görevlilerinin kıyafetinden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Tanzimat Fermanı",
            "sahne": S4,
            "adimlar": [
                {"s": "II. Mahmud'un ölümünden sonra oğlu Sultan Abdülmecid zamanında da yeniliklere devam edildi.",
                 "vurgu": ["abd"], "isaret": "abd"},
                {"s": "Amaç, devletin iç düzenini iyileştirmek ve Avrupa devletlerinin baskısını azaltmaktı.",
                 "ac": ["amac"], "vurgu": ["amac"], "isaret": "amac"},
                {"s": "3 Kasım 1839'da Mustafa Reşid Paşa'nın hazırladığı Tanzimat Fermanı ilan edildi.",
                 "ac": ["ferman", "mrp"], "vurgu": ["ferman"], "isaret": "ferman"},
                {"s": "Fermanın diğer adı Gülhane-i Hatt-ı Hümâyunu'dur. Yönetim, hukuk, askerlik, ekonomi ve toplum hayatında önemli yenilikler yapıldı.",
                 "ac": ["e-gul", "alan4"], "isaret": "e-gul"},
                {"s": "Bu fermanla padişah ilk kez kendi yetkilerini kendi eliyle sınırladı.",
                 "kapa": ["amac", "e-gul", "alan4"], "ac": ["sinir", "sinir-k"], "vurgu": ["sinir-k"], "isaret": "sinir"},
                {"s": "Devlet, halkına bazı temel hak ve güvenceler sağlamayı kabul etti. Böylece halkın devlete güveni ve bağlılığı artırılmak istendi.",
                 "ac": ["halk"], "vurgu": ["halk"], "isaret": "halk"},
                {"s": "Eğitim işlerini düzenlemek için Meclis-i Maârif-i Umûmiye kuruldu; Tercümân-ı Ahvâl gibi özel gazeteler yayımlandı.",
                 "kapa": ["sinir-k", "sinir"], "ac": ["yeni"], "vurgu": ["yeni"], "isaret": "yeni"},
                {"s": "Akılda kalsın: Tanzimat Fermanı 1839'da ilan edildi; padişah kendi yetkilerini sınırladı.",
                 "kapa": ["yeni"], "vurgu": ["ferman"], "isaret": "ferman"},
            ],
            "ozet": [1, 2, 4],
            "ara": {"sonra": 4, "soru": "Yetkilerini sınırlayan padişah hangisi? Dokun.", "hedef": "abd", "dokun": ["abd", "mrp"], "gizle": ["sinir", "sinir-k"]},
            "sor": {"soru": "Devlet, halkına temel hak ve güvenceler sağlayarak neyi artırmak istedi?",
                    "secenekler": ["Halktan alınan vergileri", "Halkın devlete olan güvenini ve bağlılığını"], "dogru": 1,
                    "ipucu": "Temel hak ve güvencelerden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Sanayileşme çabaları",
            "sahne": S5,
            "adimlar": [
                {"s": "Osmanlı ekonomisi uzun yıllar tarıma ve küçük atölyelerdeki el emeğine dayanıyordu.",
                 "vurgu": ["eski"], "isaret": "eski"},
                {"s": "Avrupa fabrikalarında seri üretilen ucuz ve bol mallar Osmanlı pazarlarına girmeye başladı.",
                 "ac": ["mal", "e-ucuz"], "yol": {"n": "mal", "p": ["y-mal"]}, "sure": 4500, "isaret": "mal"},
                {"s": "El tezgâhlarıyla üretim yapan esnaf bu mallarla rekabet edemedi ve zamanla atölyelerini kapattı.",
                 "kapa": ["e-ucuz"], "ac": ["kapali"], "vurgu": ["kapali"], "isaret": "kapali"},
                {"s": "Bunun üzerine Osmanlı, Batı'daki fabrikalaşma modelini örnek alarak sanayileşme çabalarını artırdı.",
                 "ac": ["fab", "model"], "vurgu": ["fab"], "isaret": "fab"},
                {"s": "Sanayi mektepleri açıldı; terzilik, dokumacılık, demircilik ve deri işleri öğretildi.",
                 "kapa": ["model"], "ac": ["mektep"], "vurgu": ["mektep"], "isaret": "mektep"},
                {"s": "Tekstil, cam, çini, kâğıt ve fişek gibi mallar üretmek için fabrikalar kuruldu.",
                 "kapa": ["mektep"], "ac": ["urun"], "vurgu": ["urun"], "isaret": "urun"},
                {"s": "Ancak sermaye, teknoloji ve nitelikli iş gücü eksikliği ile ulaşım ağlarının yetersizliği tam başarıyı engelledi.",
                 "kapa": ["eski", "kapali", "mal", "avrupa"], "ac": ["engel"], "vurgu": ["engel"], "isaret": "engel"},
                {"s": "Akılda kalsın: Osmanlı fabrikalar kurdu ama sanayileşme tam başarıya ulaşamadı.",
                 "vurgu": ["fab", "engel"], "isaret": "fab"},
            ],
            "ozet": [1, 3, 6],
            "ara": {"sonra": 3, "soru": "Batı örnek alınarak kurulan hangisi? Dokun.", "hedef": "fab", "dokun": ["fab", "eski"], "es": {"kapali": "eski"}, "gizle": ["model"]},
            "sor": {"soru": "Osmanlı esnafı atölyelerini neden kapatmak zorunda kaldı?",
                    "secenekler": ["Ucuz Avrupa mallarıyla rekabet edemediği için", "Devlet atölyeleri yasakladığı için"], "dogru": 0,
                    "ipucu": "El tezgâhlarıyla çalışan esnaftan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Türk Modası",
            "sahne": S6,
            "adimlar": [
                {"s": "On sekizinci yüzyılda Avrupa'da Osmanlı Devleti'ne duyulan ilgi artmaya başladı.",
                 "ac": ["ilgi"], "vurgu": ["ilgi"], "isaret": "ilgi"},
                {"s": "Bu ilgi sonucunda Avrupa'da Türk Modası adı verilen bir sanat ve kültür akımı ortaya çıktı.",
                 "kapa": ["ilgi"], "ac": ["tm"], "vurgu": ["tm"], "isaret": "tm"},
                {"s": "Avrupalı ressamlar Osmanlı'daki günlük yaşamı ve saray kültürünü tablolarına işledi.",
                 "ac": ["ressam"], "vurgu": ["ressam"], "isaret": "ressam"},
                {"s": "Avrupa'da saray odaları Osmanlı çinileri, halıları ve desenleriyle süslendi; Türk kıyafetleri moda oldu.",
                 "ac": ["oda", "kiyafet"], "vurgu": ["oda"], "isaret": "oda"},
                {"s": "Osmanlı'nın kahve kültürü de Avrupa'ya yayıldı. Kahve içilen mekânlar, halkın bir araya geldiği sosyal alanlar hâline geldi.",
                 "ac": ["kahve"], "vurgu": ["kahve"], "isaret": "kahve"},
                {"s": "Türk akımı mimaride de etkili oldu. Yapılarda kubbeler, minare benzeri kuleler ve sivri kemerler kullanıldı.",
                 "kapa": ["tm"], "ac": ["belv", "mimari"], "isaret": "belv"},
                {"s": "Viyana'daki Belvedere Sarayı buna güzel bir örnektir. Çatılarının Türk çadırlarından esinlendiği bilinir.",
                 "kapa": ["mimari"], "ac": ["e-cadir"], "vurgu": ["catilar"], "isaret": "catilar"},
                {"s": "Kubbelerinin ise Türk askerlerinin miğferlerinden esinlenerek yapıldığı bilinmektedir.",
                 "kapa": ["e-cadir"], "ac": ["y-migfer"], "vurgu": ["kubbeler"], "isaret": "kubbeler"},
                {"s": "Akılda kalsın: Türk Modası, Osmanlı kültürünün Avrupa'yı da etkilediğini gösterir.",
                 "kapa": ["y-migfer"], "ac": ["tm"], "vurgu": ["tm"], "isaret": "tm"},
            ],
            "ozet": [1, 4, 6],
            "ara": {"sonra": 4, "soru": "Türk tarzında süslenen saray odası hangisi? Dokun.", "hedef": "oda", "dokun": ["oda", "ressam", "kahve", "kiyafet"]},
            "sor": {"soru": "Belvedere Sarayı'nın kubbeleri neyden esinlenerek yapıldı?",
                    "secenekler": ["Kale kulelerinden", "Türk askerlerinin miğferlerinden"], "dogru": 1,
                    "ipucu": "Sarayın kubbelerinden söz eden cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "II. Mahmud": {"bolum": 0, "kadar": 3, "vurgu": ["mahmud", "yenile"], "klip": [0, 3]},
        "Vaka-i Hayriye": {"bolum": 0, "kadar": 6, "vurgu": ["vh", "yeniordu"], "klip": [3, 6]},
        "Nazırlıklar": {"bolum": 1, "kadar": 3, "vurgu": ["nazir"], "klip": [0, 3]},
        "Takvim-i Vekayi": {"bolum": 1, "kadar": 6, "vurgu": ["gazete"], "klip": [5, 6]},
        "Tanzimat Fermanı": {"bolum": 3, "kadar": 5, "vurgu": ["ferman", "sinir-k"], "klip": [0, 7]},
        "Sanayileşme Çabaları": {"bolum": 4, "kadar": 7, "vurgu": ["fab", "engel"], "klip": [1, 7]},
        "Türk Modası": {"bolum": 5, "kadar": 5, "vurgu": ["tm", "kahve"], "klip": [0, 8]},
    },
}
