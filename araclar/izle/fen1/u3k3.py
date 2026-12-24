# Fen u3k3 — Kalp, Damarlar ve Kan Dolaşımı · İzle verisi (kitap s. 101–106, 108)
# Kaynak cümleler: s. 101 Barış'ın maçtan sonra hızlı atan kalbi (giriş), s. 104 dolaşım sistemi, kalp, kan, damar çeşitleri,
# s. 105 küçük/büyük kan dolaşımı ve Bilgi Bankası (nabız), s. 106 İbnü'n Nefîs. Renk dili (kırmızı = oksijence zengin,
# mavi = oksijeni az) kitabın Etkinlik Noktası-7'sindeki kırmızı/mavi not kâğıtlarından (s. 108).
# Görsel basitleştirmeler (kitap dışı, anlatımda iddia edilmez): kalbin dört bölmesi yalnız resimde, adsız; kan hücresinin
# renk değiştirmesi; damar ağının şeması. "Karşımızdakinin sağı resimde solumuzda" cümlesi kitap dışı yön açıklamasıdır
# (kitabın Görsel 3.2.2'si de kalbi önden gösterir).

_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"


def etiket(id_, x1, y1, x2, y2, tx, ty, yazi, sag=True, boy=14):
    anc = "start" if sag else "end"
    return (f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.3'/>"
            f"<text x='{tx}' y='{ty}' text-anchor='{anc}' fill='#fff' font-size='{boy}'>{yazi}</text></g>")


