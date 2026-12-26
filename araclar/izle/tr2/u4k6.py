# Türkçe 2. dönem u4k6 — Süleymaniye: Şiirde Duygu ve Söz Sanatı · İzle verisi (kitap s. 47–51)
# Kaynak: s. 47 (şiir, Ârif Nihat Asya), s. 48 (kelime anlamları), s. 49 (halıdaki nar çiçeği deseni kitabın örneği), s. 50 (üç destekleyen duygu; bulut dörtlüğündeki söz sanatı), s. 51 (değerler).
# Şiirden yalnız kısa parçalar alıntılanır. Ana duyguyu ve söz sanatının adını kitap öğrenciye bırakır: ana duygu üç destekleyen duygudan ve "Yürekler doldurup taşırır sevgin" dizesinden, kişileştirme 1. dönem bilgisinden (tr1 u1k8) çıkarıldı.
# Çinilerdeki lale ve sümbülün desen olduğu, kitabın halı örneğiyle aynı yoldan çıkarıldı. Cami çizimi temsilîdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sanat.py")).items() if not k.startswith("__")})

def camisahne(x, y, tik=()):   # parçaları kimlikli cami
    t = lambda i: i in tik
    return (g("minare", "".join(koy(minare(h), x + dx, y) for dx, h in ((-112, 130), (112, 130), (-94, 100), (94, 100))), gizli=False, tik=t("minare")) + koy(camigovde(), x, y) + g("kubbe", koy(kubbe(), x, y - 66), gizli=False, tik=t("kubbe")))
YAZ = sahne("Süleymaniye Camii ve avlusu", "<path id='gok' d='M14,150 A186,122 0 0 1 386,150' fill='none' stroke='#ffd166' stroke-width='5' stroke-dasharray='10 7' class='iz-gizli'/>"
    + camisahne(200, 232, ("minare", "kubbe")) + g("sadirvan", koy(sadirvan(), 200, 290, 1.05), gizli=False, tik=True)
    + g("ustalar", koy(usta(), 56, 284, 1.05) + koy(usta("#2f7a5a"), 104, 290, 1.05) + koy(usta("#7a5ce0"), 300, 290, 1.05) + koy(usta("#c98f2a"), 346, 284, 1.05))
    + kutu("k-iht", 12, 40, 132, ["ihtişam", "göz alıcı güzellik"], boy=13) + kutu("k-sad", 12, 40, 132, ["şadırvan", "musluklu havuz"], boy=13) + kutu("k-nur", 12, 40, 132, ["göz nuru", "verilen emek"], boy=13) + bant("ŞİİRİN KELİMELERİ"), yer=228)

