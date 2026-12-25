# Sosyal u3k11 — Osmanlı'da Eğitim ve Hukuk · İzle verisi (kitap s. 142–145)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 142: eğitim toplum ve devletin ihtiyaçlarına göre düzenlendi; ilk dönemlerde sıbyan mektepleri ve medreseler; sonra Enderun; zamanla askerî
#          alanda Avrupa tarzı okullar, azınlık ve yabancı okulları. Kaynak B: sıbyan mektebinde okuma-yazma, basit dinî bilgiler ve Kur'an; düzenli
#          program ve belli süre yok; Müslüman çocukları; 5-6 yaşında başlar, 3-4 yıl; 8-9 yaşına kadar kızlar da; öğrendiğini uygulamak önemli,
#          gündelik bilgi. Medrese: üst düzey; dinî ilimler + matematik, astronomi, mantık, felsefe, tıp; kadı, müderris, din görevlisi, yönetici.
#          Enderun: sınırlar genişledikçe idari, askerî, mali alanlarda yetişmiş insan gücü ihtiyacı; saray içinde; üst düzey yöneticiler; başarılı
#          öğrenciler devlet görevlisi, komutan, yönetici. XVIII. yüzyıldan itibaren Batı tarzı okullar; yabancı dil ve fen bilimleri; askerî
#          eksiklikler için Mühendishane-i Bahri-i Hümayun (Deniz Mühendislik Okulu), Mühendishane-i Berri-i Hümayun (Kara Mühendislik Okulu).
#   s. 143: II. Mahmud döneminde ilköğretimin zorunlu olması için ilk çalışmalar; rüştiye (ortaokul), idadî (lise); Darülfünun (İstanbul Üniversitesi)
#          ilk üniversite sayılır; kız ve erkek öğretmen okulları; Darüşşafaka (kimsesiz çocuklar); Sanayi-i Nefise Mektebi (Güzel Sanatlar Okulu,
#          Cumhuriyet'te de sürdü). Mesleki eğitim: başlangıçta lonca teşkilatları; Tanzimat sonrası modern meslek okulları: Telgraf Mektebi (iletişim),
#          Eczacı Mektebi, Kaptan ve Çarkçı Yüksek Deniz Mektebi (sağlık ve denizcilik), Mekteb-i Hukuk-ı Şâhâne (hâkim), Mekteb-i Sanayi (sanayi, teknik).
#   s. 144: adalet devletin en temel görevi; "Adalet mülkün temelidir."; Şer'i Hukuk (İslam dininin kuralları), Örfi Hukuk (padişahların kuralları ve
#          geleneksel uygulamalar); kadılar; Müslüman ve gayrimüslim tebaaya inançlarına göre adaletli davranılması esas. Kaynak C (İnalcık): kanun ferman
#          şeklinde; kanunname; kanunnameler devlet işlerinin düzenli yürütülmesini sağladı; şeyhülislam, kazasker, nişancı da yer aldı. XVIII. yüzyılda
#          modern düzenlemeler; Ahmet Cevdet Paşa öncülüğünde Mecelle, İslam dünyasının medeni kanun niteliğindeki ilk hukuk metni; II. Abdülhamit
#          Dönemi'nde Kanun-ı Esasi, ilk anayasal düzen, halkın hakları güvence altına alındı.
#   s. 145: Kaynak Ç: Mecelle Madde 8 "Berâet-i zimmet asıldır." (Asıl olan üzerinde bir hak olmamaktır, suçsuzluktur.)
# Bilerek alınmayanlar: s. 143 benzerlik-farklılık tablosu, s. 145 kelime bulutu etkinliği ve Mecelle'nin diğer maddeleri, İnalcık alıntısının sözü.
# Kitap dışı basitleştirmeler:
#   Hoca, öğrenci, kadı, padişah yüzsüz simge figür; tuğra, mühür, sancak yok. Okul ve saray çizimleri şematik. Okul simgeleri (gemi, şişe, telgraf
#   direği, terazi, çark) yalnız resimde. Anlatımda "XVIII. yüzyıl" → "On sekizinci yüzyıl".

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})


def yazi(x, y, s, renk="#fff", boy=10, anc="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700' stroke='#1b2340' stroke-width='3' "
            f"paint-order='stroke' stroke-linejoin='round'>{s}</text>")


def oturan(x, y, renk, s=1.0, bas="#e9cfa8", ort=None):
    """Yerde bağdaş kurmuş yüzsüz öğrenci (taban x, y). ort: başörtüsü rengi."""
    o = f"<path d='M-7,-26 Q0,-36 7,-26 L7,-20 L-7,-20 Z' fill='{ort}'/>" if ort else ""
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-14,0 Q-12,-8 0,-8 Q12,-8 14,0 Z' fill='{renk}' stroke='#1b2340' stroke-width='.8'/>"
            f"<path d='M-8,-6 Q-9,-18 0,-19 Q9,-18 8,-6 Z' fill='{renk}' stroke='#1b2340' stroke-width='.8'/><circle cy='-24' r='5.5' fill='{bas}' stroke='#1b2340' stroke-width='.8'/>{o}</g>")


def rahle(x, y, s=1.0):
    return f"<g transform='translate({x} {y}) scale({s})'><path d='M-8,0 L8,-8 M-8,-8 L8,0' stroke='#6b4a2b' stroke-width='2'/><path d='M-9,-9 L0,-5 L9,-9 L9,-12 L0,-8 L-9,-12 Z' fill='#f4ecd4' stroke='#1b2340' stroke-width='.6'/></g>"


