# Din Kültürü 2. dönem u4k7 — Bedir'den Mekke'nin Fethine · İzle verisi (kitap s. 143–144)
# Kaynak: s. 143 (Bedir, Uhud, Hendek), s. 144 (Hudeybiye Antlaşması, Mekke'nin Fethi). Umre tanımı: 2. ünite (din1).
# Silah, çatışma, yaralanma ve ölü sayısı yok. "Baskın düzenlemek" → "durdurmak" (yaş için yumuşatıldı). Ordular sayı yazan yuvarlaklar: yeşil Müslümanlar, bordo müşrikler. Haritalar ve Uhud'un yerleşimi şematik; "hendek" açıklaması bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_medine.py")).items() if not k.startswith("__")})
ZEMIN = "<path d='M0,0 H62 Q84,70 58,130 Q86,210 70,300 H0 Z' fill='#2b5d8e' stroke='#7e6f48' stroke-width='1.5'/>" + "".join(f"<path d='M{x - 16},{y} L{x},{y - 18} L{x + 14},{y} Z' fill='#bda06a' stroke='#8a6d3f'/>" for x, y in ((352, 176), (372, 232), (306, 200), (140, 62)))
def hrt(ad, ic): return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'><rect width='400' height='300' fill='#dcc58f'/>{ZEMIN}{ic}</svg>"
def med(x, y, k=.8): return koy(tasev("#f4ecd4"), x - 20, y, k) + koy(tasev("#e8cfa0"), x + 16, y - 4, k) + koy(hurma(), x + 44 * k + 4, y + 3, k)
MEK, MDN = g("mekke", koy(kabe(), 264, 270, .85), gizli=False, tik=True, alan=(222, 208, 80, 66)), g("medine", med(250, 96), gizli=False, tik=True, alan=(204, 46, 104, 56))
SAH = "M104,44 Q112,120 100,176 Q100,250 206,262"
BED = hrt("Bedir haritası", MEK + MDN + g("sahil", f"<path d='{SAH}' fill='none' stroke='#fff' stroke-opacity='0' stroke-width='30'/><path d='{SAH}' fill='none' stroke='#8a6d3f' stroke-width='5' stroke-dasharray='9 8' stroke-linecap='round'/>", gizli=False, tik=True) + g("bedir", koy(tasev("#d9bd8c"), 184, 176, .75) + koy(hurma(), 212, 178, .65), gizli=False, tik=True, alan=(160, 138, 66, 42))
    + e("mekke", 264, 291, "Mekke", 16) + e("medine", 250, 118, "Medine", 16) + e("bedir", 192, 197, "Bedir", 16) + g("mallar", koy(kafile(), 340, 268, .62) + koy(emanet(), 326, 226, .75)) + g("tehdit", koy(bulut("#7d4a4a"), 338, 98, 1.05)) + f"<path id='y-sahil' d='{SAH}' fill='none' stroke='none'/>" + nesne("kervan", 104, 44, koy(kafile(), 14, 14, .55))
    + g("mus", koy(ekip("1000", BOR, 24), 262, 184)) + g("mum", koy(ekip("305", YES, 20), 160, 124)) + g("yil", koy(yaprak("624", "yılı"), 350, 148, 1.1)) + g("kazan", koy(tikli(0, 0, 11), 182, 112)) + e("mus", 326, 190, "müşrikler", 14) + e("mum", 160, 98, "Müslümanlar", 14) + bant("BEDİR SAVAŞI"))

