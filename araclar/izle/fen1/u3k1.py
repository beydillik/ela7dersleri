# Fen u3k1 — Sindirim Sistemi ve Organları · İzle verisi (kitap s. 92, 94, 95)
# Kaynak cümleler: s. 92 Bilgi Bankası (sindirim, fiziksel/kimyasal sindirim, enzim, karaciğer/safra, pankreas),
# s. 94 Bağlantı Noktası (elmanın yolculuğu, bulamaç), s. 95 Görsel 3.1.1 (organ görevleri, villus).

# ---------- Sahne 1: sindirim nedir (elma → parçalar → yapı taşları → kan) ----------
ELMA = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sindirim: elmanın küçük parçalara ayrılması'>"
    "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
    "<g id='t-sind' class='iz-gizli'><text x='200' y='34' text-anchor='middle' fill='#ffd166' font-size='22' font-weight='700'>SİNDİRİM</text>"
    "<text x='200' y='58' text-anchor='middle' fill='#fff' font-size='14'>Besini kana geçebilecek kadar küçük parçalara ayırmak</text></g>"
    "<g id='elma'><circle cx='62' cy='150' r='30' fill='#e63946'/><circle cx='52' cy='140' r='8' fill='#ff8a8a' opacity='.6'/>"
    "<path d='M62,121 C62,112 66,106 70,103' stroke='#7a4b2a' stroke-width='4' fill='none' stroke-linecap='round'/>"
    "<path d='M66,112 C76,100 90,104 92,110 C82,116 72,116 66,112 Z' fill='#6ab04c'/>"
    "<text x='62' y='200' text-anchor='middle' fill='#fff' font-size='13'>Elma</text></g>"
    "<g id='ok1' class='iz-gizli'><path d='M100,150 L142,150' stroke='#9fb0e0' stroke-width='4' stroke-linecap='round'/><path d='M136,142 L146,150 L136,158' stroke='#9fb0e0' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>"
    "<g id='parca' class='iz-gizli'><path d='M160,132 L176,128 L180,142 L166,148 Z' fill='#e63946'/><path d='M186,136 L200,132 L204,146 L190,150 Z' fill='#f1e3c8'/>"
    "<path d='M164,156 L178,152 L182,166 L168,170 Z' fill='#f1e3c8'/><path d='M190,156 L206,154 L206,168 L192,170 Z' fill='#e63946'/>"
    "<path d='M176,172 L188,170 L190,182 L178,184 Z' fill='#f1e3c8'/></g>"
    "<g id='t-fiz' class='iz-gizli'><text x='184' y='212' text-anchor='middle' fill='#7fd1ff' font-size='14' font-weight='700'>Fiziksel sindirim</text>"
    "<text x='184' y='230' text-anchor='middle' fill='#c9d3f2' font-size='12'>çiğneme, kas hareketleri</text></g>"
    "<g id='ok2' class='iz-gizli'><path d='M222,150 L262,150' stroke='#9fb0e0' stroke-width='4' stroke-linecap='round'/><path d='M256,142 L266,150 L256,158' stroke='#9fb0e0' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>"
    "<g id='t-kim' class='iz-gizli'><text x='292' y='104' text-anchor='middle' fill='#c3a6ff' font-size='14' font-weight='700'>Kimyasal sindirim</text>"
    "<text x='292' y='122' text-anchor='middle' fill='#c9d3f2' font-size='12'>enzimler ve su</text></g>"
    "<g id='damar' class='iz-gizli'><rect x='358' y='86' width='24' height='170' rx='12' fill='#b23a48'/><rect x='363' y='92' width='14' height='158' rx='7' fill='#d64f5f'/>"
    "<text x='370' y='80' text-anchor='middle' fill='#fff' font-size='13'>Kan</text></g>"
    "<path id='y-kan' d='M295,150 C315,148 345,148 370,150' fill='none' stroke='none'/>"
    "<g id='nokta' class='iz-gizli' transform='translate(295 150)'><circle cx='-8' cy='-10' r='3' fill='#ffd166'/><circle cx='4' cy='-12' r='3' fill='#fff'/>"
    "<circle cx='-4' cy='0' r='3' fill='#ffd166'/><circle cx='8' cy='2' r='3' fill='#fff'/><circle cx='-8' cy='11' r='3' fill='#fff'/><circle cx='4' cy='12' r='3' fill='#ffd166'/></g>"
    "</svg>"
)

# ---------- Sahne 2–5: sindirim sistemi (gövde) ----------
def etiket(id_, x1, y1, x2, y2, tx, ty, yazi, sag=True):
    anc = "start" if sag else "end"
    return (f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.3'/>"
            f"<text x='{tx}' y='{ty}' text-anchor='{anc}' fill='#fff' font-size='14'>{yazi}</text></g>")

