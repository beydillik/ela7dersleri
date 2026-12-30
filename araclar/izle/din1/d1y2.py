# Din Kültürü 1. Dönem 2. Yazılı (Senaryo 5) — "Hatırla ve Tekrarla" animasyonları (31 Aralık 2026). Dersin robotu LEKLE sahnenin içinde.
# 10 kısa bölüm; konu başına 2–3. Yazılı verisi (araclar/yazili/din1_d1y2.py) kazanımda "anim": [bölüm sıraları] ile bağlar; oynatan: defter.js yzHatirla.
# Kaynak: ders kitabı s. 32–35, 51–53, 56, 58, 59, 61, 62, 64, 68–72 ve MEB çözümleri (soru 4–10). Peygamber ve melek çizilmez; kıssa yalnız sözle ve kurbanlık koçla anlatılır.
import json, os, runpy
BU = os.path.dirname(os.path.abspath(__file__))
H = runpy.run_path(os.path.join(BU, "..", "tr2", "_hak.py"))
M = runpy.run_path(os.path.join(BU, "..", "mat1", "_t2.py"))
koy, kisi, KOYU = H["koy"], H["kisi"], H["KOYU"]
yazi, kay, svg = M["yazi"], M["kay"], M["svg"]
SARI, ACIK, SOLUK, YESIL, MAVI, PEMBE, MOR = "#f2c14e", "#f5f6fa", "#9aa3bf", "#7be0b0", "#8fc1ff", "#ff9fb8", "#c3b0ff"
PB = (372, 268)
_bot = json.load(open(os.path.join(BU, "..", "..", "..", "public", "din1", "ders.json"), encoding="utf-8"))["bot"]["svg"]
LEKLE_IC = _bot[_bot.index(">") + 1:_bot.rindex("</svg>")]


def lekle(x, y): return f"<g id='lekle' transform='translate({x:.0f} {y:.0f})'><g transform='translate(-18 -18) scale(.56)'>{LEKLE_IC}</g></g>"


class Sahne:
    """Bölümü kurar. Lekle her adımda anlattığı yere uçar: git=(x, y); zip=[(x, y)…] art arda konar."""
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
            a["yol"] = {"n": "lekle", "p": y}
        s.ad.append(a); return s

    def bitir(s, soru, sec, dogru, ipucu, ara=None):
        r = {"baslik": s.b, "sahne": svg(s.et, s.ic + s.yol + lekle(*s.bas)), "adimlar": s.ad, "ozet": [1, len(s.ad) - 2],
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


def ok(id_, x1, y, x2, renk=SOLUK, gizli=True): return g(id_, f"<path d='M{x1},{y} H{x2 - 6}' stroke='{renk}' stroke-width='3'/><path d='M{x2 - 8},{y - 6} L{x2},{y} L{x2 - 8},{y + 6} Z' fill='{renk}'/>", gizli)
def kabe(): return ("<path d='M-34,0 V-58 H20 L34,-66 V-10 L20,0 Z' fill='#14161f' stroke='#aab4d4' stroke-width='1.6'/><path d='M20,0 V-58 L34,-66 V-10 Z' fill='#262a3a'/><path d='M-34,-48 H20 L34,-56 V-48 L20,-40 H-34 Z' fill='#d4a72c'/>"
                    "<rect x='-2' y='-32' width='13' height='28' fill='#d4a72c'/>")
def tepe(w=70, h=44): return f"<path d='M{-w / 2},0 Q{-w / 4},{-h * .9} 0,{-h} Q{w / 4},{-h * .9} {w / 2},0 Z' fill='#a9855a' stroke='{KOYU}' stroke-width='1.6'/>"
def cadir(): return f"<path d='M-20,0 L0,-26 L20,0 Z' fill='#f4f7ff' stroke='{KOYU}' stroke-width='1.4'/><path d='M-5,0 L0,-16 L5,0 Z' fill='#9aa3bf'/>"
def ev(renk="#f4ecd4", kapi="#8a5a2e"): return f"<rect x='-26' y='-36' width='52' height='36' fill='{renk}' stroke='{KOYU}' stroke-width='1.5'/><path d='M-32,-36 L0,-60 L32,-36 Z' fill='#c0563a' stroke='{KOYU}' stroke-width='1.5'/><rect x='-8' y='-24' width='16' height='24' fill='{kapi}' stroke='{KOYU}'/><rect x='12' y='-28' width='9' height='9' fill='#8fc1ff'/>"
def koc(): return (f"<path d='M-14,-4 V8 M-6,-3 V8 M8,-3 V8 M16,-4 V8' stroke='{KOYU}' stroke-width='4' stroke-linecap='round'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#fffaf0' stroke='#cfc3a0' stroke-width='1.4'/>" for x, y, r in ((-16, -14, 11), (-2, -20, 12), (12, -14, 11), (-4, -8, 11), (6, -8, 10)))
                   + f"<ellipse cx='27' cy='-22' rx='9' ry='11' fill='#e8d9bd' stroke='{KOYU}' stroke-width='1.3'/><circle cx='29' cy='-24' r='1.7' fill='{KOYU}'/><path d='M22,-31 q-12,-4 -11,7 q2,8 9,4' stroke='#b08a4a' stroke-width='4' fill='none' stroke-linecap='round'/>")
