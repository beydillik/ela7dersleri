"""Yazılıya Hazırlık soru görselleri (Matematik). Koyu zemin (#1b2340) üstüne açık renkli çizim; attribute'larda tek tırnak.
Renk kodu (Matematik'in her yerinde aynı): negatif = mavi, pozitif = turuncu, sıfır = altın."""

C = {"zemin": "#1b2340", "yazi": "#f5f6fa", "soluk": "#a3abc6", "neg": "#6fb3ff", "pos": "#ffa26b", "sifir": "#f2c14e",
     "yesil": "#5fd08f", "kirmizi": "#ff8a8a", "mor": "#b197fc", "cizgi": "#59627f", "tebesir": "#e9f2e4"}
F = "Lexend, Nunito, sans-serif"


def svg(w, h, ic, etiket=""):
    return (f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{etiket}' font-family='{F}'>"
            f"{ic}</svg>")


def yazi(x, y, t, boy=12, renk=None, kalin=600, hiza="middle"):
    return f"<text x='{x}' y='{y}' text-anchor='{hiza}' font-size='{boy}' font-weight='{kalin}' fill='{renk or C['yazi']}'>{t}</text>"


def renk_sayi(t):
    t = str(t)
    if t.startswith("−") or t.startswith("-"): return C["neg"]
    if t.startswith("+"): return C["pos"]
    return C["yazi"]


def kesir(x, y, t, boy=12, renk=None):
    """t: '−45/44', '7/20', '−1 3/4', '−5' gibi. (x, y) = kesir çizgisinin ortası."""
    t = str(t).replace("-", "−"); renk = renk or renk_sayi(t)
    if "/" not in t: return yazi(x, y + boy * .35, t, boy, renk)
    isaret = "−" if t.startswith("−") else ""
    g = t.lstrip("−")
    tam, kes = (g.split(" ") if " " in g else ("", g))
    a, b = kes.split("/")
    w = max(len(a), len(b)) * boy * .62 + 4
    s, x0 = "", x
    on = isaret + tam
    if on:
        ow = len(on) * boy * .62
        x0 = x + ow / 2 + 1
        s += yazi(x - w / 2 + 1, y + boy * .35, on, boy, renk, hiza="end")
    s += (yazi(x0, y - 3, a, boy, renk) + f"<line x1='{x0 - w / 2:.1f}' y1='{y + 1}' x2='{x0 + w / 2:.1f}' y2='{y + 1}' stroke='{renk}' stroke-width='1.4'/>"
          + yazi(x0, y + boy + 2, b, boy, renk))
    return s


def hucre(x, y, t, boy=12, renk=None):
    return kesir(x, y, t, boy, renk) if "/" in str(t) else yazi(x, y + boy * .35, t, boy, renk or renk_sayi(t))


def tablo(basliklar, satirlar, gen, w=340, sat_h=28, bas_h=30, boy=12, baslik=None, ust=8, ilk_sol=False):
    """Basit tablo. gen: sütun genişlikleri (toplam ≤ w - 16). Hücrede 'a/b' kesir olarak çizilir."""
    x0 = (w - sum(gen)) / 2; y = ust; s = ""
    if baslik: s += yazi(w / 2, y + 14, baslik, 12, C["soluk"]); y += 22
    xs = [x0 + sum(gen[:i]) for i in range(len(gen) + 1)]
    s += f"<rect x='{x0}' y='{y}' width='{sum(gen)}' height='{bas_h}' rx='6' fill='#2b3560'/>"
    for i, b in enumerate(basliklar): s += yazi((xs[i] + xs[i + 1]) / 2, y + bas_h / 2 + 4, b, boy - 1, C["sifir"], 700)
    y += bas_h
    for r in satirlar:
        h = sat_h
        for i, c in enumerate(r): s += hucre((xs[i] + xs[i + 1]) / 2, y + h / 2 - (2 if "/" in str(c) else 0), c, boy)
        s += f"<line x1='{x0}' y1='{y + h}' x2='{x0 + sum(gen)}' y2='{y + h}' stroke='{C['cizgi']}' stroke-width='1'/>"
        y += h
    for xx in xs[1:-1]: s += f"<line x1='{xx}' y1='{ust + (22 if baslik else 0)}' x2='{xx}' y2='{y}' stroke='{C['cizgi']}' stroke-width='1'/>"
    return s, y


def tablo_svg(basliklar, satirlar, gen, w=340, etiket="Tablo", **k):
    s, y = tablo(basliklar, satirlar, gen, w, **k)
    return svg(w, y + 10, s, etiket)


def iki_tablo(t1, t2, w=340, etiket="Tablo"):
    """t1, t2 = (basliklar, satirlar, gen, k) — üst üste iki tablo."""
    s1, y1 = tablo(t1[0], t1[1], t1[2], w, **(t1[3] if len(t1) > 3 else {}))
    s2, y2 = tablo(t2[0], t2[1], t2[2], w, ust=y1 + 14, **(t2[3] if len(t2) > 3 else {}))
    return svg(w, y2 + 10, s1 + s2, etiket)


def hesap_makinesi(ekran):
    s = (f"<rect x='120' y='14' width='200' height='190' rx='14' fill='#10162b' stroke='{C['cizgi']}' stroke-width='2'/>"
         f"<rect x='134' y='26' width='172' height='36' rx='6' fill='#22305e'/>" + yazi(298, 51, ekran, 17, C["yazi"], 700, "end"))
    tus = [["C", "√", "÷", "×"], ["7", "8", "9", "−"], ["4", "5", "6", "+"], ["1", "2", "3", ","], ["0", "", "=", ""]]
    for r, sat in enumerate(tus):
        for c, t in enumerate(sat):
            if not t: continue
            x, y = 136 + c * 43, 72 + r * 26
            ww = 80 if t == "=" else 36
            renk = "#2f9e44" if t == "=" else "#2b3560"
            s += f"<rect x='{x}' y='{y}' width='{ww}' height='21' rx='5' fill='{renk}'/>" + yazi(x + ww / 2, y + 15, t, 11)
    return svg(440, 218, s, f"Hesap makinesi ekranı: {ekran}")