def kart(id_, x, y, w, h, renk, ic, satirlar, gizli=True):
    c = " class='iz-gizli'" if gizli else ""
    t = "".join(yazi(x + w / 2, y + h - 8 - 11 * (len(satirlar) - 1 - i), s_, renk if i == 0 else "#fff", 8.5) for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}'{c}><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='9' fill='#1b2340' fill-opacity='.9' stroke='{renk}'/>{ic}{t}</g>"


def okulbina(x, y, w, h, cati="#7d8bb8", renk="#e9dcb5", s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='{-w / 2}' y='{-h}' width='{w}' height='{h}' fill='{renk}' stroke='#1b2340'/>"
            f"<path d='M{-w / 2 - 5},{-h} L0,{-h - 14} L{w / 2 + 5},{-h} Z' fill='{cati}' stroke='#1b2340'/>"
            + "".join(f"<rect x='{a - 3}' y='{-h + 7}' width='6' height='9' fill='#5c677d'/>" for a in range(int(-w / 2) + 8, int(w / 2) - 4, 12)) + "</g>")


# ---------- Bölüm 1: Sıbyan mektebi ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sıbyan mektebi'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#6b4a2b'/>"
    + "<rect y='226' width='400' height='74' fill='#b0543c' fill-opacity='.35'/>"
    + kutu("ihtiyac", 60, 34, 280, ["eğitim: toplumun ve devletin", "ihtiyaçlarına göre düzenlendi"], renk="#ffd166", boy=10.5)
    + "<g id='sira' class='iz-gizli'>" + "".join(
        f"<g><rect x='{x}' y='92' width='86' height='40' rx='8' fill='#1b2340' fill-opacity='.9' stroke='{c}'/>" + yazi(x + 43, 108, a, c, 9) + yazi(x + 43, 122, b, "#fff", 8.5) + "</g>"
        + (f"<path d='M{x + 88},112 L{x + 96},112' stroke='#9fb0ff' stroke-width='2'/>" if x < 300 else "")
        for x, a, b, c in ((12, "sıbyan mektebi", "ve medrese", "#b8ffd6"), (110, "Enderun", "Mektebi", "#ffd166"), (208, "Avrupa tarzı", "askerî okullar", "#9fd8ff"),
                           (306, "azınlık ve", "yabancı okullar", "#e6dcff"))) + "</g>"
    + "<g id='sinif' class='iz-gizli'>"
    + "<g id='hoca'>" + kisi(72, 236, "#2d6a4f", 1.3, "kavuk") + "</g>"
    + "".join(oturan(x, 262, c) + rahle(x, 272) for x, c in ((150, "#4f7cff"), (196, "#c0563a"), (288, "#8a5a44")))
    + "<g id='kiz'>" + oturan(242, 262, "#c86bd6", ort="#e6dcff") + rahle(242, 272) + "</g>"
    + "</g>"
    + kutu("ders", 130, 34, 258, ["okuma-yazma · basit dinî bilgiler", "Kur'an"], renk="#b8ffd6", boy=10.5)
    + kutu("yas", 130, 34, 258, ["5-6 yaşında başlar", "3-4 yıl kadar eğitim"], renk="#ffd166", boy=11)
    + kutu("kizk", 130, 34, 258, ["8-9 yaşına kadar", "kızlar da eğitim görürdü"], renk="#e6dcff", boy=10.5)
    + kutu("program", 130, 34, 258, ["düzenli program ve", "belli bir süre yoktu"], renk="#9fd8ff", boy=10.5)
    + kutu("uygula", 130, 34, 258, ["öğrendiğini uygulamak önemli:", "günlük hayatı kolaylaştıran bilgi"], renk="#b8ffd6", boy=10)
    + bant("SIBYAN MEKTEBİ")
    + "</svg>"
)

# ---------- Bölüm 2: Medrese ve Enderun ----------
def medrese(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-46' y='-44' width='92' height='44' fill='#e9dcb5' stroke='#1b2340'/>"
            + "".join(f"<path d='M{a - 6},0 L{a - 6},-20 Q{a},-29 {a + 6},-20 L{a + 6},0' fill='#c9d3f2' stroke='#1b2340' stroke-width='.8'/>" for a in (-32, -16, 0, 16, 32))
            + "".join(f"<path d='M{a - 7},-44 Q{a},-55 {a + 7},-44 Z' fill='#9aa4b8' stroke='#1b2340' stroke-width='.8'/>" for a in (-32, -16, 0, 16, 32))
            + "<path d='M-16,-55 Q-16,-76 0,-78 Q16,-76 16,-55 Z' fill='#7fb3c2' stroke='#1b2340'/></g>")


def saray(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-54' y='-40' width='108' height='40' fill='#d8c99c' stroke='#1b2340'/>"
            + "".join(f"<rect x='{a - 4}' y='-46' width='8' height='6' fill='#d8c99c' stroke='#1b2340' stroke-width='.6'/>" for a in range(-48, 54, 14))
            + "<rect x='-14' y='-58' width='12' height='58' fill='#e9dcb5' stroke='#1b2340'/><rect x='2' y='-58' width='12' height='58' fill='#e9dcb5' stroke='#1b2340'/>"
            + "<path d='M-16,-58 L-8,-72 L0,-58 Z M0,-58 L8,-72 L16,-58 Z' fill='#7d8bb8' stroke='#1b2340'/>"
            + "<path d='M-6,0 L-6,-14 Q0,-22 6,-14 L6,0 Z' fill='#6b4a2b'/>"
            + okulbina(34, -40, 30, 18, "#c0563a", "#f4ecd4", .9) + okulbina(-34, -40, 30, 18, "#c0563a", "#f4ecd4", .9) + "</g>")