def paket(): return f"<path d='M-16,0 L-13,-22 H13 L16,0 Z' fill='#fff' stroke='#8fa3d8' stroke-width='1.6'/><path d='M-7,-22 Q0,-34 7,-22' stroke='#8fa3d8' stroke-width='2.4' fill='none'/><path d='M-6,-12 q6,-6 12,0 q-2,7 -8,6 q-5,0 -4,-6 Z' fill='#e0565b'/>"
def zemzem(): return f"<rect x='-22' y='-26' width='16' height='26' rx='4' fill='#cfe9ff' stroke='{KOYU}' stroke-width='1.3'/><rect x='-18' y='-33' width='8' height='8' fill='#3b6fc4'/><path d='M-20,-15 H-8 V-2 H-20 Z' fill='#4f9be0'/>" + "".join(f"<ellipse cx='{x}' cy='{y}' rx='6.5' ry='4.4' fill='#7a3f1d' stroke='#f3dfb0' stroke-width='.9'/>" for x, y in ((4, -4), (17, -4), (10, -11)))
def balon(w, h): return f"<path d='M{-w / 2},{-h} H{w / 2} V0 H8 L0,12 L-6,0 H{-w / 2} Z' fill='#fff' stroke='#8fa3d8' stroke-width='1.6' stroke-linejoin='round'/>"
def yer(y, x=20, w=322): return g("yer", f"<rect x='{x}' y='{y}' width='{w}' height='6' rx='3' fill='#3a4570'/>", False)


# ================= 1. Bilirim, öyle davranırım =================
SAT = [("Yazılıyor", "sorumlu davranır", MAVI), ("Hesap verecek", "kötülükten uzak durur", SARI), ("Dünya imtihan", "zorlukta sabreder", YESIL), ("Karşılığı var", "iyilik yapar", PEMBE)]
B1 = Sahne("Bilen insan nasıl davranır?", "Melek ve ahiret inancı: dört bilgi, dört davranış",
           "".join(kutu(f"b{i}", 20, 34 + i * 50, 128, 40, a, r, 15) + ok(f"o{i}", 152, 54 + i * 50, 174, r) + kutu(f"d{i}", 178, 34 + i * 50, 166, 40, d, r, 14) for i, (a, d, r) in enumerate(SAT))
           + yazi("bas1", 84, 24, "Ne bilir?", ACIK, 15) + yazi("bas2", 260, 24, "Ne yapar?", ACIK, 15)
           + kutu("cum", 20, 240, 324, 46, ["Sabreder, çünkü dünyanın", "imtihan yeri olduğunu bilir."], ACIK, 15)
           + g("soruOrn", koy(kisi(0, 0, "#c86bd6"), 200, 210, 2.4) + kagit("so1", 40, ["Elif yerdeki çöpleri topladı.", "Bunu kimseye söylemedi."], False)))
B1.de("Meleklere ve ahirete inanan insan bazı şeyleri bilir. Bildiği için de güzel davranır.", zip=[(84, 60), (260, 60)], vurgu=["bas1", "bas2"])
B1.de("Bir: Yaptıklarının yazıldığını bilir. Bu yüzden sorumlu davranır.", ac=["b0", "o0", "d0"], git=(364, 54), vurgu=["b0", "d0"])
B1.de("İki: Ahirette hesap vereceğini bilir. Bu yüzden kötülükten uzak durur.", ac=["b1", "o1", "d1"], git=(364, 104), vurgu=["b1", "d1"])
B1.de("Üç: Dünyanın bir imtihan yeri olduğunu bilir. Zorluk gelince sabreder.", ac=["b2", "o2", "d2"], git=(364, 154), vurgu=["b2", "d2"])
B1.de("Dört: Güzel davranışının karşılığını ahirette göreceğini bilir. İyilik yapar.", ac=["b3", "o3", "d3"], git=(364, 204), vurgu=["b3", "d3"])
B1.de("Cevaba önce davranışı yazıyorum. Sonra çünkü ile bildiği şeyi ekliyorum.", ac=["cum"], git=(364, 262), vurgu=["cum"])
B1.de("Akılda kalsın: Davranış ve neden birlikte tam puan getirir. Arasına çünkü koy.", zip=[(364, 154), (364, 262)], vurgu=["d2", "b2", "cum"])
B1.de("Şimdi sıra sende. Elif'e bak.", kapa=["bas1", "bas2", "cum"] + [f"{h}{i}" for h in "bod" for i in range(4)], ac=["soruOrn"], git=PB)
B1 = B1.bitir("Elif neyi biliyor?", ["Yaptığının unutulacağını.", "Yaptığının yazıldığını."], 1, "Kimse görmedi ama Elif yine de iyi davrandı. Yaptıkları ne oluyor?",
              ara={"sonra": 3, "soru": "Sabreden insan neyi bilir? Dokun.", "hedef": "b2", "dokun": ["b0", "b1", "b2"], "gizle": ["d0", "d1", "d2", "o0", "o1", "o2"]})

