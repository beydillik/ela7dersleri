# Fen u3k10 — Boşaltım Sisteminin Sağlığı · İzle verisi (kitap s. 137, 138; bağlantı s. 132)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 132 (u3k9): böbrekler kanı süzer; kandan süzülen atık maddeler idrarı oluşturur (bölüm 1'deki hatırlatma).
#   s. 137: yeterli ve dengeli beslenme böbrek sağlığı için önemli; gereğinden fazla su, tuz ve protein ağırlıklı gıdalar böbreklerin
#           daha çok çalışmasına neden olur; beslenme, sosyal ve sportif faaliyetler, teknoloji bağımlılığının boşaltım sistemine etkileri;
#           sosyal faaliyetler genel sağlık üzerinde doğrudan etkili, stresten uzak kalma, stres vücutta birçok olumsuz etki; düzenli
#           egzersiz kan dolaşımını ve kalp atışını hızlandırır → böbrekler daha sağlıklı çalışır; yeterli su → böbrek taşı ve idrar yolu
#           enfeksiyonu azalır, bağırsaklar düzenli, toksinler dışkı yoluyla, sıvı dengesi → ödem engellenir, vücut sıcaklığı düzenlenir;
#           teknoloji bağımlılığı: uzun süre hareketsiz, kan akış hızı yavaşlayabilir, sıvı alımının azalması, stres, uyku bozuklukları,
#           bağırsak sorunları böbreklerin verimli çalışmasını engelleyebilir, teknoloji kullanımını kontrol altında tutmak; kişisel hijyen;
#           davranışları gözden geçirmek, yanlışları düzeltmek, çevreyi uyarıp farkındalık oluşturmak.
#   s. 138: Kontrol Noktası'nın doğru maddeleri: "Böbrek sağlığınız için gereksiz ilaç kullanımından kaçınmalısınız." ve "İdrar yolu
#           rahatsızlıkları yaşamamak için kişisel hijyeninize dikkat etmelisiniz."
# Bilerek alınmayanlar (Kemal'in onayı, 4 Aralık 2026): Uygar Bey'in hikâyesi (s. 135; metinli test sorusunun ve bir test sorusunun
#   cevabı), Kontrol Noktası'nın diğer maddeleri (tuzlu gıda, protein, susamadan su içmeme: test soruları), Etkinlik Noktası-16/17'nin
#   grup adımları, performans görevi, karekod videosu, s. 139 Neler Öğrendik? (Mehmet'in böbrek nakli, D/Y labirenti),
#   "Terleme yoluyla sıvı kaybını önler" cümlesi (Ela'ya karışık gelebilir).
# Kitap dışı: "Ödem, vücutta fazla sıvı birikmesidir" tanımı (kitap terimi açıklamıyor; TDK: "Dokularda, hücreler arası boşluklarda ve
#   bazı iç organlarda anormal sıvı birikmesi", https://sozluk.gov.tr/gts?ara=ödem). "Toksin" → "zararlı madde" diye açıklandı.
#   "Hijyen, yani temizlik" açıklaması kitap dışı (doğru, sadeleştirme). Çizimler (taşın küçülmesi, böbreğin "çalışması" kıpırdamayla, damarda akış hızı, ilaç kutusu, bölüm 5'teki kardeş ve balon)
#   yalnız resimde; anlatımda iddia edilmez.
import os, runpy

_D = os.path.dirname(os.path.abspath(__file__))
U6 = runpy.run_path(os.path.join(_D, "u3k6.py"))
U9 = runpy.run_path(os.path.join(_D, "u3k9.py"))
kisi, akis, kosan, oturan, carpi, kalp_b = U6["kisi"], U6["akis"], U6["kosan"], U6["oturan"], U6["carpi"], U6["kalp_b"]
_su, _sebze, _tuzluk, _yumurta = U6["_su"], U6["_sebze"], U6["_tuzluk"], U6["_yumurta"]
yazi, fasulye, GOVDE_IC = U9["yazi"], U9["fasulye"], U9["GOVDE_IC"]

_ZEMIN = "<rect width='400' height='300' rx='22' fill='#1b2340'/>"


def svg(aria, ic):
    return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{aria}'>" + _ZEMIN + ic + "</svg>"


def g(id_, ic, gizli=True, tik=False, sinif=""):
    c = " ".join(x for x in (("iz-gizli" if gizli else ""), sinif) if x)
    return f"<g id='{id_}'" + (f" class='{c}'" if c else "") + (" data-tik='1'" if tik else "") + f">{ic}</g>"


