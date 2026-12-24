# Fen u3k5 — Kan ve Organ Bağışı · İzle verisi (kitap s. 109, 111, 112)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 109: Bağlantı Noktası (Duru, okuldaki kan bağışı afişleri, Kızılay için kan bağışı), Kan Bağışında 4 Adım
#           (kayıt / doktor muayenesi / kan alma işlemi / ikram ve istirahat 10–15 dk, meyve suyu sıvı kaybı), 18–65 yaş, 50 kg üstü.
#   s. 111: kadınlar 4 ayda, erkekler 3 ayda bir; Türk Kızılay kutusu (testler, hijyenik saklama, hastanelere ulaştırma,
#           ihtiyacın tamamını gönüllü ve sürekli bağışçılardan karşılama hedefi); kan bağışı tanımı, ameliyat / kronik rahatsızlık /
#           kan hastalıkları; Kızılay veya hastanelerdeki ilgili birimler; organ bağışı ve organ nakli tanımları.
#   s. 116 (Neler Öğrendik): organ bağışı gönüllülük esasına dayanır; Kızılay dışında hastanelere de kan bağışı yapılır.
#   s. 112: organ bağışı kuralları (18 yaş üstü, akli denge; önce kan ve doku uyumu, sonra tıbbi aciliyet; ayrım yok), toplumsal dayanışma.
# Bilerek alınmayanlar (Kemal'in onayı): Etkinlik Noktası-8 altı şapka (s. 110), afiş performans görevi, bağışlanabilen organ listesi (s. 112).
# Kitap dışı basitleştirmeler (anlatımda iddia edilmez ya da kart diliyle aynı):
#   "kronik rahatsızlıklar" → "uzun süren hastalıklar" (konu kartındaki dil); "hijyenik" → "temiz";
#   "bir süre beklemelidir" (4/3 ay kuralından çıkarım); nakil örneği olarak böbrek (kitabın s. 112 listesinde var) yalnız resimde ve bir cümlede;
#   "istirahat" → "dinlenme"; kanın hastaya verilmesi anlatımda bir cümle (s. 111 "hastanelere ulaştırılmaktadır" + konu girişi), tüp,
#   binaların, laboratuvarın ve dolabın görünüşü yalnız resimde. Kızılay'ın logosu çizilmez, adı yazıyla geçer.
_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"