# ================= 2. Hadisten davranış çıkar =================
B2 = Sahne("Hadisteki davranışı bul", "Komşuyu rahatsız etmemek, misafire ikram, güzel söz",
           kagit("h", 14, ["“Allah'a ve ahiret gününe iman eden kişi", "komşusunu rahatsız etmesin.” (Ebu Dâvûd)"], False, w=360, boy=14)
           + kagit("m", 14, ["“Kim içinden iyiliğe yönelten bir ses duyarsa", "bilsin ki o meleğin sesidir…” (Tirmizi)"], w=360, boy=14) + yer(156)
           + g("s1", koy(ev(), 74, 156, 1.1)) + g("s2", koy(kisi(0, 0, "#2f9e6e"), 168, 156, 1.75) + koy(f"<ellipse cx='0' cy='0' rx='18' ry='5' fill='#fff' stroke='{KOYU}'/><path d='M-9,-4 a9,8 0 0 1 18,0 Z' fill='#e88a5a' stroke='{KOYU}'/>", 208, 124, 1))
           + g("s3", koy(kisi(0, 0, "#4f7cff"), 296, 156, 1.45) + koy(balon(92, 26), 296, 98) + yazi(None, 296, 90, "Kolay gelsin!", "#1b2340", 13))
           + kutu("y1", 20, 172, 104, 40, ["komşusunu", "rahatsız etmez"], MAVI, 13) + kutu("y2", 130, 172, 104, 40, ["misafirine", "ikram eder"], YESIL, 13) + kutu("y3", 240, 172, 104, 40, ["güzel", "konuşur"], PEMBE, 13)
           + kutu("ck", 20, 224, 324, 34, "çünkü hesap vereceğini bilir", SARI, 17)
           + g("soruOrn", kagit("so2", 60, ["Ahirete inanan Ozan, yanlışlıkla", "kardeşinin oyuncağını kırdı."], False)))
B2.de("Soruda bir hadis verilebilir. Ne kazandırır, gerekçesiyle yaz der. Hadisin içinde davranışlar gizlidir.", git=(364, 88), vurgu=["h"])
B2.de("Birinci davranış komşuyla ilgili. İnanan kişi komşusunu rahatsız etmez.", ac=["s1", "y1"], git=(122, 122), vurgu=["s1", "y1"])
B2.de("Aynı hadiste misafir de var. İnanan kişi misafirine ikram eder.", ac=["s2", "y2"], git=(210, 88), vurgu=["s2", "y2"])
B2.de("Üçüncüsü konuşmayla ilgili. Ya güzel konuşur ya da susar.", ac=["s3", "y3"], git=(364, 122), vurgu=["s3", "y3"])
B2.de("Üç davranış buldum. Şimdi nedenini ekliyorum: Çünkü ahirette hesap vereceğini bilir.", ac=["ck"], git=(366, 240), vurgu=["ck"])
B2.de("Meleği anlatan hadiste ise şöyle derim: İçindeki iyilik sesine uyar, iyilik yapar.", kapa=["h"], ac=["m"], git=(366, 192), vurgu=["m"])
B2.de("Akılda kalsın: Soru üç tane istiyorsa üç tane say. Sonra nedenini yaz.", zip=[(122, 122), (210, 88), (366, 192)], vurgu=["y1", "y2", "y3", "ck"])
B2.de("Şimdi sıra sende. Ozan'ı oku.", kapa=["m", "yer", "s1", "s2", "s3", "y1", "y2", "y3", "ck"], ac=["soruOrn"], git=PB)
B2 = B2.bitir("Hesap vereceğini bilen Ozan ne yapar?", ["Doğruyu söyler, özür diler.", "Oyuncağı saklar."], 0, "Hesap vereceğini bilen insan nasıl davranıyordu?",
              ara={"sonra": 3, "soru": "Misafirle ilgili davranış hangisi? Dokun.", "hedef": "s2", "dokun": ["s1", "s2", "s3"], "gizle": ["y1", "y2", "y3"]})

# ================= 3. Dönmek, yürümek, beklemek =================
B3 = Sahne("Tavaf, say, vakfe", "Tavaf dönmek, say iki tepe arasında yürümek, vakfe beklemek",
           g("s1", "<ellipse cx='92' cy='104' rx='72' ry='24' fill='none' stroke='#7be0b0' stroke-width='3' stroke-dasharray='7 6'/><path d='M158,112 l9,-12 l3,14 Z' fill='#7be0b0'/>" + koy(kabe(), 92, 108, .95)
             + "".join(koy(kisi(0, 0, "#f4f7ff"), x, y, .55) for x, y in ((30, 114), (56, 128), (92, 134), (130, 128))))
           + g("s2", koy(tepe(), 216, 108) + koy(tepe(), 328, 108) + "<path d='M248,100 H296' stroke='#8fc1ff' stroke-width='3' stroke-dasharray='7 6'/><path d='M294,94 l9,6 l-9,6 Z' fill='#8fc1ff'/>" + koy(kisi(0, 0, "#f4f7ff"), 272, 124, .95)
             + yazi(None, 216, 128, "Safa", ACIK, 14) + yazi(None, 328, 128, "Merve", ACIK, 14))
           + kutu("a1", 32, 146, 122, 34, "Tavaf", YESIL, 17) + kutu("a2", 212, 146, 122, 34, "Say", MAVI, 17)
           + g("s3", koy(tepe(110, 40), 74, 250) + "".join(koy(kisi(0, 0, "#f4f7ff"), x, y, .8) for x, y in ((48, 246), (76, 244), (104, 246))))
           + kutu("a3", 148, 208, 80, 40, "Vakfe", PEMBE, 17) + yazi("a3b", 236, 233, "beklemek", ACIK, 16, "iz-gizli", "start")
           + kutu("sv", 20, 258, 322, 30, "Bir tur = şavt. Yedi şavt = bir tavaf.", SARI, 15)
           + g("soruOrn", kutu("so3", 40, 100, 320, 50, "Hacda beklemenin adı ne?", ACIK, 18, False)))
