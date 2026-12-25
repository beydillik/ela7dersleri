# Fen 2. dönem 4. ünite (ışık) ortak çizim yardımcıları. Işın yolları gerçek kırılma oranıyla (su 1,33) hesaplanır.
from math import sin, cos, asin, radians, degrees

SARI, MAVI, TUR, YES, GRI = "#ffd166", "#6fc3ff", "#ff9f5a", "#57d68d", "#9fb0e0"


def zemin(): return "<rect width='400' height='300' rx='22' fill='#1b2340'/>"


def sahne(ad, ic): return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'>{zemin()}{ic}</svg>"


def r1(x): return round(x, 1)


def uzak(p, boy, der):
    """p noktasından, yukarıdan saat yönünde der açıyla boy kadar uzak nokta."""
    return r1(p[0] + boy * sin(radians(der))), r1(p[1] - boy * cos(radians(der)))


def kir(der, n1=1.0, n2=1.33): return degrees(asin(sin(radians(der)) * n1 / n2))


def yazi(id_, x, y, satirlar, anc="middle", boy=14, renk="#fff", kalin=True, ara=16, gizli=True):
    if isinstance(satirlar, str): satirlar = [satirlar]
    t = "".join(f"<text x='{x}' y='{y + ara * i}' text-anchor='{anc}' fill='{renk}' font-size='{boy}'{' font-weight=' + chr(39) + '700' + chr(39) if kalin else ''}>{s}</text>" for i, s in enumerate(satirlar))
    return f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}>{t}</g>"


def etiket(id_, x1, y1, x2, y2, tx, ty, satirlar, anc="middle", boy=14, renk="#fff"):
    if isinstance(satirlar, str): satirlar = [satirlar]
    return (f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.3'/>"
            + "".join(f"<text x='{tx}' y='{ty + 16 * i}' text-anchor='{anc}' fill='{renk}' font-size='{boy}' font-weight='700'>{s}</text>" for i, s in enumerate(satirlar)) + "</g>")


def ucgen(p, q, k=.55, renk=SARI, b=7):
    """p→q doğrusunun k noktasında ok ucu."""
    dx, dy = q[0] - p[0], q[1] - p[1]; L = (dx * dx + dy * dy) ** .5; ux, uy = dx / L, dy / L
    x, y = p[0] + dx * k, p[1] + dy * k
    return f"<path class='iz-uc' d='M{r1(x + ux * b)},{r1(y + uy * b)} L{r1(x - ux * b * .6 - uy * b * .7)},{r1(y - uy * b * .6 + ux * b * .7)} L{r1(x - ux * b * .6 + uy * b * .7)},{r1(y - uy * b * .6 - ux * b * .7)} Z' fill='{renk}'/>"


def _d(P): return "M" + " L".join(f"{r1(x)},{r1(y)}" for x, y in P)


def isin(id_, P, renk=SARI, kal=3, ok=.55, tik=False, gizli=True, dokunma=False):
    """Kendini çizen ışın: P noktaları; ok = ok ucunun parçadaki yeri (None: yok)."""
    uc = "".join(ucgen(P[i], P[i + 1], ok, renk) for i in range(len(P) - 1)) if ok else ""
    genis = f"<path d='{_d(P)}' fill='none' stroke='transparent' stroke-width='20'/>" if tik or dokunma else ""
    return (f"<g id='{id_}'{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}>{genis}"
            f"<path class='iz-ciz' pathLength='1' d='{_d(P)}' fill='none' stroke='{renk}' stroke-width='{kal}' stroke-linecap='round' stroke-linejoin='round'/>{uc}</g>")


def kesik(id_, P, renk="#fff", kal=2, tik=False, gizli=True, da="7 6"):
    return (f"<g id='{id_}'{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''}{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}>"
            f"<path d='{_d(P)}' fill='none' stroke='transparent' stroke-width='20'/><path d='{_d(P)}' fill='none' stroke='{renk}' stroke-width='{kal}' stroke-dasharray='{da}' stroke-linecap='round'/></g>")


def yol(id_, P): return f"<path id='{id_}' d='{_d(P)}' fill='none' stroke='none'/>"


def aci(id_, p, r, d1, d2, renk, tik=False):
    a, b = uzak(p, r, d1), uzak(p, r, d2)
    return (f"<g id='{id_}'{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''} class='iz-gizli'><path d='M{p[0]},{p[1]} L{a[0]},{a[1]} A{r},{r} 0 0 {1 if d2 > d1 else 0} {b[0]},{b[1]} Z' "
            f"fill='{renk}' fill-opacity='.45' stroke='{renk}' stroke-width='2'/></g>")


