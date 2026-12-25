# Sosyal 2. dönem u4k7 — Türkiye'de Demokrasinin Gelişimi · İzle verisi (kitap s. 26, 48–53)
# Kaynak: s. 26 (23 Nisan: 1921 millî bayram, 1927 Çocuk Bayramı), s. 48 (23 Nisan 1920, milletin iradesini temsil eden ilk kurum), s. 49 (29 Ekim 1923; 1921 ve 1924 Anayasaları),
#   s. 50 (siyasi parti; ilk muhalefet partisi), s. 51 (1930 Serbest Cumhuriyet Fırkası; Medeni Kanun; 1930 belediye, 1933 muhtarlık, 1934 milletvekili), s. 53 (1946).
# Kitabın çelişkisi: s. 50'de 1924 Anayasası kadına milletvekili seçme hakkı veriyor görünür, s. 51'de bu hak 1934'tür → 1934 esas alındı, ikisi yan yana getirilmedi.
# Kitap dışı basitleştirme: vekillerin yolu temsilî (tek örnek şehirden); harita sadeleştirilmiş, sınır çizilmez; yapılar temsilî; bayrak, arma, parti adı/amblemi ve gerçek kişi çizilmez.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yonetim.py")).items() if not k.startswith("__")})
P = _H["gorunum"](25.5, 45.2, 44.2, 33.6, 0, 400, 24, 300)
def nokta(id_, lon, lat, ad, dy=17):
    x, y = P(lon, lat); return g(id_, f"<circle cx='{x:.0f}' cy='{y:.0f}' r='7' fill='#fff' stroke='{KOYU}' stroke-width='2.5'/><text x='{x:.0f}' y='{y + dy + 5:.0f}' text-anchor='middle' fill='#fff' font-size='14' font-weight='700' stroke='{KOYU}' stroke-width='3' paint-order='stroke'>{ad}</text>", gizli=False, alan=(round(x) - 32, round(y) - 14, 64, 42))
def cocuklar(): return "".join(kisi(x, y, c, 1.1) + f"<path d='M{x + 12},{y - 14} L{x + 20},{y - 58}' stroke='#fff' stroke-width='1.5'/><ellipse cx='{x + 21}' cy='{y - 70}' rx='11' ry='13' fill='{b}' stroke='{KOYU}'/>" for x, y, c, b in ((46, 262, "#4f7cff", "#ffd166"), (100, 276, "#c86bd6", "#8fe0b0"), (154, 262, "#2f9e6e", "#ff9f9f"), (208, 276, "#e08a3a", "#9fd8ff"), (262, 262, "#c0563a", "#ffd166"), (316, 276, "#5aa9ff", "#d5b3ff")))
(ax, ay), (ex, ey) = P(32.85, 39.93), P(41.27, 39.9)
MEC = (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Meclisin açılması'>" + _H["harita"](P, "klm").replace(" rx='22'", "") + _H["denizler"](P) + "</g>"
    + nokta("s-ist", 28.97, 41, "İstanbul") + nokta("s-ank", 32.85, 39.93, "Ankara") + nokta("s-erz", 41.27, 39.9, "Erzurum")
    + f"<path id='y-erz' d='M{ex:.0f},{ey:.0f} Q{(ex + ax) / 2:.0f},{ay + 40:.0f} {ax + 22:.0f},{ay + 6:.0f}' fill='none' stroke='none'/>"
    + nesne("v-erz", round(ex), round(ey), kisi(-18, 4, "#c0563a", .8) + kisi(0, 4, "#e08a3a", .8) + kisi(18, 4, "#8a5a44", .8))
    + g("meclis", koy(meclis(), round(ax) + 24, round(ay) - 12, .9)) + g("takvim", koy(yaprak("23", "Nisan", "1920"), 272, 112, 1.15))
    + "<g id='bayram' class='iz-gizli'><rect width='400' height='300' fill='#5b9bd0'/><path d='M0,216 Q120,190 240,210 T400,200 V300 H0 Z' fill='#5fae6e'/><path d='M0,52 Q100,92 200,60 T400,56' stroke='#fff' stroke-width='2' fill='none'/>"
    + "".join(f"<path d='M{x - 9},{y} H{x + 9} L{x},{y + 18} Z' fill='{c}'/>" for x, y, c in ((40, 65, "#ffd166"), (90, 74, "#ff9f9f"), (140, 71, "#8fe0b0"), (195, 61, "#9fd8ff"), (250, 58, "#ffd166"), (305, 63, "#d5b3ff"), (360, 61, "#ff9f9f"))) + cocuklar() + "</g>"
    + bant("MİLLETİN İRADESİ") + "</svg>")

