# Fen u5k6 — Periyodik Tablo · İzle verisi (2. kitap s. 66–74)
# Kaynak: tanım s. 66; proton sayısına göre dizilme, 2-8-8 s. 67; nötr/kararlı atom, dublet, oktet s. 69; iyon, lityum +1, klor −1 s. 70;
# yalnız elektron sayısı değişir, grup ve periyot s. 71; katman → periyot, son katman → grup, helyum istisnası, 118 element, 7 periyot, 18 grup (8 A, 10 B) s. 74.
# Görsel basitleştirme (kitap dışı, anlatımda iddia edilmez): elektronlar halka üstünde duran noktalar; atomların boyu ölçekli değil.
# "Grup numarası = son katmandaki elektron sayısı" kitaptaki gibi, ilk 18 element ve A grupları üzerinde gösterilir.
import os, runpy

Y = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_b3.py"))
svg, T, g, yazi, afin, top, elektron, cevre, halka, kart, P, SARI, SOLUK = (Y[k] for k in "svg T g yazi afin top elektron cevre halka kart P SARI SOLUK".split())

# ---------- 1. bölüm: raf → tablo ----------
X0, Y0, GX, GY = 29, 84, 19, 22
ILK = {"H": (0, 0), "He": (17, 0), "Li": (0, 1), "Be": (1, 1), "B": (12, 1), "C": (13, 1), "N": (14, 1), "O": (15, 1), "F": (16, 1), "Ne": (17, 1),
       "Na": (0, 2), "Mg": (1, 2), "Al": (12, 2), "Si": (13, 2), "P": (14, 2), "S": (15, 2), "Cl": (16, 2), "Ar": (17, 2)}
_YER = {v: k for k, v in ILK.items()}
_dolu = lambda c, r: r >= 3 or c in (0, 17) or (r and (c == 1 or c >= 12))


def _hucre(c, r):
    x, y, s = X0 + c * GX, Y0 + r * GY, _YER.get((c, r))
    renk = "#2f8f86" if 2 <= c <= 11 else "#3f5bb0"
    ic = f"<rect x='{x + 1}' y='{y + 1}' width='{GX - 2}' height='{GY - 2}' rx='3' fill='{renk}'/>" + (T(x + GX / 2, y + 15, s, 10.5) if s else "")
    return f"<g id='c-{s}'>{ic}</g>" if s else ic


TABLO1 = "".join(_hucre(c, r) for r in range(7) for c in range(18) if _dolu(c, r))
_kitap = ["#e5484d", "#3fbf6f", "#5aa9ff", "#ffd166", "#9b6dff"]
RAF = "".join("".join(f"<rect x='{64 + i * 18}' y='{66 + 66 * r + (i * 7 + r * 5) % 11}' width='14' height='{52 - (i * 7 + r * 5) % 11}' rx='2' fill='{_kitap[(i // 3 + r) % 5]}'/>" for i in range(15))
              + f"<rect x='54' y='{118 + 66 * r}' width='292' height='7' rx='2' fill='#b98a56'/>" for r in range(3))