GOVDE = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sindirim sistemi organları'>"
    "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
    # gövde
    "<circle cx='170' cy='46' r='31' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<rect x='158' y='74' width='24' height='20' fill='#2c3866'/>"
    "<path d='M112,102 Q112,90 126,90 L214,90 Q228,90 228,102 L232,280 Q232,293 219,293 L124,293 Q109,293 110,280 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<circle cx='159' cy='40' r='3' fill='#c9d3f2'/><circle cx='181' cy='40' r='3' fill='#c9d3f2'/>"
    # organlar (çizim sırası: arkadakiler önce)
    "<path id='karaciger' data-tik='1' d='M116,128 C130,110 168,112 176,124 C180,138 168,152 150,160 C132,166 114,152 116,128 Z' fill='#9c4a3c'/>"
    "<ellipse id='safra' data-tik='1' cx='152' cy='164' rx='7' ry='5' fill='#6ab04c'/>"
    "<path id='kalin' data-tik='1' d='M138,262 L135,204 Q135,196 143,196 L212,196 Q221,196 221,205 L219,250 Q218,264 200,267 L184,269 Q177,271 177,281' stroke='#c08497' stroke-width='12' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
    "<path id='pankreas' data-tik='1' d='M180,182 C196,176 214,176 226,181 C228,187 214,190 198,189 C188,189 180,188 180,182 Z' fill='#e9c46a'/>"
    "<path id='ince' data-tik='1' d='M188,184 C158,194 150,208 176,210 C204,212 206,224 178,226 C150,228 150,240 176,242 C196,244 196,252 172,254 C158,255 148,256 140,258' stroke='#f7a8b8' stroke-width='7' fill='none' stroke-linecap='round'/>"
    "<path id='mide' data-tik='1' d='M178,134 C204,122 232,136 228,162 C224,186 196,190 184,176 C176,166 186,156 194,152 C186,148 178,142 178,134 Z' fill='#e76f51'/>"
    "<path id='yutak' data-tik='1' d='M170,63 L170,94' stroke='#f4a261' stroke-width='9' fill='none' stroke-linecap='round'/>"
    "<path id='boru' data-tik='1' d='M170,94 C171,110 176,124 178,138' stroke='#f6bd60' stroke-width='8' fill='none' stroke-linecap='round'/>"
    "<ellipse id='agiz' data-tik='1' cx='170' cy='58' rx='11' ry='5' fill='#ef6f7a'/>"
    "<circle id='anus' data-tik='1' cx='177' cy='286' r='5' fill='#b5838d'/>"
    # hareket yolları (görünmez)
    "<path id='y-mide1' d='M178,138 C190,140 200,148 205,158' fill='none' stroke='none'/>"
    "<path id='y-mide2' d='M205,158 C202,170 194,178 188,184' fill='none' stroke='none'/>"
    "<path id='y-safra' d='M152,164 C165,172 176,180 188,185' fill='none' stroke='none'/>"
    "<path id='y-pank' d='M206,184 C200,185 194,185 189,185' fill='none' stroke='none'/>"
    # su emilimi
    "<g id='sular' class='iz-gizli'><path d='M124,212 C120,218 120,222 124,222 C128,222 128,218 124,212 Z' fill='#5ab0ff'/>"
    "<path d='M122,232 C118,238 118,242 122,242 C126,242 126,238 122,232 Z' fill='#5ab0ff'/><path d='M125,250 C121,256 121,260 125,260 C129,260 129,256 125,250 Z' fill='#5ab0ff'/></g>"
    # salgı damlaları
    "<g id='damla1' class='iz-gizli' transform='translate(152 164)'><circle r='4.5' fill='#8bd16a' stroke='#fff' stroke-width='1'/></g>"
    "<g id='damla2' class='iz-gizli' transform='translate(206 184)'><circle r='4.5' fill='#ffe08a' stroke='#fff' stroke-width='1'/></g>"
    # lokma
    "<g id='lokma' class='iz-gizli' transform='translate(170 58)'><circle class='lok-ic' r='6' fill='#a7c957' stroke='#fff' stroke-width='1.5'/></g>"
    # villus yakın çekim
    "<g id='villus' class='iz-gizli'><rect x='10' y='12' width='104' height='92' rx='12' fill='#26305a' stroke='#f7a8b8' stroke-width='2'/>"
    "<text x='62' y='30' text-anchor='middle' fill='#fff' font-size='12' font-weight='700'>Villuslar</text>"
    "<path d='M18,92 L18,74 Q24,58 30,74 L30,92 L36,92 L36,70 Q42,54 48,70 L48,92 L54,92 L54,72 Q60,56 66,72 L66,92 L72,92 L72,70 Q78,54 84,70 L84,92 L90,92 L90,74 Q96,58 102,74 L102,92 Z' fill='#f7a8b8'/>"
    "<rect x='16' y='92' width='92' height='6' rx='3' fill='#d64f5f'/>"
    "<circle cx='42' cy='46' r='2.5' fill='#ffd166'/><circle cx='60' cy='42' r='2.5' fill='#ffd166'/><circle cx='78' cy='48' r='2.5' fill='#ffd166'/></g>"
    # etiketler
    + etiket("e-agiz", 183, 58, 244, 58, 248, 63, "Ağız")
    + etiket("e-yutak", 176, 80, 244, 84, 248, 89, "Yutak")
    + etiket("e-boru", 178, 118, 244, 114, 248, 119, "Yemek borusu")
    + etiket("e-mide", 229, 150, 244, 150, 248, 155, "Mide")
    + etiket("e-pankreas", 227, 184, 244, 184, 248, 189, "Pankreas")
    + etiket("e-ince", 206, 226, 244, 226, 248, 231, "İnce bağırsak")
    + etiket("e-anus", 183, 286, 244, 286, 248, 291, "Anüs")
    + etiket("e-karaciger", 118, 126, 104, 122, 100, 127, "Karaciğer", sag=False)
    + etiket("e-safra", 145, 166, 104, 166, 100, 171, "Safra kesesi", sag=False)
    + etiket("e-kalin", 132, 228, 104, 228, 100, 233, "Kalın bağırsak", sag=False)
    + "</svg>"
)