CIC = sahne("Halı ve çinideki çiçekler", "<rect width='400' height='300' fill='#c9b58d'/><rect y='214' width='400' height='86' fill='#8a6a4a'/>"
    + g("cini", koy(cinicicek(), 92, 118, 1.12), gizli=False, tik=True) + g("pencere", f"<path d='M168,190 V96 Q200,50 232,96 V190 Z' fill='#9fd0f5' stroke='#6b4a2b' stroke-width='6'/><path d='M200,74 V190 M168,132 H232' stroke='#6b4a2b' stroke-width='4'/>", gizli=False, tik=True)
    + g("hali", koy(halicicek(), 312, 148, 1.02), gizli=False, tik=True)
    + g("bahce", "<path d='M34,300 V262 Q200,232 366,262 V300 Z' fill='#3f9a5a' stroke='#1b2340'/>" + "".join(koy(f_(1), x, y, 1.15) for f_, x, y in ((lale, 74, 262), (sumbul, 114, 256), (narcicegi, 156, 262), (lale, 200, 250), (narcicegi, 244, 262), (sumbul, 286, 256), (lale, 326, 262))))
    + g("soru1", f"<circle cx='200' cy='226' r='17' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + T(200, 234, "?", 23, SARI)) + g("b-hali", koy(buyutec(), 312, 132, 1.7)) + g("b-cini", koy(buyutec(), 63, 84, 1.7))
    + lbl("l-hali", 312, 212, ["halı deseni"], 14) + lbl("l-cini", 92, 204, ["çini süsü"], 14) + bant("DİZEDEKİ ÇİÇEKLER"))

def duygu(id_, x, renk, ic): return g(id_, f"<circle cx='{x}' cy='92' r='44' fill='{renk}' stroke='#fff' stroke-width='3'/>" + ic, tik=True)
DUY = sahne("Şairin duyguları", "<rect width='400' height='300' fill='#2c3a63'/>" + koy(camibutun(), 200, 284, .72)
    + g("oklar", ok(96, 166, 160, 192, "#ffd166") + ok(304, 166, 240, 192, "#ffd166") + ok(200, 162, 200, 178, "#ffd166"))
    + duygu("d-minnet", 70, "#c8743a", koy(usta("#7a5ce0"), 66, 116, 1.2)) + duygu("d-hurmet", 200, "#4a7fc0", koy(kisi(0, 0, "#e8eefc", 1.45) + "<path d='M-13,-14 Q-2,-6 4,-20' stroke='#e9cfa8' stroke-width='6' fill='none' stroke-linecap='round'/>", 200, 122))
    + duygu("d-hayranlik", 330, "#3a9a7a", koy(cini(), 330, 122, 1.05))
    + lbl("l-minnet", 70, 156, ["minnet"], 16) + lbl("l-hurmet", 200, 156, ["hürmet"], 16) + lbl("l-hayranlik", 330, 156, ["hayranlık"], 16)
    + g("ana", koy(kalp(), 200, 220, 3.3) + T(200, 218, "sevgi", 20)) + bant("ŞAİRİN DUYGULARI"))

yildiz = "".join(f"<path d='M{x},{y - 7} l2,5 l5,2 l-5,2 l-2,5 l-2,-5 l-5,-2 l5,-2 Z' fill='#ffe58a'/>" for x, y in ((60, 60), (110, 96), (150, 52), (206, 74), (252, 50), (290, 98), (342, 60), (372, 108), (28, 118), (176, 108), (232, 112)))
BUL = sahne("Bulutlar ve minareler", "<g id='gece' class='iz-gizli'><rect width='400' height='300' fill='#141b3d'/><rect y='246' width='400' height='54' fill='#24483a'/>" + yildiz + "</g>" + camisahne(200, 262, ("minare", "kubbe"))
    + "<path id='y-gel' d='M36,74 Q60,66 84,92' fill='none' stroke='none'/><path id='y-git' d='M84,92 Q200,30 326,78' fill='none' stroke='none'/><g id='bulut' data-tik='1' transform='translate(36 74)'>" + bulut() + "</g>"
    + g("opucuk", koy(kalp(), 124, 78, 1.1)) + g("insan", koy(kadin("#c86bd6"), 334, 294, 1.3) + koy(cocuk(), 364, 294, 1.15) + koy(kalp(), 350, 236, .8)) + kutu("k-kis", 128, 34, 144, ["kişileştirme", "insan özelliği verme"], boy=13)
    + kutu("k-sade", 92, 34, 216, ["Sade söyleyiş", "Bulutlar minarelerin yanından geçer."], boy=12) + bant("GÖKYÜZÜ VE MİNARELER"))

IZLE = {
    "baslik": "Şairin gözünden Süleymaniye",
    "hap": [{"i": 3, "c": "Bulutların minareleri öpmesi {kişileştirmedir|konuşturmadır}."},
            {"i": 4, "c": "Söz sanatı, dizedeki duyguyu {güçlendirir|zayıflatır}."}],
    "bolumler": [
        {"baslik": "Şiirin kelimeleri", "sahne": YAZ, "adimlar": [
            {"s": "Ârif Nihat Asya, bu şiirde İstanbul'daki Süleymaniye Camii'ni anlatıyor.", "isaret": "kubbe"},
            {"s": "Kubbe için ihtişam diyor. İhtişam, göz alıcı güzellik demektir.", "ac": ["k-iht"], "vurgu": ["kubbe"], "isaret": "kubbe"},
            {"s": "Avluda bir şadırvan var. Şadırvan, çevresindeki musluklardan su akan havuzdur.", "kapa": ["k-iht"], "ac": ["k-sad"], "vurgu": ["sadirvan"], "isaret": "sadirvan"},
            {"s": "Bu yapıda yüzlerce kişi çalışmış. Şair, onların emeğine göz nuru diyor.", "kapa": ["k-sad"], "ac": ["ustalar", "k-nur"], "vurgu": ["ustalar"], "isaret": "ustalar"},
            {"s": "Gökyüzünün adı da gök kubbe. Çünkü gök, üstümüzü bir kubbe gibi örter.", "kapa": ["k-nur"], "ac": ["gok"], "isaret": "gok"},
            {"s": "Akılda kalsın: Kelimenin anlamı için dizenin bütününe bak.", "kapa": ["ustalar"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3],
         "ara": {"sonra": 2, "soru": "Şair hangisine ihtişam diyor? Dokun.", "hedef": "kubbe", "dokun": ["kubbe", "minare", "sadirvan"], "gizle": ["k-sad"]},
         "sor": {"soru": "Göz nuru ne demektir?", "secenekler": ["Bir iş için verilen emek", "Parlak güneş ışığı"], "dogru": 0, "ipucu": "Yapıda çalışan yüzlerce kişiden söz eden cümleleri hatırla."}},
        {"baslik": "Dizedeki çiçekler", "sahne": CIC, "adimlar": [
            {"s": "Şair, halılarda nar çiçekleri, çinilerde lale ve sümbül görüyor.", "vurgu": ["hali", "cini"], "isaret": "hali"},
            {"s": "Peki caminin içinde gerçekten bir çiçek bahçesi mi var?", "ac": ["bahce", "soru1"], "isaret": "bahce"},
            {"s": "Hayır. Halıya yakından bakalım. Nar çiçeği, halının desenidir.", "kapa": ["bahce", "soru1"], "ac": ["b-hali", "l-hali"], "vurgu": ["hali"], "isaret": "hali"},
            {"s": "Çiniye de bakalım. Lale ile sümbül, çininin üstündeki süslerdir.", "kapa": ["b-hali"], "ac": ["b-cini", "l-cini"], "vurgu": ["cini"], "isaret": "cini"},
            {"s": "Şair desen demiyor, çiçek diyor. Gözümüzde canlı bir bahçe açılıyor.", "kapa": ["b-cini"], "ac": ["bahce"], "vurgu": ["bahce"], "isaret": "bahce"},
            {"s": "Akılda kalsın: Dizeyi bildiklerinle birleştir, anlatılan şeyi bul.", "kapa": ["bahce", "l-hali", "l-cini"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Laleler ve sümbüller nerede? Dokun.", "hedef": "cini", "dokun": ["cini", "pencere", "hali"], "gizle": ["b-hali"]},
         "sor": {"soru": "Şair nar çiçekleri derken neyi anlatıyor?", "secenekler": ["Yere dökülen çiçekleri", "Halıdaki desenleri"], "dogru": 1, "ipucu": "Halıya yakından baktığımız cümleleri hatırla."}},
        {"baslik": "Şairin duyguları", "sahne": DUY, "adimlar": [
            {"s": "Şair bu yapıya bakınca neler hissediyor? Üç duygu bulacağız.", "isaret": "t-bas"},
            {"s": "Birincisi minnet. Yapıya emek verenlere gönülden teşekkür ediyor.", "ac": ["d-minnet", "l-minnet"], "vurgu": ["d-minnet"], "isaret": "d-minnet"},
            {"s": "İkincisi hürmet, yani saygı. Caminin manevi havasına saygı duyuyor.", "ac": ["d-hurmet", "l-hurmet"], "vurgu": ["d-hurmet"], "isaret": "d-hurmet"},
            {"s": "Üçüncüsü hayranlık. Yapıdaki ince işçiliği çok beğeniyor.", "ac": ["d-hayranlik", "l-hayranlik"], "vurgu": ["d-hayranlik"], "isaret": "d-hayranlik"},
            {"s": "Bu üç duygu tek bir yerde birleşiyor: Süleymaniye'ye duyulan derin sevgi. İşte ana duygu bu.", "ac": ["oklar", "ana"], "vurgu": ["ana"], "isaret": "ana"},
            {"s": "Akılda kalsın: Ana duygu, şiirin bütününe yayılır.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Emek verenlere duyulan duygu hangisi? Dokun.", "hedef": "d-minnet", "dokun": ["d-minnet", "d-hurmet", "d-hayranlik"]},
         "sor": {"soru": "Hürmet ne demektir?", "secenekler": ["Saygı", "Özlem"], "dogru": 0, "ipucu": "Caminin manevi havasından söz eden cümleyi hatırla."}},
        {"baslik": "Gökyüzü ve minareler", "sahne": BUL, "adimlar": [
            {"s": "Şiirde bulutlar kıtadan kıtaya göçüyor. Minareleri öpüp geçiyorlar.", "yol": {"n": "bulut", "p": ["y-gel"]}, "vurgu": ["bulut"], "isaret": "bulut"},
            {"s": "Öpmek aslında kimin işi? İnsanın. Bir anne çocuğunu öper.", "ac": ["insan"], "vurgu": ["insan"], "isaret": "insan"},
            {"s": "Şair, insana ait bu işi buluta vermiş. Bu söz sanatının adı kişileştirme.", "kapa": ["insan"], "ac": ["opucuk", "k-kis"], "vurgu": ["k-kis"], "isaret": "k-kis"},
            {"s": "Geceler de insan gibi. Yıldızlarını caminin üstüne serpiyorlar.", "kapa": ["opucuk", "k-kis", "bulut"], "ac": ["gece"], "isaret": "gece"},
            {"s": "Şimdi söz sanatı olmadan söyleyelim: Bulutlar minarelerin yanından geçer.", "kapa": ["gece"], "ac": ["bulut", "k-sade"], "yol": {"n": "bulut", "p": ["y-git"]}, "isaret": "k-sade"},
            {"s": "Anlam aynı kaldı ama dizenin etkisi azaldı.", "isaret": "k-sade"},
            {"s": "Akılda kalsın: Söz sanatı, duyguyu güçlendirir.", "kapa": ["k-sade"], "isaret": "t-bas"}],
         "ozet": [0, 2, 4, 6],
         "ara": {"sonra": 1, "soru": "Şiirde minareleri kim öpüyor? Dokun.", "hedef": "bulut", "dokun": ["bulut", "minare", "kubbe"], "gizle": ["insan"]},
         "sor": {"soru": "Gecelerin yıldız serpmesi neden kişileştirmedir?", "secenekler": ["Yıldızlar çok parlak olduğu için", "Bir şeyi serpmek insana ait bir iş olduğu için"], "dogru": 1, "ipucu": "Öpmenin kimin işi olduğunu söyleyen cümleyi hatırla."}},
    ],
    "kartlar": {
        "Şiirin Kelimeleri": {"bolum": 0, "kadar": 3, "vurgu": ["k-nur"], "klip": [1, 3]},
        "Dizedeki Görüntü": {"bolum": 1, "kadar": 3, "vurgu": ["hali", "cini"], "klip": [1, 4]},
        "Ana Duygu": {"bolum": 2, "kadar": 4, "vurgu": ["ana"], "klip": [3, 5]},
        "Destekleyen Duygular": {"bolum": 2, "kadar": 3, "vurgu": [], "klip": [1, 3]},
        "Bulutların Öpmesi": {"bolum": 3, "kadar": 2, "vurgu": ["k-kis"], "klip": [0, 2]},
        "Sade Söyleyiş": {"bolum": 3, "kadar": 4, "vurgu": ["k-sade"], "klip": [4, 6]},
        "Dizedeki Değer": {"bolum": 0, "kadar": 3, "vurgu": ["ustalar"], "klip": [3, 5]},
    },
}
