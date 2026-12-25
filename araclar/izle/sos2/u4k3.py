# Sosyal 2. dönem u4k3 — Yasama, Yürütme ve Yargı · İzle verisi (kitap s. 28–31)
# Kaynak: s. 28 (bina benzetmesi, üç güç, kuvvetler ayrılığı/birliği, Millî Mücadele, 1921 Anayasası: yasama ve yürütme tamamen, yargı kısmen Mecliste), s. 29 (TBMM 600 milletvekili,
#   beş yıl; kanun nasıl yapılır; yetki devredilemez), s. 30 (yürütme yetkisi, atama, yayımlama, geri gönderme, adaylık şartı), s. 31 (yargı; denetleme ve denge), s. 32 (cumhurbaşkanını halk seçer).
# Kitap dışı basitleştirme: "Meclis kabul edince teklif kanuna dönüşür" beş durakla gösterildi; binalar temsilî, arma/fors/bayrak yok, figürler yüzsüz.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yonetim.py")).items() if not k.startswith("__")})

SIM = {"yasama": koy(kagit(), 0, 0, 1.5), "yurutme": "<circle r='17' fill='none' stroke='#fff' stroke-width='8' stroke-dasharray='7.6 5.75'/><circle r='13' fill='#fff'/><circle r='6' fill='#ff9f5a'/>", "yargi": koy(terazi("#fff"), 0, 0, 1)}
def sutun(id_, x, renk): return g(id_, f"<rect x='{x - 30}' y='112' width='60' height='128' rx='4' fill='{renk}' stroke='{KOYU}' stroke-width='2'/><rect x='{x - 36}' y='106' width='72' height='12' rx='3' fill='#f4ecd4' stroke='{KOYU}'/><rect x='{x - 36}' y='234' width='72' height='12' rx='3' fill='#f4ecd4' stroke='{KOYU}'/>" + koy(SIM[id_[2:]], x, 160), gizli=False)
GUC = sahne("Devletin üç gücü", "<g id='bina'><path d='M56,106 L200,40 L344,106 Z' fill='#e9dcb5' stroke='#1b2340' stroke-width='2'/><rect x='56' y='246' width='288' height='14' rx='3' fill='#9aa4b8' stroke='#1b2340'/>"
    + sutun("s-yasama", 108, YAS) + sutun("s-yurutme", 200, YUR) + sutun("s-yargi", 292, YAR) + "</g>"
    + lbl("l-yas", 108, 212, ["Yasama", "yapar"], 13, gizli=True) + lbl("l-yur", 200, 212, ["Yürütme", "uygular"], 13) + lbl("l-yar", 292, 212, ["Yargı", "adalet"], 13)
    + g("ayrac", "".join(f"<path d='M{x},100 V252' stroke='#ffd166' stroke-width='4' stroke-dasharray='8 6' stroke-linecap='round'/>" for x in (154, 246)))
    + "<g id='birlik' class='iz-gizli'><rect width='400' height='300' fill='#4a3f5c'/><rect y='240' width='400' height='60' fill='#6b5a45'/>" + koy(meclis("#e6cfae", "#8a4a32"), 200, 248, 2.4)
    + "".join(f"<circle cx='{x}' cy='70' r='27' fill='{c}' stroke='#fff' stroke-width='2'/>" + koy(SIM[s], x, 70, .85) for x, c, s in ((136, YAS, "yasama"), (200, YUR, "yurutme"), (264, YAR, "yargi"))) + "</g>"
    + bant("DEVLETİN ÜÇ GÜCÜ"))

DUR = {"teklif": (66, 104), "komisyon": (200, 104), "genel": (334, 104), "imza": (270, 226), "gazete": (120, 226)}
def durak(ad, no, ic):
    x, y = DUR[ad]
    return g("d-" + ad, f"<rect x='{x - 56}' y='{y - 58}' width='112' height='84' rx='14' fill='#3e4c85' stroke='#9fb0ff' stroke-width='2'/>" + ic + f"<circle cx='{x - 46}' cy='{y - 50}' r='11' fill='{SARI}' stroke='{KOYU}'/>" + T(x - 46, y - 45.5, str(no), 13, KOYU), gizli=False, tik=True)