# ---------- Sahne 3: mide, yüksek kaliteli yakın çekim (2. tur, 3 Aralık 2026) ----------
# Gövde sahnesinin aynısı; basit mide yerine katmanlı mide çizilir ve bütün gövde bir "kamera" grubuna alınır.
# Kamera yakınlaşınca (sınıf yakin) mide ekranı doldurur: ekran = 3 × (gövde − (137.3, 106)). Ekran etiketleri kameranın dışında.
# Görsel basitleştirmeler (kitap dışı, anlatımda iddia edilmez): protein zincirinin kopması, mide çıkışının (kapının) açılması.
MIDE_BASIT = "<path id='mide' data-tik='1' d='M178,134 C204,122 232,136 228,162 C224,186 196,190 184,176 C176,166 186,156 194,152 C186,148 178,142 178,134 Z' fill='#e76f51'/>"
_SVG_AC = "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Mide: yakın çekim'>"
_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
_ANUS = "<circle id='anus' data-tik='1' cx='177' cy='286' r='5' fill='#b5838d'/>"
assert MIDE_BASIT in GOVDE and _ZEMIN in GOVDE and _ANUS in GOVDE

MIDE_DEFS = (
    "<defs><linearGradient id='mgd' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#f7a083'/><stop offset='.55' stop-color='#e2694c'/><stop offset='1' stop-color='#a93b29'/></linearGradient>"
    "<radialGradient id='mgi' cx='.5' cy='.45' r='.65'><stop offset='0' stop-color='#c2556a'/><stop offset='1' stop-color='#6a1f33'/></radialGradient>"
    "<radialGradient id='vin' cx='205' cy='154' r='66' gradientUnits='userSpaceOnUse'><stop offset='.42' stop-color='#1b2340' stop-opacity='0'/><stop offset='.8' stop-color='#161c38' stop-opacity='.9'/><stop offset='1' stop-color='#141a33' stop-opacity='.97'/></radialGradient>"
    "<linearGradient id='bgd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f0d27a'/><stop offset='1' stop-color='#b8892f'/></linearGradient>"
    "<linearGradient id='dbg' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#d98f3e'/><stop offset='.5' stop-color='#f7c77e'/><stop offset='1' stop-color='#d98f3e'/></linearGradient></defs>"
)
_BORU_D = "M170.5,96 C171,112 174,126 176.8,140"
_DIS = "M176,140 C174,128 184,118 198,117 C214,116 228,126 231,142 C234,160 228,178 214,186 C204,191 194,190 189,184 L186,181 C190,176 196,172 199,166 C202,158 196,150 188,148 C182,147 178,145 176,140 Z"
_IC = "M180,141 C179,131 187,123 198,122 C211,121 223,129 226,143 C229,159 224,174 212,181 C204,185 196,184 192,180 C195,174 201,168 203,161 C205,152 198,145 189,143 C185,143 181,143 180,141 Z"
_KIVRIM = ["M190,129 C195,126 199,132 204,129 C209,126 213,132 219,130", "M204,140 C208,137 212,143 216,140 C219,138 222,142 224,141",
           "M207,152 C211,149 215,155 219,152 C221,150 223,154 225,153", "M205,164 C209,161 213,167 217,164 C219,163 221,166 222,165",
           "M198,176 C202,173 206,179 210,176 C212,175 214,177 216,176"]