S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Medrese ve Enderun'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='226' width='400' height='74' fill='#3a4a3a'/>"
    + "<g id='b-sib' data-tik='1'><rect x='34' y='160' width='76' height='72' fill='#000' fill-opacity='0'/>" + okulbina(72, 226, 46, 30, "#7d8bb8", "#e9dcb5") + "</g>"
    + lbl("l-sib", 72, 246, ["sıbyan mektebi"], boy=10)
    + "<g id='b-med' data-tik='1'><rect x='146' y='140' width='108' height='92' fill='#000' fill-opacity='0'/>" + medrese(200, 226) + "</g>"
    + lbl("l-med", 200, 246, ["medrese"], boy=10.5)
    + "<g id='b-end' data-tik='1'><rect x='272' y='150' width='118' height='82' fill='#000' fill-opacity='0'/>" + saray(330, 226) + "</g>"
    + lbl("l-end", 330, 246, ["Enderun (saray içinde)"], boy=10)
    + kutu("ust", 12, 34, 260, ["medrese: daha üst düzey eğitim"], renk="#ffd166", boy=11)
    + kutu("dersler", 12, 34, 300, ["dinî ilimler + matematik · astronomi", "mantık · felsefe · tıp"], renk="#b8ffd6", boy=10.5)
    + kutu("yetis", 12, 34, 300, ["kadı · müderris · din görevlisi", "yönetici yetiştirdi"], renk="#9fd8ff", boy=10.5)
    + kutu("ihtiyac", 12, 34, 300, ["sınırlar genişledi → idari, askerî ve mali", "alanlarda yetişmiş insan gerekti"], renk="#ffd166", boy=10)
    + kutu("end-k", 12, 34, 300, ["Enderun: üst düzey yöneticiler", "başarılılar → devlet görevlisi, komutan"], renk="#e6dcff", boy=10)
    + bant("MEDRESE VE ENDERUN")
    + "</svg>"
)

# ---------- Bölüm 3: Batı tarzı okullar ve yeni okullar ----------
_basamak = [("ilk", "ilköğretim", "zorunlu olsun"), ("rus", "rüştiye", "ortaokul"), ("ida", "idadî", "lise"), ("dar", "Darülfünun", "ilk üniversite")]
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Batı tarzı okullar ve yeni okullar'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + kutu("bati", 12, 34, 280, ["On sekizinci yüzyıl: Avrupa'daki", "gelişmeler → Batı tarzı okullar"], renk="#ffd166", boy=10.5)
    + kutu("dil", 12, 34, 280, ["dinî eğitimin yanında:", "yabancı dil · fen bilimleri"], renk="#b8ffd6", boy=10.5)
    + "<g id='muh' class='iz-gizli'>"
    + kart("m-bahri", 20, 104, 170, 120, "#9fd8ff", gemi(105, 150, 2.2), ["Mühendishane-i Bahri-i Hümayun", "Deniz Mühendislik Okulu"], gizli=False)
    + kart("m-berri", 210, 104, 170, 120, "#ffd166",
           "<g transform='translate(295 150)'><rect x='-26' y='-6' width='40' height='12' rx='5' fill='#5c677d' stroke='#1b2340'/><circle cx='-4' cy='10' r='9' fill='#6b4a2b' stroke='#1b2340'/>"
           "<circle cx='20' cy='0' r='3' fill='#1b2340'/></g>", ["Mühendishane-i Berri-i Hümayun", "Kara Mühendislik Okulu"], gizli=False)
    + "</g>"
    + kutu("askeri", 210, 238, 180, ["askerî alandaki eksikleri", "gidermek için"], renk="#9fd8ff", boy=10)
    # basamaklar (örtü)
    + "<g id='yeni' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "".join(f"<g id='{i}' class='iz-gizli'><rect x='{20 + k * 92}' y='{196 - k * 34}' width='88' height='{40 + k * 34}' fill='#3e4c85' stroke='#9fb0ff'/>"
              + yazi(64 + k * 92, 214 - k * 34, a, "#ffd166", 10) + yazi(64 + k * 92, 228 - k * 34, b, "#fff", 9) + "</g>" for k, (i, a, b) in enumerate(_basamak))
    + "</g>"
    + kutu("mahmud", 12, 34, 250, ["II. Mahmud: ilköğretimi zorunlu", "yapmak için ilk çalışmalar"], renk="#b8ffd6", boy=10)
    + kutu("dar-k", 150, 34, 238, ["Darülfünun = İstanbul Üniversitesi", "ilk üniversite sayılır"], renk="#ffd166", boy=10)
    + "<g id='diger' class='iz-gizli'><rect width='400' height='236' rx='22' fill='#24305a'/>"
    + kart("o-ogr", 14, 70, 120, 90, "#b8ffd6", "".join(kisi(x, 116, c, .7) for x, c in ((56, "#4f7cff"), (92, "#c86bd6"))), ["öğretmen okulları", "kız ve erkek"], gizli=False)
    + kart("o-dss", 140, 70, 120, 90, "#9fd8ff", "".join(kisi(x, 116, c, .6) for x, c in ((180, "#8a5a44"), (200, "#2f9e6e"), (220, "#c0563a"))), ["Darüşşafaka", "kimsesiz çocuklar"], gizli=False)
    + kart("o-sn", 266, 70, 120, 90, "#e6dcff",
           "<g transform='translate(326 106)'><rect x='-18' y='-16' width='30' height='24' fill='#f4ecd4' stroke='#1b2340'/><path d='M-14,4 Q-6,-14 0,4 Z' fill='#7fb3c2'/><path d='M14,-18 L22,8' stroke='#6b4a2b' stroke-width='2.4'/></g>",
           ["Sanayi-i Nefise", "Güzel Sanatlar Okulu"], gizli=False)
    + "</g>"
    + bant("BATI TARZI VE YENİ OKULLAR")
    + "</svg>"
)

