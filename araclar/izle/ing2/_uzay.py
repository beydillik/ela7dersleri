"""İngilizce MEB 2. dönem Unit 10 ortak çizimleri (31 Aralık 2026): gezegenler, uydu, mekik, teleskop. Zincir: _sehir.py. Gezegen ve göktaşlarının ortası (0,0), araçların tabanı (0,0).
Boyutlar ve uzaklıklar gerçek ölçekte değildir."""
import math, os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sehir.py")).items() if not k.startswith("__")})
def top(r, renk, ic=""): return f"<circle r='{r}' fill='{renk}' {ST}/>{ic}"
def serili(r, renk, *s):   # s: (y oranı, kalınlık oranı, renk)
    return top(r, renk, "".join(f"<path d='M{-r * .95 * math.sqrt(1 - y * y):.1f},{r * y:.1f} H{r * .95 * math.sqrt(1 - y * y):.1f}' stroke='{c}' stroke-width='{r * k:.1f}'/>" for y, k, c in s))
def krater(r, renk, k): return top(r, renk, "".join(f"<circle cx='{x * r:.1f}' cy='{y * r:.1f}' r='{c * r:.1f}' fill='{k}'/>" for x, y, c in ((-.35, -.3, .24), (.35, .05, .18), (-.15, .5, .16), (.25, -.6, .12))))
def merkur(r=12): return krater(r, "#a9a39b", "#837c74")
def ay(r=14): return krater(r, "#dfe4ee", "#b7bfd0")
def mars(r=16): return krater(r, "#d9603b", "#b34a2b")
def venus(r=18): return serili(r, "#e8b25a", (-.35, .16, "#f3cf8c"), (.3, .16, "#cf9440"))
def jupiter(r=40): return serili(r, "#dcb48a", (-.55, .16, "#b57f57"), (-.12, .2, "#b57f57"), (.42, .15, "#c4936a")) + f"<ellipse cx='{r * .4:.1f}' cy='{r * .22:.1f}' rx='{r * .2:.1f}' ry='{r * .12:.1f}' fill='#c0563a'/>"
def saturn(r=30):
    h = lambda ust: f"<path d='M{-r * 1.8:.1f},0 A{r * 1.8:.1f},{r * .5:.1f} 0 0 {1 if ust else 0} {r * 1.8:.1f},0' stroke='#f0dcae' stroke-width='{r * .2:.1f}' fill='none'/>"
    return "<g transform='rotate(-12)'>" + h(True) + serili(r, "#e3c27e", (-.4, .14, "#c9a25c")) + h(False) + "</g>"
def uranus(r=22): return serili(r, "#9fe0e4", (0, .12, "#bff0f0"))
def neptun(r=22): return serili(r, "#3f6fe0", (-.3, .12, "#6f97f2"), (.35, .1, "#2f58bd"))
def uydu(): return f"<path d='M-20,0 H20' stroke='#c9d3f2' stroke-width='4'/><rect x='-10' y='-15' width='20' height='30' rx='3' fill='#d9a441' {ST}/>" + "".join(f"<rect x='{x}' y='-10' width='28' height='20' fill='#3b6fc4' stroke='#c9d3f2' stroke-width='2'/><path d='M{x + 14},-10 v20 M{x},0 h28' stroke='#c9d3f2' stroke-width='1.4'/>" for x in (-46, 18)) + "<path d='M0,15 v6' stroke='#c9d3f2' stroke-width='3'/><path d='M-9,28 Q0,16 9,28 Z' fill='#eef3ff'/>"
def mekik(alevli=True): return ("<path d='M-8,0 Q0,26 8,0 Z' fill='#ff9f43'/>" if alevli else "") + f"<path d='M-9,-14 L-24,0 H-9 Z M9,-14 L24,0 H9 Z' fill='#5c6a8c' {ST}/><path d='M-11,0 V-40 Q-9,-60 0,-68 Q9,-60 11,-40 V0 Z' fill='#fff' {ST}/><circle cy='-42' r='5' fill='#5aa9ff' {ST}/><path d='M-11,-12 H11' stroke='#e0565b' stroke-width='5'/>"
def teleskop(): return f"<path d='M0,-30 L-16,0 M0,-30 L16,0 M0,-30 V0' stroke='#a9743f' stroke-width='4.5' stroke-linecap='round'/><g transform='translate(0 -36) rotate(-32)'><rect x='-26' y='-7' width='34' height='14' rx='3' fill='#7a5ce0' {ST}/><rect x='8' y='-10' width='26' height='20' rx='3' fill='#9d84f0' {ST}/><rect x='-33' y='-4' width='8' height='8' fill='#c9d3f2'/></g>"
def goktasi(k=1): return koy(f"<path d='M10,-10 L52,-46 L20,2 Z' fill='#ff9f43'/><path d='M8,-8 L40,-34 L15,0 Z' fill='#ffd166'/><path d='M-14,2 L-8,-12 L6,-13 L14,-2 L8,12 L-7,13 Z' fill='#8a7264' {ST}/><circle cx='-2' cy='0' r='3.5' fill='#6b564a'/>", 0, 0, k)
def galaksi(k=1): return koy("<g transform='rotate(-20)'>" + "".join(f"<path d='M0,0 C{s * 14},{s * -16} {s * 40},{s * -10} {s * 42},{s * 8}' stroke='{c}' stroke-width='{w}' fill='none' stroke-linecap='round'/>" for s in (1, -1) for c, w in (("#7a5ce0", 11), ("#c9b8ff", 4))) + "<ellipse rx='13' ry='9' fill='#ffe9b0'/></g>" + yildizlar((-34, -24), (-8, -30), (30, 24), (4, 30), (-36, 18), (40, -22)), 0, 0, k)
def astronot(): return f"<path d='M-9,-14 V0 M9,-14 V0' stroke='#eef3ff' stroke-width='10' stroke-linecap='round'/><rect x='-15' y='-40' width='30' height='30' rx='9' fill='#eef3ff' {ST}/><path d='M-14,-34 L-26,-24 M14,-34 L26,-24' stroke='#eef3ff' stroke-width='8' stroke-linecap='round'/><circle cy='-52' r='15' fill='#eef3ff' {ST}/><rect x='-10' y='-59' width='20' height='14' rx='6' fill='#2f5fb8'/><rect x='-6' y='-34' width='12' height='7' fill='#e0565b'/>"
def yorunge(rx, ry, renk="#c9d3f2"): return f"<ellipse rx='{rx}' ry='{ry}' fill='none' stroke='{renk}' stroke-width='2' stroke-dasharray='5 5'/>"
def olcer(oran, renk):   # termometre: oran 0–1
    return f"<rect x='-7' y='-74' width='14' height='66' rx='7' fill='#fff' {ST}/><circle cy='-6' r='12' fill='{renk}' {ST}/><rect x='-3.4' y='{-10 - 58 * oran:.0f}' width='6.8' height='{58 * oran + 4:.0f}' rx='3' fill='{renk}'/>"
def inisaraci(): return f"<path d='M-12,-18 L-26,0 M12,-18 L26,0 M-32,0 H-20 M20,0 H32' stroke='#d9a441' stroke-width='4' stroke-linecap='round'/><rect x='-18' y='-28' width='36' height='14' rx='3' fill='#d9a441' {ST}/><path d='M-14,-28 L-9,-50 H9 L14,-28 Z' fill='#eef3ff' {ST}/><circle cy='-38' r='5' fill='#5aa9ff' {ST}/>"