def bob(id_, cx, cy, w, gizli=False, sinif=""):
    """Böbrek (girinti sağda) + parlama."""
    return g(id_, f"<path d='{fasulye(cx, cy, 1, w)}' fill='#b5485a' stroke='#e07a8c' stroke-width='{1.2 + w * .3:.1f}'/>"
                  f"<ellipse cx='{cx - 6 * w}' cy='{cy - 8 * w}' rx='{2.4 * w}' ry='{4 * w}' fill='#fff' opacity='.18'/>", gizli, sinif=sinif)


def tup(id_, x1, x2, y, sinif="iz-agir"):
    """Damar (yatay); içinde kan akar."""
    d = f"M{x1 + 8},{y} L{x2 - 6},{y}"
    return (f"<rect x='{x1}' y='{y - 9}' width='{x2 - x1}' height='18' rx='9' fill='#5a1620' stroke='#b8283a' stroke-width='2'/>"
            + g(id_, akis(d, 3, "#ff4d5e", "1") + akis(d.replace(f",{y}", f",{y - 5}"), 1.5, "#ff8a95", ".8")
                + akis(d.replace(f",{y}", f",{y + 5}"), 1.5, "#ff8a95", ".8"), gizli=False, sinif=sinif))


def tik_isaret(x, y):
    return (f"<circle cx='{x}' cy='{y}' r='10' fill='#2f9e6e'/>"
            f"<path d='M{x - 5},{y} L{x - 1},{y + 4} L{x + 5},{y - 4}' stroke='#fff' stroke-width='2.6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")


def satir(id_, y, satirlar):
    kalin = " font-weight='700'"
    t = "".join(f"<text x='268' y='{y - 2 + 14 * i}' fill='{'#fff' if i == 0 else '#c9d3f2'}' font-size='12'{kalin if i == 0 else ''}>{s_}</text>"
                for i, s_ in enumerate(satirlar))
    return g(id_, tik_isaret(250, y + 4) + t)


# ---------- küçük çizimler ----------
def _elma(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M0,-8 C-6,-14 -18,-12 -18,2 C-18,14 -8,20 0,16 C8,20 18,14 18,2 C18,-12 6,-14 0,-8 Z' fill='#e63946'/>"
            "<path d='M0,-8 C0,-14 2,-18 5,-20' stroke='#7a4a22' stroke-width='2.5' fill='none' stroke-linecap='round'/>"
            "<path d='M3,-14 C8,-20 16,-18 16,-14 C12,-10 6,-11 3,-14 Z' fill='#6ab04c'/><ellipse cx='-8' cy='-2' rx='3' ry='5' fill='#fff' opacity='.3'/></g>")


def _havuc(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s}) rotate(-25)'><path d='M-7,-14 L7,-14 L1,22 Q0,24 -1,22 Z' fill='#f4a261'/>"
            "<path d='M-4,-6 L1,-5 M-3,4 L1,5 M-2,12 L1,12' stroke='#c96a1e' stroke-width='1.4'/>"
            "<path d='M0,-14 L-6,-26 M0,-14 L0,-28 M0,-14 L6,-26' stroke='#6ab04c' stroke-width='3' stroke-linecap='round'/></g>")


def _ilac(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-22' y='-15' width='44' height='30' rx='5' fill='#dfe7ff' stroke='#9fb0e0' stroke-width='2'/>"
            + "".join(f"<ellipse cx='{a}' cy='{b}' rx='5.5' ry='4' fill='{c}'/>" for a, b, c in
                      ((-12, -6, '#ff9ff3'), (0, -6, '#ffd166'), (12, -6, '#ff9ff3'), (-12, 6, '#ffd166'), (0, 6, '#ff9ff3'), (12, 6, '#ffd166')))
            + "</g>")


def _sise(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-4' y='-24' width='8' height='5' rx='1' fill='#2f6fd0'/>"
            "<path d='M-4,-19 L4,-19 L4,-14 C10,-11 10,-8 10,-4 L10,16 Q10,20 6,20 L-6,20 Q-10,20 -10,16 L-10,-4 C-10,-8 -10,-11 -4,-14 Z' fill='#9ad1ff' opacity='.35' stroke='#cfe8f5' stroke-width='1.6'/>"
            "<path d='M-9,-1 L9,-1 L9,16 Q9,19 6,19 L-6,19 Q-9,19 -9,16 Z' fill='#5aa9ff' opacity='.85'/></g>")


def _et(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-14,-4 C-14,-14 6,-16 12,-8 C16,-2 12,10 0,10 C-10,10 -14,4 -14,-4 Z' fill='#c0504d'/>"
            "<path d='M-8,-2 C-4,-6 4,-6 8,-2' stroke='#f1c0b0' stroke-width='2' fill='none'/></g>")


