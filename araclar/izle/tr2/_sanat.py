"""Türkçe 2. dönem (tr2) ortak çizimleri (26 Aralık 2026). Temel parçalar sos2/_yonetim.py'den; yüzsüz simge figür, okunur yazı taklidi ve gerçek eser yok.
Her çizim merkezi (0,0) = taban ortası olan bir parça döndürür; koy(ic, x, y, k) ile yerleştirilir. Kart çizimleri de buradan yapılır."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sos2", "_yonetim.py")).items() if not k.startswith("__")})

def kilim():   # ≈ 50 × 62, püsküllü
    b = "".join(f"<path d='M{x},-62 v-5 M{x},0 v5' stroke='#f3dfb0' stroke-width='2'/>" for x in range(-20, 21, 8))
    e = "".join(f"<path d='M0,{y - 9} L12,{y} L0,{y + 9} L-12,{y} Z' fill='{c}'/><path d='M0,{y - 4} L5,{y} L0,{y + 4} L-5,{y} Z' fill='#f3dfb0'/>" for y, c in ((-46, "#ffd166"), (-31, "#2f9e6e"), (-16, "#ffd166")))
    return b + f"<rect x='-24' y='-62' width='48' height='62' fill='#b8323a' stroke='{KOYU}' stroke-width='1.3'/><path d='M-18,-62 V0 M18,-62 V0' stroke='#24406e' stroke-width='4'/>" + e
def cini():   # tabak, ≈ 56 × 56
    y = "".join(f"<g transform='rotate({a})'><path d='M0,-6 Q7,-13 0,-20 Q-7,-13 0,-6 Z' fill='{c}'/></g>" for a, c in ((0, "#c0392b"), (60, "#2a5fb8"), (120, "#c0392b"), (180, "#2a5fb8"), (240, "#c0392b"), (300, "#2a5fb8")))
    return f"<g transform='translate(0 -28)'><circle r='28' fill='#fff' stroke='#2a5fb8' stroke-width='3'/><circle r='22' fill='none' stroke='#29a3a3' stroke-width='2' stroke-dasharray='4 3'/>{y}<circle r='4.5' fill='#29a3a3'/></g>"
def hat():   # çerçeveli levha + kamış kalem; kıvrımlar süs, okunur yazı değil (≈ 56 × 52)
    return (f"<rect x='-29' y='-52' width='58' height='44' rx='2' fill='#fff7e0' stroke='#b8862b' stroke-width='4'/><path d='M-19,-22 Q-10,-14 -4,-24 T10,-24 Q18,-26 18,-36 M-14,-40 Q-6,-30 2,-38 M8,-42 V-28' stroke='{KOYU}' stroke-width='3.4' fill='none' stroke-linecap='round'/>"
            f"<circle cx='-6' cy='-16' r='1.8' fill='{KOYU}'/><path d='M26,2 L8,-14' stroke='#8a5a2e' stroke-width='5' stroke-linecap='round'/>")
def halkoyunu():   # el ele üç oyuncu (≈ 76 × 42)
    return "<path d='M-26,-20 Q-13,-10 0,-20 Q13,-10 26,-20' stroke='#e9cfa8' stroke-width='4' fill='none'/>" + "".join(kisi(x, 0, c, 1) + f"<path d='M{x - 10},-9 H{x + 10}' stroke='#ffd166' stroke-width='3'/>" for x, c in ((-26, "#c0392b"), (0, "#2f9e6e"), (26, "#c0392b")))
def meddah():   # sandalyede tek anlatıcı, omzunda mendil, elinde değnek (≈ 44 × 58)
    return (f"<path d='M-15,0 V-40 M-15,-17 H12 M12,0 V-17' stroke='#8a5a2e' stroke-width='4' stroke-linecap='round'/>" + koy(kisi(0, 0, "#7a5ce0", 1.05, sapka="kavuk"), 0, -10)
            + "<path d='M-8,-31 L-12,-18 L-4,-21 Z' fill='#fff' stroke='#1b2340' stroke-width='.8'/><path d='M20,0 L15,-34' stroke='#c98f4a' stroke-width='3.4' stroke-linecap='round'/>")
def golge(x, y, renk, ters=False, sivri=False):   # deri figür: yandan gölge kişi
    s = -1 if ters else 1
    b = "<path d='M-6,-37 L4,-50 L8,-36 Z' fill='#5a3a1e'/>" if sivri else "<path d='M-8,-38 Q-7,-51 3,-49 Q10,-45 8,-37 Z' fill='#5a3a1e'/>"
    return f"<g transform='translate({x} {y}) scale({s} 1)'><path d='M-9,0 L-8,-24 Q0,-31 8,-24 L9,0 Z' fill='{renk}' stroke='#1b2340' stroke-width='1.2'/><circle cx='1' cy='-32' r='7' fill='#c98f4a' stroke='#1b2340' stroke-width='1.2'/><path d='M7,-33 l5,2 l-5,2 Z' fill='#c98f4a'/>{b}<path d='M4,-20 L17,-26' stroke='{renk}' stroke-width='5' stroke-linecap='round'/></g>"
def perde():   # gölge oyunu perdesi (≈ 104 × 92)
    return (f"<rect x='-52' y='-92' width='104' height='92' rx='4' fill='#7a2f3a' stroke='{KOYU}' stroke-width='1.5'/><rect x='-42' y='-82' width='84' height='66' fill='#ffe9b0' stroke='#c98f4a' stroke-width='2'/>"
            + koy(golge(-20, 0, "#c0392b") + golge(20, 0, "#2f7a5a", ters=True, sivri=True), 0, -18, 1.05) + "<path d='M-46,-8 H46' stroke='#ffd166' stroke-width='3' stroke-dasharray='6 5'/>")
def ikili(k=1): return koy(kisi(-15, 0, "#c0392b", 1.05, sapka="kavuk") + kisi(15, 0, "#2f7a5a", 1.05, sapka="fes") + "<path d='M-4,-15 L4,-19' stroke='#e9cfa8' stroke-width='4' stroke-linecap='round'/>", 0, 0, k)
def ortaoyunu():   # boş alanda iki canlı oyuncu, çevrede seyirci (≈ 116 × 86)
    arka = "".join(kisi(x, y, c, .62) for x, y, c in ((-34, -44, "#5c6aa0"), (-12, -50, "#8a6bb8"), (12, -50, "#5c8a5a"), (34, -44, "#e08a3a"), (-50, -26, "#4f7cff"), (50, -26, "#c86bd6")))
    on = "".join(f"<circle cx='{x}' cy='{y - 8}' r='5.5' fill='#5a3a26' stroke='{KOYU}'/><path d='M{x - 9},{y + 8} Q{x},{y - 9} {x + 9},{y + 8} Z' fill='{c}' stroke='{KOYU}'/>" for x, y, c in ((-34, 2, "#2f9e6e"), (0, 8, "#4f7cff"), (34, 2, "#c0563a")))
    return arka + f"<ellipse cy='-18' rx='42' ry='17' fill='#e8d39a' stroke='#a9743f' stroke-width='2'/>" + koy(ikili(), 0, -10, .86) + on
def etiket(x, y, s, w, renk="#ffd166", boy=13): return f"<rect x='{x - w / 2}' y='{y - 15}' width='{w}' height='22' rx='7' fill='{KOYU}' stroke='{renk}' stroke-width='1.6'/>" + T(x, y + 1, s, boy, renk)
def isaret(s, renk="#ffd166", boy=64, x=60, y=80): return f"<text x='{x}' y='{y}' text-anchor='middle' fill='{renk}' font-size='{boy}' font-weight='800'>{s}</text>"

# --- Blok 2 (u4k6, u4k7): temsilî cami, çiçek desenleri, usta, duygu simgeleri, şema kutuları ---
def minare(h=120, renk="#efe6cf"): return (f"<rect x='-6' y='{-h}' width='12' height='{h}' fill='{renk}' stroke='{KOYU}' stroke-width='1.2'/><rect x='-9' y='{-h * .72:.0f}' width='18' height='6' rx='2' fill='#d8cba8' stroke='{KOYU}'/>"
                                           f"<path d='M-7,{-h} L0,{-h - 32} L7,{-h} Z' fill='#7f8fb5' stroke='{KOYU}' stroke-width='1.2'/>")
def kubbe(r=46): return f"<path d='M{-r},0 A{r},{r * .82:.0f} 0 0 1 {r},0 Z' fill='#7f8fb5' stroke='{KOYU}' stroke-width='1.5'/><path d='M0,{-r * .82:.0f} v-13' stroke='{SARI}' stroke-width='3.5' stroke-linecap='round'/>"
def camigovde(): return (f"<path d='M-84,-46 A30,24 0 0 1 -28,-46 Z M28,-46 A30,24 0 0 1 84,-46 Z' fill='#93a2c6' stroke='{KOYU}' stroke-width='1.2'/><rect x='-88' y='-48' width='176' height='48' fill='#efe6cf' stroke='{KOYU}' stroke-width='1.5'/><rect x='-48' y='-66' width='96' height='66' fill='#f4ecd8' stroke='{KOYU}' stroke-width='1.5'/>"
                         + "".join(f"<path d='M{x - 7},-14 V-30 Q{x},-40 {x + 7},-30 V-14 Z' fill='#6fa8dc' stroke='{KOYU}'/>" for x in (-72, -34, 34, 72)) + "".join(f"<circle cx='{x}' cy='-56' r='4.5' fill='#6fa8dc' stroke='{KOYU}'/>" for x in (-30, -10, 10, 30)) + f"<path d='M-13,0 V-28 Q0,-44 13,-28 V0 Z' fill='#6b4a2b' stroke='{KOYU}'/>")
def camibutun(): return koy(minare(130), -112, 0) + koy(minare(130), 112, 0) + koy(minare(100), -94, 0) + koy(minare(100), 94, 0) + camigovde() + koy(kubbe(), 0, -66)
def sadirvan(): return (f"<path d='M-30,-34 L0,-54 L30,-34 Z' fill='#93a2c6' stroke='{KOYU}' stroke-width='1.2'/><path d='M-24,-34 V-6 M24,-34 V-6 M0,-34 V-6' stroke='#d8cba8' stroke-width='5'/><rect x='-28' y='-18' width='56' height='18' rx='3' fill='#efe6cf' stroke='{KOYU}' stroke-width='1.2'/>"
                        + "".join(f"<path d='M{x},-13 q3,6 0,11 q-3,-5 0,-11' fill='#5ec4ff'/>" for x in (-18, -6, 6, 18)))
def usta(renk="#c0563a"): return kisi(0, 0, renk, 1.1) + koy(cekic(), 15, -28, .7)
def narcicegi(k=1): return koy(f"<path d='M-5,6 Q-13,-2 -10,-13 L-5,-8 L0,-15 L5,-8 L10,-13 Q13,-2 5,6 Z' fill='#e2502f' stroke='{KOYU}'/><path d='M-4,6 H4 L2,14 H-2 Z' fill='#2f9e6e'/>", 0, 0, k)
def lale(k=1, renk="#e0565b"): return koy(f"<path d='M0,4 V20 M0,18 Q-10,14 -9,5 M0,18 Q10,14 9,5' stroke='#2f9e6e' stroke-width='3' fill='none' stroke-linecap='round'/><path d='M0,5 Q-11,2 -8,-14 L-3,-7 L0,-16 L3,-7 L8,-14 Q11,2 0,5 Z' fill='{renk}' stroke='{KOYU}'/>", 0, 0, k)
def sumbul(k=1): return koy("<path d='M0,0 V20 M0,18 Q-9,12 -8,2 M0,18 Q9,12 8,2' stroke='#2f9e6e' stroke-width='3' fill='none' stroke-linecap='round'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='#6f8cff' stroke='{KOYU}' stroke-width='.7'/>" for x, y in ((-4, 0), (4, 0), (-5, -6), (5, -6), (0, -4), (-3, -12), (3, -12), (0, -17))), 0, 0, k)
def halicicek(): return f"<rect x='-70' y='-44' width='140' height='88' rx='3' fill='#7c1f35' stroke='#f3dfb0' stroke-width='5'/>" + "".join(koy(narcicegi(), x, y, 1.25) for x, y in ((-42, -14), (0, -14), (42, -14), (-21, 22), (21, 22)))
def cinicicek(): return f"<rect x='-54' y='-58' width='108' height='116' rx='3' fill='#f6fbff' stroke='#2a5fb8' stroke-width='5'/><path d='M0,-55 V55 M-51,0 H51' stroke='#b9cdec' stroke-width='1.5'/>" + koy(lale(), -26, -32, 1.3) + koy(sumbul(), 26, -32, 1.3) + koy(sumbul(), -26, 26, 1.3) + koy(lale(), 26, 26, 1.3)
def kalp(renk="#ff5c7a", k=1): return koy("<path d='M0,10 C-22,-6 -12,-22 0,-11 C12,-22 22,-6 0,10 Z' fill='" + renk + f"' stroke='{KOYU}' stroke-width='1.3'/>", 0, 0, k)
def bulut(renk="#f4f7ff"): return f"<path d='M-34,14 Q-52,12 -47,-4 Q-44,-17 -28,-14 Q-20,-33 2,-28 Q19,-31 25,-14 Q46,-16 46,1 Q46,14 31,14 Z' fill='{renk}' stroke='#9fb0d8' stroke-width='1.5'/>"
def baglama(): return f"<g transform='rotate(32)'><path d='M-3,-52 H3 V-12 H-3 Z' fill='#8a5a2e' stroke='{KOYU}'/><path d='M0,-18 Q19,-4 11,16 Q0,26 -11,16 Q-19,-4 0,-18 Z' fill='#d9963a' stroke='{KOYU}' stroke-width='1.2'/><circle cy='6' r='3.5' fill='{KOYU}'/><path d='M0,-52 V18' stroke='#fff7e0' stroke-width='1'/></g>"
def kulaklik(): return f"<path d='M-20,8 V-2 Q-20,-24 0,-24 Q20,-24 20,-2 V8' stroke='#c9d3f2' stroke-width='5' fill='none'/><rect x='-27' y='0' width='13' height='22' rx='6' fill='#7a5ce0' stroke='{KOYU}'/><rect x='14' y='0' width='13' height='22' rx='6' fill='#7a5ce0' stroke='{KOYU}'/>"
