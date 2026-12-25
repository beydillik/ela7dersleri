# Sosyal 2. dönem u4k5 — Dünyada Demokrasinin Yolculuğu · İzle verisi (kitap s. 39–40)
# Kaynak: s. 39 (Atina: MÖ 6. yy, meydanda doğrudan evet-hayır oyu; On İki Levha Kanunları: MÖ 5. yy, yazılı ve herkes için geçerli; Veda Hutbesi 632; Magna Carta 1215;
#   İngiltere Haklar Bildirisi 1689), s. 40 (1776, 1789, 1948; bilgi notu: Fransız İhtilali → isyanlar → Tanzimat ve Islahat fermanları → I. ve II. Meşrutiyet, meclis).
# Kitap dışı basitleştirme: "yaklaşık iki bin beş yüz yıl önce" (MÖ 6. yy'dan hesap); "parlamento, yani meclis"; yapılar ve belgeler temsilî. Anlatımda "Magna Karta" kitaptaki okunuştur.
# Veda Hutbesi sahnesinde yalnız sırtı dönük kalabalık ve tepe var; Hz. Muhammed çizilmez, işaret edilmez. Ferman üzerinde tuğra yok, figürler yüzsüz.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yonetim.py")).items() if not k.startswith("__")})

TOGA = ("#f4ecd4", "#e6d3b3", "#d9e2f2", "#f0dcc0", "#e3ead2", "#f4ecd4")
def oy(id_, x, y, s, renk, ters): return g(id_, koy(balon(renk, T(0, -16, s, 13, KOYU), ters), x, y, 1.45), alan=(x - 40, y - 52, 80, 54))
ATI = sahne("Atina meydanı", g("tapinak", koy(tapinak(), 296, 206, 1.5), gizli=False) + "<path d='M0,206 H400 V300 H0 Z' fill='#cbbd94'/><path d='M0,238 H400 M0,270 H400 M60,206 L30,300 M160,206 L150,300 M260,206 L276,300 M350,206 L384,300' stroke='#a99a70' stroke-width='1.5'/>"
    + "<g id='halk'>" + "".join(kisi(44 + 36 * i, 272 - (i % 2) * 14, TOGA[i], 1.25) for i in range(6)) + "</g>"
    + oy("oy-evet", 62, 204, "evet", "#8fe0b0", False) + oy("oy-hayir", 172, 204, "hayır", "#ffc08a", True) + tabela("t-y1", 92, 52, "MÖ 6. yüzyıl · Atina", 156)
    + "<g id='roma' class='iz-gizli'><rect width='400' height='300' fill='#8c7a66'/><rect y='212' width='400' height='88' fill='#5f5346'/>" + "".join(f"<path d='M0,{y} H400' stroke='#7a6957' stroke-width='1.5'/>" for y in (64, 104, 144, 184))
    + "<g id='levhalar'>" + "".join(koy(levha(), 60 + 56 * i, 98 + 66 * j, 1.12) for j in range(2) for i in range(6)) + "</g>"
    + "".join(kisi(x, 284, c, 1.25) for x, c in ((80, "#7d4fa8"), (150, "#8a5a44"), (220, "#d9e2f2"), (290, "#5c8a5a"))) + tabela("t-y2", 92, 52, "MÖ 5. yüzyıl · Roma", 156) + "</g>"
    + g("herkes", "".join(tikli(x + 18, 246, 10) for x in (80, 150, 220, 290)))
    + bant("MEYDANDA OY, DUVARDA KANUN"), yer=206, gok="#5b9bd0", cim="#cbbd94")