def kitapcik(id_, x, yil, renk, k): return g(id_, koy(f"<path d='M-34,-84 H28 Q34,-84 34,-78 V0 H-28 Q-34,0 -34,-6 Z' fill='{renk}' stroke='{KOYU}' stroke-width='1.5'/><path d='M-34,-6 Q-34,-11 -28,-11 H34 V0 H-28 Q-34,0 -34,-6 Z' fill='#fff' stroke='{KOYU}'/>" + T(0, -56, "Anayasa", 13.5) + T(0, -32, yil, 20, SARI), x, 238, k), gizli=False)
CUM = sahne("Cumhuriyet'in ilanı ve anayasalar", g("meclis", koy(meclis(), 200, 206, 1.55), gizli=False, alan=(108, 108, 184, 100)) + g("takvim", koy(yaprak("29", "Ekim", "1923"), 52, 156, 1.25), gizli=False, alan=(12, 76, 80, 84))
    + "<g id='halk'>" + halk(120, 278, 7, 1.05, 27) + "</g>" + g("sandik", koy(sandik(), 316, 276, 1.15), alan=(272, 208, 88, 74))
    + g("esit", f"<rect x='112' y='38' width='176' height='56' rx='12' fill='{KOYU}' fill-opacity='.92' stroke='{SARI}'/>" + koy(terazi(k=.85), 142, 66) + T(222, 62, "kanun önünde", 13) + T(222, 80, "herkes eşit", 13, SARI))
    + "<g id='anayasa' class='iz-gizli'><rect width='400' height='300' fill='#34466f'/><rect y='238' width='400' height='62' fill='#6b4a2b'/><rect y='234' width='400' height='8' fill='#8a5a2e'/></g>"
    + g("kitaplar", kitapcik("k-1921", 104, "1921", "#a3543c", 1.2) + g("k24", kitapcik("k-1924", 290, "1924", "#2e6f8f", 1.55)))
    + kutu("soz", 26, 46, 224, ["Egemenlik kayıtsız şartsız", "milletindir."], renk="#fff", boy=14)
    + g("ok24", ok(158, 186, 226, 186))
    + bant("CUMHURİYET VE ANAYASALAR"), yer=206, gok="#5b86c0")

def basamak(id_, x, ust, renk, ad, yapi, k): return g(id_, f"<rect x='{x}' y='{ust}' width='112' height='{282 - ust}' fill='{renk}' stroke='{KOYU}' stroke-width='1.5'/>" + T(x + 56, 273, ad, 13.5, KOYU) + koy(yapi, x + 64, ust, k), gizli=False, alan=(x, ust - 58, 112, 282 - ust + 58))
KAD = sahne("Kadınların siyasi hakları", basamak("s-bel", 30, 240, "#ffd9a0", "belediye", konak("#fff3dc", "#c86b3a"), .78) + basamak("s-muh", 142, 204, "#b7e4c7", "muhtarlık", ev(), 1.05) + basamak("s-mec", 254, 168, "#a9cdf5", "milletvekili", meclis(), .74)
    + "".join(lbl("l-" + y, x, u, [y], 17, SARI) for y, x, u in (("1930", 94, 178), ("1933", 206, 142), ("1934", 318, 112)))
    + "<path id='y-1' d='M14,286 L44,240' fill='none' stroke='none'/><path id='y-2' d='M44,240 Q100,170 160,204' fill='none' stroke='none'/><path id='y-3' d='M160,204 Q214,130 270,168' fill='none' stroke='none'/>"
    + nesne("kadin", 14, 286, kadin())
    + g("medeni", f"<rect x='14' y='38' width='196' height='94' rx='12' fill='{KOYU}' fill-opacity='.92' stroke='{SARI}'/>" + T(112, 58, "1926 · Türk Medeni Kanunu", 13, SARI) + koy(kadin(), 62, 122, 1.25) + koy("<path d='M-13,-6 H13 M-13,6 H13' stroke='#fff' stroke-width='6' stroke-linecap='round'/>", 112, 98) + kisi(162, 122, "#4f7cff", 1.25))
    + bant("KADINLARIN SİYASİ HAKLARI"), yer=250, gok="#3d6ca3")

