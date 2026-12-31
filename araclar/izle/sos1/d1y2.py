# Sosyal Bilgiler 1. Dönem 2. Yazılı (Senaryo 1) — "Hatırla ve Tekrarla" animasyonları (1 Ocak 2027). Dersin robotu PUSULA (kaplumbağa) sahnenin içinde.
# 10 kısa bölüm; konu başına 2–3. Yazılı verisi (araclar/yazili/sos1_d1y2.py) kazanımda "anim": [bölüm sıraları] ile bağlar; oynatan: defter.js yzHatirla.
# Kaynak: ders kitabı s. 58–65, 69–76, 93–97, 101, 122–130, 142 ve MEB çözümleri (soru 4–10). "Devşirme" kitapta geçmez, MEB çözümünden. Tarihî kişilerin yüzü çizilmez, simge figürdür.
import json, os, runpy
BU = os.path.dirname(os.path.abspath(__file__))
H = runpy.run_path(os.path.join(BU, "..", "tr2", "_hak.py"))
M = runpy.run_path(os.path.join(BU, "..", "mat1", "_t2.py"))
koy, kisi, KOYU = H["koy"], H["kisi"], H["KOYU"]
yazi, kay, svg = M["yazi"], M["kay"], M["svg"]
SARI, ACIK, SOLUK, YESIL, MAVI, PEMBE, MOR = "#f2c14e", "#f5f6fa", "#9aa3bf", "#7be0b0", "#8fc1ff", "#ff9fb8", "#c3b0ff"
PB = (372, 268)
_bot = json.load(open(os.path.join(BU, "..", "..", "..", "public", "sos1", "ders.json"), encoding="utf-8"))["bot"]["svg"]
PUSULA_IC = _bot[_bot.index(">") + 1:_bot.rindex("</svg>")]


def pusula(x, y): return f"<g id='pusula' transform='translate({x:.0f} {y:.0f})'><g transform='translate(-18 -18) scale(.56)'>{PUSULA_IC}</g></g>"


class Sahne:
    """Bölümü kurar. Pusula her adımda anlattığı yere gider: git=(x, y); zip=[(x, y)…] art arda durur."""
    def __init__(s, baslik, etiket, ic, bas=PB):
        s.b, s.et, s.ic, s.yer, s.bas, s.yol, s.ad = baslik, etiket, ic, bas, bas, "", []

    def de(s, soz, git=None, zip=None, **k):
        a = {"s": soz}
        for x in ("ac", "kapa", "vurgu", "sinif"):
            if k.get(x): a[x] = k[x]
        N = zip or ([git] if git else [])
        if N:
            y = []
            for (x, yy) in N:
                i = f"y-p{s.yol.count('<path')}"; x0, y0 = s.yer
                s.yol += kay(i, x0, y0, x, yy, (x0 + x) / 2, max(20, min(y0, yy) - 30)); y.append(i); s.yer = (x, yy)
            a["yol"] = {"n": "pusula", "p": y}
        s.ad.append(a); return s

    def bitir(s, soru, sec, dogru, ipucu, ara=None):
        r = {"baslik": s.b, "sahne": svg(s.et, s.ic + s.yol + pusula(*s.bas)), "adimlar": s.ad, "ozet": [1, len(s.ad) - 2],
             "sor": {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu}}
        if ara: r["ara"] = ara
        return r


def g(id_, ic, gizli=True): return f"<g id='{id_}'" + (" class='iz-gizli'" if gizli else "") + f">{ic}</g>"
def kutu(id_, x, y, w, h, t, renk=SARI, boy=15, gizli=True, zemin="#26305a"):
    T = [t] if isinstance(t, str) else t
    return g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{zemin}' stroke='{renk}' stroke-width='2'/>"
             + "".join(yazi(None, x + w / 2, y + h / 2 + boy * .36 + (i - (len(T) - 1) / 2) * (boy + 5), a, renk, boy) for i, a in enumerate(T)), gizli)
def kagit(id_, y, t, gizli=True, x=20, w=320, boy=15):
    T = [t] if isinstance(t, str) else t; h = 16 + len(T) * (boy + 5)
    return g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill='#fdf8ea' stroke='#d9c98f' stroke-width='1.5'/>"
             + "".join(yazi(None, x + 12, y + 8 + (i + 1) * (boy + 5) - 6, a, "#1b2340", boy, hiza="start") for i, a in enumerate(T)), gizli)
def ok(id_, x1, y, x2, renk=SOLUK, gizli=True): return g(id_, f"<path d='M{x1},{y} H{x2 - 6}' stroke='{renk}' stroke-width='3'/><path d='M{x2 - 8},{y - 6} L{x2},{y} L{x2 - 8},{y + 6} Z' fill='{renk}'/>", gizli)
def yer(y, x=20, w=322): return g("yer", f"<rect x='{x}' y='{y}' width='{w}' height='6' rx='3' fill='#3a4570'/>", False)
def art(x, y): return f"<circle cx='{x}' cy='{y}' r='12' fill='#1f6b45' stroke='#7be0b0' stroke-width='2'/><path d='M{x - 6},{y} H{x + 6} M{x},{y - 6} V{y + 6}' stroke='#fff' stroke-width='3' stroke-linecap='round'/>"
def eksi(x, y): return f"<circle cx='{x}' cy='{y}' r='12' fill='#8a2f45' stroke='#ff9fb8' stroke-width='2'/><path d='M{x - 6},{y} H{x + 6}' stroke='#fff' stroke-width='3' stroke-linecap='round'/>"

