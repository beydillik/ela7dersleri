# Sosyal u3k2 — Fetih, İskân ve İstimalet Politikaları · İzle verisi (kitap s. 93–95)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu; metin "[s. 93]"–"[s. 95]" arası):
#   s. 94: gaza ve cihat anlayışı; planlı ve düzenli fetihler → devlet politikası; coğrafi konumun avantajları, batı yönünde ilerleme,
#          zayıflayan Doğu Roma ve "Balkanlar olarak bilinen Avrupa kıtasının güneydoğusu"; Türkmenler ve esnaf teşkilatı Ahiler → askerî güç ve düzen;
#          toprak güvenliği, ticaret yolları → ekonomik kazanç. İskân: fetihlerle yetinilmedi, kalıcı düzen; Anadolu'dan getirilen Türk-Müslüman
#          topluluklar; Türkleşme ve İslamlaşma; cami, köprü, medrese, han, yol → halkın yaşamı kolaylaştı, hâkimiyet pekişti; amaçlar listesi.
#   s. 95: Osmanlı öncesi Rumeli ve Balkanlar (farklı din ve milletler; çoğunluk Hristiyan, mezhep çatışmaları; güçlü merkezî otorite yok,
#          yerel yöneticilerin baskısı; istikrarsızlık Osmanlı'nın ilerlemesini kolaylaştırdı); istimalet (halkla barış ve düzen; gayrimüslim
#          halka ılımlı davranma, haklarına saygı, koruma; fetih öncesi alıştırma, fetih sonrası adaletli ve anlayışlı yönetim; amaçlar);
#          derviş ve abdallar (güven, yönetimin benimsenmesi, Türk kültürü ve İslamiyet'i tanıtma, huzur ve güven, bağlılık).
# Bilerek alınmayanlar (test soruları ya da etkinlik): Kaynak B (Şentürk), Kaynak C (Saroz), "Sizce / Düşüncelerinizi açıklayınız" soruları, görseller.
# Kitap dışı basitleştirmeler:
#   Harita sadeleştirilmiş, sınırlar kabaca ("kabaca gösteriyoruz"). Kırım yalnız dokunma sorusunda çeldirici bölge olarak çizilir (ad etiketi).
#   "İskân, halkı yeni fethedilen yerlere yerleştirmektir" — konunun kavram kartındaki tanım. Göç okları, kervan, çadır, esnaf tezgâhı,
#   kalkan ve kalp simgeleri, yerel yönetici, asker ve tüccar figürleri yalnız resimde; figürler yüzsüz simge.
#   "İskân ve istimalet birlikte kalıcı olmayı sağladı" kitapta tek cümle değil: iskânın "kalıcı hâkimiyet" amacı (s. 94) ile istimaletin
#   "iskân politikasının yanı sıra" uygulanmasından (s. 95) çıkarıldı. İstimaletin amaçları (s. 95 listesi) "amaçlandı" diye anlatılır.

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})

PB = gorunum(18, 38, 46.5, 36.2, 0, 400, 24, 300)
_osm = [(21.0, 42.0), (21.2, 42.9), (22.8, 43.4), (25.5, 43.4), (27.7, 42.7), (28.3, 41.6), (28.2, 41.07), (27.5, 40.97), (27.1, 40.6), (26.67, 40.41),
        (26.2, 40.05), (26.1, 40.6), (25.0, 40.95), (24.0, 40.8), (22.9, 40.55), (22.0, 40.4), (21.0, 40.9)]
_osm_a = [(26.2, 39.4), (26.4, 40.12), (27.3, 40.4), (28.6, 40.4), (29.1, 40.43), (29.5, 40.7), (29.95, 40.85), (30.6, 41.0), (31.8, 41.2), (33.2, 40.6),
          (33.3, 39.5), (31.6, 38.7), (31.2, 37.6), (30.1, 37.6), (29.4, 38.6), (28.3, 39.1), (27.0, 39.0)]
_r_balkan = [(19.4, 40.0), (19.4, 41.8), (18.6, 42.6), (18.0, 43.2), (18.0, 45.0), (21.5, 44.75), (23.0, 43.8), (25.0, 43.65), (27.0, 44.0), (28.6, 44.0),
             (28.3, 41.6), (28.2, 41.07), (26.2, 40.05), (26.1, 40.6), (24.0, 40.8), (22.9, 40.4), (22.6, 39.5), (21.0, 39.0)]
_r_anadolu = [(26.2, 39.4), (26.4, 40.1), (29.95, 40.85), (31.5, 41.2), (35.0, 42.0), (36.5, 41.3), (37.2, 38.5), (36.0, 37.0), (32.0, 36.5), (29.0, 36.6), (27.3, 37.3)]
_r_kirim = [(32.5, 45.4), (33.5, 44.6), (34.5, 44.5), (36.5, 45.2), (35.5, 46.0), (33.8, 46.2)]


def cadir(x, y, s=1.0):
    return (f"<g transform='translate({x:.1f} {y:.1f}) scale({s})'><path d='M-10,6 L0,-9 L10,6 Z' fill='#e9dcb5' stroke='#1b2340' stroke-width='1.2'/>"
            "<path d='M-2,6 L0,-1 L2,6 Z' fill='#7e5a10'/><path d='M0,-9 L0,-13' stroke='#1b2340' stroke-width='1.2'/></g>")


