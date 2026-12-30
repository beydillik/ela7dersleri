# Türkçe 1. Dönem 2. Yazılı (ülke geneli ortak) — "Hatırla ve Tekrarla" animasyonları (31 Aralık 2026). Robot HECE sahnenin içinde (Kemal: Türkçenin robotu Pisi değil, Hece).
# 12 kısa bölüm; konu başına 1–2. Yazılı verisi (araclar/yazili/tr1_d1y2.py) kazanımda "anim": [bölüm sıraları] ile bağlar; oynatan: defter.js yzHatirla.
# Örnekler bizim; bölümdeki soruların kelimeleri, metinleri, cevapları kullanılmaz. Kurallar: kitap s. 12, 17, 27, 47, 78, 88, 99, 104, 137, 160 ve MEB çözümleri.
import json, os, runpy
BU = os.path.dirname(os.path.abspath(__file__))
H = runpy.run_path(os.path.join(BU, "..", "tr2", "_hak.py"))
M = runpy.run_path(os.path.join(BU, "..", "mat1", "_t2.py"))
koy, kisi, KOYU = H["koy"], H["kisi"], H["KOYU"]
yazi, kay, svg = M["yazi"], M["kay"], M["svg"]
SARI, ACIK, SOLUK, YESIL, MAVI, PEMBE, MOR = "#f2c14e", "#f5f6fa", "#9aa3bf", "#7be0b0", "#8fc1ff", "#ff9fb8", "#c3b0ff"
PB = (372, 268)
_bot = json.load(open(os.path.join(BU, "..", "..", "..", "public", "tr1", "ders.json"), encoding="utf-8"))["bot"]["svg"]
HECE_IC = _bot[_bot.index(">") + 1:_bot.rindex("</svg>")]


def hece(x, y): return f"<g id='hece' transform='translate({x:.0f} {y:.0f})'><g transform='translate(-18 -18) scale(.56)'>{HECE_IC}</g></g>"


class Sahne:
    """Bölümü kurar. Hece her adımda anlattığı yere uçar: git=(x, y); zip=[(x, y)…] art arda konar."""
    def __init__(s, baslik, etiket, ic, bas=PB):
        s.b, s.et, s.ic, s.yer, s.bas, s.yol, s.ad = baslik, etiket, ic, bas, bas, "", []

    def de(s, soz, git=None, zip=None, **k):
        a = {"s": soz}
        for x in ("ac", "kapa", "vurgu", "sinif"):
            if k.get(x): a[x] = k[x]
        P = zip or ([git] if git else [])
        if P:
            y = []
            for (x, yy) in P:
                i = f"y-p{s.yol.count('<path')}"; x0, y0 = s.yer
                s.yol += kay(i, x0, y0, x, yy, (x0 + x) / 2, max(20, min(y0, yy) - 30)); y.append(i); s.yer = (x, yy)
            a["yol"] = {"n": "hece", "p": y}
        s.ad.append(a); return s

    def bitir(s, soru, sec, dogru, ipucu, ara=None):
        r = {"baslik": s.b, "sahne": svg(s.et, s.ic + s.yol + hece(*s.bas)), "adimlar": s.ad, "ozet": [1, len(s.ad) - 2],
             "sor": {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu}}
        if ara: r["ara"] = ara
        return r


def g(id_, ic, gizli=True): return f"<g id='{id_}'" + (" class='iz-gizli'" if gizli else "") + f">{ic}</g>"
def kutu(id_, x, y, w, h, t, renk=SARI, boy=15, gizli=True, zemin="#26305a", hiza="middle"):
    T = [t] if isinstance(t, str) else t
    tx = x + w / 2 if hiza == "middle" else x + 12
    return g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{zemin}' stroke='{renk}' stroke-width='2'/>"
             + "".join(yazi(None, tx, y + h / 2 + boy * .36 + (i - (len(T) - 1) / 2) * (boy + 5), a, renk, boy, hiza=hiza) for i, a in enumerate(T)), gizli)
def im(t): return f"<tspan fill='#c2255c' text-decoration='underline'>{t}</tspan>"   # metinde işaretli kelime (yazı tipi değişse de kaymaz)
def kagit(id_, y, t, gizli=True, x=20, w=320, boy=15):   # beyaz metin şeridi
    T = [t] if isinstance(t, str) else t; h = 16 + len(T) * (boy + 5)
    return g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill='#fdf8ea' stroke='#d9c98f' stroke-width='1.5'/>"
             + "".join(yazi(None, x + 12, y + 8 + (i + 1) * (boy + 5) - 6, a, "#1b2340", boy, hiza="start") for i, a in enumerate(T)), gizli)


# ================= 1. Kelimenin yanına bak =================
B1 = Sahne("Kelimenin yanına bak", "Bilmediğim kelimenin anlamını yanındaki cümleden tahmin ederim",
           kagit("c1", 22, f"Kedi çok {im('ürkek')}ti.", False)
           + kagit("c2", 66, "Herkesten kaçıyor, saklanıyordu.") + kagit("c3", 110, "Koltuğun rengi maviydi.")
           + kutu("t1", 20, 172, 320, 38, "Tahminim: korkak", YESIL, 16) + kutu("t2", 20, 220, 320, 38, "İpucum: Herkesten kaçıyor.", MAVI, 16)
           + g("soruOrn", kagit("so", 60, ["Ali çok iştahlıydı. Yemeğini bitirdi,", "bir tabak daha istedi. Hava güzeldi."], False)))
B1.de("Bir metin okuyorum. Bir kelimeye takıldım: ürkek. Bunu bilmiyorum.", git=(190, 84), vurgu=["c1"])
B1.de("Durmuyorum. Hemen yanındaki cümlelere bakıyorum.", ac=["c2", "c3"], zip=[(364, 84), (364, 128)])
B1.de("Kedi herkesten kaçıyor, saklanıyor. Kaçan biri ne hisseder? Korkar.", git=(364, 84), vurgu=["c2"])
B1.de("İlk satıra tahminimi yazıyorum: korkak.", ac=["t1"], git=(364, 190), vurgu=["t1"])
B1.de("İkinci satıra ipucumu yazıyorum. İpucu metindeki cümledir: Herkesten kaçıyor.", ac=["t2"], git=(364, 238), vurgu=["t2"])
B1.de("Akılda kalsın: Bir satır tahmin, bir satır ipucu. İkisi de puan getirir.", zip=[(364, 190), (364, 238)], vurgu=["t1", "t2"])
B1.de("Şimdi sıra sende. Yeni bir metin geldi.", kapa=["c1", "c2", "c3", "t1", "t2"], ac=["soruOrn"], git=PB)
B1 = B1.bitir("“İştahlı” kelimesinin ipucu hangisi?", ["Bir tabak daha istedi.", "Hava güzeldi."], 0, "Kelimenin anlamını hangi cümle gösteriyor? Ali ne yapıyor, ona bak.",
              ara={"sonra": 3, "soru": "Ürkek kelimesinin ipucu hangi cümle? Dokun.", "hedef": "c2", "dokun": ["c2", "c3"]})