_kutu = lambda i, s, ad, n: kart(58 + i * 98, 34, 88, 40, "#fbf6e6", SARI, 8) + T(80 + i * 98, 60, s, 18, "#1b2340") + T(96 + i * 98, 59, f"{n} proton", 10.5, "#1b2340", True, "start")
S1 = svg("Periyodik tablo",
    g("raf", RAF + T(200, 40, "Kitaplık", 18, SOLUK))
    + g("tablo", TABLO1)
    + g("b-per", f"<rect x='{X0 - 1}' y='{Y0 + 3 * GY - 1}' width='{18 * GX + 2}' height='{GY + 2}' rx='5' fill='#ffd166' fill-opacity='.32' stroke='#ffd166' stroke-width='2.5'/>", tik=True)
    + g("b-grup", f"<rect x='{X0 + 12 * GX - 1}' y='{Y0 + GY - 1}' width='{GX + 2}' height='{6 * GY + 2}' rx='5' fill='#ffd166' fill-opacity='.32' stroke='#ffd166' stroke-width='2.5'/>", tik=True)
    + g("b-kutu", f"<rect x='{X0 + 6 * GX - 1}' y='{Y0 + 5 * GY - 1}' width='{GX + 2}' height='{GY + 2}' rx='5' fill='#ffd166' fill-opacity='.32' stroke='#ffd166' stroke-width='2.5'/>", tik=True)
    + g("gez", f"<rect x='-10.5' y='-12' width='21' height='24' rx='5' fill='none' stroke='#fff' stroke-width='3'/>", ek=f" transform='translate({X0 + 9.5} {Y0 + 11})'")
    + f"<path id='y-gez1' d='M{X0 + 9.5},{Y0 + 11} H{X0 + 17.5 * GX}' fill='none' stroke='none'/><path id='y-gez2' d='M{X0 + 9.5},{Y0 + GY + 11} H{X0 + 17.5 * GX}' fill='none' stroke='none'/><path id='y-gez3' d='M{X0 + 9.5},{Y0 + 2 * GY + 11} H{X0 + 17.5 * GX}' fill='none' stroke='none'/>"
    + g("t-sade", T(200, 290, "sadeleştirilmiş çizim", 11, SOLUK, False))
    + yazi("t-bas", 200, 30, "PERİYODİK TABLO", 18, SARI)
    + yazi("l-sira", 200, 62, "proton sayısı artar →", 14, "#fff")
    + g("n-ilk", _kutu(0, "H", "", 1) + _kutu(1, "He", "", 2) + _kutu(2, "Li", "", 3))
    + yazi("l-per", 110, 62, "Periyot: 7 yatay satır", 13.5, SARI)
    + yazi("l-grup", 292, 62, "Grup: 18 dikey sütun", 13.5, SARI)
    + g("l-ab", f"<rect x='92' y='254' width='13' height='13' rx='3' fill='#3f5bb0'/>" + T(110, 265, "8 A grubu", 13, "#fff", True, "start") + f"<rect x='206' y='254' width='13' height='13' rx='3' fill='#2f8f86'/>" + T(224, 265, "10 B grubu", 13, "#fff", True, "start")))

# ---------- 2. bölüm: katmanlar ----------
AX, AY = 128, 156
_e = lambda pts: "".join(elektron(x, y) for x, y in pts)
S2 = svg("Elektronların katmanlara dizilmesi",
    halka("k3", AX, AY, 112, w=3) + halka("k2", AX, AY, 78, w=3) + halka("k1", AX, AY, 44, w=3)
    + g("cek", top(AX, AY, 20, P, "+", 24), False)
    + g("e1", _e(cevre(AX, AY, 44, 2, .5))) + g("e2", _e(cevre(AX, AY, 78, 8, .2))) + g("e3", _e(cevre(AX, AY, 112, 8, .5)))
    + g("son1", elektron(*cevre(AX, AY, 112, 8, .5)[7], 8))
    + yazi("l-1", 256, 78, "1. katman: en fazla 2", 13.5, "#fff", "start") + yazi("l-2", 256, 106, "2. katman: en fazla 8", 13.5, "#fff", "start") + yazi("l-3", 256, 134, "3. katman: en fazla 8", 13.5, "#fff", "start")
    + g("t-na", T(318, 176, "Sodyum", 20, "#c7b0ff") + T(318, 196, "11 elektron", 14))
    + yazi("d-1", 284, 236, "2", 26, SARI) + yazi("d-2", 318, 236, "· 8", 26, SARI) + yazi("d-3", 354, 236, "· 1", 26, SARI))

