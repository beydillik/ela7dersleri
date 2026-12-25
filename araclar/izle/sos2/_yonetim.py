"""Sosyal 2. dönem (sos2) 4. alan ortak çizimleri (26 Aralık 2026). Yüzsüz simge figür; bayrak, arma, fors, mühür ve gerçek kişi yok; binalar temsilî.
Her çizim merkezi (0,0) = taban ortası olan bir parça döndürür; koy(ic, x, y, k) ile yerleştirilir. Kart çizimleri de buradan yapılır."""
import os, runpy
_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sos1", "_harita.py"))
kisi, kutu, bant, lbl = _H["kisi"], _H["kutu"], _H["bant"], _H["lbl"]
YAS, YUR, YAR, SARI, KOYU = "#5aa9ff", "#ff9f5a", "#57d68d", "#ffd166", "#1b2340"

def koy(ic, x, y, k=1): return f"<g transform='translate({x} {y}) scale({k})'>{ic}</g>"
def g(id_, ic, gizli=True, tik=False, alan=None):
    """Kimlikli grup; alan=(x, y, w, h): görünmez geniş dokunma yüzeyi."""
    a = f"<rect x='{alan[0]}' y='{alan[1]}' width='{alan[2]}' height='{alan[3]}' fill='#fff' fill-opacity='0'/>" if alan else ""
    return f"<g id='{id_}'{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}>{a}{ic}</g>"
def nesne(id_, x, y, ic, gizli=True): return f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''} transform='translate({x} {y})'>{ic}</g>"
def sahne(ad, ic, yer=232, gok="#34588f", cim="#3f7a55"):
    return (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'><rect width='400' height='300' fill='{gok}'/>"
            f"<rect y='{yer}' width='400' height='{300 - yer}' fill='{cim}'/>{ic}</svg>")
def cati(w, y, h, renk, tas=5): return f"<path d='M{-w / 2 - tas},{y} L0,{y - h} L{w / 2 + tas},{y} Z' fill='{renk}' stroke='{KOYU}'/>"

def sandik():   # oy sandığı (≈ 60 × 56)
    return (f"<rect x='-30' y='-46' width='60' height='46' rx='4' fill='#e8eefc' stroke='{KOYU}' stroke-width='1.5'/><rect x='-34' y='-54' width='68' height='10' rx='3' fill='#7d9bff' stroke='{KOYU}' stroke-width='1.5'/>"
            f"<rect x='-13' y='-51' width='26' height='3.4' rx='1.5' fill='{KOYU}'/><path d='M-18,-10 L-4,-14 L-2,-6 L-16,-2 Z M2,-12 L16,-9 L14,-2 L0,-5 Z M-10,-20 L4,-21 L4,-14 L-10,-13 Z' fill='#fff' stroke='#8fa3d8'/>")
def zarf(): return "<rect x='-11' y='-7' width='22' height='14' rx='1.5' fill='#fff' stroke='#5c6aa0'/><path d='M-11,-6 L0,2 L11,-6' fill='none' stroke='#5c6aa0' stroke-width='1.2'/>"
def kagit(renk="#fff"): return f"<path d='M-10,-13 H5 L10,-8 V13 H-10 Z' fill='{renk}' stroke='#5c6aa0'/><path d='M-6,-6 H3 M-6,-1 H6 M-6,4 H6 M-6,9 H2' stroke='#7d8bb8' stroke-width='1.5'/>"
def takvim():
    return (f"<rect x='-22' y='-40' width='44' height='40' rx='4' fill='#fff' stroke='{KOYU}'/><path d='M-22,-36 q0,-4 4,-4 H18 q4,0 4,4 V-29 H-22 Z' fill='#e0565b'/><path d='M-11,-44 V-36 M11,-44 V-36' stroke='{KOYU}' stroke-width='2.5' stroke-linecap='round'/>"
            + "".join(f"<rect x='{-17 + 9 * i}' y='{-25 + 8 * j}' width='6' height='5' rx='1' fill='{'#ffd166' if (i, j) == (2, 1) else '#c9d3f2'}'/>" for i in range(4) for j in range(3)))
def meclis(renk="#e9dcb5", cat="#c0563a"):   # yatay, sütunlu temsilî bina (≈ 110 × 62)
    return (f"<rect x='-55' y='-40' width='110' height='40' fill='{renk}' stroke='{KOYU}'/><rect x='-59' y='-47' width='118' height='8' fill='{cat}' stroke='{KOYU}'/>"
            + "".join(f"<rect x='{x - 3}' y='-39' width='6' height='39' fill='#fff' stroke='{KOYU}' stroke-width='.7'/>" for x in range(-44, 50, 14))
            + f"<rect x='-22' y='-60' width='44' height='13' fill='{renk}' stroke='{KOYU}'/><rect x='-60' y='-3' width='120' height='5' fill='#9aa4b8'/>")