def foton(id_, x, y): return (f"<g id='{id_}' class='iz-gizli' transform='translate({x} {y})'><circle r='10' fill='#ffe9a8' opacity='.35'/><circle r='5.5' fill='#fff6d6' stroke='#ffd166' stroke-width='2'/></g>")


SU_DEFS = "<defs><linearGradient id='suG' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3f9ee0'/><stop offset='1' stop-color='#1d5f9e'/></linearGradient><linearGradient id='havaG' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#27345f'/><stop offset='1' stop-color='#3a4d85'/></linearGradient></defs>"


def ortamlar(y=150, ad=True):
    """Üstte hava, altta su; y = sınır."""
    return (SU_DEFS + f"<path d='M0,{y} V22 A22,22 0 0 1 22,0 H378 A22,22 0 0 1 400,22 V{y} Z' fill='url(#havaG)'/>"
            f"<path d='M0,{y} V278 A22,22 0 0 0 22,300 H378 A22,22 0 0 0 400,278 V{y} Z' fill='url(#suG)'/>"
            f"<path id='sinir' d='M0,{y} H400' stroke='#bfe6ff' stroke-width='2.5'/>"
            + (yazi("t-hava", 14, y - 12, "HAVA", "start", 13, "#c9d3f2", gizli=False) + yazi("t-su", 14, y + 22, "SU", "start", 13, "#e6f5ff", gizli=False) if ad else ""))


def goz(id_, x, y, yon=1, gizli=True, b=1):
    """yon 1: sağa bakar, -1: sola."""
    return (f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}><g transform='translate({x} {y}) scale({b * yon} {b})'><path d='M-20,0 Q-2,-17 17,0 Q-2,17 -20,0 Z' fill='#fff' stroke='#c9d3f2' stroke-width='1.5'/>"
            "<circle cx='5' r='8' fill='#3f8f6a'/><circle cx='7' r='4' fill='#1b2340'/><circle cx='9' cy='-3' r='1.6' fill='#fff'/><path d='M-20,-6 Q-2,-24 15,-6' fill='none' stroke='#e8b48c' stroke-width='3' stroke-linecap='round'/></g></g>")


def fener(id_, p, der, renk="#c9455a", gizli=False):
    """Lazer: ucu p'de, der yönüne (yukarıdan saat yönünde) ışık verir."""
    return (f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}><g transform='translate({p[0]} {p[1]}) rotate({r1(der)})'><rect x='-7' y='-35' width='14' height='30' rx='4' fill='{renk}'/><rect x='-5' y='-6' width='10' height='6' rx='1.5' fill='#dfe5f7'/><circle cy='-20' r='3' fill='#fff' opacity='.8'/></g></g>")


def balik(id_, x, y, renk="#ffb03a", op=1, gizli=False, yon=1, ek=""):
    return (f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}{ek}><g transform='translate({x} {y}) scale({yon} 1)' opacity='{op}'><path d='M14,0 L28,-10 L25,0 L28,10 Z' fill='{renk}'/><ellipse rx='18' ry='10' fill='{renk}'/>"
            "<path d='M-2,-9 Q4,-17 9,-7 Z' fill='#e07f1f'/><circle cx='-10' cy='-2' r='2.6' fill='#fff'/><circle cx='-10.6' cy='-2' r='1.3' fill='#1b2340'/><path d='M-3,-5 Q1,0 -3,5' fill='none' stroke='#e07f1f' stroke-width='1.3'/></g></g>")


# Mercekler: merkez (x, y), yarı boy h
def ince(x, y, h=80, w=22, renk="#9fdcff"):
    return (f"<path d='M{x},{y - h} Q{x + 2 * w},{y} {x},{y + h} Q{x - 2 * w},{y} {x},{y - h} Z' fill='{renk}' fill-opacity='.55' stroke='#d8f1ff' stroke-width='2'/>"
            f"<path d='M{x - w * .35},{y - h * .55} Q{x - w * .75},{y - h * .1} {x - w * .6},{y + h * .2}' fill='none' stroke='#fff' stroke-width='3' opacity='.6' stroke-linecap='round'/>")


def kalin(x, y, h=80, w=24, renk="#9fdcff"):
    return (f"<path d='M{x - w},{y - h} H{x + w} Q{x - w + 6},{y} {x + w},{y + h} H{x - w} Q{x + w - 6},{y} {x - w},{y - h} Z' fill='{renk}' fill-opacity='.55' stroke='#d8f1ff' stroke-width='2'/>"
            f"<path d='M{x - w * .55},{y - h * .8} Q{x - w * .1},{y - h * .4} {x - w * .1},{y - h * .1}' fill='none' stroke='#fff' stroke-width='3' opacity='.6' stroke-linecap='round'/>")