def tezgah(x, y, s=1.0):
    """Esnaf tezgâhı ve çekiç (Ahi: esnaf teşkilatı)."""
    return (f"<g transform='translate({x:.1f} {y:.1f}) scale({s})'><rect x='-11' y='-2' width='22' height='9' rx='1.5' fill='#9c5b2e' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-12,-2 L-8,-9 L8,-9 L12,-2 Z' fill='#c0563a' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-3,-6 L4,1' stroke='#3d2b1f' stroke-width='2' stroke-linecap='round'/><rect x='-6' y='-9' width='6' height='4' rx='1' fill='#7d8bb8' transform='rotate(45 -3 -7)'/></g>")


def yapi(x, y, tur):
    """Küçük yapı simgeleri: cami, kopru, medrese, han, yol."""
    g = f"<g transform='translate({x:.1f} {y:.1f})'>"
    if tur == "cami":
        g += ("<rect x='-8' y='-4' width='16' height='10' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/><path d='M-6,-4 A6,6 0 0 1 6,-4 Z' fill='#9fb0e0' stroke='#1b2340' stroke-width='1'/>"
              "<rect x='9' y='-12' width='3' height='18' fill='#f4f6fb' stroke='#1b2340' stroke-width='.8'/><path d='M9,-12 L10.5,-16 L12,-12 Z' fill='#9fb0e0'/>")
    elif tur == "kopru":
        g += ("<path d='M-12,4 L-12,-2 Q0,-10 12,-2 L12,4 L8,4 Q0,-4 -8,4 Z' fill='#c9b48a' stroke='#1b2340' stroke-width='1'/>"
              "<path d='M-12,6 Q-6,3 0,6 Q6,9 12,6' stroke='#5aa9e6' stroke-width='1.6' fill='none'/>")
    elif tur == "medrese":
        g += ("<rect x='-11' y='-5' width='22' height='11' fill='#e9dcb5' stroke='#1b2340' stroke-width='1'/>"
              + "".join(f"<path d='M{a},6 L{a},0 A2.5,2.5 0 0 1 {a + 5},0 L{a + 5},6' fill='#7e5a10'/>" for a in (-9, -2.5, 4)))
    elif tur == "han":
        g += ("<rect x='-10' y='-6' width='20' height='12' fill='#c98a5a' stroke='#1b2340' stroke-width='1'/><path d='M-3,6 L-3,0 A3,3 0 0 1 3,0 L3,6 Z' fill='#3d2b1f'/>"
              "<path d='M-10,-6 L-10,-9 L-6,-9 L-6,-6 M-2,-6 L-2,-9 L2,-9 L2,-6 M6,-6 L6,-9 L10,-9 L10,-6' fill='#c98a5a' stroke='#1b2340' stroke-width='.8'/>")
    else:  # yol
        g += "<path d='M-12,6 L-4,-8 L4,-8 L12,6 Z' fill='#8a8f9e'/><path d='M0,4 L0,1 M0,-2 L0,-5' stroke='#ffd166' stroke-width='1.4'/>"
    return g + "</g>"


def kisi2(x, y, govde, s=1.0, sapka=None, id_=None, tik=False, gizli=False, ek=""):
    """Yüzsüz simge figür (ayaklar x, y). sapka: 'kulah' (derviş), 'migfer' (asker), 'sarik' (tüccar) ya da None."""
    i = f" id='{id_}'" if id_ else ""
    t = " data-tik='1'" if tik else ""
    c = " class='iz-gizli'" if gizli else ""
    sp = {"kulah": "<path d='M-6,-36 L0,-54 L6,-36 Z' fill='#8b5a2b' stroke='#1b2340' stroke-width='1'/>",
          "migfer": "<path d='M-8,-33 Q0,-46 8,-33 Z' fill='#9aa4b8' stroke='#1b2340' stroke-width='1'/>",
          "sarik": "<ellipse cx='0' cy='-37' rx='8.5' ry='4.5' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"}.get(sapka, "")
    hit = "<rect x='-16' y='-58' width='32' height='60' fill='#000' fill-opacity='0'/>" if tik else ""
    return (f"<g{i}{t}{c} transform='translate({x} {y}) scale({s})'>{hit}<path d='M-11,0 Q-12,-24 0,-25 Q12,-24 11,0 Z' fill='{govde}' stroke='#1b2340' stroke-width='1'/>"
            f"<circle cy='-31' r='7' fill='#e9cfa8' stroke='#1b2340' stroke-width='1'/>{sp}{ek}</g>")


def koy2(x, y, id_, renk, gizli=False):
    c = " class='iz-gizli'" if gizli else ""
    ev = lambda dx, h: (f"<rect x='{x + dx - 7}' y='{y - h}' width='14' height='{h}' fill='#e9dcb5' stroke='#1b2340' stroke-width='1'/>"
                        f"<path d='M{x + dx - 9},{y - h} L{x + dx},{y - h - 9} L{x + dx + 9},{y - h} Z' fill='{renk}' stroke='#1b2340' stroke-width='1'/>")
    return f"<g id='{id_}'{c}><ellipse cx='{x}' cy='{y + 2}' rx='30' ry='7' fill='#3e4c85'/>" + ev(-14, 12) + ev(4, 16) + ev(18, 10) + "</g>"


def simsek(x, y, id_):
    return f"<path id='{id_}' class='iz-gizli' d='M{x - 3},{y - 12} L{x + 4},{y - 2} L{x - 1},{y} L{x + 3},{y + 12} L{x - 5},{y + 1} L{x},{y - 1} Z' fill='#ffd166' stroke='#c2410c' stroke-width='1'/>"