S = f"stroke='{KOYU}' stroke-width='1.5'"
# ---- çizimler: taban ortası (0, 0) ----
def telefon(): return f"<rect x='-15' y='-54' width='30' height='54' rx='5' fill='#2b2f42' stroke='#cfd8ea' stroke-width='2'/><rect x='-11' y='-47' width='22' height='38' fill='#8fc1ff'/><path d='M-6,-36 H6 M-6,-29 H4 M-6,-22 H6' stroke='#1b2340' stroke-width='2.6' stroke-linecap='round'/><circle cy='-4.5' r='2' fill='#cfd8ea'/>"
def ucak(): return f"<path d='M-34,-24 L-24,-24 L-16,-16 L2,-18 L-10,-38 L0,-38 L20,-20 Q36,-22 38,-14 Q34,-8 20,-9 L0,8 L-8,8 L2,-9 L-18,-8 Q-28,-9 -34,-24 Z' fill='#eef3ff' {S}/><path d='M24,-16 h6' stroke='#3b6fc4' stroke-width='3'/>"
def koli(): return f"<rect x='-22' y='-34' width='44' height='34' fill='#c98f4a' {S}/><path d='M-22,-34 L-14,-44 H30 L22,-34 Z' fill='#e0ab66' {S}/><path d='M22,-34 L30,-44 V-10 L22,0 Z' fill='#a9713a' {S}/><rect x='-5' y='-34' width='10' height='12' fill='#fdf3dc'/>"
def sofra(): return f"<rect x='-52' y='-26' width='104' height='8' rx='3' fill='#a9713a' {S}/><path d='M-40,-18 V0 M40,-18 V0' stroke='#a9713a' stroke-width='6'/><ellipse cx='-14' cy='-28' rx='14' ry='4' fill='#fff' {S}/><path d='M-24,-30 a10,9 0 0 1 20,0 Z' fill='#e88a5a' {S}/><ellipse cx='22' cy='-28' rx='10' ry='3.4' fill='#fff' {S}/>"
def virus(): return "".join(f"<path d='M0,0 L{x},{y}' stroke='#ff7b7b' stroke-width='3.6'/><circle cx='{x}' cy='{y}' r='4' fill='#ff7b7b'/>" for x, y in ((0, -24), (17, -17), (24, 0), (17, 17), (0, 24), (-17, 17), (-24, 0), (-17, -17))) + f"<circle r='15' fill='#e0565b' {S}/>"
def gemi(): return f"<path d='M-62,-18 H62 L48,4 H-50 Z' fill='#b5493a' {S}/><rect x='30' y='-42' width='20' height='24' fill='#eef3ff' {S}/><rect x='34' y='-37' width='12' height='6' fill='#8fc1ff'/>" + "".join(f"<path d='M{x - 14},-18 Q{x},-40 {x + 14},-18 Z' fill='#f2c14e' {S}/>" for x in (-42, -14, 13)) + "<path d='M-70,8 q10,-7 20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0' stroke='#4f9be0' stroke-width='4' fill='none'/>"
def hastane(): return f"<rect x='-28' y='-46' width='56' height='46' fill='#eef3ff' {S}/><rect x='-32' y='-52' width='64' height='8' fill='#9fb0d8' {S}/><path d='M0,-42 V-26 M-8,-34 H8' stroke='#e0565b' stroke-width='5'/><rect x='-7' y='-18' width='14' height='18' fill='#6d86c9' {S}/><rect x='-23' y='-20' width='10' height='9' fill='#8fc1ff'/><rect x='13' y='-20' width='10' height='9' fill='#8fc1ff'/>"
def cadir(): return f"<path d='M-30,0 L0,-42 L30,0 Z' fill='#f7f2e6' {S}/><path d='M-8,0 L0,-24 L8,0 Z' fill='#9aa3bf'/><path d='M0,-42 V-50' stroke='#cfd8ea' stroke-width='3'/>"
def baret(): return f"<path d='M-26,-6 a26,24 0 0 1 52,0 Z' fill='#ff8a3a' {S}/><rect x='-32' y='-8' width='64' height='8' rx='4' fill='#e0701f' {S}/><path d='M-5,-28 H5 V-8 H-5 Z' fill='#ffd166'/>"
def ev(renk="#f4ecd4"): return f"<rect x='-22' y='-28' width='44' height='28' fill='{renk}' {S}/><path d='M-28,-28 L0,-50 L28,-28 Z' fill='#c0563a' {S}/><rect x='-6' y='-18' width='12' height='18' fill='#8a5a2e' {S}/>"
def sarik(k=1.0, renk="#c0563a"): return koy(kisi(0, 0, renk, 1) + f"<ellipse cx='0' cy='-44' rx='10' ry='6' fill='#fff' stroke='{KOYU}' stroke-width='1'/><path d='M-4,-48 Q0,-56 4,-48 Z' fill='#e0565b' stroke='{KOYU}' stroke-width='.8'/>", 0, 0, k)
def saray(): return f"<rect x='-46' y='-40' width='92' height='40' fill='#efe6cf' {S}/><path d='M-50,-40 H50 L42,-50 H-42 Z' fill='#7d6a3a' {S}/><path d='M-16,-50 A16,16 0 0 1 16,-50 Z' fill='#93a2c6' {S}/><path d='M-10,0 V-18 A10,10 0 0 1 10,-18 V0 Z' fill='#5a3416' {S}/>" + "".join(f"<path d='M{x - 6},-12 V-24 A6,6 0 0 1 {x + 6},-24 V-12 Z' fill='#6d86c9' {S}/>" for x in (-32, 32))
def sur(): return f"<path d='M-54,0 V-40 H-44 V-34 H-34 V-40 H-24 V-34 H-14 V-40 H-4 V-34 H6 V-40 H16 V-34 H26 V-40 H36 V-34 H46 V-40 H56 V0 Z' fill='#b9b09a' {S}/><path d='M-10,0 V-14 A11,11 0 0 1 12,-14 V0 Z' fill='#5a3416' {S}/><path d='M-50,-22 H-20 M-46,-12 H-22 M22,-24 H50 M20,-12 H48' stroke='#8d8570' stroke-width='2'/>"
def press(): return f"<rect x='-32' y='-58' width='8' height='58' fill='#8a5a2e' {S}/><rect x='24' y='-58' width='8' height='58' fill='#8a5a2e' {S}/><rect x='-36' y='-64' width='72' height='9' fill='#a9713a' {S}/><path d='M0,-55 V-34 M-16,-48 H16' stroke='#cfd8ea' stroke-width='5' stroke-linecap='round'/><rect x='-20' y='-34' width='40' height='8' fill='#cfd8ea' {S}/><rect x='-24' y='-18' width='48' height='9' fill='#a9713a' {S}/><rect x='-18' y='-23' width='36' height='5' fill='#fff' {S}/>"
def kitaplar(n=3): return "".join(f"<rect x='{-18 + (i % 2) * 3}' y='{-9 - i * 9}' width='36' height='9' rx='2' fill='{('#e0565b', '#4f9be0', '#2f9e6e', '#f2c14e', '#c86bd6', '#e88a5a')[i % 6]}' {S}/>" for i in range(n))
def alev(): return f"<path d='M-14,0 Q-24,-18 -8,-34 Q-8,-22 0,-22 Q-2,-40 8,-48 Q8,-30 16,-22 Q24,-8 12,0 Z' fill='#ff8a3a' {S}/><path d='M-6,0 Q-10,-12 0,-20 Q10,-12 6,0 Z' fill='#ffd166'/>"
def asker(k=1.0, renk="#3b6fc4"): return koy(kisi(0, 0, renk, 1, sapka="kep") + "<path d='M15,2 V-50' stroke='#c98f4a' stroke-width='3' stroke-linecap='round'/><path d='M12,-48 L15,-60 L18,-48 Z' fill='#cfd8ea'/>", 0, 0, k)
def fabrika(renk="#9fb0d8"): return f"<path d='M-40,0 V-30 L-20,-42 V-30 L0,-42 V-30 L20,-42 V-30 H40 V0 Z' fill='{renk}' {S}/><rect x='24' y='-62' width='10' height='32' fill='#b5493a' {S}/><circle cx='32' cy='-70' r='6' fill='#cfd8ea' opacity='.8'/><circle cx='42' cy='-76' r='8' fill='#cfd8ea' opacity='.6'/><path d='M-30,-18 h12 M-8,-18 h12 M14,-18 h12' stroke='#ffe9a8' stroke-width='9'/>"
def tezgah(): return f"<rect x='-30' y='-34' width='60' height='34' fill='#e9d2a0' {S}/><path d='M-36,-34 L-28,-48 H28 L36,-34 Z' fill='#2f9e6e' {S}/><rect x='-24' y='-20' width='26' height='20' fill='#a9713a' {S}/><rect x='8' y='-26' width='16' height='12' fill='#8fc1ff' {S}/>"
def kumas(renk): return f"<ellipse cx='-14' cy='-9' rx='5' ry='9' fill='#fff' {S}/><path d='M-14,-18 H16 A5,9 0 0 1 16,0 H-14 A5,9 0 0 0 -14,-18 Z' fill='{renk}' {S}/>"
def fiyat(t, renk): return f"<path d='M-28,-11 H20 L30,0 L20,11 H-28 Z' fill='#fdf8ea' stroke='{renk}' stroke-width='2.4'/>" + yazi(None, -5, 5, t, "#1b2340", 14)