def konak(renk="#f4ecd4", cat="#8a6bb8"):   # yürütme binası (≈ 84 × 66)
    return (f"<rect x='-42' y='-42' width='84' height='42' fill='{renk}' stroke='{KOYU}'/>" + cati(84, -42, 20, cat)
            + "".join(f"<rect x='{x - 4}' y='-34' width='8' height='11' rx='1' fill='#7fb3e0' stroke='{KOYU}' stroke-width='.7'/>" for x in (-30, -15, 15, 30)) + f"<path d='M-7,0 V-20 Q0,-28 7,-20 V0 Z' fill='#6b4a2b'/><rect x='-46' y='-3' width='92' height='4' fill='#9aa4b8'/>")
def terazi(renk="#e0a800", k=1):   # merkez (0,0)
    return koy(f"<path d='M0,-18 V16 M-10,17 H10 M-20,-13 H20' stroke='{renk}' stroke-width='3' stroke-linecap='round' fill='none'/><circle cy='-18' r='3' fill='{renk}'/><path d='M-20,-13 L-27,4 H-13 Z M20,-13 L13,4 H27 Z' fill='none' stroke='{renk}' stroke-width='1.5'/><path d='M-28,4 a8,6 0 0 0 16,0 Z M12,4 a8,6 0 0 0 16,0 Z' fill='{renk}'/>", 0, 0, k)
def adliye(renk="#dfe6f5"):   # mahkeme (≈ 96 × 84)
    return (f"<rect x='-46' y='-8' width='92' height='8' fill='#9aa4b8' stroke='{KOYU}'/><rect x='-42' y='-46' width='84' height='38' fill='#aab6d6'/>"
            + "".join(f"<rect x='{x - 4}' y='-46' width='8' height='38' fill='{renk}' stroke='{KOYU}' stroke-width='.8'/>" for x in (-34, -12, 12, 34)) + cati(88, -46, 32, renk) + koy(terazi("#b8860b"), 0, -56, .42))
def ev(renk="#f4ecd4", cat="#c0563a"): return f"<rect x='-20' y='-28' width='40' height='28' fill='{renk}' stroke='{KOYU}'/>" + cati(40, -28, 18, cat) + f"<rect x='-5' y='-16' width='10' height='16' fill='#6b4a2b'/><rect x='8' y='-22' width='8' height='8' fill='#7fb3e0' stroke='{KOYU}' stroke-width='.6'/>"
def okul():
    return (f"<rect x='-42' y='-36' width='84' height='36' fill='#ffe3b0' stroke='{KOYU}'/><rect x='-14' y='-50' width='28' height='50' fill='#ffd08a' stroke='{KOYU}'/>" + cati(28, -50, 14, "#c0563a", 4)
            + "".join(f"<rect x='{x - 5}' y='-27' width='10' height='11' fill='#7fb3e0' stroke='{KOYU}' stroke-width='.7'/>" for x in (-31, 31)) + f"<rect x='-6' y='-15' width='12' height='15' fill='#6b4a2b'/><circle cy='-38' r='5' fill='#fff' stroke='{KOYU}' stroke-width='.8'/><path d='M0,-41 V-38 H2.5' stroke='{KOYU}' fill='none'/>")
def konut(): return f"<rect x='-20' y='-70' width='40' height='70' fill='#cfd9f3' stroke='{KOYU}'/>" + "".join(f"<rect x='{x - 5}' y='{y}' width='10' height='9' fill='#ffd98a' stroke='{KOYU}' stroke-width='.6'/>" for x in (-9, 9) for y in (-64, -49, -34)) + "<rect x='-5' y='-15' width='10' height='15' fill='#6b4a2b'/>"
def cami():
    return (f"<rect x='-30' y='-26' width='60' height='26' fill='#f1ead8' stroke='{KOYU}'/><path d='M-24,-26 Q-24,-54 0,-56 Q24,-54 24,-26 Z' fill='#7fb3c2' stroke='{KOYU}'/><path d='M0,-56 V-62' stroke='#ffd166' stroke-width='2.5'/><path d='M-7,0 V-13 Q0,-22 7,-13 V0 Z' fill='#6b4a2b'/>"
            f"<rect x='34' y='-66' width='8' height='66' fill='#f1ead8' stroke='{KOYU}'/><rect x='31' y='-48' width='14' height='4' fill='#d8c99c' stroke='{KOYU}' stroke-width='.7'/><path d='M33,-66 L38,-82 L43,-66 Z' fill='#7fb3c2' stroke='{KOYU}'/>")