# ================= 2. Ne yaptı, ne hissetti? =================
cant = f"<rect x='-26' y='-46' width='52' height='46' rx='9' fill='#c0563a' stroke='{KOYU}' stroke-width='1.6'/><path d='M-12,-46 Q0,-62 12,-46' stroke='#c0563a' stroke-width='5' fill='none'/><rect x='-18' y='-26' width='36' height='18' rx='4' fill='#e88a5a' stroke='{KOYU}'/>"
kgt = f"<rect x='-15' y='-40' width='30' height='40' rx='2' fill='#fff' stroke='#8fa3d8'/><path d='M-9,-31 H9 M-9,-24 H9 M-9,-17 H4' stroke='#8fa3d8' stroke-width='2'/><path d='M3,-6 l7,-8' stroke='#e0565b' stroke-width='3' stroke-linecap='round'/>"
B2 = Sahne("Ne yaptı, ne hissetti?", "Davranıştan duyguyu bulma: Efe kâğıdını sakladı",
           g("yer", "<rect x='20' y='150' width='360' height='6' rx='3' fill='#3a4570'/>", False) + g("efe", koy(kisi(0, 0, "#4f7cff"), 86, 148, 2.1), False) + g("kagit", koy(kgt, 146, 146, 1.15), False)
           + g("canta", koy(cant, 236, 149, 1.25), False)
           + kagit("m", 14, "Efe kâğıdını katladı, çantasının dibine sakladı.", x=20, w=360, boy=14)
           + kutu("d1", 20, 172, 154, 46, ["Ne yaptı?", "Kâğıdı sakladı."], MAVI, 14) + kutu("d2", 188, 172, 154, 46, ["Ne hissetti?", "Üzüldü."], PEMBE, 14)
           + kutu("cv", 20, 232, 322, 46, ["Efe üzgün.", "Kanıt: Kâğıdını sakladı."], SARI, 15)
           + g("soruOrn", kagit("so2", 40, ["Nine, torununun mektubunu", "üç kez okudu, göğsüne bastırdı."], False, boy=15) + koy(H["yasli"](), 150, 250, 2.6) + koy(H["zarf"](), 232, 190, 2.6)))
B2.de("Efe sınav kâğıdını aldı. Kâğıdı katladı ve çantasının dibine sakladı.", ac=["m"], zip=[(150, 74), (236, 74)], vurgu=["kagit", "canta"])
B2.de("Yazar bize Efe'nin duygusunu söylemiyor. Yalnız ne yaptığını söylüyor.", git=(86, 66), vurgu=["efe"])
B2.de("Önce soruyorum: Ne yaptı? Kâğıdı sakladı.", ac=["d1"], git=(96, 160), vurgu=["d1"])
B2.de("Sonra soruyorum: Neden saklar insan? Üzülmüş, kimse görmesin istemiş.", ac=["d2"], git=(264, 160), vurgu=["d2"])
B2.de("Cevaba ikisini de yazıyorum. Efe üzgün. Kanıt: Kâğıdını sakladı.", ac=["cv"], git=(364, 254), vurgu=["cv"])
B2.de("Akılda kalsın: Duyguyu yaz, sonra kanıtını ekle. Kanıt, kişinin yaptığı şeydir.", vurgu=["cv"])
B2.de("Şimdi sıra sende. Bu nineye bak.", kapa=["yer", "efe", "kagit", "canta", "m", "d1", "d2", "cv"], ac=["soruOrn"], git=PB)
B2 = B2.bitir("Nine ne hissediyor?", ["Okumayı yeni öğrenmiş.", "Torununu çok özlemiş."], 1, "Mektubu ne yaptı? Bunu insan hangi duyguyla yapar?",
              ara={"sonra": 3, "soru": "Kanıt hangi kutuda? Dokun.", "hedef": "d1", "dokun": ["d1", "d2"], "yanlis": "Kanıt, kişinin yaptığı şeydir."})

# ================= 3. Ana fikir: -meliyiz =================
tav = (f"<ellipse cx='0' cy='-16' rx='22' ry='15' fill='#e8e2d6' stroke='{KOYU}' stroke-width='1.4'/><circle cx='22' cy='-26' r='11' fill='#e8e2d6' stroke='{KOYU}' stroke-width='1.4'/>"
       f"<ellipse cx='16' cy='-44' rx='4' ry='12' fill='#e8e2d6' stroke='{KOYU}' stroke-width='1.2' transform='rotate(-14 16 -44)'/><ellipse cx='25' cy='-45' rx='4' ry='12' fill='#e8e2d6' stroke='{KOYU}' stroke-width='1.2'/>"
       f"<path d='M20,-27 h7' stroke='{KOYU}' stroke-width='2'/><circle cx='-22' cy='-18' r='5' fill='#fff'/><path d='M34,-44 l7,0 l-7,8 h7 M44,-58 l9,0 l-9,10 h9' stroke='{MAVI}' stroke-width='2.4' fill='none'/>")
kap = (f"<circle cx='27' cy='-13' r='8' fill='#8fce7a' stroke='{KOYU}' stroke-width='1.4'/><circle cx='30' cy='-15' r='1.6' fill='{KOYU}'/><path d='M-14,-3 v5 M12,-3 v5' stroke='#8fce7a' stroke-width='8' stroke-linecap='round'/>"
       f"<path d='M-24,-6 A24,24 0 0 1 24,-6 Z' fill='#3f9a5f' stroke='{KOYU}' stroke-width='1.6'/><path d='M-10,-8 L-6,-20 L6,-20 L10,-8 M-6,-20 L-12,-24 M6,-20 L12,-24' stroke='#2c6e43' stroke-width='2' fill='none'/>")
