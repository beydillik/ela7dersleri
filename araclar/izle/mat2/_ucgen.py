"""Matematik 2. dönem 5. tema (üçgen) ortak çizimleri (27 Aralık 2026). Temel parçalar mat1/_t2.py'den (svg, yazi, kay, pisi, ad, poly).
Yardımcı eleman renkleri her sahnede ve kartta aynı: açıortay mavi, yükseklik turuncu, kenar orta dikme pembe, kenarortay yeşil.
Dokunma sorusunda çizgiler tek renk çizilir (renk cevabı söylemesin). Noktalar hesapla bulunur, elle yazılmaz.
Kitap dışı görsel dil: kâğıdın katlanan parçasının kat izi etrafında dönmesi (kat), katlanmadan önceki kesikli iz."""
import math, os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mat1", "_t2.py")).items() if not k.startswith("__")})
ACO, YUK, ODK, KOR = "#6fb3ff", "#ffa94d", "#f783ac", "#57d68d"
KAGIT, KAGIT2 = "#f3e6c8", "#ffd98a"
PB = (372, 270)


# ---------- hesap ----------
def orta(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def uz(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])
def ara(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
def ayak(p, a, b):
    """p'den ab doğrusuna inen dikmenin ayağı."""
    t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / uz(a, b) ** 2
    return ara(a, b, t)
def aciort(p, a, b):
    """p açısının açıortayının ab kenarını kestiği nokta."""
    return ara(a, b, uz(p, a) / (uz(p, a) + uz(p, b)))
def kesis(p, q, r, s):
    d = (p[0] - q[0]) * (r[1] - s[1]) - (p[1] - q[1]) * (r[0] - s[0])
    a, b = p[0] * q[1] - p[1] * q[0], r[0] * s[1] - r[1] * s[0]
    return ((a * (r[0] - s[0]) - (p[0] - q[0]) * b) / d, (a * (r[1] - s[1]) - (p[1] - q[1]) * b) / d)


# ---------- çizim ----------
def grup(id_, ic, cls="", tik=False):
    return f"<g id='{id_}'" + (f" class='{cls}'" if cls else "") + (" data-tik='1'" if tik else "") + f">{ic}</g>"
def cizgi(p, q, renk=ACIK, w=4, kesik=False, ciz=False):
    return (f"<path d='M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}' stroke='{renk}' stroke-width='{w}' stroke-linecap='round' fill='none'"
            + (" stroke-dasharray='7 6'" if kesik else "") + (" class='iz-ciz' pathLength='1'" if ciz else "") + "/>")
def alan(p, q, w=20):
    return f"<path d='M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}' stroke='#ffffff' stroke-opacity='0.01' stroke-width='{w}' stroke-linecap='round' fill='none'/>"
def nokta(p, renk=ACIK, r=5): return f"<circle cx='{p[0]:.1f}' cy='{p[1]:.1f}' r='{r}' fill='{renk}' stroke='#1b2340' stroke-width='1.6'/>"
def tnokta(id_, p, renk=SARI, r=8, cls="", tik=True, gen=17):
    """Dokunulabilir nokta (geniş görünmez alanla)."""
    return grup(id_, f"<circle cx='{p[0]:.1f}' cy='{p[1]:.1f}' r='{gen}' fill='#ffffff' fill-opacity='0.01'/>" + nokta(p, renk, r), cls, tik)
def ucgen(a, b, c, dolgu="none", renk=ACIK, w=3.5): return poly([a, b, c], dolgu, renk, w)
def yay(o, p, q, r, renk=SARI, w=3):
    """pOq açısının yayı."""
    a1, a2 = math.atan2(p[1] - o[1], p[0] - o[0]), math.atan2(q[1] - o[1], q[0] - o[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    s, e = (o[0] + r * math.cos(a1), o[1] + r * math.sin(a1)), (o[0] + r * math.cos(a1 + d), o[1] + r * math.sin(a1 + d))
    return f"<path d='M{s[0]:.1f},{s[1]:.1f} A{r},{r} 0 0 {1 if d > 0 else 0} {e[0]:.1f},{e[1]:.1f}' stroke='{renk}' stroke-width='{w}' fill='none' stroke-linecap='round'/>"
def yayyeri(o, p, q, r):
    """Açının içine yazı yeri (açıortay yönünde r uzaklıkta)."""
    d = aciort(o, p, q); return ara(o, d, r / uz(o, d))
def dik(o, p, q, k=13, renk=SARI, w=2.6):
    """o noktasında p ve q yönleri arasında dik açı işareti."""
    a, b = ara(o, p, k / uz(o, p)), ara(o, q, k / uz(o, q)); c = (a[0] + b[0] - o[0], a[1] + b[1] - o[1])
    return f"<path d='M{a[0]:.1f},{a[1]:.1f} L{c[0]:.1f},{c[1]:.1f} L{b[0]:.1f},{b[1]:.1f}' stroke='{renk}' stroke-width='{w}' fill='none'/>"
def esit(p, q, n=1, renk=SARI, k=8, w=3):
    """pq parçasının ortasına n tane eşlik çiziği."""
    m, L = orta(p, q), uz(p, q); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L; o = ""
    for i in range(n):
        s = (i - (n - 1) / 2) * 6; x, y = m[0] + ux * s, m[1] + uy * s
        o += f"<path d='M{x - uy * k:.1f},{y + ux * k:.1f} L{x + uy * k:.1f},{y - ux * k:.1f}' stroke='{renk}' stroke-width='{w}' stroke-linecap='round'/>"
    return o
def harf(id_, p, t, dx=0, dy=0, renk=ACIK, boy=17, cls=""): return yazi(id_, p[0] + dx, p[1] + dy, t, renk, boy, cls)
def kat(id_, noktalar, u, v, dolgu=KAGIT2):
    """uv kat izi etrafında katlanan parça: sinif {id: '+b'} katlar, '-b' açar; {id}-arka katlıyken açılan arka yüzdür (ac / kapa)."""
    L = uz(u, v); dx, dy = (v[0] - u[0]) / L, (v[1] - u[1]) / L; t = math.atan2(-dx, dy); c, s = math.cos(t), math.sin(t)
    yer = [((x - u[0]) * c + (y - u[1]) * s, -(x - u[0]) * s + (y - u[1]) * c) for x, y in noktalar]
    return (f"<g transform='translate({u[0]:.1f} {u[1]:.1f}) rotate({math.degrees(t):.2f})'><g id='{id_}' class='iz-afin' style='--a:matrix(1,0,0,1,0,0);--b:matrix(-1,0,0,1,0,0)'>"
            + poly(yer, KAGIT, KAGIT, 1.5) + f"<g id='{id_}-arka' class='iz-gizli'>" + poly(yer, dolgu, "#8a6d3b", 2) + "</g></g></g>")
def yayciz(o, r, a1, a2, renk=ACO, w=3):
    """Pergel yayı (derece, saat yönü ekran); kendini çizer."""
    p = lambda a: (o[0] + r * math.cos(math.radians(a)), o[1] + r * math.sin(math.radians(a)))
    s, e = p(a1), p(a2)
    return f"<path d='M{s[0]:.1f},{s[1]:.1f} A{r:.1f},{r:.1f} 0 0 {1 if a2 > a1 else 0} {e[0]:.1f},{e[1]:.1f}' class='iz-ciz' pathLength='1' stroke='{renk}' stroke-width='{w}' fill='none' stroke-linecap='round'/>"
def pergel(igne, kalem, h=92):
    """Pergel: iğne ucu ve kalem ucu verilen noktalarda."""
    t = (orta(igne, kalem)[0], min(igne[1], kalem[1]) - h)
    return (cizgi(t, igne, "#c9d2ea", 6) + cizgi(t, ara(t, kalem, .8), "#c9d2ea", 6) + cizgi(ara(t, kalem, .8), kalem, SARI, 7)
            + f"<circle cx='{t[0]:.1f}' cy='{t[1]:.1f}' r='8' fill='#8fa0cc' stroke='#1b2340' stroke-width='2'/><rect x='{t[0] - 4:.1f}' y='{t[1] - 22:.1f}' width='8' height='16' rx='3' fill='#8fa0cc'/>")
def cetvel(x, y, w=150, aci=0):
    return f"<g transform='translate({x} {y}) rotate({aci})'><rect x='0' y='0' width='{w}' height='24' rx='4' fill='#ffd98a' stroke='#8a6d3b' stroke-width='2'/><circle cx='{w - 14}' cy='12' r='4' fill='#1b2340'/></g>"
def kart(*ic): return "<svg viewBox='0 0 120 120' xmlns='http://www.w3.org/2000/svg' role='img'><rect width='120' height='120' rx='22' fill='#1b2340'/>" + "".join(ic) + "</svg>"
def gorsel(etiket, *ic): return f"<svg viewBox='0 0 300 180' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{etiket}'><rect width='300' height='180' rx='16' fill='#1b2340'/>" + "".join(ic) + "</svg>"