B3.de("Hacda adı karışan üç iş var. Harekete bakarsan karışmaz.", git=(364, 40))
B3.de("Birincisi dönmek. Kâbe'nin etrafında yedi kez dönülür. Adı tavaf.", ac=["s1", "a1"], zip=[(184, 60), (174, 160)], vurgu=["s1", "a1"])
B3.de("İkincisi yürümek. Safa ile Merve tepeleri arasında yedi kez gidip gelinir. Adı say.", ac=["s2", "a2"], zip=[(272, 60), (362, 160)], vurgu=["s2", "a2"])
B3.de("Üçüncüsü beklemek. Arafat'ta bir süre durulur, beklenir. Adı vakfe.", ac=["s3", "a3", "a3b"], git=(330, 226), vurgu=["s3", "a3"])
B3.de("Bir kelime daha: Tavafta tek bir tura şavt denir.", ac=["sv"], git=(364, 272), vurgu=["sv"])
B3.de("Akılda kalsın: Dönmek tavaf, yürümek say, beklemek vakfe.", zip=[(174, 160), (362, 160), (330, 226)], vurgu=["a1", "a2", "a3"])
B3.de("Şimdi sıra sende.", kapa=["s1", "a1", "s2", "a2", "s3", "a3", "a3b", "sv"], ac=["soruOrn"], git=PB)
B3 = B3.bitir("Hacda beklemeye ne denir?", ["Vakfe", "Şavt"], 0, "Şavt bir turdur. Arafat'ta ne yapılıyordu?",
              ara={"sonra": 3, "soru": "Say hangisi? Dokun.", "hedef": "s2", "dokun": ["s1", "s2", "s3"], "gizle": ["a1", "a2", "a3", "a3b"], "yanlis": "Sayda iki tepe arasında yürünür."})

# ================= 4. Nerede ne yapılır? =================
B4 = Sahne("Nerede ne yapılır?", "Kâbe, Mina, Müzdelife, Arafat ve orada yapılanlar",
           g("yol", "<path d='M52,118 Q130,140 200,120 T348,118' fill='none' stroke='#6b5a3a' stroke-width='12' stroke-linecap='round'/><path d='M52,118 Q130,140 200,120 T348,118' fill='none' stroke='#f3dfb0' stroke-width='2' stroke-dasharray='8 7'/>", False)
           + g("y1", koy(kabe(), 56, 108, .8), False) + g("y2", koy(cadir(), 136, 118, .9) + koy(cadir(), 160, 122, .9), False)
           + g("y3", "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='#cfd8ea' stroke='{KOYU}'/>" for x, y in ((232, 112), (242, 106), (252, 112), (242, 115))) + "<path d='M250,70 a14,14 0 1 0 8,24 a11,11 0 0 1 -8,-24' fill='#ffe9a8'/>", False)
           + g("y4", koy(tepe(80, 52), 342, 116), False)
           + "".join(yazi(f"n{i}", x, 156, t, ACIK, 15) for i, (x, t) in enumerate(((56, "Kâbe"), (148, "Mina"), (242, "Müzdelife"), (342, "Arafat"))))
           + kutu("i1", 14, 166, 84, 40, "tavaf", YESIL, 16) + kutu("i2", 104, 166, 88, 68, ["şeytan", "taşlama,", "kurban"], PEMBE, 14.5) + kutu("i3", 198, 166, 88, 40, "vakfe", MAVI, 16) + kutu("i4", 292, 166, 96, 54, ["farz olan", "vakfe"], SARI, 15)
           + g("soruOrn", kutu("so4", 40, 100, 320, 50, "Şeytan taşlama nerede?", ACIK, 18, False)))
B4.de("Haccın dört önemli yerine bakalım. Her yerin bir işi var. Hadi yola çıkalım.", zip=[(56, 36), (148, 74), (242, 50), (342, 46)], vurgu=["yol"])
B4.de("Kâbe'de tavaf yapılır. Yani etrafında dönülür.", ac=["i1"], git=(56, 36), vurgu=["y1", "i1"])
B4.de("Arafat'ta vakfe yapılır. Bu vakfe farzdır. Yani haccın olmazsa olmazıdır.", ac=["i4"], git=(342, 46), vurgu=["y4", "i4"])
B4.de("Müzdelife'de de bir süre beklenir. Burada da vakfe var.", ac=["i3"], git=(242, 50), vurgu=["y3", "i3"])
B4.de("Mina'da iki iş var. Şeytan taşlanır ve kurban kesilir.", ac=["i2"], git=(148, 74), vurgu=["y2", "i2"])
B4.de("Akılda kalsın: Beklenen yerler Arafat ve Müzdelife. Mina'da taş ve kurban.", zip=[(342, 46), (242, 50), (148, 74)], vurgu=["i4", "i3", "i2"])
B4.de("Şimdi sıra sende.", kapa=["yol", "y1", "y2", "y3", "y4", "n0", "n1", "n2", "n3", "i1", "i2", "i3", "i4"], ac=["soruOrn"], git=PB)
B4 = B4.bitir("Şeytan taşlama nerede yapılır?", ["Arafat'ta", "Mina'da"], 1, "Çadırların olduğu yerde iki iş vardı.",
              ara={"sonra": 3, "soru": "Farz olan vakfe nerede? Dokun.", "hedef": "y4", "dokun": ["y1", "y2", "y4"], "gizle": ["i1", "i3", "i4"]})