def fikir(x, y, renk, k=1, ters=False): return koy(balon(renk, f"<path d='M-14,-25 H14 M-14,-18 H6' stroke='{KOYU}' stroke-width='2.5' stroke-linecap='round'/>", ters), x, y, k)
def dur(id_, x, no, ic): return g(id_, f"<rect x='{x - 54}' y='226' width='108' height='30' rx='6' fill='#d8c99c' stroke='{KOYU}' stroke-width='1.5'/><circle cx='{x}' cy='241' r='12' fill='{SARI}' stroke='{KOYU}'/>" + T(x, 246, str(no), 15, KOYU) + ic, gizli=False, tik=True, alan=(x - 56, 120, 112, 138))
_iki = lambda x: kisi(x - 24, 226, "#4f7cff", 1.05) + kisi(x + 24, 226, "#e08a3a", 1.05) + fikir(x - 24, 184, "#9fc4ff", .82) + fikir(x + 24, 184, "#ffc08a", .82, True)
PAR = sahne("Çok partili hayata geçiş", "<path d='M0,274 H400' stroke='#ffd166' stroke-width='4' stroke-dasharray='10 7'/>" + dur("d-ilk", 72, 1, _iki(72)) + dur("d-1930", 200, 2, _iki(200)) + dur("d-1946", 328, 3, _iki(328))
    + "".join(lbl("l-" + i, x, 78, s, 14, SARI) for i, x, s in (("ilk", 72, ["ilk", "muhalefet partisi"]), ("1930", 200, ["1930", "deneme"]), ("1946", 328, ["1946", "genel seçim"])))
    + "".join(g(i, f"<rect x='{x - 40}' y='122' width='80' height='24' rx='8' fill='#5c677d' stroke='#fff'/>" + T(x, 139, s, 13)) for i, x, s in (("k-ilk", 72, "son verildi"), ("k-1930", 200, "kapandı")))
    + g("sandik", koy(sandik(), 328, 152, .82))
    + "<g id='parti'><rect width='400' height='300' fill='#34588f'/><rect y='236' width='400' height='64' fill='#3f7a55'/>"
    + "".join(f"<g id='{i}'>" + halk(x, 268, 3, 1.1, 27) + fikir(x, 214, c, 1.5, t) + "</g>" for i, x, c, t in (("p1", 72, "#9fc4ff", False), ("p2", 200, "#8fe0b0", True), ("p3", 328, "#ffc08a", False))) + "</g>"
    + g("denetim", koy(konak(), 200, 146, 1.2) + koy(buyutec(), 226, 100, 1.5))
    + bant("ÇOK PARTİLİ HAYATA GEÇİŞ"), yer=256, gok="#3d5a94")