def kalkan(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,-12 L10,-8 L9,3 Q6,10 0,13 Q-6,10 -9,3 L-10,-8 Z' fill='{OSM}' stroke='#fff' stroke-width='1.5'/>"
            "<path d='M-4,0 L-1,3.5 L5,-3.5' stroke='#fff' stroke-width='2' fill='none' stroke-linecap='round'/></g>")


def kalp(x, y, s=1.0, renk="#ff6b81"):
    return f"<path transform='translate({x} {y}) scale({s})' d='M0,5 C-9,-1 -8,-9 -3,-9 C-1,-9 0,-7 0,-6 C0,-7 1,-9 3,-9 C8,-9 9,-1 0,5 Z' fill='{renk}' stroke='#1b2340' stroke-width='.8'/>"


def terazi(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M0,-12 L0,10 M-8,10 L8,10 M-12,-8 L12,-8' stroke='#ffd166' stroke-width='2' stroke-linecap='round'/>"
            "<path d='M-12,-8 L-16,1 L-8,1 Z M12,-8 L8,1 L16,1 Z' fill='#ffd166' fill-opacity='.35' stroke='#ffd166' stroke-width='1.2'/></g>")


# ---------- Bölüm 1: Fetih politikası ----------
_ka = [PB(31.0, 39.6), PB(28.6, 40.15), PB(26.6, 40.5), PB(25.2, 41.9)]
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Fetih politikası'>" + _ZEMIN
    + harita(PB, "kb1")
    + alan(PB, "osm-a", _osm_a, op=".65", gizli=False)
    + alan(PB, "osm-b", _osm, op=".65", gizli=False)
    + alan(PB, "roma", [(27.7, 40.95), (27.8, 41.65), (29.3, 41.45), (29.3, 40.9)], renk="#7d6bb0", op=".9")
    + alan(PB, "balkan", _r_balkan, renk="#ffd166", op=".3")
    + denizler(PB)
    + ok(PB, "ok-bati", [(27.0, 42.2), (24.0, 42.6), (20.6, 42.3)], renk="#ffd166", w=3)
    + "<g id='tic' class='iz-gizli'>" + ok(PB, "tic1", [(33.0, 37.4), (30.0, 38.0), (27.2, 39.6), (26.0, 41.0)], renk="#fff", w=2, gizli=False) + "</g>"
    + "</g>"
    + "<rect width='400' height='24' fill='#1b2340' fill-opacity='.82'/>"
    + lbl("t-fetih", 200, 17, ["FETİH POLİTİKASI"], boy=13, renk="#ffd166", gizli=False)
    + lbl("e-osm", 268, 196, ["Osmanlı"], boy=12, renk="#b8ffd6", gizli=False)
    + lbl("e-gaza", 300, 252, ["gaza ve cihat anlayışı"], boy=12, renk="#ffd166")
    + lbl("e-plan", 300, 270, ["planlı ve düzenli fetihler"], boy=12)
    + lbl("e-bati", 120, 112, ["batıya ilerleme"], boy=12, renk="#ffd166")
    + lbl("e-roma", 252, 150, ["Doğu Roma (zayıflıyor)"], boy=11, kalin=True, renk="#e6dcff")
    + lbl("e-balkan", 105, 58, ["Balkanlar: Avrupa’nın güneydoğusu"], boy=11)
    + "<g id='turkmen' class='iz-gizli'>" + cadir(*PB(32.0, 39.7)) + cadir(*PB(33.0, 39.3), .85) + "</g>"
    + lbl("e-turkmen", 320, 176, ["Türkmenler"], boy=11)
    + "<g id='ahi' class='iz-gizli'>" + tezgah(*PB(29.2, 39.4)) + "</g>"
    + lbl("e-ahi", 214, 240, ["Ahiler (esnaf teşkilatı)"], boy=11)
    + lbl("e-guc", 200, 290, ["askerî güç arttı · düzen sağlandı"], boy=12, renk="#b8ffd6")
    + lbl("e-eko", 200, 290, ["toprak güvenliği · ticaret yolları · ekonomik kazanç"], boy=11, renk="#b8ffd6")
    + lbl("e-harita", 392, 40, ["Harita sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end")
    + "</svg>"
)