def yazi(id_, x, y, satirlar, anc="middle", boy=14, renk="#fff", kalin=False, ara=16):
    k = " font-weight='700'" if kalin else ""
    t = "".join(f"<text x='{x}' y='{y + ara * i}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{k}>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'>{t}</g>"


def akis(d, w=1.2, renk="#ffffff", op=".75"):
    return f"<path class='iz-akis' d='{d}' fill='none' stroke='{renk}' stroke-width='{w}' stroke-linecap='round' opacity='{op}'/>"


# ---------- Sahne 1–2: vücut, damar ağı ve kalp (bölüm 2'de kamera kalbe yakınlaşır) ----------
# Kalp (gövde koordinatı, merkez ≈ 204,118). Dört bölme yalnız görsel; sağ taraf resimde solda.
_KD = "M204,100 C198,94 186,94 184,104 C182,114 186,124 192,130 C197,135 202,140 206,144 C210,140 216,134 221,128 C226,122 228,112 225,104 C222,95 210,94 204,100 Z"
_SAG_UST = "M202.5,103 C198,98 189,98 187.5,105 C186.8,108 187,111 188,112.5 L202.8,112.5 Z"
_SAG_ALT = "M188.6,115 L203,115 L204.8,139 C200,135 195,131 191.5,127 C188.5,123 187.8,119 188.6,115 Z"
_SOL_UST = "M205.5,103 C210,98 220,98 222.3,105 C223,108 222.8,111 222,112.5 L205.5,112.5 Z"
_SOL_ALT = "M205.6,115 L221.5,115 C221,120 219.5,124 217.5,127 C214,131 210.5,135 206.8,139 Z"
_LIF = ["M203,101.5 C197.5,96.5 187.5,96.5 185.8,104.5 C184.2,113 187.6,122 193,128",
        "M205,101.5 C211,96.5 221,97 223.3,104.5 C225.6,112 224,121 219.6,127",
        "M193.6,129.4 C198,133.6 202.4,138 206,141.8 C209.6,138 214,133.4 219,128.6"]
# kalbin damarları (yakın çekimde görünür; uzakta küçük kalır)
_AORT = "M207,104 C207,92 207,86 202,82 C196,78 188,80 186,88"          # sol taraftan çıkan atardamar (vücuda)
_AKC_A = "M199,106 C199,96 199,92 196,89 C190,86 182,86 176,88"          # sağ taraftan çıkan atardamar (akciğere)
_AKC_A2 = "M197,90 C204,88 210,87 216,87"
_TOP_V = "M188,76 C188,88 189,96 191,101"                                # vücuttan gelen toplardamar (sağ tarafa)
_TOP_A = "M236,101 C230,101 226,102 222,104"                             # akciğerden gelen toplardamar (sol tarafa)
_TOP_A2 = "M236,107 C231,107 227,107 223,107"

KALP_DEFS = (
    "<defs><linearGradient id='kgd' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#f08a7e'/><stop offset='.5' stop-color='#c94848'/><stop offset='1' stop-color='#7e1f2a'/></linearGradient>"
    "<linearGradient id='kmv' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7d9bff'/><stop offset='1' stop-color='#3d5bc4'/></linearGradient>"
    "<linearGradient id='kkr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ff7b84'/><stop offset='1' stop-color='#c8283a'/></linearGradient>"
    "<radialGradient id='kvin' cx='204' cy='117' r='42' gradientUnits='userSpaceOnUse'><stop offset='.5' stop-color='#1b2340' stop-opacity='0'/><stop offset='.85' stop-color='#161c38' stop-opacity='.9'/><stop offset='1' stop-color='#141a33' stop-opacity='.97'/></radialGradient></defs>"
)

KALP_DAMAR = (
    "<g id='kdamar'>"
    f"<path d='{_TOP_V}' stroke='#3d5bc4' stroke-width='5' fill='none' stroke-linecap='round'/><path d='{_TOP_V}' stroke='#7d9bff' stroke-width='2' fill='none' stroke-linecap='round' opacity='.6'/>"
    f"<path d='{_AKC_A}' stroke='#3d5bc4' stroke-width='4.2' fill='none' stroke-linecap='round'/><path d='{_AKC_A2}' stroke='#3d5bc4' stroke-width='3.4' fill='none' stroke-linecap='round'/>"
    f"<path d='{_AORT}' stroke='#b8283a' stroke-width='5.4' fill='none' stroke-linecap='round'/><path d='{_AORT}' stroke='#ff8a95' stroke-width='2' fill='none' stroke-linecap='round' opacity='.55'/>"
    f"<path d='{_TOP_A}' stroke='#c8283a' stroke-width='2.6' fill='none' stroke-linecap='round'/><path d='{_TOP_A2}' stroke='#c8283a' stroke-width='2.6' fill='none' stroke-linecap='round'/>"
    "</g>"
)

KALP = (
    "<g id='kalp'>"
    f"<path d='{_KD}' fill='url(#kgd)' stroke='#6a1520' stroke-width='.9'/>"
    + "".join(f"<path d='{p}' fill='none' stroke='#ffc0b4' stroke-width='.45' stroke-dasharray='2 1.4' opacity='.6'/>" for p in _LIF)
    + "".join(f"<g id='{g}'>" + "".join(f"<path d='{p}' fill='#4a1626' stroke='#2e0b15' stroke-width='.35'/>" for p in ps) + "</g>" for g, ps in (("oda-sag", (_SAG_UST, _SAG_ALT)), ("oda-sol", (_SOL_UST, _SOL_ALT))))
    + "<g id='kan-sag' class='iz-gizli'>" + "".join(f"<path d='{p}' fill='url(#kmv)'/>" for p in (_SAG_UST, _SAG_ALT))
    + "<circle cx='195' cy='108' r='1.1' fill='#c8d6ff'/><circle cx='196' cy='122' r='1.2' fill='#c8d6ff'/><circle cx='199' cy='130' r='1' fill='#c8d6ff'/></g>"
    + "<g id='kan-sol' class='iz-gizli'>" + "".join(f"<path d='{p}' fill='url(#kkr)'/>" for p in (_SOL_UST, _SOL_ALT))
    + "<circle cx='213' cy='107' r='1.1' fill='#ffd0d4'/><circle cx='212' cy='121' r='1.2' fill='#ffd0d4'/><circle cx='210' cy='131' r='1' fill='#ffd0d4'/></g>"
    + "<ellipse cx='194' cy='100' rx='5' ry='2' transform='rotate(-25 194 100)' fill='#fff' opacity='.3'/>"
    "</g>"
)

# Vücuttaki damar ağı: kırmızı atardamar kalpten uçlara, mor kılcal damar, mavi toplardamar uçlardan kalbe (akış yönü yolların yönü)
_KIRMIZI = ["M207,92 C207,70 205,48 204,26",
            "M207,92 C180,84 152,86 146,96 L126,184",
            "M207,92 C232,84 252,86 258,96 L278,184",
            "M206,142 L204,198 L176,288", "M204,198 L232,288"]
_MAVI = ["M196,26 C196,48 192,70 190,86",
         "M134,186 L154,100 C160,90 178,88 190,90",
         "M270,186 L250,100 C244,90 222,86 200,90",
         "M168,288 L196,204 L198,142", "M222,288 L196,204"]
_KILCAL = ["M204,26 C204,14 196,14 196,26", "M126,184 C124,196 136,198 134,186", "M278,184 C280,196 268,198 270,186",
           "M176,288 C176,296 168,296 168,288", "M232,288 C232,296 222,296 222,288"]
DAMAR_AG = (
    "<g id='damarlar' class='iz-gizli'>"
    + "".join(f"<path d='{d}' stroke='#6f8ff0' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>" for d in _MAVI)
    + "".join(f"<path d='{d}' stroke='#e85d6a' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>" for d in _KIRMIZI)
    + "".join(f"<path d='{d}' stroke='#c77dff' stroke-width='1.8' fill='none' stroke-linecap='round'/>" for d in _KILCAL)
    + "".join(akis(d, .9) for d in _KIRMIZI + _MAVI)
    + "</g>"
)

GOVDE_IC = (
    # gövde
    "<circle cx='200' cy='38' r='24' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<rect x='190' y='60' width='20' height='14' fill='#2c3866'/>"
    "<path d='M146,86 L128,186' stroke='#2c3866' stroke-width='18' stroke-linecap='round'/>"
    "<path d='M254,86 L272,186' stroke='#2c3866' stroke-width='18' stroke-linecap='round'/>"
    "<path d='M178,196 L172,290' stroke='#2c3866' stroke-width='22' stroke-linecap='round'/>"
    "<path d='M222,196 L228,290' stroke='#2c3866' stroke-width='22' stroke-linecap='round'/>"
    "<path d='M150,80 Q150,72 158,72 L242,72 Q250,72 250,80 L246,190 Q246,198 238,198 L162,198 Q154,198 154,190 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<circle cx='190' cy='34' r='3' fill='#c9d3f2'/><circle cx='210' cy='34' r='3' fill='#c9d3f2'/>"
    + DAMAR_AG +
    # vücutta dolaşan kan
    "<path id='y-gkan' d='M205,150 L204,198 L232,288' fill='none' stroke='none'/>"
    "<g id='gkan' class='iz-gizli' transform='translate(205 150)'><circle r='4' fill='#e63946' stroke='#fff' stroke-width='1'/><circle cx='-1.2' cy='-1.2' r='1.2' fill='#fff' opacity='.6'/></g>"
    # yakın çekim ögeleri
    "<rect id='kvinyet' class='iz-gizli' x='130' y='60' width='150' height='112' fill='url(#kvin)'/>"
    + KALP_DAMAR + KALP +
    f"<g id='kakis' class='iz-gizli'>{akis(_AORT, .7)}{akis(_AKC_A, .6)}{akis(_TOP_V, .7)}{akis(_TOP_A, .5)}</g>"
    f"<path id='y-zc' d='M212,124 C209,112 207,104 207,96 C207,88 205,84 200,81 C194,78 188,80 186,90' fill='none' stroke='none'/>"
    f"<path id='y-zg' d='M188,74 C188,88 189,96 193,108' fill='none' stroke='none'/>"
    f"<path id='y-za' d='M238,101 C230,101 225,103 215,107' fill='none' stroke='none'/>"
    "<g id='zc' class='iz-gizli' transform='translate(212 124)'><circle r='1.7' fill='#ff4d5e' stroke='#fff' stroke-width='.35'/></g>"
    "<g id='zg' class='iz-gizli' transform='translate(188 74)'><circle r='1.7' fill='#6f8ff0' stroke='#fff' stroke-width='.35'/></g>"
    "<g id='za' class='iz-gizli' transform='translate(238 101)'><circle r='1.5' fill='#ff4d5e' stroke='#fff' stroke-width='.35'/></g>"
    # gövde etiketleri (yakınlaşırken kapatılır)
    + etiket("e-kalp", 227, 112, 262, 104, 266, 109, "Kalp")
    + etiket("e-damar", 140, 140, 100, 136, 96, 141, "Kan damarları", sag=False)
    + etiket("e-kan", 226, 262, 262, 258, 266, 263, "Kan")
)


def _ekran(id_, x1, y1, x2, y2, tx, ty, satirlar):
    t = "".join(f"<text x='{tx}' y='{ty + 16 * i}' text-anchor='middle' fill='#fff' font-size='14' font-weight='700'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.5'/>{t}</g>"


# Kamera: ekran = 3.4 × (gövde − (145.2, 70.9)); kalp ≈ 150 px. Ekran etiketleri kameranın dışında.
EKRAN = (
    _ekran("l-kas", 312, 182, 276, 166, 350, 190, ["Kalp kası"])
    + _ekran("l-sag", 90, 192, 160, 182, 52, 192, ["Sağ", "taraf"])
    + _ekran("l-sol", 318, 244, 240, 186, 350, 250, ["Sol", "taraf"])
    + _ekran("l-giris", 100, 40, 140, 42, 52, 34, ["Toplardamar:", "kalbe getirir"])
    + _ekran("l-cikis", 272, 40, 206, 40, 332, 34, ["Atardamar:", "kalpten götürür"])
)

GOVDE = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Dolaşım sistemi: kalp, damarlar ve kan'>"
    + KALP_DEFS + _ZEMIN
    + "<g id='kamera' class='iz-kamera' style='--yakin: scale(3.4) translate(-145.2px, -70.9px)'>" + GOVDE_IC + "</g>"
    + yazi("t-dol", 322, 40, ["DOLAŞIM", "SİSTEMİ"], boy=18, renk="#ffd166", kalin=True, ara=20)
    + EKRAN + "</svg>"
)

# ---------- Sahne 3: üç damar çeşidi ----------
_DKALP = "M58,132 C52,124 38,124 35,135 C33,146 40,158 48,165 C52,169 56,172 58,174 C60,172 64,169 68,165 C76,158 83,146 81,135 C78,124 64,124 58,132 Z"
_ATAR = "M80,138 C104,108 150,92 205,92 L236,92"
_TOPLAR = "M236,212 L205,212 C150,212 104,194 78,160"
_K1 = "M236,92 C268,96 276,124 258,138 C242,150 250,166 266,172 C282,178 270,204 236,212"
_K2 = "M236,92 C300,96 312,144 290,154 C272,164 306,196 236,212"
_K3 = "M236,92 C252,110 238,134 252,152 C264,168 240,190 236,212"
_HUCRE = [(322, 108), (342, 142), (320, 176), (338, 208)]
DAMAR = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Atardamar, kılcal damar ve toplardamar'>"
    "<defs><linearGradient id='dkg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#f08a7e'/><stop offset='1' stop-color='#9e2a35'/></linearGradient></defs>"
    + _ZEMIN
    + f"<path id='dkalp' d='{_DKALP}' fill='url(#dkg)' stroke='#6a1520' stroke-width='1.2'/>"
    "<ellipse cx='46' cy='136' rx='6' ry='3' transform='rotate(-25 46 136)' fill='#fff' opacity='.3'/>"
    # hücreler
    + "<g id='hucre'>" + "".join(f"<circle cx='{x}' cy='{y}' r='12' fill='#3b4a80' stroke='#9fb0e0' stroke-width='1.2'/><circle cx='{x + 2}' cy='{y - 1}' r='4' fill='#7d89c9'/>" for x, y in _HUCRE) + "</g>"
    # damarlar
    + f"<g id='toplar' data-tik='1'><path d='{_TOPLAR}' stroke='transparent' stroke-width='26' fill='none' stroke-linecap='round'/>"
    f"<path d='{_TOPLAR}' stroke='#3d5bc4' stroke-width='15' fill='none' stroke-linecap='round'/><path d='{_TOPLAR}' stroke='#8fa6ff' stroke-width='4' fill='none' stroke-linecap='round' opacity='.45'/></g>"
    f"<g id='atar' data-tik='1'><path d='{_ATAR}' stroke='transparent' stroke-width='26' fill='none' stroke-linecap='round'/>"
    f"<path d='{_ATAR}' stroke='#c8283a' stroke-width='12' fill='none' stroke-linecap='round'/><path d='{_ATAR}' stroke='#ff8a95' stroke-width='3.5' fill='none' stroke-linecap='round' opacity='.5'/></g>"
    f"<g id='kilcal' data-tik='1'><path d='{_K1}' stroke='transparent' stroke-width='20' fill='none'/><path d='{_K2}' stroke='transparent' stroke-width='20' fill='none'/>"
    + "".join(f"<path d='{d}' stroke='#c77dff' stroke-width='2.4' fill='none' stroke-linecap='round'/>" for d in (_K1, _K2, _K3, "M258,138 L290,154", "M252,152 L266,172"))
    + "</g>"
    f"<g id='akis-a' class='iz-gizli'>{akis(_ATAR, 1.6)}</g><g id='akis-t' class='iz-gizli'>{akis(_TOPLAR, 1.8)}</g><g id='akis-k' class='iz-gizli'>{akis(_K1, 1)}{akis(_K2, 1)}</g>"
    # nabız halkaları
    "<g id='nabiz' class='iz-gizli' transform='translate(158 96)'><ellipse class='iz-dalga' rx='10' ry='10' fill='none' stroke='#ffd166' stroke-width='2'/>"
    "<ellipse class='iz-dalga' rx='16' ry='16' fill='none' stroke='#ffd166' stroke-width='1.2' opacity='.6'/></g>"
    # madde alışverişi
    "<g id='verilen' class='iz-gizli iz-damla'>"
    "<circle class='dm' cx='296' cy='140' r='2.6' fill='#ff4d5e' style='--dx:16px;--dy:0px'/><circle class='dm' cx='284' cy='176' r='2.6' fill='#ffd166' style='--dx:22px;--dy:0px'/>"
    "<circle class='dm' cx='276' cy='110' r='2.6' fill='#ff4d5e' style='--dx:30px;--dy:0px'/><circle class='dm' cx='288' cy='200' r='2.6' fill='#ffd166' style='--dx:30px;--dy:4px'/></g>"
    "<g id='alinan' class='iz-gizli iz-damla'>"
    "<circle class='dm' cx='328' cy='124' r='2.4' fill='#9aa3b8' style='--dx:-24px;--dy:0px'/><circle class='dm' cx='326' cy='192' r='2.4' fill='#9aa3b8' style='--dx:-28px;--dy:0px'/>"
    "<circle class='dm' cx='330' cy='158' r='2.4' fill='#9aa3b8' style='--dx:-26px;--dy:0px'/></g>"
    # hareket yolu ve kan
    f"<path id='y-kil' d='{_K1}' fill='none' stroke='none'/><path id='y-atar' d='{_ATAR}' fill='none' stroke='none'/><path id='y-toplar' d='{_TOPLAR}' fill='none' stroke='none'/>"
    "<g id='dkan' class='iz-gizli' transform='translate(80 138)'><g id='dkan-k'><circle r='5' fill='#ff4d5e' stroke='#fff' stroke-width='1.2'/></g>"
    "<g id='dkan-m' class='iz-gizli'><circle r='5' fill='#6f8ff0' stroke='#fff' stroke-width='1.2'/></g></g>"
    # etiketler
    + etiket("e-atar", 108, 108, 98, 96, 94, 92, "Atardamar", sag=False)
    + etiket("e-kilcal", 262, 196, 262, 238, 262, 254, "Kılcal damar")
    + etiket("e-toplar", 150, 220, 150, 232, 150, 248, "Toplardamar")
    + yazi("e-dkalp", 58, 198, ["Kalp"])
    + yazi("e-hucre", 330, 86, ["Hücreler"], boy=13)
    + etiket("l-nabiz", 166, 86, 184, 70, 188, 66, "Nabız")
    + "<g id='l-mad' class='iz-gizli'><circle cx='300' cy='34' r='3' fill='#ff4d5e'/><circle cx='308' cy='34' r='3' fill='#ffd166'/>"
    "<text x='316' y='38' fill='#fff' font-size='12'>oksijen, besin</text><circle cx='304' cy='52' r='3' fill='#9aa3b8'/>"
    "<text x='316' y='56' fill='#fff' font-size='12'>atık madde</text></g>"
    + "</svg>"
)

