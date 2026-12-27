"""Türkçe 2. dönem 6. tema (Hak ve Sorumluluklar) ortak çizimleri (27 Aralık 2026): taht odası simgeleri, at ve midilli, hafif araba, koru kapısı. Temel parçalar _okuma.py'den; yüzsüz simge figür."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_okuma.py")).items() if not k.startswith("__")})

GUMUS = "#cfd8ea"
def taht():   # üç ayaklı gümüş taht (≈ 72 × 112)
    return (f"<path d='M-26,-30 L-32,0 M26,-30 L32,0 M0,-28 V4' stroke='{KOYU}' stroke-width='11' stroke-linecap='round'/><path d='M-26,-30 L-32,0 M26,-30 L32,0 M0,-28 V4' stroke='{GUMUS}' stroke-width='7.5' stroke-linecap='round'/>"
            f"<path d='M-28,-38 V-96 Q0,-126 28,-96 V-38 Z' fill='{GUMUS}' stroke='{KOYU}' stroke-width='1.6'/><path d='M-20,-42 V-90 Q0,-112 20,-90 V-42 Z' fill='#7a2f3a'/><rect x='-36' y='-44' width='72' height='14' rx='5' fill='#e8eefc' stroke='{KOYU}' stroke-width='1.6'/>")
def bicak():   # merkez (0,0), ≈ 58 × 14
    return f"<path d='M-8,-6 H22 Q34,-4 36,6 H-8 Z' fill='#e8eefc' stroke='{KOYU}' stroke-width='1.4'/><rect x='-28' y='-7' width='20' height='13' rx='5' fill='#8a5a2e' stroke='{KOYU}' stroke-width='1.4'/><circle cx='-18' cy='0' r='2' fill='#ffd166'/>"
def seker():   # kâsede şeker (≈ 56 × 44)
    return "".join(f"<rect x='{x}' y='{y}' width='13' height='13' rx='3' fill='{c}' stroke='{KOYU}'/>" for x, y, c in ((-20, -32, "#fff"), (-6, -34, "#ffd9e6"), (8, -32, "#fff"), (-13, -44, "#ffd9e6"), (1, -45, "#fff"))) + f"<path d='M-28,-22 H28 Q24,0 0,0 Q-24,0 -28,-22 Z' fill='#29a3a3' stroke='{KOYU}' stroke-width='1.5'/>"
def ilac():   # acı ilaç şişesi (≈ 34 × 54)
    return f"<rect x='-7' y='-54' width='14' height='9' rx='2' fill='#8a5a2e' stroke='{KOYU}'/><path d='M-7,-45 H7 V-36 Q18,-32 18,-20 V-5 Q18,0 13,0 H-13 Q-18,0 -18,-5 V-20 Q-18,-32 -7,-36 Z' fill='#cfe6d4' stroke='{KOYU}' stroke-width='1.5'/><path d='M-16,-20 H16 V-5 Q16,-2 13,-2 H-13 Q-16,-2 -16,-5 Z' fill='#5b7a2e'/>"
def gunes(r=26): 
    import math
    return "".join(f"<path d='M{math.cos(a) * r * 1.25:.1f},{math.sin(a) * r * 1.25:.1f} L{math.cos(a) * r * 1.65:.1f},{math.sin(a) * r * 1.65:.1f}' stroke='{SARI}' stroke-width='5' stroke-linecap='round'/>" for a in (i * math.pi / 6 for i in range(12))) + f"<circle r='{r}' fill='{SARI}' stroke='#f0a020' stroke-width='2'/>"
def cicek(renk="#ff8fb3"): return "<path d='M0,0 V-16' stroke='#1f6b45' stroke-width='3'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='4.5' fill='{renk}'/>" for x, y in ((-5, -20), (5, -20), (-3, -26), (3, -26), (0, -16))) + "<circle cy='-21' r='3.5' fill='#ffd166'/>"
def mesale(): return f"<path d='M-4,0 L-7,-34 H7 L4,0 Z' fill='#8a5a2e' stroke='{KOYU}' stroke-width='1.3'/><path d='M-10,-36 Q-14,-54 0,-68 Q14,-54 10,-36 Z' fill='#ff8a3a' stroke='{KOYU}'/><path d='M-5,-37 Q-7,-48 0,-56 Q7,-48 5,-37 Z' fill='#ffd166'/>"
def at(renk="#2b2f42", yele="#0f1220", cizgi="#aebbe0"):   # sağa bakan at (≈ 116 × 92), taban ortası (0,0)
    b = "".join(f"<path d='M{x},-32 L{x2},-14 L{x3},0' stroke='{c}' stroke-width='{w}' fill='none' stroke-linejoin='round' stroke-linecap='round'/>" for x, x2, x3 in ((-24, -29, -26), (-14, -13, -14), (17, 18, 16), (27, 31, 29)) for c, w in ((cizgi, 9.5), (renk, 7)))
    return (f"<path d='M-33,-46 Q-52,-42 -46,-12 Q-40,-22 -36,-24 Q-38,-36 -30,-38 Z' fill='{yele}' stroke='{cizgi}' stroke-width='1.2'/>" + b
            + f"<path d='M-35,-40 Q-34,-56 -16,-55 Q0,-51 14,-55 Q24,-62 32,-82 L38,-90 L41,-82 Q52,-78 62,-64 Q65,-56 57,-55 Q49,-56 44,-64 Q40,-48 34,-36 Q26,-24 10,-26 Q-8,-22 -24,-26 Q-35,-30 -35,-40 Z' fill='{renk}' stroke='{cizgi}' stroke-width='1.6'/>"
            f"<path d='M36,-86 Q24,-82 20,-60 Q16,-54 10,-53 Q20,-50 26,-58 Q32,-70 38,-80 Z' fill='{yele}'/><circle cx='45' cy='-74' r='2.2' fill='#fff'/><circle cx='59' cy='-60' r='1.3' fill='{cizgi}'/>")
def midilli(): return koy(at("#a8652f", "#5a3416", KOYU), 0, 0, .74)
def hafifaraba(): return f"<path d='M-26,-34 H14 L20,-18 H-22 Z' fill='#c0563a' stroke='{KOYU}' stroke-width='1.5'/><path d='M16,-22 L62,-30' stroke='#8a5a2e' stroke-width='4' stroke-linecap='round'/><circle cx='-4' cy='-15' r='15' fill='none' stroke='#e8d39a' stroke-width='4'/><path d='M-4,-30 V0 M-19,-15 H11 M-15,-26 L7,-4 M-15,-4 L7,-26' stroke='#e8d39a' stroke-width='2'/>"
def arabaci(): return koy(kisi(0, 0, "#8a6bb8", 1, sapka="sapka"), -8, -32) + hafifaraba() + koy(midilli(), 74, 0)
def binici(): return koy(at(), 0, 0) + koy(kisi(0, 0, "#2f7a5a", .95, sapka="sapka"), -4, -46)
def ahir(): return f"<rect x='-56' y='-62' width='112' height='62' fill='#a9603a' stroke='{KOYU}' stroke-width='1.5'/>" + cati(112, -62, 34, "#6b4a2b", 8) + f"<rect x='-20' y='-44' width='40' height='44' fill='#5a3416' stroke='#f3dfb0' stroke-width='2.5'/><path d='M-20,-44 L20,0 M20,-44 L-20,0' stroke='#f3dfb0' stroke-width='2.5'/>"
def korukapi(): return koy(agac(), -46, 0, 1.25) + koy(agac(), 46, 0, 1.25) + f"<rect x='-28' y='-48' width='9' height='48' fill='#cfc3a0' stroke='{KOYU}'/><rect x='19' y='-48' width='9' height='48' fill='#cfc3a0' stroke='{KOYU}'/><path d='M-19,-34 Q0,-46 19,-34 V-4 H-19 Z' fill='none' stroke='#f3dfb0' stroke-width='3'/><path d='M-9,-38 V-4 M0,-40 V-4 M9,-38 V-4' stroke='#f3dfb0' stroke-width='2.4'/>"

# ---------- u6k5, u6k7 (Blok 6): ayakkabı, ağaç altı kulübe, keşiş, kürek, tarh, yaralı adam ----------
def ayakkabi(renk="#e0565b"): return f"<path d='M-20,0 V-17 H-8 Q-2,-8 12,-8 Q21,-7 21,0 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.5'/><path d='M-22,0 H22' stroke='#fff' stroke-width='4' stroke-linecap='round'/><path d='M-6,-13 L-1,-17 M-1,-9 L4,-13' stroke='#fff' stroke-width='2'/>"
def kesis(k=1): return koy(kisi(0, 0, "#8a6a45", 1) + f"<path d='M-7,-29 Q0,-10 7,-29 Q0,-24 -7,-29 Z' fill='#eef1f8' stroke='{KOYU}' stroke-width='.6'/><path d='M-9,-12 H9' stroke='#f3dfb0' stroke-width='2.4'/>", 0, 0, k)
def koylukral(k=1): return koy(kisi(0, 0, "#6f8f5a", 1, sapka="kep"), 0, 0, k)
def muhafiz(k=1): return koy(kisi(0, 0, "#4a5a8a", 1, sapka="kep") + f"<path d='M15,2 V-46' stroke='#c98f4a' stroke-width='3' stroke-linecap='round'/><path d='M11,-46 L15,-58 L19,-46 Z' fill='#cfd8ea' stroke='{KOYU}' stroke-width='.8'/>", 0, 0, k)
def kulube(): return f"<rect x='-40' y='-46' width='80' height='46' fill='#b07a45' stroke='{KOYU}' stroke-width='1.5'/><path d='M-40,-34 H40 M-40,-22 H40 M-40,-10 H40' stroke='#8a5a2e' stroke-width='1.5'/>" + cati(80, -46, 32, "#7d6a3a", 8) + f"<rect x='-11' y='-32' width='22' height='32' fill='#5a3416' stroke='#f3dfb0' stroke-width='1.6'/><rect x='19' y='-34' width='13' height='13' fill='#ffe9a8' stroke='{KOYU}'/>"
def kurek(): return f"<path d='M0,-14 V-56 M-7,-57 H7' stroke='{KOYU}' stroke-width='6.5' stroke-linecap='round'/><path d='M0,-14 V-56 M-7,-57 H7' stroke='#c98f4a' stroke-width='4' stroke-linecap='round'/><path d='M-9,-18 H9 V-6 Q7,3 0,6 Q-7,3 -9,-6 Z' fill='#cfd8ea' stroke='{KOYU}' stroke-width='1.3'/>"
def tarh(tohum=False): return f"<rect x='-40' y='-15' width='80' height='17' rx='8' fill='#6b4423' stroke='{KOYU}' stroke-width='1.3'/><path d='M-30,-9 H-16 M-6,-5 H8 M16,-10 H30' stroke='#9a6a3c' stroke-width='3' stroke-linecap='round'/>" + ("".join(f"<ellipse cx='{x}' cy='{y}' rx='3.4' ry='2.4' fill='#ffe9a8' stroke='{KOYU}' stroke-width='.7'/>" for x, y in ((-28, -4), (-12, -11), (-2, -11), (12, -4), (22, -4), (34, -5))) if tohum else "")
def sakalli(k=1): return koy(kisi(0, 0, "#a8583f", 1) + f"<path d='M-7,-30 Q0,-12 7,-30 Q0,-25 -7,-30 Z' fill='#4a3020' stroke='{KOYU}' stroke-width='.6'/>", 0, 0, k)
def su(): return f"<path d='M-14,-24 H14 L10,0 H-10 Z' fill='#cfe9ff' stroke='#fff' stroke-width='2'/><path d='M-12.5,-16 H12.5 L10,-1 H-10 Z' fill='#4f9be0'/>"
def mendil(): return f"<path d='M-18,-24 H18 V-4 L10,2 L2,-3 L-6,2 L-18,-3 Z' fill='#fff' stroke='#8fa3d8' stroke-width='1.6'/><path d='M-12,-18 H12 V-9 H-12 Z' fill='none' stroke='#e0565b' stroke-width='1.8' stroke-dasharray='4 3'/>"
def damla(renk="#4f9be0"): return f"<path d='M0,-18 Q14,0 8,9 Q0,17 -8,9 Q-14,0 0,-18 Z' fill='{renk}' stroke='#fff' stroke-width='1.8'/>"
def karekod(k=1):
    s = "".join(f"<rect x='{x}' y='{y}' width='12' height='12' fill='none' stroke='{KOYU}' stroke-width='3.4'/><rect x='{x + 4}' y='{y + 4}' width='4' height='4' fill='{KOYU}'/>" for x, y in ((-20, -20), (8, -20), (-20, 8)))
    return koy("<rect x='-25' y='-25' width='50' height='50' rx='4' fill='#fff'/>" + s + "".join(f"<rect x='{x}' y='{y}' width='4' height='4' fill='{KOYU}'/>" for x, y in ((-4, -18), (0, -10), (-4, -2), (4, 2), (-16, -2), (10, 0), (16, 4), (8, 10), (14, 14), (2, 14), (-2, 8), (18, 18))), 0, 0, k)