# ---------- Bölüm 2: İskân ----------
_y = [PB(*q) for q in [(31.0, 39.6), (28.6, 40.15), (26.6, 40.5), (25.0, 42.0)]]
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='İskân politikası'>" + _ZEMIN
    + harita(PB, "kb2")
    + alan(PB, "r-balkan", _r_balkan, op=".45", gizli=False, ek=" data-tik='1'")
    + alan(PB, "r-anadolu", _r_anadolu, renk="#d9a441", op=".45", gizli=False, ek=" data-tik='1'")
    + alan(PB, "r-kirim", _r_kirim, renk="#c98a5a", op=".55", gizli=False, ek=" data-tik='1'")
    + denizler(PB)
    + ok(PB, "ok-goc1", [(31.5, 39.3), (28.6, 40.15), (26.6, 40.6), (25.0, 42.2)], renk="#ffd166", w=3)
    + ok(PB, "ok-goc2", [(30.0, 38.6), (27.5, 39.5), (25.6, 41.0), (22.8, 41.6)], renk="#ffd166", w=3)
    + "</g>"
    + "<rect width='400' height='24' fill='#1b2340' fill-opacity='.82'/>"
    + lbl("t-iskan", 200, 17, ["İSKÂN POLİTİKASI"], boy=13, renk="#ffd166", gizli=False)
    + lbl("e-anadolu", 296, 196, ["Anadolu"], boy=13, gizli=False)
    + lbl("e-balkan", 92, 92, ["Balkanlar"], boy=13, gizli=False)
    + lbl("e-kirim", 298, 54, ["Kırım"], boy=11, gizli=False)
    + lbl("e-kalici", 200, 290, ["fetihle yetinmedi: kalıcı düzen"], boy=12, renk="#ffd166")
    + f"<path id='y-goc' d='M{_y[0][0]:.1f},{_y[0][1]:.1f} L{_y[1][0]:.1f},{_y[1][1]:.1f} L{_y[2][0]:.1f},{_y[2][1]:.1f} L{_y[3][0]:.1f},{_y[3][1]:.1f}' fill='none' stroke='none'/>"
    + f"<g id='kervan' class='iz-gizli' transform='translate({_y[0][0]:.1f} {_y[0][1]:.1f})'>" + kisi2(-7, 6, "#e07a3a", .45) + kisi2(3, 6, "#5aa9e6", .45) + kisi2(12, 6, "#8fb85a", .4) + "</g>"
    + lbl("e-tm", 150, 290, ["Türk-Müslüman topluluklar"], boy=12, renk="#ffd166")
    + lbl("e-tr", 92, 112, ["Türkleşme ve İslamlaşma"], boy=11, renk="#b8ffd6")
    + "<g id='yapilar' class='iz-gizli'><rect x='22' y='124' width='150' height='34' rx='8' fill='#1b2340' fill-opacity='.8'/>"
    + "".join(yapi(38 + i * 29, 141, t) for i, t in enumerate(["cami", "kopru", "medrese", "han", "yol"])) + "</g>"
    + lbl("e-yapi", 97, 172, ["cami · köprü · medrese · han · yol"], boy=10)
    + lbl("e-kolay", 97, 188, ["yaşam kolaylaştı, hâkimiyet pekişti"], boy=10, renk="#b8ffd6")
    + "<g id='amac' class='iz-gizli'><rect x='210' y='214' width='184' height='70' rx='8' fill='#1b2340' fill-opacity='.85' stroke='#9fb0e0'/>"
    + "".join(f"<text x='218' y='{230 + 13 * i}' fill='#fff' font-size='10'>• {t}</text>" for i, t in enumerate(
        ["kalıcı hâkimiyet", "güvenlik", "üretim ve ekonomi", "konargöçerleri yerleşik hayata geçirmek", "Türkleşme ve İslamlaşma"])) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 3: Osmanlı öncesi Balkanlar ----------
_K3 = [(70, 100, "#c0563a"), (180, 82, "#5aa9e6"), (110, 200, "#8fb85a"), (240, 190, "#b886d9")]
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlı öncesi Balkanlar'>" + _ZEMIN
    + "<rect x='14' y='34' width='300' height='252' rx='16' fill='#2c3866'/>"
    + lbl("t-bal", 200, 22, ["OSMANLI GELMEDEN ÖNCE BALKANLAR"], boy=13, renk="#ffd166", gizli=False)
    + "".join(koy2(x, y, f"k{i}", r) for i, (x, y, r) in enumerate(_K3))
    + lbl("e-farkli", 160, 270, ["farklı din ve milletler bir arada"], boy=12)
    + simsek(126, 92, "s1") + simsek(90, 150, "s2") + simsek(176, 200, "s3") + simsek(214, 136, "s4")
    + lbl("e-mezhep", 160, 270, ["çoğunluk Hristiyan · mezhep çatışmaları"], boy=12, renk="#ffd166")
    + "<g id='bos' class='iz-gizli'><circle cx='160' cy='146' r='20' fill='none' stroke='#c9d3f2' stroke-width='2' stroke-dasharray='5 4'/>"
    "<text x='160' y='153' text-anchor='middle' fill='#c9d3f2' font-size='20' font-weight='700'>?</text></g>"
    + lbl("e-bos", 160, 270, ["güçlü merkezî otorite yok"], boy=12)
    + "<g id='baski' class='iz-gizli'>" + "".join(
        kisi2(x + 26, y - 22, "#7a4b8f", .6) + f"<path d='M{x + 14},{y - 32} L{x + 4},{y - 20}' stroke='#ff6b6b' stroke-width='2.4' stroke-linecap='round'/>"
        f"<path d='M{x + 2},{y - 26} L{x + 4},{y - 20} L{x + 10},{y - 22}' stroke='#ff6b6b' stroke-width='2.4' fill='none' stroke-linecap='round'/>" for x, y, _ in _K3) + "</g>"
    + lbl("e-baski", 160, 270, ["yerel yöneticilerin baskısı · zor şartlar"], boy=12, renk="#ff9f9f")
    + "<g id='osm-gel' class='iz-gizli'><path class='iz-akis' d='M392,150 L330,150' stroke='#57d68d' stroke-width='5' fill='none' stroke-linecap='round'/>"
    "<path d='M338,140 L326,150 L338,160' stroke='#57d68d' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>"
    + lbl("e-osm", 356, 130, ["Osmanlı"], boy=12, renk="#b8ffd6")
    + lbl("e-kolay", 356, 182, ["hızla", "ilerledi"], boy=11, renk="#b8ffd6")
    + "</svg>"
)