UHU = sahne("Uhud ve Ayneyn Tepesi", g("uhud", koy(dag(210, 118, "#a9855a"), 112, 214), gizli=False, tik=True, alan=(18, 96, 180, 118)) + g("medine", koy(tasev("#f4ecd4"), 352, 214, .7) + koy(tasev("#e8cfa0"), 380, 210, .6), gizli=False, tik=True, alan=(328, 176, 70, 42)) + g("ayneyn", koy(tepe(96, 46), 262, 222), gizli=False, tik=True, alan=(214, 176, 96, 48))
    + e("uhud", 74, 236, "Uhud", 16) + e("ayneyn", 262, 164, "Ayneyn Tepesi", 15) + g("okcu", "".join(nokta(x, y, YES, 6) for x, y in ((244, 178), (262, 173), (280, 178)))) + g("okcu2", "".join(nokta(x, y, YES, 6) for x, y in ((222, 240), (240, 246), (206, 250))))
    + g("mum", koy(ekip("700", YES, 22), 150, 258)) + "<path id='y-dolan' d='M318,262 Q344,206 306,168 Q262,128 216,170 Q196,196 194,226' fill='none' stroke='none'/>" + nesne("mus", 318, 262, ekip("3000", BOR, 25)) + ize("iz", "M320,236 Q338,200 304,168 Q262,130 218,172 Q206,186 200,200", "#ff9f9f", 4)
    + e("mum", 72, 264, "Müslümanlar", 14) + e("mus", 252, 288, "müşrikler", 14) + g("yil", koy(yaprak("625", "yılı"), 350, 106, 1.1)) + g("ustun", koy(tikli(0, 0, 12), 150, 224)) + g("hamza", koy(kandil(), 262, 122, 1.3) + plaka(262, 56, "Hz. Hamza şehit oldu", 200, SARI, 16)) + bant("UHUD SAVAŞI"), yer=206, gok="#7fa9cc", cim="#d3b67c")

HND = "M64,158 Q200,96 336,158"
HEN = ("<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Medine ve çevresi'><rect width='400' height='300' fill='#dcc58f'/>" + g("kuzeyi", f"<ellipse cx='200' cy='122' rx='140' ry='24' fill='#cfb377' stroke='#a98d55' stroke-width='2' stroke-dasharray='7 6'/>", gizli=False, tik=True) + g("guneyi", "<ellipse cx='200' cy='272' rx='130' ry='22' fill='#cfb377' stroke='#a98d55' stroke-width='2' stroke-dasharray='7 6'/>", gizli=False, tik=True)
    + g("medine", koy(tasev("#f4ecd4"), 156, 216, .9) + koy(tasev("#e8cfa0"), 208, 224, .95) + koy(tasev("#f4ecd4"), 256, 214, .85) + koy(hurma(), 118, 222, .9) + koy(hurma(), 292, 222, .9), gizli=False, tik=True, alan=(98, 172, 208, 54)) + e("medine", 206, 247, "Medine", 16) + kuzey(364, 60)
    + g("hendek", hendekc(HND)) + e("hendek", 58, 194, "hendek", 16) + g("fikir", koy(isinlar(27, 38, 12), 62, 214) + koy(ampul(), 62, 234, 1.05) + plaka(76, 264, "Selman Farisi", 124, SARI, 15)) + g("yil", koy(yaprak("627", "yılı"), 58, 104, 1.05))
    + nesne("mus", 200, 68, ekip("10.000", BOR, 28)) + e("mus", 278, 74, "müşrikler", 15) + g("mum", koy(ekip("3000", YES, 22), 316, 256) + T(316, 292, "İslam ordusu", 13, KOYU)) + g("saskin", koy(balon("#fff", T(0, -14, "?!", 20, KOYU)), 142, 78, 1.1)) + g("gun", koy(yaprak("20", "gün"), 58, 104, 1.05)) + bant("HENDEK SAVAŞI") + "</svg>")