B3 = Sahne("Ana fikir bir derstir", "Tavşan ile kaplumbağa: ana fikir cümlesi",
           g("yer", "<rect x='20' y='112' width='360' height='6' rx='3' fill='#3a4570'/>", False) + g("tav", koy(tav, 96, 112, 1.35), False) + g("kap", koy(kap, 268, 110, 1.35), False)
           + kutu("y-tav", 36, 128, 140, 34, "fazla güven", PEMBE, 16) + kutu("y-kap", 200, 128, 140, 34, "sabır", YESIL, 16)
           + kutu("ders", 20, 178, 322, 34, "Yazar bize ne öğretiyor?", ACIK, 16) + kutu("af", 20, 224, 322, 46, ["Ana fikir:", "Sabırla çalışmalıyız."], SARI, 16)
           + g("soruOrn", kagit("so3", 60, ["Karınca yaz boyunca yiyecek topladı.", "Kış gelince yuvasında rahat etti."], False)))
B3.de("Bu masalı bilirsin. Tavşan hızlıydı ama uyudu. Kaplumbağa yavaştı ama durmadı.", zip=[(96, 26), (268, 44)], vurgu=["tav", "kap"])
B3.de("Tavşan neyi temsil eder? Kendine fazla güvenmeyi.", ac=["y-tav"], git=(192, 104), vurgu=["y-tav"])
B3.de("Kaplumbağa neyi temsil eder? Sabrı.", ac=["y-kap"], git=(362, 146), vurgu=["y-kap"])
B3.de("Şimdi soruyorum: Yazar bu masalla bize ne öğretiyor?", ac=["ders"], git=(362, 196), vurgu=["ders"])
B3.de("Bir ders veriyor. Cümleyi meliyiz ya da malıyız ile bitiriyorum: Sabırla çalışmalıyız.", ac=["af"], git=(362, 246), vurgu=["af"])
B3.de("Akılda kalsın: Ana fikir tek kelime değildir. Ders veren bir cümledir.", vurgu=["af"])
B3.de("Şimdi sıra sende. Karıncayı oku.", kapa=["yer", "tav", "kap", "y-tav", "y-kap", "ders", "af"], ac=["soruOrn"], git=PB)
B3 = B3.bitir("Bu metnin ana fikri hangisi?", ["İşimizi zamanında yapmalıyız.", "Karınca ve kış."], 0, "Hangisi ders veren bir cümle?",
              ara={"sonra": 2, "soru": "Hangisi sabrı temsil eder? Dokun.", "hedef": "kap", "dokun": ["tav", "kap"], "gizle": ["y-tav", "y-kap"]})

# ================= 4. Anahtar kelime =================
pen = f"<ellipse cx='0' cy='-24' rx='15' ry='24' fill='#2b3350' stroke='#aebbe0' stroke-width='1.4'/><ellipse cx='0' cy='-19' rx='9.5' ry='17' fill='#fff'/><circle cx='-4.5' cy='-37' r='2.4' fill='#fff'/><circle cx='4.5' cy='-37' r='2.4' fill='#fff'/><circle cx='-4.2' cy='-37' r='1.2' fill='#1b2340'/><circle cx='4.2' cy='-37' r='1.2' fill='#1b2340'/><path d='M-3.5,-33 H3.5 L0,-28 Z' fill='#ffb03a'/><path d='M-9,0 h8 M1,0 h8' stroke='#ffb03a' stroke-width='4' stroke-linecap='round'/>"
B4 = Sahne("Anahtar kelimeyi bul", "Kimi anlatıyor, ne yapıyor, ne oluyor: penguen, sokulma, ısınma",
           g("met", kagit("met2", 16, ["Penguenler soğukta birbirine sokulur.", "Böylece hepsi ısınır. Bu çok önemlidir."], False), False)
           + g("pen", "".join(koy(pen, x, y, .9) for x, y in ((156, 122), (204, 122), (180, 130), (228, 130), (132, 130))), False)
           + "".join(yazi(f"s{i}", x, 158, t, SOLUK, 14, "iz-gizli") for i, (x, t) in enumerate(((76, "Kimi anlatıyor?"), (200, "Ne yapıyor?"), (318, "Ne oluyor?"))))
           + kutu("k1", 24, 166, 104, 34, "penguen", YESIL, 16) + kutu("k2", 148, 166, 104, 34, "sokulma", YESIL, 16) + kutu("k3", 270, 166, 96, 34, "ısınma", YESIL, 16)
           + kutu("x1", 60, 210, 120, 32, "önemli", PEMBE, 15) + g("cz", "<path d='M66,226 H174' stroke='#ff6b6b' stroke-width='4' stroke-linecap='round'/>")
           + kutu("il", 20, 248, 322, 44, ["Konu: penguenlerin ısınması.", "Kelimeler bunu nasıl yaptıklarını gösterir."], SARI, 14)
           + g("soruOrn", kagit("so4", 60, ["Diş fırçalamak çürükleri önler.", "Çünkü fırça, dişteki artıkları temizler."], False)))
B4.de("Anahtar kelime metnin konusunu taşır. Bulmak için üç soru soruyorum.", git=(364, 60), vurgu=["met"])
B4.de("Kimi anlatıyor? Pengueni.", ac=["s0", "k1"], git=(76, 220), vurgu=["k1"])
B4.de("Ne yapıyorlar? Birbirine sokuluyorlar. Ne oluyor? Isınıyorlar.", ac=["s1", "k2", "s2", "k3"], zip=[(200, 220), (318, 220)], vurgu=["k2", "k3"])
B4.de("Peki önemli kelimesi? Onu yazmam. Her metinde geçebilir.", ac=["x1"], git=(202, 226), vurgu=["x1"])
B4.de("Üstünü çizdim. Çok, büyük, güzel gibi kelimeler de anahtar değildir.", ac=["cz"], git=(202, 226))
B4.de("İlişkisi sorulursa önce konuyu söylerim. Sonra kelimelerin ne gösterdiğini yazarım.", ac=["il"], git=(364, 236), vurgu=["il"])
B4.de("Akılda kalsın: Kimi anlatıyor, ne yapıyor, ne oluyor? Cevapları anahtar kelimelerdir.", zip=[(76, 220), (222, 220), (318, 220)], vurgu=["k1", "k2", "k3"])
B4.de("Şimdi sıra sende.", kapa=["met", "pen", "s0", "s1", "s2", "k1", "k2", "k3", "x1", "cz", "il"], ac=["soruOrn"], git=PB)
B4 = B4.bitir("Hangisi bu metnin anahtar kelimesi?", ["çünkü", "diş"], 1, "Metin neyi anlatıyor? Konuyu taşıyan kelimeyi ara.",
              ara={"sonra": 3, "soru": "Hangisi anahtar kelime değil? Dokun.", "hedef": "x1", "dokun": ["k1", "k3", "x1"], "yanlis": "Önemli kelimesi her metinde geçebilir."})