def sayi_dogrusu_svg(a, b, bolme, isaret=None, etiket="Sayı doğrusu", alt=None, w=440):
    """a ile b (tam sayı) arası; her birim 'bolme' eş parça. isaret = (parça sırası a'dan, ad)."""
    x1, x2, y = 50, w - 50, 70
    s = f"<line x1='{x1 - 22}' y1='{y}' x2='{x2 + 22}' y2='{y}' stroke='{C['yazi']}' stroke-width='2'/>"
    s += f"<polygon points='{x1 - 30},{y} {x1 - 20},{y - 5} {x1 - 20},{y + 5}' fill='{C['yazi']}'/><polygon points='{x2 + 30},{y} {x2 + 20},{y - 5} {x2 + 20},{y + 5}' fill='{C['yazi']}'/>"
    n = (b - a) * bolme
    for i in range(n + 1):
        x = x1 + (x2 - x1) * i / n
        tam = i % bolme == 0
        s += f"<line x1='{x:.1f}' y1='{y - (11 if tam else 7)}' x2='{x:.1f}' y2='{y + (11 if tam else 7)}' stroke='{C['yazi']}' stroke-width='{2 if tam else 1.5}'/>"
        if tam:
            v = a + i // bolme
            t = f"−{abs(v)}" if v < 0 else (f"+{v}" if v > 0 else "0")
            s += yazi(x, y + 30, t, 14, renk_sayi(t) if v else C["sifir"], 700)
    if isaret:
        j, ad = isaret
        x = x1 + (x2 - x1) * j / n
        s += f"<circle cx='{x:.1f}' cy='{y}' r='6' fill='{C['sifir']}'/>" + yazi(x, y - 20, ad, 15, C["sifir"], 700)
    if alt: s += yazi(w / 2, y + 56, alt, 11, C["soluk"], 500)
    return svg(w, 140 if alt else 120, s, etiket)


def tahta_defter(tahta, defter, w=440):
    """Tahtada kesirler (virgüllü), defterde öğrencinin sıralaması (< ile)."""
    s = (f"<rect x='30' y='14' width='380' height='96' rx='8' fill='#1f4d3a' stroke='#8a6a3a' stroke-width='5'/>"
         + yazi(220, 36, "Aşağıdaki rasyonel sayıları küçükten büyüğe sıralayınız.", 11, C["tebesir"], 500))
    n = len(tahta)
    for i, t in enumerate(tahta): s += kesir(220 + (i - (n - 1) / 2) * 90, 66, t, 15, C["tebesir"])
    s += f"<rect x='60' y='124' width='320' height='72' rx='6' fill='#f5f1e6'/>"
    for k in range(4): s += f"<line x1='60' y1='{140 + k * 16}' x2='380' y2='{140 + k * 16}' stroke='#c9d6ea' stroke-width='1'/>"
    m = len(defter); xs = [220 + (i - (m - 1) / 2) * 100 for i in range(m)]
    for i, t in enumerate(defter):
        s += kesir(xs[i], 156, t, 15, "#1d4fa0")
        if i < m - 1: s += yazi((xs[i] + xs[i + 1]) / 2, 162, "&lt;", 17, "#1d4fa0", 700)
    s += yazi(220, 192, "Öğrencinin defteri", 10, "#6b7385", 500)
    return svg(w, 210, s, "Tahta ve öğrencinin defteri")


def tahta_kesir(sayilar, ust="", w=440):
    """Tabloda/tahtada yan yana kesirler (MEB 5. ve 7. soru gibi)."""
    s = yazi(w / 2, 28, ust, 12, C["soluk"], 500) if ust else ""
    n = len(sayilar)
    for i, t in enumerate(sayilar):
        x = w / 2 + (i - (n - 1) / 2) * min(100, (w - 60) / n)
        s += f"<rect x='{x - 40:.0f}' y='42' width='80' height='56' rx='10' fill='#2b3560'/>" + kesir(x, 66, t, 17)
    return svg(w, 112, s, "Rasyonel sayılar")


# ---------- Hatırla kartı çizimleri ----------
def h_altust():
    """Deniz seviyesi: üstü +, altı −."""
    s = (f"<rect x='16' y='70' width='408' height='72' rx='8' fill='#1d4f8f' fill-opacity='.55'/>"
         f"<line x1='16' y1='70' x2='424' y2='70' stroke='{C['sifir']}' stroke-width='2' stroke-dasharray='6 4'/>"
         + yazi(360, 64, "0 (deniz seviyesi)", 11, C["sifir"], 700)
         + f"<polygon points='70,68 110,22 150,68' fill='#5c677d'/>" + yazi(110, 16, "+5137 (üstü)", 12, C["pos"], 700)
         + f"<circle cx='250' cy='118' r='9' fill='{C['neg']}'/>" + yazi(250, 104, "−18 (altı)", 12, C["neg"], 700)
         + yazi(110, 100, "üstü, gelir, alacak → +", 11, C["pos"]) + yazi(110, 128, "altı, borç, kayıp → −", 11, C["neg"]))
    return svg(440, 152, s, "Deniz seviyesinin üstü pozitif, altı negatif")