# ---------- Sahne 4–5: küçük ve büyük kan dolaşımı (Görsel 3.2.2 gibi) ----------
_LOB_S = "M128,78 C118,60 124,30 146,26 C160,24 168,40 168,60 C168,74 160,84 148,84 C138,84 132,82 128,78 Z"
_LOB_D = "M272,78 C282,60 276,30 254,26 C240,24 232,40 232,60 C232,74 240,84 252,84 C262,84 268,82 272,78 Z"
_HK = "M200,128 C192,118 170,118 166,134 C163,148 170,164 182,176 C190,184 196,190 200,194 C204,190 210,184 218,176 C230,164 237,148 234,134 C230,118 208,118 200,128 Z"
_HSAG = "M200,128 C192,118 170,118 166,134 C163,148 170,164 182,176 C190,184 196,190 200,194 Z"
_HSOL = "M200,128 C208,118 230,118 234,134 C237,148 230,164 218,176 C210,184 204,190 200,194 Z"
D = {
    "k-atar": "M178,126 C150,116 122,100 140,72",
    "y-akc": "M140,72 C150,40 250,40 260,72",
    "k-top": "M260,72 C278,100 250,116 222,126",
    "b-atar": "M218,180 C252,194 278,218 262,250",
    "y-vuc": "M262,250 C244,274 156,274 138,250",
    "b-top": "M138,250 C122,218 148,194 182,180",
}