# ================= 5. Yolu işaret kelimesinden bul =================
dav = f"<ellipse cx='0' cy='0' rx='30' ry='9' fill='#e2ded2' stroke='{KOYU}' stroke-width='1.5'/><path d='M-30,-34 V0 A30,9 0 0 0 30,0 V-34 Z' fill='#c0563a' stroke='{KOYU}' stroke-width='1.5'/><path d='M-30,-34 L-18,6 L-6,-26 L6,8 L18,-26 L30,0' stroke='#ffd166' stroke-width='2.4' fill='none'/><ellipse cx='0' cy='-34' rx='30' ry='9' fill='#fff7e0' stroke='{KOYU}' stroke-width='1.5'/><path d='M-14,-40 L-40,-62 M14,-40 L40,-62' stroke='#c98f4a' stroke-width='4' stroke-linecap='round'/><circle cx='-14' cy='-40' r='4' fill='#fff'/><circle cx='14' cy='-40' r='4' fill='#fff'/>"
B5 = Sahne("Yolu işaret kelimesinden bul", "Tanımlama, örneklendirme, karşılaştırma",
           g("dav", koy(dav, 200, 72, .88), False)
           + kagit("c1", 86, f"Davul, vurularak çalınan bir çalgı{im('dır')}.", boy=14) + kutu("y1", 20, 123, 150, 25, "Tanımlama", YESIL, 15)
           + kagit("c2", 152, f"{im('Örneğin')} düğünlerde davul çalınır.", boy=14) + kutu("y2", 20, 189, 150, 25, "Örneklendirme", MAVI, 15)
           + kagit("c3", 218, f"Davulun sesi, zilden {im('daha')} kalın çıkar.", boy=14) + kutu("y3", 20, 255, 150, 25, "Karşılaştırma", PEMBE, 15)
           + g("soruOrn", kagit("so5", 60, ["Bazı meyveler ekşi olur.", "Mesela limon ve erik ekşi olur."], False)))
B5.de("Bu metin davulu anlatıyor. Yazar düşüncesini üç yolla geliştirmiş.", git=(262, 40), vurgu=["dav"])
B5.de("Birinci cümle davulun ne olduğunu söylüyor. Davul nedir sorusuna cevap. Bu tanımlama.", ac=["c1", "y1"], zip=[(364, 104), (196, 137)], vurgu=["y1"])
B5.de("İkinci cümle örneğin diye başlıyor. Bu örneklendirme.", ac=["c2", "y2"], zip=[(364, 170), (196, 203)], vurgu=["y2"])
B5.de("Üçüncü cümlede daha kelimesi var. İki sesin farkını söylüyor. Bu karşılaştırma.", ac=["c3", "y3"], zip=[(364, 236), (196, 269)], vurgu=["y3"])
B5.de("Sınavda iki tanesini seç. Önce yolun adını, sonra cümlesini yaz.", zip=[(196, 137), (364, 104)], vurgu=["y1", "c1"])
B5.de("Akılda kalsın: Nedir sorusuna cevap, tanımlama. Örneğin, örneklendirme. Daha, karşılaştırma.", zip=[(364, 104), (364, 170), (364, 236)], vurgu=["y1", "y2", "y3"])
B5.de("Şimdi sıra sende.", kapa=["dav", "c1", "y1", "c2", "y2", "c3", "y3"], ac=["soruOrn"], git=PB)
B5 = B5.bitir("“Mesela limon ve erik ekşi olur.” Hangi yol?", ["Karşılaştırma", "Örneklendirme"], 1, "“Mesela” kelimesi hangi kelimeyle aynı işi yapar?",
              ara={"sonra": 3, "soru": "Karşılaştırma hangi cümlede? Dokun.", "hedef": "c3", "dokun": ["c1", "c2", "c3"], "gizle": ["y1", "y2", "y3"], "yanlis": "Karşılaştırmanın işareti daha kelimesi."})

# ================= 6. Hazır cümle =================
def par(id_, y, renk, no, T_): return g(id_, f"<path d='M30,{y} H170 a14,10 0 0 0 28,0 H338 V{y + 58} H198 a14,10 0 0 1 -28,0 H30 Z' fill='{renk}' stroke='{KOYU}' stroke-width='2'/><circle cx='54' cy='{y + 30}' r='14' fill='#1b2340'/>" + yazi(None, 54, y + 36, str(no), "#fff", 17)
                                         + "".join(yazi(None, 78, y + 28 + i * 20 + (6 if len(T_) == 1 else 0), t, "#1b2340", 16, hiza="start") for i, t in enumerate(T_)))
B6 = Sahne("Üç soruya bir hazır cümle", "Birbirini tamamlar, biri öbürü, böylece anlatım daha etkili olur",
           yazi("bas", 184, 34, "“İlişkisini ve katkısını açıklayınız”", ACIK, 16)
           + par("p1", 52, "#7be0b0", 1, ["Birbirini tamamlar."]) + par("p2", 114, "#8fc1ff", 2, ["Biri konuyu açıklar,", "öbürü somutlaştırır."]) + par("p3", 176, "#f2c14e", 3, ["Böylece anlatım", "daha etkili olur."])
           + kutu("nerede", 30, 248, 308, 42, ["Düşünceyi geliştirme · Söz sanatı · İkna", "İknada sonu: Böylece okur … ister."], ACIK, 14)
           + g("soruOrn", kutu("so6", 40, 90, 320, 60, ["“Bu iki yolun birbiriyle ilişkisini", "açıklayınız.”"], ACIK, 16, False)))