def h_aralik():
    """Sıcaklık aralığı: en düşük ile en yüksek arası."""
    x = lambda v: 40 + (v + 50) * 6
    s = f"<line x1='30' y1='96' x2='420' y2='96' stroke='{C['yazi']}' stroke-width='2'/>"
    for v in range(-50, 21, 10):
        t = f"−{abs(v)}" if v < 0 else (f"+{v}" if v else "0")
        s += f"<line x1='{x(v)}' y1='90' x2='{x(v)}' y2='102' stroke='{C['yazi']}' stroke-width='1.5'/>" + yazi(x(v), 118, t, 11, renk_sayi(t) if v else C["sifir"], 700)
    s += f"<rect x='{x(-40)}' y='54' width='{x(10) - x(-40)}' height='14' rx='7' fill='{C['mor']}'/>" + yazi(x(-40) - 4, 65, "−40", 10, C["neg"], 700, "end") + yazi(x(10) + 4, 65, "+10", 10, C["pos"], 700, "start")
    s += f"<line x1='{x(-45)}' y1='26' x2='{x(-45)}' y2='96' stroke='{C['kirmizi']}' stroke-width='2' stroke-dasharray='4 3'/>" + yazi(x(-45), 20, "−45 dışarıda ✗", 11, C["kirmizi"], 700)
    s += f"<line x1='{x(-10)}' y1='34' x2='{x(-10)}' y2='96' stroke='{C['yesil']}' stroke-width='2' stroke-dasharray='4 3'/>" + yazi(x(-10), 28, "−10 içeride ✓", 11, C["yesil"], 700)
    return svg(440, 134, s, "En düşük ile en yüksek sıcaklık arasındaysa ✓")


def h_mutlak():
    x = lambda v: 220 + v * 15
    s = f"<line x1='30' y1='80' x2='410' y2='80' stroke='{C['yazi']}' stroke-width='2'/>"
    for v in (-11, 0, 11):
        t = f"−{abs(v)}" if v < 0 else (f"+{v}" if v else "0")
        s += f"<line x1='{x(v)}' y1='72' x2='{x(v)}' y2='88' stroke='{C['yazi']}' stroke-width='2'/>" + yazi(x(v), 108, t, 14, renk_sayi(t) if v else C["sifir"], 700)
    s += (f"<path d='M{x(0)} 66 Q{x(-5.5)} 30 {x(-11)} 66' fill='none' stroke='{C['neg']}' stroke-width='2.5'/>" + yazi(x(-5.5), 36, "11 birim", 12, C["neg"], 700)
          + f"<path d='M{x(0)} 66 Q{x(5.5)} 30 {x(11)} 66' fill='none' stroke='{C['pos']}' stroke-width='2.5'/>" + yazi(x(5.5), 36, "11 birim", 12, C["pos"], 700)
          + yazi(220, 134, "|−11| = |+11| = 11 · aradaki uzaklık 11 + 11 = 22", 12, C["sifir"], 700))
    return svg(440, 150, s, "Mutlak değer sıfıra uzaklıktır")


def h_kumeler():
    s = (f"<ellipse cx='220' cy='90' rx='200' ry='76' fill='{C['mor']}' fill-opacity='.18' stroke='{C['mor']}' stroke-width='2'/>"
         f"<ellipse cx='190' cy='96' rx='130' ry='54' fill='{C['neg']}' fill-opacity='.18' stroke='{C['neg']}' stroke-width='2'/>"
         f"<ellipse cx='165' cy='102' rx='62' ry='32' fill='{C['pos']}' fill-opacity='.22' stroke='{C['pos']}' stroke-width='2'/>"
         + yazi(370, 40, "Rasyonel", 13, C["mor"], 700) + kesir(370, 66, "21/4", 12, C["mor"]) + yazi(370, 108, "−1,8", 12, C["mor"])
         + yazi(268, 70, "Tam", 13, C["neg"], 700) + yazi(275, 96, "−5", 13, C["neg"]) + yazi(275, 120, "−7/7=−1", 11, C["neg"])
         + yazi(165, 94, "Doğal", 12, C["pos"], 700) + yazi(165, 114, "0  3  12/4=3", 11, C["pos"])
         + yazi(220, 182, "3/0 → tanımsız (hiçbir kümede değil)", 11, C["kirmizi"], 700))
    return svg(440, 196, s, "Doğal sayılar tam sayıların, tam sayılar rasyonel sayıların içinde")


def h_sonlu():
    s = (f"<rect x='20' y='16' width='400' height='34' rx='8' fill='#2b3560'/>" + yazi(220, 38, "1) Sadeleştir  →  2) Paydayı çarpanlara ayır", 13, C["yazi"], 700)
         + f"<rect x='20' y='62' width='190' height='70' rx='10' fill='{C['yesil']}' fill-opacity='.18' stroke='{C['yesil']}' stroke-width='2'/>"
         + yazi(115, 84, "Yalnız 2 ve 5", 13, C["yesil"], 700) + yazi(115, 104, "20 = 2 · 2 · 5", 12) + yazi(115, 124, "SONLU", 13, C["yesil"], 700)
         + f"<rect x='230' y='62' width='190' height='70' rx='10' fill='{C['kirmizi']}' fill-opacity='.15' stroke='{C['kirmizi']}' stroke-width='2'/>"
         + yazi(325, 84, "3, 7, 11… var", 13, C["kirmizi"], 700) + yazi(325, 104, "18 = 2 · 3 · 3", 12) + yazi(325, 124, "DEVİRLİ", 13, C["kirmizi"], 700))
    return svg(440, 146, s, "Paydada yalnız 2 ve 5 varsa sonlu, başka asal çarpan varsa devirli")


def h_devir():
    s = (yazi(92, 62, "1,2", 22, C["yazi"], 700, "end") + yazi(100, 62, "3", 22, C["sifir"], 700)
         + f"<line x1='93' y1='40' x2='107' y2='40' stroke='{C['sifir']}' stroke-width='2.5'/>" + yazi(140, 62, "=", 22)
         + yazi(230, 50, "123 − 12", 18, C["yazi"], 700) + f"<line x1='180' y1='58' x2='280' y2='58' stroke='{C['yazi']}' stroke-width='2'/>" + yazi(230, 82, "90", 18, C["yazi"], 700)
         + yazi(300, 62, "=", 22) + kesir(345, 60, "111/90", 18) + yazi(390, 62, "=", 22) + kesir(418, 60, "37/30", 15, C["yesil"])
         + yazi(230, 112, "Pay: hepsi − devretmeyen kısım (123 − 12)", 11, C["soluk"], 500)
         + yazi(230, 130, "Payda: devreden basamak kadar 9, devretmeyen ondalık kadar 0 → 90", 11, C["soluk"], 500))
    return svg(440, 146, s, "Devirli ondalık gösterimi kesre çevirme")