# ================= 1. Küreselleşme: iyi yanları =================
B1 = Sahne("Küreselleşme: iyi yanları", "Hızlı iletişim, kolay yolculuk, kolay alışveriş",
           kutu("ta", 20, 16, 324, 34, "Küreselleşme: dünya birbirine bağlandı", ACIK, 16, False) + yer(128)
           + g("r1", koy(telefon(), 74, 128, 1.15)) + g("r2", koy(ucak(), 182, 106, 1.1)) + g("r3", koy(koli(), 288, 128, 1.15))
           + kutu("a1", 20, 142, 104, 44, ["hızlı ve", "kolay iletişim"], MAVI, 14) + kutu("a2", 130, 142, 104, 44, ["birkaç saatte", "uzak ülke"], YESIL, 14) + kutu("a3", 240, 142, 104, 44, ["başka ülkeden", "alışveriş"], PEMBE, 14)
           + g("ar", art(110, 72) + art(222, 72) + art(330, 72))
           + kutu("cv", 20, 200, 324, 50, ["Olumlu: Arkadaşıyla konuşur, çünkü", "telefonla saniyeler içinde haberleşir."], SARI, 16)
           + g("soruOrn", kagit("so1", 60, ["Ayşe Meksika'daki arkadaşı Maria'ya", "saniyeler içinde türkü gönderdi."], False, w=340)))
B1.de("Küreselleşme, dünyanın birbirine daha bağlı hâle gelmesidir. Önce iyi yanlarına bakalım.", git=(364, 40), vurgu=["ta"])
B1.de("Birincisi iletişim. Uzaktaki arkadaşınla saniyeler içinde konuşursun. Hızlı ve kolay.", ac=["r1", "a1"], git=(118, 90), vurgu=["r1", "a1"])
B1.de("İkincisi ulaşım. Eskiden aylar süren yolculuk şimdi birkaç saat.", ac=["r2", "a2"], git=(228, 82), vurgu=["r2", "a2"])
B1.de("Üçüncüsü alışveriş. Evden çıkmadan başka bir ülkeden ürün alınabiliyor.", ac=["r3", "a3"], git=(364, 84), vurgu=["r3", "a3"])
B1.de("Bunların hepsi olumlu. Yani hayatı kolaylaştırıyor.", ac=["ar"], zip=[(150, 90), (362, 110)], vurgu=["a1", "a2", "a3"])
B1.de("Soru gerekçe isterse çünkü ile bağlarım: Arkadaşıyla konuşur, çünkü telefonla saniyeler içinde haberleşir.", ac=["cv"], git=(364, 224), vurgu=["cv"])
B1.de("Akılda kalsın: Hızlı iletişim, kolay yolculuk, kolay alışveriş.", zip=[(118, 90), (228, 82), (364, 84)], vurgu=["a1", "a2", "a3"])
B1.de("Şimdi sıra sende. Ayşe'yi oku.", kapa=["ta", "yer", "r1", "r2", "r3", "a1", "a2", "a3", "ar", "cv"], ac=["soruOrn"], git=PB)
B1 = B1.bitir("Bu hangi alandaki olumlu etki?", ["Ulaşım", "İletişim"], 1, "Ayşe yerinden kalktı mı? Türkü nasıl gitti?",
              ara={"sonra": 3, "soru": "Ulaşımla ilgili resim hangisi? Dokun.", "hedef": "r2", "dokun": ["r1", "r2", "r3"], "gizle": ["a1", "a2", "a3"]})