B6.de("Bazı sorular ilişkisini ve katkısını sorar. Buna hazır bir cümlemiz var. Üç parça.", git=(366, 60), vurgu=["bas"])
B6.de("Bir: Birbirini tamamlar. Bu, ilişkisini anlatır.", ac=["p1"], git=(366, 82), vurgu=["p1"])
B6.de("İki: Biri konuyu açıklar, öbürü somutlaştırır. Yani ne iş yaptıklarını söyle.", ac=["p2"], git=(366, 144), vurgu=["p2"])
B6.de("Üç: Böylece anlatım daha etkili olur. Bu da katkısını anlatır.", ac=["p3"], git=(366, 206), vurgu=["p3"])
B6.de("Bu cümle üç soruda işine yarar. Ortadaki parça değişir. İkna sorusunda sonu da değişir: Böylece okur bunu ister.", ac=["nerede"], zip=[(366, 268), (366, 144)], vurgu=["nerede", "p2"])
B6.de("Akılda kalsın: Birbirini tamamlar. Böylece anlatım daha etkili olur.", zip=[(366, 82), (366, 206)], vurgu=["p1", "p3"])
B6.de("Şimdi sıra sende.", kapa=["bas", "p1", "p2", "p3", "nerede"], ac=["soruOrn"], git=PB)
B6 = B6.bitir("Cevabına nasıl başlarsın?", ["Birbirini tamamlar.", "Bence ikisi de güzel."], 0, "Hazır cümlenin birinci parçasını hatırla.",
              ara={"sonra": 4, "soru": "Katkısını hangi parça söylüyor? Dokun.", "hedef": "p3", "dokun": ["p1", "p2", "p3"]})

# ================= 7. Kişileştirme =================
agc = f"<path d='M-7,0 V-46 H7 V0 Z' fill='#8a5a2e' stroke='{KOYU}' stroke-width='1.4'/><circle cx='0' cy='-72' r='34' fill='#3f9a5f' stroke='{KOYU}' stroke-width='1.6'/><circle cx='-10' cy='-76' r='3.4' fill='{KOYU}'/><circle cx='10' cy='-76' r='3.4' fill='{KOYU}'/><path d='M-10,-64 Q0,-54 10,-64' stroke='{KOYU}' stroke-width='3' fill='none' stroke-linecap='round'/>"
kol = "<path d='M7,-36 Q36,-40 44,-74' stroke='#8a5a2e' stroke-width='7' fill='none' stroke-linecap='round'/><path d='M44,-74 l-7,-9 M44,-74 l2,-12 M44,-74 l10,-7' stroke='#8a5a2e' stroke-width='4.5' stroke-linecap='round'/>"
tas = f"<path d='M-26,0 Q-30,-22 -8,-25 Q18,-28 26,-8 Q28,0 22,0 Z' fill='#9aa3bf' stroke='{KOYU}' stroke-width='1.6'/>"
B7 = Sahne("Kişileştirme: insan gibi", "Ağaç el sallıyor: kişileştirme",
           g("yer", "<rect x='20' y='166' width='360' height='6' rx='3' fill='#3a4570'/>", False) + g("agac", koy(agc, 96, 166, 1.12) + koy(kol, 96, 166, 1.12), False) + g("cocuk", koy(kisi(0, 0, "#4f7cff"), 210, 166, 1.8), False)
           + g("tas", koy(tas, 304, 166, 1.1), False)
           + kagit("c1", 184, "“Ağaç bana el salladı.”", boy=16, w=322)
           + kutu("ne", 20, 230, 154, 34, "insana ait: el sallamak", MAVI, 12.5) + kutu("ad", 188, 230, 154, 34, "Kişileştirme", SARI, 17)
           + g("soruOrn", kutu("so7", 40, 100, 320, 50, "Hangisi insan gibi davranıyor?", ACIK, 17, False)))
B7.de("Ağaç bana el salladı. Bu cümlede bir tuhaflık var, değil mi?", ac=["c1"], git=(170, 60), vurgu=["agac", "c1"])
B7.de("El sallamak kimin işidir? İnsanın.", ac=["ne"], git=(210, 74), vurgu=["cocuk", "ne"])
B7.de("Ağaç burada insan gibi davranıyor. Buna kişileştirme denir.", ac=["ad"], git=(360, 246), vurgu=["ad"])
B7.de("Ağlamak, gülmek, küsmek, utanmak da insana aittir. Mısrada bunları ara.", git=(304, 110))
B7.de("Katkısını şöyle yazarım: Kişileştirme ağaca insan özelliği verir.", git=(96, 34), vurgu=["agac"])
B7.de("Akılda kalsın: İnsan gibi davranıyorsa kişileştirme.", git=(360, 246), vurgu=["ad"])
B7.de("Şimdi sıra sende.", kapa=["yer", "agac", "cocuk", "tas", "c1", "ne", "ad"], ac=["soruOrn"], git=PB)
B7 = B7.bitir("Hangi cümlede kişileştirme var?", ["Kapı gıcırdayarak kapandı.", "Kapı bana küstü."], 1, "Hangi işi yalnız insan yapar?",
              ara={"sonra": 3, "soru": "Hangisi insan gibi davranıyor? Dokun.", "hedef": "agac", "dokun": ["agac", "tas"], "yanlis": "Ağaç el sallıyor, taş ise öylece duruyor."})