def h_sirala():
    x = lambda v: 60 + (v + 3) * 85
    s = f"<line x1='30' y1='80' x2='410' y2='80' stroke='{C['yazi']}' stroke-width='2'/><polygon points='414,80 404,75 404,85' fill='{C['yazi']}'/>"
    for v in range(-3, 2):
        t = f"−{abs(v)}" if v < 0 else (f"+{v}" if v else "0")
        s += f"<line x1='{x(v)}' y1='72' x2='{x(v)}' y2='88' stroke='{C['yazi']}' stroke-width='2'/>" + yazi(x(v), 108, t, 13, renk_sayi(t) if v else C["sifir"], 700)
    for v, t in ((-7 / 3, "−7/3"), (-5 / 6, "−5/6"), (-2 / 3, "−2/3"), (.5, "1/2")):
        dx = -22 if t == "−5/6" else 22 if t == "−2/3" else 0
        s += f"<circle cx='{x(v):.1f}' cy='80' r='5' fill='{C['sifir']}'/>" + kesir(x(v) + dx, 40, t, 12)
    s += yazi(220, 134, "Sola gittikçe küçülür · negatiflerde mutlak değeri büyük olan küçük", 11, C["soluk"], 500)
    return svg(440, 146, s, "Sayı doğrusunda soldaki sayı daha küçüktür")


# =====================================================================
# 2. yazılı (d1y2): prizma, açınım, su kabı, çizgi grafiği. Renk kodu: ön/arka = turuncu, yan = mavi, alt/üst = altın.
# =====================================================================
def _kutu(x, y, g, h, d, su=None, ust=True, kesik=False):
    """Eğik kutu: (x, y) ön yüzün sol üst köşesi, g genişlik, h yükseklik, d derinlik (px). su: su yüksekliği (px)."""
    e, k = d * .7, d * .5
    s = (f"<polygon points='{x + g},{y} {x + g + e:.1f},{y - k:.1f} {x + g + e:.1f},{y + h - k:.1f} {x + g},{y + h}' fill='{C['neg']}' fill-opacity='.45' stroke='{C['yazi']}' stroke-width='1.6'/>"
         f"<polygon points='{x},{y} {x + e:.1f},{y - k:.1f} {x + g + e:.1f},{y - k:.1f} {x + g},{y}' fill='{C['sifir']}' fill-opacity='{.5 if ust else .06}' stroke='{C['yazi']}' stroke-width='1.6'/>"
         f"<rect x='{x}' y='{y}' width='{g}' height='{h}' fill='{C['pos']}' fill-opacity='{.5 if su is None else .1}' stroke='{C['yazi']}' stroke-width='1.6'/>")
    if su is not None: s += f"<rect x='{x + 1}' y='{y + h - su}' width='{g - 2}' height='{su - 1}' fill='#3b82f6' fill-opacity='.6'/>"
    if kesik: s += f"<path d='M{x} {y + h / 2} H{x + g} l{e:.1f} {-k:.1f}' fill='none' stroke='{C['kirmizi']}' stroke-width='2.4' stroke-dasharray='6 4'/>"
    return s


def kutu_svg(a, b, c, g=150, h=80, d=70, etiket="Dikdörtgenler prizması", su=None, ust=True, kesik=False, su_yazi=None, alt=None):
    """a: ön alt ayrıt, b: derinlik, c: yükseklik etiketi (yazı)."""
    e, k = d * .7, d * .5
    x, y = (340 - g - e) / 2, 16 + k
    s = _kutu(x, y, g, h, d, su, ust, kesik)
    s += (yazi(x + g / 2, y + h + 18, a, 13, C["pos"], 700) + yazi(round(x + g + e / 2 + 8, 1), round(y + h - k / 2 + 15, 1), b, 13, C["neg"], 700, "start")
          + yazi(x - 8, y + h / 2 + 4, c, 13, C["sifir"], 700, "end"))
    if su_yazi: s += yazi(x + g / 2, y + h - su / 2 + 5, su_yazi, 12, C["yazi"], 700)
    if alt: s += yazi(170, y + h + 40, alt, 11, C["soluk"], 500)
    return svg(340, round(y + h + (50 if alt else 30)), s, etiket)


def iki_kup_svg(ayrit, etiket="İki eş küp", b=70, d=50):
    s = ""
    for x in (40, 195): s += _kutu(x, 40, b, b, d) + yazi(x + b / 2, 40 + b + 18, ayrit, 13, C["pos"], 700)
    return svg(340, 142, s, etiket)


def acinim(x, y, a, b, c, ya="", yb="", yc="", ad=True):
    """Haç açınımı. a: genişlik, b: derinlik, c: yükseklik (px). Sıra (yukarıdan): arka, üst, ön, alt; ön yüzün yanlarında yan yüzler."""
    renk = {"o": C["pos"], "u": C["sifir"], "y": C["neg"]}
    p = [(x + c, y, a, c, "o", "arka"), (x + c, y + c, a, b, "u", "üst"), (x + c, y + c + b, a, c, "o", "ön"), (x + c, y + 2 * c + b, a, b, "u", "alt"),
         (x, y + c, c, b, "y", "yan"), (x + c + a, y + c, c, b, "y", "yan")]
    s = ""
    for X, Yy, g, h, r, t in p:
        s += f"<rect x='{X}' y='{Yy}' width='{g}' height='{h}' fill='{renk[r]}' fill-opacity='.45' stroke='{C['yazi']}' stroke-width='1.5'/>"
        if ad: s += yazi(X + g / 2, Yy + h / 2 + 4, t, 11)
    if ya: s += yazi(x + c + a / 2, y + 2 * (b + c) + 15, ya, 12, C["pos"], 700)
    if yb: s += yazi(x - 6, y + c + b / 2 + 4, yb, 12, C["neg"], 700, "end")
    if yc: s += yazi(x + c - 6, y + c / 2 + 4, yc, 12, C["sifir"], 700, "end")
    return s


