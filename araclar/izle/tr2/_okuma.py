"""Türkçe 2. dönem 5. tema (Okuma Kültürü) ortak çizimleri (27 Aralık 2026): kelime kutucukları, okuma araçları, konuşan kitap. Temel parçalar _sanat.py'den."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sanat.py")).items() if not k.startswith("__")})

MAVI, MOR, YESIL, TURUNCU, KIRMIZI = "#3b6fc4", "#7a5ce0", "#2f7a5a", "#b8661a", "#b8434e"
def kel(id_, x, y, s, w, renk=MAVI, gizli=True, boy=17):   # dokunulabilir kelime kutucuğu, merkez (x, y)
    return g(id_, f"<rect x='{x - w / 2}' y='{y - 17}' width='{w}' height='34' rx='10' fill='{renk}' stroke='#fff' stroke-width='2'/>" + T(x, y + 6, s, boy), tik=True, gizli=gizli)
def satir(y, *k, ara=12, gizli=True, boy=17):   # (kimlik, söz, genişlik, renk) → ortalanmış cümle satırı
    x = 200 - (sum(a[2] for a in k) + ara * (len(k) - 1)) / 2; o = ""
    for id_, s, w, renk in k:
        o += kel(id_, x + w / 2, y, s, w, renk, gizli, boy); x += w + ara
    return o
def serit(id_, y, s, boy=17, renk="#1b2340", zemin="#fff", w=360): return g(id_, f"<rect x='{200 - w / 2}' y='{y - 19}' width='{w}' height='38' rx='10' fill='{zemin}' stroke='{SARI}' stroke-width='2'/>" + T(200, y + 6, s, boy, renk))
def bisiklet(): return "<circle cx='-20' cy='-13' r='13' fill='none' stroke='#fff' stroke-width='3.5'/><circle cx='22' cy='-13' r='13' fill='none' stroke='#fff' stroke-width='3.5'/><path d='M-20,-13 L-6,-32 H14 L2,-13 H-20 M-6,-32 L2,-13 M22,-13 L13,-38 h8 M-12,-36 h12' stroke='#ffd166' stroke-width='3.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
def saat(sa=8, dk=0, r=30):
    import math
    u = lambda a, k: f"L{math.sin(math.radians(a)) * r * k:.1f},{-math.cos(math.radians(a)) * r * k:.1f}"
    return f"<circle r='{r}' fill='#fff' stroke='{KOYU}' stroke-width='3'/>" + "".join(f"<circle cx='{math.sin(math.radians(a)) * r * .8:.1f}' cy='{-math.cos(math.radians(a)) * r * .8:.1f}' r='1.8' fill='{KOYU}'/>" for a in range(0, 360, 30)) + f"<path d='M0,0 {u(sa * 30 + dk / 2, .5)}' stroke='#c0392b' stroke-width='4.5' stroke-linecap='round'/><path d='M0,0 {u(dk * 6, .7)}' stroke='{KOYU}' stroke-width='3.5' stroke-linecap='round'/>"
def yigin(n): return "".join(koy(f"<rect x='-24' y='-12' width='48' height='12' rx='2.5' fill='{c}' stroke='{KOYU}'/><path d='M-20,-4 H20' stroke='#fff' stroke-width='1.6'/>", (i % 2) * 5 - 2, -13 * i) for i, c in zip(range(n), ("#e0565b", "#4f7cff", "#2f9e6e", "#ffb03a", "#7a5ce0", "#e0565b", "#29a3a3")))
def yuz(y=0, renk=KOYU): return f"<circle cx='-9' cy='{y}' r='3' fill='{renk}'/><circle cx='9' cy='{y}' r='3' fill='{renk}'/><path d='M-8,{y + 9} Q0,{y + 16} 8,{y + 9}' stroke='{renk}' stroke-width='2.6' fill='none' stroke-linecap='round'/>"
def kitapkisi(renk="#c0563a"): return (f"<path d='M-26,-34 L-40,-22 M26,-34 L40,-46 M-11,-4 V8 M11,-4 V8' stroke='{KOYU}' stroke-width='4.5' stroke-linecap='round'/><rect x='-27' y='-70' width='54' height='68' rx='4' fill='{renk}' stroke='{KOYU}' stroke-width='1.6'/><path d='M27,-66 h6 v62 h-6' fill='#fff7e0' stroke='{KOYU}' stroke-width='1.2'/><path d='M-20,-70 V-2' stroke='#7c2f1c' stroke-width='2.5'/>" + koy(yuz(), 3, -42))
def ekitap(yuzlu=True): return (f"<rect x='-27' y='-72' width='54' height='72' rx='7' fill='#2d3550' stroke='#9fb0d8' stroke-width='2'/><rect x='-21' y='-65' width='42' height='54' rx='2' fill='#cfe9ff'/><circle cy='-5' r='2.6' fill='#9fb0d8'/>" + (koy(yuz(), 0, -44) if yuzlu else "<path d='M-15,-56 H15 M-15,-47 H15 M-15,-38 H9 M-15,-29 H15 M-15,-20 H5' stroke='#5c6aa0' stroke-width='3'/>"))
def rulo(): return f"<rect x='-34' y='-52' width='68' height='46' fill='#f3dfb0' stroke='{KOYU}' stroke-width='1.3'/><path d='M-24,-42 H24 M-24,-33 H24 M-24,-24 H24 M-24,-15 H12' stroke='#a9743f' stroke-width='3'/><rect x='-44' y='-58' width='13' height='58' rx='6' fill='#d9b978' stroke='{KOYU}' stroke-width='1.3'/><rect x='31' y='-58' width='13' height='58' rx='6' fill='#d9b978' stroke='{KOYU}' stroke-width='1.3'/>"
def acikkitap(): return f"<path d='M0,-8 Q-20,-22 -44,-12 V-52 Q-20,-62 0,-46 Q20,-62 44,-52 V-12 Q20,-22 0,-8 Z' fill='#fff7e0' stroke='{KOYU}' stroke-width='1.8'/><path d='M0,-46 V-8' stroke='{KOYU}' stroke-width='1.5'/><path d='M-36,-44 Q-20,-50 -8,-42 M-36,-34 Q-20,-40 -8,-32 M-36,-24 Q-20,-30 -8,-22 M36,-44 Q20,-50 8,-42 M36,-34 Q20,-40 8,-32 M36,-24 Q20,-30 8,-22' stroke='#8a93ad' stroke-width='2.4' fill='none'/>"
def lamba(isik=False): return (f"<path d='M-12,-46 L-46,0 H26 L10,-42 Z' fill='#ffe58a' fill-opacity='.35'/>" if isik else "") + f"<path d='M0,-2 L18,-34 L2,-58' stroke='#c9d3f2' stroke-width='4.5' fill='none' stroke-linejoin='round'/><ellipse cy='-2' rx='17' ry='5' fill='#7a5ce0' stroke='{KOYU}'/><path d='M4,-68 L-20,-52 L-4,-36 L12,-56 Z' fill='#ffb03a' stroke='{KOYU}' stroke-width='1.5'/>"
def agac(): return f"<rect x='-4' y='-16' width='8' height='16' fill='#8a5a2e'/><path d='M0,-58 L18,-30 H9 L22,-12 H-22 L-9,-30 H-18 Z' fill='#2f9e6e' stroke='{KOYU}' stroke-width='1.2'/>"
def pil(dolu=.2): return f"<rect x='-18' y='-10' width='34' height='20' rx='4' fill='#fff' stroke='{KOYU}' stroke-width='2'/><rect x='16' y='-4' width='4' height='8' fill='{KOYU}'/><rect x='-15' y='-7' width='{28 * dolu:.0f}' height='14' rx='2' fill='#e0565b'/>"
def koku(): return "<path d='M-12,0 q-7,-9 0,-18 q7,-9 0,-18 M4,0 q-7,-9 0,-18 q7,-9 0,-18 M20,0 q-7,-9 0,-18 q7,-9 0,-18' stroke='#ffd166' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
