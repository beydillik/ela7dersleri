# Fen u3k7 — Solunum Sistemi ve Organları · İzle verisi (kitap s. 118, 120, 121, 122)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 118: canlıların enerji üretmesi; enerji, besinlerin yapı taşlarının hücrelerde oksijen kullanılarak veya kullanılmayarak
#           parçalanmasıyla açığa çıkar; atık madde karbon dioksit; akciğerler oksijenin kana geçmesini, karbon dioksidin kandan
#           uzaklaştırılmasını sağlar; soluk alıp vermeyi sağlayan sistem = solunum sistemi; doğru nefes alma maddeleri.
#   s. 120: Etkinlik Noktası-12 (bilerek alınmadı) ve performans görevi kutusundaki ağaç benzetmesi (gövde = soluk borusu,
#           dallar = bronşlar, yapraklar = alveoller).
#   s. 121: burun, yutak, gırtlak, soluk borusu, akciğerler, diyafram (Görsel 3.3.2 ve organ kutuları).
#   s. 122: bronş, bronşçuk, alveol (Görsel 3.3.3); soluk alma ve verme olayı (Görsel 3.3.4–3.3.5); Bağlantı Noktası
#           (heyecan, korku, spor → oksijen ihtiyacı ve soluk alıp verme hızı artar).
# Bilerek alınmayanlar (Kemal'in onayı): Defne'nin tiyatro hikâyesi (s. 117; metinli test sorusunun cevabını verirdi),
#   maket performans görevi, Etkinlik Noktası-11 ve 12'nin grup adımları, s. 128 Neler Öğrendik? etkinlikleri.
# Kitap dışı basitleştirmeler (anlatımda iddia edilmez): burnun içinin ve alveolün yakın çekim çizimleri, alveolün salkım
#   biçimi, gazların renkli kabarcık olarak gösterilmesi (oksijen kırmızı, karbon dioksit gri), kılcal damarın maviden kırmızıya
#   dönmesi (renk dili u3k3'teki gibi: kitabın Etkinlik Noktası-7'si), "Merhaba" ses dalgaları, ağacın dik çizilmesi.
#   "Resimde karşımızdakinin sağı bizim solumuzda" cümlesi kitap dışı yön açıklamasıdır (u3k3'teki gibi).

_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
_DOKU = "#2c3866"
_KENAR = "#3e4c85"


def svg(aria, ic, defs=""):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{aria}'>"
            + (f"<defs>{defs}</defs>" if defs else "") + _ZEMIN + ic + "</svg>")


def g(id_, ic, gizli=True, tik=False, sinif=""):
    c = " ".join(x for x in (("iz-gizli" if gizli else ""), sinif) if x)
    return f"<g id='{id_}'" + (f" class='{c}'" if c else "") + (" data-tik='1'" if tik else "") + f">{ic}</g>"


def etiket(id_, x1, y1, x2, y2, tx, ty, metin, sag=True, boy=14):
    anc = "start" if sag else "end"
    return (f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.3'/>"
            f"<text x='{tx}' y='{ty}' text-anchor='{anc}' fill='#fff' font-size='{boy}'>{metin}</text></g>")