# ================= 5. Üç farz ve umre =================
UC = ("ihram", "Arafat vakfesi", "tavaf"); DORT = ("ihram", "tavaf", "say", "tıraş")
B5 = Sahne("Haccın üç farzı ve umre", "Üç farz: ihram, vakfe, tavaf. Umre: ihram, tavaf, say, tıraş",
           yazi("t1", 20, 32, "Haccın farzları", SARI, 17, "", "start")
           + "".join(kutu(f"f{i}", (20, 104, 252)[i], 42, (78, 142, 90)[i], 40, a, SARI, 16) for i, a in enumerate(UC))
           + yazi("t2", 20, 118, "Umrede yapılanlar", YESIL, 17, "iz-gizli", "start")
           + "".join(kutu(f"u{i}", 20 + i * 82, 128, 74, 40, a, YESIL, 16) for i, a in enumerate(DORT))
           + kutu("yok", 20, 180, 322, 36, "Umrede vakfe yok. Arafat'a gidilmez.", PEMBE, 15)
           + kutu("k1", 20, 228, 156, 54, ["Hac: farz", "zamanı belli"], SARI, 15) + kutu("k2", 186, 228, 156, 54, ["Umre: sünnet", "yıl boyu yapılır"], YESIL, 15)
           + g("soruOrn", kutu("so5", 40, 100, 320, 50, "Umre mi, hac mı? Dikkat et.", ACIK, 17, False)))
B5.de("Haccın üç farzı var. Farz, Allah'ın kesin emri demek.", git=(364, 26), vurgu=["t1"])
B5.de("Önce ihrama girilir. Sonra Arafat'ta vakfe yapılır. Sonra Kâbe tavaf edilir. İhram, vakfe, tavaf.", ac=["f0", "f1", "f2"], zip=[(59, 100), (175, 100), (297, 100)], vurgu=["f0", "f1", "f2"])
B5.de("Şimdi umreye bakalım. Dört iş var: ihram, tavaf, say ve tıraş.", ac=["t2", "u0", "u1", "u2", "u3"], zip=[(57, 188), (139, 188), (221, 188), (303, 188)], vurgu=["u0", "u1", "u2", "u3"])
B5.de("Dikkat! Umrede vakfe yoktur. Çünkü umrede Arafat'a gidilmez.", ac=["yok"], git=(364, 198), vurgu=["yok"])
B5.de("Hac farzdır, belli bir zamanda yapılır. Umre sünnettir, hac günleri dışında yıl boyu yapılabilir.", ac=["k1", "k2"], zip=[(364, 240), (364, 262)], vurgu=["k1", "k2"])
B5.de("Akılda kalsın: Haccın farzı ihram, vakfe, tavaf. Umrede ihram, tavaf, say.", zip=[(364, 62), (364, 148)], vurgu=["f0", "f1", "f2", "u0", "u1", "u2"])
B5.de("Şimdi sıra sende.", kapa=["t1", "t2", "f0", "f1", "f2", "u0", "u1", "u2", "u3", "yok", "k1", "k2"], ac=["soruOrn"], git=PB)
B5 = B5.bitir("Hangisi yalnız hacda yapılır?", ["Arafat'ta vakfe", "Kâbe'yi tavaf"], 0, "Umrede hangi yere gidilmiyordu?",
              ara={"sonra": 2, "soru": "Haccın farzı olmayan hangisi? Dokun.", "hedef": "u2", "dokun": ["f1", "f2", "u2"], "yanlis": "Farzlar: ihram, vakfe, tavaf."})

# ================= 6. Kıssadan bugüne =================
B6 = Sahne("Kıssa ile kurbanın bağı", "Teslimiyet ve bağlılık: kıssadan bugüne",
           yer(116) + g("koc", koy(koc(), 176, 103, 1.7), False)
           + yazi("bas", 184, 34, "Hz. İbrahim ve Hz. İsmail", ACIK, 17)
           + kutu("s1", 20, 136, 154, 50, ["O gün:", "emre teslim oldular"], YESIL, 14) + kutu("s2", 190, 136, 154, 50, ["Bugün:", "bağlılık gösterilir"], MAVI, 14)
           + kutu("cv", 20, 200, 324, 84, ["Onlar Allah'ın emrine teslim oldular.", "Müslümanlar da kurban keserek", "Allah'a bağlılıklarını gösterir."], SARI, 15)
           + g("soruOrn", kutu("so6", 40, 90, 320, 60, ["Teslim olmak:", "Allah'ın emrine uymak"], ACIK, 17, False)))