HUD = hrt("Medine, Hudeybiye ve Mekke", MEK + MDN + g("hudey", koy(tepe(70, 26), 142, 238) + koy(hurma(), 118, 240, .75), gizli=False, tik=True, alan=(96, 200, 92, 42)) + e("mekke", 264, 291, "Mekke", 16) + e("medine", 250, 118, "Medine", 16) + e("hudey", 144, 262, "Hudeybiye", 16)
    + g("ruya", koy(balon("#fff", koy(kabe(), 0, -13, .26)), 344, 92, 1.7)) + g("umre", plaka(298, 156, "umre: Kâbe ziyareti", 194, SARI, 15)) + ize("rota", "M214,126 Q136,140 138,196") + g("cadirlar", koy(cadir(), 144, 236, .75) + koy(cadir("#cfe3c4"), 176, 240, .7)) + g("yil", koy(yaprak("628", "yılı"), 346, 186, 1.1))
    + ize("elci", "M184,226 Q206,210 224,234", "#fff", 5) + g("osman", plaka(216, 198, "elçi: Hz. Osman", 140, SARI, 15)) + g("hayir", f"<circle cx='300' cy='206' r='17' fill='{KOYU}' stroke='#ff8a8a' stroke-width='3'/><path d='M293,199 L307,213 M307,199 L293,213' stroke='#ff8a8a' stroke-width='5' stroke-linecap='round'/>")
    + g("ant", koy(ferman(), 202, 232, 2) + plaka(204, 150, "10 yıllık antlaşma", 170, SARI, 16)) + g("madde", plaka(204, 150, "bu yıl dönüş, gelecek yıl 3 gün", 290, SARI, 15)) + g("yayil", "".join(f"<circle cx='250' cy='170' r='{r}' fill='none' stroke='#2f9e6e' stroke-width='5' stroke-opacity='{o}'/>" for r, o in ((30, .95), (58, .7), (86, .45)))) + bant("HUDEYBİYE"))

FET = sahne("Mekke", koy(dag(150, 70, "#a9855a"), 60, 214) + koy(dag(170, 82, "#9c7a4e"), 330, 214) + g("evler", koy(tasev(), 48, 236, .9) + koy(tasev("#d9bd8c"), 98, 228, .85) + koy(tasev("#e8b98a"), 302, 228, .85) + koy(tasev(), 350, 236, .9), gizli=False) + g("kabe", koy(kabe(), 200, 252, 1.4), gizli=False, tik=True, alan=(148, 158, 104, 96))
    + g("putlar", koy(put(), 134, 262, 1.05) + koy(put(), 160, 272, 1.05) + koy(put(), 244, 272, 1.05) + koy(put(), 270, 262, 1.05)) + g("bozuk", koy(ferman(), 200, 134, 1.9) + "<path d='M206,68 l-12,16 l14,14 l-12,20 l8,20' stroke='#e0565b' stroke-width='5' fill='none' stroke-linejoin='round' stroke-linecap='round'/>")
    + g("oklar", ok(20, 130, 100, 176, "#8fe0b0", 5) + ok(380, 130, 300, 176, "#8fe0b0", 5) + ok(24, 290, 112, 270, "#8fe0b0", 5) + ok(336, 292, 288, 274, "#8fe0b0", 5)) + g("ordu", plaka(200, 82, "10.000 kişi, dört yoldan", 240, SARI, 16)) + g("emir", plaka(200, 122, "Mecbur kalmadıkça savaşmayın.", 290, "#8fe0b0", 15)) + g("yil", koy(yaprak("630", "yılı"), 200, 136, 1.2))
    + g("af", koy(isinlar(26, 38, 14), 200, 106) + koy(kalp(), 200, 106, 1.5)) + g("temiz", koy(isinlar(74, 88, 20), 198, 206)) + bant("MEKKE'NİN FETHİ"), yer=212, gok="#6d9fc9", cim="#d3b67c")