def _renkli(id_, d, renk):
    return f"<g id='{id_}' class='iz-gizli'><path d='{d}' stroke='{renk}' stroke-width='7' fill='none' stroke-linecap='round'/>{akis(d, 1.4)}</g>"


DOLASIM = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Küçük ve büyük kan dolaşımı'>"
    "<defs><linearGradient id='lgd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f2a5b8'/><stop offset='1' stop-color='#c2607c'/></linearGradient></defs>"
    + _ZEMIN
    # akciğerler
    + "<g id='akc'><path d='M200,6 L200,34' stroke='#9fb0e0' stroke-width='5' stroke-linecap='round'/>"
    "<path d='M200,34 C192,40 180,44 166,48 M200,34 C208,40 220,44 234,48' stroke='#9fb0e0' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
    f"<path d='{_LOB_S}' fill='url(#lgd)' opacity='.92'/><path d='{_LOB_D}' fill='url(#lgd)' opacity='.92'/>"
    "<path d='M146,74 C150,60 160,54 170,52 M254,74 C250,60 240,54 230,52 M168,52 C186,46 214,46 232,52' stroke='#c77dff' stroke-width='1.4' fill='none'/></g>"
    # vücut
    "<g id='vucut'><rect x='118' y='236' width='164' height='58' rx='14' fill='#26305a' stroke='#3e4c85' stroke-width='1.5'/>"
    + "".join(f"<circle cx='{x}' cy='{y}' r='6' fill='#3b4a80' stroke='#9fb0e0' stroke-width='.8'/>" for x, y in ((150, 262), (172, 282), (228, 282), (252, 262), (200, 284)))
    + "</g>"
    # gri damarlar (renk adımlarda açılır)
    + "".join(f"<path id='{k}' d='{v}' stroke='{'none' if k.startswith('y-') else '#6b7499'}' stroke-width='7' fill='none' stroke-linecap='round'/>" for k, v in D.items())
    + _renkli("ka-r", D["k-atar"], "#4f6fd1") + _renkli("kt-r", D["k-top"], "#e63946")
    + _renkli("ba-r", D["b-atar"], "#e63946") + _renkli("bt-r", D["b-top"], "#4f6fd1")
    # kalp
    + f"<path id='dkalp2' d='{_HK}' fill='#5a6390' stroke='#8a94c4' stroke-width='1.5'/>"
    f"<path id='sag-m' class='iz-gizli' d='{_HSAG}' fill='#4f6fd1'/><path id='sol-k' class='iz-gizli' d='{_HSOL}' fill='#e63946'/>"
    "<path d='M200,128 L200,194' stroke='#1b2340' stroke-width='2.5'/>"
    # gaz alışverişi
    "<g id='gaz-akc' class='iz-gizli iz-damla'><circle class='dm' cx='194' cy='34' r='2.8' fill='#ff4d5e' style='--dx:0px;--dy:9px'/>"
    "<circle class='dm' cx='206' cy='32' r='2.8' fill='#ff4d5e' style='--dx:0px;--dy:11px'/>"
    "<circle class='dm' cx='184' cy='50' r='2.6' fill='#9aa3b8' style='--dx:-2px;--dy:-12px'/><circle class='dm' cx='216' cy='50' r='2.6' fill='#9aa3b8' style='--dx:2px;--dy:-12px'/></g>"
    "<g id='gaz-vuc' class='iz-gizli iz-damla'><circle class='dm' cx='180' cy='268' r='2.6' fill='#ff4d5e' style='--dx:-6px;--dy:10px'/>"
    "<circle class='dm' cx='222' cy='268' r='2.6' fill='#ff4d5e' style='--dx:5px;--dy:10px'/>"
    "<circle class='dm' cx='166' cy='278' r='2.4' fill='#9aa3b8' style='--dx:4px;--dy:-10px'/><circle class='dm' cx='236' cy='278' r='2.4' fill='#9aa3b8' style='--dx:-4px;--dy:-10px'/></g>"
    # kan
    "<g id='kan' class='iz-gizli' transform='translate(178 126)'><g id='kan-m'><circle r='5.5' fill='#6f8ff0' stroke='#fff' stroke-width='1.3'/></g>"
    "<g id='kan-k' class='iz-gizli'><circle r='5.5' fill='#ff4d5e' stroke='#fff' stroke-width='1.3'/></g></g>"
    # etiketler
    + yazi("e-akc", 200, 106, ["Akciğerler"], boy=13)
    + yazi("e-sag", 158, 160, ["Sağ taraf"], anc="end", boy=13)
    + yazi("e-sol", 242, 160, ["Sol taraf"], anc="start", boy=13)
    + yazi("e-vuc", 200, 256, ["Vücut (hücreler)"], boy=13)
    + yazi("l-ka", 116, 104, ["Atardamar"], anc="end", boy=12, renk="#c9d3f2")
    + yazi("l-kt", 284, 104, ["Toplardamar"], anc="start", boy=12, renk="#c9d3f2")
    + yazi("l-ba", 286, 206, ["Atardamar"], anc="start", boy=12, renk="#c9d3f2")
    + yazi("l-bt", 114, 206, ["Toplardamar"], anc="end", boy=12, renk="#c9d3f2")
    + yazi("l-akgaz", 330, 24, ["Oksijen alır,", "karbon dioksit verir"], boy=12, ara=15)
    + yazi("l-vgaz", 200, 289, ["Oksijen bırakır, karbon dioksit alır"], boy=11)
    + yazi("t-kucuk", 22, 24, ["Küçük kan", "dolaşımı"], anc="start", boy=15, renk="#ffd166", kalin=True, ara=18)
    + yazi("t-buyuk", 22, 24, ["Büyük kan", "dolaşımı"], anc="start", boy=15, renk="#ffd166", kalin=True, ara=18)
    + yazi("t-nefis", 22, 232, ["İbnü'n Nefîs", "(1213–1288)"], anc="start", boy=12, renk="#ffd166", ara=15)
    + "</svg>"
)

