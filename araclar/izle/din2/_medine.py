"""Din Kültürü 2. dönem u4k6–u4k9 ortak çizimleri (31 Aralık 2026). _mekke.py'yi içeri alır. Kural aynı: Hz. Muhammed, melekler ve sahabe ÇİZİLMEZ.
Ordular silahsız, figürsüz: yalnız sayı yazan renkli yuvarlaklar (yeşil = Müslümanlar, bordo = Mekkeli müşrikler). Haritalar şematik, ölçeksizdir."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_mekke.py")).items() if not k.startswith("__")})
YES, BOR = "#2f8f5b", "#a3343c"
zarf, kalkan = _Y["zarf"], _Y["kalkan"]
def mescit(w=56, h=26):   # hurma dallı damlı sade mescit, temsilî
    return (f"<rect x='{-w / 2}' y='{-h}' width='{w}' height='{h}' fill='#f1ead8' stroke='{KOYU}' stroke-width='1.3'/><path d='M{-h * .3},0 V{-h * .52} Q0,{-h * .86} {h * .3},{-h * .52} V0 Z' fill='#6b4a2b'/>"
            f"<path d='M{-w / 2 - 4},{-h} H{w / 2 + 4}' stroke='#8a5a2e' stroke-width='6'/><path d='M{-w / 2 - 2},{-h - 4} H{w / 2 + 2}' stroke='#5f9a57' stroke-width='5' stroke-dasharray='9 3'/>")
def bohca(renk="#c86b4a"): return f"<path d='M-17,0 Q-23,-18 -7,-22 L0,-18 L7,-22 Q23,-18 17,0 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.2'/><path d='M-5,-21 Q-15,-34 -3,-29 L0,-20 L3,-29 Q15,-34 5,-21 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.1'/><circle cx='-7' cy='-9' r='2' fill='{SARI}'/><circle cx='6' cy='-8' r='2' fill='{SARI}'/>"
def giysi(renk="#4f8fd0"): return f"<path d='M-7,-26 L-19,-18 L-14,-9 L-9,-12 V0 H9 V-12 L14,-9 L19,-18 L7,-26 Q0,-20 -7,-26 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.2'/>"
def coken(): return deve().replace("M-14,-18 L-16,0 M-6,-18 L-5,0 M12,-18 L11,0 M20,-19 L22,0", "M-17,-13 H-3 M7,-13 H22")   # çökmüş deve (binici yok)
def ekip(s, renk, r=21): return f"<circle r='{r}' fill='{renk}' stroke='#fff' stroke-width='2.4'/>" + T(0, 5, s, 14 if len(s) < 5 else 12)
def kalp(r=1): return f"<g transform='scale({r})'><path d='M0,12 C-22,-4 -14,-18 -5,-15 Q0,-13 0,-8 Q0,-13 5,-15 C14,-18 22,-4 0,12 Z' fill='#e0565b' stroke='#fff' stroke-width='1.6'/></g>"
def kese(): return f"<path d='M-14,0 Q-20,-20 -5,-25 H5 Q20,-20 14,0 Z' fill='#b98142' stroke='{KOYU}' stroke-width='1.2'/><path d='M-8,-26 H8' stroke='#6b4a2b' stroke-width='4' stroke-linecap='round'/><circle cx='0' cy='-11' r='6' fill='{SARI}' stroke='{KOYU}'/><circle cx='22' cy='-4' r='6' fill='{SARI}' stroke='{KOYU}'/><circle cx='31' cy='-9' r='6' fill='{SARI}' stroke='{KOYU}'/>"
def seccade(): return f"<path d='M-10,14 V-6 Q0,-20 10,-6 V14 Z' fill='#2f9e6e' stroke='{SARI}' stroke-width='2'/><path d='M-5,9 V-3 Q0,-10 5,-3 V9 Z' fill='{SARI}' fill-opacity='.55'/>"
def ampul(): return f"<path d='M-7,-8 Q-17,-16 -13,-27 Q-9,-37 0,-37 Q9,-37 13,-27 Q17,-16 7,-8 Z' fill='#ffe58a' stroke='{KOYU}' stroke-width='1.4'/><rect x='-6' y='-8' width='12' height='8' rx='2' fill='#7d8494' stroke='{KOYU}'/>"
def hendekc(d, w=20): return f"<path d='{d}' fill='none' stroke='#8a6a3c' stroke-width='{w + 9}' stroke-linecap='round'/><path d='{d}' fill='none' stroke='#4a3420' stroke-width='{w}' stroke-linecap='round'/><path d='{d}' fill='none' stroke='#6b4a2b' stroke-width='3' stroke-dasharray='8 9'/>"
def tepe(w=90, h=42, renk="#b98f5a"): return f"<path d='M{-w / 2},0 Q{-w * .28},{-h * 1.02} 0,{-h} Q{w * .3},{-h * .98} {w / 2},0 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.5'/><path d='M{-w * .2},{-h * .35} l10,-6 l9,5 M{w * .08},{-h * .55} l9,-5 l9,6' stroke='#7c5c38' stroke-width='2.2' fill='none' stroke-linecap='round'/>"
def muhur(): return f"<circle r='17' fill='#a3343c' stroke='{KOYU}' stroke-width='1.4'/><circle r='12' fill='none' stroke='#f3dfb0' stroke-width='2'/><path d='M-6,-3 H6 M-7,2 H7' stroke='#f3dfb0' stroke-width='2' stroke-linecap='round'/>"