def _tas(id_, x, y, r, gizli=False):
    pts = " ".join(f"{x + r * a:.1f},{y + r * b:.1f}" for a, b in ((-1, -.3), (-.4, -1), (.5, -.9), (1, -.1), (.6, .8), (-.3, 1), (-.9, .6)))
    return g(id_, f"<polygon points='{pts}' fill='#c9c3b5' stroke='#8a8474' stroke-width='1.2'/>", gizli)


def _bulut(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><path d='M-24,8 C-34,8 -34,-8 -22,-8 C-22,-20 -2,-24 4,-14 C14,-20 26,-10 22,-2 C30,2 26,12 16,12 L-18,12 C-22,12 -24,10 -24,8 Z' fill='#6b7394'/>"
            "<path d='M0,12 L-5,24 L2,22 L-3,34' stroke='#ffd166' stroke-width='2.6' fill='none' stroke-linejoin='round'/></g>")


def _ay(x, y):
    return f"<path d='M{x + 2},{y - 14} A14,14 0 1 0 {x + 12},{y + 8} A11,11 0 1 1 {x + 2},{y - 14} Z' fill='#ffd166'/>"


def _bagirsak(x, y):
    return (f"<path d='M{x - 16},{y - 10} L{x + 16},{y - 10} C{x + 22},{y - 10} {x + 22},{y} {x + 16},{y} L{x - 16},{y} C{x - 22},{y} {x - 22},{y + 10} {x - 16},{y + 10} L{x + 14},{y + 10}' "
            "stroke='#c98b5a' stroke-width='6' fill='none' stroke-linecap='round'/>")


def _bos_bardak(x, y):
    return (f"<path d='M{x - 12},{y - 16} L{x + 12},{y - 16} L{x + 9},{y + 18} L{x - 9},{y + 18} Z' fill='none' stroke='#c9e6ff' stroke-width='2.5'/>"
            f"<path d='M{x - 8.6},{y + 14} L{x + 8.6},{y + 14} L{x + 8.3},{y + 17} L{x - 8.3},{y + 17} Z' fill='#5ab0ff'/>")


def _sabun(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-20' y='-10' width='40' height='22' rx='9' fill='#ff9ff3'/><ellipse cx='-6' cy='-4' rx='8' ry='3' fill='#fff' opacity='.4'/>"
            + "".join(f"<circle cx='{a}' cy='{b}' r='{r}' fill='#e6f4ff' opacity='.85' stroke='#fff' stroke-width='.8'/>" for a, b, r in
                      ((-14, -16, 5), (-4, -20, 7), (8, -16, 5), (16, -24, 4), (2, -30, 3.5)))
            + "</g>")


def _tablet(x, y, s=1.0):
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-15' y='-11' width='30' height='22' rx='3' fill='#2f3a66' stroke='#c9d3f2' stroke-width='2'/>"
            "<rect x='-12' y='-8' width='24' height='16' rx='1' fill='#5ab0ff' opacity='.7'/><circle cx='-4' cy='0' r='3' fill='#ffd166'/><rect x='1' y='-2' width='8' height='5' fill='#ff6b6b'/></g>")


# ---------- Sahne 1: böbrekler her gün çalışır + altı alışkanlık ----------
GIRIS = svg("Boşaltım sisteminin sağlığını etkileyen alışkanlıklar",
    GOVDE_IC
    + g("a-su", _su(62, 58, 1.3)) + yazi("l-su", 62, 100, ["Su içmek"], boy=12)
    + g("a-tabak", "<ellipse cx='62' cy='156' rx='28' ry='8' fill='#f1f3f9'/>" + _sebze(62, 140, 1.0)) + yazi("l-tabak", 62, 180, ["Dengeli", "beslenme"], boy=12, ara=13)
    + g("a-spor", kosan(62, 262, s=.85)) + yazi("l-spor", 62, 282, ["Spor"], boy=12)
    + g("a-sosyal", kisi(322, 86, govde="#f4a261", s=.9) + kisi(354, 86, govde="#ff9ff3", kiz=True, s=.9) + "<circle cx='338' cy='80' r='5' fill='#ffd166'/>")
    + yazi("l-sosyal", 338, 104, ["Sosyal faaliyet"], boy=12)
    + g("a-ekran", _tablet(338, 146, 1.3)) + yazi("l-ekran", 338, 180, ["Teknoloji", "bağımlılığı"], boy=12, ara=13, renk="#ff9aa5")
    + g("a-hijyen", _sabun(338, 246)) + yazi("l-hijyen", 338, 282, ["Kişisel hijyen"], boy=12)
)