# ================= 8. Benzetme =================
kar = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#fff' stroke='#b9cdec' stroke-width='1.5'/>" for x, y, r in ((-24, -10, 14), (0, -14, 18), (24, -10, 14)))
def kelm(id_, x, t, w, renk): return g(id_, f"<rect x='{x}' y='116' width='{w}' height='36' rx='9' fill='{renk}' stroke='#fff' stroke-width='2'/>" + yazi(None, x + w / 2, 140, t, "#1b2340", 18))
B8 = Sahne("Benzetme: gibi, sanki", "Kar pamuk gibi: benzetme",
           g("kar", koy("".join(f"<path d='M{x},{y - 6} v12 M{x - 5},{y - 3} l10,6 M{x + 5},{y - 3} l-10,6' stroke='#dff1ff' stroke-width='2.4' stroke-linecap='round'/>" for x, y in ((-30, -50), (0, -58), (28, -48), (-14, -32), (14, -30))) + "<path d='M-48,0 Q-20,-20 0,-10 Q24,-22 48,0 Z' fill='#eef6ff' stroke='#b9cdec' stroke-width='1.5'/>", 100, 98, 1.05), False)
           + g("pamuk", koy(kar + f"<path d='M-20,2 Q0,14 20,2 M0,6 V22' stroke='#8a5a2e' stroke-width='4' fill='none' stroke-linecap='round'/>", 262, 74, 1.1), False)
           + kelm("w1", 60, "Kar", 66, "#8fc1ff") + kelm("w2", 138, "pamuk", 90, "#7be0b0") + kelm("w3", 240, "gibi", 66, "#f2c14e")
           + kutu("ad", 20, 164, 322, 34, "Benzetme: kar → pamuk", SARI, 17)
           + kutu("giz", 20, 206, 322, 34, "inci dişler = inci gibi dişler", MOR, 16) + kutu("kat", 20, 248, 322, 38, "Katkısı: gözümüzde canlandırır.", ACIK, 16)
           + g("soruOrn", kutu("so8", 40, 100, 320, 50, "Hangisinde bir şey başka şeye benziyor?", ACIK, 15, False)))
B8.de("Kar yağıyor. Bembeyaz, yumuşacık. Neye benziyor? Pamuğa.", zip=[(172, 40), (330, 40)], vurgu=["kar", "pamuk"])
B8.de("Şair şöyle yazar: Kar pamuk gibi.", ac=["w1", "w2", "w3"], zip=[(93, 106), (183, 106), (273, 106)])
B8.de("Bir şeyi başka bir şeye benzettik. Buna benzetme denir. İşareti gibi ya da sanki.", ac=["ad"], git=(330, 134), vurgu=["w3", "ad"])
B8.de("Bazen gibi yazmaz. İnci dişler deriz. Aslında inci gibi dişler demektir.", ac=["giz"], git=(362, 222), vurgu=["giz"])
B8.de("Katkısını şöyle yazarım: Benzetme, anlatılanı gözümüzde canlandırır.", ac=["kat"], git=(362, 266), vurgu=["kat"])
B8.de("Akılda kalsın: Gibi, sanki varsa benzetme. İnsan gibi davranıyorsa kişileştirme.", git=(330, 134), vurgu=["w3"])
B8.de("Şimdi sıra sende.", kapa=["kar", "pamuk", "w1", "w2", "w3", "ad", "giz", "kat"], ac=["soruOrn"], git=PB)
B8 = B8.bitir("Hangi cümlede benzetme var?", ["Saçları ipek gibiydi.", "Saçlarını yavaşça taradı."], 0, "Benzetmenin işaret kelimesini ara.",
              ara={"sonra": 3, "soru": "Benzetmeyi hangi kelime gösteriyor? Dokun.", "hedef": "w3", "dokun": ["w1", "w2", "w3"], "gizle": ["ad"]})

# ================= 9. Kaç kişi, kim söylüyor? =================
kal = "".join(koy(kisi(0, 0, c), x, y, .8) for x, y, c in ((-46, -14, "#5c6aa0"), (-16, -18, "#2f9e6e"), (16, -18, "#c86bd6"), (46, -14, "#e08a3a"), (-32, 6, "#4f7cff"), (0, 4, "#e0565b"), (32, 6, "#29a3a3")))
hek = koy(kisi(0, 0, "#f4f7ff"), 0, 0, 1.7) + f"<path d='M-5,-26 v10 M-10,-21 h10' stroke='#e0565b' stroke-width='4' stroke-linecap='round'/>"
B9 = Sahne("Kaç kişi? Kim söylüyor?", "Toplumsal kanıt ve otorite",
           g("yer", "<rect x='20' y='112' width='322' height='6' rx='3' fill='#3a4570'/>", False) + g("kal", koy(kal, 98, 106), False) + g("hek", koy(hek, 268, 112), False)
           + kagit("r1", 126, ["10 bin kişi", "kullanıyor!"], x=20, w=154, boy=15) + kagit("r2", 126, ["Diş hekimi", "öneriyor."], x=188, w=154, boy=15)
           + kutu("a1", 20, 190, 154, 34, "Toplumsal kanıt", YESIL, 15.5) + kutu("a2", 188, 190, 154, 34, "Otorite", MAVI, 17)
           + kutu("d1", 20, 230, 154, 32, "merak uyandırır", ACIK, 14.5) + kutu("d2", 188, 230, 154, 32, "güven uyandırır", ACIK, 14.5)
           + g("soruOrn", kagit("so9", 80, ["“Bu kitabı 50 bin çocuk okudu.”"], False, boy=17)))
B9.de("Bir reklam görüyorum. Bir diş fırçası satıyorlar. Beni nasıl ikna ediyorlar?", git=(182, 40), vurgu=["kal", "hek"])
B9.de("Önce soruyorum: Kaç kişi yapıyor? On bin kişi kullanıyor diyor.", ac=["r1"], git=(98, 34), vurgu=["kal", "r1"])
B9.de("Çok kişi yapıyorsa adı toplumsal kanıt. İşareti büyük sayılar.", ac=["a1"], git=(182, 84), vurgu=["a1"])
B9.de("Sonra soruyorum: Kim söylüyor? Diş hekimi, yani işi bilen biri.", ac=["r2"], git=(268, 30), vurgu=["hek", "r2"])
B9.de("Uzman ya da güvenilir bir kurum söylüyorsa adı otorite.", ac=["a2"], git=(364, 206), vurgu=["a2"])
B9.de("Biri merak, öbürü güven uyandırır. Birbirini tamamlar. Okur ikna olur.", ac=["d1", "d2"], zip=[(98, 279), (268, 279)], vurgu=["d1", "d2"])
B9.de("Akılda kalsın: Çok kişi, toplumsal kanıt. Uzman, otorite.", zip=[(182, 84), (364, 206)], vurgu=["a1", "a2"])
B9.de("Şimdi sıra sende.", kapa=["yer", "kal", "hek", "r1", "r2", "a1", "a2", "d1", "d2"], ac=["soruOrn"], git=PB)
B9 = B9.bitir("Bu hangi ikna tekniği?", ["Otorite", "Toplumsal kanıt"], 1, "Cümle kim söylüyor diye mi anlatıyor, kaç kişi diye mi?",
              ara={"sonra": 4, "soru": "Otorite hangisi? Dokun.", "hedef": "hek", "dokun": ["kal", "hek"], "gizle": ["a1", "a2"], "yanlis": "Otorite, işi bilen kişidir."})