# ================= 2. Küreselleşme: kötü yanları =================
B2 = Sahne("Küreselleşme: kötü yanları", "Aile sohbeti azalır, gelenekler zayıflar, hastalıklar hızlı yayılır",
           yer(128) + g("r1", koy(sofra(), 82, 128, 1) + koy(kisi(0, 0, "#c86bd6"), 40, 104, .95) + koy(telefon(), 122, 102, .7))
           + g("r2", koy(ev(), 208, 128, 1.2) + "<path d='M236,60 L262,88 M262,60 L236,88' stroke='#ff7b7b' stroke-width='5' stroke-linecap='round'/>") + g("r3", koy(virus(), 304, 94, 1.05))
           + kutu("a1", 20, 142, 116, 44, ["aile sohbeti", "azalır"], MAVI, 14.5) + kutu("a2", 142, 142, 110, 44, ["gelenekler", "zayıflar"], YESIL, 14.5) + kutu("a3", 258, 142, 88, 44, ["hastalık", "hızlı yayılır"], PEMBE, 13)
           + g("ek", eksi(28, 24) + yazi(None, 48, 30, "Olumsuz etkiler", ACIK, 17, hiza="start"), False)
           + kutu("cv", 20, 200, 324, 50, ["Olumsuz: Ailesiyle sohbeti azaldı,", "çünkü saatlerce video izliyor."], SARI, 16)
           + kutu("iki", 20, 258, 324, 30, "Bir olumlu + bir olumsuz = tam cevap", ACIK, 15)
           + g("soruOrn", kagit("so2", 60, ["Kerem mahallede arkadaşlarıyla", "oynamıyor."], False, w=340)))
B2.de("Şimdi kötü yanlarına bakalım. Soruda bunlara olumsuz etki denir.", git=(230, 26), vurgu=["ek"])
B2.de("Yemekte bile telefona bakınca aile sohbeti azalır. Aile içi iletişim zayıflar.", ac=["r1", "a1"], git=(160, 82), vurgu=["r1", "a1"])
B2.de("Bayram ziyareti gibi geleneklerimiz de zayıflar. Popüler kültür onların yerini alabilir.", ac=["r2", "a2"], git=(180, 60), vurgu=["r2", "a2"])
B2.de("Bir de hastalıklar var. İnsanlar çok dolaştığı için hastalık da hızlı yayılır.", ac=["r3", "a3"], git=(364, 92), vurgu=["r3", "a3"])
B2.de("Cevabı metinden kuruyorum: Ailesiyle sohbeti azaldı, çünkü saatlerce video izliyor.", ac=["cv"], git=(364, 224), vurgu=["cv"])
B2.de("Dikkat! Soru çoğu zaman ikisini birden ister. Bir olumlu, bir olumsuz yaz.", ac=["iki"], git=(364, 262), vurgu=["iki"])
B2.de("Akılda kalsın: Aile sohbeti azalır, gelenekler zayıflar, hastalık hızlı yayılır.", zip=[(160, 82), (180, 60), (364, 92)], vurgu=["a1", "a2", "a3"])
B2.de("Şimdi sıra sende. Kerem'e bak.", kapa=["ek", "yer", "r1", "r2", "r3", "a1", "a2", "a3", "cv", "iki"], ac=["soruOrn"], git=PB)
B2 = B2.bitir("Hangi neden buraya uyar?", ["Çünkü hep bilgisayarda oynuyor.", "Çünkü hava çok güzel."], 0, "Küreselleşme ve teknolojiyle ilgili olanı ara.",
              ara={"sonra": 3, "soru": "Aile sohbeti hangi resimde azalmış? Dokun.", "hedef": "r1", "dokun": ["r1", "r2", "r3"], "gizle": ["a1", "a2", "a3"]})

# ================= 3. Türkiye ara bulucu =================
B3 = Sahne("Türkiye ara bulucu", "Rusya ile Ukrayna masada; tahıl gemisi; açlık sorunu azalır",
           yer(118) + g("sol", koy(kisi(0, 0, "#4f7cff"), 66, 116, 1.35) + yazi(None, 66, 142, "Rusya", ACIK, 15), False) + g("sag", koy(kisi(0, 0, "#f2c14e"), 298, 116, 1.35) + yazi(None, 298, 142, "Ukrayna", ACIK, 15), False)
           + g("kav", "<path d='M100,70 L122,82 L108,90 L130,102' stroke='#ff7b7b' stroke-width='4' fill='none'/><path d='M264,70 L242,82 L256,90 L234,102' stroke='#ff7b7b' stroke-width='4' fill='none'/>", False)
           + g("orta", koy(kisi(0, 0, "#e0565b"), 182, 90, 1.25) + f"<rect x='118' y='88' width='128' height='9' rx='3' fill='#a9713a' {S}/><path d='M132,97 V118 M232,97 V118' stroke='#a9713a' stroke-width='6'/>" + yazi(None, 182, 142, "Türkiye", SARI, 16))
           + kutu("rol", 110, 10, 144, 28, "ara bulucu", SARI, 17) + g("gem", koy(gemi(), 92, 206, 1)) + ok("o1", 168, 194, 200, YESIL) + kutu("ac", 206, 172, 138, 44, ["tahıl ulaştı,", "açlık azaldı"], YESIL, 15)
           + kutu("cv", 20, 232, 324, 50, ["Ara bulucu oldu. Tahıl ulaştı,", "açlık sorunu azaldı."], SARI, 16)
           + g("soruOrn", kagit("so3", 60, ["Türkiye, anlaşamayan iki ülkeyi", "aynı masada buluşturdu."], False, w=340)))
B3.de("Rusya ile Ukrayna arasında savaş vardı. Tahıl gemileri Karadeniz'den çıkamıyordu.", git=(182, 60), vurgu=["sol", "sag"])
B3.de("Türkiye iki tarafı masada buluşturdu. Bu rolün adı ara bulucu.", kapa=["kav"], ac=["orta", "rol"], git=(364, 40), vurgu=["orta", "rol"])
B3.de("Anlaşma İstanbul'da imzalandı. Tahıl gemileri yola çıktı.", ac=["gem"], git=(180, 172), vurgu=["gem"])
B3.de("Tahıl, ihtiyacı olan ülkelere ulaştı. Böylece açlık sorunu azaldı.", ac=["o1", "ac"], git=(364, 194), vurgu=["ac"])
B3.de("Rol sorulursa ara bulucu yazarım. Katkı sorulursa neyin azaldığını yazarım.", ac=["cv"], git=(364, 256), vurgu=["cv"])
B3.de("Akılda kalsın: Türkiye ara bulucu olur, dünya barışına katkı sağlar.", zip=[(364, 40), (364, 194)], vurgu=["rol", "ac"])
B3.de("Şimdi sıra sende.", kapa=["yer", "sol", "sag", "orta", "rol", "gem", "o1", "ac", "cv"], ac=["soruOrn"], git=PB)
B3 = B3.bitir("Türkiye burada ne yaptı?", ["Bir tarafı tuttu.", "Ara buluculuk yaptı."], 1, "Türkiye tek tarafla mı konuştu, iki tarafla da mı?",
              ara={"sonra": 3, "soru": "Ara bulucu olan ülke hangisi? Dokun.", "hedef": "orta", "dokun": ["sol", "sag", "orta"], "gizle": ["rol", "cv"]})