B6.de("Hazreti İbrahim rüyasında oğlunu kurban ettiğini gördü. Bunun Allah'ın emri olduğunu anladı. Oğlu Hazreti İsmail'e anlattı.", git=(336, 40), vurgu=["bas"])
B6.de("Hazreti İsmail sabredeceğini söyledi. İkisi de Allah'ın emrine teslim oldu. Karşı çıkmadılar.", ac=["s1"], git=(96, 122), vurgu=["s1"])
B6.de("Allah da onlara bir kurbanlık gönderdi.", git=(262, 66), vurgu=["koc"])
B6.de("Bugün Müslümanlar kurban keserken bu olayı hatırlar. Allah'a bağlılıklarını gösterirler.", ac=["s2"], git=(364, 160), vurgu=["s2"])
B6.de("Soru aradaki ilişkiyi isterse iki parçayı birleştiririm: Onlar teslim oldular. Müslümanlar da bağlılıklarını gösterir.", ac=["cv"], git=(366, 242), vurgu=["cv"])
B6.de("Akılda kalsın: Kıssayı baştan sona anlatma. O gün ve bugün, iki cümle yeter.", zip=[(96, 122), (364, 160)], vurgu=["s1", "s2"])
B6.de("Şimdi sıra sende.", kapa=["yer", "koc", "bas", "s1", "s2", "cv"], ac=["soruOrn"], git=PB)
B6 = B6.bitir("Hangisi teslim olan birinin sözüdür?", ["Ben istemiyorum.", "Allah'ın emrini yaparım."], 1, "Teslim olan kişi emre karşı çıkmaz.",
              ara={"sonra": 3, "soru": "Bugünü anlatan kutu hangisi? Dokun.", "hedef": "s2", "dokun": ["s1", "s2"]})

# ================= 7. Kurban niçin kesilir? =================
B7 = Sahne("Kurban niçin kesilir?", "Et ve kan için değil, Allah'ın rızası için; eti üçe bölmek",
           g("et", koy(paket(), 76, 84, 1.7), False) + g("kalp", koy(H["kalp"](), 262, 74, 2.1), False)
           + g("cz", "<path d='M46,34 L106,92 M106,34 L46,92' stroke='#ff6b6b' stroke-width='6' stroke-linecap='round'/>")
           + kutu("a1", 20, 100, 124, 44, ["et ve kan", "ulaşmaz"], PEMBE, 14.5) + kutu("a2", 190, 100, 152, 44, ["takva ulaşır:", "Allah'a saygı"], YESIL, 14.5)
           + kutu("cv", 20, 156, 322, 50, ["Et için değil,", "Allah'ın rızasını kazanmak için."], SARI, 16)
           + "".join(kutu(f"p{i}", 20 + i * 110, 244, 102, 42, t, MAVI, 13) for i, t in enumerate((["ihtiyaç", "sahipleri"], ["akraba", "ve komşular"], "aile")))
           + yazi("pb", 184, 232, "Tavsiye: Et üçe bölünür", ACIK, 15, "iz-gizli")
           + g("soruOrn", kutu("so7", 40, 100, 320, 50, "Asıl amacı bul.", ACIK, 18, False)))
B7.de("Kurban eti dağıtmak çok güzeldir. Ama kurbanın asıl amacı bu değildir.", git=(140, 50), vurgu=["et"])
B7.de("Ayette şöyle anlatılır: Etler ve kanlar Allah'a ulaşmaz.", ac=["cz", "a1"], git=(166, 120), vurgu=["a1"])
B7.de("Ona takva ulaşır. Takva, Allah'a saygı duymak ve O'nun istemediği şeylerden sakınmaktır.", ac=["a2"], git=(364, 122), vurgu=["kalp", "a2"])
B7.de("Niçin kesilir diye sorarsa şunu yazarım: Et için değil, Allah'ın rızasını kazanmak için.", ac=["cv"], git=(364, 182), vurgu=["cv"])
B7.de("Hazreti Peygamber etin üçe bölünmesini tavsiye etmiş. İhtiyaç sahipleri, akraba ve komşular, aile.", ac=["pb", "p0", "p1", "p2"], zip=[(71, 212), (181, 212), (364, 264)], vurgu=["p0", "p1", "p2"])
B7.de("Akılda kalsın: Rıza ve bağlılık. Allah'ın rızasını kazanmak, O'na bağlılığını göstermek.", git=(364, 182), vurgu=["cv", "kalp"])
B7.de("Şimdi sıra sende.", kapa=["et", "kalp", "cz", "a1", "a2", "cv", "pb", "p0", "p1", "p2"], ac=["soruOrn"], git=PB)
B7 = B7.bitir("Kurbanın asıl amacı hangisi?", ["Allah'ın rızasını kazanmak", "Çok et biriktirmek"], 0, "Kurban kimin için kesiliyordu?",
              ara={"sonra": 3, "soru": "Ayete göre Allah'a ulaşan hangisi? Dokun.", "hedef": "kalp", "dokun": ["et", "kalp"], "gizle": ["a1", "a2", "cv", "cz"]})