_KAS = ["M200,119.4 C215,119 227,128 229.6,143 C232,160 226,177 213,184.6", "M201,121.6 C213,121.4 224,130 226.6,144 C229,159 223,174 212,182.2"]

def _boncuk(xs, ys):
    return "".join(f"<circle cx='{x}' cy='{y}' r='1.6' fill='#ffd166' stroke='#fff' stroke-width='.3'/>" for x, y in zip(xs, ys))
def _bag(x1, y1, x2, y2, sinif=""):
    return f"<line{(' class=' + chr(39) + sinif + chr(39)) if sinif else ''} x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#ffd166' stroke-width='.7'/>"
_PX = [207, 209.5, 212, 214.5, 217, 219.5, 222]
_PY = [150, 148.8, 150, 151.2, 150, 148.8, 150]
PROTEIN = (
    "<g id='protein' class='iz-gizli'>"
    + _bag(_PX[1], _PY[1], _PX[2], _PY[2], "pz-bag") + _bag(_PX[4], _PY[4], _PX[5], _PY[5], "pz-bag")
    + "<g class='pz' style='--dx:-3px;--dy:-2.5px'>" + _bag(_PX[0], _PY[0], _PX[1], _PY[1]) + _boncuk(_PX[:2], _PY[:2]) + "</g>"
    + "<g class='pz' style='--dx:0px;--dy:3px'>" + _bag(_PX[2], _PY[2], _PX[3], _PY[3]) + _bag(_PX[3], _PY[3], _PX[4], _PY[4]) + _boncuk(_PX[2:5], _PY[2:5]) + "</g>"
    + "<g class='pz' style='--dx:3px;--dy:-2px'>" + _bag(_PX[5], _PY[5], _PX[6], _PY[6]) + _boncuk(_PX[5:], _PY[5:]) + "</g></g>"
)
_DAMLA = [(205, 123.6, "0px", "3px"), (224, 140, "-3px", "0px"), (225.6, 156, "-3.2px", "0px"), (219, 175, "-2.4px", "-2.4px"), (188, 126, "1px", "3px"), (204.6, 163, "3px", "0px")]
MIDE_DETAY = (
    "<rect id='vinyet' class='iz-gizli' x='120' y='96' width='170' height='125' fill='url(#vin)'/>"
    f"<g id='dboru' class='iz-gizli'><path d='{_BORU_D}' stroke='#c87a35' stroke-width='8.5' fill='none' stroke-linecap='round'/>"
    f"<path d='{_BORU_D}' stroke='url(#dbg)' stroke-width='7' fill='none' stroke-linecap='round'/>"
    "<path d='M170.6,98 C171.1,112 174,126 176.6,139' stroke='#8a3f22' stroke-width='1.6' fill='none' stroke-linecap='round' opacity='.7'/></g>"
    f"<g id='mide' data-tik='1'><path d='{_DIS}' fill='url(#mgd)' stroke='#7d2a1c' stroke-width='.9'/>"
    + "".join(f"<path d='{k}' fill='none' stroke='#ffc2ad' stroke-width='.5' stroke-dasharray='2.5 1.6' opacity='.55'/>" for k in _KAS)
    + f"<path d='{_IC}' fill='url(#mgi)' stroke='#8e2b3d' stroke-width='.5'/>"
    + "".join(f"<path d='{k}' fill='none' stroke='#f08a98' stroke-width='.7' stroke-linecap='round' opacity='.8'/>" for k in _KIVRIM)
    + "<ellipse cx='207' cy='123' rx='8' ry='3' transform='rotate(-10 207 123)' fill='#fff' opacity='.28'/></g>"
    "<g id='pilor'><ellipse cx='187.6' cy='182.6' rx='3.4' ry='2.4' fill='#9b3446' stroke='#ffb3a0' stroke-width='.5'/>"
    "<ellipse class='pilor-ic' cx='187.6' cy='182.6' rx='2.3' ry='1.5' fill='#2a0a12'/></g>"
    "<g id='mparca' class='iz-gizli'><path d='M203,155 l3.4,-1.6 l1.6,3 l-3.2,1.5 Z' fill='#e63946'/><path d='M211,147 l3,-.6 l.8,3.2 l-3.2,.6 Z' fill='#f1e3c8'/>"
    "<path d='M215,160 l3.2,.4 l-.6,3.2 l-3,-.6 Z' fill='#e63946'/><path d='M205,166 l3,-1 l1,3 l-3,1 Z' fill='#f1e3c8'/>"
    "<path d='M217,152 l2.8,-1.4 l1.4,2.6 l-2.8,1.4 Z' fill='#f1e3c8'/><path d='M209,172 l3,.2 l-.4,3 l-3,-.4 Z' fill='#e63946'/></g>"
    "<g id='ozsu' class='iz-gizli iz-damla'>"
    + "".join(f"<circle class='dm' cx='{x}' cy='{y}' r='1.3' fill='#8fdcff' stroke='#fff' stroke-width='.3' style='--dx:{dx};--dy:{dy}'/>" for x, y, dx, dy in _DAMLA)
    + "</g>" + PROTEIN +
    "<g id='mbulamac' class='iz-gizli'><path d='M202,171 C206,163 217,157 223,163 C228,169 222,179 212,180 C205,181 199,177 202,171 Z' fill='url(#bgd)' stroke='#fff3c4' stroke-width='.4'/>"
    "<circle cx='209' cy='168' r='.9' fill='#8a6420'/><circle cx='215' cy='172' r='.8' fill='#8a6420'/><circle cx='219' cy='165' r='.7' fill='#8a6420'/><circle cx='206' cy='175' r='.7' fill='#8a6420'/></g>"
    f"<path id='y-dboru' d='M170.5,98 C171,112 174,126 176.8,140 C182,146 192,150 204,156' fill='none' stroke='none'/>"
    "<path id='y-dpilor' d='M204,176 C198,180 192,182 187.6,182.6 C183,184 178,187 172,190' fill='none' stroke='none'/>"
    "<g id='dlokma' class='iz-gizli' transform='translate(170.5 98)'><ellipse class='iz-dalga' rx='5.2' ry='5.6' fill='none' stroke='#ffd59a' stroke-width='1.4' opacity='.8'/>"
    "<ellipse rx='3.3' ry='3.8' fill='#a7c957' stroke='#fff' stroke-width='.6'/></g>"
    "<g id='dakis' class='iz-gizli' transform='translate(204 176)'><ellipse rx='2.6' ry='2' fill='#e3bf55' stroke='#fff' stroke-width='.4'/></g>"
)