_el = lambda x, y, c: f"<path d='M{x - 4},{y} V{y - 16} Q{x},{y - 21} {x + 4},{y - 16} V{y} Z' fill='#e9cfa8' stroke='{KOYU}' stroke-width='.8'/><rect x='{x - 6}' y='{y - 2}' width='12' height='10' fill='{c}' stroke='{KOYU}' stroke-width='.8'/>"
KAN = sahne("Bir kanunun yolculuğu", "<path d='M122,92 H144 M256,92 H278 M334,130 V150 M334,150 Q334,204 326,206 M214,214 H176' stroke='#ffd166' stroke-width='4' stroke-dasharray='7 5' stroke-linecap='round' fill='none'/>"
    + durak("teklif", 1, kisi(66, 108, "#4f7cff", 1.05)) + durak("komisyon", 2, "<rect x='160' y='92' width='80' height='9' rx='3' fill='#a9743f' stroke='#1b2340'/>" + "".join(kisi(x, 93, c, .8) for x, c in ((176, "#2f9e6e"), (200, "#c86bd6"), (224, "#e08a3a"))))
    + durak("genel", 3, "".join(_el(x, y, c) for x, y, c in ((300, 98, "#4f7cff"), (318, 92, "#2f9e6e"), (336, 97, "#c86bd6"), (354, 93, "#e08a3a"))))
    + durak("imza", 4, "<path d='M236,226 q12,-26 18,-6 t16,-6 t14,2 t20,-6' stroke='#fff' stroke-width='3' fill='none' stroke-linecap='round'/><path d='M306,206 L292,184' stroke='#ffd166' stroke-width='6' stroke-linecap='round'/>")
    + durak("gazete", 5, "<rect x='88' y='176' width='64' height='54' rx='3' fill='#fff' stroke='#1b2340'/><rect x='94' y='182' width='52' height='8' fill='#5c677d'/><path d='M94,198 H118 M94,206 H118 M94,214 H118 M94,222 H118' stroke='#9aa4b8' stroke-width='3'/><rect x='124' y='196' width='22' height='26' fill='#c9d3f2'/>")
    + "".join(lbl("l-" + a, DUR[a][0], DUR[a][1] + 20, [s], 12.5) for a, s in (("teklif", "teklif"), ("komisyon", "komisyon"), ("genel", "Genel Kurul"), ("imza", "imza"), ("gazete", "Resmî Gazete")))
    + "".join(f"<path id='y-{i}' d='{d}' fill='none' stroke='none'/>" for i, d in enumerate(("M106,62 L242,62", "M242,62 L376,62", "M376,62 Q396,140 314,184", "M314,184 L164,184"), 1))
    + nesne("kagit", 106, 62, "<circle r='19' fill='#ffd166' fill-opacity='.4'/>" + koy(kagit(), 0, 0, 1.1))
    + "<g id='uyeler'><rect width='400' height='300' fill='#24305a'/><rect y='232' width='400' height='68' fill='#33513f'/>" + koy(meclis("#dfe9ff", YAS), 200, 208, 2) + halk(200, 268, 11, .9, 28) + T(200, 70, "600 milletvekili", 17, SARI) + "</g>"
    + bant("BİR KANUNUN YOLCULUĞU"))

YUR_S = sahne("Yürütme gücü", koy(konak("#ffe9d6", YUR), 218, 236, 1.65)
    + g("meclis", koy(meclis("#dfe9ff", YAS), 64, 236, .98), gizli=False, alan=(4, 172, 120, 68))
    + g("cb", koy(kisi(0, 0, "#c2562d", 1.55), 218, 290), gizli=False, alan=(196, 228, 44, 66))
    + g("bakanlar", halk(338, 288, 4, 1.05, 29), alan=(278, 234, 118, 60))
    + g("atama", ok(244, 268, 276, 268), gizli=True)
    + g("isler", "".join(f"<rect x='{x}' y='40' width='120' height='72' rx='12' fill='{KOYU}' fill-opacity='.9' stroke='{SARI}'/>" for x in (74, 206)) + koy(kagit(), 134, 66, 1.2) + T(134, 103, "kanunu yayımlar", 12) + koy(kagit("#ffe9b8"), 256, 66, 1.1) + koy(kagit("#cfe6ff"), 280, 66, 1.1) + T(266, 103, "antlaşmayı onaylar", 11.5))
    + "<path id='y-geri' d='M200,196 Q130,116 66,160' fill='none' stroke='none'/>" + nesne("kagit", 200, 196, "<circle r='19' fill='#ffd166' fill-opacity='.4'/>" + koy(kagit(), 0, 0, 1.15))
    + kutu("sart", 120, 44, 160, ["Adayda aranan şartlar", "kırk yaşını doldurmak", "yükseköğrenim yapmak"], renk="#ffd166", boy=12)
    + bant("YÜRÜTME"))