def yazi(id_, x, y, satirlar, anc="middle", boy=14, renk="#fff", kalin=False, ara=16, gizli=True):
    k = " font-weight='700'" if kalin else ""
    c = " class='iz-gizli'" if gizli else ""
    t = "".join(f"<text x='{x}' y='{y + ara * i}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{k}>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}'{c}>{t}</g>"


def akis(d, w=1.6, renk="#ff4d5e", op=".9"):
    return f"<path class='iz-akis' d='{d}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round' opacity='{op}'/>"


def kisi(x, y, govde="#4f7cff", sac="#5a3a22", kiz=False, s=1.0, ten="#f2c9a5", onluk=False):
    """Ayakta kişi; ayaklar (x, y)'de, boy ≈ 50·s."""
    sc = f" scale({s})" if s != 1 else ""
    sacs = ("<path d='M-9,-38 C-10,-48 10,-48 9,-38 C9,-42 -9,-42 -9,-38 Z' fill='{0}'/><path d='M8,-40 C14,-38 14,-30 11,-26' stroke='{0}' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
            if kiz else "<path d='M-8.5,-38 C-9,-47 9,-47 8.5,-38 C6,-42 -6,-42 -8.5,-38 Z' fill='{0}'/>").format(sac)
    gov = ("<path d='M-10,-27 Q-10,-30 -7,-30 L7,-30 Q10,-30 10,-27 L12,-6 L-12,-6 Z' fill='#f4f6fb'/><path d='M-3,-30 L0,-18 L3,-30' fill='{0}'/>"
           "<path d='M-5,-28 C-8,-18 -2,-14 2,-16' stroke='#3a4a7a' stroke-width='1.3' fill='none'/><circle cx='2' cy='-16' r='1.6' fill='#3a4a7a'/>"
           if onluk else "<path d='M-10,-27 Q-10,-30 -7,-30 L7,-30 Q10,-30 10,-27 L11,-8 L-11,-8 Z' fill='{0}'/>").format(govde)
    return (f"<g transform='translate({x} {y}){sc}'>"
            "<path d='M-4,-8 L-5,0 M4,-8 L5,0' stroke='#2c3866' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M-10,-26 L-14,-12 M10,-26 L14,-12' stroke='{ten}' stroke-width='4' stroke-linecap='round'/>"
            + gov +
            f"<circle cy='-37' r='8.5' fill='{ten}'/>" + sacs +
            "<circle cx='-3' cy='-37' r='1.1' fill='#1b2340'/><circle cx='3' cy='-37' r='1.1' fill='#1b2340'/>"
            "<path d='M-2.5,-33.5 Q0,-31.5 2.5,-33.5' stroke='#1b2340' stroke-width='1' fill='none' stroke-linecap='round'/></g>")


def torba(x, y, s=1.0, dolu=True):
    sc = f" scale({s})" if s != 1 else ""
    ic = "<path d='M-8,-2 L8,-2 L8,9 Q8,13 4,13 L-4,13 Q-8,13 -8,9 Z' fill='#d62839'/>" if dolu else ""
    return (f"<g transform='translate({x} {y}){sc}'><rect x='-1.5' y='-16' width='3' height='4' fill='#c9d3f2'/>"
            "<path d='M-9,-12 L9,-12 L9,9 Q9,14 4,14 L-4,14 Q-9,14 -9,9 Z' fill='#f4f6fb' fill-opacity='.18' stroke='#e9edf7' stroke-width='1.3'/>"
            + ic + "<path d='M-5,-8 L5,-8 M-5,-5 L2,-5' stroke='#e9edf7' stroke-width='1' opacity='.8'/>"
            "<rect x='-1.2' y='14' width='2.4' height='4' fill='#e9edf7'/></g>")


def damla(x, y, s=1.0, renk="#e63946"):
    return f"<path transform='translate({x} {y}) scale({s})' d='M0,-10 C4,-4 7,0 7,4 A7,7 0 0 1 -7,4 C-7,0 -4,-4 0,-10 Z' fill='{renk}'/>"


def kalp(x, y, s=1.0, renk="#ff6b81"):
    return f"<path transform='translate({x} {y}) scale({s})' d='M0,6 C-9,-1 -12,-6 -9,-10 C-6,-14 -1,-12 0,-8 C1,-12 6,-14 9,-10 C12,-6 9,-1 0,6 Z' fill='{renk}'/>"


def yatak(x, y, w=110):
    """Hastane yatağı; sol üst (x, y), yastık solda."""
    return (f"<g transform='translate({x} {y})'><rect x='0' y='22' width='{w}' height='8' rx='3' fill='#9fb0e0'/>"
            f"<path d='M2,30 L2,44 M{w - 2},30 L{w - 2},44' stroke='#9fb0e0' stroke-width='3'/>"
            "<rect x='-4' y='4' width='6' height='30' rx='2' fill='#9fb0e0'/>"
            f"<rect x='4' y='12' width='26' height='11' rx='5' fill='#f4f6fb'/></g>")


# ---------- Bölüm 1: kan bağışı nedir? ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kan bağışı: afiş, hasta, bağışçı'>" + _ZEMIN
    # okul duvarı ve afiş
    + "<rect x='12' y='14' width='190' height='118' rx='10' fill='#24305a'/>"
    "<g id='afis' class='iz-gizli'><rect x='22' y='24' width='92' height='84' rx='4' fill='#fff4f4' stroke='#e63946' stroke-width='2'/>"
    + damla(68, 54, 1.7) + "<path d='M62,58 L66,62 L75,52' stroke='#fff' stroke-width='2.2' fill='none' stroke-linecap='round'/>"
    "<text x='68' y='88' text-anchor='middle' fill='#c1121f' font-size='12' font-weight='700'>KAN BAĞIŞI</text>"
    "<text x='68' y='101' text-anchor='middle' fill='#7a2a33' font-size='9'>okulumuzda</text></g>"
    "<g id='duru' class='iz-gizli'>" + kisi(160, 124, govde="#f28482", kiz=True, s=1.25) + "</g>"
    + yazi("e-duru", 160, 146, ["Duru"], boy=12, renk="#c9d3f2")
    # hasta yatakta, askıda boş torba
    + "<g id='hasta'><rect x='224' y='14' width='164' height='118' rx='10' fill='#24305a'/>"
    + yatak(244, 54, 116)
    + "<circle cx='262' cy='70' r='8' fill='#f2c9a5'/><path d='M254,66 C256,58 268,58 270,66' fill='#3d2b1f'/>"
    "<rect x='270' y='66' width='86' height='12' rx='5' fill='#7d9bff'/>"
    "<path d='M376,24 L376,104 M368,104 L384,104' stroke='#c9d3f2' stroke-width='2'/><path d='M368,26 L380,26' stroke='#c9d3f2' stroke-width='2'/></g>"
    + "<g id='torba-bos'>" + torba(372, 44, 1.1, dolu=False) + "</g>"
    + "<g id='tup' class='iz-gizli'>" + akis("M372,64 C372,82 330,64 300,74") + "</g>"
    + yazi("k-ihtiyac", 306, 124, ["Ameliyat · Hastalık"], boy=12, renk="#ffd166", kalin=True)
    # bağışçı
    + "<g id='bagisci' class='iz-gizli'>" + kisi(62, 236, govde="#57d68d", s=1.35) + "</g>"
    + "<g id='gonullu' class='iz-gizli'>" + kalp(92, 168, 1.3) + "</g>"
    + yazi("e-bag", 62, 262, ["gönüllü", "sağlıklı"], boy=12, renk="#c9d3f2", ara=14)
    + yazi("t-bagis", 200, 176, ["KAN BAĞIŞI"], boy=20, renk="#ffd166", kalin=True)
    # binalar
    + "<g id='bina-k' class='iz-gizli'><rect x='132' y='212' width='80' height='62' rx='4' fill='#3e4c85'/>"
    "<rect x='140' y='200' width='64' height='16' rx='3' fill='#f4f6fb'/><text x='172' y='212' text-anchor='middle' fill='#c1121f' font-size='11' font-weight='700'>Kızılay</text>"
    + "".join(f"<rect x='{x}' y='{y}' width='12' height='10' fill='#c9d3f2' opacity='.7'/>" for x in (142, 166, 190) for y in (224, 242))
    + "<rect x='164' y='258' width='16' height='16' fill='#24305a'/></g>"
    "<g id='bina-h' class='iz-gizli'><rect x='226' y='196' width='94' height='78' rx='4' fill='#3e4c85'/>"
    "<circle cx='273' cy='210' r='9' fill='#f4f6fb'/><text x='273' y='215' text-anchor='middle' fill='#1d6fa3' font-size='13' font-weight='700'>H</text>"
    + "".join(f"<rect x='{x}' y='{y}' width='12' height='10' fill='#c9d3f2' opacity='.7'/>" for x in (236, 256, 284, 304) for y in (228, 246))
    + "<rect x='265' y='258' width='16' height='16' fill='#24305a'/></g>"
    + yazi("e-bina", 226, 290, ["Kızılay veya hastane"], boy=11, renk="#c9d3f2")
    # bağışçının torbası (hastanın askısına gider)
    + "<path id='y-torba' d='M92,206 C150,196 250,150 300,110 C330,88 360,70 372,44' fill='none' stroke='none'/>"
    + "<g id='torba' class='iz-gizli' transform='translate(92 206)'>" + torba(0, 0, 1.1) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 2: kimler kan verebilir? ----------
def kart(id_, x, icerik, satirlar):
    t = "".join(f"<text x='{x + 52}' y='{116 + 14 * i}' text-anchor='middle' fill='#fff' font-size='12' font-weight='700'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'><rect x='{x}' y='46' width='104' height='96' rx='12' fill='#2a3a70' stroke='#7d9bff' stroke-width='1.5'/>{icerik}{t}</g>"


_AY = 12
def takvim(id_, y, isaretli, renk, etiket, sonra):
    kutu = "".join(
        f"<rect x='{86 + 19 * i}' y='{y}' width='15' height='18' rx='3' fill='{renk if i in isaretli else '#2c3866'}' stroke='#3e4c85'/>"
        + (damla(93.5 + 19 * i, y + 11, .55, "#fff") if i in isaretli else "")
        for i in range(_AY))
    return (f"<g id='{id_}' class='iz-gizli'><text x='78' y='{y + 14}' text-anchor='end' fill='#fff' font-size='13' font-weight='700'>{etiket}</text>{kutu}"
            f"<text x='{86 + 19 * _AY + 4}' y='{y + 14}' fill='#ffd166' font-size='12' font-weight='700'>{sonra}</text></g>")


S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kan bağışçısı olmanın şartları'>" + _ZEMIN
    + yazi("t-sart", 200, 30, ["KAN BAĞIŞÇISI OLMANIN ŞARTLARI"], boy=14, renk="#ffd166", kalin=True)
    + kart("kart-yas", 26, "<text x='78' y='86' text-anchor='middle' fill='#ffd166' font-size='26' font-weight='700'>18–65</text>", ["yaş arası"])
    + kart("kart-kilo", 148,
           "<rect x='176' y='94' width='48' height='8' rx='3' fill='#c9d3f2'/><rect x='184' y='62' width='32' height='30' rx='6' fill='#c9d3f2'/>"
           "<rect x='189' y='67' width='22' height='12' rx='2' fill='#1b2340'/><text x='200' y='77' text-anchor='middle' fill='#57d68d' font-size='9' font-weight='700'>50+</text>",
           ["50 kg üstü"])
    + kart("kart-sag", 270, kalp(322, 80, 2.2, "#ff6b81") + "<path d='M314,78 L320,84 L331,72' stroke='#fff' stroke-width='3' fill='none' stroke-linecap='round'/>", ["sağlıklı"])
    + yazi("not18", 78, 160, ["18'den küçük: hayır"], boy=11, renk="#ff8a95", kalin=True)
    + "<g id='aylar' class='iz-gizli'><text x='78' y='190' text-anchor='end' fill='#c9d3f2' font-size='11'>ay</text>"
    + "".join(f"<text x='{93.5 + 19 * i}' y='190' text-anchor='middle' fill='#c9d3f2' font-size='9'>{i + 1}</text>" for i in range(_AY)) + "</g>"
    + takvim("tk-k", 198, {0, 4, 8}, "#f28482", "Kadın", "4 ayda bir")
    + takvim("tk-e", 230, {0, 3, 6, 9}, "#5ab0ff", "Erkek", "3 ayda bir")
    + "</svg>"
)

# ---------- Bölüm 3: kan bağışında 4 adım ----------
_IST = [55, 150, 245, 340]
def istasyon(i, icerik):
    x = _IST[i]
    return (f"<g id='ist{i + 1}' data-tik='1'><rect x='{x - 44}' y='48' width='88' height='108' rx='10' fill='#24305a' stroke='#3e4c85' stroke-width='1.5'/>"
            f"<circle cx='{x}' cy='48' r='10' fill='#ffd166'/><text x='{x}' y='52.5' text-anchor='middle' fill='#1b2340' font-size='12' font-weight='700'>{i + 1}</text>"
            f"{icerik}</g>")


S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kan bağışında dört adım'>" + _ZEMIN
    + "<path d='M10,206 L390,206' stroke='#3e4c85' stroke-width='2'/>"
    # 1 kayıt: masa, form, kalem
    + istasyon(0, "<rect x='22' y='122' width='66' height='7' rx='2' fill='#9fb0e0'/><path d='M28,129 L28,150 M82,129 L82,150' stroke='#9fb0e0' stroke-width='3'/>"
                  "<g transform='rotate(-6 52 106)'><rect x='38' y='88' width='30' height='34' rx='2' fill='#f4f6fb'/>"
                  "<path d='M43,96 L63,96 M43,103 L63,103 M43,110 L58,110' stroke='#7d8bb8' stroke-width='1.6'/></g>"
                  "<path d='M70,92 L80,118' stroke='#ffd166' stroke-width='3.5' stroke-linecap='round'/>")
    # 2 doktor muayenesi
    + istasyon(1, kisi(150, 150, govde="#1d6fa3", sac="#2b2b2b", s=1.55, onluk=True))
    # 3 kan alma: yatar koltuk, askıda torba
    + istasyon(2, "<path d='M212,138 L262,138 L278,108' stroke='#9fb0e0' stroke-width='7' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
                  "<path d='M220,138 L220,152 M258,138 L258,152' stroke='#9fb0e0' stroke-width='3'/>"
                  "<path d='M222,72 L222,128 M216,128 L228,128' stroke='#c9d3f2' stroke-width='2'/>"
                  + torba(222, 88, .9, dolu=False))
    + "<g id='dolum' class='iz-gizli'>" + torba(222, 88, .9) + "</g>"
    + "<g id='tup3' class='iz-gizli'>" + akis("M250,128 C244,122 230,118 222,104") + "</g>"
    # 4 ikram ve dinlenme: koltuk, meyve suyu
    + istasyon(3, "<path d='M312,140 L312,112 Q312,104 320,104 L330,104 Q338,104 338,112 L338,128 L360,128 L360,140 Z' fill='#7d9bff'/>"
                  "<path d='M316,140 L316,152 M356,140 L356,152' stroke='#9fb0e0' stroke-width='3'/>"
                  "<path d='M352,90 L370,90 L367,118 L355,118 Z' fill='none' stroke='#e9edf7' stroke-width='1.6'/>"
                  "<path d='M353.5,98 L368.5,98 L366.6,116.5 L355.4,116.5 Z' fill='#f4a261'/>")
    + "<g id='saat' class='iz-gizli'><circle cx='318' cy='76' r='12' fill='#f4f6fb'/><path d='M318,68 L318,76 L324,79' stroke='#1b2340' stroke-width='2' fill='none' stroke-linecap='round'/>"
    "<text x='318' y='100' text-anchor='middle' fill='#ffd166' font-size='10' font-weight='700'>10–15 dk</text></g>"
    # adım adları (dokunma sorusunda gizlenir: l-)
    + yazi("l-1", 55, 226, ["Kayıt"], boy=12, kalin=True)
    + yazi("l-2", 150, 226, ["Doktor", "muayenesi"], boy=12, kalin=True, ara=14)
    + yazi("l-3", 245, 226, ["Kan alma", "işlemi"], boy=12, kalin=True, ara=14)
    + yazi("l-4", 334, 226, ["İkram ve", "dinlenme"], boy=12, kalin=True, ara=14)
    # bağışçı ve yolu
    + "".join(f"<path id='y-b{i + 1}' d='M{a},204 L{b},204' fill='none' stroke='none'/>" for i, (a, b) in enumerate(((10, 55), (55, 150), (150, 245), (245, 336))))
    + "<g id='bg' transform='translate(10 204)'>" + kisi(0, 0, govde="#57d68d", s=1.0) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 4: kanın yolculuğu ----------
def yer(id_, x, y, w, h, icerik):
    return (f"<g id='{id_}' data-tik='1'><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='#24305a' stroke='#3e4c85' stroke-width='1.5'/>{icerik}</g>")


S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Bağışlanan kanın yolculuğu'>" + _ZEMIN
    # bağış yeri: yatar koltuk
    + yer("bagis", 22, 40, 96, 80, "<path d='M34,100 L78,100 L92,74' stroke='#9fb0e0' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
                                     "<path d='M100,52 L100,108' stroke='#c9d3f2' stroke-width='2'/>")
    # laboratuvar: mikroskop + tüpler
    + yer("lab", 152, 40, 96, 80,
          "<g id='mikro'><path d='M178,108 L206,108 M192,108 L192,98 M184,98 L200,98' stroke='#c9d3f2' stroke-width='3' stroke-linecap='round'/>"
          "<path d='M190,98 C182,88 184,72 194,62' stroke='#c9d3f2' stroke-width='4' fill='none' stroke-linecap='round'/>"
          "<rect x='191' y='54' width='8' height='16' rx='2' fill='#9fb0e0' transform='rotate(20 195 62)'/></g>"
          + "".join(f"<rect x='{x}' y='{y}' width='5' height='22' rx='2.5' fill='#f4f6fb' fill-opacity='.25' stroke='#e9edf7'/>"
                    f"<rect x='{x + .8}' y='{y + 10}' width='3.4' height='11' rx='1.7' fill='#d62839'/>" for x, y in ((216, 80), (224, 80), (232, 80)))
          + "<rect x='212' y='100' width='30' height='5' rx='2' fill='#9fb0e0'/>")
    # saklama: dolap, içinde torbalar
    + yer("depo", 282, 40, 96, 80,
          "<rect x='302' y='48' width='56' height='66' rx='5' fill='#3e4c85' stroke='#9fb0e0' stroke-width='1.5'/><path d='M302,81 L358,81' stroke='#9fb0e0' stroke-width='1.5'/>"
          + "".join(torba(x, y, .55) for x in (316, 330, 344) for y in (64, 97)))
    # hastane
    + yer("hastane", 250, 160, 100, 92,
          "<rect x='263' y='184' width='74' height='60' rx='3' fill='#3e4c85'/><circle cx='300' cy='176' r='9' fill='#f4f6fb'/>"
          "<text x='300' y='181' text-anchor='middle' fill='#1d6fa3' font-size='13' font-weight='700'>H</text>"
          + "".join(f"<rect x='{x}' y='{y}' width='11' height='9' fill='#c9d3f2' opacity='.7'/>" for x in (271, 287, 303, 319) for y in (194, 212))
          + "<rect x='293' y='228' width='14' height='16' fill='#24305a'/>")
    # hasta yatağı (dokunulmaz)
    + yatak(36, 196, 112)
    + "<circle cx='54' cy='212' r='8' fill='#f2c9a5'/><path d='M46,208 C48,200 60,200 62,208' fill='#3d2b1f'/>"
    "<rect x='62' y='208' width='84' height='12' rx='5' fill='#7d9bff'/>"
    "<path id='yuz-k' d='M51,215.5 Q54,214 57,215.5' stroke='#1b2340' stroke-width='1' fill='none'/>"
    "<path id='yuz-i' class='iz-gizli' d='M50.5,214.5 Q54,218 57.5,214.5' stroke='#1b2340' stroke-width='1.2' fill='none'/>"
    "<path d='M172,176 L172,248 M164,248 L180,248 M164,178 L178,178' stroke='#c9d3f2' stroke-width='2'/>"
    + "<g id='tup4' class='iz-gizli'>" + akis("M172,214 C170,226 130,212 100,216") + "</g>"
    # yolculuk
    + "<path id='y-t1' d='M100,70 C130,26 170,26 196,64' fill='none' stroke='none'/>"
    "<path id='y-t2' d='M196,64 C232,26 290,26 330,62' fill='none' stroke='none'/>"
    "<path id='y-t3' d='M330,62 C368,100 366,132 310,150' fill='none' stroke='none'/>"
    "<path id='y-t4' d='M310,150 C262,166 200,150 172,196' fill='none' stroke='none'/>"
    + "<g id='tb' class='iz-gizli' transform='translate(100 70)'>" + torba(0, 0, 1.05) + "</g>"
    # yer adları (dokunma sorusunda gizlenir)
    + yazi("l-bagis", 70, 136, ["Bağış"], boy=12, kalin=True)
    + yazi("l-lab", 200, 136, ["Laboratuvar"], boy=12, kalin=True)
    + yazi("l-depo", 330, 136, ["Saklama"], boy=12, kalin=True)
    + yazi("l-hast", 300, 268, ["Hastane"], boy=12, kalin=True)
    + yazi("e-hasta", 92, 262, ["Hasta"], boy=12, renk="#c9d3f2")
    + yazi("k-hedef", 200, 22, ["Gönüllü ve sürekli bağışçılar"], boy=12, renk="#ffd166", kalin=True)
    + "<g id='dayan' class='iz-gizli'>" + kalp(214, 194, 2.0) + "<path d='M204,210 Q214,218 224,210' stroke='#f2c9a5' stroke-width='5' fill='none' stroke-linecap='round'/>"
    "<text x='214' y='234' text-anchor='middle' fill='#ffd166' font-size='11' font-weight='700'>Dayanışma</text></g>"
    + "</svg>"
)

