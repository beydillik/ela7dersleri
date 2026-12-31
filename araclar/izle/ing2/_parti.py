"""İngilizce MEB 2. dönem (ing2) ortak çizimleri (31 Aralık 2026): parti eşyaları, liste, diploma. Temel parçalar own2/_yolculuk.py zincirinden.
Çizimlerin tabanı (0,0)'dır; kartta `koy(çizim, x, y, k)` ile yerleştirilir."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "own2", "_yolculuk.py")).items() if not k.startswith("__")})
def ucanbalon(renk="#e0565b"): return f"<path d='M0,-24 q5,12 0,24' stroke='#c9d3f2' stroke-width='2' fill='none'/><ellipse cy='-42' rx='14' ry='17' fill='{renk}' {ST}/><path d='M-4,-22 L0,-27 L4,-22 Z' fill='{renk}'/><path d='M-6,-49 q2,-5 6,-5' stroke='#fff' stroke-opacity='.7' stroke-width='3' fill='none' stroke-linecap='round'/>"
def balonlar(k=1): return koy(koy(ucanbalon("#4f9dff"), -16, 0) + koy(ucanbalon("#ffd166"), 16, -2) + koy(ucanbalon("#e0565b"), 0, 4), 0, 0, k)
def hediye(renk="#7a5ce0", serit="#ffd166"): return f"<rect x='-22' y='-30' width='44' height='30' fill='{renk}' {ST}/><rect x='-26' y='-38' width='52' height='10' rx='2' fill='{renk}' {ST}/><path d='M0,-38 V0' stroke='{serit}' stroke-width='7'/><path d='M0,-38 Q-20,-56 -15,-41 Z M0,-38 Q20,-56 15,-41 Z' fill='{serit}' {ST}/>"
def pasta(mum=3): return f"<rect x='-30' y='-24' width='60' height='24' rx='4' fill='#ffb3c7' {ST}/><path d='M-30,-20 q7,12 15,0 q7,12 15,0 q7,12 15,0 q7,12 15,0 V-24 H-30 Z' fill='#fff'/>" + "".join(f"<path d='M{x},-24 V-38' stroke='#4f9dff' stroke-width='4'/><path d='M{x},-40 q-4,-4 0,-10 q4,6 0,10 Z' fill='#ffb03a'/>" for x in [(-(mum - 1) / 2 + i) * 14 for i in range(mum)])
def mum(renk="#4f9dff"): return f"<rect x='-4' y='-30' width='8' height='30' rx='2' fill='{renk}' {ST}/><path d='M-4,-8 L4,-14 M-4,-18 L4,-24' stroke='#fff' stroke-width='2'/><path d='M0,-31 q-6,-6 0,-15 q6,9 0,15 Z' fill='#ffb03a'/>"
def partisapka(renk="#e0565b"): return f"<path d='M-18,0 L0,-42 L18,0 Q0,7 -18,0 Z' fill='{renk}' {ST}/><circle cy='-43' r='5' fill='#ffd166' {ST}/><circle cx='-5' cy='-9' r='3' fill='#fff'/><circle cx='6' cy='-14' r='3' fill='#ffd166'/><circle cx='-1' cy='-24' r='2.6' fill='#fff'/>"
def davetiye(s="PARTY"): return f"<rect x='-34' y='-44' width='68' height='44' rx='4' fill='#fff' {ST}/><rect x='-29' y='-39' width='58' height='34' rx='3' fill='none' stroke='#e0565b' stroke-width='2' stroke-dasharray='4 3'/>" + T(0, -20, s, 14, KIRMIZI) + "<path d='M-16,-12 H16' stroke='#9aa4b8' stroke-width='3' stroke-linecap='round'/>"
def liste(n=4, tik=0, vurgu=None):   # tik: kaçı işaretli, vurgu: sarı zeminli satır (0'dan)
    b = f"<rect x='-28' y='-70' width='56' height='70' rx='5' fill='#fff' {ST}/><rect x='-10' y='-75' width='20' height='9' rx='3' fill='#9aa4b8' {ST}/>"
    for i in range(n):
        y = -56 + i * 14
        if i == vurgu: b += f"<rect x='-25' y='{y - 6}' width='50' height='13' rx='3' fill='#ffd166'/>"
        b += f"<rect x='-21' y='{y - 4}' width='9' height='9' rx='2' fill='#fff' stroke='{KOYU}' stroke-width='1.5'/><path d='M-6,{y} H19' stroke='#5c6a8c' stroke-width='3.4' stroke-linecap='round'/>"
        if i < tik: b += f"<path d='M-20,{y} l3,4 l7,-9' stroke='#2f9e6e' stroke-width='3' fill='none' stroke-linecap='round'/>"
    return b
def sandvic(): return f"<path d='M-26,0 L0,-26 L26,0 Z' fill='#f0d3a8' {ST}/><path d='M-26,0 H26 V5 H-26 Z' fill='#5fb36a' {ST}/><rect x='-26' y='5' width='52' height='6' rx='2' fill='#e0a552' {ST}/>"
def kurabiye(r=11): return f"<circle r='{r}' fill='#d9a05a' {ST}/><circle cx='-4' cy='-3' r='2' fill='#6b4a2b'/><circle cx='4' cy='-1' r='2' fill='#6b4a2b'/><circle cx='-1' cy='5' r='2' fill='#6b4a2b'/>"
def diploma(): return f"<rect x='-32' y='-34' width='64' height='26' rx='3' fill='#fdf3d8' {ST}/><path d='M-22,-26 H22 M-16,-18 H16' stroke='#9aa4b8' stroke-width='3' stroke-linecap='round'/><circle cx='20' cy='-8' r='7' fill='#e0565b' {ST}/><path d='M16,-3 l-3,11 l6,-4 l5,5 l0,-11 Z' fill='#e0565b'/>"
def basamak(): return f"<path d='M-46,0 V-14 H-22 V-28 H2 V-42 H26 V-56 H48 V0 Z' fill='#5c6aa0' stroke='#c9d3f2' stroke-width='2'/>"
def baloncuk(ic, x, y, w=62, h=44): return f"<ellipse cx='{x}' cy='{y}' rx='{w / 2}' ry='{h / 2}' fill='#eef3ff' stroke='#b9a6f5' stroke-width='2.5'/>{ic}"
def soru(x, y, boy=30): return T(x, y, "?", boy, SARI)
def gosterge(oran, renk): return f"<rect x='-42' y='-9' width='84' height='16' rx='8' fill='#2a3560' stroke='#c9d3f2' stroke-width='2'/><rect x='-40' y='-7' width='{80 * oran:.0f}' height='12' rx='6' fill='{renk}'/>"   # ne kadar emin (0–1)