_dgr = lambda x, ic, s: f"<circle cx='{x}' cy='88' r='30' fill='{KOYU}' fill-opacity='.9' stroke='{SARI}' stroke-width='2'/>" + koy(ic, x, 88, 1) + lbl("t-d" + str(x), x, 136, [s], 14, gizli=False)
ING = sahne("Kralın yetkileri ve parlamento", "<path d='M0,214 Q90,176 190,206 T400,196 V300 H0 Z' fill='#4f8a5c'/>"
    + g("parl", koy(meclis("#efe3c4", "#7a5c8a"), 308, 214, 1.38), alan=(226, 126, 164, 92)) + tabela("t-ing", 70, 52, "İngiltere", 100)
    + g("kral", koy(kral(), 96, 262, 2.1), gizli=False, alan=(58, 152, 76, 116))
    + g("belge", koy(kagit("#f3dfb0"), 180, 150, 2.7) + T(180, 206, "1215", 17, SARI), gizli=False)
    + g("halk", halk(304, 276, 5, 1.05, 30), gizli=False, alan=(230, 226, 150, 58))
    + g("sinir", "<ellipse cx='96' cy='262' rx='66' ry='18' fill='none' stroke='#ffd166' stroke-width='5' stroke-dasharray='10 7'/>" + "".join(f"<path d='M{x},{y} V{y - 26}' stroke='#fff' stroke-width='5' stroke-linecap='round'/>" for x, y in ((30, 262), (52, 275), (96, 281), (140, 275), (162, 262))))
    + g("b1689", koy(kagit("#cfe6ff"), 180, 150, 2.7) + f"<rect x='156' y='190' width='48' height='22' fill='#34588f'/>" + T(180, 206, "1689", 17, SARI))
    + "<g id='veda'><rect width='400' height='300' fill='#f0c98a'/><circle cx='330' cy='74' r='22' fill='#fff1c4'/><path d='M0,190 L70,150 L128,176 L206,96 L286,172 L340,146 L400,180 V300 H0 Z' fill='#c99a62'/><path d='M0,206 Q200,180 400,206 V300 H0 Z' fill='#dcb47c'/>"
    + "".join(kisi(x + (j % 2) * 14, 226 + 24 * j, TOGA[(i + j) % 6], .85 + .13 * j) for j in range(3) for i, x in enumerate(range(18, 392, 29))) + tabela("t-632", 52, 52, "632", 64) + "</g>"
    + g("degerler", _dgr(130, terazi(k=.8), "adalet") + _dgr(222, "<path d='M-14,-7 H14 M-14,7 H14' stroke='#fff' stroke-width='6' stroke-linecap='round'/>", "eşitlik") + _dgr(322, koy(kalkan(), 0, -1, .85), "hakları korumak"))
    + bant("HAK VE SINIR"), gok="#34588f")

BX = {"1776": 76, "1789": 200, "1948": 324}
def belge(yil, renk): x = BX[yil]; return g("b-" + yil, f"<path d='M{x - 38},262 L{x - 30},212 H{x + 30} L{x + 38},262 Z' fill='#8d99b8' stroke='{KOYU}' stroke-width='1.5'/>" + koy(kagit(renk), x, 178, 2.4) + T(x, 246, yil, 19, KOYU), gizli=False, tik=True, alan=(x - 44, 140, 88, 126))
BIL = sahne("Üç bildirge", "<path d='M0,272 H400' stroke='#ffd166' stroke-width='4' stroke-dasharray='10 7'/>" + belge("1776", "#fff") + belge("1789", "#fff") + belge("1948", "#fff")
    + g("soz", f"<path d='M18,42 H196 Q206,42 206,52 V88 Q206,98 196,98 H94 L78,118 L70,98 H18 Q8,98 8,88 V52 Q8,42 18,42 Z' fill='#fff' stroke='{KOYU}' stroke-width='1.5'/>" + T(107, 66, "“Bütün insanlar", 14, KOYU) + T(107, 86, "eşit yaratılmıştır.”", 14, KOYU))
    + g("fransa", f"<rect x='128' y='48' width='144' height='74' rx='12' fill='{KOYU}' fill-opacity='.9' stroke='{SARI}'/>" + halk(200, 100, 5, .95, 26) + T(200, 116, "hak ve özgürlük", 12))
    + g("insanlik", koy(dunya_kure(28), 324, 74, 1) + "".join(kisi(272 + 26 * i, 132, c, .85) for i, c in enumerate(("#e08a3a", "#c86bd6", "#2f9e6e", "#4f7cff", "#c0563a"))))
    + bant("HERKESİN HAKKI"), yer=250, gok="#3d6ca3")