# ---------- Bölüm 4: Mesleki eğitim ----------
_meslek = [
    ("ms-tel", 14, "#9fd8ff", "<g transform='translate(74 128)'><path d='M0,22 L0,-18 M-14,-12 L14,-12 M-10,-4 L10,-4' stroke='#c9d3f2' stroke-width='2.4'/>"
     "<path d='M-14,-12 Q-30,0 -40,6 M14,-12 Q30,0 40,6' fill='none' stroke='#9aa4b8' stroke-width='1.2'/></g>", ["Telgraf Mektebi", "iletişim"]),
    ("ms-ecz", 140, "#b8ffd6", "<g transform='translate(200 128)'><path d='M-8,-18 L8,-18 L8,-10 L14,0 L14,20 L-14,20 L-14,0 L-8,-10 Z' fill='#7fd6a6' stroke='#1b2340'/>"
     "<rect x='-6' y='4' width='12' height='10' fill='#f4f6fb'/></g>", ["Eczacı Mektebi", "sağlık"]),
    ("ms-den", 266, "#9fd8ff", gemi(326, 132, 2.2), ["Kaptan ve Çarkçı", "Yüksek Deniz Mektebi"]),
    ("ms-huk", 77, "#ffd166", "", ["Mekteb-i Hukuk-ı Şâhâne", "hâkim yetiştirdi"]),
    ("ms-san", 203, "#e6dcff", "<g transform='translate(263 224)' class='iz-yavas'><circle r='16' fill='none' stroke='#c9d3f2' stroke-width='5' stroke-dasharray='6 4'/>"
     "<circle r='6' fill='#c9d3f2'/></g>", ["Mekteb-i Sanayi", "sanayi ve teknik"]),
]


def _terazi(x, y, s):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,0 L0,-18 M-11,-15 L11,-15' stroke='#ffd166' stroke-width='1.6'/>"
            "<path d='M-15,-8 Q-11,-3 -7,-8 Z M7,-8 Q11,-3 15,-8 Z' fill='#ffd166'/><path d='M-11,-15 L-15,-8 M-11,-15 L-7,-8 M11,-15 L7,-8 M11,-15 L15,-8' stroke='#ffd166' stroke-width='.8'/></g>")


S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Mesleki eğitim'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='lonca'>" + kisi(130, 232, "#8a5a44", 1.4, "kavuk") + kisi(190, 232, "#4f7cff", 1.0)
    + "<g transform='translate(250 222)'><rect x='-26' y='-6' width='52' height='16' fill='#6b4a2b' stroke='#1b2340'/><path d='M-14,-6 L-14,-22 M-20,-22 L-8,-22' stroke='#9aa4b8' stroke-width='3'/></g>"
    + yazi(190, 254, "usta ve genç", boy=10) + "</g>"
    + kutu("lonca-k", 70, 34, 260, ["başlangıçta lonca teşkilatları:", "gençlere meslek ve ahlak"], renk="#ffd166", boy=10.5)
    + kutu("tanz", 70, 34, 260, ["Tanzimat'tan sonra", "modern meslek okulları"], renk="#b8ffd6", boy=11)
    + "<g id='okullar' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/>"
    + "".join(kart(i, x, 70 if k < 3 else 176, 120, 100, c, ic + (_terazi(137, 222, 1.8) if i == "ms-huk" else ""), t) for k, (i, x, c, ic, t) in enumerate(_meslek))
    + "</g>"
    + bant("MESLEKİ EĞİTİM")
    + "</svg>"
)

# ---------- Bölüm 5: Hukuk sistemi ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlı hukuk sistemi'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + kutu("adalet", 70, 34, 260, ["“Adalet mülkün temelidir.”", "adalet: devletin en temel görevi"], renk="#ffd166", boy=10.5)
    + "<g id='sutun' class='iz-gizli'><path d='M70,104 L330,104 L330,112 L70,112 Z' fill='#d8c99c' stroke='#1b2340'/>"
    + "<g id='seri'><rect x='86' y='112' width='70' height='106' fill='#e9dcb5' stroke='#1b2340'/>" + yazi(121, 150, "Şer'i", "#2f6f9e", 13) + yazi(121, 166, "Hukuk", "#2f6f9e", 11) + "</g>"
    + "<g id='orfi'><rect x='244' y='112' width='70' height='106' fill='#e9dcb5' stroke='#1b2340'/>" + yazi(279, 150, "Örfi", "#8a5a44", 13) + yazi(279, 166, "Hukuk", "#8a5a44", 11) + "</g>"
    + "<path d='M64,218 L336,218 L336,230 L64,230 Z' fill='#d8c99c' stroke='#1b2340'/></g>"
    + lbl("e-seri", 121, 250, ["İslam dininin kuralları"], boy=10, renk="#9fd8ff")
    + lbl("e-orfi", 279, 250, ["padişahların kuralları +", "geleneksel uygulamalar"], boy=10, renk="#ffd166")
    + "<g id='mahkeme' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='kadi'>" + kisi(200, 222, "#2d2d3a", 1.4, "kavuk") + yazi(200, 244, "kadı", boy=11) + _terazi(200, 150, 1.8) + "</g>"
    + "<g id='taraf'>" + kisi(110, 232, "#4f7cff", 1.0) + kisi(290, 232, "#c0563a", 1.0, "sapka") + yazi(110, 252, "Müslüman", boy=9.5) + yazi(290, 252, "gayrimüslim", boy=9.5) + "</g>"
    + "</g>"
    + kutu("kadi-k", 70, 34, 260, ["herkese inancına göre", "adaletli davranılması esas"], renk="#b8ffd6", boy=10.5)
    + "<g id='kanun' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/>"
    + "<g id='ferman'><rect x='60' y='120' width='70' height='84' fill='#f4ecd4' stroke='#1b2340'/><rect x='54' y='114' width='82' height='8' rx='4' fill='#c99a06'/>"
    + "<rect x='54' y='202' width='82' height='8' rx='4' fill='#c99a06'/><path d='M70,140 L120,140 M70,152 L120,152 M70,164 L112,164' stroke='#9aa4b8' stroke-width='2'/>" + yazi(95, 228, "ferman", boy=10) + "</g>"
    + "<path d='M144,162 L174,162 M166,155 L176,162 L166,169' stroke='#ffd166' stroke-width='3' fill='none'/>"
    + "<g id='kn'>" + "".join(f"<rect x='{186 + d}' y='{130 - d}' width='70' height='84' fill='#e9dcb5' stroke='#1b2340'/>" for d in (0, 6, 12))
    + yazi(227, 236, "kanunname", "#ffd166", 11) + "</g>"
    + "<g id='hazir' class='iz-gizli'>" + "".join(kisi(x, 258, c, .8, "kavuk") for x, c in ((300, "#6b5a8a"), (330, "#8a5a44"), (360, "#5c677d")))
    + yazi(330, 276, "şeyhülislam · kazasker", "#fff", 9) + yazi(330, 289, "nişancı", "#fff", 9) + "</g></g>"
    + kutu("duzen", 70, 34, 260, ["kanunnameler devlet işlerinin", "düzenli yürütülmesini sağladı"], renk="#ffd166", boy=10.5)
    + bant("OSMANLI'DA HUKUK")
    + "</svg>"
)