def yazi(id_, x, y, satirlar, anc="middle", boy=14, renk="#fff", kalin=False, ara=16):
    k = " font-weight='700'" if kalin else ""
    t = "".join(f"<text x='{x}' y='{y + ara * i}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{k}>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'>{t}</g>"


def liste(id_, x, y, baslik, satirlar, renk, boy=11):
    t = f"<text x='{x}' y='{y}' text-anchor='middle' fill='{renk}' font-size='{boy + 1}' font-weight='700'>{baslik}</text>"
    t += "".join(f"<text x='{x}' y='{y + 17 + 15 * i}' text-anchor='middle' fill='#fff' font-size='{boy}'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'>{t}</g>"


def yol(id_, d):
    return f"<path id='{id_}' d='{d}' fill='none' stroke='none'/>"


def kabarcik(id_, x, y, renk, r=4, n=1, gizli=True):
    """Hareket eden gaz kabarcığı (kendi merkezi 0,0)."""
    yer = [(0, 0)] if n == 1 else [(-r * 1.1, 0), (r * .9, -r * .9), (r * .6, r * 1.1)][:n]
    ic = "".join(f"<circle cx='{a:.2f}' cy='{b:.2f}' r='{r}' fill='{renk}' stroke='#fff' stroke-width='{r * .22:.2f}'/>" for a, b in yer)
    return f"<g id='{id_}'" + (" class='iz-gizli'" if gizli else "") + f" transform='translate({x} {y})'>{ic}</g>"


def halka(x, y1, y2, w, adim, renk="#9fb7c9", sw=1.2):
    """Kıkırdak halkaları (dikey boru üstünde yatay çizgiler)."""
    return "".join(f"<line x1='{x - w / 2:.1f}' y1='{y}' x2='{x + w / 2:.1f}' y2='{y}' stroke='{renk}' stroke-width='{sw}'/>" for y in range(y1, y2, adim))


O2, CO2 = "#ff4d5e", "#9aa3b8"

# =====================================================================================================================
# Sahne 1 ve 4: vücut (önden). Bölüm 4'te kamera bir bronşçuğun ucuna (alveollere) yakınlaşır.
#   Ayrıntı birimi: ekran = 8 × (gövde − (143, 161.25)); pencere x 143–193, y 161.25–198.75.
# =====================================================================================================================
TX, TY, OL = 143, 161.25, 8


def ek(x, y):
    return round((x - TX) * OL, 1), round((y - TY) * OL, 1)


_AKC_SAG = "M195,106 C186,99 168,102 162,118 C155,138 155,174 158,204 C172,210 188,206 196,200 Z"         # resimde solda, büyük
_AKC_SOL = "M205,106 C214,99 229,102 234,118 C240,138 240,172 238,202 C227,208 214,206 207,200 C214,192 216,180 208,170 Z"
_BRONSCUK = ["M180,140 C176,148 173,153 172,158", "M172,158 C168,164 166,170 165,176", "M172,158 C176,165 177,172 176,180",
             "M180,140 C184,150 186,160 186,170", "M186,170 C184,180 181,188 178,196", "M186,170 C189,180 190,188 190,194",
             "M165,176 C165,180 167,182 168,182", "M165,176 C162,182 161,188 162,194",
             "M220,140 C224,148 227,153 228,158", "M228,158 C232,164 234,170 235,176", "M228,158 C224,165 223,172 224,180",
             "M220,140 C218,150 217,160 218,170", "M218,170 C219,180 221,188 223,196", "M235,176 C236,184 236,190 234,196"]

GOVDE_DEFS = (
    "<radialGradient id='alvg' cx='.4' cy='.35' r='.7'><stop offset='0' stop-color='#ffd0d8'/><stop offset='.6' stop-color='#f19aab'/><stop offset='1' stop-color='#c9637a'/></radialGradient>"
    "<linearGradient id='kilg' x1='150' y1='0' x2='186' y2='0' gradientUnits='userSpaceOnUse'><stop offset='0' stop-color='#4f6fe0'/><stop offset='.45' stop-color='#8a5fc0'/><stop offset='1' stop-color='#e0384b'/></linearGradient>"
    "<radialGradient id='avin' cx='168' cy='180' r='30' gradientUnits='userSpaceOnUse'><stop offset='.55' stop-color='#1b2340' stop-opacity='0'/><stop offset='.9' stop-color='#161c38' stop-opacity='.85'/><stop offset='1' stop-color='#141a33' stop-opacity='.97'/></radialGradient>"
)

_ALV = [(161.5, 183.5, 3.4), (167.5, 186.5, 3.6), (173.5, 183.8, 3.2), (163.5, 190.6, 3.2), (170.3, 192.4, 3.0)]
_KIL_ANA = "M143,174 C150,175 155,179 156,186 C157,194 163,197.5 168,197.5 C174,197.5 178,194 179,188 C180,182.5 185,182 193,186"
_KIL_ILMEK = ["M157.5,181 C159,178.5 163,179 164.5,181.5", "M164,183.5 C166,181.6 169.5,182 171,184.5", "M170.5,181 C172.5,179.5 175.8,180.6 176.4,183",
              "M160.5,188 C162,186.4 165,187 166,189.4", "M167.5,190 C169.4,188.6 172.4,189.6 173,192"]

DETAY = (
    "<rect x='141' y='159' width='54' height='42' fill='#1b2340'/>"
    # bronşçuk (yukarıdan gelir, alveollere açılır)
    "<g id='bronscuk-d' data-tik='1'><path d='M179,157 C177,166 173,173 168,181' stroke='#e8a3b1' stroke-width='3' fill='none' stroke-linecap='round'/>"
    "<path d='M179,157 C177,166 173,173 168,181' stroke='#ffd0d8' stroke-width='1' fill='none' stroke-linecap='round' opacity='.7'/></g>"
    # alveoller (salkım; kitap dışı biçim)
    "<g id='alveol' data-tik='1'>" + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='url(#alvg)' stroke='#b4506a' stroke-width='.25'/>" for x, y, r in _ALV)
    + "".join(f"<ellipse cx='{x - r * .35:.2f}' cy='{y - r * .4:.2f}' rx='{r * .35:.2f}' ry='{r * .2:.2f}' fill='#fff' opacity='.35'/>" for x, y, r in _ALV) + "</g>"
    # kılcal damarlar (maviden kırmızıya)
    f"<g id='kilcal' data-tik='1'><path d='{_KIL_ANA}' stroke='url(#kilg)' stroke-width='1.7' fill='none' stroke-linecap='round'/>"
    + "".join(f"<path d='{d}' stroke='url(#kilg)' stroke-width='.55' fill='none' stroke-linecap='round'/>" for d in _KIL_ILMEK) + "</g>"
    + yol("y-kh", _KIL_ANA)
    + "<g id='kh' class='iz-gizli' transform='translate(143 174)'><g id='kh-m'><circle r='1.3' fill='#5b7be8' stroke='#fff' stroke-width='.2'/></g>"
    "<g id='kh-k' class='iz-gizli'><circle r='1.3' fill='#e63946' stroke='#fff' stroke-width='.2'/></g></g>"
    # gazlar
    + yol("y-o2a", "M178.6,159 C177,166 173,173 167,184")
    + yol("y-o2b", "M167,184 C167.5,189 168,193 168,197.5")
    + yol("y-co2a", "M175,196 C173.5,192 172,189 170.5,186")
    + yol("y-co2b", "M170.5,186 C173,178 177,168 179,155")
    + kabarcik("o2a", 178.6, 159, O2, r=.9, n=3)
    + kabarcik("co2", 175, 196, CO2, r=.9, n=3)
    + "<rect x='141' y='159' width='54' height='42' fill='url(#avin)'/>"
)


def _ekr(id_, gx, gy, tx, ty, metin, anc="middle", boy=14):
    x2, y2 = ek(gx, gy)
    return (f"<g id='{id_}' class='iz-gizli'><line x1='{tx}' y1='{ty + (6 if ty < y2 else -14)}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.5'/>"
            f"<text x='{tx}' y='{ty}' text-anchor='{anc}' fill='#fff' font-size='{boy}' font-weight='700'>{metin}</text></g>")


EKRAN4 = (
    _ekr("l-alveol", 158.5, 182.5, 60, 236, "Alveoller")
    + _ekr("l-kilcal", 186, 183.2, 340, 270, "Kılcal damar")
    + _ekr("l-bronscuk", 177.5, 163, 330, 40, "Bronşçuk")
    + yazi("l-o2", 14, 30, ["Oksijen → kana"], anc="start", boy=13, renk="#ff8a95", kalin=True)
    + yazi("l-co2", 14, 50, ["Karbon dioksit → havaya"], anc="start", boy=13, renk="#c9d3f2", kalin=True)
)

GOVDE_IC = (
    # kollar, gövde, boyun, baş
    f"<path d='M150,96 L132,190' stroke='{_DOKU}' stroke-width='16' stroke-linecap='round'/>"
    f"<path d='M250,96 L268,190' stroke='{_DOKU}' stroke-width='16' stroke-linecap='round'/>"
    f"<rect x='189' y='58' width='22' height='30' fill='{_DOKU}'/>"
    f"<path d='M150,92 Q150,84 158,84 L242,84 Q250,84 250,92 L254,282 Q254,292 244,292 L156,292 Q146,292 146,282 Z' fill='{_DOKU}' stroke='{_KENAR}' stroke-width='2'/>"
    f"<circle cx='200' cy='36' r='24' fill='{_DOKU}' stroke='{_KENAR}' stroke-width='2'/>"
    "<circle cx='191' cy='30' r='2.6' fill='#c9d3f2'/><circle cx='209' cy='30' r='2.6' fill='#c9d3f2'/>"
    "<path d='M193,54 Q200,57 207,54' stroke='#c9d3f2' stroke-width='1.6' fill='none' stroke-linecap='round'/>"
    # organlar (arkadakiler önce)
    "<path id='yutak' d='M200,50 L200,73' stroke='#f4a261' stroke-width='6' fill='none' stroke-linecap='round'/>"
    f"<path id='akc-sag' d='{_AKC_SAG}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.2'/>"
    f"<path id='akc-sol' d='{_AKC_SOL}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.2'/>"
    "<g id='bronscuk' class='iz-gizli'>" + "".join(f"<path d='{d}' stroke='#ffd5dd' stroke-width='1.4' fill='none' stroke-linecap='round'/>" for d in _BRONSCUK)
    + "".join(f"<circle cx='{x}' cy='{y}' r='1.6' fill='#ffd5dd'/>" for x, y in ((168, 182), (162, 194), (176, 180), (178, 196), (190, 194), (224, 180), (223, 196), (234, 196), (235, 176))) + "</g>"
    "<g id='soluk'><path d='M200,84 L200,124' stroke='#cfe8f5' stroke-width='7' fill='none'/>" + halka(200, 88, 124, 7, 5) + "</g>"
    "<g id='brons'><path d='M200,123 C196,130 188,134 180,140 M200,123 C204,130 212,134 220,140' stroke='#cfe8f5' stroke-width='5' fill='none' stroke-linecap='round'/></g>"
    "<rect id='girtlak' x='194' y='72' width='12' height='13' rx='4' fill='#8ecae6'/>"
    "<path id='burun' d='M200,34 L194,48 Q200,52 206,48 Z' fill='#f4a3a3'/>"
    "<path id='dyf' d='M152,214 C172,194 228,194 248,214' stroke='#d4704f' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
    # gaz kabarcıkları ve yolları
    + yol("y-go2", "M146,44 C170,46 186,48 200,49 L200,123 C196,130 188,134 180,140 C174,150 170,158 168,166")
    + yol("y-gco2", "M226,170 C224,156 222,146 220,140 C212,134 204,130 200,123 L200,52 C184,56 156,62 124,68")
    + kabarcik("go2", 146, 44, O2, r=4.2)
    + kabarcik("gco2", 226, 170, CO2, r=4.2)
    # gaz okları (bölüm 1)
    + "<g id='oklar' class='iz-gizli'><path d='M122,38 L182,46' stroke='#ff8a95' stroke-width='2.2' fill='none'/><path d='M176,41 L184,46 L175,50' stroke='#ff8a95' stroke-width='2.2' fill='none' stroke-linejoin='round'/>"
    "<path d='M184,56 L124,68' stroke='#c9d3f2' stroke-width='2.2' fill='none'/><path d='M131,62 L123,68 L132,72' stroke='#c9d3f2' stroke-width='2.2' fill='none' stroke-linejoin='round'/></g>"
    # yakın çekim
    + "<circle id='buyutec' class='iz-gizli' cx='168' cy='182' r='7' fill='none' stroke='#ffd166' stroke-width='1.4'/>"
    + "<g id='dic' class='iz-gizli'>" + DETAY + "</g>"
)

# Hücre paneli (bölüm 1): besin + oksijen → enerji + karbon dioksit
HUCRE = (
    "<g id='hucre' class='iz-gizli'><circle cx='64' cy='160' r='28' fill='#2f8f83' stroke='#7fe0d2' stroke-width='2' opacity='.9'/>"
    "<circle cx='58' cy='164' r='9' fill='#1f5f57'/><circle cx='54' cy='160' r='2.4' fill='#7fe0d2' opacity='.6'/></g>"
    + yazi("t-hucre", 64, 122, ["Hücre"], boy=13, renk="#c9d3f2", kalin=True)
    + "<g id='enerji' class='iz-gizli'><path d='M76,140 L80,150 L90,150 L82,156 L85,166 L76,160 L67,166 L70,156 L62,150 L72,150 Z' fill='#ffd166' stroke='#fff' stroke-width='.8'/></g>"
    + yazi("t-enerji", 64, 208, ["Enerji"], boy=13, renk="#ffd166", kalin=True)
    + yol("y-hco2", "M64,162 C70,174 76,186 94,200")
    + kabarcik("hco2", 64, 162, CO2, r=4)
    + yazi("t-atik", 64, 226, ["atık: karbon dioksit"], boy=11, renk="#c9d3f2")
    + "<g id='hbesin' class='iz-gizli'><circle cx='22' cy='146' r='4' fill='#ffd166' stroke='#fff' stroke-width='.8'/><circle cx='24' cy='176' r='4' fill='#ff4d5e' stroke='#fff' stroke-width='.8'/>"
    "<path d='M30,148 L38,152 M31,174 L39,170' stroke='#fff' stroke-width='1.4'/></g>"
)

GOVDE = svg("Solunum sistemi: vücutta yerleri", (
    f"<g id='kamera' class='iz-kamera' style='--yakin: scale({OL}) translate(-{TX}px, -{TY}px)'>" + GOVDE_IC + "</g>"
    + HUCRE
    + yazi("t-o2", 116, 32, ["Oksijen"], anc="end", boy=13, renk="#ff8a95", kalin=True)
    + yazi("t-co2", 116, 84, ["Karbon dioksit"], anc="end", boy=13, renk="#c9d3f2", kalin=True)
    + yazi("t-sistem", 318, 24, ["SOLUNUM SİSTEMİ"], boy=15, renk="#ffd166", kalin=True)
    + etiket("e-burun", 207, 44, 258, 44, 262, 49, "Burun")
    + etiket("e-yutak", 203, 64, 258, 64, 262, 69, "Yutak")
    + etiket("e-girtlak", 207, 80, 258, 84, 262, 89, "Gırtlak")
    + etiket("e-soluk", 204, 110, 258, 110, 262, 115, "Soluk borusu")
    + etiket("e-akc", 201, 150, 262, 150, 266, 155, "Akciğerler")
    + etiket("e-sag", 160, 150, 112, 140, 108, 136, "Sağ akciğer", sag=False)
    + etiket("e-sol", 238, 176, 262, 186, 266, 191, "Sol akciğer")
    + yazi("t-buyuk", 72, 154, ["daha büyük"], boy=12, renk="#ffd166", kalin=True)
    + yazi("t-yon", 200, 284, ["Resimdeki kişinin sağı, bizim solumuzda."], boy=11, renk="#c9d3f2")
    + EKRAN4
), GOVDE_DEFS)

# =====================================================================================================================
# Sahne 2: başın içi (yandan, yakın çekim) — burun, yutak, gırtlak, soluk borusu, yemek borusu
# =====================================================================================================================
_BAS = ("M160,8 C250,0 340,40 345,120 C348,170 320,200 305,215 L305,300 L205,300 L205,262 C170,255 135,240 122,228 "
        "C112,220 110,210 112,200 C104,198 100,192 104,186 C98,182 98,176 104,172 C100,166 102,160 106,156 L96,152 "
        "C80,150 60,140 52,128 C62,118 80,104 96,90 C100,60 110,30 160,8 Z")
_BURUN_IC = "M98,148 C110,120 150,104 200,104 C225,104 238,108 242,116 L242,140 C220,142 170,146 130,150 C115,152 104,152 98,148 Z"
_MUKUS = [(128, 118), (150, 110), (176, 107), (204, 107), (224, 110)]
_KILCAL2 = ["M118,146 C126,143 132,147 140,144 C148,141 154,145 162,142", "M170,142 C178,139 184,143 192,140 C200,137 206,141 214,138",
            "M140,114 C148,110 154,114 162,110", "M190,108 C198,105 204,109 212,106"]
_KILLAR = [(106, 146, -14), (110, 147, -8), (114, 146, -18), (118, 148, -6), (122, 147, -12), (108, 140, 14), (113, 138, 20), (119, 137, 10)]

BAS_IC = (
    f"<path d='{_BAS}' fill='{_DOKU}' stroke='{_KENAR}' stroke-width='2'/>"
    "<circle cx='150' cy='70' r='5' fill='#c9d3f2'/>"
    # ağız boşluğu ve dil (dokunulamaz)
    "<path d='M106,182 C140,178 200,176 238,170 L238,206 C200,212 150,214 112,200 Z' fill='#3a4680'/>"
    "<path d='M120,196 C150,186 200,184 232,192 C210,204 160,206 120,196 Z' fill='#d9707e' opacity='.75'/>"
    # yemek borusu (arkada), yutak, gırtlak, soluk borusu
    "<path id='yemek' data-tik='1' d='M252,222 L268,222 L268,300 L252,300 Z' fill='#f6bd60'/>"
    "<path id='yutak' data-tik='1' d='M238,112 C246,102 262,104 266,116 L268,222 L234,222 L238,206 L238,170 Z' fill='#f4a261'/>"
    "<g id='girtlak' data-tik='1'><path d='M222,222 L250,222 L248,258 L224,258 Z' fill='#8ecae6'/>" + halka(236, 228, 258, 26, 9, "#5fa3c4", 1.6) + "</g>"
    "<g id='e-sestel'><line x1='226' y1='240' x2='235' y2='242' stroke='#fff' stroke-width='2' stroke-linecap='round'/><line x1='246' y1='240' x2='237' y2='242' stroke='#fff' stroke-width='2' stroke-linecap='round'/></g>"
    "<g id='soluk' data-tik='1'><path d='M226,258 L246,258 L246,300 L226,300 Z' fill='#cfe8f5'/>" + halka(236, 264, 300, 20, 8) + "</g>"
    f"<path id='burun' data-tik='1' d='{_BURUN_IC}' fill='#f4a3a3'/>"
    # burnun içindekiler
    "<g id='mukus' class='iz-gizli'>" + "".join(f"<path d='M{x - 5},{y} Q{x},{y + 9} {x + 5},{y} Z' fill='#bfe9ff' opacity='.85'/>" for x, y in _MUKUS) + "</g>"
    "<g id='kilcal' class='iz-gizli'>" + "".join(f"<path d='{d}' stroke='#e63946' stroke-width='1.8' fill='none' stroke-linecap='round'/>" for d in _KILCAL2) + "</g>"
    "<g id='kil' class='iz-gizli'>" + "".join(f"<line x1='{x}' y1='{y}' x2='{x + 3}' y2='{y - 9 if a < 0 else y + 9}' stroke='#5a4632' stroke-width='1.6' stroke-linecap='round' transform='rotate({a} {x} {y})'/>" for x, y, a in _KILLAR) + "</g>"
    # ses dalgaları (konuşurken)
    "<g id='dalga' class='iz-gizli iz-kipir'><path d='M92,184 C86,188 86,196 92,200' stroke='#ffd166' stroke-width='2' fill='none'/>"
    "<path d='M84,180 C76,186 76,198 84,204' stroke='#ffd166' stroke-width='2' fill='none'/></g>"
    # hava ve toz
    + yol("y-hava", "M58,166 C76,160 90,152 104,147 C140,134 190,124 236,123 C252,126 253,150 251,180 C249,200 240,212 236,236 C235,256 235,280 235,312")
    + yol("y-toz", "M66,170 C82,162 96,154 112,146")
    + "<g id='hava' transform='translate(58 166)'><g id='hava-s'>" + "".join(f"<circle cx='{a}' cy='{b}' r='4.2' fill='#9ad1ff' stroke='#fff' stroke-width='1'/>" for a, b in ((-5, 0), (4, -4), (3, 5))) + "</g>"
    "<g id='hava-i' class='iz-gizli'>" + "".join(f"<circle cx='{a}' cy='{b}' r='4.2' fill='#ffb36b' stroke='#fff' stroke-width='1'/>" for a, b in ((-5, 0), (4, -4), (3, 5))) + "</g></g>"
    "<g id='toz' class='iz-gizli' transform='translate(66 170)'><circle cx='-2' cy='0' r='2.2' fill='#8a6d4b'/><circle cx='3' cy='-2' r='1.7' fill='#8a6d4b'/><circle cx='2' cy='3' r='1.5' fill='#6d8a4b'/></g>"
)

BAS = svg("Başın içi: burun, yutak, gırtlak", (
    BAS_IC
    + etiket("e-burun", 170, 128, 170, 70, 176, 64, "Burun")
    + etiket("e-yutak", 266, 150, 300, 150, 304, 155, "Yutak")
    + etiket("e-girtlak", 222, 232, 150, 228, 146, 233, "Gırtlak", sag=False)
    + etiket("e-ses", 230, 241, 150, 254, 146, 259, "Ses telleri", sag=False)
    + etiket("e-soluk", 226, 280, 150, 280, 146, 285, "Soluk borusu", sag=False)
    + etiket("e-yemek", 268, 270, 290, 270, 294, 275, "Yemek borusu", boy=13)
    + yazi("t-mukus", 292, 30, ["Mukus: nemlendirir"], boy=13, renk="#bfe9ff", kalin=True)
    + yazi("t-kilcal", 292, 50, ["Kılcal damar: ısıtır"], boy=13, renk="#ff8a95", kalin=True)
    + yazi("t-kil", 292, 70, ["Kıllar: temizler"], boy=13, renk="#e0c9a6", kalin=True)
    + yazi("t-merhaba", 46, 232, ["Merhaba!"], boy=14, renk="#ffd166", kalin=True)
))

# =====================================================================================================================
# Sahne 3: soluk borusu, bronşlar, bronşçuklar, alveoller ve ağaç benzetmesi (kitap s. 120)
# =====================================================================================================================
_L_SAG = "M100,96 C84,86 52,92 42,124 C32,158 34,214 44,250 C64,262 90,256 104,246 Z"
_L_SOL = "M120,96 C136,86 164,92 174,122 C184,154 182,212 174,248 C156,260 132,256 122,246 C130,232 132,212 124,196 Z"
_DAL_SAG = [("M84,128 C76,146 70,162 66,178", "M66,178 C60,194 56,208 54,222", "M66,178 C70,196 72,212 72,228"),
            ("M84,128 C88,150 90,170 90,188", "M90,188 C86,204 84,218 84,236", "M90,188 C96,204 98,220 98,232")]
_DAL_SOL = [("M136,128 C144,146 150,162 154,178", "M154,178 C160,194 164,208 164,222", "M154,178 C150,196 148,212 148,228"),
            ("M136,128 C132,148 132,168 134,186", "M134,186 C130,204 130,220 132,236")]
_UCLAR = [(54, 222), (72, 228), (84, 236), (98, 232), (164, 222), (148, 228), (132, 236)]


def _salkim(x, y):
    return "".join(f"<circle cx='{x + a}' cy='{y + b}' r='3.4' fill='url(#alvg)' stroke='#b4506a' stroke-width='.5'/>" for a, b in ((-3, 2), (3, 2), (0, 6), (-2, 9), (3, 9)))


_AG_DALLAR = ["M305,180 C292,160 280,146 262,128", "M305,180 C318,160 330,146 348,128", "M305,196 C292,186 280,180 268,176",
              "M305,196 C318,186 330,180 342,176", "M262,128 C256,114 252,104 250,92", "M262,128 C270,116 276,106 280,96",
              "M348,128 C354,114 358,104 360,92", "M348,128 C340,116 334,106 330,96"]
_YAPRAK = [(250, 88), (280, 92), (360, 88), (330, 92), (262, 172), (348, 172), (240, 104), (370, 104), (296, 112), (314, 112)]

AGAC = svg("Soluk borusu, bronşlar, bronşçuklar ve ağaç benzetmesi", (
    f"<path d='{_L_SAG}' fill='#e88b9b' opacity='.28' stroke='#e88b9b' stroke-width='1.4'/>"
    f"<path d='{_L_SOL}' fill='#e88b9b' opacity='.28' stroke='#e88b9b' stroke-width='1.4'/>"
    "<g id='soluk' data-tik='1'><path d='M110,20 L110,104' stroke='#cfe8f5' stroke-width='13' fill='none'/>" + halka(110, 26, 104, 13, 8, "#8fb2c6", 1.8) + "</g>"
    "<g id='brons' data-tik='1'><path d='M110,102 C104,112 94,120 84,128 M110,102 C116,112 126,120 136,128' stroke='#cfe8f5' stroke-width='9' fill='none' stroke-linecap='round'/></g>"
    "<g id='bronscuk' data-tik='1'>" + "".join(f"<path d='{d}' stroke='#f6d1d8' stroke-width='3.2' fill='none' stroke-linecap='round'/>" for k in _DAL_SAG + _DAL_SOL for d in k) + "</g>"
    "<g id='alveol' data-tik='1'>" + "".join(_salkim(x, y) for x, y in _UCLAR) + "</g>"
    + yol("y-hava3", "M110,14 L110,102 C104,112 94,120 84,128 C76,146 70,162 66,178 C60,194 56,208 54,222")
    + kabarcik("hava3", 110, 14, "#ffb36b", r=4.4, n=3)
    # ağaç (benzetme)
    + "<g id='agac' class='iz-gizli' transform='translate(14 0)'>"
    "<g id='a-govde'><path d='M298,280 L300,180 L310,180 L312,280 Z' fill='#8b5a2b'/><path d='M302,270 L303,190' stroke='#a8743f' stroke-width='2'/></g>"
    "<g id='a-dal'>" + "".join(f"<path d='{d}' stroke='#8b5a2b' stroke-width='6' fill='none' stroke-linecap='round'/>" for d in _AG_DALLAR) + "</g>"
    "<g id='a-yaprak'>" + "".join(f"<circle cx='{x}' cy='{y}' r='11' fill='#57b26a' stroke='#2f7a3e' stroke-width='1.2'/><circle cx='{x - 3}' cy='{y - 3}' r='3.5' fill='#8fdc9c' opacity='.6'/>" for x, y in _YAPRAK) + "</g>"
    "</g>"
    + etiket("e-soluk", 118, 50, 160, 40, 164, 45, "Soluk borusu")
    + etiket("e-brons", 130, 118, 168, 104, 172, 109, "Bronş")
    + etiket("e-bronscuk", 150, 166, 188, 160, 192, 165, "Bronşçuk")
    + etiket("e-alveol", 168, 226, 196, 236, 200, 241, "Alveol")
    + yazi("t-govde", 354, 250, ["gövde"], boy=13, renk="#ffd166", kalin=True)
    + yazi("t-dal", 262, 206, ["dallar"], boy=13, renk="#ffd166", kalin=True)
    + yazi("t-yaprak", 319, 62, ["yapraklar"], boy=13, renk="#ffd166", kalin=True)
), GOVDE_DEFS)

# =====================================================================================================================
# Sahne 5: göğüs kafesi, akciğerler, diyafram — soluk alma ve verme
# =====================================================================================================================
_G_SAG = "M194,58 C180,48 152,54 142,82 C132,112 132,156 136,192 C156,200 180,198 196,190 Z"
_G_SOL = "M206,58 C220,48 246,54 256,82 C266,112 266,156 262,192 C244,200 222,198 208,190 C216,178 218,160 210,148 Z"
_KABURGA = "".join(f"<path d='M200,{y} C176,{y - 6} 136,{y + 2} 128,{y + 22}' stroke='#c9d3f2' stroke-width='3' fill='none' opacity='.35' stroke-linecap='round'/>"
                   f"<path d='M200,{y} C224,{y - 6} 264,{y + 2} 272,{y + 22}' stroke='#c9d3f2' stroke-width='3' fill='none' opacity='.35' stroke-linecap='round'/>"
                   for y in (62, 88, 114, 140, 166))
GOGUS = svg("Göğüs kafesi, akciğerler ve diyafram", (
    "<path d='M140,30 Q140,18 154,18 L246,18 Q260,18 260,30 L266,288 L134,288 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<g id='gogus'>"
    "<g class='akc-sis'><g id='kaburga'>" + _KABURGA + "</g>"
    f"<g id='akc'><path d='{_G_SAG}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.4'/><path d='{_G_SOL}' fill='#e88b9b' stroke='#c9637a' stroke-width='1.4'/></g>"
    "<path d='M200,0 L200,64 C196,72 186,78 176,84 M200,64 C204,72 214,78 224,84' stroke='#cfe8f5' stroke-width='7' fill='none' stroke-linecap='round'/></g>"
    "<path id='diyafram' class='dyf' d='M132,226 C160,178 240,178 268,226' stroke='#d4704f' stroke-width='7' fill='none' stroke-linecap='round'/>"
    "</g>"
    # hava okları
    "<g id='hava-gir' class='iz-gizli'><path d='M218,6 L218,40' stroke='#9ad1ff' stroke-width='3'/><path d='M211,32 L218,42 L225,32' stroke='#9ad1ff' stroke-width='3' fill='none' stroke-linejoin='round'/></g>"
    "<g id='hava-cik' class='iz-gizli'><path d='M218,42 L218,8' stroke='#c9d3f2' stroke-width='3'/><path d='M211,16 L218,6 L225,16' stroke='#c9d3f2' stroke-width='3' fill='none' stroke-linejoin='round'/></g>"
    + etiket("e-dyf", 258, 206, 276, 186, 280, 186, "Diyafram")
    + yazi("e-gogus", 66, 130, ["Göğüs boşluğu"], boy=12, renk="#fff", kalin=True)
    + yazi("e-karin", 200, 258, ["Karın boşluğu"], boy=12, renk="#fff", kalin=True)
    + liste("t-al", 66, 40, "SOLUK ALMA", ["Diyafram kasılır,", "düzleşir.", "Göğüs boşluğu", "genişler.", "Akciğerler dolar."], "#8ff0b4")
    + liste("t-ver", 334, 40, "SOLUK VERME", ["Diyafram gevşer,", "kubbeleşir.", "Göğüs boşluğu", "daralır.", "Hava dışarı atılır."], "#ffb38a")
    + "<g id='t-spor' class='iz-gizli'><circle cx='66' cy='214' r='7' fill='#ffd166'/>"
    "<path d='M66,222 L62,244 M64,230 L52,236 M64,230 L78,226 M62,244 L50,262 M62,244 L76,256 L84,268' stroke='#ffd166' stroke-width='4' fill='none' stroke-linecap='round'/>"
    "<text x='66' y='290' text-anchor='middle' fill='#ffd166' font-size='12' font-weight='700'>Spor, heyecan</text></g>"
    + liste("t-dogru", 334, 214, "DOĞRU NEFES", ["1. Burundan al,", "karnını şişir.", "2. 3-4 saniye tut.", "3. Yavaşça ver."], "#ffd166")
))

IZLE = {
    "baslik": "Bir nefesin yolculuğu",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Havanın yolu: burun → yutak → {gırtlak|yemek borusu} → soluk borusu → bronş → bronşçuk → alveol."},
            {"i": 5, "c": "Heyecan, korku ve sporda oksijen ihtiyacı {artar|azalır}; solunum hızlanır."}],
    "bolumler": [
        {
            "baslik": "Solunum sistemi nedir?",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Her gün sayısız kez nefes alıp veriyoruz. Peki nefes almak neden bu kadar önemli?",
                 "vurgu": ["burun"], "isaret": "burun"},
                {"s": "Canlılar, yaşamsal faaliyetlerini sürdürmek için enerji üretmek zorundadır.",
                 "ac": ["hucre", "t-hucre", "hbesin"], "vurgu": ["hucre"], "isaret": "hucre"},
                {"s": "Enerji, besinlerin yapı taşları hücrelerde oksijen kullanılarak ya da kullanılmadan parçalanınca açığa çıkar.",
                 "ac": ["enerji", "t-enerji"], "vurgu": ["enerji"], "isaret": "enerji"},
                {"s": "Enerji üretilirken atık madde olarak karbon dioksit oluşur.",
                 "ac": ["hco2", "t-atik"], "yol": {"n": "hco2", "p": ["y-hco2"]}, "isaret": "hco2"},
                {"s": "Akciğerler, oksijenin kana geçmesini ve karbon dioksidin kandan uzaklaştırılmasını sağlar.",
                 "ac": ["oklar", "t-o2", "t-co2", "go2", "gco2"], "vurgu": ["akc-sag", "akc-sol"],
                 "yol": {"n": "go2", "p": ["y-go2"]}, "sure": 5200, "isaret": "akc-sag"},
                {"s": "Karbon dioksit ise aynı yoldan geçip burundan dışarı atılır.",
                 "kapa": ["go2"], "yol": {"n": "gco2", "p": ["y-gco2"]}, "isaret": "burun"},
                {"s": "Soluk alıp vermeyi sağlayan bu sisteme solunum sistemi denir.",
                 "kapa": ["gco2"], "ac": ["t-sistem"], "vurgu": ["t-sistem"], "isaret": "t-sistem"},
                {"s": "Solunum sistemi burun, yutak, gırtlak, soluk borusu ve akciğerlerden oluşur.",
                 "ac": ["e-burun", "e-yutak", "e-girtlak", "e-soluk", "e-akc"],
                 "vurgu": ["burun", "yutak", "girtlak", "soluk", "akc-sag", "akc-sol"], "isaret": "e-girtlak"},
                {"s": "Akılda kalsın: Soluk alırken havadaki oksijen içeri girer, soluk verirken karbon dioksit dışarı atılır.",
                 "kapa": ["t-atik", "t-o2", "t-co2"], "vurgu": ["oklar"], "isaret": "oklar"},
            ],
            "ozet": [3, 4, 6, 8],
            "ara": {"sonra": 4, "soru": "Oksijeni kana geçiren organ hangisiydi? Dokun.", "hedef": "akc-sag", "dokun": ["burun", "akc-sag", "hucre"], "es": {"akc-sol": "akc-sag"}, "gizle": ["oklar", "t-o2", "t-co2", "go2", "gco2", "t-atik"]},
            "sor": {"soru": "Hücreler enerji üretirken atık madde olarak hangi gaz oluşur?",
                    "secenekler": ["Karbon dioksit", "Oksijen"], "dogru": 0,
                    "ipucu": "Enerji üretilirken oluşan maddeyi vücudun dışarı atması gerekiyordu. Hangi gaz dışarı çıkıyordu?"},
        },
        {
            "baslik": "Burun, yutak ve gırtlak",
            "sahne": BAS,
            "adimlar": [
                {"s": "Başın içine yandan bakalım. Solunum sistemi burunla başlar. Vücuda burundan giren hava, yine burundan çıkar.",
                 "ac": ["e-burun"], "vurgu": ["burun"], "isaret": "burun"},
                {"s": "Burnun iç yüzeyindeki mukus sıvısı, kuru havayı nemlendirir.",
                 "ac": ["mukus", "t-mukus"], "vurgu": ["mukus"], "yol": {"n": "hava", "p": [{"p": "y-hava", "a": 0, "b": .16}]}, "isaret": "mukus"},
                {"s": "Burundaki kılcal damarlar da havayı ısıtır.",
                 "ac": ["kilcal", "t-kilcal", "hava-i"], "kapa": ["hava-s"], "vurgu": ["kilcal"],
                 "yol": {"n": "hava", "p": [{"p": "y-hava", "a": .16, "b": .3}]}, "isaret": "kilcal"},
                {"s": "Burundaki kıllar, havadaki toz ve mikropları tutarak havayı temizlemeye yardımcı olur.",
                 "ac": ["kil", "t-kil", "toz"], "vurgu": ["kil"], "yol": {"n": "toz", "p": ["y-toz"]}, "isaret": "kil"},
                {"s": "Yutak, burun ve ağız boşluğunun arkasındadır. Soluk borusu ile yemek borusunu birleştiren esnek bir yapıdır.",
                 "ac": ["e-yutak", "e-yemek"], "vurgu": ["yutak"], "yol": {"n": "hava", "p": [{"p": "y-hava", "a": .3, "b": .55}]}, "isaret": "yutak"},
                {"s": "Burundan gelen hava, yutaktan gırtlağa geçer. Gırtlak esnek ve kıkırdak yapıdadır.",
                 "ac": ["e-girtlak"], "vurgu": ["girtlak"], "yol": {"n": "hava", "p": [{"p": "y-hava", "a": .55, "b": .76}]}, "isaret": "girtlak"},
                {"s": "Gırtlağın yapısında ses telleri bulunur. Bu teller sesin oluşmasını sağlar.",
                 "ac": ["e-ses", "dalga", "t-merhaba"], "sinif": {"e-sestel": "+iz-kipir"}, "vurgu": ["e-sestel"], "isaret": "e-sestel"},
                {"s": "Hava gırtlaktan sonra soluk borusuna geçer.",
                 "kapa": ["dalga", "t-merhaba"], "sinif": {"e-sestel": "-iz-kipir"}, "ac": ["e-soluk"], "vurgu": ["soluk"],
                 "yol": {"n": "hava", "p": [{"p": "y-hava", "a": .76, "b": 1}]}, "isaret": "soluk"},
                {"s": "Akılda kalsın: Burun havayı nemlendirir, ısıtır ve temizler. Ses telleri gırtlaktadır.",
                 "vurgu": ["burun"], "isaret": "t-kil"},
            ],
            "ozet": [3, 5, 6, 8],
            "ara": {"sonra": 3, "soru": "Burunda havayı ısıtan hangisiydi? Dokun.", "hedef": "kilcal", "dokun": ["mukus", "kilcal", "kil"], "gizle": ["t-mukus", "t-kilcal", "t-kil", "toz", "hava-i"]},
            "sor": {"soru": "Yutak ile soluk borusu arasında bulunan, esnek ve kıkırdak yapıya dokun.", "hedef": "girtlak", "ad": "Gırtlak",
                    "ipucu": "Bu yapı esnek ve kıkırdaktı, içinde sesi oluşturan teller vardı. Adını hatırla, sonra resimde bul."},
        },
        {
            "baslik": "Soluk borusu ve bronşlar",
            "sahne": AGAC,
            "adimlar": [
                {"s": "Soluk borusu, alınan havanın akciğerlere ulaşmasını sağlar. Gırtlak ile akciğerler arasında bulunur.",
                 "ac": ["e-soluk"], "vurgu": ["soluk"], "yol": {"n": "hava3", "p": [{"p": "y-hava3", "a": 0, "b": .32}]}, "isaret": "soluk"},
                {"s": "Soluk borusu kıkırdak yapıdadır.", "vurgu": ["soluk"], "isaret": "e-soluk"},
                {"s": "Soluk borusu akciğere doğru iki kola ayrılır. Bunlara bronş denir. Bronşlar her iki akciğere hava taşır.",
                 "ac": ["e-brons"], "vurgu": ["brons"], "yol": {"n": "hava3", "p": [{"p": "y-hava3", "a": .32, "b": .46}]}, "isaret": "brons"},
                {"s": "Bronşlar akciğerlerin içinde dallara ayrılır. Böylece bronşçuk denen küçük hava kanalları oluşur.",
                 "ac": ["e-bronscuk"], "vurgu": ["bronscuk"], "yol": {"n": "hava3", "p": [{"p": "y-hava3", "a": .46, "b": .8}]}, "isaret": "bronscuk"},
                {"s": "Bronşçuklar havayı alveollere iletir. Alveoller, bronşçukların uçlarındaki hava keseleridir.",
                 "ac": ["e-alveol"], "vurgu": ["alveol"], "yol": {"n": "hava3", "p": [{"p": "y-hava3", "a": .8, "b": 1}]}, "isaret": "alveol"},
                {"s": "Kitabımızda bu yapılar bir ağaca benzetiliyor.", "kapa": ["hava3"], "ac": ["agac"], "isaret": "agac"},
                {"s": "Ağacın gövdesi soluk borusuna, dalları bronşlara benzer.",
                 "ac": ["t-govde", "t-dal"], "vurgu": ["a-govde", "soluk", "a-dal", "brons"], "isaret": "a-dal"},
                {"s": "Yaprakları da alveollere benzer.", "ac": ["t-yaprak"], "vurgu": ["a-yaprak", "alveol"], "isaret": "a-yaprak"},
                {"s": "Akılda kalsın: Soluk borusu bronşlara ayrılır. Bronşçuklar havayı alveollere iletir.",
                 "kapa": ["t-govde", "t-dal", "t-yaprak"], "vurgu": ["soluk", "bronscuk"], "isaret": "e-bronscuk"},
            ],
            "ozet": [0, 2, 3, 4],
            "ara": {"sonra": 4, "soru": "Hava keseleri, yani alveoller hangileri? Dokun.", "hedef": "alveol", "dokun": ["soluk", "brons", "bronscuk", "alveol"]},
            "sor": {"soru": "Soluk borusunun akciğere doğru ayrıldığı iki kola dokun.", "hedef": "brons", "ad": "Bronş",
                    "ipucu": "Ağaç benzetmesini hatırla: bu yapı ağacın hangi kısmına benzetilmişti? Sonra akciğerde bul."},
        },
        {
            "baslik": "Akciğerler ve alveoller",
            "sahne": GOVDE,
            "bas": {"ac": ["bronscuk"]},
            "adimlar": [
                {"s": "Şimdi akciğerlere bakalım. Akciğer, göğüs kafesinin içinde yer alan, süngerimsi yapıda bir organdır.",
                 "ac": ["e-akc"], "vurgu": ["akc-sag", "akc-sol"], "isaret": "akc-sag"},
                {"s": "Akciğer, sağ ve sol akciğer olmak üzere iki parçadan oluşur. Sağ akciğer, sol akciğere göre daha büyüktür.",
                 "kapa": ["e-akc"], "ac": ["e-sag", "e-sol", "t-buyuk"], "vurgu": ["akc-sag"], "isaret": "e-sag"},
                {"s": "Dikkat: Resimde karşımızdaki kişinin sağı, bizim solumuzda kalır.",
                 "ac": ["t-yon"], "vurgu": ["t-yon", "e-sag"], "isaret": "t-yon"},
                {"s": "Şimdi bir bronşçuğun ucuna yakından bakalım.",
                 "kapa": ["t-yon", "t-buyuk"], "ac": ["buyutec"], "isaret": "buyutec", "sure": 2600},
                {"s": "İşte alveoller. Bronşçukların uçlarındaki bu hava keselerinin etrafı kılcal damarlarla çevrilidir.",
                 "sinif": {"kamera": "+yakin"}, "kapa": ["e-sag", "e-sol", "buyutec"], "ac": ["dic", "kh", "l-alveol", "l-kilcal", "l-bronscuk"],
                 "yol": {"n": "kh", "p": [{"p": "y-kh", "a": 0, "b": .5}]}, "vurgu": ["l-alveol", "l-kilcal"], "isaret": "alveol", "sure": 5200},
                {"s": "Soluk alınca hava, bronşçuktan alveollere dolar.",
                 "ac": ["o2a"], "vurgu": ["alveol"], "yol": {"n": "o2a", "p": ["y-o2a"]}, "isaret": "alveol"},
                {"s": "Havadaki oksijen, alveolden kana geçer. Oksijen alan kanı kırmızı gösteriyoruz.",
                 "ac": ["l-o2", "kh-k"], "sinif": {"kh-m": "+iz-kapali"}, "vurgu": ["kilcal"], "yol": {"n": "o2a", "p": ["y-o2b"]}, "isaret": "kilcal", "sure": 4200},
                {"s": "Kandaki karbon dioksit ise alveole, yani havaya geçer. Soluk verince dışarı atılır.",
                 "kapa": ["o2a"], "ac": ["co2", "l-co2"],
                 "yol": {"n": "co2", "p": ["y-co2a", "y-co2b"]}, "isaret": "alveol", "sure": 5200},
                {"s": "Akılda kalsın: Oksijen alveolde kana geçer, karbon dioksit de kandan havaya geçer.",
                 "kapa": ["co2"], "vurgu": ["l-o2", "l-co2"], "yol": {"n": "kh", "p": [{"p": "y-kh", "a": .5, "b": 1}]}, "isaret": "l-o2"},
            ],
            "tekrarSahne": 2,   # kendi başlangıç sahnesi vücut (alveoller görünmez): Ara Durak sorusu ağaç sahnesinde
            "ozet": [1, 4, 6, 7],
            "ara": {"sonra": 2, "soru": "Bu kişinin sağ akciğeri hangisi? Dokun.", "hedef": "akc-sag", "dokun": ["akc-sag", "akc-sol"], "gizle": ["t-yon", "t-buyuk"], "yanlis": "Karşındakinin sağı, resimde solda kalır."},
            "sor": {"soru": "Kandaki karbon dioksidin havaya geçtiği yapıya dokun.", "hedef": "alveol", "ad": "Alveol",
                    "ipucu": "Kan ile hava arasındaki gaz alışverişi, bronşçukların en ucundaki küçük yapılarda oluyordu. Hangileriydi?"},
        },
        {
            "baslik": "Diyafram: soluk alma ve verme",
            "sahne": GOGUS,
            "adimlar": [
                {"s": "Göğüs boşluğu ile karın boşluğunu ayıran kaslı yapıya diyafram denir.",
                 "ac": ["e-dyf", "e-gogus", "e-karin"], "vurgu": ["diyafram"], "isaret": "diyafram"},
                {"s": "Diyafram, solunum sistemine yardımcı olan bir kastır.", "vurgu": ["diyafram", "e-dyf"], "isaret": "e-dyf"},
                {"s": "Soluk alırken diyafram kasılır ve düzleşir. Kaburgaların arasındaki kaslar da kasılır.",
                 "sinif": {"gogus": "+sis"}, "kapa": ["e-gogus", "e-karin"], "ac": ["t-al"], "vurgu": ["diyafram", "kaburga"], "isaret": "diyafram", "sure": 4600},
                {"s": "Göğüs boşluğu genişler, akciğerlerin hacmi artar ve akciğerler hava ile dolar.",
                 "ac": ["hava-gir"], "vurgu": ["akc"], "isaret": "akc"},
                {"s": "Soluk verirken diyafram gevşeyerek kubbeleşir. Göğüs boşluğu daralır ve akciğerlerdeki hava dışarı atılır.",
                 "sinif": {"gogus": "-sis"}, "kapa": ["hava-gir"], "ac": ["hava-cik", "t-ver"], "vurgu": ["diyafram"], "isaret": "diyafram", "sure": 5600},
                {"s": "Heyecan, korku ya da spor gibi durumlarda hücrelerin oksijen ihtiyacı artar. Soluk alıp verme hızımız da artar.",
                 "sinif": {"gogus": "+iz-nefes-h"}, "kapa": ["hava-cik", "t-al", "t-ver"], "ac": ["t-spor"], "vurgu": ["akc"], "isaret": "t-spor"},
                {"s": "Doğru nefes alırken göğüs kafesi yerine diyaframı hareket ettiririz. Burundan alırken karnımızı şişiririz.",
                 "sinif": {"gogus": "-iz-nefes-h +iz-nefes"}, "kapa": ["t-spor"], "ac": ["t-dogru"], "vurgu": ["diyafram"], "isaret": "t-dogru"},
                {"s": "Nefesi 3-4 saniye tutarız. Sonra karnımızı yavaşça içe çekerek nefesi genellikle alırken olduğundan daha yavaş veririz.",
                 "vurgu": ["t-dogru"], "isaret": "t-dogru"},
                {"s": "Akılda kalsın: Diyafram kasılınca soluk alırız, gevşeyince soluk veririz.",
                 "sinif": {"gogus": "-iz-nefes"}, "vurgu": ["diyafram"], "isaret": "diyafram"},
            ],
            "ozet": [0, 2, 4, 8],
            "ara": {"sonra": 4, "soru": "Diyafram hangisiydi? Dokun.", "hedef": "diyafram", "dokun": ["diyafram", "akc", "kaburga"]},
            "sor": {"soru": "Diyafram gevşeyip kubbeleşince ne olur?",
                    "secenekler": ["Akciğerlerdeki hava dışarı atılır", "Akciğerler hava ile dolar"], "dogru": 0,
                    "ipucu": "Diyafram gevşeyince göğüs boşluğu genişliyor muydu, daralıyor muydu? Hatırla."},
        },
    ],
    "kartlar": {
        "Solunum Sistemi": {"bolum": 0, "kadar": 8, "vurgu": ["burun", "yutak", "girtlak", "soluk", "akc-sag", "akc-sol"], "klip": [3, 8]},
        "Burun": {"bolum": 1, "kadar": 4, "vurgu": ["burun"], "klip": [0, 4]},
        "Yutak ve Gırtlak": {"bolum": 1, "kadar": 7, "vurgu": ["yutak", "girtlak"], "klip": [4, 7]},
        "Soluk Borusu ve Bronşlar": {"bolum": 2, "kadar": 4, "vurgu": ["soluk", "brons", "bronscuk"], "klip": [0, 4]},
        "Akciğerler ve Alveoller": {"bolum": 3, "kadar": 8, "vurgu": ["alveol", "kilcal"], "klip": [4, 8]},
        "Diyafram": {"bolum": 4, "kadar": 2, "vurgu": ["diyafram", "e-dyf"], "klip": [0, 2]},
        "Soluk Alma ve Verme": {"bolum": 4, "kadar": 5, "vurgu": ["diyafram", "akc"], "klip": [2, 5]},
    },
}