def _ekran(id_, x1, y1, x2, y2, tx, ty, satirlar):
    t = "".join(f"<text x='{tx}' y='{ty + 16 * i}' text-anchor='middle' fill='#fff' font-size='14' font-weight='700'>{s_}</text>" for i, s_ in enumerate(satirlar))
    return f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.5'/>{t}</g>"
EKRAN_ETIKET = (
    _ekran("l-boru", 66, 52, 102, 52, 38, 46, ["Yemek", "borusu"])
    + _ekran("l-kas", 324, 134, 292, 138, 354, 130, ["Mide", "kasları"])
    + _ekran("l-ozsu", 322, 74, 262, 114, 350, 56, ["Mide öz suyu", "(enzimler)"])
    + _ekran("l-protein", 326, 198, 258, 136, 354, 206, ["Protein"])
    + _ekran("l-bulamac", 300, 262, 240, 206, 334, 276, ["Bulamaç"])
    + _ekran("l-ince", 76, 246, 102, 251, 46, 236, ["İnce", "bağırsağa"])
)
_ic = GOVDE.split(_ZEMIN, 1)[1].rsplit("</svg>", 1)[0].replace(MIDE_BASIT, "").replace(_ANUS, _ANUS + MIDE_DETAY)
MIDE = (_SVG_AC + MIDE_DEFS + _ZEMIN
        + "<g id='kamera' class='iz-kamera' style='--yakin: scale(3) translate(-137.3px, -106px)'>" + _ic + "</g>"
        + EKRAN_ETIKET + "</svg>")

YOL = ["e-agiz", "e-yutak", "e-boru", "e-mide", "e-ince", "e-kalin", "e-anus"]
YARDIMCI = ["e-karaciger", "e-safra", "e-pankreas"]