# ---------- Bölüm 6: Modern hukuk ----------
S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Mecelle ve Kanun-ı Esasi'>" + _ZEMIN
    + "<rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + kutu("modern", 60, 34, 280, ["On sekizinci yüzyıl: Avrupa'dan", "etkilenerek modern düzenlemeler"], renk="#ffd166", boy=10.5)
    + "<g id='mecelle' class='iz-gizli'><g transform='translate(110 200)'><path d='M-44,-70 L0,-62 L44,-70 L44,10 L0,18 L-44,10 Z' fill='#2f6f9e' stroke='#1b2340'/>"
    + "<path d='M0,-62 L0,18' stroke='#1b2340'/><rect x='-36' y='-50' width='28' height='16' fill='#ffd166' fill-opacity='.8'/></g>"
    + yazi(110, 240, "Mecelle", "#ffd166", 12) + "</g>"
    + "<g id='acp' class='iz-gizli'>" + kisi(196, 232, "#5c677d", 1.1, "fes") + yazi(196, 252, "Ahmet Cevdet Paşa", boy=9.5) + "</g>"
    + kutu("ilk", 150, 34, 240, ["İslam dünyasının medeni kanun", "niteliğindeki ilk hukuk metni"], renk="#b8ffd6", boy=10)
    + kutu("madde", 150, 34, 240, ["Madde 8: “Berâet-i zimmet asıldır.”", "= Asıl olan suçsuzluktur."], renk="#e6dcff", boy=10)
    + "<g id='esasi' class='iz-gizli'><rect width='400' height='300' rx='22' fill='#24305a'/><rect y='236' width='400' height='64' fill='#3a4a3a'/>"
    + "<g id='anayasa'><rect x='70' y='110' width='92' height='116' fill='#f4ecd4' stroke='#1b2340'/><rect x='62' y='102' width='108' height='10' rx='5' fill='#c99a06'/>"
    + "<path d='M84,134 L148,134 M84,148 L148,148 M84,162 L140,162 M84,176 L148,176 M84,190 L132,190' stroke='#9aa4b8' stroke-width='2'/>"
    + yazi(116, 246, "Kanun-ı Esasi", "#ffd166", 12) + "</g>"
    + "<g id='halk' class='iz-gizli'>" + "".join(kisi(x, 232, c, .9) for x, c in ((230, "#8a7f6a"), (264, "#4f7cff"), (298, "#c86bd6"), (332, "#2f9e6e")))
    + "<path d='M281,120 L311,130 L308,160 Q296,178 281,184 Q266,178 254,160 L251,130 Z' fill='#2f9e6e' stroke='#1b2340'/>"
    + "<path d='M268,152 L278,162 L296,142' stroke='#fff' stroke-width='3' fill='none'/></g></g>"
    + kutu("ab", 12, 34, 280, ["II. Abdülhamit Dönemi:", "ilk anayasal düzen"], renk="#ffd166", boy=11)
    + kutu("hak", 12, 34, 280, ["halkın hakları", "güvence altına alındı"], renk="#b8ffd6", boy=11)
    + bant("MECELLE VE KANUN-I ESASİ")
    + "</svg>"
)