IZLE = {
    "baslik": "Demokrasimiz nasıl gelişti?",
    "hap": [{"i": 1, "c": "Cumhuriyet {29 Ekim 1923'te|23 Nisan 1920'de} ilan edildi."},
            {"i": 4, "c": "İlk {çok partili|tek partili} genel seçim 1946'da yapıldı."}],
    "bolumler": [
        {"baslik": "Milletin iradesi", "sahne": MEC, "adimlar": [
            {"s": "Millî Mücadele yıllarındayız. Egemenliğin millete ait olacağı fikri öne çıktı.", "ac": ["v-erz"], "isaret": None},
            {"s": "Milletvekilleri, bin bir güçlükle Ankara'ya geldi.", "yol": {"n": "v-erz", "p": ["y-erz"]}, "vurgu": ["s-ank"], "isaret": "s-ank"},
            {"s": "23 Nisan 1920'de Türkiye Büyük Millet Meclisi açıldı.", "kapa": ["v-erz"], "ac": ["meclis", "takvim"], "vurgu": ["meclis"], "isaret": "meclis"},
            {"s": "Meclis, milletin iradesini temsil eden ilk kurum oldu. Millî Mücadele'yi de yönetti.", "vurgu": ["meclis"], "isaret": "meclis"},
            {"s": "23 Nisan millî bayram oldu. 1927'de ilk kez Çocuk Bayramı olarak kutlandı.", "kapa": ["meclis", "takvim"], "ac": ["bayram"], "isaret": "bayram"},
            {"s": "Akılda kalsın: 23 Nisan, dünyadaki ilk ve tek çocuk bayramıdır.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Meclis hangi şehirde açıldı? Dokun.", "hedef": "s-ank", "dokun": ["s-ist", "s-ank", "s-erz"], "gizle": ["meclis"]},
         "sor": {"soru": "23 Nisan 1920'de ne oldu?", "secenekler": ["Cumhuriyet ilan edildi", "Meclis açıldı"], "dogru": 1, "ipucu": "1920 yılından söz eden cümleyi hatırla."}},
        {"baslik": "Cumhuriyet ve anayasalar", "sahne": CUM, "adimlar": [
            {"s": "29 Ekim 1923'te, Mustafa Kemal Atatürk'ün büyük çabalarıyla Cumhuriyet ilan edildi.", "vurgu": ["takvim"], "isaret": "takvim"},
            {"s": "Halk; temsilcilerini seçme ve yönetimde söz sahibi olma hakkını kazandı.", "ac": ["sandik"], "vurgu": ["sandik"], "isaret": "sandik"},
            {"s": "Cumhuriyet, vatandaşların kanun önünde eşit olduğunu vurguladı. Ayrıcalıkları kaldırdı.", "ac": ["esit"], "vurgu": ["esit"], "isaret": "esit"},
            {"s": "Cumhuriyet'ten önce, 1921'de bir anayasa yapılmıştı. Orada şöyle yazıyordu: Egemenlik kayıtsız şartsız milletindir.", "kapa": ["meclis", "takvim", "halk", "sandik", "esit"], "ac": ["anayasa", "kitaplar", "soz"], "vurgu": ["k-1921"], "isaret": "k-1921"},
            {"s": "Ama ülke değişti ve bu anayasa ihtiyaçlara yetmedi. 1924'te yeni bir anayasa kabul edildi.", "kapa": ["soz"], "ac": ["ok24", "k24"], "vurgu": ["k-1924"], "isaret": "k-1924"},
            {"s": "1924 Anayasası, devletin yapısını daha ayrıntılı düzenledi. Uzun süre yürürlükte kaldı.", "vurgu": ["k-1924"], "isaret": "k-1924"},
            {"s": "Akılda kalsın: Cumhuriyet'le millî egemenlik gerçek anlamda hayat buldu.", "kapa": ["ok24"], "isaret": "t-bas"}],
         "ozet": [0, 1, 4, 6],
         "ara": {"sonra": 2, "soru": "Halk, temsilcisini nerede seçer? Dokun.", "hedef": "sandik", "dokun": ["sandik", "takvim", "meclis"]},
         "sor": {"soru": "1924'te neden yeni bir anayasa hazırlandı?", "secenekler": ["Eskisi ihtiyaçlara yetmediği için", "Eskisi kaybolduğu için"], "dogru": 0, "ipucu": "Ülkenin değişmesinden söz eden cümleyi hatırla."}},
        {"baslik": "Kadınların siyasi hakları", "sahne": KAD, "adimlar": [
            {"s": "1926'da Türk Medeni Kanunu kabul edildi. Toplumsal ve ekonomik hayatta kadın ile erkek arasında eşitlik sağlandı.", "ac": ["medeni"], "vurgu": ["medeni"], "isaret": "medeni"},
            {"s": "Eşitliğin tam yerleşmesi için siyasi haklar da gerekliydi. Bu haklar üç adımda geldi.", "ac": ["kadin"], "vurgu": ["kadin"], "isaret": "kadin"},
            {"s": "1930'da kadınlar, belediye seçimlerine katılma hakkı kazandı.", "kapa": ["medeni"], "ac": ["l-1930"], "yol": {"n": "kadin", "p": ["y-1"]}, "vurgu": ["s-bel"], "isaret": "s-bel"},
            {"s": "1933'te sıra muhtarlık seçimlerine geldi.", "ac": ["l-1933"], "yol": {"n": "kadin", "p": ["y-2"]}, "vurgu": ["s-muh"], "isaret": "s-muh"},
            {"s": "1934'te ise milletvekili seçimlerine katılma hakkı tanındı.", "ac": ["l-1934"], "yol": {"n": "kadin", "p": ["y-3"]}, "vurgu": ["s-mec"], "isaret": "s-mec"},
            {"s": "Böylece Türk kadını, birçok ülkeden daha önce siyasi haklara kavuştu.", "vurgu": ["kadin"], "isaret": "kadin"},
            {"s": "Akılda kalsın: Önce belediye, sonra muhtarlık, en son milletvekili seçimi.", "isaret": "t-bas"}],
         "ozet": [2, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Kadınlar önce hangi seçime katılabildi? Dokun.", "hedef": "s-bel", "dokun": ["s-bel", "s-muh", "s-mec"], "gizle": ["kadin"]},
         "sor": {"soru": "Kadınlara siyasi haklar neden tanındı?", "secenekler": ["Seçimler daha kısa sürsün diye", "Eşitlik tam olarak yerleşsin diye"], "dogru": 1, "ipucu": "Siyasi hakların neden gerekli olduğundan söz eden cümleyi hatırla."}},
        {"baslik": "Çok partili hayata geçiş", "sahne": PAR, "adimlar": [
            {"s": "Siyasi partileri, ortak düşünceleri olan insanlar kurar.", "vurgu": ["p1", "p2", "p3"], "isaret": "p2"},
            {"s": "Partiler farklı fikirleri temsil eder. Yönetimin denetlenmesini sağlar.", "ac": ["denetim"], "vurgu": ["denetim"], "isaret": "denetim"},
            {"s": "Cumhuriyet'in ilk yıllarında çok partili hayat denendi. İlk muhalefet partisi, Terakkiperver Cumhuriyet Fırkasıydı.", "kapa": ["parti", "denetim"], "ac": ["l-ilk"], "vurgu": ["d-ilk"], "isaret": "d-ilk"},
            {"s": "1930'da Atatürk'ün desteğiyle Serbest Cumhuriyet Fırkası kuruldu. İlk partinin faaliyetlerine daha önce son verilmişti. Bu parti de kapanmak zorunda kaldı.", "ac": ["l-1930", "k-ilk", "k-1930"], "vurgu": ["d-1930"], "isaret": "d-1930"},
            {"s": "Sonra ülke uzun süre tek partiyle yönetildi. İkinci Dünya Savaşı'ndan sonra yeni partiler kuruldu.", "ac": ["l-1946"], "vurgu": ["d-1946"], "isaret": "d-1946"},
            {"s": "21 Temmuz 1946'da ilk çok partili genel seçim yapıldı. Farklı görüşler, seçimle temsil edilebildi.", "ac": ["sandik"], "vurgu": ["sandik"], "isaret": "d-1946"},
            {"s": "Akılda kalsın: Partiler, farklı fikirlerin sesi olur.", "kapa": ["sandik", "k-ilk", "k-1930"], "isaret": "t-bas"}],
         "ozet": [1, 3, 5, 6],
         "ara": {"sonra": 3, "soru": "Terakkiperver Cumhuriyet Fırkası hangi durakta? Dokun.", "hedef": "d-ilk", "dokun": ["d-ilk", "d-1930", "d-1946"]},
         "sor": {"soru": "İlk çok partili genel seçim hangi durakta? Dokun.", "hedef": "d-1946", "ad": "1946 seçimleri", "ipucu": "Genel seçimden söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "TBMM'nin Açılması": {"bolum": 0, "kadar": 3, "vurgu": ["meclis"], "klip": [1, 5]},
        "Cumhuriyet'in İlanı": {"bolum": 1, "kadar": 2, "vurgu": ["takvim"], "klip": [0, 3]},
        "1921 ve 1924 Anayasaları": {"bolum": 1, "kadar": 5, "vurgu": ["k-1924"], "klip": [3, 6]},
        "Kadınların Siyasi Hakları": {"bolum": 2, "kadar": 5, "vurgu": ["s-mec"], "klip": [1, 6]},
        "Siyasi Parti": {"bolum": 3, "kadar": 2, "vurgu": ["denetim"], "klip": [0, 2]},
        "Çok Partili Hayat Denemeleri": {"bolum": 3, "kadar": 4, "vurgu": ["d-ilk", "d-1930"], "klip": [2, 4]},
        "1946 Seçimleri": {"bolum": 3, "kadar": 6, "vurgu": ["d-1946"], "klip": [4, 6]},
    },
}