def acinim_svg(a, b, c, ya, yb, yc, etiket="Prizmanın açınımı", ad=True):
    g = a + 2 * c
    return svg(340, 2 * (b + c) + 32, acinim((340 - g) / 2, 8, a, b, c, ya, yb, yc, ad), etiket)


def cizgi_grafik(xs, ys, alt, ust, adim, x_ad="", y_ad="", baslik="", w=340, etiket="Çizgi grafiği"):
    """xs: yatay etiketler, ys: değerler; dikey eksen alt–ust, adim aralıklı çizgiler. Değerler noktanın üstünde yazar."""
    x0, x1, y0, y1 = 44, w - 22, 178, 46
    X = lambda i: x0 + 24 + (x1 - x0 - 44) * i / max(1, len(xs) - 1)
    Yy = lambda v: y0 - (y0 - y1) * (v - alt) / (ust - alt)
    s = yazi(w / 2, 16, baslik, 12, C["yazi"], 700) + yazi(x0 - 30, 34, y_ad, 11, C["soluk"], 500, "start")
    v = alt
    while v <= ust:
        s += f"<line x1='{x0}' y1='{Yy(v):.1f}' x2='{x1}' y2='{Yy(v):.1f}' stroke='{C['cizgi']}' stroke-width='.8'/>" + yazi(x0 - 6, round(Yy(v) + 4, 1), v, 11, C["soluk"], 500, "end"); v += adim
    s += f"<path d='M{x0} {y1 - 6} V{y0} H{x1}' fill='none' stroke='{C['yazi']}' stroke-width='1.6'/>"
    s += "<polyline points='" + " ".join(f"{X(i):.1f},{Yy(q):.1f}" for i, q in enumerate(ys)) + f"' fill='none' stroke='{C['pos']}' stroke-width='2.6'/>"
    for i, q in enumerate(ys):
        s += f"<circle cx='{X(i):.1f}' cy='{Yy(q):.1f}' r='4' fill='{C['sifir']}'/>" + yazi(round(X(i), 1), round(Yy(q) - 9, 1), str(q).replace(".", ","), 12, C["yazi"], 700) + yazi(round(X(i), 1), y0 + 17, xs[i], 11)
    s += yazi(x1, y0 + 34, x_ad, 11, C["soluk"], 500, "end")
    return svg(w, 220, s, etiket)


