# Fen u3k9 — Boşaltım Sistemi ve Organları · İzle verisi (kitap s. 130, 132, 133, 134)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 130: "Kanı süzerek kandaki atıkları ve fazla suyu vücuttan atan sisteme boşaltım sistemi denir." Böbrekler, üreter (idrar
#           borusu), mesane (idrar kesesi), üretra (idrar kanalı).
#   s. 132: Görsel 3.4.1 ve organ kutuları: böbrekler kanı süzer (filtreler), yararlı maddelerin tekrar kana geçmesini sağlar; fazla su,
#           tuz, vitamin, hormon, üre gibi atık maddeleri kandan uzaklaştırır; kandan süzülen atık maddeler idrarı oluşturur. Üreter
#           idrarı mesaneye ileten boru şeklindeki yapılar; mesane idrarın vücut dışına atılıncaya kadar depolandığı yer, kaslı yapı,
#           belirli doluluğa ulaşınca boşaltım ihtiyacı; üretra ile idrar vücuttan uzaklaştırılır; "birbiriyle uyumlu çalışan … dört
#           temel yapı ve organ".
#   s. 133: Bilgi Bankası (karaciğer: sindirim sonucu oluşan zararlı maddeleri daha az zararlı maddelere dönüştürür); Boşaltıma
#           Yardımcı Diğer Organlar (kalın bağırsak, deri, akciğerler).
#   s. 134: Bağlantı Noktası: tüketilen sıvı miktarına bağlı olarak tuvalete gitme ihtiyacının değiştiği durumları ve atıklar
#           uzaklaştırılırken organların sırasını düşünme. Kitap sonucu öğrenciye bırakıyor; bölüm 5'teki sonuç s. 132'den türetildi
#           (böbrek fazla suyu uzaklaştırır → atıklar idrarı oluşturur → mesane belirli doluluğa ulaşınca boşaltım ihtiyacı).
# Önceki konudan: bölüm 5 adım 2 "içtiğimiz su sindirim sisteminde emilerek kana geçer" (u3k1, s. 95: emilim, kana geçme; kalın
#   bağırsakta suyun emilimi).
# Bilerek alınmayanlar (Kemal'in onayı): Bora'nın hikâyesi (s. 129; metinli test sorusunun ve bir test sorusunun cevabı; bölüm 5'te
#   terleme anılmaz), Etkinlik Noktası-15'in grup adımları, performans görevi (model), Kontrol Noktası tablosu, karekod videoları.
# Kitap dışı basitleştirmeler (anlatımda iddia edilmez ya da "gösteriyoruz" denir): böbreğin içinin yakın çekim çizimi, süzülmenin
#   kesikli "süzgeç" çizgileriyle gösterilmesi, böbreğe gelen ve dönen damarlar, maddelerin renkli noktalarla gösterilmesi
#   (yararlı maddeler yeşil; fazla su mavi, tuz beyaz, üre sarı), mesanenin dolmasının sarı seviyeyle gösterilmesi, karaciğerde
#   zararlı maddenin kırmızıdan turuncuya dönmesi, ter damlaları, termometre, su bardağı. Organların yerleri ve biçimleri basitleştirildi.

_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
_DOKU = "#2c3866"
_KENAR = "#3e4c85"


def svg(aria, ic):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{aria}'>" + _ZEMIN + ic + "</svg>")