# ---------- Bölüm 4: İstimalet ----------
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='İstimalet politikası'>" + _ZEMIN
    + "<rect x='14' y='34' width='300' height='196' rx='16' fill='#2c3866'/>"
    + lbl("t-ist", 200, 22, ["İSTİMALET POLİTİKASI"], boy=13, renk="#ffd166", gizli=False)
    + "".join(koy2(x, y - 10 if y > 150 else y, f"k{i}", r) for i, (x, y, r) in enumerate(_K3))
    + lbl("e-baris", 354, 70, ["halkla barış", "ve düzen"], boy=12, renk="#b8ffd6")
    + "<g id='koru' class='iz-gizli'>" + "".join(kalkan(x + 30, (y - 10 if y > 150 else y) - 30, .9) for x, y, _ in _K3) + "</g>"
    + lbl("e-ilimli", 354, 118, ["gayrimüslim", "halka ılımlı"], boy=10.5)
    + "<g id='zaman' class='iz-gizli'><rect x='14' y='238' width='372' height='50' rx='10' fill='#24305a' stroke='#9fb0e0'/>"
    "<path d='M200,244 L200,282' stroke='#9fb0e0' stroke-dasharray='3 3'/>"
    "<text x='107' y='256' text-anchor='middle' fill='#ffd166' font-size='11' font-weight='700'>Fetihten önce</text>"
    "<text x='107' y='274' text-anchor='middle' fill='#fff' font-size='10.5'>halkı yeni yönetime alıştırma</text>"
    "<text x='293' y='256' text-anchor='middle' fill='#ffd166' font-size='11' font-weight='700'>Fetihten sonra</text>"
    "<text x='293' y='274' text-anchor='middle' fill='#fff' font-size='10.5'>adaletli ve anlayışlı yönetim</text></g>"
    + "<g id='adalet' class='iz-gizli'>" + terazi(160, 140) + "</g>"
    + lbl("e-guven", 354, 160, ["can, mal ve", "inanç güvenliği"], boy=11)
    + lbl("e-saygi", 354, 196, ["farklı din ve", "kültürlere saygı"], boy=11, renk="#b8ffd6")
    + "<g id='imar' class='iz-gizli'>" + yapi(130, 216, "kopru") + yapi(190, 216, "cami") + "</g>"
    + lbl("e-imar", 354, 222, ["imar, huzur", "ve refah"], boy=11)
    + "<g id='gonul' class='iz-gizli'>" + "".join(kalp(x, (y - 10 if y > 150 else y) - 44, 1.3) for x, y, _ in _K3) + "</g>"
    + "</svg>"
)

# ---------- Bölüm 5: Derviş ve abdallar ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Derviş ve abdallar'>" + _ZEMIN
    + "<rect x='14' y='34' width='372' height='200' rx='16' fill='#2c3866'/>"
    + lbl("t-der", 200, 22, ["DERVİŞ VE ABDALLAR"], boy=13, renk="#ffd166", gizli=False)
    + koy2(70, 110, "k0", "#c0563a") + koy2(330, 110, "k1", "#5aa9e6") + koy2(200, 96, "k2", "#b886d9")
    + "<g id='ahali'>" + "".join(kisi2(x, 200, c, .55) for x, c in ((52, "#c0563a"), (76, "#e9a23b"), (318, "#5aa9e6"), (344, "#8fb85a"))) + "</g>"
    + kisi2(200, 214, "#8b5a2b", .95, sapka="kulah", id_="p-dervis", tik=True)
    + kisi2(130, 214, "#4f7cff", .95, sapka="migfer", id_="p-asker", tik=True,
            ek="<path d='M14,-50 L14,2' stroke='#9aa4b8' stroke-width='2'/><path d='M11,-50 L14,-58 L17,-50 Z' fill='#9aa4b8'/>")
    + kisi2(270, 214, "#2f9e6e", .95, id_="p-tuccar", tik=True,
            ek="<path d='M9,-20 C24,-24 28,2 12,2 Z' fill='#c98a5a' stroke='#1b2340' stroke-width='1'/><path d='M12,-19 L18,-23' stroke='#7e5a10' stroke-width='1.5'/>")
    + lbl("e-dervis", 200, 230, ["derviş ve abdallar"], boy=11, renk="#ffd166")
    + lbl("e-asker", 130, 230, ["asker"], boy=10, renk="#c9d3f2", gizli=False)
    + lbl("e-tuccar", 270, 230, ["tüccar"], boy=10, renk="#c9d3f2", gizli=False)
    + "<g id='guven' class='iz-gizli'>" + kalp(110, 176, 1.2) + kalp(150, 150, 1.0) + kalp(290, 150, 1.0) + kalp(300, 176, 1.2) + "</g>"
    + "<g id='tanit' class='iz-gizli'><rect x='234' y='134' width='120' height='40' rx='10' fill='#f4f6fb'/><path d='M244,174 L232,190 L258,174 Z' fill='#f4f6fb'/>"
    "<text x='294' y='151' text-anchor='middle' fill='#1b2340' font-size='10' font-weight='700'>Türk kültürü</text>"
    "<text x='294' y='165' text-anchor='middle' fill='#1b2340' font-size='10' font-weight='700'>ve İslamiyet</text></g>"
    + lbl("e-huzur", 200, 64, ["huzur ve güven · devlete bağlılık"], boy=12, renk="#b8ffd6")
    + "<g id='iki' class='iz-gizli'><rect x='60' y='244' width='96' height='40' rx='10' fill='#24305a' stroke='#ffd166'/>"
    "<text x='108' y='269' text-anchor='middle' fill='#fff' font-size='13' font-weight='700'>İskân</text>"
    "<text x='184' y='270' text-anchor='middle' fill='#ffd166' font-size='18' font-weight='700'>+</text>"
    "<rect x='212' y='244' width='96' height='40' rx='10' fill='#24305a' stroke='#ffd166'/>"
    "<text x='260' y='269' text-anchor='middle' fill='#fff' font-size='13' font-weight='700'>İstimalet</text>"
    "<text x='318' y='262' fill='#b8ffd6' font-size='11' font-weight='700'>→ kalıcı</text>"
    "<text x='318' y='276' fill='#b8ffd6' font-size='11' font-weight='700'>hâkimiyet</text></g>"
    + "</svg>"
)