def dereceli_svg(once, sonra, cisim="taş", ust=1000, etiket="Dereceli kap"):
    """Aynı dereceli kap, cisim atılmadan önce ve sonra (mL)."""
    s = ""
    for x, v, ad in ((50, once, "önce"), (210, sonra, f"{cisim} atılınca")):
        h = lambda q: 150 - 120 * q / ust
        s += f"<path d='M{x} 24 V150 H{x + 80} V24' fill='none' stroke='{C['yazi']}' stroke-width='2'/><rect x='{x + 1}' y='{h(v):.1f}' width='78' height='{149 - h(v):.1f}' fill='#3b82f6' fill-opacity='.55'/>"
        for q in range(ust // 10, ust + 1, ust // 10):
            s += f"<line x1='{x}' y1='{h(q):.1f}' x2='{x + (16 if q % (ust // 2) == 0 else 9)}' y2='{h(q):.1f}' stroke='{C['yazi']}' stroke-width='1.2'/>"
        if ad != "önce": s += f"<path d='M{x + 28} 148 q-4 -20 14 -22 q20 -2 20 12 q2 8 -4 10 z' fill='{C['soluk']}'/>"
        s += yazi(x + 88, round(h(v) + 4, 1), f"{v} mL", 12, C["sifir"], 700, "start") + yazi(x + 40, 170, ad, 12, C["soluk"], 500)
    return svg(340, 182, s, etiket)


# ---------- Hatırla kartı çizimleri (d1y2) ----------
def h_acinim():
    s = acinim(24, 10, 62, 40, 30, ad=False) + yazi(85, 172, "3 çift eş yüz", 12, C["soluk"], 600)
    for i, (r, t) in enumerate(((C["pos"], "ön + arka = 2 · a · c"), (C["sifir"], "alt + üst = 2 · a · b"), (C["neg"], "yan + yan = 2 · b · c"))):
        s += f"<rect x='180' y='{22 + i * 28}' width='14' height='14' rx='3' fill='{r}'/>" + yazi(202, 34 + i * 28, t, 13, r, 700, "start")
    s += f"<rect x='174' y='112' width='246' height='34' rx='8' fill='#2b3560'/>" + yazi(297, 134, "A = 2 · (a·b + a·c + b·c)", 15, C["yazi"], 700)
    return svg(440, 184, s, "Açınım ve yüzey alanı bağıntısı")


def h_kesme():
    s = _kutu(44, 44, 60, 110, 44, kesik=True) + yazi(74, 174, "1 blok", 12, C["soluk"]) + yazi(172, 104, "→", 24)
    s += _kutu(210, 74, 60, 55, 44) + _kutu(330, 74, 60, 55, 44)
    s += yazi(300, 152, "Kesilen yerde 2 yeni yüz açılır.", 12, C["kirmizi"], 700) + yazi(300, 172, "Yüzey alanı artar, hacim aynı kalır.", 12, C["yazi"], 700)
    return svg(440, 186, s, "Kesilen blokta iki yeni yüz oluşur")


def h_katman():
    s, b = "", 22
    for kat in range(3):
        y = 122 - kat * 30
        for i in range(5):
            s += f"<rect x='{40 + i * b}' y='{y}' width='{b}' height='{b}' fill='{C['pos']}' fill-opacity='{.35 + .15 * kat}' stroke='{C['yazi']}' stroke-width='1.2'/>"
            for j in range(2):
                X, Yy = 40 + i * b + j * 7, y - j * 5
                s += f"<polygon points='{X},{Yy} {X + 7},{Yy - 5} {X + 7 + b},{Yy - 5} {X + b},{Yy}' fill='{C['sifir']}' fill-opacity='.4' stroke='{C['yazi']}' stroke-width='.8'/>"
        s += yazi(178, y + 16, f"{kat + 1}. katman", 11, C["soluk"], 500, "start")
    s += (yazi(340, 52, "1 katman: 5 · 2 = 10 küp", 13, C["pos"], 700) + yazi(340, 78, "3 katman: 10 · 3 = 30 br³", 13, C["sifir"], 700)
          + f"<rect x='246' y='98' width='186' height='46' rx='8' fill='#2b3560'/>" + yazi(339, 117, "Hacim =", 12, C["soluk"]) + yazi(339, 136, "taban alanı · yükseklik", 14, C["yazi"], 700))
    return svg(440, 160, s, "Katman katman hacim: taban alanı çarpı yükseklik")


def h_birim():
    s = ""
    for i, t in enumerate(("m³", "dm³", "cm³", "mm³")):
        x, y = 24 + i * 100, 24 + i * 22
        s += f"<rect x='{x}' y='{y}' width='64' height='32' rx='8' fill='#2b3560' stroke='{C['sifir']}' stroke-width='1.5'/>" + yazi(x + 32, y + 21, t, 15, C["yazi"], 700)
        if i < 3: s += yazi(x + 84, y + 14, "×1000", 11, C["pos"], 700) + yazi(x + 80, y + 46, "→", 14, C["pos"])
    s += (f"<rect x='24' y='134' width='392' height='58' rx='10' fill='{C['neg']}' fill-opacity='.18' stroke='{C['neg']}' stroke-width='1.5'/>"
          + yazi(220, 157, "Sıvı köprüsü: 1 dm³ = 1 L     1 cm³ = 1 mL", 14, C["neg"], 700) + yazi(220, 180, "1 L = 10 dL = 100 cL = 1000 mL", 13))
    s += yazi(24, 112, "Geri dönerken : 1000", 12, C["soluk"], 600, "start")
    return svg(440, 204, s, "Hacim birimleri ve sıvı birimleri arasındaki köprü")


def h_problem():
    s = (_kutu(30, 40, 90, 60, 40) + yazi(85, 122, "KAPLA", 14, C["pos"], 700) + yazi(85, 140, "yüzey alanı, cm²", 12) + yazi(85, 157, "kumaş, boya, kâğıt", 11, C["soluk"], 500)
         + _kutu(170, 40, 90, 60, 40, su=40, ust=False) + yazi(225, 122, "DOLDUR", 14, C["neg"], 700) + yazi(225, 140, "hacim, cm³ ya da L", 12) + yazi(225, 157, "su, kum, kutu", 11, C["soluk"], 500)
         + yazi(364, 34, "Kaç tane sığar?", 12, C["sifir"], 700) + yazi(364, 52, "büyük : küçük", 13) + yazi(364, 84, "Su ne kadar yükselir?", 12, C["sifir"], 700)
         + yazi(364, 102, "hacim : taban alanı", 13) + yazi(364, 134, "Kaç TL?", 12, C["sifir"], 700) + yazi(364, 152, "alan · fiyat", 13))
    return svg(440, 170, s, "Kaplamak yüzey alanı, doldurmak hacim")


def h_veri():
    s = ""
    for i, (t, a) in enumerate((("1 Sor", "araştırma sorusu"), ("2 Topla", "anket, ölçme"), ("3 Analiz et", "grafik, özet"), ("4 Yorumla", "karar ver"))):
        x = 12 + i * 106
        s += f"<rect x='{x}' y='10' width='98' height='44' rx='9' fill='#2b3560'/>" + yazi(x + 49, 29, t, 13, C["sifir"], 700) + yazi(x + 49, 46, a, 11, C["soluk"], 500)
    s += (f"<ellipse cx='112' cy='116' rx='98' ry='46' fill='{C['mor']}' fill-opacity='.18' stroke='{C['mor']}' stroke-width='2'/>" + yazi(112, 86, "Evren: herkes", 12, C["mor"], 700)
          + f"<ellipse cx='112' cy='126' rx='56' ry='24' fill='{C['pos']}' fill-opacity='.25' stroke='{C['pos']}' stroke-width='2'/>" + yazi(112, 124, "Örneklem:", 11, C["pos"], 700) + yazi(112, 138, "seçilen grup", 11, C["pos"], 700))
    s += (f"<rect x='226' y='68' width='202' height='44' rx='9' fill='{C['yesil']}' fill-opacity='.16'/>" + yazi(327, 86, "Sayılır → kesikli", 13, C["yesil"], 700) + yazi(327, 103, "kardeş, kitap sayısı", 11)
          + f"<rect x='226' y='118' width='202' height='44' rx='9' fill='{C['neg']}' fill-opacity='.18'/>" + yazi(327, 136, "Ölçülür → sürekli", 13, C["neg"], 700) + yazi(327, 153, "boy, süre, sıcaklık", 11))
    return svg(440, 172, s, "Araştırmanın 4 adımı, evren ve örneklem, kesikli ve sürekli veri")


def h_yayilim():
    s = ""
    for y, ad, vs, r, t in ((44, "Yasemin", (15, 16, 17, 18, 19), C["yesil"], "açıklık 19 − 15 = 4 → istikrarlı"), (104, "Selma", (5, 13, 17, 18, 32), C["kirmizi"], "açıklık 32 − 5 = 27 → dalgalı")):
        X = lambda v: 84 + (v - 5) * 12
        s += yazi(10, y + 5, ad, 13, r, 700, "start") + f"<line x1='78' y1='{y}' x2='420' y2='{y}' stroke='{C['cizgi']}' stroke-width='2'/>"
        s += f"<rect x='{X(vs[0])}' y='{y - 5}' width='{X(vs[-1]) - X(vs[0])}' height='10' rx='5' fill='{r}' fill-opacity='.4'/>"
        for v in vs: s += f"<circle cx='{X(v)}' cy='{y}' r='5' fill='{r}'/>"
        s += yazi(X(vs[0]) - (0 if ad == "Selma" else 4), y - 12, vs[0], 11) + yazi(X(vs[-1]) + (0 if ad == "Selma" else 4), y - 12, vs[-1], 11) + yazi(238, y + 26, t, 12, r, 700, "start")
    s += f"<line x1='228' y1='20' x2='228' y2='112' stroke='{C['sifir']}' stroke-width='2' stroke-dasharray='5 4'/>" + yazi(228, 14, "ikisinin de ortalaması 17", 12, C["sifir"], 700)
    return svg(440, 142, s, "Ortalamalar aynı, yayılımlar farklı")


# ---------- MEB örnek soruları (d1y2, "Yazılıya Hazırlanıyorum" 2. yazılı): kareli açınımlar, sütun grafikleri ----------
def _kareli(x, y, sut, sat, k, yuzler, ad=None):
    """Kareli zeminde açınım. yuzler: {harf: (sütun, satır, genişlik, yükseklik)} (kare sayısı)."""
    s = yazi(x + sut * k / 2, y - 6, ad, 12, C["sifir"], 700) if ad else ""
    s += "".join(f"<path d='M{x + i * k} {y} v{sat * k}' stroke='{C['cizgi']}' stroke-width='.7'/>" for i in range(sut + 1)) + "".join(f"<path d='M{x} {y + i * k} h{sut * k}' stroke='{C['cizgi']}' stroke-width='.7'/>" for i in range(sat + 1))
    for h, (a, b, g, yk) in yuzler.items():
        s += f"<rect x='{x + a * k}' y='{y + b * k}' width='{g * k}' height='{yk * k}' fill='{C['pos']}' fill-opacity='.55' stroke='{C['yazi']}' stroke-width='1.4'/>" + (yazi(x + (a + g / 2) * k, round(y + (b + yk / 2) * k + 4, 1), h, 11, C["yazi"], 700) if h.strip() else "")
    return s


ACINIM_MEB5 = [   # MEB 5. sorudaki altı çizim, kare kare aynı
    {"C": (2, 1, 1, 3), "A": (3, 1, 5, 3), "B": (3, 4, 5, 1), "D": (3, 5, 5, 3), "E": (8, 5, 2, 3), "F": (3, 8, 5, 1)},
    {"A": (4, 1, 5, 3), "B": (4, 4, 5, 1), "C": (3, 5, 1, 3), "D": (4, 5, 5, 3), "E": (9, 5, 1, 3), "F": (4, 8, 5, 1)},
    {"A": (2, 3, 5, 1), "B": (1, 4, 1, 3), "C": (2, 4, 5, 3), "D": (7, 4, 1, 3), "E": (8, 4, 5, 3), "F": (8, 3, 5, 1)},
    {"A": (5, 1, 5, 3), "B": (5, 4, 5, 1), "C": (10, 4, 3, 1), "D": (5, 5, 5, 3), "E": (2, 8, 3, 1), "F": (5, 8, 5, 1)},
    {"A": (4, 1, 5, 1), "B": (4, 2, 5, 3), "C": (3, 5, 1, 3), "D": (4, 5, 5, 3), "E": (9, 5, 1, 3), "F": (4, 8, 5, 1)},
    {"A": (8, 2, 5, 1), "B": (1, 3, 1, 3), "C": (2, 3, 5, 3), "D": (7, 3, 1, 3), "E": (8, 3, 5, 3), "F": (2, 6, 5, 1)}]


def alti_acinim_svg(k=10):
    s = "".join(_kareli(10 + (i % 2) * (14 * k + 12), 22 + (i // 2) * (10 * k + 26), 14, 10, k, a, f"{i + 1}. açınım") for i, a in enumerate(ACINIM_MEB5))
    return svg(340, 22 + 3 * (10 * k + 26), s, "Zımba teli kutusu için altı açınım çizimi")


def kareli_acinim_svg(a, b, c, k=12, etiket="Kareli zeminde açınım"):
    """Örnek çözüm: a·b·c kutusunun haç açınımı; yüzlerin içinde kenarları yazar (b: derinlik, c: yükseklik)."""
    y = {f"{a}·{c}": (c + 1, 1, a, c), f"{a}·{b}": (c + 1, 1 + c, a, b), f"{a}·{c} ": (c + 1, 1 + c + b, a, c), f"{a}·{b} ": (c + 1, 1 + 2 * c + b, a, b), f"{b}·{c}": (1, 1 + c, c, b), f"{b}·{c} ": (1 + c + a, 1 + c, c, b)}
    w, h = a + 2 * c + 2, 2 * (b + c) + 2
    return svg(340, h * k + 12, _kareli((340 - w * k) / 2, 6, w, h, k, y), etiket)


def _sutun(xs, ys, ust, adim, baslik, y_ad, x_ad="", ort=None, sapma=None, w=340, renk=None):
    """Sütun grafiği (iç çizim, yükseklik 214). ort/sapma: ortalama çizgisi ve mavi sapma bölgesi; değerleri üstte yazar."""
    x0, x1, y0, y1 = 40, w - 14, 184, 62; Yy = lambda v: round(y0 - (y0 - y1) * v / ust, 1); n = len(xs); adimx = (x1 - x0) / n
    s = yazi(w / 2, 16, baslik, 12, C["yazi"], 700) + yazi(8, 50 if ort else 40, y_ad, 11, C["soluk"], 500, "start")
    if ort is not None: s += yazi(w / 2, 34, f"Aritmetik ortalama = {str(ort).replace('.', ',')}   ·   Ortalama mutlak sapma = {str(sapma).replace('.', ',')}", 11.5, C["sifir"], 700)
    for v in range(0, ust + 1, adim): s += f"<path d='M{x0} {Yy(v)} H{x1}' stroke='{C['cizgi']}' stroke-width='.8'/>" + yazi(x0 - 5, Yy(v) + 4, v, 11, C["soluk"], 500, "end")
    for i, v in enumerate(ys):
        x = x0 + adimx * i + adimx * .2
        s += f"<rect x='{x:.1f}' y='{Yy(v)}' width='{adimx * .6:.1f}' height='{round(y0 - Yy(v), 1)}' fill='{renk or C['pos']}' fill-opacity='.75' stroke='{C['yazi']}' stroke-width='1'/>"
        s += yazi(round(x + adimx * .3, 1), (y0 - 7) if v * 3 > ust else Yy(v) - 5, str(v).replace(".", ","), 12.5, C["yazi"], 700) + yazi(round(x + adimx * .3, 1), y0 + 15, xs[i], 11)
    if ort is not None:
        s += f"<rect x='{x0}' y='{Yy(ort + sapma)}' width='{x1 - x0}' height='{round(Yy(ort - sapma) - Yy(ort + sapma), 1)}' fill='{C['neg']}' fill-opacity='.35'/><path d='M{x0} {Yy(ort)} H{x1}' stroke='{C['neg']}' stroke-width='2.4'/>"
    return s + f"<path d='M{x0} {y1 - 8} V{y0} H{x1}' fill='none' stroke='{C['yazi']}' stroke-width='1.6'/>" + (yazi(x1, y0 + 30, x_ad, 11, C["soluk"], 500, "end") if x_ad else "")


def sutun_svg(*a, etiket="Sütun grafiği", **k): return svg(340, 222, _sutun(*a, **k), etiket)
def iki_sutun_svg(g1, g2, etiket="İki sütun grafiği", alt=None):
    return svg(340, 436 if alt else 420, _sutun(**g1) + f"<g transform='translate(0 212)'>{_sutun(**g2)}</g>" + (yazi(170, 426, alt, 10.5, C["soluk"], 500) if alt else ""), etiket)


def h_ortanca():
    s, L = "", (2, 2, 3, 5, 9)
    s += yazi(150, 22, "1) Küçükten büyüğe sırala", 13, C["sifir"], 700)
    for i, v in enumerate(L):
        x = 26 + i * 52; r = C["yesil"] if i == 2 else "#2b3560"
        s += f"<rect x='{x}' y='36' width='42' height='38' rx='8' fill='{r}' fill-opacity='{.9 if i == 2 else 1}' stroke='{C['yazi']}' stroke-width='1.4'/>" + yazi(x + 21, 61, v, 18, "#10162b" if i == 2 else C["yazi"], 700)
    s += yazi(151, 96, "↑ ortadaki: ortanca = 3", 13, C["yesil"], 700)
    s += f"<path d='M26 112 H120' stroke='{C['pos']}' stroke-width='3'/>" + yazi(73, 130, "2 iki kez", 11, C["pos"], 600) + yazi(73, 146, "tepe değer = 2", 13, C["pos"], 700)
    s += yazi(228, 130, "9 − 2 = 7", 11, C["kirmizi"], 600) + yazi(228, 146, "açıklık = 7", 13, C["kirmizi"], 700)
    s += f"<rect x='300' y='30' width='130' height='108' rx='10' fill='{C['neg']}' fill-opacity='.18' stroke='{C['neg']}' stroke-width='1.5'/>" + "".join(yazi(365, 54 + i * 19, t, 12, r, 700) for i, (t, r) in enumerate((("Ortada iki sayı", C["neg"]), ("varsa:", C["neg"]), ("topla, 2'ye böl", C["yazi"]), ("3 ve 4 →", C["soluk"]), ("7 : 2 = 3,5", C["yazi"]))))
    return svg(440, 158, s, "Sırala, ortadaki ortanca, en çok tekrar eden tepe değer, en büyük eksi en küçük açıklık")


def h_evren():
    kisi = lambda x, y, r: f"<circle cx='{x}' cy='{y - 9}' r='5.5' fill='{r}'/><path d='M{x - 8} {y + 9} q0 -12 8 -12 q8 0 8 12 z' fill='{r}'/>"
    s = f"<rect x='16' y='14' width='236' height='116' rx='14' fill='{C['mor']}' fill-opacity='.16' stroke='{C['mor']}' stroke-width='2.5'/>"
    for i in range(24):
        x, y = 42 + (i % 8) * 26, 42 + (i // 8) * 34; sec = i in (2, 13, 19)
        s += kisi(x, y, C["pos"] if sec else C["soluk"]) + (f"<circle cx='{x}' cy='{y - 1}' r='15' fill='none' stroke='{C['pos']}' stroke-width='2.5'/>" if sec else "")
    s += yazi(346, 46, "Evren: hepsi", 16, C["mor"], 700) + yazi(346, 66, "24 kişi", 12) + yazi(346, 100, "Örneklem: seçilenler", 15, C["pos"], 700) + yazi(346, 120, "3 kişi", 12)
    return svg(440, 144, s, "24 kişilik grubun hepsi evren, seçilen 3 kişi örneklem")