# ---------- 3. bölüm: lityum ve klor ----------
LX, LY, CX, CY = 100, 150, 290, 150
_li2, _cl3 = cevre(LX, LY, 34, 2, .8), cevre(CX, CY, 84, 8, -.4)
S3 = svg("Lityum elektron verir, klor elektron alır",
    halka("li-dis", LX, LY, 62, False, 2.5) + halka("li-k1", LX, LY, 34, False, 2.5)
    + g("li-cek", top(LX, LY, 17, P, "3+", 15), False)
    + g("li-ic", _e(_li2), False)
    + g("li-son", afin(elektron(LX + 62, LY, 7.5), 34, -112), False)
    + yazi("t-li", 100, 32, "Lityum", 18, "#fff", gizli=False)
    + yazi("l-notr", 100, 246, ["3 proton, 3 elektron", "nötr atom"], 13.5, SARI)
    + yazi("l-li", 100, 246, ["3 proton, 2 elektron", "+1 yüklü iyon"], 13.5, "#ff9f7d")
    + g("klor", f"<circle cx='{CX}' cy='{CY}' r='30' fill='none' stroke='#8fa0d8' stroke-width='2'/><circle cx='{CX}' cy='{CY}' r='56' fill='none' stroke='#8fa0d8' stroke-width='2'/><circle cx='{CX}' cy='{CY}' r='84' fill='none' stroke='#8fa0d8' stroke-width='2.5'/>"
        + top(CX, CY, 17, P, "17+", 13) + "".join(elektron(x, y, 5) for x, y in cevre(CX, CY, 30, 2, .6) + cevre(CX, CY, 56, 8, .2)) + T(CX, 32, "Klor", 18)
        + g("cl-7", _e(_cl3[:7]), False))
    + g("cl-gel", afin(elektron(*_cl3[7], 7.5), 0, 0, 70, -70))
    + yazi("l-cl7", CX, 262, "son katmanında 7 elektron", 13.5, SARI)
    + yazi("l-cl", CX, 262, ["17 proton, 18 elektron", "−1 yüklü iyon"], 13.5, "#8cc4ff")
    + yazi("l-dub", 100, 284, "dublet: 2", 14, "#7be0a8") + yazi("l-okt", CX, 55, "oktet: 8", 14, "#7be0a8"))