IZLE = {
    "baslik": "Bedir'den Mekke'nin Fethi'ne neler oldu?",
    "hap": [{"i": 0, "c": "Bedir, Mekkeli müşriklerle yapılan {ilk|son} savaştır."}, {"i": 4, "c": "Mekke, {630|571} yılında fethedildi."}],
    "bolumler": [
        {"baslik": "Bedir Savaşı", "sahne": BED, "adimlar": [
            {"s": "Müşrikler, Müslümanların Mekke'de bıraktığı mallara el koydu. Bu mallarla ticaret kervanları düzenlediler.", "ac": ["e-mekke", "mallar"], "vurgu": ["mallar"], "isaret": "mallar"},
            {"s": "Medine'ye saldırma ihtimalleri de giderek artıyordu.", "kapa": ["mallar"], "ac": ["e-medine", "tehdit"], "vurgu": ["tehdit"], "isaret": "tehdit"},
            {"s": "Hazreti Muhammed, Ebu Süfyan'ın yönettiği bir kervanı Bedir'de durdurmak istedi.", "kapa": ["tehdit"], "ac": ["e-bedir", "kervan"], "vurgu": ["bedir"], "isaret": "bedir"},
            {"s": "Ebu Süfyan bunu haber aldı. Bedir'den uzak durup sahil yolundan gitti ve kurtuldu.", "yol": {"n": "kervan", "p": ["y-sahil"]}, "isaret": None},
            {"s": "Mekkeli müşrikler yine de bin kişiyle Bedir'e yürüdü. Müslümanlar ise 305 kişiydi.", "kapa": ["kervan"], "ac": ["mus", "mum", "e-mus", "e-mum"], "vurgu": ["mum"], "isaret": "bedir"},
            {"s": "Müşriklerle yapılan bu ilk savaş 624 yılında oldu. Müslümanlar kazandı.", "ac": ["yil", "kazan"], "vurgu": ["yil"], "isaret": "yil"},
            {"s": "Akılda kalsın: Bedir'de sayısı az olan taraf kazandı.", "kapa": ["yil", "kazan", "mus", "mum", "e-mus", "e-mum"], "isaret": "t-bas"}],
         "ozet": [2, 3, 5],
         "ara": {"sonra": 4, "soru": "Kervan nereden geçip kurtuldu? Dokun.", "hedef": "sahil", "dokun": ["sahil", "bedir", "medine"], "gizle": ["mus", "mum"]},
         "sor": {"soru": "Müslümanlar Bedir'e niçin gitti?", "secenekler": ["Umre yapmak için", "Bir kervanı durdurmak için"], "dogru": 1, "ipucu": "Ebu Süfyan'dan ilk söz eden cümleyi hatırla."}},
        {"baslik": "Uhud Savaşı", "sahne": UHU, "adimlar": [
            {"s": "Müşrikler, Bedir'in intikamını almak istedi. 625 yılında üç bin kişiyle geldiler. Müslümanlar yedi yüz kişiydi.", "ac": ["e-uhud", "mus", "mum", "e-mus", "e-mum", "yil"], "vurgu": ["mum"], "isaret": "yil"},
            {"s": "Hazreti Muhammed, okçuları Ayneyn Tepesi'ne yerleştirdi.", "kapa": ["yil"], "ac": ["okcu", "e-ayneyn"], "vurgu": ["ayneyn"], "isaret": "ayneyn"},
            {"s": "Savaşın başında Müslümanlar üstündü.", "ac": ["ustun"], "vurgu": ["mum"], "isaret": "mum"},
            {"s": "Ama okçulardan bazıları talimata uymadı ve yerinden ayrıldı.", "kapa": ["ustun", "okcu"], "ac": ["okcu2"], "vurgu": ["okcu2"], "isaret": "okcu2"},
            {"s": "Bunu gören müşrikler tepenin arkasından dolandı. Savaşın gidişi değişti.", "kapa": ["e-mus", "e-ayneyn"], "ac": ["iz"], "yol": {"n": "mus", "p": ["y-dolan"]}, "isaret": None},
            {"s": "Hazreti Muhammed'in amcası Hazreti Hamza bu savaşta şehit oldu.", "kapa": ["mus", "mum", "e-mum", "okcu2", "iz"], "ac": ["hamza"], "vurgu": ["hamza"], "isaret": "hamza"},
            {"s": "Akılda kalsın: Uhud, Müslümanlar için çok üzücü bir savaş oldu.", "kapa": ["hamza"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4],
         "ara": {"sonra": 2, "soru": "Okçular nereye yerleştirilmişti? Dokun.", "hedef": "ayneyn", "dokun": ["ayneyn", "uhud", "medine"], "gizle": ["okcu", "mus"]},
         "sor": {"soru": "Savaşın gidişi neden değişti?", "secenekler": ["Bazı okçular yerini bıraktığı için", "Müşrikler Mekke'ye döndüğü için"], "dogru": 0, "ipucu": "Talimattan söz eden cümleyi hatırla."}},
        {"baslik": "Hendek Savaşı", "sahne": HEN, "adimlar": [
            {"s": "627 yılında müşrikler, bazı Arap kabileleriyle birlikte Medine'ye yürüdü. Sayıları en az on bindi.", "ac": ["yil", "mus", "e-mus", "e-medine"], "vurgu": ["mus"], "isaret": "mus"},
            {"s": "Hazreti Muhammed arkadaşlarına danıştı. Selman Farisi'nin tavsiyesine uydu.", "kapa": ["yil"], "ac": ["fikir"], "vurgu": ["fikir"], "isaret": "fikir"},
            {"s": "Şehrin kuzeyine hendek kazılacaktı. Hendek, uzun ve derin bir çukurdur.", "isaret": "fikir"},
            {"s": "Üç bin kişilik İslam ordusu bu işi kısa sürede bitirdi.", "kapa": ["fikir"], "ac": ["hendek", "e-hendek", "mum"], "vurgu": ["hendek"], "isaret": "hendek"},
            {"s": "Müşrikler hendekleri görünce çok şaşırdı.", "ac": ["saskin"], "vurgu": ["saskin"], "isaret": "saskin"},
            {"s": "Müşrikler şehri yirmi gün kadar kuşattı, yani çevresini sardı. Sonuç alamadan geri çekildi.", "kapa": ["saskin", "e-mus", "mus"], "ac": ["gun"], "vurgu": ["gun"], "isaret": "gun"},
            {"s": "Akılda kalsın: Hendek Savaşı, bir savunma savaşıydı.", "kapa": ["gun", "mum"], "isaret": "t-bas"}],
         "ozet": [1, 2, 5],
         "ara": {"sonra": 2, "soru": "Hendek nereye kazılacak? Dokun.", "hedef": "kuzeyi", "dokun": ["kuzeyi", "guneyi", "medine"], "gizle": ["fikir", "mus"]},
         "sor": {"soru": "Hendek kazma fikrini kim verdi?", "secenekler": ["Ebu Süfyan", "Selman Farisi"], "dogru": 1, "ipucu": "Danışmaktan söz eden cümleyi hatırla."}},
        {"baslik": "Hudeybiye", "sahne": HUD, "adimlar": [
            {"s": "Müslümanlar Mekke'yi özlüyordu. Hazreti Muhammed, rüyasında Kâbe'yi tavaf ettiğini gördü.", "ac": ["e-medine", "ruya"], "vurgu": ["ruya"], "isaret": "ruya"},
            {"s": "Bunun üzerine umre yapmaya karar verdi. Umre, Kâbe'yi ziyaret ederek yapılan bir ibadettir.", "kapa": ["ruya"], "ac": ["umre", "e-mekke"], "vurgu": ["umre"], "isaret": "umre"},
            {"s": "628 yılında bin beş yüz kadar kişi yola çıktı. Mekke yakınındaki Hudeybiye'de durdular.", "kapa": ["umre"], "ac": ["rota", "cadirlar", "e-hudey", "yil"], "vurgu": ["hudey"], "isaret": "hudey"},
            {"s": "Hazreti Osman elçi olarak Mekke'ye gitti. Mekkeliler, Müslümanların şehre girmesine izin vermedi.", "kapa": ["yil"], "ac": ["elci", "osman", "hayir"], "vurgu": ["osman"], "isaret": "mekke"},
            {"s": "Görüşmelerden sonra Hudeybiye Antlaşması imzalandı. On yıl geçerli olacaktı.", "kapa": ["rota", "elci", "osman", "hayir"], "ac": ["ant"], "vurgu": ["ant"], "isaret": "ant"},
            {"s": "Müslümanlar o yıl geri dönecek, ertesi yıl Mekke'de üç gün kalabilecekti.", "kapa": ["ant"], "ac": ["madde"], "vurgu": ["madde"], "isaret": "madde"},
            {"s": "Mekkeliler böylece Müslümanların gücünü tanımış oldu. İslam hızla yayıldı.", "kapa": ["madde", "cadirlar"], "ac": ["yayil"], "vurgu": ["yayil"], "isaret": None},
            {"s": "Akılda kalsın: Bu antlaşma, sonuçlarıyla Müslümanların yararına oldu.", "kapa": ["yayil"], "isaret": "t-bas"}],
         "ozet": [2, 4, 5, 6],
         "ara": {"sonra": 3, "soru": "Yola çıkan Müslümanlar nerede durdu? Dokun.", "hedef": "hudey", "dokun": ["hudey", "mekke", "medine"], "gizle": ["cadirlar", "rota", "elci", "osman", "hayir"]},
         "sor": {"soru": "Antlaşmaya göre Müslümanlar o yıl ne yapacaktı?", "secenekler": ["Mekke'ye girmeden dönecekti", "Mekke'de üç gün kalacaktı"], "dogru": 0, "ipucu": "“O yıl” ve “ertesi yıl” diyen cümleyi hatırla."}},
        {"baslik": "Mekke'nin Fethi", "sahne": FET, "adimlar": [
            {"s": "Mekkeli müşrikler, daha iki yıl dolmadan antlaşmayı bozdu.", "ac": ["putlar", "bozuk"], "vurgu": ["bozuk"], "isaret": "bozuk"},
            {"s": "Hazreti Muhammed on bin kişilik bir orduyla yola çıktı. Mekke'ye dört yoldan girilecekti.", "kapa": ["bozuk"], "ac": ["oklar", "ordu"], "vurgu": ["ordu"], "isaret": "ordu"},
            {"s": "Komutanlarından, mecbur kalmadıkça savaşmamalarını istedi.", "ac": ["emir"], "vurgu": ["emir"], "isaret": "emir"},
            {"s": "Mekke, 630 yılında ciddi bir direniş olmadan fethedildi, yani alındı.", "kapa": ["ordu", "emir", "oklar"], "ac": ["yil"], "vurgu": ["yil"], "isaret": "yil"},
            {"s": "Hazreti Muhammed, Müslümanlara düşmanlık yapmış Mekkelileri affetti.", "kapa": ["yil"], "ac": ["af"], "vurgu": ["af"], "isaret": "af"},
            {"s": "Kâbe putlardan temizlendi. Hazreti Muhammed orada iki rekât namaz kıldı.", "kapa": ["af", "putlar"], "ac": ["temiz"], "vurgu": ["kabe"], "isaret": "kabe"},
            {"s": "Akılda kalsın: Mekke, büyük bir savaş olmadan fethedildi.", "kapa": ["temiz"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 5],
         "sor": {"soru": "Hz. Muhammed, düşmanlık yapmış Mekkelilere nasıl davrandı?", "secenekler": ["Onları şehirden çıkardı", "Onları affetti"], "dogru": 1, "ipucu": "Fetihten hemen sonrasını anlatan cümleyi hatırla."}},
    ],
    "kartlar": {
        "Bedir Savaşı": {"bolum": 0, "kadar": 6, "vurgu": ["bedir"], "klip": [2, 6]},
        "Uhud Savaşı": {"bolum": 1, "kadar": 2, "vurgu": ["ayneyn"], "klip": [1, 5]},
        "Hendek Savaşı": {"bolum": 2, "kadar": 4, "vurgu": ["hendek"], "klip": [1, 6]},
        "Hudeybiye Antlaşması": {"bolum": 3, "kadar": 5, "vurgu": ["ant"], "klip": [2, 7]},
        "Mekke'nin Fethi": {"bolum": 4, "kadar": 4, "vurgu": ["yil"], "klip": [1, 6]},
    },
}