# ================= 8. Gelenekleri tanı =================
B8 = Sahne("Hac ve kurban gelenekleri", "Hacı uğurlama, hacı kapısı, zemzem ve hurma; bayram hazırlığı, ziyaret, et dağıtma",
           yazi("b1", 102, 28, "HAC", SARI, 18) + yazi("b2", 268, 28, "KURBAN", YESIL, 18) + g("cizgi", "<path d='M184,16 V286' stroke='#3a4570' stroke-width='3'/>", False)
           + g("h1", koy(kisi(0, 0, "#f4f7ff"), 50, 86, 1.05) + koy(kisi(0, 0, "#e08a3a"), 82, 86, .95)) + g("h2", koy(ev("#f4ecd4", "#2f9e6e"), 58, 174, .95) + f"<path d='M49,152 a9,9 0 0 1 18,0' stroke='#ffd166' stroke-width='3' fill='none'/>") + g("h3", koy(zemzem(), 66, 256, 1.2))
           + kutu("t1", 98, 48, 80, 42, ["hacı", "uğurlama"], SARI, 13) + kutu("t2", 98, 130, 80, 42, ["hacı", "kapısı"], SARI, 13) + kutu("t3", 98, 214, 80, 46, ["zemzem", "ve hurma"], SARI, 13)
           + g("k1", koy(kisi(0, 0, "#c86bd6"), 214, 86, 1) + koy(f"<path d='M-14,-22 L-6,-28 H6 L14,-22 L9,-15 V0 H-9 V-15 Z' fill='#e0565b' stroke='{KOYU}'/>", 242, 82, 1.1)) + g("k2", koy(kisi(0, 0, "#4f7cff"), 212, 172, 1) + koy(kisi(0, 0, "#2f9e6e"), 240, 172, 1)) + g("k3", koy(paket(), 226, 256, 1.2))
           + kutu("t4", 264, 48, 80, 42, ["bayram", "hazırlığı"], YESIL, 13) + kutu("t5", 264, 130, 80, 42, ["bayram", "ziyareti"], YESIL, 13) + kutu("t6", 264, 214, 80, 46, ["et", "dağıtma"], YESIL, 13)
           + g("soruOrn", koy(zemzem(), 200, 150, 2.6)))
B8.de("Hac ve kurban, bizde güzel gelenekler oluşturmuş. İki yana ayıralım: hac ve kurban.", zip=[(102, 60), (268, 60)], vurgu=["b1", "b2"])
B8.de("Hacca giden kişiyle helalleşilir. Sonra dualarla uğurlanır.", ac=["h1", "t1"], git=(138, 108), vurgu=["h1", "t1"])
B8.de("Bazı yerlerde evin kapısı süslenir. Hacdan dönen kişi burada karşılanır. Bu gelenek hacı kapısı.", ac=["h2", "t2"], git=(138, 190), vurgu=["h2", "t2"])
B8.de("Dönünce ziyaretine gidilir. O da misafirlerine zemzem ve hurma ikram eder.", ac=["h3", "t3"], git=(138, 278), vurgu=["h3", "t3"])
B8.de("Kurban Bayramı'ndan önce hazırlık yapılır. Bayramlık alınır, yemekler yapılır. Sonra büyükler ziyaret edilir.", ac=["k1", "t4", "k2", "t5"], zip=[(364, 68), (364, 150)], vurgu=["t4", "t5"])
B8.de("Kurban eti de ihtiyaç sahiplerine, komşulara dağıtılır.", ac=["k3", "t6"], git=(364, 236), vurgu=["k3", "t6"])
B8.de("Akılda kalsın: Hacda uğurlama ve ziyaret. Kurbanda hazırlık ve et dağıtma.", zip=[(138, 108), (364, 68), (364, 236)], vurgu=["t1", "t4", "t6"])
B8.de("Şimdi sıra sende.", kapa=["b1", "b2", "cizgi", "h1", "h2", "h3", "k1", "k2", "k3", "t1", "t2", "t3", "t4", "t5", "t6"], ac=["soruOrn"], git=PB)
B8 = B8.bitir("Bunu kim ikram eder?", ["Hacdan dönen kişi", "Bayramlık alan çocuk"], 0, "Şişede zemzem var, yanında hurma. Nereden gelir?",
              ara={"sonra": 5, "soru": "Hangisi hac geleneği? Dokun.", "hedef": "h2", "dokun": ["h2", "k2", "k3"], "gizle": ["t2", "t5", "t6"]})

# ================= 9. Dört hazır cümle =================
DC = [("paylaşma", "Paylaşma ve yardımlaşma artar.", MAVI), ("komşu", "Akraba, komşu bağı güçlenir.", YESIL), ("ikram", "Misafire ikram geleneği sürer.", SARI), ("birlik", "Birlik ve beraberlik oluşur.", PEMBE)]
B9 = Sahne("Dört hazır cümle", "Paylaşma, akraba ve komşu, ikram, birlik",
           yazi("bas", 190, 30, "“Çıkarımlarınızı yazınız” derse", ACIK, 17)
           + g("r0", koy(paket(), 46, 84, 1.25)) + g("r1", koy(ev(), 46, 142, .72)) + g("r2", koy(zemzem(), 50, 192, 1.05)) + g("r3", koy(kisi(0, 0, "#4f7cff"), 34, 246, .85) + koy(kisi(0, 0, "#c86bd6"), 60, 246, .85))
           + "".join(kutu(f"c{i}", 86, 50 + i * 51, 258, 40, t, r, 15.5) for i, (_, t, r) in enumerate(DC))
           + kutu("dik", 20, 256, 324, 34, "Metni tekrar yazma. Ne kazandırdığını yaz.", ACIK, 14)
           + g("soruOrn", kagit("so9", 70, ["Aylin bayramda hem dedesine", "hem de alt kattaki Ayla teyzeye gitti."], False)))