def kilise():
    return (f"<rect x='-10' y='-30' width='46' height='30' fill='#f6e4d4' stroke='{KOYU}'/><path d='M-10,-30 L-4,-44 H36 L36,-30 Z' fill='#b5654a' stroke='{KOYU}'/><rect x='-32' y='-54' width='22' height='54' fill='#f6e4d4' stroke='{KOYU}'/><path d='M-35,-54 L-21,-72 L-7,-54 Z' fill='#b5654a' stroke='{KOYU}'/>"
            f"<path d='M-21,-84 V-72 M-25,-80 H-17' stroke='#ffd166' stroke-width='2.5'/><circle cx='-21' cy='-42' r='4.5' fill='#7fb3e0' stroke='{KOYU}' stroke-width='.8'/><path d='M-26,0 V-14 Q-21,-21 -16,-14 V0 Z' fill='#6b4a2b'/><rect x='4' y='-22' width='7' height='12' rx='3' fill='#7fb3e0'/><rect x='20' y='-22' width='7' height='12' rx='3' fill='#7fb3e0'/>")
def sinagog():
    return (f"<rect x='-32' y='-40' width='64' height='40' fill='#e6ddf5' stroke='{KOYU}'/><path d='M-32,-40 Q0,-70 32,-40 Z' fill='#8f7cc0' stroke='{KOYU}'/><path d='M0,-37 L7,-25 H-7 Z M0,-21 L7,-33 H-7 Z' fill='none' stroke='#6a55a0' stroke-width='1.6'/><path d='M-7,0 V-11 Q0,-18 7,-11 V0 Z' fill='#6b4a2b'/>"
            + "".join(f"<path d='M{x - 5},-8 V-22 Q{x},-29 {x + 5},-22 V-8 Z' fill='#7fb3e0' stroke='{KOYU}' stroke-width='.7'/>" for x in (-21, 21)))
def araba(renk, ek=""):   # sağa bakan araç, taban ortası (0,0) tekerlek altı
    return (f"<path d='M-34,-8 V-18 Q-34,-21 -30,-21 L-22,-22 L-14,-34 H10 L20,-22 L31,-19 Q34,-18 34,-14 V-8 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.3'/><path d='M-17,-22 L-11,-31 H-2 V-22 Z M2,-22 V-31 H8 L15,-22 Z' fill='#cfe6ff' stroke='{KOYU}' stroke-width='.8'/>{ek}"
            f"<circle cx='-19' cy='-7' r='7' fill='#2d2d3a'/><circle cx='-19' cy='-7' r='3' fill='#c9d3f2'/><circle cx='19' cy='-7' r='7' fill='#2d2d3a'/><circle cx='19' cy='-7' r='3' fill='#c9d3f2'/>")
def polisaraba(): return araba("#f4f6fb", f"<path d='M-34,-15 H34' stroke='#3f6fe0' stroke-width='4'/><rect x='-8' y='-39' width='7' height='5' fill='#e0565b'/><rect x='-1' y='-39' width='7' height='5' fill='#3f6fe0'/>")
def saglikaraba():
    return (f"<path d='M-34,-8 V-36 Q-34,-40 -30,-40 H12 V-30 H20 L32,-19 V-8 Z' fill='#fff' stroke='{KOYU}' stroke-width='1.3'/><path d='M15,-27 H19 L27,-19 H15 Z' fill='#cfe6ff' stroke='{KOYU}' stroke-width='.8'/><path d='M-34,-13 H32' stroke='#e0565b' stroke-width='3'/><circle cx='-11' cy='-27' r='9' fill='#2f9e6e'/><path d='M-11,-33 V-21 M-17,-27 H-5' stroke='#fff' stroke-width='4'/>"
            "<circle cx='-20' cy='-7' r='7' fill='#2d2d3a'/><circle cx='-20' cy='-7' r='3' fill='#c9d3f2'/><circle cx='20' cy='-7' r='7' fill='#2d2d3a'/><circle cx='20' cy='-7' r='3' fill='#c9d3f2'/>")