# ================= 4. TİKA, Kızılay, AFAD =================
UCK = [("TİKA", ["okul, hastane yapar,", "su kuyusu açar"], MAVI), ("Türk Kızılay", ["gıda, çadır, giyim", "götürür"], PEMBE), ("AFAD", ["afette arama", "kurtarma yapar"], SARI)]
B4 = Sahne("TİKA, Kızılay, AFAD", "Üç kuruluş ve yaptıkları iş",
           "".join(kutu(f"k{i}", 20, 22 + i * 74, 104, 52, a, r, 16, False) + kutu(f"i{i}", 204, 22 + i * 74, 142, 52, b, r, 14) for i, (a, b, r) in enumerate(UCK))
           + g("r0", koy(hastane(), 164, 73, .95)) + g("r1", koy(cadir(), 164, 147, .95)) + g("r2", koy(baret(), 164, 216, .95))
           + kutu("cv", 20, 244, 324, 40, "Adını yaz, yanına işini yaz.", ACIK, 17)
           + g("soruOrn", koy(cadir(), 140, 160, 2) + koy(koli(), 250, 160, 1.6)))
B4.de("Türkiye'nin dünyaya yardım eden kuruluşları var. Üçünü bilmek yeter.", zip=[(140, 40), (140, 118), (140, 190)], vurgu=["k0", "k1", "k2"])
B4.de("TİKA kalıcı işler yapar. Okul, hastane yapar. Su kuyusu açar.", ac=["r0", "i0"], git=(364, 48), vurgu=["k0", "i0"])
B4.de("Türk Kızılay acil yardım götürür. Gıda, çadır, giyim.", ac=["r1", "i1"], git=(364, 122), vurgu=["k1", "i1"])
B4.de("AFAD afette koşar. Arama kurtarma yapar, yardımları yönetir.", ac=["r2", "i2"], git=(364, 196), vurgu=["k2", "i2"])
B4.de("Yalnız adını yazarsam cevabım eksik kalır. Yanına yaptığı işi de yazıyorum.", ac=["cv"], git=(364, 262), vurgu=["cv"])
B4.de("Akılda kalsın: TİKA okul, hastane. Kızılay gıda, çadır. AFAD arama kurtarma.", zip=[(364, 48), (364, 122), (364, 196)], vurgu=["i0", "i1", "i2"])
B4.de("Şimdi sıra sende. Resme bak.", kapa=["cv"] + [f"{h}{i}" for h in "kir" for i in range(3)], ac=["soruOrn"], git=PB)
B4 = B4.bitir("Çadır ve gıda kolisi götüren kim?", ["Türk Kızılay", "TİKA"], 0, "Bu acil bir yardım. Okul ya da kuyu değil.",
              ara={"sonra": 3, "soru": "Afette arama kurtarma yapan hangisi? Dokun.", "hedef": "k2", "dokun": ["k0", "k1", "k2"], "gizle": ["i0", "i1", "i2", "r2"]})

# ================= 5. İskân ve istimalet =================
B5 = Sahne("İskân ve istimalet", "İskân yerleştirmek, istimalet gönül kazanmak",
           g("cizgi", "<path d='M184,16 V194' stroke='#3a4570' stroke-width='3'/>", False)
           + g("s1", koy(ev(), 34, 112, .62) + yazi(None, 40, 132, "Anadolu", ACIK, 13) + "<path d='M58,100 H92' stroke='#f2c14e' stroke-width='3' stroke-dasharray='6 5'/><path d='M90,94 l9,6 l-9,6 Z' fill='#f2c14e'/>" + koy(sarik(.8), 78, 92) + koy(kisi(0, 0, "#c86bd6"), 56, 92, .7) + koy(ev("#dff3e6"), 122, 112, .8) + koy(ev("#dff3e6"), 156, 112, .7) + yazi(None, 138, 132, "Balkanlar", ACIK, 13))
           + g("s2", koy(H["kilise"](), 228, 116, .62) + koy(sarik(1.05), 276, 116) + koy(kisi(0, 0, "#4f7cff"), 318, 116, 1.05) + koy(H["kalp"](), 298, 52, .8))
           + kutu("a1", 20, 146, 154, 46, ["İSKÂN", "yerleştirmek"], SARI, 16) + kutu("a2", 192, 146, 154, 46, ["İSTİMALET", "gönül kazanmak"], YESIL, 16)
           + kutu("n1", 20, 202, 154, 46, ["Amaç: Türk nüfusu", "artsın, güven olsun"], SARI, 14) + kutu("n2", 192, 202, 154, 46, ["Amaç: halkı", "devlete bağlamak"], YESIL, 14.5)
           + kutu("ipc", 20, 256, 326, 32, "Politikanın adı + amacı = tam cevap", ACIK, 15)
           + g("soruOrn", kagit("so5", 60, ["Halkın dinine ve diline", "karışılmadı, adil davranıldı."], False, w=340)))
B5.de("Osmanlı aldığı yerlerde nasıl kalıcı oldu? İki politikası vardı.", zip=[(96, 40), (260, 34)], vurgu=["cizgi"])
B5.de("Birincisi iskân. Anadolu'daki Türk aileler, Balkanlardaki yeni topraklara yerleştirildi.", ac=["s1", "a1"], git=(144, 44), vurgu=["s1", "a1"])
B5.de("Neden? Orada Türk nüfusunu artırmak ve güvenliği sağlamak için.", ac=["n1"], git=(160, 40), vurgu=["n1"])
B5.de("İkincisi istimalet. Halkın dinine ve diline karışılmadı. Adil davranıldı.", ac=["s2", "a2"], git=(364, 60), vurgu=["s2", "a2"])
B5.de("Neden? Halkın gönlünü kazanmak, onları devlete bağlamak için.", ac=["n2"], git=(366, 222), vurgu=["n2"])
B5.de("Metinde yerleştirme görürsem iskân yazarım. Dinine karışmama görürsem istimalet yazarım.", ac=["ipc"], git=(366, 262), vurgu=["a1", "a2", "ipc"])
B5.de("Akılda kalsın: İskân yerleştirmek, istimalet gönül kazanmak.", zip=[(144, 44), (364, 60)], vurgu=["a1", "a2"])
B5.de("Şimdi sıra sende. Metni oku.", kapa=["cizgi", "s1", "s2", "a1", "a2", "n1", "n2", "ipc"], ac=["soruOrn"], git=PB)
B5 = B5.bitir("Bu hangi politika?", ["İstimalet", "İskân"], 0, "Bir yere yerleştirme var mı, yoksa hoşgörü mü anlatılıyor?",
              ara={"sonra": 3, "soru": "İskân hangi resimde? Dokun.", "hedef": "s1", "dokun": ["s1", "s2"], "gizle": ["a1", "a2", "n1"]})