IZLE = {
    "baslik": "Bir elmanın vücuttaki yolculuğu",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Fiziksel sindirim besini küçük parçalara böler; kimyasal sindirim {enzimler|dişler} ve su ile yapı taşlarına ayırır."},
            {"i": 3, "c": "Sindirim ağızda başlar, {ince bağırsakta|kalın bağırsakta} tamamlanır; yutak ve yemek borusunda sindirim olmaz."}],
    "bolumler": [
        {
            "baslik": "Sindirim nedir?",
            "sahne": ELMA,
            "adimlar": [
                {"s": "Bir elmayı ısırıp yuttuğunu düşün. Bu elma vücudunda uzun bir yolculuğa çıkacak.", "vurgu": ["elma"]},
                {"s": "Önce elma; çiğneme, kas hareketleri ve özel sıvılarla küçük parçalara ayrılır. Buna fiziksel sindirim denir.",
                 "ac": ["ok1", "parca", "t-fiz"], "vurgu": ["parca"]},
                {"s": "Sonra enzimler ve su, bu parçaları kana geçebilecek kadar küçük yapı taşlarına ayırır. Buna kimyasal sindirim denir.",
                 "ac": ["ok2", "nokta", "t-kim"], "vurgu": ["nokta"]},
                {"s": "Enzimler, besinlerin parçalanmasını hızlandıran yapılardır.", "vurgu": ["t-kim"]},
                {"s": "Bu küçücük yapı taşları kana geçer.", "ac": ["damar"], "yol": {"n": "nokta", "p": ["y-kan"]}},
                {"s": "Besinlerin kana geçebilecek kadar küçük parçalara ayrılmasına sindirim denir.", "ac": ["t-sind"], "vurgu": ["t-sind"]},
                {"s": "Akılda kalsın: Fiziksel sindirim böler, kimyasal sindirim ayrıştırır.", "vurgu": ["t-fiz", "t-kim"]},
            ],
            "ozet": [5, 6],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "ara": {"sonra": 3, "soru": "Enzimlerle oluşan yapı taşları hangileri? Dokun.", "hedef": "nokta", "dokun": ["elma", "parca", "nokta"], "gizle": ["t-fiz", "t-kim"]},
            "sor": {"soru": "Besinleri enzimler ve su yardımıyla yapı taşlarına ayıran sindirim hangisidir?",
                    "secenekler": ["Fiziksel sindirim", "Kimyasal sindirim"], "dogru": 1,
                    "ipucu": "Enzimler ve su hangi sindirimde görev yapıyordu? Anlatımı hatırla."},
        },
        {
            "baslik": "Ağız, yutak ve yemek borusu",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Şimdi elmanın vücuttaki yolunu izleyelim. Bu yolda uyum içinde çalışan organlar sindirim sistemini oluşturur.", "ac": ["lokma"]},
                {"s": "Yolculuk ağızda başlar. Dişler elmayı çiğneyip parçalar. Bu, fiziksel sindirimdir.", "ac": ["e-agiz"], "vurgu": ["agiz"]},
                {"s": "Tükürükteki enzimler de karbohidratları parçalamaya başlar. Bu, kimyasal sindirimdir.", "vurgu": ["agiz"], "sinif": {"lokma": "+kucuk"}},
                {"s": "Yani hem fiziksel hem kimyasal sindirim ağızda başlar.", "vurgu": ["agiz", "e-agiz"]},
                {"s": "Yutak, lokmayı ağızdan yemek borusuna iletir.", "ac": ["e-yutak"], "vurgu": ["yutak"], "yol": {"n": "lokma", "p": ["yutak"]}},
                {"s": "Yemek borusu da kas hareketleriyle lokmayı mideye taşır.", "ac": ["e-boru"], "vurgu": ["boru"], "yol": {"n": "lokma", "p": ["boru"]}},
                {"s": "Dikkat! Yutakta ve yemek borusunda sindirim olmaz. Bu ikisi sadece taşır.", "vurgu": ["yutak", "boru"]},
            ],
            "ozet": [3, 6],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "ara": {"sonra": 4, "soru": "Lokmayı yemek borusuna ileten hangisiydi? Dokun.", "hedef": "yutak", "dokun": ["agiz", "yutak", "boru", "mide"], "gizle": ["lokma"]},
            "sor": {"soru": "Sindirimin başladığı organa dokun.", "hedef": "agiz", "ad": "Ağız",
                    "ipucu": "Yolculuğun ilk durağını düşün."},
        },
        {
            "baslik": "Mide",
            "sahne": MIDE,
            "bas": {"ac": ["e-agiz", "e-yutak", "e-boru", "lokma"], "sinif": {"lokma": "+kucuk"}, "yol": {"n": "lokma", "p": ["boru"]}},
            "adimlar": [
                {"s": "Lokma yemek borusundan mideye geliyor. Şimdi mideye yakından bakalım.",
                 "sinif": {"kamera": "+yakin"}, "kapa": ["e-agiz", "e-yutak", "e-boru", "lokma"], "ac": ["vinyet", "dboru", "dlokma", "l-boru"],
                 "yol": {"n": "dlokma", "p": ["y-dboru"]}, "isaret": "dboru", "sure": 4600},
                {"s": "Yemek borusu, kas hareketleriyle lokmayı mideye iletti.", "kapa": ["dlokma", "l-boru"], "ac": ["mparca"], "isaret": "mparca"},
                {"s": "Midedeki kaslar kasılıp gevşer. Bu hareketle besinler küçük parçalara ayrılır. Bu, fiziksel sindirimdir.",
                 "ac": ["l-kas"], "sinif": {"mide": "+iz-calkala", "mparca": "+iz-dondur"}, "vurgu": ["l-kas"], "isaret": "l-kas"},
                {"s": "Midede mide öz suyu bulunur. Bu sıvının içinde enzimler vardır.", "ac": ["ozsu", "l-ozsu"], "vurgu": ["l-ozsu"], "isaret": "ozsu"},
                {"s": "Mide öz suyundaki enzimlerle proteinlerin kimyasal sindirimi başlar. Yani proteinler küçük yapı taşlarına ayrılmaya başlar.",
                 "ac": ["protein", "l-protein"], "sinif": {"protein": "+kirik"}, "vurgu": ["l-protein"], "isaret": "protein"},
                {"s": "Akılda kalsın: Proteinlerin kimyasal sindirimi midede başlar.", "vurgu": ["mide", "l-protein"], "isaret": "protein"},
                {"s": "Böylece besinler bulamaç, yani yumuşak bir karışım hâline gelir.",
                 "kapa": ["mparca", "protein", "ozsu", "l-kas", "l-ozsu", "l-protein"], "ac": ["mbulamac", "l-bulamac"],
                 "sinif": {"mide": "-iz-calkala"}, "vurgu": ["l-bulamac"], "isaret": "mbulamac"},
                {"s": "Bulamaç hâline gelen besinler buradan ince bağırsağa gönderilir.",
                 "sinif": {"pilor": "+acik"}, "ac": ["dakis", "l-ince"], "yol": {"n": "dakis", "p": ["y-dpilor"]}, "isaret": "pilor"},
                {"s": "Mide, yemek borusu ile ince bağırsak arasındadır.",
                 "sinif": {"kamera": "-yakin", "lokma": "+bulamac", "pilor": "-acik"},
                 "kapa": ["vinyet", "dboru", "l-bulamac", "l-ince", "dakis", "mbulamac"], "ac": ["e-agiz", "e-yutak", "e-boru", "e-mide", "lokma"],
                 "yol": {"n": "lokma", "p": ["y-mide1", "y-mide2"]}, "isaret": "mide"},
            ],
            "tekrarSahne": 1,   # mide sahnesinde mide ayrıntılı çizili: Ara Durak sorusu düz vücut sahnesinde
            "ozet": [2, 5, 7],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "ara": {"sonra": 3, "soru": "Enzimlerin bulunduğu sıvı hangisi? Dokun.", "hedef": "ozsu", "dokun": ["ozsu", "mparca", "dboru"], "es": {"mide": "ozsu"}},
            "sor": {"soru": "Proteinlerin kimyasal sindirimi hangi organda başlar? Dokun.", "hedef": "mide", "ad": "Mide",
                    "ipucu": "Ağızda karbohidratların sindirimi başlıyordu. Proteinler için anlatımda yakından baktığımız organı düşün."},
        },
        {
            "baslik": "İnce bağırsak ve yardımcı organlar",
            "sahne": GOVDE,
            "bas": {"ac": ["e-mide", "e-boru", "lokma"], "sinif": {"lokma": "+kucuk +bulamac"}, "yol": {"n": "lokma", "p": ["y-mide2"]}},
            "adimlar": [
                {"s": "İnce bağırsağa iki yardımcı organ salgı gönderir: karaciğer ve pankreas.", "vurgu": ["karaciger", "pankreas"]},
                {"s": "Karaciğer safra sıvısı üretir. Safra, safra kesesinde toplanır ve ince bağırsağa gönderilir.",
                 "ac": ["e-karaciger", "e-safra", "damla1"], "vurgu": ["karaciger", "safra"], "yol": {"n": "damla1", "p": ["y-safra"]}},
                {"s": "Safra, yağların fiziksel sindirimine yardım eder.", "kapa": ["damla1"]},
                {"s": "Pankreas da pankreas öz suyunu ince bağırsağa gönderir. Bu sıvı kimyasal sindirime yardım eder.",
                 "ac": ["e-pankreas", "damla2"], "vurgu": ["pankreas"], "yol": {"n": "damla2", "p": ["y-pank"]}},
                {"s": "İnce bağırsakta besinlerin fiziksel ve kimyasal sindirimi tamamlanır.",
                 "kapa": ["damla2"], "ac": ["e-ince"], "vurgu": ["ince"], "yol": {"n": "lokma", "p": ["ince"]}},
                {"s": "İç yüzeyindeki parmak gibi çıkıntılara villus denir. Villuslar yüzeyi genişletir; sindirilen besinleri hızla emip kana geçirir.", "ac": ["villus"], "vurgu": ["villus"]},
                {"s": "Akılda kalsın: Sindirim ağızda başlar, ince bağırsakta tamamlanır.", "ac": ["e-agiz"], "vurgu": ["agiz", "ince"]},
            ],
            "ozet": [0, 4, 6],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "ara": {"sonra": 3, "soru": "Pankreas hangisiydi? Dokun.", "hedef": "pankreas", "dokun": ["karaciger", "safra", "pankreas", "mide"], "gizle": ["damla2"]},
            "sor": {"soru": "Sindirimin tamamlandığı organa dokun.", "hedef": "ince", "ad": "İnce bağırsak",
                    "ipucu": "Soru başladığı yeri değil, bittiği yeri soruyor."},
        },
        {
            "baslik": "Kalın bağırsak, anüs ve bütün yol",
            "sahne": GOVDE,
            "bas": {"ac": ["e-ince", "lokma"], "sinif": {"lokma": "+kucuk +bulamac"}, "yol": {"n": "lokma", "p": ["ince"]}},
            "adimlar": [
                {"s": "Sindirilmeyen besinler kalın bağırsağa geçer ve bir süre burada depolanır.",
                 "ac": ["e-kalin"], "vurgu": ["kalin"], "yol": {"n": "lokma", "p": [{"p": "kalin", "a": 0, "b": 0.8}]}},
                {"s": "Burada geriye kalan su, bazı mineraller ve vitaminler emilir.", "ac": ["sular"], "vurgu": ["kalin", "sular"]},
                {"s": "Geriye kalan atıklar anüs yoluyla vücuttan uzaklaştırılır.",
                 "ac": ["e-anus"], "kapa": ["sular"], "vurgu": ["anus"], "yol": {"n": "lokma", "p": [{"p": "kalin", "a": 0.8, "b": 1}]}},
                {"s": "Şimdi bütün yolu bir kez daha izle: ağız, yutak, yemek borusu, mide, ince bağırsak, kalın bağırsak ve anüs.",
                 "ac": YOL, "sinif": {"lokma": "-bulamac"},
                 "yol": {"n": "lokma", "p": ["yutak", "boru", "y-mide1", "y-mide2", "ince", "kalin"]}},
                {"s": "Karaciğer ve pankreas ise sindirime yardımcı olan organlardır.", "ac": YARDIMCI, "vurgu": ["karaciger", "pankreas"]},
            ],
            "ozet": [1, 3, 4],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "sor": {"soru": "Suyun, bazı mineral ve vitaminlerin emildiği organa dokun.", "hedef": "kalin", "ad": "Kalın bağırsak",
                    "ipucu": "Mavi su damlalarını nerede gördün?"},
        },
    ],
    # Kavram kartı: animasyonun karesi (bolum, ilk `kadar` adım uygulanmış, vurgu parlar) + "Animasyonda izle" = adimlar[klip[0]:klip[1]]
    "kartlar": {
        "Sindirim": {"bolum": 0, "kadar": 6, "vurgu": ["t-sind"], "klip": [1, 6]},
        "Ağız": {"bolum": 1, "kadar": 4, "vurgu": ["agiz", "e-agiz"], "klip": [1, 4]},
        "Yutak ve Yemek Borusu": {"bolum": 1, "kadar": 7, "vurgu": ["yutak", "boru"], "klip": [4, 7]},
        "Mide": {"bolum": 2, "kadar": 6, "vurgu": ["mide"], "klip": [2, 8]},
        "İnce Bağırsak": {"bolum": 3, "kadar": 6, "vurgu": ["ince", "villus"], "klip": [4, 6]},
        "Kalın Bağırsak ve Anüs": {"bolum": 4, "kadar": 3, "vurgu": ["kalin", "anus"], "klip": [0, 3]},
        "Karaciğer ve Pankreas": {"bolum": 3, "kadar": 4, "vurgu": ["karaciger", "pankreas"], "klip": [0, 4]},
    },
}