# ---------- Sahne 2: yeterli su ----------
SU = svg("Yeterli su içmenin boşaltım sistemine etkileri",
    g("icen", kisi(62, 262, govde="#57d68d", sac="#5a3a22", kiz=True, s=1.7), gizli=False)
    + g("bardak", _su(94, 232, .9), gizli=False)
    + g("suakis", akis("M98,214 C112,180 124,160 138,140", 3, "#5aa9ff", "1") + akis("M104,218 C118,186 130,166 144,146", 1.6, "#9ad1ff", ".8"))
    + bob("bobrek", 165, 104, 3.0)
    + _tas("tas-b", 150, 112, 11) + _tas("tas-k", 150, 112, 4.5, gizli=True)
    + "<text x='160' y='178' text-anchor='middle' fill='#c9d3f2' font-size='12'>böbrek</text>"
    + satir("r1", 40, ["Böbrek taşı", "oluşumu azalır"])
    + satir("r2", 86, ["İdrar yolu", "enfeksiyonu azalır"])
    + satir("r3", 132, ["Bağırsaklar", "düzenli çalışır"])
    + satir("r4", 178, ["Sıvı dengesi korunur,", "ödem engellenir"])
    + satir("r5", 224, ["Vücut sıcaklığı", "düzenlenir"])
    + yazi("l-odem", 130, 292, ["Ödem: vücutta fazla sıvı birikmesi"], boy=11, renk="#9ad1ff")
    + yazi("t-akil", 300, 140, ["Gün içinde", "yeterli su iç!"], boy=16, renk="#9ad1ff", kalin=True, ara=20)
)

# ---------- Sahne 3: beslenme ve ilaç ----------
BESLENME = svg("Böbrekler için dengeli beslenme ve gereksiz ilaçtan kaçınma",
    yazi("l-denge", 74, 30, ["Yeterli ve dengeli"], boy=13, renk="#57d68d", kalin=True)
    + g("elma", _elma(56, 82, 1.1), gizli=False, tik=True)
    + g("havuc", _havuc(60, 156, 1.1), gizli=False, tik=True)
    + "<path d='M18,200 L106,200' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
    + g("ilac", _ilac(60, 240, 1.15), gizli=False, tik=True)
    + g("x-ilac", carpi(60, 240, 22)) + yazi("l-ilac", 60, 280, ["Gereksiz ilaç"], boy=12, renk="#ff9aa5", kalin=True)
    + bob("bobrek", 196, 150, 2.6)
    + "<text x='192' y='212' text-anchor='middle' fill='#c9d3f2' font-size='12'>böbrek</text>"
    + yazi("l-cok", 196, 88, ["daha çok çalışır"], boy=13, renk="#ff9aa5", kalin=True)
    + g("tp", _tuzluk(296, 66) + _yumurta(330, 70) + _et(368, 70))
    + yazi("l-tp", 332, 106, ["Tuz ve protein", "ağırlıklı gıdalar"], boy=12, ara=14)
    + g("sular", _sise(302, 174) + _sise(332, 174) + _sise(362, 174))
    + yazi("l-sular", 332, 214, ["Gereğinden", "fazla su"], boy=12, ara=14)
    + yazi("l-olcu", 268, 262, ["Ne az ne çok:", "yeterli olmalı"], boy=14, renk="#ffd166", kalin=True, ara=18)
)

# ---------- Sahne 4: spor ve sosyal faaliyetler ----------
SPOR = svg("Spor ve sosyal faaliyetlerin boşaltım sistemine etkisi",
    yazi("l-spor", 100, 28, ["Sportif faaliyetler"], boy=13, renk="#57d68d", kalin=True)
    + g("kosan", kosan(100, 186, s=1.35), gizli=False)
    + kalp_b("skalp", 170, 64, 1.6, gizli=True)
    + yazi("l-kalp", 170, 98, ["Kalp atışı", "hızlanır"], boy=12, renk="#ffd166", kalin=True, ara=14)
    + tup("d-akis", 18, 150, 240)
    + bob("sbob", 176, 240, 1.25)
    + yazi("l-hizli", 84, 272, ["Kan hızlı dolaşır"], boy=12, renk="#ffd166", kalin=True)
    + yazi("l-saglik", 172, 196, ["daha sağlıklı", "çalışır"], boy=11, renk="#8ff0b4", kalin=True, ara=13)
    + "<path d='M212,40 L212,290' stroke='#3e4c85' stroke-width='2' stroke-dasharray='4 6'/>"
    + yazi("l-sos", 306, 28, ["Sosyal faaliyetler"], boy=13, renk="#57d68d", kalin=True)
    + g("arkadas", kisi(268, 236, govde="#f4a261", sac="#3a3a3a", s=1.5) + kisi(344, 236, govde="#ff9ff3", kiz=True, s=1.5)
        + "<circle cx='306' cy='200' r='8' fill='#ffd166'/><path d='M299,197 Q306,202 313,197' stroke='#c99a06' stroke-width='1.2' fill='none'/>")
    + g("stres", _bulut(306, 84, 1.3))
    + yazi("l-stres", 306, 140, ["stres"], boy=12, renk="#c9d3f2")
    + yazi("l-uzak", 306, 120, ["Stresten uzak kal"], boy=13, renk="#8ff0b4", kalin=True)
)