# ================= 6. Devşirme ve Enderun =================
B6 = Sahne("Devşirme sistemi", "Yetenekli çocuk seçilir, eğitilir; devlet adamı ya da asker olur; devlet güçlenir",
           yer(118) + g("r1", koy(kisi(0, 0, "#4f7cff"), 58, 116, 1.15), False) + ok("o1", 86, 92, 114, SOLUK) + g("r2", koy(saray(), 172, 116, 1)) + ok("o2", 228, 92, 254, SOLUK)
           + g("r3", koy(sarik(1.25, "#2f7a5a"), 280, 116) + koy(asker(1.05), 324, 116))
           + kutu("a1", 20, 130, 86, 44, ["yetenekli", "çocuk"], MAVI, 14, False) + kutu("a2", 116, 130, 112, 44, ["eğitim: saray,", "Enderun"], SARI, 14) + kutu("a3", 238, 130, 108, 44, ["devlet adamı,", "asker"], YESIL, 14)
           + kutu("ad", 20, 14, 324, 32, "Sistemin adı: DEVŞİRME", SARI, 18)
           + kutu("cv", 20, 188, 324, 50, ["Devlete katkısı: bilgili yönetici", "ve asker yetişti, devlet güçlendi."], YESIL, 16)
           + kutu("orn", 20, 248, 324, 32, "Örnek: Sokullu Mehmed Paşa, sadrazam oldu", ACIK, 14)
           + g("soruOrn", koy(saray(), 200, 170, 2.2)))
B6.de("Balkanlarda bazı yetenekli çocuklar devlet için seçilirdi.", git=(100, 70), vurgu=["r1", "a1"])
B6.de("İstanbul'a getirilir, eğitilirlerdi. Sarayın içindeki okulun adı Enderun.", ac=["o1", "r2", "a2"], git=(232, 70), vurgu=["r2", "a2"])
B6.de("Enderun'da okuyanlar devlet adamı oldu. Ötekiler asker oldu.", ac=["o2", "r3", "a3"], git=(364, 100), vurgu=["r3", "a3"])
B6.de("Bu sistemin adı devşirme. Soruda sistemin adını yaz derse bunu yazıyorum.", ac=["ad"], git=(364, 42), vurgu=["ad"])
B6.de("Katkısı şu: Bilgili yöneticiler ve asker yetişti. Devlet güçlendi.", ac=["cv"], git=(364, 214), vurgu=["cv"])
B6.de("Sokullu Mehmed Paşa da böyle yetişti. Sadrazam oldu. Yani padişahtan sonra gelen en büyük yönetici.", ac=["orn"], git=(366, 264), vurgu=["orn"])
B6.de("Akılda kalsın: Çocuk seçilir, eğitilir, devleti yönetir. Adı devşirme.", zip=[(100, 70), (232, 70), (364, 42)], vurgu=["a1", "a2", "a3", "ad"])
B6.de("Şimdi sıra sende.", kapa=["yer", "r1", "r2", "r3", "o1", "o2", "a1", "a2", "a3", "ad", "cv", "orn"], ac=["soruOrn"], git=PB)
B6 = B6.bitir("Enderun ne yapardı?", ["Kitap basardı.", "Devlete yönetici yetiştirirdi."], 1, "Enderun bir okuldu. Oradan çıkanlar ne oluyordu?",
              ara={"sonra": 2, "soru": "Çocuklar nerede eğitilir? Dokun.", "hedef": "r2", "dokun": ["r1", "r2", "r3"], "gizle": ["a1", "a2", "a3"]})

# ================= 7. Merkezî otorite ve İstanbul'un Fethi =================
B7 = Sahne("İstanbul'un Fethi: neden ve sonuç", "Fethin nedenleri ve sonuçları; merkezî otorite",
           kutu("mo", 20, 14, 324, 32, "Merkezî otorite: kararlar tek merkezden", MOR, 15, False)
           + g("sur", koy(sur(), 182, 116, 1.2) + yazi("yil", 182, 62, "1453", SARI, 18), False)
           + yazi("bn", 98, 146, "Neden istendi?", MAVI, 16, "iz-gizli") + yazi("bs", 268, 146, "Ne oldu?", YESIL, 16, "iz-gizli")
           + kutu("n1", 20, 154, 156, 40, ["ticaret yolu:", "İpek Yolu"], MAVI, 14) + kutu("n2", 20, 202, 156, 40, ["Osmanlı toprakları", "arasında engeldi"], MAVI, 14)
           + kutu("s1", 190, 154, 156, 40, ["İpek Yolu", "Osmanlı'ya geçti"], YESIL, 14) + kutu("s2", 190, 202, 156, 40, ["topraklar birleşti,", "başkent oldu"], YESIL, 14)
           + kutu("cv", 20, 252, 326, 34, "Cihan devleti olma yolunda büyük adım", SARI, 16)
           + g("soruOrn", koy(sur(), 200, 170, 2)))