def kitap(renk="#e0565b"): return f"<path d='M-15,-20 H11 Q15,-20 15,-16 V0 H-11 Q-15,0 -15,-4 Z' fill='{renk}' stroke='{KOYU}'/><path d='M-15,-4 Q-15,-8 -11,-8 H15 V0 H-11 Q-15,0 -15,-4 Z' fill='#fff' stroke='{KOYU}' stroke-width='.8'/>"
def balon(renk, ic="", ters=False): return f"<path d='M-20,-34 H20 Q26,-34 26,-28 V-14 Q26,-8 20,-8 H{'14 L8,0 L4,-8' if ters else '-4 L-8,0 L-14,-8'} H-20 Q-26,-8 -26,-14 V-28 Q-26,-34 -20,-34 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.2'/>{ic}"
def T(x, y, s, boy=12, renk="#fff", anc="middle"): return f"<text x='{x}' y='{y}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700'>{s}</text>"
def ok(x1, y1, x2, y2, renk=SARI, kal=4):
    import math
    a = math.atan2(y2 - y1, x2 - x1); u = [(x2 - 11 * math.cos(a + s), y2 - 11 * math.sin(a + s)) for s in (-.5, .5)]
    return f"<path d='M{x1},{y1} L{x2 - 6 * math.cos(a):.1f},{y2 - 6 * math.sin(a):.1f}' stroke='{renk}' stroke-width='{kal}' stroke-linecap='round'/><path d='M{x2},{y2} L{u[0][0]:.1f},{u[0][1]:.1f} L{u[1][0]:.1f},{u[1][1]:.1f} Z' fill='{renk}'/>"
def tikli(x, y, r=9, renk="#2f9e6e"): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{renk}' stroke='#fff' stroke-width='1.5'/><path d='M{x - r * .45:.1f},{y} l{r * .35:.1f},{r * .4:.1f} l{r * .6:.1f},{-r * .75:.1f}' stroke='#fff' stroke-width='2.2' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
RENKLER = ("#4f7cff", "#c86bd6", "#2f9e6e", "#e08a3a", "#c0563a", "#8a5a44")
def halk(x, y, n=5, k=.9, ara=22): return "".join(kisi(round(x + (i - (n - 1) / 2) * ara, 1), y - (i % 2) * 5, RENKLER[i % 6], k) for i in range(n))
def cocuk(renk="#4f7cff"): return f"<rect x='-15' y='-22' width='10' height='17' rx='3' fill='#e0565b' stroke='{KOYU}' stroke-width='.8'/>" + kisi(0, 0, renk, .85) + koy(kitap("#ffd166"), 9, -4, .42)
def yasli(): return kisi(0, 0, "#8a6bb8", 1) + "<path d='M-7,-33 Q0,-42 7,-33 L7,-30 Q0,-35 -7,-30 Z' fill='#eef1f8'/><path d='M15,1 V-17 Q15,-22 10,-21' stroke='#a9743f' stroke-width='2.5' fill='none' stroke-linecap='round'/>"
def isarayan(): return kisi(0, 0, "#5c8a5a", 1) + f"<path d='M-15,-20 L0,-17 L15,-20 V-5 L0,-2 L-15,-5 Z' fill='#f4f6fb' stroke='{KOYU}' stroke-width='.8'/><path d='M-11,-14 L-3,-12 M-11,-10 L-3,-8 M3,-12 L11,-14 M3,-8 L11,-10 M0,-17 V-2' stroke='#7d8bb8' stroke-width='1.2'/><circle cx='9' cy='-12' r='5.5' fill='#cfe6ff' fill-opacity='.7' stroke='#1b2340' stroke-width='1.6'/><path d='M13,-8 L18,-3' stroke='#1b2340' stroke-width='2.6' stroke-linecap='round'/>"
def hakim(): return kisi(0, 0, "#2d2d3a", 1) + "<path d='M-5,-24 L0,-13 L5,-24' fill='#e0565b'/>"
def cekic(): return "<g transform='rotate(-28)'><rect x='-13' y='-8' width='26' height='15' rx='3' fill='#a9743f' stroke='#1b2340'/><rect x='-2.5' y='7' width='5' height='26' rx='2' fill='#8a5a2e' stroke='#1b2340' stroke-width='.8'/></g>"
def kartsvg(*ic): return "<svg viewBox='0 0 120 120' xmlns='http://www.w3.org/2000/svg' role='img'><rect width='120' height='120' rx='22' fill='#1b2340'/>" + "".join(ic) + "</svg>"
# ---------- demokrasi tarihi parçaları (u4k5–u4k8; 26 Aralık 2026) ----------
def tapinak(renk="#f1ead8"):   # Antik çağ yapısı (≈ 120 × 92)
    return (f"<rect x='-62' y='-6' width='124' height='6' fill='#c9bf9f' stroke='{KOYU}' stroke-width='.8'/><rect x='-57' y='-12' width='114' height='6' fill='#d8cfae' stroke='{KOYU}' stroke-width='.8'/><rect x='-50' y='-56' width='100' height='44' fill='#a89a78'/>"
            + "".join(f"<rect x='{x - 4}' y='-56' width='8' height='44' fill='{renk}' stroke='{KOYU}' stroke-width='.8'/>" for x in (-46, -28, -9, 9, 28, 46)) + f"<rect x='-55' y='-63' width='110' height='8' fill='{renk}' stroke='{KOYU}'/>" + cati(106, -63, 24, renk, 4))