# ---------- Bölüm 5: organ bağışı ve organ nakli ----------
_BOB = "M0,-11 C7,-11 10,-4 8,2 C6,7 7,11 1,11 C-5,11 -9,5 -9,-1 C-9,-7 -6,-11 0,-11 Z M3,-2 C1,-1 1,2 3,3"
def bobrek(x, y, renk, ek=""):
    return f"<g transform='translate({x} {y})'><path d='{_BOB}' fill='{renk}' stroke='#1b2340' stroke-width='1'/>{ek}</g>"


S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Organ bağışı ve organ nakli'>" + _ZEMIN
    + yazi("t-organ", 92, 30, ["ORGAN BAĞIŞI"], boy=15, renk="#ffd166", kalin=True)
    + yazi("t-nakil", 286, 30, ["ORGAN NAKLİ"], boy=15, renk="#ffd166", kalin=True)
    # bağışçı ve izin belgesi
    + "<g id='obag' class='iz-gizli'>" + kisi(52, 128, govde="#57d68d", s=1.45) + "</g>"
    + "<g id='izin' class='iz-gizli'><rect x='86' y='56' width='44' height='54' rx='3' fill='#f4f6fb'/>"
    "<path d='M92,66 L124,66 M92,74 L124,74 M92,82 L116,82' stroke='#7d8bb8' stroke-width='1.6'/>"
    "<path d='M98,96 L105,103 L120,88' stroke='#2f9e6e' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
    "<text x='108' y='124' text-anchor='middle' fill='#fff' font-size='12' font-weight='700'>izin</text></g>"
    + yazi("e-kendi", 52, 148, ["kendi isteği"], boy=11, renk="#c9d3f2")
    + "<g id='aile' class='iz-gizli'>" + kisi(38, 206, govde="#f4a261", s=1.05) + kisi(66, 206, govde="#f28482", kiz=True, s=1.0)
    + kisi(90, 206, govde="#7d9bff", s=.7) + "</g>"
    + yazi("e-aile", 62, 222, ["ya da ailesi"], boy=11, renk="#c9d3f2")
    # hasta
    + "<g id='hst' class='iz-gizli'><circle cx='286' cy='62' r='15' fill='#f2c9a5'/><path d='M272,57 C274,44 298,44 300,57' fill='#3d2b1f'/>"
    "<path d='M256,84 Q256,78 262,78 L310,78 Q316,78 316,84 L314,180 Q314,186 308,186 L264,186 Q258,186 258,180 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<path d='M256,86 L244,150 M316,86 L328,150' stroke='#2c3866' stroke-width='12' stroke-linecap='round'/>"
    + bobrek(272, 148, "#e07a8a") + "</g>"
    + "<g id='bozuk' class='iz-gizli'>" + bobrek(300, 148, "#7a7f92", "<path d='M-3,-8 L1,-3 L-2,1 L2,6' stroke='#1b2340' stroke-width='1.4' fill='none'/>") + "</g>"
    + yazi("e-bobrek", 352, 152, ["böbrek"], boy=11, renk="#c9d3f2")
    + "<path id='y-yeni' d='M150,82 C200,60 260,90 300,148' fill='none' stroke='none'/>"
    + "<g id='yeni' class='iz-gizli' transform='translate(150 82)'><circle r='15' fill='#57d68d' opacity='.25'/>" + bobrek(0, 0, "#e07a8a") + "</g>"
    + yazi("e-kaynak", 286, 206, ["canlı kişiden ya da kadavradan"], boy=11, renk="#c9d3f2")
    # kurallar
    + yazi("k-18", 224, 230, ["18 yaş üstü, akli dengesi yerinde"], boy=12, kalin=True)
    + yazi("k-sira", 224, 252, ["1. kan ve doku uyumu  →  2. tıbbi aciliyet"], boy=12, renk="#ffd166", kalin=True)
    + yazi("k-ayrim", 224, 274, ["Ayrım yok: cinsiyet, ırk, din, maddi durum"], boy=12, kalin=True)
    + "<g id='dyn' class='iz-gizli'>" + kalp(186, 160, 1.8) + "</g>"
    + "</svg>"
)