IZLE = {
    "baslik": "Fetih, iskân ve istimalet",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 0, "c": "Fetih: Planlı fetihler devlet politikası oldu; Osmanlı {batıya|güneye}, Doğu Roma ve Balkanlara ilerledi."},
            {"i": 4, "c": "İstimalet: Halka {adaletli|sert} ve anlayışlı davranarak gönlünü kazanmak."}],
    "bolumler": [
        {
            "baslik": "Fetih politikası",
            "sahne": S1,
            "adimlar": [
                {"s": "Osmanlı Devleti'nin büyük bir cihan devleti olmasında gaza ve cihat anlayışı önemli rol oynadı.",
                 "ac": ["e-gaza"], "vurgu": ["e-gaza"], "isaret": "e-gaza"},
                {"s": "Planlı ve düzenli yürütülen fetihler zamanla devlet politikası hâline geldi.",
                 "ac": ["e-plan"], "vurgu": ["osm-b", "e-plan"], "isaret": "osm-b"},
                {"s": "Osmanlı, coğrafi konumunun avantajlarını kullanarak batı yönünde ilerledi.",
                 "ac": ["ok-bati", "e-bati"], "vurgu": ["e-bati"], "isaret": "ok-bati"},
                {"s": "Fetihlerini zayıflayan Doğu Roma'ya ve Balkanlara yoğunlaştırdı. Balkanlar, Avrupa kıtasının güneydoğusudur. Sınırları kabaca gösteriyoruz.",
                 "kapa": ["e-gaza", "e-plan"], "ac": ["roma", "e-roma", "balkan", "e-balkan"], "vurgu": ["roma", "balkan"], "isaret": "e-roma"},
                {"s": "Türkmenler ve esnaf teşkilatı olan Ahiler, Osmanlı'yı destekledi.",
                 "ac": ["turkmen", "e-turkmen", "ahi", "e-ahi"], "vurgu": ["turkmen", "ahi"], "isaret": "ahi"},
                {"s": "Bu destekle Osmanlı hem askerî gücünü artırdı hem de fethettiği yerlerde düzeni sağladı.",
                 "ac": ["e-guc"], "vurgu": ["e-guc"], "isaret": "e-guc"},
                {"s": "Fetihlerle toprak güvenliği sağlandı. Önemli ticaret yolları kontrol edilerek ekonomik kazanç elde edildi.",
                 "kapa": ["e-guc"], "ac": ["tic", "e-eko"], "vurgu": ["e-eko"], "isaret": "tic1"},
                {"s": "Akılda kalsın: Fetihler planlı ve düzenliydi. Zamanla devlet politikası oldu.",
                 "kapa": ["e-eko", "tic"], "ac": ["e-plan"], "vurgu": ["e-plan"], "isaret": "e-plan"},
            ],
            "ozet": [2, 4, 5],
            "ara": {"sonra": 4, "soru": "Osmanlı'yı destekleyen esnaf, yani Ahiler hangisi? Dokun.", "hedef": "ahi", "dokun": ["ahi", "turkmen"]},
            "sor": {"soru": "Türkmenlerin ve Ahilerin desteği Osmanlı'ya ne sağladı?",
                    "secenekler": ["Denizcilik faaliyetlerini başlattı", "Askerî gücünü artırdı ve düzeni sağladı"], "dogru": 1,
                    "ipucu": "Pusula çadırları ve esnaf tezgâhını gösterdikten sonra bu desteğin sonucunu söyledi. Hatırla."},
        },
        {
            "baslik": "İskân politikası",
            "sahne": S2,
            "adimlar": [
                {"s": "Osmanlı, Anadolu'da ve Balkanlarda birçok bölgeyi aldı. Ama fetihlerle yetinmedi; fethedilen yerlerde kalıcı düzen kurulmasına önem verdi.",
                 "ac": ["e-kalici"], "vurgu": ["r-balkan"], "isaret": "e-balkan"},
                {"s": "Bunun için iskân politikasını uyguladı. İskân, halkı yeni fethedilen yerlere yerleştirmektir.",
                 "vurgu": ["t-iskan"], "isaret": "t-iskan"},
                {"s": "Ağırlıklı olarak Anadolu'dan getirilen Türk-Müslüman topluluklar, yeni fethedilen topraklara yerleştirildi.",
                 "kapa": ["e-kalici"], "ac": ["ok-goc1", "ok-goc2", "kervan", "e-tm"], "yol": {"n": "kervan", "p": ["y-goc"]}, "sure": 4200, "isaret": "kervan"},
                {"s": "Böylece bölgenin Türkleşmesine ve İslamlaşmasına katkı sağlandı.",
                 "kapa": ["e-tm"], "ac": ["e-tr"], "vurgu": ["e-tr"], "isaret": "e-tr"},
                {"s": "Yeni yerleşim alanlarında cami, köprü, medrese, han ve yollar yapıldı.",
                 "ac": ["yapilar", "e-yapi"], "vurgu": ["yapilar"], "isaret": "yapilar"},
                {"s": "Hem halkın yaşamı kolaylaştı hem de Osmanlı hâkimiyeti pekişti.",
                 "ac": ["e-kolay"], "vurgu": ["e-kolay"], "isaret": "e-kolay"},
                {"s": "İskânla kalıcı hâkimiyet, güvenlik ve üretimin artması amaçlandı. Konargöçer toplulukların yerleşik hayata geçmesi de amaçlardandı.",
                 "ac": ["amac"], "vurgu": ["amac"], "isaret": "amac"},
                {"s": "Akılda kalsın: İskân, fethedilen yerlerde kalıcı olmayı sağladı.",
                 "kapa": ["ok-goc1", "ok-goc2", "kervan", "amac", "yapilar", "e-yapi", "e-kolay", "e-tr"], "ac": ["e-kalici"], "vurgu": ["e-kalici"], "isaret": "e-kalici"},
            ],
            "ozet": [1, 2, 4],
            "ara": {"sonra": 3, "soru": "Topluluklar nereden getirildi? Dokun.", "hedef": "r-anadolu", "dokun": ["r-anadolu", "r-balkan", "r-kirim"]},
            "sor": {"soru": "Türk-Müslüman topluluklar yerleştirilince Türkleşip İslamlaşan bölgeye dokun.",
                    "hedef": "r-balkan", "ad": "Balkanlar",
                    "ipucu": "Topluluklar bir yerden getirildi, başka bir yere yerleştirildi. Türkleşme yerleştirildikleri yerde oldu. Hatırla."},
        },
        {
            "baslik": "Osmanlı öncesi Balkanlar",
            "sahne": S3,
            "adimlar": [
                {"s": "Osmanlı gelmeden önce de Rumeli'de ve Balkanlarda farklı din ve milletlerden topluluklar bir arada yaşıyordu.",
                 "ac": ["e-farkli"], "vurgu": ["k0", "k1", "k2", "k3"], "isaret": "k1"},
                {"s": "Halkın çoğunluğu Hristiyandı. Ama mezhep farklılıkları yüzünden zaman zaman ciddi çatışmalar yaşanıyordu.",
                 "kapa": ["e-farkli"], "ac": ["s1", "s2", "s3", "s4", "e-mezhep"], "vurgu": ["s1", "s2", "s3", "s4"], "isaret": "s4"},
                {"s": "Bölgede güçlü bir merkezî otorite yoktu.",
                 "kapa": ["e-mezhep"], "ac": ["bos", "e-bos"], "vurgu": ["bos"], "isaret": "bos"},
                {"s": "Bu yüzden halk, yerel yöneticilerin baskısı altında zor şartlarda yaşıyordu.",
                 "kapa": ["e-bos"], "ac": ["baski", "e-baski"], "vurgu": ["baski"], "isaret": "k0"},
                {"s": "Balkanlardaki bu karışıklık, Osmanlı'nın bölgede hızla ilerlemesini ve kalıcı bir düzen kurmasını kolaylaştırdı.",
                 "kapa": ["e-baski"], "ac": ["osm-gel", "e-osm", "e-kolay"], "vurgu": ["osm-gel"], "isaret": "osm-gel"},
                {"s": "Akılda kalsın: Osmanlı gelmeden önce Balkanlarda karışıklık vardı.",
                 "kapa": ["baski"], "vurgu": ["s1", "s2", "s3", "s4"], "isaret": "s1"},
            ],
            "ozet": [1, 2, 3],
            "ara": {"sonra": 2, "soru": "Mezhep çatışmasını gösteren işaretlerden birine dokun.", "hedef": "s1", "dokun": ["s1", "bos", "k0"], "es": {"s2": "s1", "s3": "s1", "s4": "s1", "k1": "k0", "k2": "k0", "k3": "k0"}},
            "sor": {"soru": "Güçlü bir merkezî otorite olmayınca Balkanlardaki halk nasıl yaşıyordu?",
                    "secenekler": ["Yerel yöneticilerin baskısı altında, zor şartlarda", "Huzur içinde ve rahat"], "dogru": 0,
                    "ipucu": "Köylerin yanında beliren kişileri ve kırmızı okları hatırla. Onlar halka ne yapıyordu?"},
        },
        {
            "baslik": "İstimalet politikası",
            "sahne": S4,
            "adimlar": [
                {"s": "Osmanlı, Rumeli'de ve Balkanlarda fethettiği yerlerde iskânın yanı sıra istimalet politikasını da uyguladı.",
                 "vurgu": ["t-ist"], "isaret": "t-ist"},
                {"s": "İstimalet, fethedilen yerlerde halkla barış ve düzeni sağlamayı amaçlayan politikadır.",
                 "ac": ["e-baris"], "vurgu": ["e-baris"], "isaret": "e-baris"},
                {"s": "Bu politika özellikle gayrimüslim halka ılımlı davranmayı, onların haklarına saygı göstermeyi ve onları korumayı esas aldı.",
                 "ac": ["koru", "e-ilimli"], "vurgu": ["koru"], "isaret": "k1"},
                {"s": "Fetihten önce halk yeni yönetime alıştırıldı. Fetihten sonra adaletli ve anlayışlı bir yönetim sergilendi.",
                 "ac": ["zaman", "adalet"], "vurgu": ["zaman"], "isaret": "zaman"},
                {"s": "İstimalet ile halkın can, mal ve inanç güvenliğini korumak, farklı din ve kültürlere saygı göstermek amaçlandı.",
                 "ac": ["e-guven", "e-saygi"], "vurgu": ["e-guven", "e-saygi"], "isaret": "e-guven"},
                {"s": "Fethedilen topraklarda imar çalışmaları yapmak, halkın huzur ve refahını korumak da amaçlar arasındaydı.",
                 "ac": ["imar", "e-imar"], "vurgu": ["imar"], "isaret": "imar"},
                {"s": "Yerel halkın gönlünü kazanıp devlete bağlılığını güçlendirmek istendi.",
                 "ac": ["gonul"], "vurgu": ["gonul"], "isaret": "k0"},
                {"s": "Akılda kalsın: İstimalet, halkla barış ve adaletli yönetim demektir.",
                 "kapa": ["e-saygi", "e-guven"], "vurgu": ["e-baris", "adalet"], "isaret": "e-baris"},
            ],
            "ozet": [1, 3, 4],
            "ara": {"sonra": 5, "soru": "İmar çalışmalarını gösteren hangisi? Dokun.", "hedef": "imar", "dokun": ["imar", "koru", "adalet"]},
            "sor": {"soru": "İstimalet politikasında farklı din ve kültürlere nasıl davranıldı?",
                    "secenekler": ["Tek bir dine geçmeleri istendi", "Saygı gösterildi"], "dogru": 1,
                    "ipucu": "İstimalet halkla barışı amaçlıyordu. Pusula halkın inanç güvenliğinden söz ederken ne dedi?"},
        },
        {
            "baslik": "Derviş ve abdallar",
            "sahne": S5,
            "adimlar": [
                {"s": "İstimalet politikasının uygulanmasında derviş ve abdallar önemli rol üstlendi.",
                 "ac": ["e-dervis"], "vurgu": ["p-dervis"], "isaret": "p-dervis"},
                {"s": "Fethedilen bölgelerde yaşayan gayrimüslim halkın güvenini kazandılar.",
                 "ac": ["guven"], "vurgu": ["guven"], "isaret": "p-dervis"},
                {"s": "Böylece Osmanlı yönetiminin benimsenmesine katkı sağladılar.", "vurgu": ["k0", "k1", "k2"], "isaret": "k2"},
                {"s": "Bölge halkına Türk kültürünü ve İslamiyet'i tanıttılar. Huzur ve güven ortamının oluşmasında etkili oldular.",
                 "ac": ["tanit", "e-huzur"], "vurgu": ["tanit"], "isaret": "tanit"},
                {"s": "Derviş ve abdalların bu faaliyetleri, halkın devlete olan bağlılığını artırdı.",
                 "kapa": ["tanit"], "vurgu": ["e-huzur"], "isaret": "e-huzur"},
                {"s": "İskân ve istimalet birlikte, Osmanlı'nın fethettiği yerlerde kalıcı olmasını sağladı.",
                 "ac": ["iki"], "vurgu": ["iki"], "isaret": "iki"},
                {"s": "Akılda kalsın: İskân ve istimalet birlikte çalıştı; ikisi de kalıcı düzen içindi.",
                 "kapa": ["guven"], "vurgu": ["iki"], "isaret": "iki"},
            ],
            "ozet": [1, 3, 5],
            "ara": {"sonra": 2, "soru": "Dervişler kimlerin güvenini kazandı? Dokun.", "hedef": "ahali", "dokun": ["ahali", "p-asker", "p-dervis", "p-tuccar"], "es": {"k0": "ahali", "k1": "ahali", "k2": "ahali"}},
            "sor": {"soru": "Bölge halkına Türk kültürünü ve İslamiyet'i tanıtan kişiye dokun.",
                    "hedef": "p-dervis", "ad": "Derviş ve abdallar",
                    "ipucu": "Pusula, halkın güvenini kazanan kişileri anlatırken kimi gösteriyordu? Hatırla."},
        },
    ],
    "kartlar": {
        "Fetih Politikası": {"bolum": 0, "kadar": 4, "vurgu": ["ok-bati", "balkan"], "klip": [0, 4]},
        "Türkmen ve Ahi Desteği": {"bolum": 0, "kadar": 6, "vurgu": ["turkmen", "ahi"], "klip": [4, 6]},
        "İskân Politikası": {"bolum": 1, "kadar": 4, "vurgu": ["ok-goc1", "ok-goc2"], "klip": [1, 4]},
        "İmar ve Yeni Şehirler": {"bolum": 1, "kadar": 6, "vurgu": ["yapilar"], "klip": [4, 6]},
        "Balkanlardaki Karışıklık": {"bolum": 2, "kadar": 5, "vurgu": ["s1", "s2", "s3", "s4", "osm-gel"], "klip": [0, 5]},
        "İstimalet Politikası": {"bolum": 3, "kadar": 7, "vurgu": ["koru", "gonul"], "klip": [1, 7]},
        "Derviş ve Abdallar": {"bolum": 4, "kadar": 4, "vurgu": ["p-dervis", "guven"], "klip": [0, 5]},
    },
}