# ---------- Sahne 5: ekran, hijyen ve çevremiz ----------
EKRAN = svg("Teknoloji bağımlılığı, kişisel hijyen ve çevreyi uyarmak",
    g("saat", "<circle cx='40' cy='60' r='20' fill='#f1f3f9' stroke='#9fb0e0' stroke-width='3'/><path d='M40,60 L40,46 M40,60 L51,66' stroke='#1b2340' stroke-width='3.2' stroke-linecap='round'/>")
    + yazi("l-uzun", 40, 98, ["saatlerce"], boy=12, renk="#ffd166", kalin=True)
    + g("kanepe", "<rect x='66' y='192' width='92' height='24' rx='8' fill='#6b7394'/><rect x='62' y='168' width='100' height='28' rx='10' fill='#7d86a8'/>", gizli=False)
    + g("kardes", oturan(108, 216, govde="#ff9ff3", sac="#5a3a22", s=1.15, sandalye=False, kol="one"), gizli=False)
    + g("tablet", _tablet(134, 168, .9), gizli=False)
    + yazi("l-hareketsiz", 196, 156, ["hareketsiz"], boy=12, renk="#ff9aa5", kalin=True)
    + tup("kakis", 14, 118, 262, sinif="")
    + bob("ebob", 140, 262, 1.15)
    + yazi("l-yavas", 66, 292, ["Kan akışı yavaşlar"], boy=11, renk="#ff9aa5", kalin=True)
    + g("f-row", _bos_bardak(214, 44) + _bulut(266, 40, .8) + _ay(312, 42) + _bagirsak(362, 42)
        + "".join(f"<text x='{x}' y='{78 + 12 * i}' text-anchor='middle' fill='#c9d3f2' font-size='10'>{t}</text>"
                  for x, ts in ((214, ["az su"]), (266, ["stres"]), (314, ["uyku", "bozukluğu"]), (362, ["bağırsak", "sorunları"])) for i, t in enumerate(ts)))
    + yazi("l-kontrol", 288, 122, ["Teknoloji kullanımını", "kontrol altında tut"], boy=12, renk="#8ff0b4", kalin=True, ara=15)
    + g("sabun", _sabun(250, 168))
    + yazi("l-hijyen", 250, 196, ["Kişisel hijyen"], boy=12, renk="#fff", kalin=True)
    + g("sen", kisi(356, 292, govde="#4f7cff", sac="#2b1d14", s=1.25))
    + g("balon", "<path d='M206,206 L322,206 Q330,206 330,214 L330,236 Q330,244 322,244 L332,256 L310,244 L214,244 Q206,244 206,236 L206,214 Q206,206 214,206 Z' fill='#f1f3f9'/>"
        "<text x='268' y='222' text-anchor='middle' fill='#1b2340' font-size='11' font-weight='700'>Hadi biraz ara ver,</text>"
        "<text x='268' y='237' text-anchor='middle' fill='#1b2340' font-size='11' font-weight='700'>su da iç!</text>")
)