IZLE = {
    "baslik": "Kan ve organ bağışı",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "18–65 yaş arası, {50|30} kg üstü, sağlıklı kişiler kan verebilir."},
            {"i": 2, "c": "Kan bağışı 4 adımdır: kayıt, {muayene|ameliyat}, kan alma, ikram ve dinlenme."}],
    "bolumler": [
        {
            "baslik": "Kan bağışı nedir?",
            "sahne": S1,
            "adimlar": [
                {"s": "Duru, okulunun duvarlarında kan bağışı afişleri gördü. Öğretmeni, önümüzdeki hafta okulda Kızılay için kan bağışı yapılacağını söyledi.",
                 "ac": ["afis", "duru", "e-duru"], "vurgu": ["afis"], "isaret": "afis"},
                {"s": "Kan, insan yaşamı için hayati öneme sahiptir. Ameliyatlar, uzun süren hastalıklar ve kan hastalıkları nedeniyle birçok insan kana ihtiyaç duyabilir.",
                 "ac": ["k-ihtiyac"], "vurgu": ["hasta", "k-ihtiyac"], "isaret": "hasta"},
                {"s": "İhtiyaç duyulan bu kanın gönüllü ve sağlıklı kişiler tarafından verilmesine kan bağışı denir.",
                 "ac": ["bagisci", "gonullu", "e-bag", "t-bagis"], "vurgu": ["t-bagis", "bagisci"], "isaret": "bagisci"},
                {"s": "Bağışçının verdiği kan, ona ihtiyacı olan bir hastaya ulaşır.",
                 "ac": ["torba"], "kapa": ["t-bagis", "k-ihtiyac"], "yol": {"n": "torba", "p": ["y-torba"]}, "isaret": "torba", "sure": 3600},
                {"s": "Kan bağışı yapmak için Türk Kızılaya veya hastanelerde bulunan ilgili birimlere başvurulabilir.",
                 "ac": ["tup", "bina-k", "bina-h", "e-bina"], "vurgu": ["bina-k", "bina-h"], "isaret": "bina-k"},
                {"s": "Akılda kalsın: Kan bağışını gönüllü ve sağlıklı kişiler yapar.", "ac": ["t-bagis"], "vurgu": ["t-bagis", "bagisci"], "isaret": "t-bagis"},
            ],
            "ozet": [1, 2, 4, 5],
            "ara": {"sonra": 3, "soru": "Kanı bağışlayan kişi hangisiydi? Dokun.", "hedef": "bagisci", "dokun": ["duru", "bagisci", "hasta"]},
            "sor": {"soru": "Birçok insan neden kana ihtiyaç duyabilir?",
                    "secenekler": ["Ameliyat ve hastalıklar nedeniyle", "Spor yaptıkları için"], "dogru": 0,
                    "ipucu": "Animasyonda yatakta yatan kişiyi hatırla. Ona neden kan gerekiyordu?"},
        },
        {
            "baslik": "Kimler kan verebilir?",
            "sahne": S2,
            "adimlar": [
                {"s": "Herkes kan verebilir mi? Kan bağışçısı olmanın bazı şartları vardır.", "ac": ["t-sart"], "vurgu": ["t-sart"], "isaret": "t-sart"},
                {"s": "Bağışçı 18 ile 65 yaş arasında olmalıdır. 18 yaşından küçükler kan bağışı yapamaz.",
                 "ac": ["kart-yas", "not18"], "vurgu": ["kart-yas", "not18"], "isaret": "kart-yas"},
                {"s": "Bağışçının ağırlığı 50 kilogramın üzerinde olmalıdır.", "ac": ["kart-kilo"], "vurgu": ["kart-kilo"], "isaret": "kart-kilo"},
                {"s": "Bağışçının önemli bir sağlık problemi olmamalıdır. Yani sağlıklı olmalıdır.", "ac": ["kart-sag"], "vurgu": ["kart-sag"], "isaret": "kart-sag"},
                {"s": "Kan veren biri bir süre beklemelidir. Kadınlar dört ayda bir kan verebilir.",
                 "kapa": ["not18"], "ac": ["aylar", "tk-k"], "vurgu": ["tk-k"], "isaret": "tk-k"},
                {"s": "Erkekler ise üç ayda bir kan verebilir.", "ac": ["tk-e"], "vurgu": ["tk-e"], "isaret": "tk-e"},
                {"s": "Akılda kalsın: 18 ile 65 yaş arasında, 50 kilogramın üzerinde ve sağlıklı olmak gerekir.",
                 "kapa": ["aylar", "tk-k", "tk-e"], "vurgu": ["kart-yas", "kart-kilo", "kart-sag"], "isaret": "kart-kilo"},
            ],
            "ozet": [4, 5, 6],
            "ara": {"sonra": 3, "soru": "48 kilogram olan biri hangi şarta uymaz? Dokun.", "hedef": "kart-kilo", "dokun": ["kart-yas", "kart-kilo", "kart-sag"]},
            "sor": {"soru": "Ayşe Hanım ocak ayında kan verdi. Şubat ayında yeniden kan verebilir mi?",
                    "secenekler": ["Hayır, kadınlar dört ayda bir verebilir", "Evet, bir ay beklemek yeterli"], "dogru": 0,
                    "ipucu": "Kan veren biri bir süre beklemeliydi. Kadınlar için bu süre ne kadardı?"},
        },
        {
            "baslik": "Kan bağışında 4 adım",
            "sahne": S3,
            "adimlar": [
                {"s": "Kan bağışı dört adımda yapılır. Bir bağışçıyla birlikte adım adım gidelim.", "vurgu": ["bg"], "isaret": "bg"},
                {"s": "Birinci adım kayıttır. Bağışçı, kan verip veremeyeceğini anlamak için Bağışçı Bilgi Formu'nu doldurur.",
                 "ac": ["l-1"], "vurgu": ["ist1", "l-1"], "yol": {"n": "bg", "p": ["y-b1"]}, "isaret": "ist1"},
                {"s": "İkinci adım doktor muayenesidir. Doktor, doldurulan formu değerlendirir ve bağışçıyı kısa bir muayeneden geçirir.",
                 "ac": ["l-2"], "vurgu": ["ist2", "l-2"], "yol": {"n": "bg", "p": ["y-b2"]}, "isaret": "ist2"},
                {"s": "Üçüncü adım kan alma işlemidir. Şartlar uygunsa uzman hemşireler, temiz ortamda ve tek kullanımlık malzemelerle kanı alır.",
                 "ac": ["l-3", "dolum", "tup3"], "vurgu": ["ist3", "l-3"], "yol": {"n": "bg", "p": ["y-b3"]}, "isaret": "ist3"},
                {"s": "Dördüncü adım ikram ve dinlenmedir. Bağışçının 10 ile 15 dakika dinlenmesi faydalıdır.",
                 "kapa": ["tup3"], "ac": ["l-4", "saat"], "vurgu": ["ist4", "l-4"], "yol": {"n": "bg", "p": ["y-b4"]}, "isaret": "saat"},
                {"s": "Bu sırada ikram edilen meyve suyu, sıvı kaybının giderilmesinde etkilidir.", "kapa": ["saat"], "vurgu": ["ist4"], "isaret": "ist4"},
                {"s": "Akılda kalsın: Kayıt, doktor muayenesi, kan alma işlemi, ikram ve dinlenme.",
                 "vurgu": ["l-1", "l-2", "l-3", "l-4"], "isaret": "l-1"},
            ],
            "ozet": [2, 5, 6],
            "ara": {"sonra": 3, "soru": "Bağışçı formu hangi adımda doldurmuştu? Dokun.", "hedef": "ist1", "dokun": ["ist1", "ist2", "ist3", "ist4"]},
            "sor": {"soru": "Kayıttan sonra, kan alınmadan önce yapılan adıma dokun.", "hedef": "ist2", "ad": "Doktor muayenesi",
                    "ipucu": "Kan alınmadan önce bağışçının kan verip veremeyeceğine bakılır."},
        },
        {
            "baslik": "Kanın yolculuğu",
            "sahne": S4,
            "adimlar": [
                {"s": "Bağışlanan kan nereye gider? Bir kan torbasının yolculuğunu izleyelim.",
                 "ac": ["tb", "l-bagis"], "vurgu": ["tb"], "isaret": "tb"},
                {"s": "Kan, uzman kişiler tarafından modern laboratuvarlarda çeşitli testlerden geçirilir.",
                 "ac": ["l-lab"], "vurgu": ["lab", "l-lab"], "sinif": {"mikro": "+iz-yavas"}, "yol": {"n": "tb", "p": ["y-t1"]}, "isaret": "lab"},
                {"s": "Testlerden sonra kan, temiz ortamlarda saklanır.",
                 "ac": ["l-depo"], "vurgu": ["depo", "l-depo"], "sinif": {"mikro": "-iz-yavas"}, "yol": {"n": "tb", "p": ["y-t2"]}, "isaret": "depo"},
                {"s": "Sonra kan, ihtiyacı olan kişiler için hastanelere ulaştırılır.",
                 "ac": ["l-hast"], "vurgu": ["hastane", "l-hast"], "yol": {"n": "tb", "p": ["y-t3"]}, "isaret": "hastane"},
                {"s": "Hastanede kan, ona ihtiyacı olan hastaya verilir.",
                 "kapa": ["yuz-k"], "ac": ["tup4", "yuz-i"], "yol": {"n": "tb", "p": ["y-t4"]}, "isaret": "e-hasta"},
                {"s": "Türk Kızılay, ülkemizin ihtiyacı olan kanın tamamını gönüllü ve sürekli bağışçılardan karşılamayı hedefler.",
                 "ac": ["k-hedef"], "vurgu": ["k-hedef"], "isaret": "k-hedef"},
                {"s": "Bu yüzden düzenli kan bağışı çok önemlidir. Kan bağışı, insanların hayatını kurtarır ve toplumsal dayanışmayı güçlendirir.",
                 "ac": ["dayan"], "vurgu": ["dayan"], "isaret": "dayan"},
                {"s": "Akılda kalsın: Kan bağışı, yardımlaşmanın ve dayanışmanın güzel bir örneğidir.", "vurgu": ["dayan"], "isaret": "dayan"},
            ],
            "ozet": [1, 2, 3, 6],
            "ara": {"sonra": 3, "soru": "Kan, testlerden sonra nerede saklanıyordu? Dokun.", "hedef": "depo", "dokun": ["bagis", "lab", "depo", "hastane"]},
            "sor": {"soru": "Bağışlanan kanın testlerden geçirildiği yere dokun.", "hedef": "lab", "ad": "Laboratuvar",
                    "ipucu": "Testleri uzman kişiler yapar. Anlatımın ikinci adımını hatırla."},
        },
        {
            "baslik": "Organ bağışı ve organ nakli",
            "sahne": S5,
            "adimlar": [
                {"s": "Organ bağışı da insanların yaşamı ve yaşam kalitesi için çok önemlidir.",
                 "ac": ["t-organ"], "vurgu": ["t-organ"], "isaret": "t-organ"},
                {"s": "Organ bağışı, kişinin doku ve organlarının başka hastaların tedavisi için kullanılmasına izin vermesidir.",
                 "ac": ["obag", "izin"], "vurgu": ["izin"], "isaret": "izin"},
                {"s": "Bu izni kişi hayattayken kendi isteğiyle verebilir. Kişi hayatını kaybettikten sonra ailesi de izin verebilir.",
                 "ac": ["e-kendi", "aile", "e-aile"], "vurgu": ["aile"], "isaret": "aile"},
                {"s": "Bazen vücuttaki bir organ görevini yapamaz. Bu hastanın bir böbreği görevini yapamıyor.",
                 "ac": ["t-nakil", "hst", "bozuk", "e-bobrek"], "sinif": {"bozuk": "+iz-kotu"}, "isaret": "bozuk"},
                {"s": "Bu organın yerine sağlam bir organın ameliyatla nakledilmesine organ nakli denir. Organ, canlı bir kişiden ya da yaşamını yitirmiş birinden, yani kadavradan alınabilir.",
                 "ac": ["yeni", "e-kaynak"], "sinif": {"bozuk": "-iz-kotu", "yeni": "+iz-iyi"}, "yol": {"n": "yeni", "p": ["y-yeni"]}, "isaret": "yeni"},
                {"s": "On sekiz yaşından büyük ve akli dengesi yerinde olan herkes organ bağışı yapabilir.",
                 "ac": ["k-18"], "vurgu": ["k-18"], "isaret": "k-18"},
                {"s": "Bağışlanan organ hastaya verilirken önce kan ve doku uyumuna, sonra tıbbi aciliyete bakılır. Cinsiyet, ırk, din ve maddi durum ayrımı yapılmaz.",
                 "ac": ["k-sira", "k-ayrim"], "vurgu": ["k-sira"], "isaret": "k-sira"},
                {"s": "Akılda kalsın: Organ bağışı gönüllülüğe dayanır. Kan ve organ bağışı, dayanışmanın en güzel örneklerindendir.",
                 "kapa": ["e-kendi", "e-aile"], "ac": ["dyn"], "vurgu": ["izin", "dyn"], "isaret": "dyn"},
            ],
            "ozet": [1, 2, 4, 6],
            "ara": {"sonra": 4, "soru": "Organ nakli kime yapıldı? Dokun.", "hedef": "hst", "dokun": ["obag", "aile", "hst"], "es": {"yeni": "hst"}, "gizle": ["t-organ", "t-nakil"]},
            "sor": {"soru": "Organ bağışı için izni kim verebilir?",
                    "secenekler": ["Kişinin kendisi ya da ailesi", "Yalnızca hastanın doktoru"], "dogru": 0,
                    "ipucu": "Organ bağışı gönüllülüğe dayanır. Bu kararı kim verebilir, düşün."},
        },
    ],
    "kartlar": {
        "Kan Bağışı": {"bolum": 0, "kadar": 3, "vurgu": ["t-bagis", "bagisci"], "klip": [1, 5]},
        "Kimler Kan Verebilir?": {"bolum": 1, "kadar": 6, "vurgu": ["kart-yas", "kart-kilo", "kart-sag"], "klip": [1, 6]},
        "Kan Bağışında 4 Adım": {"bolum": 2, "kadar": 5, "vurgu": ["l-1", "l-2", "l-3", "l-4"], "klip": [1, 6]},
        "Organ Bağışı": {"bolum": 4, "kadar": 3, "vurgu": ["izin", "aile"], "klip": [1, 3]},
        "Organ Nakli": {"bolum": 4, "kadar": 5, "vurgu": ["yeni", "t-nakil"], "klip": [3, 5]},
        "Organ Bağışının Kuralları": {"bolum": 4, "kadar": 7, "vurgu": ["k-18", "k-sira", "k-ayrim"], "klip": [5, 7]},
        "Toplumsal Dayanışma": {"bolum": 3, "kadar": 7, "vurgu": ["dayan"], "klip": [5, 8]},
    },
}