IZLE = {
    "baslik": "Kalbin ve kanın vücuttaki yolculuğu",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "Atardamar kanı kalpten götürür, {toplardamar|kılcal damar} kalbe getirir."},
            {"i": 5, "c": "Büyük dolaşım: kalp → {vücut|akciğer} → kalp."}],
    "bolumler": [
        {
            "baslik": "Dolaşım sistemi nedir?",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Maçta çok koşan Barış'ın kalbi hızlı hızlı atıyordu. Kalbimiz neden durmadan çalışır?",
                 "sinif": {"kalp": "+iz-atis"}, "isaret": "kalp"},
                {"s": "Çünkü vücudumuzun oksijene, besin maddelerine ve hormonlara her an ihtiyacı vardır.", "isaret": "kalp"},
                {"s": "Oksijeni, besinleri ve hormonları hücrelere taşıyan, hücrelerde oluşan atıkları uzaklaştıran sisteme dolaşım sistemi denir.",
                 "ac": ["t-dol"], "vurgu": ["t-dol"]},
                {"s": "Dolaşım sistemi üç yapıdan oluşur. Birincisi kalp.", "ac": ["e-kalp"], "vurgu": ["kalp", "e-kalp"]},
                {"s": "İkincisi kan damarları. Damarlar vücudu bir ağ gibi sarar.", "ac": ["damarlar", "e-damar"], "vurgu": ["e-damar"], "isaret": "e-damar"},
                {"s": "Üçüncüsü kan. Kan, damarların içinde dolaşarak taşıma görevini yapar.",
                 "ac": ["gkan", "e-kan"], "vurgu": ["e-kan"], "yol": {"n": "gkan", "p": ["y-gkan"]}},
                {"s": "Akılda kalsın: Dolaşım sistemi kan, kalp ve damarlardan oluşur.", "vurgu": ["e-kalp", "e-damar", "e-kan"], "isaret": "kalp"},
            ],
            "ozet": [2, 6],
            "ara": {"sonra": 4, "soru": "Vücudu bir ağ gibi saran hangisiydi? Dokun.", "hedef": "damarlar", "dokun": ["kalp", "damarlar"], "es": {"kdamar": "damarlar"}},
            "sor": {"soru": "Oksijeni ve besinleri hücrelere taşıyan sistem hangisidir?",
                    "secenekler": ["Solunum sistemi", "Dolaşım sistemi"], "dogru": 1,
                    "ipucu": "Anlatımda taşıma görevi yapan sistemi hatırla."},
        },
        {
            "baslik": "Kalp",
            "sahne": GOVDE,
            "bas": {"ac": ["damarlar"]},
            "adimlar": [
                {"s": "Şimdi kalbe yakından bakalım.",
                 "sinif": {"kamera": "+yakin"}, "kapa": ["damarlar"], "ac": ["kvinyet"], "isaret": "kalp", "sure": 3800},
                {"s": "Kalp, özel bir kas dokusundan oluşan bir organdır.", "ac": ["l-kas"], "vurgu": ["l-kas"], "isaret": "l-kas"},
                {"s": "Kalp durmadan kasılıp gevşer. Bu hareketle kanı damarlara pompalar ve kanın vücutta dolaşmasını sağlar.",
                 "sinif": {"kalp": "+iz-atis"}, "ac": ["kakis", "zc"], "yol": {"n": "zc", "p": ["y-zc"]}, "isaret": "kalp"},
                {"s": "Toplardamarlar kanı kalbe getirir. Atardamarlar kanı kalpten götürür.",
                 "kapa": ["zc"], "ac": ["l-giris", "l-cikis", "zg"], "vurgu": ["l-giris", "l-cikis"], "yol": {"n": "zg", "p": ["y-zg"]}, "isaret": "l-giris"},
                {"s": "Elini göğsüne koyunca hissettiğin atış, kalbinin bu kasılıp gevşemesidir.",
                 "kapa": ["l-giris", "l-cikis", "zg"], "isaret": "kalp"},
                {"s": "Kalbin sağ tarafı ve sol tarafı vardır. Resimdeki kalp, karşımızda duran birinin kalbidir. Onun sağı, resimde bizim solumuzda kalır.",
                 "ac": ["l-sag", "l-sol"], "vurgu": ["l-sag", "l-sol"], "isaret": "l-sag"},
                {"s": "Kalbin sağ tarafına oksijeni az kan gelir. Bu kanı mavi gösteriyoruz.",
                 "ac": ["kan-sag", "zg"], "vurgu": ["kan-sag", "l-sag"], "yol": {"n": "zg", "p": ["y-zg"]}, "isaret": "kan-sag"},
                {"s": "Sol tarafına ise oksijenlenmiş kan gelir. Bu kanı kırmızı gösteriyoruz.",
                 "kapa": ["zg"], "ac": ["kan-sol", "za"], "vurgu": ["kan-sol", "l-sol"], "yol": {"n": "za", "p": ["y-za"]}, "isaret": "kan-sol"},
                {"s": "Akılda kalsın: Kalp kasılıp gevşeyerek kanın damarlarda dolaşmasını sağlar.",
                 "sinif": {"kamera": "-yakin"}, "kapa": ["kvinyet", "l-kas", "l-sag", "l-sol", "kakis", "za"], "ac": ["damarlar", "e-kalp"],
                 "vurgu": ["kalp"], "isaret": "kalp"},
            ],
            "ozet": [2, 6, 7, 8],
            "ara": {"sonra": 5, "soru": "Bu kalbin sağ tarafı hangisi? Dokun.", "hedef": "oda-sag", "dokun": ["oda-sag", "oda-sol"],
                    "yanlis": "Karşındakinin sağı, resimde solda kalır."},
            "sor": {"soru": "Oksijeni az kan kalbin hangi tarafına gelir?",
                    "secenekler": ["Sağ tarafına", "Sol tarafına"], "dogru": 0,
                    "ipucu": "Mavi gösterdiğimiz kan resimde hangi yanı dolduruyordu? Unutma: resimdeki yön, karşımızdakinin tersidir."},
        },
        {
            "baslik": "Atardamar, kılcal damar, toplardamar",
            "sahne": DAMAR,
            "adimlar": [
                {"s": "Kan, damarların içinde taşınır. Damarlar üçe ayrılır: atardamar, toplardamar ve kılcal damar.",
                 "ac": ["e-dkalp", "e-hucre"], "vurgu": ["atar", "kilcal", "toplar"], "isaret": "kilcal"},
                {"s": "Atardamarlar, kalpten çıkan kanı vücuda taşır.",
                 "ac": ["e-atar", "akis-a", "dkan"], "vurgu": ["atar"], "yol": {"n": "dkan", "p": ["y-atar"]}, "isaret": "atar"},
                {"s": "Atardamarların çoğu oksijence zengin kan taşır. Yalnız kalpten akciğerlere giden atardamar oksijeni az kan taşır.", "vurgu": ["atar", "e-atar"], "isaret": "e-atar"},
                {"s": "Kalp kasılıp gevşedikçe kan, atardamarın duvarına basınç yapar. Bu basıncı bileğinde parmaklarınla hissedersin; buna nabız denir. Nabız, kalbin atış hızını gösterir.",
                 "ac": ["nabiz", "l-nabiz"], "vurgu": ["l-nabiz"], "isaret": "nabiz"},
                {"s": "Kılcal damarlar, atardamarlarla toplardamarları birbirine bağlar. Bu damarlardan daha incedirler.",
                 "kapa": ["nabiz", "l-nabiz"], "ac": ["e-kilcal", "akis-k"], "vurgu": ["kilcal"], "yol": {"n": "dkan", "p": [{"p": "y-kil", "a": 0, "b": 0.45}]}, "isaret": "kilcal"},
                {"s": "Kan ile hücreler arasındaki madde alışverişi kılcal damarlarda olur. Kan oksijen ve besin bırakır, atıkları alır.",
                 "ac": ["verilen", "alinan", "l-mad", "dkan-m"], "kapa": ["dkan-k"], "vurgu": ["hucre"],
                 "yol": {"n": "dkan", "p": [{"p": "y-kil", "a": 0.45, "b": 1}]}, "isaret": "hucre"},
                {"s": "Toplardamarlar, vücuda dağılan kanı toplayıp tekrar kalbe getirir.",
                 "kapa": ["verilen", "alinan"], "ac": ["e-toplar", "akis-t"], "vurgu": ["toplar"], "yol": {"n": "dkan", "p": ["y-toplar"]}, "isaret": "toplar"},
                {"s": "Toplardamarların çoğu oksijeni az kan taşır. Yalnız akciğerlerden kalbe gelen toplardamar oksijence zengin kan taşır.", "vurgu": ["toplar", "e-toplar"], "isaret": "e-toplar"},
                {"s": "Akılda kalsın: Atardamar kanı kalpten götürür, toplardamar kanı kalbe getirir.",
                 "kapa": ["dkan"], "vurgu": ["e-atar", "e-toplar"], "isaret": "dkalp"},
            ],
            "ozet": [1, 3, 5, 8],
            "ara": {"sonra": 4, "soru": "En ince damarlar hangileriydi? Dokun.", "hedef": "kilcal", "dokun": ["atar", "kilcal", "toplar"], "gizle": ["dkan"]},
            "sor": {"soru": "Nabız hangi damarda hissedilir? Dokun.", "hedef": "atar", "ad": "Atardamar",
                    "ipucu": "Nabzı bileğinde hissediyorsun. Bu damar kanı kalpten mi götürür, kalbe mi getirir? Ona göre seç."},
        },
        {
            "baslik": "Küçük kan dolaşımı",
            "sahne": DOLASIM,
            "adimlar": [
                {"s": "Kanın vücutta izlediği iki yol vardır: küçük kan dolaşımı ve büyük kan dolaşımı. Bu ikisi birlikte çalışır.",
                 "ac": ["e-akc", "e-vuc"], "vurgu": ["akc", "vucut"], "isaret": "dkalp2"},
                {"s": "Önce küçük kan dolaşımı. Oksijeni az, karbon dioksidi çok olan kan kalbin sağ tarafındadır.",
                 "ac": ["t-kucuk", "e-sag", "sag-m", "kan"], "vurgu": ["sag-m", "e-sag"], "isaret": "sag-m"},
                {"s": "Oksijeni az kan, kalbin sağ tarafındaki atardamarla akciğerlere gönderilir.",
                 "ac": ["ka-r", "l-ka"], "vurgu": ["ka-r"], "yol": {"n": "kan", "p": ["k-atar"]}},
                {"s": "Akciğerlerde kanın oksijeni artar, karbon dioksidi azalır.",
                 "ac": ["gaz-akc", "l-akgaz"], "vurgu": ["akc"], "yol": {"n": "kan", "p": ["y-akc"]}, "isaret": "akc"},
                {"s": "Oksijenlenmiş kan, akciğerlerden toplardamarla kalbin sol tarafına gelir.",
                 "kapa": ["kan-m", "gaz-akc"], "ac": ["kan-k", "kt-r", "l-kt", "e-sol", "sol-k"], "vurgu": ["kt-r"], "yol": {"n": "kan", "p": ["k-top"]}},
                {"s": "Kalpten akciğerlere, oradan tekrar kalbe. Kanın izlediği bu yola küçük kan dolaşımı denir.",
                 "kapa": ["l-akgaz"], "vurgu": ["ka-r", "akc", "kt-r"], "isaret": "akc"},
                {"s": "Küçük kan dolaşımını, Şam'da yetişen hekim İbnü'n Nefîs keşfetmiştir.", "ac": ["t-nefis"], "vurgu": ["t-nefis"], "isaret": "t-nefis"},
                {"s": "Akılda kalsın: Küçük kan dolaşımı: kalp, akciğerler, kalp.", "kapa": ["kan"], "vurgu": ["ka-r", "akc", "kt-r"], "isaret": "akc"},
            ],
            "ozet": [2, 4, 7],
            "sor": {"soru": "Akciğerlerden kalbe dönen kan nasıldır?",
                    "secenekler": ["Oksijence zengin", "Oksijeni az"], "dogru": 0,
                    "ipucu": "Kan akciğerlerde ne aldı? Onu düşün."},
        },
        {
            "baslik": "Büyük kan dolaşımı ve bütün yol",
            "sahne": DOLASIM,
            "bas": {"ac": ["e-akc", "e-vuc", "e-sag", "e-sol", "sag-m", "sol-k", "ka-r", "kt-r", "kan", "kan-k"], "kapa": ["kan-m"],
                    "yol": {"n": "kan", "p": ["k-top"]}},
            "adimlar": [
                {"s": "Şimdi büyük kan dolaşımı. Oksijence zengin, karbon dioksidi az olan kan kalbin sol tarafındadır.",
                 "ac": ["t-buyuk"], "vurgu": ["sol-k", "e-sol"], "isaret": "sol-k"},
                {"s": "Oksijence zengin kan, kalbin sol tarafındaki atardamarla tüm vücuda gönderilir.",
                 "ac": ["ba-r", "l-ba"], "vurgu": ["ba-r"], "yol": {"n": "kan", "p": ["b-atar"]}},
                {"s": "Hücrelerde kullanılan kanın oksijeni azalır, karbon dioksidi artar.",
                 "ac": ["gaz-vuc", "l-vgaz"], "vurgu": ["vucut"], "yol": {"n": "kan", "p": ["y-vuc"]}, "isaret": "vucut"},
                {"s": "Karbon dioksidi artan kan, toplardamarlarla kalbin sağ tarafına gelir.",
                 "kapa": ["kan-k", "gaz-vuc"], "ac": ["kan-m", "bt-r", "l-bt"], "vurgu": ["bt-r"], "yol": {"n": "kan", "p": ["b-top"]}},
                {"s": "Kalpten vücuda, oradan tekrar kalbe. Kanın izlediği bu yola büyük kan dolaşımı denir.",
                 "kapa": ["l-vgaz"], "vurgu": ["ba-r", "vucut", "bt-r"], "isaret": "vucut"},
                {"s": "Şimdi iki yolu birlikte izle. Kan, kalbin sağ tarafından akciğerlere gider ve oksijen alır.",
                 "kapa": ["t-buyuk"], "yol": {"n": "kan", "p": ["k-atar", "y-akc"]}},
                {"s": "Kalbin sol tarafına döner ve oradan tüm vücuda gider.",
                 "kapa": ["kan-m"], "ac": ["kan-k"], "yol": {"n": "kan", "p": ["k-top", "b-atar", "y-vuc"]}},
                {"s": "Hücrelere oksijen bırakır ve kalbin sağ tarafına döner.",
                 "kapa": ["kan-k"], "ac": ["kan-m"], "yol": {"n": "kan", "p": ["b-top"]}},
                {"s": "Akılda kalsın: Büyük kan dolaşımı: kalp, vücut, kalp.", "kapa": ["kan"], "ac": ["t-buyuk"], "vurgu": ["ba-r", "vucut", "bt-r"], "isaret": "vucut"},
            ],
            "ozet": [1, 2, 3, 8],
            "sor": {"soru": "Vücuttan kalbe dönen kan nasıldır?",
                    "secenekler": ["Oksijence zengin", "Oksijeni az"], "dogru": 1,
                    "ipucu": "Kan hücrelere ne bıraktı? Onu düşün."},
        },
    ],
    # Kavram kartı: animasyonun karesi (bolum, ilk `kadar` adım uygulanmış, vurgu parlar) + "Animasyonda izle" = adimlar[klip[0]:klip[1]]
    "kartlar": {
        "Dolaşım Sistemi": {"bolum": 0, "kadar": 7, "vurgu": ["kalp", "damarlar", "gkan"], "klip": [2, 7]},
        "Kalp": {"bolum": 1, "kadar": 5, "vurgu": ["kalp"], "klip": [1, 5]},
        "Atardamar": {"bolum": 2, "kadar": 4, "vurgu": ["atar", "e-atar"], "klip": [1, 4]},
        "Toplardamar": {"bolum": 2, "kadar": 8, "vurgu": ["toplar", "e-toplar"], "klip": [6, 8]},
        "Kılcal Damar": {"bolum": 2, "kadar": 6, "vurgu": ["kilcal", "e-kilcal"], "klip": [4, 6]},
        "Küçük Kan Dolaşımı": {"bolum": 3, "kadar": 6, "vurgu": ["ka-r", "kt-r", "akc"], "klip": [1, 6]},
        "Büyük Kan Dolaşımı": {"bolum": 4, "kadar": 5, "vurgu": ["ba-r", "bt-r", "vucut"], "klip": [0, 5]},
    },
}