B7.de("Osmanlı'da kararlar merkezden, padişahtan çıkardı. Buna merkezî otorite denir. Böylece ülkede düzen sağlanır, devlet güçlenirdi.", git=(364, 40), vurgu=["mo"])
B7.de("Fatih, 1453'te İstanbul'u fethetti. Önce nedenlerine bakalım.", ac=["bn"], git=(272, 78), vurgu=["sur"])
B7.de("Şehir, İpek Yolu gibi ticaret yollarının üzerindeydi. Bir de Osmanlı topraklarının arasında engel oluyordu.", ac=["n1", "n2"], zip=[(24, 128), (182, 222)], vurgu=["n1", "n2"])
B7.de("Şimdi sonuçlar. İpek Yolu Osmanlı'nın kontrolüne geçti.", ac=["bs", "s1"], git=(366, 172), vurgu=["s1"])
B7.de("Topraklar birleşti. İstanbul başkent yapıldı.", ac=["s2"], git=(366, 222), vurgu=["s2"])
B7.de("Bu, cihan devleti olma yolunda büyük bir adımdı.", ac=["cv"], git=(366, 266), vurgu=["cv"])
B7.de("Akılda kalsın: Neden önce olandır, sonuç sonra olan. İkisini karıştırma.", zip=[(24, 128), (366, 172)], vurgu=["n1", "n2", "s1", "s2"])
B7.de("Şimdi sıra sende.", kapa=["mo", "sur", "yil", "bn", "bs", "n1", "n2", "s1", "s2", "cv"], ac=["soruOrn"], git=PB)
B7 = B7.bitir("Hangisi fethin sonucudur?", ["İstanbul başkent oldu.", "Şehir ticaret yolu üzerindeydi."], 0, "Sonuç, fetihten sonra olan şeydir.",
              ara={"sonra": 5, "soru": "Fethin bir nedeni hangisi? Dokun.", "hedef": "n2", "dokun": ["n2", "s1", "s2"], "gizle": ["bn", "bs", "n1"], "yanlis": "Neden, fetihten önce olandır."})

# ================= 8. Matbaa ve Tulumbacılar =================
B8 = Sahne("Matbaa ve Tulumbacılar", "Lale Devri yenilikleri: kitap hızlı ve ucuz basılır, yangın söndürülür",
           yer(112) + g("r0", koy(H["yazar"]() if "yazar" in H else kisi(0, 0, "#8a6bb8"), 46, 110, 1.05) + koy(kitaplar(1), 78, 110, .9), False)
           + g("r1", koy(press(), 146, 110, 1)) + g("r2", koy(kitaplar(6), 206, 110, 1))
           + kutu("n0", 20, 122, 84, 42, ["elle yazılır:", "az, pahalı"], PEMBE, 13, False) + kutu("n1", 112, 122, 68, 42, ["matbaa", "1727"], SARI, 14) + kutu("n2", 188, 122, 72, 42, ["çok kitap,", "ucuz"], YESIL, 14)
           + g("r3", koy(ev("#c98f4a"), 316, 110, 1) + koy(alev(), 300, 80, .7)) + kutu("n3", 270, 122, 76, 42, ["ilk itfaiye", "1720"], MAVI, 13.5)
           + kutu("cv", 20, 176, 326, 52, ["1. Kitaplar ucuzladı, sayısı arttı.", "2. Bilgi hızla yayıldı, eğitim gelişti."], YESIL, 16)
           + kutu("tl", 20, 238, 326, 46, ["Tulumbacılar Ocağı: İstanbul'daki", "büyük yangınları söndürmek için"], MAVI, 15)
           + g("soruOrn", koy(press(), 160, 180, 2) + koy(kitaplar(6), 270, 180, 1.5)))
B8.de("Eskiden kitaplar elle yazılırdı. Aylar sürerdi. Kitap az ve pahalıydı.", git=(108, 60), vurgu=["r0", "n0"])
B8.de("Lale Devri'nde İbrahim Müteferrika ilk Türk matbaasını açtı.", ac=["r1", "n1"], git=(196, 50), vurgu=["r1", "n1"])
B8.de("Artık kitaplar hızlı basılıyordu. Çoğaldı ve ucuzladı.", ac=["r2", "n2"], git=(248, 60), vurgu=["r2", "n2"])
B8.de("Soru iki sonuç isterse sayarım. Bir: Kitaplar ucuzladı. İki: Bilgi hızla yayıldı.", ac=["cv"], git=(366, 200), vurgu=["cv"])
B8.de("Aynı dönemde ilk itfaiye kuruldu: Tulumbacılar Ocağı. Nedeni İstanbul'daki büyük yangınlar.", ac=["r3", "n3", "tl"], git=(366, 60), vurgu=["r3", "tl"])
B8.de("Akılda kalsın: Matbaa, hızlı ve ucuz kitap demek. Tulumbacılar, itfaiye demek.", zip=[(248, 60), (366, 60)], vurgu=["n1", "n2", "tl"])
B8.de("Şimdi sıra sende. Resme bak.", kapa=["yer", "r0", "r1", "r2", "r3", "n0", "n1", "n2", "n3", "cv", "tl"], ac=["soruOrn"], git=PB)
B8 = B8.bitir("Matbaanın sonucu hangisi?", ["Kitaplar pahalandı.", "Daha çok kişi kitap okuyabildi."], 1, "Kitap çoğalıp ucuzlayınca insanlar ne yapabilir?",
              ara={"sonra": 2, "soru": "Matbaa hangisi? Dokun.", "hedef": "r1", "dokun": ["r0", "r1", "r2"], "gizle": ["n0", "n1", "n2"]})

# ================= 9. Orduda yenilik =================
B9 = Sahne("Orduda yenilik", "Yeniçeri Ocağı bozuldu; Nizâm-ı Cedîd Ordusu; 1826'da ocak kaldırıldı",
           yer(112) + g("r1", koy(sarik(1.1, "#b5493a"), 46, 110) + koy(sarik(1.1, "#b5493a"), 82, 110) + "<path d='M56,38 L64,48 M64,34 V46 M74,38 L68,48' stroke='#ff7b7b' stroke-width='4' stroke-linecap='round'/>", False)
           + g("r2", koy(asker(1.1), 158, 110) + koy(asker(1.1), 198, 110)) + g("r3", koy(asker(1.1, "#2f9e6e"), 280, 110) + koy(asker(1.1, "#2f9e6e"), 320, 110))
           + kutu("n1", 20, 122, 98, 60, ["Yeniçeri Ocağı", "disiplini", "bozuldu"], PEMBE, 13, False) + kutu("n2", 126, 122, 104, 60, ["III. Selim:", "Nizâm-ı", "Cedîd"], MAVI, 14.5) + kutu("n3", 238, 122, 108, 60, ["II. Mahmud", "1826: yeni,", "düzenli ordu"], YESIL, 14.5)
           + g("cz", "<rect x='22' y='28' width='88' height='83' fill='#1b2340' opacity='.72'/><rect x='24' y='58' width='86' height='26' rx='8' fill='#5a2030' stroke='#ff9fb8' stroke-width='2'/>" + yazi(None, 67, 76, "kaldırıldı", "#ffd9e6", 15))
           + kutu("nd", 20, 194, 326, 36, "Niçin yenilik? Avrupa'nın gerisinde kalmıştı", ACIK, 15)
           + kutu("cv", 20, 240, 326, 44, ["Ocak neden kaldırıldı? İsyan ediyorlardı.", "Sonuç: ordu düzene girdi."], SARI, 15)
           + g("soruOrn", kagit("so9", 60, ["1826'da Yeniçeri Ocağı kaldırıldı."], False, w=340, boy=17)))