# ================= 10. Kıtlık ve ötekiler =================
bil = f"<path d='M-30,-18 H30 V-6 a6,6 0 0 0 0,12 V18 H-30 V6 a6,6 0 0 0 0,-12 Z' fill='#e0565b' stroke='#fff' stroke-width='1.8'/><path d='M12,-16 V16' stroke='#fff' stroke-width='1.8' stroke-dasharray='4 3'/><path d='M-20,-6 H4 M-20,4 H-2' stroke='#fff' stroke-width='3'/>"
hed = f"<rect x='-22' y='-30' width='44' height='30' fill='#7a5ce0' stroke='{KOYU}' stroke-width='1.5'/><rect x='-26' y='-40' width='52' height='12' rx='2' fill='#9a82ee' stroke='{KOYU}' stroke-width='1.5'/><path d='M0,-40 V0' stroke='#ffd166' stroke-width='6'/><path d='M0,-40 Q-16,-58 -18,-44 Q-14,-38 0,-40 Q16,-58 18,-44 Q14,-38 0,-40' fill='#ffd166' stroke='{KOYU}'/>"
B10 = Sahne("Az kaldı: kıtlık", "Kıtlık, karşılıkta bulunma, sevgi",
            g("bil", koy(bil, 60, 42, 1.05) + kagit("bilk", 24, "Son 3 bilet kaldı!", False, x=106, w=236, boy=16), False) + kutu("a1", 106, 66, 236, 30, "Kıtlık: az kaldı, süre bitiyor", SARI, 14)
            + g("tar", f"<rect x='34' y='110' width='52' height='46' rx='5' fill='#fff' stroke='#8fa3d8' stroke-width='1.6'/><rect x='34' y='110' width='52' height='14' rx='5' fill='#3b6fc4'/>" + yazi(None, 60, 148, "Cuma", "#1b2340", 14)
                + kagit("tark", 116, "Film cuma günü başlıyor.", False, x=106, w=236, boy=16)) + kutu("a2", 106, 158, 236, 28, "yalnız tarih: kıtlık değil", PEMBE, 14)
            + g("hed", koy(hed, 60, 246, 1)) + kutu("a3", 106, 200, 236, 42, ["Karşılıkta bulunma:", "önce hediye, sonra istek"], YESIL, 14)
            + g("kal2", koy(H["kalp"](), 60, 276, .9)) + kutu("a4", 106, 252, 236, 30, "Sevgi: sevdiğin kişi istiyor", MOR, 14)
            + g("soruOrn", kagit("so10", 80, ["“Sana bir kalem hediye ettik.", "Sen de bize uğra.”"], False, boy=17)))
B10.de("Son üç bilet kaldı! Bunu duyunca hemen almak istersin.", git=(364, 44), vurgu=["bil"])
B10.de("Az kaldı ya da süre bitiyor diyorsa bu tekniğin adı kıtlık.", ac=["a1"], git=(364, 84), vurgu=["a1"])
B10.de("Dikkat! Film cuma günü başlıyor. Burada yalnız bir tarih var. Bu kıtlık değil.", ac=["tar", "a2"], zip=[(364, 134), (364, 174)], vurgu=["a2"])
B10.de("Önce sana bir hediye verip sonra bir şey isterlerse, karşılıkta bulunma.", ac=["hed", "a3"], git=(364, 220), vurgu=["hed", "a3"])
B10.de("Sevdiğin biri istiyorsa adı sevgi.", ac=["kal2", "a4"], git=(364, 264), vurgu=["a4"])
B10.de("Akılda kalsın: Az kaldı diyorsa kıtlık. Tekniğin yanına metindeki sözü de yaz.", zip=[(364, 84), (364, 44)], vurgu=["a1", "bil"])
B10.de("Şimdi sıra sende.", kapa=["bil", "a1", "tar", "a2", "hed", "a3", "kal2", "a4"], ac=["soruOrn"], git=PB)
B10 = B10.bitir("Bu hangi ikna tekniği?", ["Karşılıkta bulunma", "Kıtlık"], 0, "Önce ne verdiler? Sonra ne istediler?",
                ara={"sonra": 3, "soru": "Kıtlık hangisi? Dokun.", "hedef": "bil", "dokun": ["bil", "tar"], "gizle": ["a1", "a2"], "yanlis": "Kıtlıkta az kaldı gibi bir söz olur."})

# ================= 11. E-posta =================
def sat(id_, y, t, renk): return g(id_, f"<rect x='52' y='{y}' width='280' height='30' rx='6' fill='{renk}' fill-opacity='.55'/>" + yazi(None, 60, y + 20, t, "#1b2340", 14, hiza="start"))
def num(id_, y, t): return g(id_, f"<rect x='338' y='{y + 3}' width='56' height='24' rx='8' fill='#1b2340' stroke='{SARI}' stroke-width='1.6'/>" + yazi(None, 366, y + 20, t, SARI, 13))
B11 = Sahne("E-posta dört parçadır", "Hitap, sorun ve duygu, istek, bitiş",
            g("pen", "<rect x='42' y='30' width='300' height='214' rx='10' fill='#fff' stroke='#8fa3d8' stroke-width='2'/><path d='M42,58 V40 a10,10 0 0 1 10,-10 H332 a10,10 0 0 1 10,10 V58 Z' fill='#3b6fc4'/>" + yazi(None, 58, 50, "Yeni e-posta", "#fff", 14, hiza="start"), False)
            + sat("m1", 66, "Sayın Müdürüm, merhaba.", "#ffd166") + sat("m2", 102, "Basketbol oynamayı çok seviyoruz.", "#ff9fb8") + sat("m3", 134, "Topumuz patladı, buna üzülüyoruz.", "#ff9fb8")
            + sat("m4", 170, "Yeni bir top alınmasını istiyoruz.", "#7be0b0") + sat("m5", 206, "Saygılarımla. Elif, 7/A", "#8fc1ff")
            + num("n1", 66, "hitap") + num("n2", 118, "sorun") + num("n3", 170, "istek") + num("n4", 206, "bitiş")
            + kutu("yok", 42, 254, 300, 32, "slm, nbr, emoji: yok", PEMBE, 15)
            + g("soruOrn", kutu("so11", 40, 100, 320, 50, "E-postan bitti. Son satırı yaz.", ACIK, 17, False)))