IZLE = {
    "baslik": "Boşaltım sistemini koru",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 1, "c": "Tuz ve protein ağırlıklı beslenme böbrekleri daha {çok|az} çalıştırır."},
            {"i": 2, "c": "Düzenli spor kan dolaşımını {hızlandırır|yavaşlatır}, böbrekler daha sağlıklı çalışır."}],
    "bolumler": [
        {
            "baslik": "Böbrekler her gün çalışır",
            "sahne": GIRIS,
            "adimlar": [
                {"s": "Senin böbreklerin her gün kanını süzer. Kandan süzülen atık maddeler idrarı oluşturur.",
                 "ac": ["akis"], "vurgu": ["bobrek"], "isaret": "bobrek"},
                {"s": "Böbreklerin ve bütün boşaltım sisteminin sağlığını korumak için günlük alışkanlıkların önemlidir.",
                 "kapa": ["akis"], "vurgu": ["bobrek", "ureter", "mesane", "uretra"], "isaret": "mesane"},
                {"s": "Su içme alışkanlığının ve yeterli, dengeli beslenmenin boşaltım sisteminin sağlığına etkileri vardır.",
                 "ac": ["a-su", "l-su", "a-tabak", "l-tabak"], "vurgu": ["a-su", "a-tabak"], "isaret": "a-su"},
                {"s": "Sportif ve sosyal faaliyetler de boşaltım sisteminin sağlığını etkiler.",
                 "ac": ["a-spor", "l-spor", "a-sosyal", "l-sosyal"], "vurgu": ["a-spor", "a-sosyal"], "isaret": "a-sosyal"},
                {"s": "Teknoloji bağımlılığı ise boşaltım sistemi üzerinde olumsuz etkilere yol açabilir.",
                 "ac": ["a-ekran", "l-ekran"], "sinif": {"a-ekran": "+iz-kotu"}, "vurgu": ["a-ekran"], "isaret": "a-ekran"},
                {"s": "Kişisel hijyene, yani temizliğe özen göstermek de sağlıklı yaşam için çok önemlidir.",
                 "ac": ["a-hijyen", "l-hijyen"], "vurgu": ["a-hijyen"], "isaret": "a-hijyen"},
                {"s": "Akılda kalsın: Günlük alışkanlıkların boşaltım sisteminin sağlığını etkiler.",
                 "sinif": {"a-ekran": "-iz-kotu"}, "vurgu": ["a-su", "a-tabak", "a-spor", "a-sosyal", "a-hijyen"], "isaret": "a-su"},
            ],
            "ozet": [0, 2, 6],
            "ara": {"sonra": 3, "soru": "Dengeli beslenmeyi gösteren hangisi? Dokun.", "hedef": "a-tabak", "dokun": ["a-su", "a-tabak", "a-spor", "a-sosyal"]},
            "sor": {"soru": "Kanı süzen ve idrarı oluşturan organa dokun.", "hedef": "bobrek", "ad": "Böbrekler",
                    "ipucu": "Önceki konuda öğrendiğin dört organı düşün. İdrar hangisinde oluşuyordu?"},
        },
        {
            "baslik": "Yeterli su",
            "sahne": SU,
            "adimlar": [
                {"s": "Su içme alışkanlığının boşaltım sistemi üzerinde bazı etkileri vardır. Gün içinde yeterli miktarda su içmelisin.",
                 "ac": ["suakis"], "vurgu": ["bardak"], "isaret": "bardak"},
                {"s": "Yeterli su içmek; böbrek taşı oluşumu, idrar yolu enfeksiyonları gibi rahatsızlıkları azaltır.",
                 "ac": ["r1", "r2", "tas-k"], "kapa": ["tas-b"], "vurgu": ["bobrek"], "isaret": "r1"},
                {"s": "Bağırsakların düzenli çalışmasını sağlar. Toksinlerin, yani bazı zararlı maddelerin dışkı yoluyla atılmasını kolaylaştırır.",
                 "ac": ["r3"], "kapa": ["tas-k"], "vurgu": ["r3"], "isaret": "r3"},
                {"s": "Vücudun sıvı dengesini korur ve ödem oluşumunu engeller. Ödem, vücutta fazla sıvı birikmesidir.",
                 "ac": ["r4", "l-odem"], "vurgu": ["r4"], "isaret": "r4"},
                {"s": "Yeterli su, vücut sıcaklığını da düzenler.",
                 "ac": ["r5"], "vurgu": ["r5"], "isaret": "r5"},
                {"s": "Akılda kalsın: Gün içinde yeterli su iç, boşaltım sistemini koru.",
                 "kapa": ["r1", "r2", "r3", "r4", "r5", "l-odem", "suakis"], "ac": ["t-akil"], "vurgu": ["bardak"], "isaret": "bardak"},
            ],
            "ozet": [2, 3, 5],
            "ara": {"sonra": 3, "soru": "Hangi satır vücutta fazla su birikmediğini söylüyor? Dokun.", "hedef": "r4", "dokun": ["r1", "r2", "r3", "r4"]},
            "sor": {"soru": "Yeterli su, bazı zararlı maddelerin vücuttan hangi yolla atılmasını kolaylaştırır?",
                    "secenekler": ["Dışkı yoluyla", "Soluk verme yoluyla"], "dogru": 0,
                    "ipucu": "Su bağırsaklara yardım ediyordu. Bağırsaklar hangi atığı dışarı atar? Düşün."},
        },
        {
            "baslik": "Beslenme ve ilaç",
            "sahne": BESLENME,
            "adimlar": [
                {"s": "Yeterli ve dengeli beslenme, böbreklerin sağlığı için önemlidir.",
                 "ac": ["l-denge"], "vurgu": ["elma", "havuc", "bobrek"], "isaret": "elma"},
                {"s": "Tuz ve protein ağırlıklı gıdalarla beslenmek, böbreklerin daha çok çalışmasına neden olur.",
                 "ac": ["tp", "l-tp", "l-cok"], "sinif": {"bobrek": "+iz-kipir +iz-kotu"}, "vurgu": ["tp"], "isaret": "tp"},
                {"s": "Gereğinden fazla su içmek de böbreklerin daha çok çalışmasına neden olur.",
                 "ac": ["sular", "l-sular"], "vurgu": ["sular"], "isaret": "sular"},
                {"s": "Yani su da besin de ne az ne çok, yeterli olmalı.",
                 "ac": ["l-olcu"], "kapa": ["l-cok"], "sinif": {"bobrek": "-iz-kipir -iz-kotu +iz-iyi"}, "vurgu": ["bobrek"], "isaret": "bobrek"},
                {"s": "Böbreklerinin sağlığı için gereksiz ilaç kullanımından da kaçınmalısın.",
                 "ac": ["x-ilac", "l-ilac"], "vurgu": ["ilac"], "isaret": "ilac"},
                {"s": "Akılda kalsın: Dengeli beslen. Tuz ve protein ağırlıklı gıdalar ve gereğinden fazla su, böbrekleri daha çok çalıştırır.",
                 "kapa": ["x-ilac", "l-ilac", "l-olcu"], "sinif": {"bobrek": "-iz-iyi"}, "vurgu": ["tp", "sular"], "isaret": "tp"},
            ],
            "ozet": [1, 2, 4],
            "ara": {"sonra": 2, "soru": "Fazla içilince böbreği çok çalıştıran hangisi? Dokun.", "hedef": "sular", "dokun": ["elma", "tp", "sular"], "es": {"havuc": "elma"}},
            "sor": {"soru": "Böbreklerini korumak için gereksiz yere kullanmaman gereken şeye dokun.", "hedef": "ilac", "ad": "Gereksiz ilaç",
                    "ipucu": "Elma ve havuç böbreklere iyi gelir. Kuark böbrekler için neyi gereksiz yere kullanmamamızı söylemişti? Hatırla."},
        },
        {
            "baslik": "Spor ve sosyal faaliyetler",
            "sahne": SPOR,
            "adimlar": [
                {"s": "Sportif faaliyetler böbrek sağlığını olumlu etkiler.",
                 "ac": ["l-spor"], "vurgu": ["kosan"], "isaret": "kosan"},
                {"s": "Düzenli olarak yapılan egzersiz, kan dolaşımını ve kalp atışını hızlandırır.",
                 "ac": ["skalp", "l-kalp", "l-hizli"], "sinif": {"d-akis": "-iz-agir +iz-hizli", "skalp": "+iz-atis"},
                 "vurgu": ["skalp"], "isaret": "skalp", "sure": 4200},
                {"s": "Böylece böbrekler daha sağlıklı çalışır.",
                 "ac": ["l-saglik"], "sinif": {"sbob": "+iz-iyi"}, "vurgu": ["sbob"], "isaret": "sbob"},
                {"s": "Sosyal faaliyetler de kişinin genel sağlığı üzerinde doğrudan etkilidir.",
                 "ac": ["l-sos", "arkadas"], "vurgu": ["arkadas"], "isaret": "arkadas"},
                {"s": "Stres, vücutta birçok olumsuz etkiye yol açabilir.",
                 "ac": ["stres", "l-stres"], "vurgu": ["stres"], "isaret": "stres"},
                {"s": "İnsanlar sosyal faaliyetlerle stresten uzak kalır. Bu da boşaltım sisteminin sağlığını korumak için önemlidir.",
                 "kapa": ["stres", "l-stres"], "ac": ["l-uzak"], "sinif": {"arkadas": "+iz-iyi"}, "vurgu": ["arkadas"], "isaret": "arkadas"},
                {"s": "Akılda kalsın: Spor ve sosyal faaliyetler boşaltım sisteminin sağlığına iyi gelir.",
                 "kapa": ["skalp", "l-kalp", "l-hizli", "l-saglik", "l-uzak"], "sinif": {"d-akis": "-iz-hizli +iz-agir", "sbob": "-iz-iyi", "arkadas": "-iz-iyi"},
                 "vurgu": ["kosan", "arkadas"], "isaret": "kosan"},
            ],
            "ozet": [1, 2, 5],
            "ara": {"sonra": 4, "soru": "Vücudu olumsuz etkileyen hangisi? Dokun.", "hedef": "stres", "dokun": ["kosan", "arkadas", "stres"]},
            "sor": {"soru": "Egzersiz yaparken kalp atışına ne olur?",
                    "secenekler": ["Hızlanır", "Yavaşlar"], "dogru": 0,
                    "ipucu": "Koşarken elini göğsüne koysan kalbini nasıl hissederdin? Düşün."},
        },
        {
            "baslik": "Ekran, hijyen ve çevren",
            "sahne": EKRAN,
            "adimlar": [
                {"s": "Teknoloji bağımlılığı, boşaltım sistemi üzerinde olumsuz etkilere yol açabilir.",
                 "ac": ["saat", "l-uzun"], "vurgu": ["tablet"], "isaret": "tablet"},
                {"s": "Teknoloji bağımlısı kişiler ekran başında uzun süre hareketsiz kalabilir. Hareketsizlik kan akış hızını yavaşlatabilir.",
                 "ac": ["l-hareketsiz", "l-yavas"], "sinif": {"kakis": "+iz-agir"}, "vurgu": ["kardes"], "isaret": "kakis"},
                {"s": "Az su içmek, stres, uyku bozuklukları ve bağırsak sorunları da böbreklerin verimli çalışmasını engelleyebilir.",
                 "ac": ["f-row"], "sinif": {"ebob": "+iz-kotu"}, "vurgu": ["f-row"], "isaret": "f-row"},
                {"s": "Bu nedenle teknoloji kullanımını kontrol altında tutmak, boşaltım sisteminin sağlığını korumak için önemlidir.",
                 "kapa": ["f-row", "saat", "l-uzun", "l-hareketsiz", "l-yavas"], "ac": ["l-kontrol"], "sinif": {"ebob": "-iz-kotu"},
                 "vurgu": ["l-kontrol"], "isaret": "l-kontrol"},
                {"s": "İdrar yolu rahatsızlıkları yaşamamak için kişisel hijyenine, yani temizliğine de dikkat etmelisin.",
                 "ac": ["sabun", "l-hijyen"], "kapa": ["l-kontrol"], "vurgu": ["sabun"], "isaret": "sabun"},
                {"s": "Günlük davranışlarını gözden geçir, yanlış olanları düzelt. Çevreni de uyararak farkındalık oluştur.",
                 "ac": ["sen", "balon"], "vurgu": ["balon"], "isaret": "balon"},
                {"s": "Akılda kalsın: Ekran süreni kontrol et, hareket et, temizliğine dikkat et.",
                 "kapa": ["balon", "sen"], "vurgu": ["tablet", "sabun"], "isaret": "sabun"},
            ],
            "ozet": [1, 4, 5],
            "ara": {"sonra": 2, "soru": "Az su içmek hangi organı zorlar? Dokun.", "hedef": "ebob", "dokun": ["ebob", "tablet", "saat"], "gizle": ["f-row"]},
            "sor": {"soru": "Kardeşin saatlerdir tablet oynuyor ve hiç su içmedi. Onun boşaltım sisteminin sağlığı için ne yapabilirsin?",
                    "secenekler": ["Oyunu bitene kadar beklerim, bir şey demem", "Onu uyarıp ara vermesini ve su içmesini söylerim"], "dogru": 1,
                    "ipucu": "Kuark çevremizdekiler için ne yapmamızı söylemişti? Hatırla."},
        },
    ],
    "kartlar": {
        "Yeterli Su İçmek": {"bolum": 1, "kadar": 2, "vurgu": ["bardak", "r1", "r2"], "klip": [0, 5]},
        "Dengeli Beslenme": {"bolum": 2, "kadar": 3, "vurgu": ["tp", "sular", "bobrek"], "klip": [0, 4]},
        "Sportif Faaliyetler": {"bolum": 3, "kadar": 3, "vurgu": ["kosan", "skalp", "sbob"], "klip": [0, 3]},
        "Sosyal Faaliyetler": {"bolum": 3, "kadar": 6, "vurgu": ["arkadas", "l-uzak"], "klip": [3, 6]},
        "Teknoloji Bağımlılığı": {"bolum": 4, "kadar": 3, "vurgu": ["tablet", "f-row"], "klip": [0, 4]},
        "Kişisel Hijyen": {"bolum": 4, "kadar": 5, "vurgu": ["sabun"], "klip": [4, 5]},
    },
}