B9.de("Osmanlı, Avrupa'nın gerisinde kaldığını fark etti. Yeniden güçlenmek istedi. Yenilikler bu yüzden yapıldı.", ac=["nd"], git=(366, 212), vurgu=["nd"])
B9.de("Yeniçeriler, Osmanlı'nın eski askerleriydi. Ama disiplinleri bozulmuştu, isyan ediyorlardı.", git=(120, 60), vurgu=["r1", "n1"])
B9.de("Üçüncü Selim, Avrupa usulüne göre eğitilen yeni bir ordu kurdu. Adı Nizâm-ı Cedîd.", ac=["r2", "n2"], git=(240, 60), vurgu=["r2", "n2"])
B9.de("İkinci Mahmud 1826'da Yeniçeri Ocağı'nı kaldırdı. Yerine yeni ve düzenli bir ordu kurdu.", ac=["cz", "r3", "n3"], git=(364, 80), vurgu=["r3", "n3"])
B9.de("Neden mi, sonuç mu? Neden: İsyan ediyorlardı. Sonuç: Ordu düzene girdi.", ac=["cv"], git=(366, 262), vurgu=["cv"])
B9.de("Akılda kalsın: Nizâm-ı Cedîd yeni ordu. 1826, Yeniçeri Ocağı'nın sonu.", zip=[(240, 60), (364, 80)], vurgu=["n2", "n3"])
B9.de("Şimdi sıra sende.", kapa=["yer", "r1", "r2", "r3", "n1", "n2", "n3", "cz", "nd", "cv"], ac=["soruOrn"], git=PB)
B9 = B9.bitir("Bunun nedeni hangisi?", ["Sık sık isyan ediyorlardı.", "Yeni ordu kuruldu."], 0, "Neden, daha önce olan şeydir.",
              ara={"sonra": 3, "soru": "1826'da ocağı kaldıran padişah hangi kutuda? Dokun.", "hedef": "n3", "dokun": ["n2", "n3"], "gizle": ["nd"], "yanlis": "Yılı yazan kutuyu ara."})

# ================= 10. Ucuz mal, zor durumdaki esnaf =================
B10 = Sahne("Ucuz mal, zorda kalan esnaf", "Avrupa fabrikaları ucuz mal yapar; esnaf rekabet edemez; Osmanlı fabrika kurar",
            yer(112) + g("r1", koy(fabrika(), 64, 110, 1) + koy(fiyat("ucuz", YESIL), 64, 26), False) + ok("o1", 114, 84, 142, SOLUK) + g("r2", koy(tezgah(), 190, 110, 1.1) + koy(fiyat("pahalı", PEMBE), 192, 26)) + ok("o2", 232, 84, 260, SOLUK) + g("r3", koy(fabrika("#7be0b0"), 304, 110, .95))
            + kutu("n1", 20, 122, 96, 46, ["Avrupa:", "makine, çok mal"], MAVI, 12.5, False) + kutu("n2", 126, 122, 114, 46, ["Osmanlı esnafı:", "elde, az mal"], PEMBE, 13.5) + kutu("n3", 250, 122, 96, 46, ["Osmanlı", "fabrikası"], YESIL, 14.5)
            + kutu("cv", 20, 180, 326, 52, ["Esnaf rekabet edemedi, atölyeler kapandı.", "Yerli üretim zayıfladı."], SARI, 15.5)
            + kutu("cz", 20, 242, 326, 42, "Çözüm: yerli üretim için fabrikalar kuruldu", YESIL, 15)
            + g("soruOrn", koy(kumas("#4f9be0"), 130, 150, 2) + koy(fiyat("ucuz", YESIL), 130, 186) + koy(kumas("#e0565b"), 270, 150, 2) + koy(fiyat("pahalı", PEMBE), 270, 186)))
B10.de("Avrupa'da fabrikalar kuruldu. Makineler çok hızlı çalışıyordu. Mallar bol ve ucuzdu.", git=(124, 40), vurgu=["r1", "n1"])
B10.de("Bu mallar Osmanlı pazarına geldi. Bizim esnaf ise elde yapıyordu. Malı azdı ve daha pahalıydı.", ac=["o1", "r2", "n2"], git=(246, 40), vurgu=["r2", "n2"])
B10.de("Sonuç: Esnaf rekabet edemedi. Atölyeler kapandı. Yerli üretim zayıfladı.", ac=["cv"], git=(366, 206), vurgu=["cv"])
B10.de("Osmanlı da çözüm aradı. Yerli üretimi güçlendirmek için fabrikalar kurdu. Ama para ve teknoloji yetmedi.", ac=["o2", "r3", "n3", "cz"], git=(364, 60), vurgu=["r3", "cz"])
B10.de("Nasıl etkiledi derse iki şey yazıyorum: Esnafa ne oldu? Yerli üretime ne oldu?", zip=[(246, 40), (366, 206)], vurgu=["cv"])
B10.de("Akılda kalsın: Ucuz mal gelir, esnaf satamaz, üretim zayıflar.", zip=[(124, 40), (246, 40), (366, 206)], vurgu=["n1", "n2", "cv"])
B10.de("Şimdi sıra sende. İki kumaşa bak.", kapa=["yer", "r1", "r2", "r3", "o1", "o2", "n1", "n2", "n3", "cv", "cz"], ac=["soruOrn"], git=PB)
B10 = B10.bitir("Müşteri ucuz kumaşı alırsa dokumacıya ne olur?", ["Çok zengin olur.", "Kumaşını satamaz."], 1, "Kimse pahalı olanı almazsa ne olur?",
                ara={"sonra": 1, "soru": "Elde üretim yapan hangisi? Dokun.", "hedef": "r2", "dokun": ["r1", "r2"], "gizle": ["n1", "n2"]})

IZLE = {"baslik": "Sosyal 2. Yazılı: Hatırla", "yazili": True, "bolumler": [B1, B2, B3, B4, B5, B6, B7, B8, B9, B10]}