OSMN = sahne("Osmanlı Devleti'nde demokratikleşme", g("b-ferman", f"<rect x='44' y='206' width='150' height='60' fill='#c9a86a' stroke='{KOYU}' stroke-width='1.5'/>" + koy(ferman(), 88, 202, 1.7) + koy(ferman(), 148, 202, 1.7) + T(119, 242, "Fermanlar", 16, KOYU), gizli=False, alan=(44, 140, 150, 126))
    + g("b-mesrut", f"<rect x='194' y='156' width='158' height='110' fill='#7fb3c2' stroke='{KOYU}' stroke-width='1.5'/>" + T(273, 218, "Meşrutiyet", 16, KOYU), gizli=False, alan=(194, 84, 158, 182))
    + g("meclis", koy(meclis(), 273, 154, 1.15)) + lbl("l-ferman", 118, 118, ["Tanzimat", "ve Islahat"], 13) + lbl("l-mesrut", 273, 72, ["I. ve II. Meşrutiyet"], 13)
    + g("halk", halk(250, 292, 6, .95, 24) + koy(zarf(), 336, 280, 1.3))
    + "<g id='faz1'><rect width='400' height='300' fill='#3d6ca3'/><rect y='226' width='400' height='74' fill='#3f7a55'/>" + koy(meclis("#efe3c4", "#5c677d"), 78, 232, 1.05) + koy(konak(), 316, 232, 1.4) + "</g>" + lbl("t-fr", 78, 254, ["Fransa"], 14, gizli=False) + lbl("t-os", 316, 254, ["Osmanlı Devleti"], 14, gizli=False)
    + "<path id='y-fikir' d='M92,132 Q200,50 306,122' fill='none' stroke='none'/>" + nesne("fikir", 92, 132, "".join(f"<rect x='-58' y='{y}' width='116' height='22' rx='11' fill='{c}' stroke='{KOYU}'/>" + T(0, y + 15.5, s, 13, KOYU) for y, c, s in ((-30, "#ffd166", "özgürlük"), (-4, "#9fd8ff", "milliyetçilik"))))
    + g("isyan", "".join(f"<path d='M{x},{y} l10,-14 l2,10 l10,-14' stroke='#ff8f8f' stroke-width='4.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/>" for x, y in ((222, 196), (236, 158))) + halk(210, 284, 3, .95, 24))
    + bant("OSMANLI DEVLETİ'NDE DEMOKRATİKLEŞME"), yer=262)

