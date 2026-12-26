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