def levha(): return f"<path d='M-17,24 V-14 Q-17,-26 0,-26 Q17,-26 17,-14 V24 Z' fill='#c98f4a' stroke='{KOYU}' stroke-width='1.3'/><path d='M-10,-12 H10 M-10,-4 H10 M-10,4 H10 M-10,12 H4' stroke='#6b4a2b' stroke-width='2.2' stroke-linecap='round'/>"
def tac(): return f"<path d='M-9,0 L-11,-12 L-4,-6 L0,-15 L4,-6 L11,-12 L9,0 Z' fill='{SARI}' stroke='{KOYU}' stroke-width='1'/>"
def kral(): return "<path d='M-14,0 Q-16,-26 0,-27 Q16,-26 14,0 Z' fill='#a3343c' stroke='#1b2340'/>" + kisi(0, 0, "#6a3d9a", 1) + koy(tac(), 0, -36, .8)
def kadin(renk="#c86bd6"): return "<path d='M-9,-24 Q-11,-42 0,-41 Q11,-42 9,-24 Z' fill='#5a3a26' stroke='#1b2340' stroke-width='.8'/>" + kisi(0, 0, renk, 1) + "<path d='M-7,-32 Q-5,-40 0,-39 Q5,-40 7,-32 Q0,-37 -7,-32 Z' fill='#5a3a26'/>"
def dunya_kure(r=30): return f"<circle r='{r}' fill='#4f9be0' stroke='#fff' stroke-width='2'/>" + koy("<path d='M-20,-14 q8,-10 18,-6 q4,6 -4,10 q2,10 -6,12 q-10,-4 -8,-16 Z M6,-4 q10,-6 16,2 q0,12 -10,18 q-8,-8 -6,-20 Z M-8,16 q8,-2 10,6 q-6,4 -10,-6 Z' fill='#6cc070'/>", 0, 0, r / 30)
def kalkan(renk="#2f9e6e"): return f"<path d='M0,-20 L18,-13 V3 Q16,17 0,24 Q-16,17 -18,3 V-13 Z' fill='{renk}' stroke='#fff' stroke-width='2.5'/><path d='M-8,2 l6,7 l11,-14' stroke='#fff' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
def ferman(): return f"<rect x='-11' y='-30' width='22' height='30' fill='#f3dfb0' stroke='{KOYU}'/><rect x='-14' y='-34' width='28' height='6' rx='3' fill='#c98f4a' stroke='{KOYU}' stroke-width='.8'/><rect x='-14' y='-3' width='28' height='6' rx='3' fill='#c98f4a' stroke='{KOYU}' stroke-width='.8'/><path d='M-6,-22 H6 M-6,-16 H6 M-6,-10 H2' stroke='#8a5a2e' stroke-width='1.8'/>"
def yaprak(gun, ay, yil=""):   # takvim yaprağı (≈ 60 × 62)
    return (f"<rect x='-30' y='-58' width='60' height='58' rx='5' fill='#fff' stroke='{KOYU}' stroke-width='1.3'/><path d='M-30,-53 q0,-5 5,-5 H25 q5,0 5,5 V-46 H-30 Z' fill='#e0565b'/><path d='M-15,-62 V-53 M15,-62 V-53' stroke='{KOYU}' stroke-width='3' stroke-linecap='round'/>"
            + ((T(0, -27, gun, 20, KOYU) + T(0, -16, ay, 11, KOYU) + T(0, -5, yil, 10, "#5c677d")) if yil else (T(0, -23, gun, 23, KOYU) + T(0, -9, ay, 11, KOYU))))
def tabela(id_, x, y, s, w=130): return f"<g id='{id_}'><rect x='{x - w / 2}' y='{y - 15}' width='{w}' height='21' rx='7' fill='{KOYU}' fill-opacity='.88' stroke='{SARI}'/>{T(x, y, s, 12.5, SARI)}</g>"
def buyutec(): return "<circle r='15' fill='#cfe6ff' fill-opacity='.45' stroke='#ffd166' stroke-width='4.5'/><path d='M11,11 L23,23' stroke='#ffd166' stroke-width='7' stroke-linecap='round'/>"