B11.de("Okul müdürüne e-posta yazıyorum. Dört parçası var. Bir: hitap. Sayın Müdürüm, merhaba.", ac=["m1", "n1"], git=(24, 81), vurgu=["m1"])
B11.de("İki: Duygumu ve sorunu yazıyorum. Oynamayı çok seviyoruz. Topumuz patladı, buna üzülüyoruz.", ac=["m2", "m3", "n2"], git=(24, 133), vurgu=["m2", "m3"])
B11.de("Üç: İsteğimi açıkça yazıyorum. Yeni bir top alınmasını istiyoruz.", ac=["m4", "n3"], git=(24, 185), vurgu=["m4"])
B11.de("Dört: Bitiş. Saygılarımla, adım ve sınıfım.", ac=["m5", "n4"], git=(24, 221), vurgu=["m5"])
B11.de("Hitap ve bitişin arasına üç dört cümle yazarım. Kısaltma ve emoji yazmam.", ac=["yok"], git=(24, 268), vurgu=["yok"])
B11.de("Akılda kalsın: Hitap, sorun, istek, bitiş. Neden istediğini de yaz.", zip=[(24, 81), (24, 133), (24, 185), (24, 221)], vurgu=["n1", "n2", "n3", "n4"])
B11.de("Şimdi sıra sende.", kapa=["pen", "m1", "m2", "m3", "m4", "m5", "n1", "n2", "n3", "n4", "yok"], ac=["soruOrn"], git=PB)
B11 = B11.bitir("E-postanın son satırı hangisi?", ["Hadi görüşürüz!", "Saygılarımla. Elif, 7/A"], 1, "Müdüre nasıl saygılı biter? Adını da yaz.",
                ara={"sonra": 3, "soru": "İsteğim hangi satırda? Dokun.", "hedef": "m4", "dokun": ["m1", "m2", "m4", "m5"], "gizle": ["n1", "n2", "n3", "n4"]})

# ================= 12. Hangi araç, neden? + dilekçe =================
B12 = Sahne("Aracı seç, nedenini yaz", "E-posta, dilekçe, sosyal medya mesajı ve dilekçe kalıbı",
            kutu("a1", 20, 18, 100, 34, "E-posta", YESIL, 16, False) + kutu("a2", 130, 18, 100, 34, "Dilekçe", MAVI, 16, False) + kutu("a3", 240, 18, 102, 34, "Mesaj", PEMBE, 16, False)
            + kutu("ned", 20, 62, 322, 34, "Çünkü hızlı ve yazılı ulaşır.", SARI, 16)
            + g("dk", "<rect x='30' y='106' width='300' height='182' rx='4' fill='#fff' stroke='#c9d3f2' stroke-width='2'/>")
            + g("d1", "<rect x='40' y='114' width='280' height='24' rx='5' fill='#ffd166' fill-opacity='.55'/>" + yazi(None, 180, 131, "ATATÜRK ORTAOKULU MÜDÜRLÜĞÜNE", "#1b2340", 11.5))
            + g("d2", "<path d='M46,156 H314 M46,170 H314 M46,184 H200' stroke='#b9c3dc' stroke-width='4' stroke-linecap='round'/>")
            + g("d3", "<rect x='40' y='196' width='280' height='38' rx='5' fill='#7be0b0' fill-opacity='.55'/>" + yazi(None, 50, 212, "Gereğinin yapılmasını", "#1b2340", 13, hiza="start") + yazi(None, 50, 228, "saygılarımla arz ederim.", "#1b2340", 13, hiza="start"))
            + g("d4", "<rect x='236' y='240' width='84' height='42' rx='5' fill='#8fc1ff' fill-opacity='.55'/>" + yazi(None, 278, 257, "tarih, ad", "#1b2340", 12.5) + yazi(None, 278, 274, "imza", "#1b2340", 12.5))
            + g("soruOrn", kutu("so12", 40, 100, 320, 50, "E-postayı seçtin. Nedenini yaz.", ACIK, 17, False)))
B12.de("Soru üç araç verir, birini seç der. Üçü de olur. Biz e-postayı seçelim.", zip=[(292, 74), (180, 74), (70, 74)], vurgu=["a1"])
B12.de("Sonra nedenini yaz: Çünkü hızlı ve yazılı ulaşır. Kolay demek yetmez.", ac=["ned"], git=(362, 78), vurgu=["ned"])
B12.de("Bir de dilekçeye bakalım. Belki o sorulur. Kurumun adıyla başlar: Müdürlüğüne.", ac=["dk", "d1"], git=(356, 126), vurgu=["a2", "d1"])
B12.de("Ortaya sorununu ve isteğini yazarsın.", ac=["d2"], git=(356, 170), vurgu=["d2"])
B12.de("Bitişi hep aynıdır: Gereğinin yapılmasını saygılarımla arz ederim.", ac=["d3"], git=(356, 214), vurgu=["d3"])
B12.de("Tarih, ad ve imza sağ altta durur.", ac=["d4"], git=(356, 258), vurgu=["d4"])
B12.de("Akılda kalsın: Aracı seç, nedenini yaz. Hızlı ve yazılı.", zip=[(70, 74), (362, 78)], vurgu=["a1", "ned"])
B12.de("Şimdi sıra sende.", kapa=["a1", "a2", "a3", "ned", "dk", "d1", "d2", "d3", "d4"], ac=["soruOrn"], git=PB)
B12 = B12.bitir("Hangi neden daha çok puan getirir?", ["Hızlı ve yazılı ulaşır.", "Çünkü kolay."], 0, "Müdüre nasıl ulaştığını söyleyen nedeni ara.",
                ara={"sonra": 4, "soru": "Dilekçenin bitiş cümlesi nerede? Dokun.", "hedef": "d3", "dokun": ["d1", "d2", "d3"]})

IZLE = {"baslik": "Türkçe 2. Yazılı: Hatırla", "yazili": True, "bolumler": [B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, B11, B12]}