def dugum(id_, x, y, renk, sim, ad, dy): return g(id_, f"<circle cx='{x}' cy='{y}' r='38' fill='{renk}' stroke='#fff' stroke-width='3'/>" + koy(SIM[sim], x, y, 1.1), gizli=False) + T(x, y + dy, ad, 15)
DEN = sahne("Yargı ve denge", g("adliye", koy(adliye(), 200, 236, 1.75), gizli=False, alan=(112, 92, 176, 146)) + g("evi", koy(ev(), 52, 236, 1.45), gizli=False, alan=(18, 168, 68, 70)) + g("okul", koy(okul(), 344, 236, 1.1), gizli=False, alan=(294, 164, 100, 74))
    + g("hakimler", koy(hakim(), 200, 272, 1.25))
    + g("iki", kisi(120, 284, "#c86bd6", 1.15) + kisi(284, 284, "#e08a3a", 1.15) + koy(konak(), 336, 288, .5))
    + "<g id='denge' class='iz-gizli'><rect width='400' height='300' fill='#24305a'/>" + dugum("n-yasama", 200, 76, YAS, "yasama", "Yasama", 54) + dugum("n-yurutme", 84, 224, YUR, "yurutme", "Yürütme", 56) + dugum("n-yargi", 316, 224, YAR, "yargi", "Yargı", 56) + "</g>"
    + g("ok-meclis", ok(174, 111, 118, 190)) + g("ok-yargi", ok(292, 186, 236, 104, YAR) + ok(272, 226, 128, 226, YAR)) + g("ok-geri", ok(96, 180, 154, 96, YUR))
    + g("kalkan", "<path d='M200,136 L232,147 V172 Q230,194 200,207 Q170,194 168,172 V147 Z' fill='#2f9e6e' stroke='#fff' stroke-width='3'/><path d='M186,172 l10,11 l20,-24' stroke='#fff' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
    + bant("YARGI VE DENGE"))

IZLE = {
    "baslik": "Üç güç nasıl çalışır?",
    "hap": [{"i": 1, "c": "Yürütme kanunları uygular, bu yetki {cumhurbaşkanınındır|mahkemelerindir}."},
            {"i": 4, "c": "Kanun, {Resmî Gazete'de|komisyonda} yayımlanınca yürürlüğe girer."}],
    "bolumler": [
        {"baslik": "Devletin üç gücü", "sahne": GUC, "adimlar": [
            {"s": "Sağlam bir binanın güçlü temelleri olur. Devletin de üç temel gücü vardır.", "vurgu": ["bina"], "isaret": "bina"},
            {"s": "Birincisi yasama. Yasama, kanunları yapar.", "ac": ["l-yas"], "vurgu": ["s-yasama"], "isaret": "s-yasama"},
            {"s": "İkincisi yürütme. Yürütme, bu kanunları uygular.", "ac": ["l-yur"], "vurgu": ["s-yurutme"], "isaret": "s-yurutme"},
            {"s": "Üçüncüsü yargı. Yargı, adaletin gerçekleşmesini sağlar.", "ac": ["l-yar"], "vurgu": ["s-yargi"], "isaret": "s-yargi"},
            {"s": "Günümüzde bu güçler ayrı kurumlardadır ve birbirinden bağımsız çalışır. Buna kuvvetler ayrılığı denir.", "ac": ["ayrac"], "vurgu": ["ayrac"], "isaret": "s-yurutme"},
            {"s": "Millî Mücadele yıllarında ise kararların hızlı alınması gerekiyordu. Güçler tek elde, Mecliste toplandı. Buna kuvvetler birliği denir.", "kapa": ["ayrac", "l-yas", "l-yur", "l-yar"], "ac": ["birlik"], "isaret": "birlik"},
            {"s": "Akılda kalsın: Güçler ayrı kurumlardaysa kuvvetler ayrılığı, tek eldeyse kuvvetler birliği.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Kanunları uygulayan güç hangisi? Dokun.", "hedef": "s-yurutme", "dokun": ["s-yasama", "s-yurutme", "s-yargi"]},
         "sor": {"soru": "Millî Mücadele'de güçler neden Mecliste toplandı?", "secenekler": ["Kararlar hızlı alınsın diye", "Mahkemeler daha bağımsız olsun diye"], "dogru": 0, "ipucu": "Millî Mücadele yıllarından söz eden cümleyi hatırla."}},
        {"baslik": "Bir kanunun yolculuğu", "sahne": KAN, "adimlar": [
            {"s": "Yasama yetkisi Türkiye Büyük Millet Meclisinindir. Mecliste, halkın seçtiği altı yüz milletvekili vardır.", "isaret": "uyeler"},
            {"s": "Bir kanunun yolculuğunu izleyelim. Önce milletvekilleri bir teklif sunar.", "kapa": ["uyeler"], "ac": ["kagit", "l-teklif"], "vurgu": ["d-teklif"], "isaret": "d-teklif"},
            {"s": "Teklif komisyona gider ve orada incelenir.", "ac": ["l-komisyon"], "yol": {"n": "kagit", "p": ["y-1"]}, "vurgu": ["d-komisyon"], "isaret": "d-komisyon"},
            {"s": "Uygun görülürse Genel Kurulda görüşülür ve oylanır. Çoğunluk kabul ederse teklif kanuna dönüşür.", "ac": ["l-genel"], "yol": {"n": "kagit", "p": ["y-2"]}, "vurgu": ["d-genel"], "isaret": "d-genel"},
            {"s": "Sonra cumhurbaşkanının onayına sunulur. Cumhurbaşkanı uygun görürse imzalar.", "ac": ["l-imza"], "yol": {"n": "kagit", "p": ["y-3"]}, "vurgu": ["d-imza"], "isaret": "d-imza"},
            {"s": "Son durak Resmî Gazete. Kanun burada yayımlandığı gün yürürlüğe girer.", "ac": ["l-gazete"], "yol": {"n": "kagit", "p": ["y-4"]}, "vurgu": ["d-gazete"], "isaret": "d-gazete"},
            {"s": "Akılda kalsın: Meclis, kanun yapma yetkisini başka bir kuruma veremez.", "kapa": ["kagit"], "isaret": "t-bas"}],
         "ozet": [1, 3, 5, 6],
         "ara": {"sonra": 3, "soru": "Teklif hangi durakta incelenir? Dokun.", "hedef": "d-komisyon", "dokun": ["d-teklif", "d-komisyon", "d-genel"], "gizle": ["kagit"]},
         "sor": {"soru": "Kanun hangi durakta yayımlanır? Dokun.", "hedef": "d-gazete", "ad": "Resmî Gazete", "ipucu": "Kanunun yürürlüğe girmesinden söz eden cümleleri hatırla."}},
        {"baslik": "Yürütme ne yapar?", "sahne": YUR_S, "adimlar": [
            {"s": "Meclis kanunu yaptı. Peki onu kim uygular? Bu, yürütmenin görevidir.", "vurgu": ["meclis"], "isaret": "meclis"},
            {"s": "Ülkemizde yürütme yetkisi cumhurbaşkanınındır. Cumhurbaşkanını halk seçer.", "vurgu": ["cb"], "isaret": "cb"},
            {"s": "Cumhurbaşkanı, yardımcılarını ve bakanları atar. Gerekirse görevden alır.", "ac": ["bakanlar", "atama"], "vurgu": ["bakanlar"], "isaret": "bakanlar"},
            {"s": "Kanunları yayımlar, uluslararası antlaşmaları onaylar.", "ac": ["isler"], "vurgu": ["isler"], "isaret": "isler"},
            {"s": "Bir kanunu uygun bulmazsa, yeniden görüşülmesi için Meclise geri gönderebilir.", "kapa": ["isler", "atama"], "ac": ["kagit"], "yol": {"n": "kagit", "p": ["y-geri"]}, "isaret": "meclis"},
            {"s": "Cumhurbaşkanı adayı kırk yaşını doldurmuş ve yükseköğrenim yapmış olmalıdır.", "kapa": ["kagit"], "ac": ["sart"], "vurgu": ["sart"], "isaret": "sart"},
            {"s": "Akılda kalsın: Yürütme, görevini anayasaya ve kanunlara uygun yapar.", "kapa": ["sart", "meclis"], "isaret": "cb"}],
         "ozet": [0, 1, 2, 6],
         "ara": {"sonra": 2, "soru": "Bakanları göreve kim atadı? Dokun.", "hedef": "cb", "dokun": ["cb", "bakanlar", "meclis"], "gizle": ["atama"]},
         "sor": {"soru": "Cumhurbaşkanı bir kanunun yeniden görüşülmesini istiyor. Kanunu nereye gönderir?", "secenekler": ["Mahkemeye", "Meclise"], "dogru": 1, "ipucu": "Uygun bulunmayan kanundan söz eden cümleyi hatırla."}},
        {"baslik": "Yargı ve denge", "sahne": DEN, "adimlar": [
            {"s": "Üçüncü güç yargıdır. Bu yetkiyi bağımsız ve tarafsız mahkemeler kullanır.", "ac": ["hakimler"], "vurgu": ["adliye"], "isaret": "adliye"},
            {"s": "Mahkemeler, vatandaşın hakkını başka kişilere karşı da devlete karşı da korur.", "kapa": ["hakimler"], "ac": ["iki"], "vurgu": ["iki"], "isaret": "iki"},
            {"s": "Şimdi üç gücü yan yana koyalım. Bunlar birbirini denetler ve dengeler.", "kapa": ["iki", "adliye", "evi", "okul"], "ac": ["denge"], "isaret": "n-yasama"},
            {"s": "Meclis, hükûmeti denetler. Cumhurbaşkanı da bir kanunu Meclise geri gönderebilir.", "ac": ["ok-meclis", "ok-geri"], "vurgu": ["ok-meclis"], "isaret": "n-yasama"},
            {"s": "Mahkemeler hem kanunları hem hükûmetin işlemlerini denetler. Hukuka aykırıysa iptal edebilir.", "ac": ["ok-yargi"], "vurgu": ["ok-yargi"], "isaret": "n-yargi"},
            {"s": "Böylece güç tek elde toplanmaz. Vatandaşın hakları korunur.", "ac": ["kalkan"], "vurgu": ["kalkan"], "isaret": "kalkan"},
            {"s": "Akılda kalsın: Üç güç birbirini denetler ve dengeler.", "kapa": ["ok-meclis", "ok-geri", "ok-yargi", "kalkan"], "isaret": "t-bas"}],
         "ozet": [0, 3, 4, 6],
         "ara": {"sonra": 1, "soru": "Hakkımızı aramak için nereye başvururuz? Dokun.", "hedef": "adliye", "dokun": ["adliye", "evi", "okul"], "gizle": ["iki"]},
         "sor": {"soru": "Hukuka aykırı bir kanunu hangi güç iptal edebilir?", "secenekler": ["Yargı", "Yürütme"], "dogru": 0, "ipucu": "İptal etmekten söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Kuvvetler Ayrılığı": {"bolum": 0, "kadar": 5, "vurgu": ["ayrac"], "klip": [1, 5]},
        "Kuvvetler Birliği": {"bolum": 0, "kadar": 6, "vurgu": [], "klip": [5, 6]},
        "Yasama": {"bolum": 1, "kadar": 0, "vurgu": [], "klip": [0, 2]},
        "Kanunun Yolculuğu": {"bolum": 1, "kadar": 6, "vurgu": ["d-gazete"], "klip": [1, 6]},
        "Yürütme": {"bolum": 2, "kadar": 3, "vurgu": ["cb"], "klip": [0, 4]},
        "Yargı": {"bolum": 3, "kadar": 1, "vurgu": ["adliye"], "klip": [0, 2]},
        "Denge ve Denetleme": {"bolum": 3, "kadar": 5, "vurgu": ["ok-meclis", "ok-yargi"], "klip": [2, 6]},
    },
}