IZLE = {
    "baslik": "Osmanlı'da Eğitim ve Hukuk",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Enderun Mektebi saray içinde {yönetici|eczacı} yetiştirdi."},
            {"i": 4, "c": "Osmanlı hukuku Şer'i ve Örfi Hukuk olarak ikiye ayrılır; adaleti {kadılar|yeniçeriler} yürüttü."}],
    "bolumler": [
        {
            "baslik": "Sıbyan mektebi",
            "sahne": S1,
            "adimlar": [
                {"s": "Osmanlı Devleti'nde eğitim, toplumun ve devletin ihtiyaçlarına göre düzenlendi.",
                 "ac": ["ihtiyac"], "vurgu": ["ihtiyac"], "isaret": "ihtiyac"},
                {"s": "İlk dönemlerde sıbyan mektepleri ve medreseler, sonra Enderun önemliydi. Zamanla Avrupa tarzı okullar, azınlık ve yabancı okulları da açıldı.",
                 "kapa": ["ihtiyac"], "ac": ["sira"], "vurgu": ["sira"], "isaret": "sira"},
                {"s": "Sıbyan mekteplerinde okuma-yazma, basit dinî bilgiler ve Kur'an öğretilirdi.",
                 "kapa": ["sira"], "ac": ["sinif", "ders"], "vurgu": ["hoca"], "isaret": "hoca"},
                {"s": "Çocuklar beş-altı yaşlarında okula başlar ve üç-dört yıl kadar eğitim görürlerdi.",
                 "kapa": ["ders"], "ac": ["yas"], "vurgu": ["yas"], "isaret": "yas"},
                {"s": "Bu mekteplerde erkeklerin yanında sekiz-dokuz yaşına kadar gelmiş kızlar da eğitim görürdü.",
                 "kapa": ["yas"], "ac": ["kizk"], "vurgu": ["kiz"], "isaret": "kiz"},
                {"s": "Sıbyan mekteplerinin düzenli bir eğitim programı ve belli bir eğitim süresi yoktu.",
                 "kapa": ["kizk"], "ac": ["program"], "vurgu": ["program"], "isaret": "program"},
                {"s": "Öğrendiğini uygulamak önemliydi. Öğrenilenlerin çoğu günlük hayatı kolaylaştıran bilgilerdi.",
                 "kapa": ["program"], "ac": ["uygula"], "vurgu": ["uygula"], "isaret": "uygula"},
                {"s": "Akılda kalsın: Sıbyan mekteplerinde okuma-yazma ve basit dinî bilgiler öğretilirdi.",
                 "kapa": ["uygula"], "vurgu": ["hoca"], "isaret": "hoca"},
            ],
            "ozet": [2, 3, 4],
            "ara": {"sonra": 4, "soru": "Okula giden kız öğrenci hangisi? Dokun.", "hedef": "kiz", "dokun": ["kiz", "hoca", "sinif"], "gizle": ["kizk"]},
            "sor": {"soru": "Çocuklar sıbyan mektebinde yaklaşık ne kadar süre eğitim görürdü?",
                    "secenekler": ["Üç-dört yıl kadar", "On yıl kadar"], "dogru": 0,
                    "ipucu": "Çocukların okula başlama yaşından söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Medrese ve Enderun",
            "sahne": S2,
            "adimlar": [
                {"s": "Osmanlı Devleti'nde daha üst düzey eğitim medreselerde verildi.",
                 "ac": ["ust", "l-med"], "vurgu": ["b-med"], "isaret": "b-med"},
                {"s": "Medreselerde dinî ilimlerin yanında matematik, astronomi, mantık, felsefe ve tıp gibi dersler de okutuldu.",
                 "kapa": ["ust"], "ac": ["dersler"], "vurgu": ["b-med"], "isaret": "dersler"},
                {"s": "Medreseler devletin kadı, müderris, din görevlisi ve yönetici yetiştiren önemli eğitim kurumlarıydı.",
                 "kapa": ["dersler"], "ac": ["yetis"], "vurgu": ["yetis"], "isaret": "yetis"},
                {"s": "Devletin sınırları genişledikçe idari, askerî ve mali alanlarda yetişmiş insana olan ihtiyaç arttı.",
                 "kapa": ["yetis"], "ac": ["ihtiyac"], "vurgu": ["ihtiyac"], "isaret": "ihtiyac"},
                {"s": "Bu ihtiyacı karşılamak için saray içinde Enderun Mektebi kuruldu.",
                 "kapa": ["ihtiyac"], "ac": ["l-end"], "vurgu": ["b-end"], "isaret": "b-end"},
                {"s": "Enderun devletin üst düzey yöneticilerini yetiştirdi. Başarılı öğrenciler devlet görevlisi, komutan ya da yönetici oldu.",
                 "ac": ["end-k"], "vurgu": ["end-k"], "isaret": "end-k"},
                {"s": "Akılda kalsın: Sıbyan mektebinden sonra daha üst düzey eğitim medresede, yönetici eğitimi Enderun'da verildi.",
                 "kapa": ["end-k"], "ac": ["l-sib"], "vurgu": ["b-sib", "b-end"], "isaret": "b-sib"},
            ],
            "ozet": [1, 2, 4],
            "ara": {"sonra": 4, "soru": "Enderun Mektebi hangisi? Dokun.", "hedef": "b-end", "dokun": ["b-sib", "b-med", "b-end"]},
            "sor": {"soru": "Matematik, astronomi ve tıp gibi derslerin de okutulduğu okula dokun.",
                    "hedef": "b-med", "ad": "Medrese",
                    "ipucu": "Matematik ve astronomi gibi derslerden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Batı tarzı ve yeni okullar",
            "sahne": S3,
            "adimlar": [
                {"s": "On sekizinci yüzyıldan itibaren Osmanlı, Avrupa'daki gelişmelerden etkilenerek Batı tarzında okullar açmaya başladı.",
                 "ac": ["bati"], "vurgu": ["bati"], "isaret": "bati"},
                {"s": "Dinî eğitim veren okulların yanında yabancı dil öğretilen ve fen bilimlerinin okutulduğu modern okullar kuruldu.",
                 "kapa": ["bati"], "ac": ["dil"], "vurgu": ["dil"], "isaret": "dil"},
                {"s": "Askerî alandaki eksikleri gidermek için Deniz ve Kara Mühendislik okulları açıldı.",
                 "kapa": ["dil"], "ac": ["muh", "askeri"], "vurgu": ["m-bahri", "m-berri"], "isaret": "m-bahri"},
                {"s": "Sonra II. Mahmud döneminde ilköğretimin zorunlu olması için ilk çalışmalar yapıldı.",
                 "kapa": ["muh", "askeri"], "ac": ["yeni", "ilk", "mahmud"], "vurgu": ["ilk"], "isaret": "ilk"},
                {"s": "İlerleyen dönemlerde ortaokul düzeyinde rüştiyeler, lise düzeyinde idadîler açıldı.",
                 "kapa": ["mahmud"], "ac": ["rus", "ida"], "vurgu": ["rus", "ida"], "isaret": "ida"},
                {"s": "Darülfünun, yani bugünkü İstanbul Üniversitesi, Osmanlı Devleti'nin ilk üniversitesi sayılır.",
                 "ac": ["dar", "dar-k"], "vurgu": ["dar"], "isaret": "dar"},
                {"s": "Öğretmen yetiştirmek için kız ve erkek öğretmen okulları, kimsesiz çocuklar için Darüşşafaka açıldı.",
                 "kapa": ["dar-k"], "ac": ["diger"], "vurgu": ["o-ogr", "o-dss"], "isaret": "o-dss"},
                {"s": "Cumhuriyet Dönemi'nde de varlığını sürdüren Sanayi-i Nefise Mektebi, yani Güzel Sanatlar Okulu da açıldı.",
                 "vurgu": ["o-sn"], "isaret": "o-sn"},
                {"s": "Akılda kalsın: Osmanlı, nitelikli insan yetiştirmek için eğitimde köklü yenilikler yaptı.",
                 "kapa": ["diger"], "vurgu": ["ilk", "rus", "ida", "dar"], "isaret": "dar"},
            ],
            "ozet": [1, 4, 6],
            "ara": {"sonra": 5, "soru": "Bugünkü İstanbul Üniversitesi hangisiydi? Dokun.", "hedef": "dar", "dokun": ["ilk", "rus", "ida", "dar"], "gizle": ["dar-k"]},
            "sor": {"soru": "Kimsesiz çocuklara eğitim vermek için hangi okul açıldı?",
                    "secenekler": ["Sanayi-i Nefise Mektebi", "Darüşşafaka"], "dogru": 1,
                    "ipucu": "Öğretmen okullarıyla birlikte anılan okuldan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Mesleki eğitim",
            "sahne": S4,
            "adimlar": [
                {"s": "Osmanlı Devleti'nde mesleki eğitime de büyük önem verildi.",
                 "vurgu": ["lonca"], "isaret": "lonca"},
                {"s": "Başlangıçta gençlere meslek ve ahlak öğreten lonca teşkilatları vardı.",
                 "ac": ["lonca-k"], "vurgu": ["lonca-k"], "isaret": "lonca-k"},
                {"s": "Tanzimat'tan sonra modern meslek okulları açılmaya başlandı.",
                 "kapa": ["lonca-k"], "ac": ["tanz"], "vurgu": ["tanz"], "isaret": "tanz"},
                {"s": "İletişim için Telgraf Mektebi kuruldu.",
                 "kapa": ["tanz"], "ac": ["okullar", "ms-tel"], "vurgu": ["ms-tel"], "isaret": "ms-tel"},
                {"s": "Sağlık ve denizcilik alanlarında uzman yetiştirmek için Eczacı Mektebi ile Kaptan ve Çarkçı Yüksek Deniz Mektebi kuruldu.",
                 "ac": ["ms-ecz", "ms-den"], "vurgu": ["ms-ecz", "ms-den"], "isaret": "ms-den"},
                {"s": "Hâkim yetiştirmek amacıyla Mekteb-i Hukuk-ı Şâhâne açıldı.",
                 "ac": ["ms-huk"], "vurgu": ["ms-huk"], "isaret": "ms-huk"},
                {"s": "Sanayi ve teknik alanlarda eleman yetiştirmek için Mekteb-i Sanayi okulları açıldı.",
                 "ac": ["ms-san"], "vurgu": ["ms-san"], "isaret": "ms-san"},
                {"s": "Akılda kalsın: Tanzimat'tan sonra modern meslek okulları açıldı.",
                 "kapa": ["okullar"], "vurgu": ["lonca"], "isaret": "lonca"},
            ],
            "ozet": [1, 4, 6],
            "ara": {"sonra": 5, "soru": "İlaç hazırlayanlar hangi okulda yetişti? Dokun.", "hedef": "ms-ecz", "dokun": ["ms-tel", "ms-ecz", "ms-den"]},
            "sor": {"soru": "Hâkim yetiştirmek amacıyla hangi okul açıldı?",
                    "secenekler": ["Mekteb-i Hukuk-ı Şâhâne", "Telgraf Mektebi"], "dogru": 0,
                    "ipucu": "Hâkim yetiştirmek için açılan okuldan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Osmanlı'da hukuk",
            "sahne": S5,
            "adimlar": [
                {"s": "Osmanlı Devleti'nde adalet, devletin en temel görevi kabul edildi. Padişahlar “Adalet mülkün temelidir.” anlayışıyla hareket etti.",
                 "ac": ["adalet"], "vurgu": ["adalet"], "isaret": "adalet"},
                {"s": "Osmanlı hukuku iki ana bölüme ayrıldı. Şer'i Hukuk, İslam dininin kurallarına dayanırdı.",
                 "kapa": ["adalet"], "ac": ["sutun", "e-seri"], "vurgu": ["seri"], "isaret": "seri"},
                {"s": "Örfi Hukuk ise padişahların koyduğu kurallar ve geleneksel uygulamalardan oluşurdu.",
                 "ac": ["e-orfi"], "vurgu": ["orfi"], "isaret": "orfi"},
                {"s": "Adalet işlerini kadılar yürüttü. Mahkemelerde Müslüman ve gayrimüslim tebaaya inançlarına göre adaletli davranılması esas alındı.",
                 "kapa": ["e-seri", "e-orfi"], "ac": ["mahkeme", "kadi-k"], "vurgu": ["kadi"], "isaret": "kadi"},
                {"s": "Osmanlı kanunu ferman şeklinde ortaya çıktı. Padişahların çıkardığı kurallar bir kanunname oluşturdu.",
                 "kapa": ["kadi-k", "mahkeme"], "ac": ["kanun"], "vurgu": ["ferman", "kn"], "isaret": "kn"},
                {"s": "Kanunnamelerin hazırlanmasında şeyhülislam, kazasker ve nişancı gibi görevliler de yer aldı.",
                 "ac": ["hazir"], "vurgu": ["hazir"], "isaret": "hazir"},
                {"s": "Kanunnameler devlet işlerinin düzenli yürütülmesini sağladı.",
                 "ac": ["duzen"], "vurgu": ["kn"], "isaret": "duzen"},
                {"s": "Akılda kalsın: Osmanlı hukuku Şer'i Hukuk ve Örfi Hukuk olmak üzere ikiye ayrılır.",
                 "kapa": ["duzen", "kanun"], "vurgu": ["seri", "orfi"], "isaret": "seri"},
            ],
            "ozet": [1, 2, 3],
            "ara": {"sonra": 3, "soru": "Davaya bakan görevli hangisi? Dokun.", "hedef": "kadi", "dokun": ["kadi", "taraf"]},
            "sor": {"soru": "Osmanlı mahkemelerinde Müslüman ve gayrimüslim tebaaya nasıl davranılması esas alındı?",
                    "secenekler": ["Yalnız Müslümanların davalarına bakılması", "İnançlarına göre adaletli davranılması"], "dogru": 1,
                    "ipucu": "Kadıların yürüttüğü mahkemelerden söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Mecelle ve Kanun-ı Esasi",
            "sahne": S6,
            "adimlar": [
                {"s": "On sekizinci yüzyılda Avrupa'daki gelişmelerden etkilenen Osmanlı, hukuk alanında modern düzenlemeler yaptı.",
                 "ac": ["modern"], "vurgu": ["modern"], "isaret": "modern"},
                {"s": "Ahmet Cevdet Paşa öncülüğünde Mecelle hazırlandı.",
                 "kapa": ["modern"], "ac": ["mecelle", "acp"], "vurgu": ["mecelle"], "isaret": "mecelle"},
                {"s": "Mecelle, İslam dünyasının medeni kanun niteliğindeki ilk hukuk metniydi.",
                 "ac": ["ilk"], "vurgu": ["ilk"], "isaret": "ilk"},
                {"s": "Mecelle'deki bir madde şöyledir: Berâet-i zimmet asıldır. Yani asıl olan suçsuzluktur.",
                 "kapa": ["ilk"], "ac": ["madde"], "vurgu": ["madde"], "isaret": "madde"},
                {"s": "II. Abdülhamit Dönemi'nde Kanun-ı Esasi ilan edildi ve ilk anayasal düzene geçildi.",
                 "kapa": ["madde"], "ac": ["esasi", "ab"], "vurgu": ["anayasa"], "isaret": "anayasa"},
                {"s": "Kanun-ı Esasi ile halkın hakları güvence altına alındı.",
                 "kapa": ["ab"], "ac": ["halk", "hak"], "vurgu": ["halk"], "isaret": "halk"},
                {"s": "Akılda kalsın: Mecelle İslam dünyasının ilk medeni kanun niteliğindeki metnidir; Kanun-ı Esasi Osmanlı'nın ilk anayasasıdır.",
                 "kapa": ["hak"], "vurgu": ["anayasa"], "isaret": "anayasa"},
            ],
            "ozet": [1, 3, 4],
            "ara": {"sonra": 3, "soru": "Medeni kanun niteliğindeki ilk metin hangisi? Dokun.", "hedef": "mecelle", "dokun": ["mecelle", "acp"], "gizle": ["madde"]},
            "sor": {"soru": "Mecelle'deki “Berâet-i zimmet asıldır.” maddesi ne anlama gelir?",
                    "secenekler": ["Asıl olan suçsuzluktur", "Asıl olan cezalandırmaktır"], "dogru": 0,
                    "ipucu": "Mecelle'deki maddeden söz eden cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Sıbyan Mektebi": {"bolum": 0, "kadar": 4, "vurgu": ["hoca", "yas"], "klip": [2, 5]},
        "Medrese": {"bolum": 1, "kadar": 2, "vurgu": ["b-med", "dersler"], "klip": [0, 3]},
        "Enderun Mektebi": {"bolum": 1, "kadar": 6, "vurgu": ["b-end"], "klip": [3, 6]},
        "Batı Tarzı Okullar": {"bolum": 2, "kadar": 3, "vurgu": ["m-bahri", "m-berri"], "klip": [0, 3]},
        "Meslek Okulları": {"bolum": 3, "kadar": 7, "vurgu": ["ms-tel", "ms-huk", "ms-san"], "klip": [1, 7]},
        "Şer'i ve Örfi Hukuk": {"bolum": 4, "kadar": 3, "vurgu": ["seri", "orfi"], "klip": [1, 3]},
        "Kanunname": {"bolum": 4, "kadar": 6, "vurgu": ["kn", "hazir"], "klip": [4, 7]},
        "Mecelle ve Kanun-ı Esasi": {"bolum": 5, "kadar": 3, "vurgu": ["mecelle", "ilk"], "klip": [1, 6]},
    },
}