def etiket(id_, x1, y1, x2, y2, tx, ty, satirlar, sag=True, boy=13):
    anc = "start" if sag else "end"
    t = "".join(f"<text x='{tx}' y='{ty + 15 * i}' text-anchor='{anc}' fill='{'#fff' if i == 0 else '#c9d3f2'}' font-size='{boy if i == 0 else boy - 2}'>{s_}</text>"
                for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.3'/>{t}</g>"


def yazi(id_, x, y, satirlar, anc="middle", boy=13, renk="#fff", kalin=False, ara=16, sinif=""):
    k = " font-weight='700'" if kalin else ""
    t = "".join(f"<text x='{x}' y='{y + ara * i}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{k}>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli{(' ' + sinif) if sinif else ''}'>{t}</g>"


def liste(id_, x, y, baslik, satirlar, renk, boy=11):
    t = f"<text x='{x}' y='{y}' text-anchor='middle' fill='{renk}' font-size='{boy + 1}' font-weight='700'>{baslik}</text>"
    t += "".join(f"<text x='{x}' y='{y + 16 + 15 * i}' text-anchor='middle' fill='#fff' font-size='{boy}'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'>{t}</g>"


def yol(id_, d):
    return f"<path id='{id_}' d='{d}' fill='none' stroke='none'/>"


def noktalar(id_, x, y, liste_, gizli=True):
    """Hareket eden nokta kümesi (kendi merkezi 0,0): liste_ = [(dx, dy, r, renk)]."""
    ic = "".join(f"<circle cx='{a}' cy='{b}' r='{r}' fill='{c}' stroke='#fff' stroke-width='{r * .2:.2f}'/>" for a, b, r, c in liste_)
    return f"<g id='{id_}'" + (" class='iz-gizli'" if gizli else "") + f" transform='translate({x} {y})'>{ic}</g>"


KAN, YARARLI, SU, TUZ, URE = "#e63946", "#57d68d", "#5aa9ff", "#f1f3f8", "#f2c94c"
IDRAR = "#f2c94c"


def fasulye(cx, cy, yon=1, w=1.0):
    """Böbrek biçimi; yon=1 girinti sağda (resimde soldaki böbrek), yon=-1 girinti solda."""
    def p(dx, dy): return f"{cx + yon * dx * w:.1f},{cy + dy * w:.1f}"
    return (f"M{p(0, -17)} C{p(-14, -17)} {p(-13, 17)} {p(0, 17)} C{p(9, 17)} {p(11, 9)} {p(7, 4)} "
            f"C{p(4, 1)} {p(4, -1)} {p(7, -4)} C{p(11, -9)} {p(9, -17)} {p(0, -17)} Z")


# =====================================================================================================================
# Böbreğin içi (yakın çekim ayrıntısı). Ekran koordinatlarında çizilir, kameranın penceresine küçültülerek yerleştirilir:
#   kamera: scale(8) translate(-147px, -131.25px) → pencere x 147–197, y 131.25–168.75 (resimde soldaki böbrek, merkez 172,150).
# =====================================================================================================================
TX, TY, OL = 147, 131.25, 8

_B_DIS = "M165,30 C40,30 40,270 165,270 C225,270 248,215 225,185 C210,168 210,132 225,115 C248,85 225,30 165,30 Z"
_B_IC = "M165,64 C80,64 80,236 165,236 C198,236 212,210 200,192 C190,176 190,124 200,108 C212,90 198,64 165,64 Z"
_Y_KAN = "M400,120 L250,124 C232,126 222,128 214,128 C180,110 140,82 108,72"
_Y_GERI = "M108,72 C78,110 70,190 106,230 C148,214 190,182 214,172 L250,176 L400,180"
_Y_IDRAR = "M108,72 C150,108 190,138 212,152 C226,172 236,222 240,300"

DETAY = (
    "<rect width='400' height='300' fill='#1b2340'/>"
    f"<path d='{_B_DIS}' fill='#b5485a' stroke='#e07a8c' stroke-width='3'/>"
    f"<path d='{_B_IC}' fill='#8e3346'/>"
    # süzme bölgesi (kitap dışı çizim: kesikli "süzgeç" çizgileri)
    "<g id='suzgec' data-tik='1'>"
    "<path d='M165,44 C58,44 58,256 165,256' stroke='#fff' stroke-width='3' stroke-dasharray='2 7' fill='none' opacity='.6' stroke-linecap='round'/>"
    "<path d='M165,54 C70,54 70,246 165,246' stroke='#fff' stroke-width='3' stroke-dasharray='2 7' fill='none' opacity='.45' stroke-linecap='round'/></g>"
    # damarlar (kan gelir: kırmızı; süzülen kan döner: mavi) ve üreter
    "<g id='d-gelen'><path d='M400,120 L250,124 C232,126 222,128 214,128' stroke='#c1121f' stroke-width='16' fill='none'/>"
    "<path d='M214,128 C180,110 140,82 108,72 M214,128 C176,132 130,142 92,150' stroke='#c1121f' stroke-width='6' fill='none' stroke-linecap='round'/></g>"
    "<g id='d-donen'><path d='M214,172 L250,176 L400,180' stroke='#3a5bd9' stroke-width='16' fill='none'/>"
    "<path d='M106,230 C148,214 190,182 214,172 M92,186 C140,180 180,176 214,172' stroke='#3a5bd9' stroke-width='6' fill='none' stroke-linecap='round'/></g>"
    "<g id='ureter-d'><path d='M196,128 C214,134 224,146 222,160 C232,190 238,240 240,300' stroke='#e9b949' stroke-width='16' fill='none' stroke-linecap='round'/>"
    "<path d='M196,128 C212,136 218,146 216,156' stroke='#ffe08a' stroke-width='4' fill='none' stroke-linecap='round' opacity='.7'/></g>"
    + yol("y-kan", _Y_KAN) + yol("y-geri", _Y_GERI) + yol("y-idrar", _Y_IDRAR)
    + noktalar("kan", 400, 120, [(-8, -3, 6, KAN), (6, 4, 6, KAN), (0, -10, 4, YARARLI), (-4, 9, 4, YARARLI),
                                  (10, -7, 3.5, SU), (-12, 6, 3.5, TUZ), (12, 9, 3.5, URE)])
    + noktalar("yararli", 108, 72, [(-7, -2, 6, KAN), (6, 3, 6, KAN), (0, -9, 4, YARARLI), (-2, 9, 4, YARARLI)])
    + noktalar("atik", 108, 72, [(-5, -3, 4, SU), (5, -4, 4, TUZ), (0, 5, 4, URE), (8, 5, 3.5, SU)])
)

EKRAN2 = (
    yazi("l-kan", 322, 100, ["Kan böbreğe gelir"], boy=14, renk="#ff8a95", kalin=True)
    + yazi("l-suzgec", 20, 24, ["Kan süzülür"], anc="start", boy=14, renk="#ffd166", kalin=True)
    + yazi("l-yararli", 322, 208, ["Yararlı maddeler", "tekrar kana geçer"], boy=13, renk="#8ff0b4", kalin=True)
    + yazi("l-atik", 322, 252, ["Fazla su, tuz, vitamin,", "hormon, üre"], boy=13, renk="#c9d3f2", kalin=True)
    + yazi("l-idrar", 256, 286, ["İdrar"], anc="start", boy=14, renk=IDRAR, kalin=True)
)

# =====================================================================================================================
# Sahne 1: vücut (önden) — bölüm 1, 2 (yakın çekim), 3, 5
# =====================================================================================================================
_UR_SOL = "M181,156 C186,176 190,204 193,228"
_UR_SAG = "M219,158 C214,178 210,204 207,228"
_MESANE = "M182,230 C182,222 218,222 218,230 C222,248 212,260 200,260 C188,260 178,248 182,230 Z"
_SEVIYE = {"m1": "M185,250 C189,257 211,257 215,250 C210,253 190,253 185,250 Z",
           "m2": "M182,241 C183,254 190,259 200,259 C210,259 217,254 218,241 C210,244 190,244 182,241 Z",
           "m3": "M182,231 C181,250 190,259 200,259 C210,259 219,250 218,231 C210,234 190,234 182,231 Z"}

GOVDE_IC = (
    f"<path d='M150,96 L136,200' stroke='{_DOKU}' stroke-width='16' stroke-linecap='round'/>"
    f"<path d='M250,96 L264,200' stroke='{_DOKU}' stroke-width='16' stroke-linecap='round'/>"
    f"<rect x='189' y='58' width='22' height='30' fill='{_DOKU}'/>"
    f"<path d='M150,92 Q150,84 158,84 L242,84 Q250,84 250,92 L254,282 Q254,292 244,292 L156,292 Q146,292 146,282 Z' fill='{_DOKU}' stroke='{_KENAR}' stroke-width='2'/>"
    f"<circle cx='200' cy='36' r='24' fill='{_DOKU}' stroke='{_KENAR}' stroke-width='2'/>"
    "<circle cx='191' cy='30' r='2.6' fill='#c9d3f2'/><circle cx='209' cy='30' r='2.6' fill='#c9d3f2'/>"
    "<path d='M193,46 Q200,50 207,46' stroke='#c9d3f2' stroke-width='1.6' fill='none' stroke-linecap='round'/>"
    # damarlar (kitap dışı çizim; dokunulamaz)
    "<g id='damar' opacity='.75'><path d='M196,92 L196,222 M196,150 L186,150' stroke='#c1121f' stroke-width='3' fill='none'/>"
    "<path d='M204,92 L204,222 M204,152 L214,152' stroke='#3a5bd9' stroke-width='3' fill='none'/></g>"
    "<g id='akis' class='iz-gizli'><path d='M196,92 L196,150 L186,150' class='iz-akis' stroke='#ffb3ba' stroke-width='1.6' fill='none'/>"
    "<path d='M214,152 L204,152 L204,92' class='iz-akis' stroke='#b9c8ff' stroke-width='1.6' fill='none'/></g>"
    # boşaltım organları
    f"<g id='bobrek' data-tik='1'><path d='{fasulye(172, 150, 1)}' fill='#b5485a' stroke='#e07a8c' stroke-width='1.2'/>"
    f"<path d='{fasulye(228, 152, -1)}' fill='#b5485a' stroke='#e07a8c' stroke-width='1.2'/></g>"
    f"<g id='ureter' data-tik='1'><path d='{_UR_SOL}' stroke='#e9b949' stroke-width='3.2' fill='none' stroke-linecap='round'/>"
    f"<path d='{_UR_SAG}' stroke='#e9b949' stroke-width='3.2' fill='none' stroke-linecap='round'/></g>"
    f"<g id='mesane' data-tik='1'><path d='{_MESANE}' fill='#b57bc0' stroke='#e0b0e8' stroke-width='1.4'/>"
    + "".join(f"<path id='{k}' class='iz-gizli' d='{d}' fill='{IDRAR}' opacity='.9'/>" for k, d in _SEVIYE.items()) + "</g>"
    "<path id='uretra' data-tik='1' d='M200,260 L200,288' stroke='#e0b0e8' stroke-width='3.6' fill='none' stroke-linecap='round'/>"
    # yakın çekim
    "<circle id='buyutec' class='iz-gizli' cx='172' cy='150' r='22' fill='none' stroke='#ffd166' stroke-width='2'/>"
    f"<g id='dic' class='iz-gizli'><g transform='translate({TX} {TY}) scale({1 / OL})'>" + DETAY + "</g></g>"
    # hareket edenler
    + yol("y-ur", "M181,156 C186,176 190,204 193,232 C195,240 198,248 200,252")
    + yol("y-ut", "M200,254 L200,298")
    + yol("y-su", "M74,92 C110,70 160,56 200,50 L200,96 C196,120 186,136 176,146")
    + noktalar("dml", 181, 156, [(0, 0, 3, IDRAR)])
    + noktalar("dml2", 181, 156, [(0, 0, 3, IDRAR)])
    + noktalar("dml3", 200, 254, [(0, 0, 3, IDRAR)])
    + noktalar("su", 74, 92, [(0, 0, 3.4, SU), (5, -4, 2.6, SU)])
)

BARDAK = ("<g id='bardak' class='iz-gizli'><path d='M50,74 L56,112 L80,112 L86,74 Z' fill='#9ad1ff' opacity='.25' stroke='#cfe8f5' stroke-width='2'/>"
          "<path d='M53,88 L57,110 L79,110 L83,88 Z' fill='#5aa9ff' opacity='.75'/></g>")

GOVDE = svg("Boşaltım sistemi: vücutta yerleri", (
    f"<g id='kamera' class='iz-kamera' style='--yakin: scale({OL}) translate(-{TX}px, -{TY}px)'>" + GOVDE_IC + "</g>"
    + BARDAK
    + yazi("t-sistem", 318, 26, ["BOŞALTIM SİSTEMİ"], boy=15, renk="#ffd166", kalin=True)
    + yazi("t-tanim", 66, 112, ["Kanı süzer,", "atıkları ve", "fazla suyu atar."], boy=13, renk="#fff", kalin=True)
    + yazi("t-uyum", 66, 236, ["4 yapı ve organ", "uyumlu çalışır"], boy=12, renk="#8ff0b4", kalin=True)
    + etiket("e-bobrek", 240, 146, 266, 140, 270, 144, ["Böbrekler"])
    + etiket("e-ureter", 214, 192, 266, 192, 270, 190, ["Üreter", "(idrar borusu)"])
    + etiket("e-mesane", 219, 242, 266, 238, 270, 236, ["Mesane", "(idrar kesesi)"])
    + etiket("e-uretra", 202, 278, 266, 278, 270, 276, ["Üretra", "(idrar kanalı)"])
    + liste("t-yol", 66, 40, "İDRARIN YOLU", ["Böbrek", "↓ Üreter", "↓ Mesane", "↓ Üretra", "↓ Dışarı"], "#ffd166", boy=12)
    + yazi("t-ihtiyac", 66, 252, ["Tuvalet", "ihtiyacı!"], boy=14, renk="#ffd166", kalin=True, sinif="iz-kipir")
    + yazi("t-soru5", 330, 60, ["Sıvı miktarı", "tuvalet ihtiyacını", "nasıl değiştirir?"], boy=13, renk="#ffd166", kalin=True)
    + liste("t-cok", 66, 150, "ÇOK SIVI", ["daha çok idrar", "mesane daha", "çabuk dolar"], "#9ad1ff")
    + liste("t-az", 66, 224, "AZ SIVI", ["daha az idrar", "mesane daha", "geç dolar"], "#ffb38a")
    + liste("t-sira", 330, 112, "SIRAYLA", ["1. Böbrekler süzer", "2. Üreter iletir", "3. Mesane biriktirir", "4. Üretra dışarı atar"], "#8ff0b4")
    + EKRAN2
))

# =====================================================================================================================
# Sahne 2: boşaltıma yardımcı diğer organlar (deri, akciğerler, kalın bağırsak, karaciğer)
# =====================================================================================================================
_AK_SAG = "M195,98 C186,92 170,94 164,108 C158,126 158,150 160,168 C172,172 186,170 196,164 Z"
_AK_SOL = "M205,98 C214,92 230,94 236,108 C242,126 242,150 240,168 C228,172 214,170 206,164 Z"
_KARAC = "M150,184 C160,174 206,172 216,180 C216,194 196,206 168,206 C156,206 148,196 150,184 Z"
_BAG = "M168,268 L168,220 C168,216 170,214 174,214 L230,214 C234,214 236,216 236,220 L236,264 C236,274 226,280 212,282"
_TER = [(178, 32), (222, 32), (138, 150), (262, 160), (150, 250), (250, 244)]

YARDIM = svg("Boşaltıma yardımcı organlar", (
    # deri (vücudun dış yüzeyi; dokunulabilir)
    "<g id='deri' data-tik='1'>"
    f"<path d='M150,96 L136,200' stroke='{_DOKU}' stroke-width='16' stroke-linecap='round'/>"
    f"<path d='M250,96 L264,200' stroke='{_DOKU}' stroke-width='16' stroke-linecap='round'/>"
    f"<rect x='189' y='58' width='22' height='30' fill='{_DOKU}'/>"
    f"<path d='M150,92 Q150,84 158,84 L242,84 Q250,84 250,92 L254,282 Q254,292 244,292 L156,292 Q146,292 146,282 Z' fill='{_DOKU}' stroke='#8fa3e0' stroke-width='2.4'/>"
    f"<circle cx='200' cy='36' r='24' fill='{_DOKU}' stroke='#8fa3e0' stroke-width='2.4'/></g>"
    "<circle cx='191' cy='30' r='2.6' fill='#c9d3f2'/><circle cx='209' cy='30' r='2.6' fill='#c9d3f2'/>"
    "<path d='M196,42 L200,46 L204,42' stroke='#c9d3f2' stroke-width='1.4' fill='none'/>"
    # ince bağırsak (dokunulamaz, soluk)
    "<path d='M182,230 C192,224 212,226 218,234 C222,244 204,248 192,244 C182,240 186,256 200,258 C214,260 222,252 220,246' stroke='#e9a38f' stroke-width='5' fill='none' opacity='.35'/>"
    "<path d='M200,60 L200,98' stroke='#cfe8f5' stroke-width='5' fill='none'/>"
    f"<g id='akc' data-tik='1'><path d='{_AK_SAG}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.2'/><path d='{_AK_SOL}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.2'/></g>"
    f"<path id='karac' data-tik='1' d='{_KARAC}' fill='#9c4a3a' stroke='#c9725f' stroke-width='1.2'/>"
    f"<path id='bagirsak' data-tik='1' d='{_BAG}' stroke='#c98b5a' stroke-width='9' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
    # ter damlaları, gazlar, atıklar
    + "<g id='ter' class='iz-gizli iz-kipir'>" + "".join(f"<path d='M{x},{y - 6} C{x - 4},{y} {x - 4},{y + 4} {x},{y + 4} C{x + 4},{y + 4} {x + 4},{y} {x},{y - 6} Z' fill='{SU}' stroke='#fff' stroke-width='.8'/>" for x, y in _TER) + "</g>"
    + yol("y-gaz", "M182,130 C190,116 198,104 200,96 L200,58 C200,52 199,48 198,46 C176,42 150,40 120,38")
    + yol("y-bag", f"{_BAG} L206,296")
    + yol("y-kar", "M158,190 C170,186 190,186 208,190")
    + noktalar("gaz", 182, 130, [(-4, 0, 3.6, "#9aa3b8"), (4, -3, 3, "#dfe7ff"), (3, 4, 2.6, "#9aa3b8")])
    + noktalar("posa", 168, 268, [(-3, 0, 3.4, "#8a6d4b"), (3, -2, 2.8, SU), (2, 3, 2.6, "#8a6d4b")])
    + "<g id='zarar' class='iz-gizli' transform='translate(158 190)'><g id='zarar-k'><circle r='4' fill='#ff4d5e' stroke='#fff' stroke-width='.8'/></g>"
      "<g id='zarar-t' class='iz-gizli'><circle r='4' fill='#ffb36b' stroke='#fff' stroke-width='.8'/></g></g>"
    # termometre
    + "<g id='termo' class='iz-gizli'><rect x='58' y='118' width='8' height='34' rx='4' fill='#fff'/><circle cx='62' cy='156' r='7' fill='#ff6b6b'/>"
      "<rect x='60' y='132' width='4' height='22' fill='#ff6b6b'/></g>"
    + yazi("t-yardim", 200, 18, ["BOŞALTIMA YARDIMCI ORGANLAR"], boy=14, renk="#ffd166", kalin=True)
    + yazi("t-ter", 66, 76, ["Terleme:", "su ve tuzun", "bir kısmı atılır"], boy=12, renk="#9ad1ff", kalin=True)
    + yazi("t-sicak", 66, 184, ["Vücut sıcaklığını", "dengeler"], boy=12, renk="#ff9a9a", kalin=True)
    + yazi("t-gaz", 66, 40, ["karbon dioksit", "ve su buharı"], boy=12, renk="#dfe7ff", kalin=True)
    + yazi("t-bag", 66, 238, ["sindirilmeyen besinler", "ve fazla su"], boy=11, renk="#e0b08a", kalin=True)
    + yazi("t-kar", 66, 140, ["zararlı → daha az", "zararlı maddeler"], boy=12, renk="#ffb36b", kalin=True)
    + etiket("e-deri", 252, 110, 270, 96, 274, 96, ["Deri"])
    + etiket("e-akc", 238, 132, 270, 132, 274, 136, ["Akciğerler"])
    + etiket("e-karac", 214, 190, 270, 184, 274, 188, ["Karaciğer"])
    + etiket("e-bag", 236, 244, 270, 244, 274, 248, ["Kalın bağırsak"])
))

IZLE = {
    "baslik": "Atıklar vücuttan nasıl atılır?",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "İdrarın yolu: böbrek → üreter → {mesane|mide} → üretra → dışarı."},
            {"i": 3, "c": "Böbrekler yararlı maddeleri {kana|mesaneye} geri verir, atıklardan idrar oluşur."}],
    "bolumler": [
        {
            "baslik": "Boşaltım sistemi nedir?",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Kanımız vücudumuzu dolaşırken atık maddeler ve fazla su da taşır. Peki bunlar vücudumuzdan nasıl atılır?",
                 "ac": ["akis"], "vurgu": ["damar"], "isaret": "damar"},
                {"s": "Kanı süzerek kandaki atıkları ve fazla suyu vücuttan atan sisteme boşaltım sistemi denir.",
                 "ac": ["t-sistem", "t-tanim"], "vurgu": ["t-sistem"], "isaret": "t-tanim"},
                {"s": "Boşaltım sistemi dört temel yapı ve organdan oluşur. Hepsini tek tek tanıyalım.",
                 "kapa": ["akis"], "vurgu": ["bobrek", "ureter", "mesane", "uretra"], "isaret": "mesane"},
                {"s": "Birincisi böbreklerdir.", "ac": ["e-bobrek"], "vurgu": ["bobrek"], "isaret": "bobrek"},
                {"s": "İkincisi üreter, yani idrar borusudur.", "ac": ["e-ureter"], "vurgu": ["ureter"], "isaret": "ureter"},
                {"s": "Üçüncüsü mesane, yani idrar kesesidir.", "ac": ["e-mesane"], "vurgu": ["mesane"], "isaret": "mesane"},
                {"s": "Dördüncüsü de üretra, yani idrar kanalıdır.", "ac": ["e-uretra"], "vurgu": ["uretra"], "isaret": "uretra"},
                {"s": "Bu dört yapı ve organ, birbiriyle uyumlu çalışır.",
                 "ac": ["t-uyum"], "vurgu": ["bobrek", "ureter", "mesane", "uretra"], "isaret": "t-uyum"},
                {"s": "Akılda kalsın: Böbrekler, üreter, mesane ve üretra boşaltım sistemini oluşturur.",
                 "kapa": ["t-tanim", "t-uyum"], "vurgu": ["e-bobrek", "e-ureter", "e-mesane", "e-uretra"], "isaret": "e-ureter"},
            ],
            "ozet": [1, 2, 8],
            "ara": {"sonra": 5, "soru": "İdrar borusu hangisiydi? Dokun.", "hedef": "ureter", "dokun": ["bobrek", "ureter", "mesane", "uretra"]},
            "sor": {"soru": "Boşaltım sistemi atıkları ve fazla suyu neyi süzerek ayırır?",
                    "secenekler": ["Kanı", "Havayı"], "dogru": 0,
                    "ipucu": "Boşaltım sisteminin tanımını hatırla. Bölümün başında damarlarda ne akıyordu?"},
        },
        {
            "baslik": "Böbrekler kanı süzer",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Şimdi böbreklerden birine yakından bakalım.",
                 "ac": ["e-bobrek", "buyutec"], "vurgu": ["bobrek"], "isaret": "buyutec", "sure": 2600},
                {"s": "Kan, atık maddeler ve fazla suyla birlikte böbreğe gelir. Bunları renkli noktalarla gösteriyoruz.",
                 "sinif": {"kamera": "+yakin"}, "kapa": ["e-bobrek", "buyutec"], "ac": ["dic", "kan", "l-kan"],
                 "yol": {"n": "kan", "p": ["y-kan"]}, "isaret": "kan", "sure": 5400},
                {"s": "Böbrekler kanı süzer, yani filtreler.",
                 "ac": ["l-suzgec"], "vurgu": ["suzgec"], "isaret": "suzgec"},
                {"s": "Kandaki yararlı maddeler tekrar kana geçer.",
                 "kapa": ["kan"], "ac": ["yararli", "l-yararli"], "yol": {"n": "yararli", "p": ["y-geri"]}, "isaret": "l-yararli", "sure": 4600},
                {"s": "Fazla su, tuz, vitamin, hormon ve üre gibi atık maddeler ise kandan uzaklaştırılır.",
                 "ac": ["atik", "l-atik"], "yol": {"n": "atik", "p": [{"p": "y-idrar", "a": 0, "b": .45}]}, "isaret": "l-atik", "sure": 5600},
                {"s": "Kandan süzülen bu atık maddeler idrarı oluşturur.",
                 "ac": ["l-idrar"], "vurgu": ["ureter-d"], "yol": {"n": "atik", "p": [{"p": "y-idrar", "a": .45, "b": 1}]}, "isaret": "l-idrar", "sure": 4200},
                {"s": "Akılda kalsın: Böbrekler kanı süzer. Kandan süzülen atık maddeler idrarı oluşturur.",
                 "sinif": {"kamera": "-yakin"}, "kapa": ["dic", "yararli", "atik", "l-kan", "l-suzgec", "l-yararli", "l-atik", "l-idrar"],
                 "ac": ["e-bobrek"], "vurgu": ["bobrek"], "isaret": "bobrek", "sure": 4200},
            ],
            "ozet": [3, 4, 5],
            "ara": {"sonra": 3, "soru": "Kan böbreğe hangi damardan geliyordu? Dokun.", "hedef": "d-gelen", "dokun": ["d-gelen", "d-donen", "ureter-d"], "gizle": ["yararli"]},
            "sor": {"soru": "Böbrekler kanı süzerken kandaki yararlı maddelere ne olur?",
                    "secenekler": ["Tekrar kana geçer", "İdrarla dışarı atılır"], "dogru": 0,
                    "ipucu": "Böbrekte süzülen kandan iki yol ayrılıyordu: biri kana, biri idrara. Yararlı maddeler hangi yola gidiyordu?"},
        },
        {
            "baslik": "İdrarın yolculuğu",
            "sahne": GOVDE,
            "bas": {"ac": ["m1"]},
            "adimlar": [
                {"s": "Böbreklerde oluşan bir idrar damlasının yolculuğunu izleyelim.",
                 "ac": ["dml", "e-bobrek"], "vurgu": ["bobrek"], "isaret": "dml"},
                {"s": "Üreter, böbreklerde oluşan idrarı mesaneye ileten boru şeklindeki yapıdır.",
                 "ac": ["e-ureter"], "vurgu": ["ureter"], "yol": {"n": "dml", "p": ["y-ur"]}, "isaret": "ureter", "sure": 5200},
                {"s": "Mesane, idrarın vücut dışına atılıncaya kadar depolandığı yerdir.",
                 "kapa": ["dml"], "ac": ["e-mesane", "m2"], "vurgu": ["mesane"], "isaret": "mesane"},
                {"s": "Mesane kaslı bir yapıya sahiptir. Böbreklerden idrar geldikçe mesane dolar. Doluluğu sarı renkle gösteriyoruz.",
                 "ac": ["dml2"], "yol": {"n": "dml2", "p": ["y-ur"]}, "vurgu": ["mesane"], "isaret": "mesane", "sure": 5600},
                {"s": "Mesane belirli bir doluluğa ulaşınca boşaltım ihtiyacı oluşur. Yani tuvalete gitme isteği duyarız.",
                 "kapa": ["dml2"], "ac": ["m3", "t-ihtiyac"], "vurgu": ["mesane"], "isaret": "t-ihtiyac"},
                {"s": "Mesanede biriken idrar, üretra yani idrar kanalı yardımıyla vücuttan uzaklaştırılır.",
                 "kapa": ["t-ihtiyac", "m3", "m2", "m1"], "ac": ["e-uretra", "dml3"], "vurgu": ["uretra"],
                 "yol": {"n": "dml3", "p": ["y-ut"]}, "isaret": "uretra", "sure": 4800},
                {"s": "İdrarın yolu şöyledir: böbrek, üreter, mesane, üretra ve dışarı.",
                 "kapa": ["dml3"], "ac": ["t-yol"], "vurgu": ["t-yol"], "isaret": "t-yol"},
                {"s": "Akılda kalsın: İdrar böbreklerde oluşur, mesanede birikir ve üretra yoluyla dışarı atılır.",
                 "kapa": ["t-yol"], "vurgu": ["bobrek", "mesane"], "isaret": "mesane"},
            ],
            "ozet": [1, 2, 5],
            "ara": {"sonra": 4, "soru": "Dolunca tuvaletimizi getiren organ hangisi? Dokun.", "hedef": "mesane", "dokun": ["bobrek", "ureter", "mesane", "uretra"], "gizle": ["t-ihtiyac"]},
            "sor": {"soru": "Böbreklerden mesaneye idrar taşıyan borulara dokun.", "hedef": "ureter", "ad": "Üreter (idrar borusu)",
                    "ipucu": "İdrar damlasının yolculuğunu baştan düşün. Damla, birikeceği yere varana kadar hangi yapının içinden kaydı?"},
        },
        {
            "baslik": "Boşaltıma yardımcı organlar",
            "sahne": YARDIM,
            "adimlar": [
                {"s": "Boşaltım sisteminin dışında, boşaltıma yardımcı olan başka organlar da vardır.",
                 "ac": ["t-yardim"], "vurgu": ["t-yardim"], "isaret": "t-yardim"},
                {"s": "Deri: Vücuttaki su ve tuzun bir kısmı terleme yoluyla vücuttan uzaklaştırılır.",
                 "ac": ["e-deri", "ter", "t-ter"], "vurgu": ["deri"], "isaret": "e-deri"},
                {"s": "Terleme aynı zamanda vücut sıcaklığını dengeler.",
                 "ac": ["termo", "t-sicak"], "vurgu": ["termo"], "isaret": "termo"},
                {"s": "Akciğerler, solunum sonucunda oluşan karbon dioksit ve su buharının vücuttan uzaklaştırılmasını sağlar.",
                 "kapa": ["ter", "t-ter", "termo", "t-sicak"], "ac": ["e-akc", "gaz", "t-gaz"], "vurgu": ["akc"],
                 "yol": {"n": "gaz", "p": ["y-gaz"]}, "isaret": "akc", "sure": 5600},
                {"s": "Kalın bağırsak, sindirilmeyen besinlerin ve fazla suyun vücuttan atılmasını sağlar.",
                 "kapa": ["gaz"], "ac": ["e-bag", "posa", "t-bag"], "vurgu": ["bagirsak"],
                 "yol": {"n": "posa", "p": ["y-bag"]}, "isaret": "bagirsak", "sure": 5200},
                {"s": "Karaciğer de boşaltıma yardımcı olan bir organdır.",
                 "kapa": ["posa"], "ac": ["e-karac"], "vurgu": ["karac"], "isaret": "karac"},
                {"s": "Karaciğer, sindirim sonucu oluşan zararlı maddelerin daha az zararlı maddelere dönüşmesini sağlar.",
                 "ac": ["zarar", "t-kar"], "yol": {"n": "zarar", "p": ["y-kar"]}, "isaret": "karac", "sure": 5200},
                {"s": "Turuncu renk, maddenin daha az zararlı hâle geldiğini gösteriyor.",
                 "ac": ["zarar-t"], "sinif": {"zarar-k": "+iz-kapali"}, "vurgu": ["t-kar"], "isaret": "zarar"},
                {"s": "Akılda kalsın: Deri, akciğerler, kalın bağırsak ve karaciğer boşaltıma yardım eder.",
                 "kapa": ["zarar", "t-kar", "t-gaz", "t-bag"], "vurgu": ["e-deri", "e-akc", "e-bag", "e-karac"], "isaret": "e-karac"},
            ],
            "ozet": [1, 3, 6, 8],
            "ara": {"sonra": 4, "soru": "Terlemeyi sağlayan organ hangisiydi? Dokun.", "hedef": "deri", "dokun": ["deri", "akc", "bagirsak", "karac"]},
            "sor": {"soru": "Hem solunum sisteminde görevli olan hem de boşaltıma yardım eden organa dokun.", "hedef": "akc", "ad": "Akciğerler",
                    "ipucu": "Bölümde dört organın her birinin ne attığını gördük. Hangisinin attığı madde solunum sonucunda oluşuyordu?"},
        },
        {
            "baslik": "Su içince ne olur?",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Kitabımız bunu düşünmemizi istiyor: Tükettiğimiz sıvı miktarı tuvalete gitme ihtiyacımızı nasıl değiştirir?",
                 "ac": ["t-soru5", "bardak"], "vurgu": ["t-soru5"], "isaret": "t-soru5"},
                {"s": "Bir bardak su içtik. Önceki konuda öğrendik: İçtiğimiz su, sindirim sisteminde emilerek kana geçer.",
                 "ac": ["su"], "yol": {"n": "su", "p": ["y-su"]}, "isaret": "su", "sure": 5600},
                {"s": "Böbrekler kanı süzer ve fazla suyu kandan uzaklaştırır. Bu fazla su da idrara katılır.",
                 "kapa": ["su"], "ac": ["dml"], "vurgu": ["bobrek"], "isaret": "bobrek"},
                {"s": "İdrar, üreterle mesaneye gelir. Çok sıvı tükettiğimizde genellikle daha çok idrar oluşur.",
                 "ac": ["dml2", "m1"], "yol": {"n": "dml", "p": ["y-ur"]}, "vurgu": ["ureter"], "isaret": "ureter", "sure": 4800},
                {"s": "Bu yüzden mesane belirli doluluğa daha çabuk ulaşır ve tuvalete gitme ihtiyacı daha sık oluşur.",
                 "kapa": ["dml"], "ac": ["m2", "m3", "t-cok"], "yol": {"n": "dml2", "p": ["y-ur"]}, "vurgu": ["mesane"], "isaret": "mesane", "sure": 5200},
                {"s": "Az sıvı tükettiğimizde ise genellikle daha az idrar oluşur. Mesane daha geç dolar.",
                 "kapa": ["dml2", "m3", "m2"], "ac": ["t-az"], "vurgu": ["t-az"], "isaret": "t-az"},
                {"s": "Atıklar vücuttan atılırken bu organlar sırayla çalışır: Böbrekler süzer, üreter iletir, mesane biriktirir, üretra dışarı atar.",
                 "kapa": ["t-soru5", "bardak"], "ac": ["t-sira"], "vurgu": ["bobrek", "ureter", "mesane", "uretra"], "isaret": "t-sira"},
                {"s": "Akılda kalsın: Boşaltım sistemindeki organlar birbiriyle uyumlu ve sırayla çalışır.",
                 "kapa": ["t-cok", "t-az"], "vurgu": ["t-sira"], "isaret": "t-sira"},
            ],
            "ozet": [2, 4, 6],
            "ara": {"sonra": 3, "soru": "Fazla suyu kandan uzaklaştıran hangisi? Dokun.", "hedef": "bobrek", "dokun": ["bobrek", "ureter", "mesane"], "gizle": ["dml", "dml2"]},
            "sor": {"soru": "Gün içinde çok sıvı tüketen birinin mesanesi, az sıvı tüketen birine göre nasıl dolar?",
                    "secenekler": ["Daha çabuk dolar", "Daha geç dolar"], "dogru": 0,
                    "ipucu": "Su içince böbreklerde ne oluyordu? Oradan başla ve idrarın mesaneye kadar yolunu düşün."},
        },
    ],
    "kartlar": {
        "Boşaltım Sistemi": {"bolum": 0, "kadar": 8, "vurgu": ["bobrek", "ureter", "mesane", "uretra"], "klip": [1, 8]},
        "Böbrekler": {"bolum": 1, "kadar": 6, "vurgu": ["suzgec"], "klip": [1, 6]},
        "Üreter (İdrar Borusu)": {"bolum": 2, "kadar": 2, "vurgu": ["ureter"], "klip": [0, 2]},
        "Mesane (İdrar Kesesi)": {"bolum": 2, "kadar": 5, "vurgu": ["mesane"], "klip": [2, 5]},
        "Üretra (İdrar Kanalı)": {"bolum": 2, "kadar": 6, "vurgu": ["uretra"], "klip": [5, 7]},
        "Deri": {"bolum": 3, "kadar": 3, "vurgu": ["deri"], "klip": [1, 3]},
        "Diğer Yardımcı Organlar": {"bolum": 3, "kadar": 7, "vurgu": ["akc", "bagirsak", "karac"], "klip": [3, 8]},
    },
}