B9.de("Soru sana bir metin verir. Çıkarımlarını yaz der. Dört hazır cümlemiz var.", git=(366, 24), vurgu=["bas"])
B9.de("Et dağıtılıyorsa: Paylaşma ve yardımlaşma artar.", ac=["r0", "c0"], git=(366, 70), vurgu=["c0"])
B9.de("Birbirine gidiliyorsa: Akraba ve komşu ilişkileri güçlenir.", ac=["r1", "c1"], git=(366, 121), vurgu=["c1"])
B9.de("Zemzem, hurma, baklava veriliyorsa: Misafire ikram geleneği sürer.", ac=["r2", "c2"], git=(366, 172), vurgu=["c2"])
B9.de("Herkes birlikte seviniyorsa: Birlik ve beraberlik oluşur.", ac=["r3", "c3"], git=(366, 223), vurgu=["c3"])
B9.de("Dikkat! Metinde olanı yeniden yazmıyorum. Bize ne kazandırdığını yazıyorum.", ac=["dik"], git=(366, 272), vurgu=["dik"])
B9.de("Akılda kalsın: Paylaşma, akraba ve komşu, ikram, birlik.", zip=[(366, 70), (366, 121), (366, 172), (366, 223)], vurgu=["c0", "c1", "c2", "c3"])
B9.de("Şimdi sıra sende. Aylin'i oku.", kapa=["bas", "r0", "r1", "r2", "r3", "c0", "c1", "c2", "c3", "dik"], ac=["soruOrn"], git=PB)
B9 = B9.bitir("Hangisi iyi bir çıkarım?", ["Aylin dedesine gitti.", "Akraba ve komşu bağı güçlenir."], 1, "Metni tekrar etme. Bize ne kazandırıyor?",
              ara={"sonra": 4, "soru": "Et dağıtmak ne kazandırır? Dokun.", "hedef": "c0", "dokun": ["c0", "c1", "c2", "c3"]})

# ================= 10. Konudan soru yaz =================
B10 = Sahne("Konudan soru yaz", "Konu, soru kelimesi ve soru işareti",
            kutu("k", 20, 24, 200, 40, "bayram namazı", YESIL, 18, False) + yazi("kb", 282, 50, "konu", SOLUK, 16)
            + "".join(kutu(f"q{i}", 20 + i * 82, 92, 74, 38, t, SARI, 16) for i, t in enumerate(("nasıl", "niçin", "kim", "ne")))
            + yazi("qb", 184, 84, "soru kelimeleri", SOLUK, 14, "iz-gizli")
            + kagit("c1", 146, "Bayram namazı nasıl kılınır?", boy=17, w=322) + kagit("c2", 190, "Bayram namazı kılınır.", boy=17, w=322)
            + g("cz", "<path d='M30,209 H210' stroke='#e0565b' stroke-width='4'/>") + kutu("nd", 230, 194, 104, 30, "soru değil", PEMBE, 14)
            + kutu("oz", 20, 240, 322, 42, "Konu + soru kelimesi + ?", MAVI, 18)
            + g("soruOrn", kutu("so10", 40, 90, 320, 50, "Konu: hacı kapısı", ACIK, 19, False)))
B10.de("Bazen soru şunu ister: Merak ettiğin konuyla ilgili bir soru yaz. Yani bu kez soruyu sen soruyorsun.", git=(364, 40), vurgu=["k"])
B10.de("Önce konuyu alıyorum: bayram namazı.", git=(240, 24), vurgu=["k"])
B10.de("Sonra bir soru kelimesi seçiyorum. Nasıl, niçin, kim ya da ne.", ac=["qb", "q0", "q1", "q2", "q3"], zip=[(57, 148), (139, 148), (221, 148), (364, 112)], vurgu=["q0", "q1", "q2", "q3"])
B10.de("Cümleyi kuruyorum, sonuna soru işareti koyuyorum: Bayram namazı nasıl kılınır?", ac=["c1"], git=(364, 164), vurgu=["c1"])
B10.de("Bayram namazı kılınır deseydim bu soru olmazdı. Soru kelimesi yok.", ac=["c2", "cz", "nd"], git=(364, 210), vurgu=["nd"])
B10.de("Akılda kalsın: Konu, soru kelimesi, soru işareti.", ac=["oz"], git=(364, 260), vurgu=["oz"])
B10.de("Şimdi sıra sende. Konu hacı kapısı.", kapa=["k", "kb", "qb", "q0", "q1", "q2", "q3", "c1", "c2", "cz", "nd", "oz"], ac=["soruOrn"], git=PB)
B10 = B10.bitir("Hangisi bir soru cümlesi?", ["Hacı kapısı süslenir.", "Hacı kapısı niçin süslenir?"], 1, "Soru kelimesini ve soru işaretini ara.",
                ara={"sonra": 3, "soru": "Soru kelimesi hangisi? Dokun.", "hedef": "q0", "dokun": ["k", "q0"], "gizle": ["qb"], "yanlis": "Nasıl, niçin, kim, ne birer soru kelimesidir."})

IZLE = {"baslik": "Din Kültürü 2. Yazılı: Hatırla", "yazili": True, "bolumler": [B1, B2, B3, B4, B5, B6, B7, B8, B9, B10]}