# ---------- 4. bölüm: periyot ve grup numarası ----------
TX, TY, HX, HY = 196, 104, 23, 36
_G8 = ["H", None, None, None, None, None, None, "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"]
_t4 = "".join(g("h-" + s, f"<rect x='{TX + i % 8 * HX + 1}' y='{TY + i // 8 * HY + 1}' width='{HX - 2}' height='{HY - 2}' rx='4' fill='#3f5bb0'/>" + T(TX + i % 8 * HX + HX / 2, TY + i // 8 * HY + 23, s, 13), False, s in ("Li", "Be", "Mg", "Al", "Cl", "Ne", "Na")) for i, s in enumerate(_G8) if s)


def _atom(id_, kat, ad, ps):
    ic = "".join(f"<circle cx='94' cy='150' r='{28 + 26 * i}' fill='none' stroke='#8fa0d8' stroke-width='2.5'/>" + _e(cevre(94, 150, 28 + 26 * i, n, .4 + .5 * i)) for i, n in enumerate(kat))
    return g(id_, ic + top(94, 150, 15, P, ps, 12) + T(94, 40, ad, 18))


S4 = svg("Katman sayısı periyodu, son katman grubu verir",
    _atom("a-li", [2, 1], "Lityum", "3+") + _atom("a-na", [2, 8, 1], "Sodyum", "11+") + _atom("a-he", [2], "Helyum", "2+")
    + g("t-tab", "".join(T(TX + i * HX + HX / 2, TY - 8, f"{i + 1}A", 11.5, SOLUK) for i in range(8)) + "".join(T(TX - 9, TY + i * HY + 23, i + 1, 13, SOLUK) for i in range(3)), False)
    + _t4
    + g("b-p2", f"<rect x='{TX - 1}' y='{TY + HY - 1}' width='{8 * HX + 2}' height='{HY + 2}' rx='6' fill='#ffd166' fill-opacity='.22' stroke='#ffd166' stroke-width='2.5'/>")
    + g("b-p3", f"<rect x='{TX - 1}' y='{TY + 2 * HY - 1}' width='{8 * HX + 2}' height='{HY + 2}' rx='6' fill='#ffd166' fill-opacity='.22' stroke='#ffd166' stroke-width='2.5'/>")
    + g("b-g1", f"<rect x='{TX - 1}' y='{TY - 1}' width='{HX + 2}' height='{3 * HY + 2}' rx='6' fill='#ff9f7d' fill-opacity='.22' stroke='#ff9f7d' stroke-width='2.5'/>")
    + yazi("l-kat2", 94, 244, "2 katman → 2. periyot", 14, SARI) + yazi("l-son1", 94, 266, "son katmanda 1 → 1A", 14, "#ff9f7d")
    + yazi("l-kat3", 94, 262, "3 katman → 3. periyot", 14, SARI) + yazi("l-son1b", 94, 282, "son katmanda 1 → 1A", 14, "#ff9f7d")
    + yazi("l-he", 94, 214, ["2 elektron", "katman tam dolu"], 14, SARI)
    + yazi("l-ist", 300, 76, "istisna", 14, SARI))

IZLE = {
    "baslik": "Elementlerin düzenli tablosu",
    "hap": [{"i": 0, "c": "Periyodik tabloda elementler artan {proton|nötron} sayısına göre dizilir."},
            {"i": 3, "c": "Elektron veren atom, {artı|eksi} yüklü iyon olur."}],
    "bolumler": [
        {"baslik": "Elementlerin rafları", "sahne": S1, "bas": {"ac": ["raf"]},
         "adimlar": [
             {"s": "Kütüphanede kitaplar benzer özelliklerine göre raflara dizilir. Böylece aradığını kolayca bulursun.", "vurgu": ["raf"], "isaret": None},
             {"s": "Elementler de böyle düzenlenir. Bilinen bütün elementlerin sınıflandırıldığı tabloya periyodik tablo denir. Tabloda 118 element vardır.", "kapa": ["raf"], "ac": ["tablo", "t-bas", "t-sade"], "vurgu": ["t-bas"], "isaret": "t-bas"},
             {"s": "Elementler, artan proton sayısına göre sırayla dizilir. Proton sayısı, elementin atom numarasıdır.", "ac": ["gez", "l-sira"], "yol": {"n": "gez", "p": ["y-gez1", "y-gez2", "y-gez3"]}, "isaret": "l-sira"},
             {"s": "Hidrojenin 1, helyumun 2, lityumun 3 protonu vardır.", "kapa": ["gez", "l-sira", "t-bas"], "ac": ["n-ilk"], "vurgu": ["c-H", "c-He", "c-Li"], "isaret": "c-Li"},
             {"s": "Tablonun yatay satırlarına periyot denir. Tabloda 7 periyot vardır.", "kapa": ["n-ilk"], "ac": ["t-bas", "b-per", "l-per"], "vurgu": ["b-per"], "isaret": "b-per"},
             {"s": "Dikey sütunlarına grup denir. Tabloda 18 grup vardır: 8 tanesi A, 10 tanesi B grubudur.", "ac": ["b-grup", "l-grup", "l-ab"], "vurgu": ["b-grup"], "isaret": "b-grup"},
             {"s": "Akılda kalsın: Periyodik tabloda elementler artan proton sayısına göre dizilir.", "ac": ["b-kutu"], "vurgu": ["t-bas"], "isaret": "t-bas"}],
         "ozet": [1, 4, 5, 6],
         "ara": {"sonra": 3, "soru": "4 protonlu element hangi kutuda? Dokun.", "hedef": "c-Be", "dokun": ["c-Be", "c-Na", "c-C"], "yanlis": "Lityumdan hemen sonraki kutu."},
         "sor": {"soru": "Aynı gruptaki elementleri gösteren çerçeveye dokun.", "hedef": "b-grup", "ad": "Dikey sütun", "ipucu": "Satır ve sütunun adlarından söz eden cümleleri hatırla."}},
        {"baslik": "Elektronlar katmanlara dizilir", "sahne": S2,
         "adimlar": [
             {"s": "Elektronlar, çekirdeğin çevresindeki katmanlarda hareket eder. Peki hangi katmana kaç elektron sığar?", "vurgu": ["cek"], "isaret": "cek"},
             {"s": "İlk katmanda en fazla 2 elektron bulunabilir.", "ac": ["e1", "l-1"], "vurgu": ["k1", "l-1"], "isaret": "l-1"},
             {"s": "İkinci katmanda en fazla 8 elektron bulunabilir. Üçüncü katmanda da en fazla 8.", "ac": ["e2", "e3", "l-2", "l-3"], "vurgu": ["k2", "k3", "l-2", "l-3"], "isaret": "l-3"},
             {"s": "Şimdi sodyumun 11 elektronunu dizelim. Önce ilk katman dolar: 2 elektron.", "kapa": ["e2", "e3"], "ac": ["t-na", "d-1"], "vurgu": ["e1", "d-1"], "isaret": "d-1"},
             {"s": "Sonra ikinci katman dolar: 8 elektron.", "ac": ["e2", "d-2"], "vurgu": ["e2", "d-2"], "isaret": "d-2"},
             {"s": "Geriye 1 elektron kaldı. O da üçüncü katmana yerleşir.", "ac": ["son1", "d-3"], "vurgu": ["son1", "d-3"], "isaret": "d-3"},
             {"s": "Akılda kalsın: Katmanlar içten dışa doğru dolar.", "vurgu": ["cek"], "isaret": "cek"}],
         "ozet": [1, 2, 6],
         "ara": {"sonra": 2, "soru": "En az elektron sığan katman hangisi? Dokun.", "hedef": "k1", "dokun": ["k1", "k2", "k3"], "es": {"e1": "k1", "e2": "k2", "e3": "k3"}},
         "sor": {"soru": "Karbonun 6 elektronu var. İkinci katmanında kaç elektron bulunur?", "secenekler": ["6", "4"], "dogru": 1, "ipucu": "İlk katmana kaç elektron sığdığından söz eden cümleyi hatırla."}},
        {"baslik": "Atom nasıl iyon olur?", "sahne": S3,
         "adimlar": [
             {"s": "Lityumun 3 protonu, 3 elektronu var. Proton ve elektron sayısı eşit olan atoma nötr atom denir.", "ac": ["l-notr"], "vurgu": ["li-cek", "l-notr"], "isaret": "li-cek"},
             {"s": "Son katmanı, alabileceği en fazla elektronla dolu olan atom ise kararlı atomdur. Lityumun son katmanında yalnız 1 elektron var.", "kapa": ["l-notr"], "vurgu": ["li-dis"], "isaret": "li-dis"},
             {"s": "Lityum bu elektronu verir. Artık son katmanı 2 elektronla doludur, kararlı olmuştur.", "sinif": {"li-son": "+b"}, "kapa": ["li-dis"], "vurgu": ["li-ic"], "isaret": "li-ic"},
             {"s": "Bir atomun elektron almış ya da vermiş hâline iyon denir. Lityum artık artı 1 yüklü bir iyondur.", "ac": ["l-li"], "vurgu": ["l-li"], "isaret": "l-li"},
             {"s": "Klorun son katmanında 7 elektron var. Kararlı olmak için 1 elektron alır ve onu 8'e tamamlar.", "kapa": ["li-son"], "ac": ["klor", "cl-gel"], "sinif": {"cl-gel": "+b"}, "vurgu": ["cl-7"], "isaret": "cl-gel"},
             {"s": "Klor da eksi 1 yüklü iyon oldu. Bu sırada proton sayısı hiç değişmez.", "ac": ["l-cl"], "vurgu": ["l-cl"], "isaret": "l-cl"},
             {"s": "Son katmanını 2'ye tamamlayan atom dublet, 8'e tamamlayan atom oktet kuralına uyar.", "ac": ["l-dub", "l-okt"], "vurgu": ["l-dub", "l-okt"], "isaret": "l-okt"},
             {"s": "Akılda kalsın: Elektron veren atom artı, elektron alan atom eksi yüklü olur.", "vurgu": ["l-li", "l-cl"], "isaret": "l-li"}],
         "ozet": [2, 3, 5, 7],
         "ara": {"sonra": 1, "soru": "Lityumun son katmanındaki elektrona dokun.", "hedef": "li-son", "dokun": ["li-son", "li-ic", "li-cek"]},
         "sor": {"soru": "Magnezyum atomu 2 elektron verirse ne olur?", "secenekler": ["+2 yüklü iyon olur", "−2 yüklü iyon olur"], "dogru": 0, "ipucu": "Lityumun elektron verdiğinden söz eden cümleyi hatırla."}},
        {"baslik": "Tablodaki yerini bul", "sahne": S4,
         "adimlar": [
             {"s": "Bir elementin tablodaki yerini, elektron dizilimi söyler. Lityuma bakalım.", "ac": ["a-li"], "vurgu": ["a-li"], "isaret": "a-li"},
             {"s": "Lityumun 2 katmanı var. Katman sayısı periyot numarasını verir: ikinci periyot.", "ac": ["b-p2", "l-kat2"], "vurgu": ["b-p2", "l-kat2"], "isaret": "b-p2"},
             {"s": "Son katmanında 1 elektron var. Bu sayı da grup numarasını verir: 1A grubu.", "ac": ["b-g1", "l-son1"], "vurgu": ["b-g1", "l-son1"], "isaret": "b-g1"},
             {"s": "Sodyumun 3 katmanı, son katmanında 1 elektronu var. Öyleyse üçüncü periyotta, 1A grubundadır.", "kapa": ["a-li", "b-p2", "l-kat2", "l-son1"], "ac": ["a-na", "b-p3", "l-kat3", "l-son1b"], "vurgu": ["h-Na"], "isaret": "h-Na"},
             {"s": "Bir istisna var: helyum. Tek katmanında 2 elektronu var ve bu katman tam dolu.", "kapa": ["a-na", "b-p3", "b-g1", "l-kat3", "l-son1b"], "ac": ["a-he", "l-he"], "vurgu": ["a-he"], "isaret": "a-he"},
             {"s": "Bu yüzden helyum 2A grubunda değil, tablonun son grubunda yer alır.", "ac": ["l-ist"], "vurgu": ["h-He", "l-ist"], "isaret": "h-He"},
             {"s": "Akılda kalsın: Katman sayısı periyodu, son katmandaki elektron sayısı grubu verir.", "kapa": ["l-ist", "l-he", "a-he"], "isaret": "t-tab", "vurgu": ["t-tab"]}],
         "ozet": [1, 2, 6],
         "sor": {"soru": "3 katmanı olan ve son katmanında 2 elektron bulunan elemente dokun.", "hedef": "h-Mg", "ad": "Magnezyum (3. periyot, 2A)", "ipucu": "Periyodu ve grubu neyin verdiğinden söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Periyodik Tablo": {"bolum": 0, "kadar": 3, "vurgu": ["t-bas"], "klip": [1, 4]},
        "Elektron Dizilimi": {"bolum": 1, "kadar": 3, "vurgu": ["k1", "k2", "k3"], "klip": [1, 6]},
        "Kararlı Atom": {"bolum": 2, "kadar": 3, "vurgu": ["li-ic"], "klip": [1, 3]},
        "İyon": {"bolum": 2, "kadar": 6, "vurgu": ["l-li", "l-cl"], "klip": [3, 6]},
        "Periyot": {"bolum": 3, "kadar": 2, "vurgu": ["b-p2"], "klip": [0, 2]},
        "Grup": {"bolum": 3, "kadar": 3, "vurgu": ["b-g1"], "klip": [2, 6]},
    },
}

IZLE["sesHazir"] = True   # Kemal onayladı (25 Aralık 2026)