IZLE = {
    "baslik": "Demokrasi nereden geldi?",
    "hap": [{"i": 0, "c": "Atina'da vatandaşlar meydanda toplanır, kararları {doğrudan|mektupla} oylardı."},
            {"i": 5, "c": "Osmanlı Devleti'nde {Meşrutiyet|Islahat Fermanı} ile meclis açıldı."}],
    "bolumler": [
        {"baslik": "Meydanda oy, duvarda kanun", "sahne": ATI, "adimlar": [
            {"s": "Demokrasinin yolculuğu çok eski. Yaklaşık iki bin beş yüz yıl önceye, Atina'ya gidiyoruz.", "vurgu": ["tapinak"], "isaret": "tapinak"},
            {"s": "Oy hakkı olan vatandaşlar meydanda toplanırdı. Kanunlar burada oylanırdı.", "vurgu": ["halk"], "isaret": "halk"},
            {"s": "Vatandaşlar, araya kimse girmeden evet ya da hayır derdi. Buna doğrudan demokrasi denir.", "ac": ["oy-evet", "oy-hayir"], "vurgu": ["oy-evet", "oy-hayir"], "isaret": "oy-hayir"},
            {"s": "Sıradaki durak Antik Roma. Burada On İki Levha Kanunları hazırlandı.", "kapa": ["oy-evet", "oy-hayir"], "ac": ["roma"], "vurgu": ["levhalar"], "isaret": "levhalar"},
            {"s": "Kanunlar yazılıydı ve herkes için geçerliydi. Bu, adalet için önemli bir adımdı.", "ac": ["herkes"], "vurgu": ["herkes"], "isaret": "levhalar"},
            {"s": "Akılda kalsın: Atina'da vatandaşlar, kararlara doğrudan katıldı.", "kapa": ["herkes"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 2, "soru": "Kanunu beğenmeyen vatandaş ne derdi? Dokun.", "hedef": "oy-hayir", "dokun": ["oy-evet", "oy-hayir"]},
         "sor": {"soru": "On İki Levha Kanunları adalet için neden önemliydi?", "secenekler": ["Yalnız yöneticileri koruduğu için", "Yazılı olduğu ve herkesi kapsadığı için"], "dogru": 1, "ipucu": "Antik Roma'daki kanunların nasıl olduğundan söz eden cümleyi hatırla."}},
        {"baslik": "Hak ve sınır", "sahne": ING, "adimlar": [
            {"s": "Yıl 632. Hazreti Muhammed, vefatından önce halka son kez seslendi. Bu konuşmaya Veda Hutbesi denir.", "isaret": "t-632"},
            {"s": "Veda Hutbesi adaletin, eşitliğin ve insanların haklarını korumanın önemini anlatır.", "ac": ["degerler"], "vurgu": ["degerler"], "isaret": "degerler"},
            {"s": "Şimdi İngiltere'ye gidelim. Yıl 1215. Magna Karta adlı bir sözleşme imzalandı.", "kapa": ["veda", "degerler"], "vurgu": ["belge"], "isaret": "belge"},
            {"s": "Bu sözleşme, kralın yetkilerini tarihte ilk kez sınırladı. Anayasal yönetimin temelleri atıldı.", "ac": ["sinir"], "vurgu": ["kral"], "isaret": "kral"},
            {"s": "1689'da Haklar Bildirisi geldi. Parlamentonun, yani meclisin üstünlüğü tanındı.", "kapa": ["belge"], "ac": ["b1689", "parl"], "vurgu": ["parl"], "isaret": "parl"},
            {"s": "Akılda kalsın: İngiltere'deki iki belge, hak ve özgürlükleri güvence altına aldı.", "kapa": ["parl", "sinir"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "ara": {"sonra": 3, "soru": "Magna Carta kimin yetkilerini sınırladı? Dokun.", "hedef": "kral", "dokun": ["kral", "halk"], "gizle": ["sinir"]},
         "sor": {"soru": "Haklar Bildirisi ile kimin üstünlüğü tanındı?", "secenekler": ["Kralın", "Parlamentonun"], "dogru": 1, "ipucu": "1689 yılından söz eden cümleleri hatırla."}},
        {"baslik": "Herkesin hakkı", "sahne": BIL, "adimlar": [
            {"s": "Yıl 1776. Amerikan Bağımsızlık Bildirgesi şöyle der: Bütün insanlar eşit yaratılmıştır.", "ac": ["soz"], "vurgu": ["b-1776"], "isaret": "b-1776"},
            {"s": "Bu bildirge bağımsızlık, özgürlük, eşitlik ve demokrasi kavramlarını vurguladı.", "vurgu": ["soz"], "isaret": "soz"},
            {"s": "Yıl 1789. Fransız İhtilali'nden sonra İnsan ve Yurttaş Hakları Bildirgesi hazırlandı.", "kapa": ["soz"], "vurgu": ["b-1789"], "isaret": "b-1789"},
            {"s": "Fransa'da yaşayan herkesin temel hak ve özgürlükleri olduğu kabul edildi.", "ac": ["fransa"], "vurgu": ["fransa"], "isaret": "fransa"},
            {"s": "Yıl 1948. Birleşmiş Milletler, İnsan Hakları Evrensel Bildirgesi'ni kabul etti.", "kapa": ["fransa"], "vurgu": ["b-1948"], "isaret": "b-1948"},
            {"s": "Artık haklar ırk, renk, cinsiyet, dil ve din ayrımı olmadan bütün insanlar içindi.", "ac": ["insanlik"], "vurgu": ["insanlik"], "isaret": "insanlik"},
            {"s": "Akılda kalsın: Haklar, zamanla daha çok insanı kapsadı.", "kapa": ["insanlik"], "isaret": "t-bas"}],
         "ozet": [0, 3, 5, 6],
         "ara": {"sonra": 3, "soru": "Hangi bildirge Fransa'da hazırlandı? Dokun.", "hedef": "b-1789", "dokun": ["b-1776", "b-1789", "b-1948"], "gizle": ["fransa"]},
         "sor": {"soru": "Birleşmiş Milletler hangi bildirgeyi kabul etti? Dokun.", "hedef": "b-1948", "ad": "1948, İnsan Hakları Evrensel Bildirgesi", "ipucu": "Birleşmiş Milletlerden söz eden cümleyi hatırla."}},
        {"baslik": "Osmanlı Devleti'nde adımlar", "sahne": OSMN, "adimlar": [
            {"s": "Fransız İhtilali'nden sonra özgürlük ve milliyetçilik fikirleri yayıldı. Bu fikirler Osmanlı Devleti'ne de ulaştı.", "ac": ["fikir"], "yol": {"n": "fikir", "p": ["y-fikir"]}, "isaret": None},
            {"s": "Osmanlı Devleti'nde azınlık isyanları çıktı. Hükûmet, devletin birliğini korumak istedi.", "ac": ["isyan"], "vurgu": ["isyan"], "isaret": "isyan"},
            {"s": "Bunun için hak ve özgürlükleri yeniden düzenledi. Tanzimat ve Islahat fermanlarını yayımladı.", "kapa": ["faz1", "fikir", "isyan", "t-fr", "t-os"], "ac": ["l-ferman"], "vurgu": ["b-ferman"], "isaret": "b-ferman"},
            {"s": "Sonra Birinci ve İkinci Meşrutiyet ilan edildi. Meclis açıldı.", "ac": ["l-mesrut", "meclis"], "vurgu": ["meclis"], "isaret": "b-mesrut"},
            {"s": "Halk, sınırlı da olsa yönetime katılma hakkı elde etti.", "ac": ["halk"], "vurgu": ["halk"], "isaret": "halk"},
            {"s": "Akılda kalsın: Osmanlı Devleti'nde önce fermanlar, sonra Meşrutiyet geldi.", "kapa": ["halk"], "isaret": "t-bas"}],
         "ozet": [2, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Hangi basamak daha önce geldi? Dokun.", "hedef": "b-ferman", "dokun": ["b-ferman", "b-mesrut"], "gizle": ["meclis"]},
         "sor": {"soru": "Meşrutiyet, halka ne kazandırdı?", "secenekler": ["Yönetime katılma hakkı", "Vergi ödememe hakkı"], "dogru": 0, "ipucu": "Halkın elde ettiği haktan söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Doğrudan Demokrasi": {"bolum": 0, "kadar": 3, "vurgu": ["halk"], "klip": [0, 3]},
        "On İki Levha Kanunları": {"bolum": 0, "kadar": 4, "vurgu": ["levhalar"], "klip": [3, 5]},
        "Veda Hutbesi": {"bolum": 1, "kadar": 2, "vurgu": ["degerler"], "klip": [0, 2]},
        "Magna Carta": {"bolum": 1, "kadar": 4, "vurgu": ["kral"], "klip": [2, 5]},
        "Amerikan ve Fransız Bildirgeleri": {"bolum": 2, "kadar": 4, "vurgu": ["b-1776", "b-1789"], "klip": [0, 4]},
        "Evrensel Bildirge": {"bolum": 2, "kadar": 6, "vurgu": ["b-1948"], "klip": [4, 6]},
        "Osmanlı Devleti'nde Demokratikleşme": {"bolum": 3, "kadar": 4, "vurgu": ["b-ferman", "b-mesrut"], "klip": [0, 5]},
    },
}
