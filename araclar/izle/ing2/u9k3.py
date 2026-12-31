# İngilizce MEB 2. dönem u9k3 — Süreç anlatma: tohum ekme (s. 161, 168) ve geri dönüşüm (s. 161 resim sırası: throw, collect, recycling facility, sort, remanufacture, make new products) · İzle verisi.
# Kitap dışı: fazla suyun deliklerden akması; "they collect / sort / remanufacture" cümleleri bizim, kelimeler kitaptan.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sehir.py")).items() if not k.startswith("__")})
GRI, YS, TR, KR, MV, MO = "#5c6a8c", "#2f7a5a", "#b8661a", "#b8434e", "#3b6fc4", "#7a5ce0"
cer = lambda id_, x, w, ic, s, y=128, h=140: g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + ic, tik=True) + g("e-" + id_, T(x + w / 2, y + h - 9, s, 15, SARI))

EK = sahne("Ece tohum ekecek", "<rect width='400' height='300' fill='#34588f'/><rect y='252' width='400' height='48' fill='#3f7a55'/>" + g("masa", koy(masa(250), 246, 284, 1.15), gizli=False) + g("ece", koy(kisi(0, 0, "#e0565b", 2), 48, 288), gizli=False)
    + g("tohum", koy(paket(), 142, 228, 1.15), tik=True) + g("kap", koy(saksi(False, True), 246, 228, 1.3), tik=True) + g("kurek", koy(kurek(), 350, 224, 1.05), tik=True)
    + g("toprak", koy("<ellipse cy='-49' rx='30' ry='5.5' fill='#6b4a2b'/><path d='M-24,-50 Q0,-66 24,-50 Z' fill='#6b4a2b'/>", 246, 228, 1.3)) 
    + serit("t-1", 62, "First, choose your seeds.", 19, w=270) + serit("t-2", 106, "Prepare a container.", 19, w=230) + serit("t-3", 62, "Then, fill it with soil.", 19, w=250) + bant("TOHUM ZAMANI"), yer=300)

DIK = sahne("Saksının içi", "<rect width='400' height='300' fill='#6fb0e0'/><rect y='272' width='400' height='28' fill='#a9743f'/><path d='M84,164 H316 L292,288 H108 Z' fill='#c96a3f' stroke='#1b2340' stroke-width='1.6'/><path d='M98,176 H302 L280,276 H120 Z' fill='#6b4a2b'/><rect x='76' y='158' width='248' height='16' rx='4' fill='#dd7f52' stroke='#1b2340' stroke-width='1.6'/><path d='M98,172 H302' stroke='#6b4a2b' stroke-width='10'/>"
    + g("gunes", koy(gunes(20), 340, 110)) + g("cukur", "<path d='M150,171 H250 Q246,250 200,252 Q154,250 150,171 Z' fill='#3a2415'/><path d='M150,176 h100' stroke='#3a2415' stroke-width='11'/>") + g("ortu", "<path d='M149,172 H251 Q246,250 200,253 Q154,250 149,172 Z' fill='#8a6238'/><path d='M146,174 Q200,150 254,174 Z' fill='#8a6238'/>") + g("tohum", koy(tohum(1.3), 180, 230) + koy(tohum(1.3), 200, 240) + koy(tohum(1.3), 220, 230), tik=True) + g("sula", koy(ibrik(), 252, 128, 1) + koy(damlalar(), 206, 100, 1.1), tik=True)
    + g("filiz", koy(filiz(1.25), 200, 166)) + g("agac", koy(filiz(2.1), 200, 166))
    + serit("t-1", 52, "Dig a small hole in the soil.", 18, w=280) + serit("t-2", 52, "Put the seeds in the hole.", 18, w=260) + serit("t-3", 52, "After that, water the seeds gently.", 18, w=320) + serit("t-4", 52, "Place them in a sunny spot.", 18, w=280) + serit("t-5", 52, "Finally, wait for them to grow!", 18, w=300) + bant("SAKSININ İÇİNDE"), yer=300)

YOL = sahne("Şişenin yolculuğu", "<rect width='400' height='300' fill='#34466f'/>" + g("ali", koy(kisi(0, 0, "#4f7cff", 2.1), 172, 262) + koy(sise(), 222, 232, .95))
    + cer("k-at", 10, 118, koy(geridonus(), 82, 242, 1) + koy(kisi(0, 0, "#4f7cff", 1.25), 36, 242) + koy(sise(), 62, 184, .45), "throw") + cer("k-top", 141, 118, koy(kamyon(), 200, 238, 1), "collect") + cer("k-tes", 272, 118, koy(tesis(), 331, 242, 1.1), "facility")
    + g("o1", ok(126, 198, 143, 198)) + g("o2", ok(257, 198, 274, 198))
    + serit("t-1", 62, "First, throw the waste in the recycling bins.", 16, w=370) + serit("t-2", 62, "Then, they collect the waste.", 18, w=290) + serit("t-3", 62, "Next, it goes to a recycling facility.", 18, w=330) + bant("ŞİŞENİN YOLCULUĞU"), yer=300)

TES = sahne("Geri dönüşüm tesisi", "<rect width='400' height='300' fill='#3a4675'/><rect y='262' width='400' height='38' fill='#2a3560'/>"
    + g("bant0", "<rect x='16' y='128' width='130' height='13' rx='6' fill='#1b2340' stroke='#c9d3f2' stroke-width='2'/>" + "".join(f"<circle cx='{x}' cy='134' r='4' fill='#c9d3f2'/>" for x in (28, 54, 81, 108, 134)) + koy(sise(), 34, 128, .75) + koy(konserve(), 64, 124, .7) + koy(torba(), 95, 128, .75) + koy(sise("#8fd0ff"), 126, 128, .75), gizli=False, tik=True)
    + g("kutular", koy(kutucuk(MV, "plastic"), 42, 254, .95) + koy(kutucuk(YS, "glass"), 106, 254, .95) + koy(kutucuk(TR, "metal"), 170, 254, .95) + koy(torba(), 42, 218, .62) + koy(sise(), 106, 219, .62) + koy(konserve(), 170, 214, .6), tik=True)
    + g("o1", ok(80, 146, 80, 172)) + g("makine", koy(makina(), 254, 254, 1.1), tik=True) + g("o2", ok(200, 230, 212, 230)) + g("o3", ok(298, 226, 316, 226)) + g("urun", koy(sise("#57d68d"), 340, 254, .95) + koy(konserve("#ff9f5a"), 374, 250, .85) + koy(yildiz(9), 340, 186) + koy(yildiz(7), 374, 194), tik=True)
    + serit("t-1", 62, "They sort plastic, glass and metal.", 18, w=320) + serit("t-2", 62, "After that, they remanufacture them.", 18, w=335) + serit("t-3", 62, "Finally, they make new products.", 18, w=310) + bant("TESİSTE"), yer=300)

IZLE = {
    "baslik": "Tohumun ve şişenin yolculuğu",
    "hap": [{"i": 1, "c": "{{dig a hole}}: çukur {kazmak|doldurmak}."}, {"i": 4, "c": "{{make new products}}: yeni ürünler {yapmak|toplamak}."}],
    "bolumler": [
        {"baslik": "Tohum zamanı", "sahne": EK, "adimlar": [
            {"s": "Ece bugün tohum ekecek. İşleri sırayla yapmalı.", "vurgu": ["ece"], "isaret": "ece"},
            {"s": "{{First, choose your seeds.}} Önce tohumlarını seç.", "ac": ["tohum", "t-1"], "vurgu": ["tohum"], "isaret": "tohum"},
            {"s": "{{Prepare a container with holes at the bottom.}} Altında delikler olan bir kap hazırla.", "ac": ["kap", "kurek", "t-2"], "isaret": "ece"},
            {"s": "Kitap dışı bir bilgi: Fazla su bu deliklerden akar.", "vurgu": ["kap"], "isaret": "kap"},
            {"s": "{{Then, fill it with soil.}} Sonra kabı toprakla doldur.", "kapa": ["t-1", "t-2"], "ac": ["toprak", "t-3"], "vurgu": ["toprak"], "isaret": "toprak"},
            {"s": "Akılda kalsın: Ekimden önce hazırlık var.", "kapa": ["t-3"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Altında delik olan hangisi? Dokun.", "hedef": "kap", "dokun": ["tohum", "kap", "kurek"]},
         "sor": {"soru": "{{Then, ____ the container with soil.}} Boşluğa hangisi gelir?", "secenekler": ["{{fill}}", "{{choose}}"], "dogru": 0, "ipucu": "Kap boştu. Ece toprağı ne yaptı?"}},
        {"baslik": "Saksının içinde", "sahne": DIK, "adimlar": [
            {"s": "{{Dig a small hole in the soil.}} Toprakta küçük bir çukur kaz.", "ac": ["cukur", "t-1"], "vurgu": ["cukur"], "isaret": "cukur"},
            {"s": "{{Put the seeds in the hole and cover them with soil.}} Tohumları çukura koy, üstünü toprakla kapat.", "kapa": ["t-1"], "ac": ["tohum", "ortu", "t-2"], "isaret": "ortu"},
            {"s": "{{After that, water the seeds gently.}} Ondan sonra tohumları yavaşça sula.", "kapa": ["t-2"], "ac": ["sula", "t-3"], "vurgu": ["sula"], "isaret": "sula"},
            {"s": "{{Place them in a sunny spot.}} Güneşli bir yere koy.", "kapa": ["t-3"], "ac": ["gunes", "t-4"], "vurgu": ["gunes"], "isaret": "gunes"},
            {"s": "{{Finally, wait for them to grow!}} Son olarak büyümelerini bekle.", "kapa": ["t-4", "sula"], "ac": ["filiz", "t-5"], "vurgu": ["filiz"], "isaret": "filiz"},
            {"s": "Akılda kalsın: Bitkiye su, ışık ve zaman gerek.", "kapa": ["t-5", "filiz"], "ac": ["agac"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 4],
         "ara": {"sonra": 3, "soru": "Toprağın altına ne koyduk? Dokun.", "hedef": "tohum", "dokun": ["tohum", "sula", "gunes"], "gizle": ["t-4"]},
         "sor": {"soru": "Çukuru kazdın. Hemen sonra ne yaparsın?", "secenekler": ["{{Wait for them to grow.}}", "{{Put the seeds in the hole.}}"], "dogru": 1, "ipucu": "O çukuru neden kazmıştın?"}},
        {"baslik": "Boş şişe yola çıkıyor", "sahne": YOL, "adimlar": [
            {"s": "Ali'nin elinde boş bir cam şişe var. Bu şişe de yolculuğa çıkacak.", "ac": ["ali"], "vurgu": ["ali"], "isaret": "ali"},
            {"s": "{{First, throw the waste in the recycling bins.}} Önce atığı geri dönüşüm kutusuna at.", "kapa": ["ali"], "ac": ["k-at", "e-k-at", "t-1"], "vurgu": ["k-at"], "isaret": "k-at"},
            {"s": "{{Then, they collect the waste.}} Sonra atıkları topluyorlar.", "kapa": ["t-1"], "ac": ["k-top", "e-k-top", "o1", "t-2"], "vurgu": ["k-top"], "isaret": "k-top"},
            {"s": "{{Next, it goes to a recycling facility.}} Ardından geri dönüşüm tesisine gidiyor.", "kapa": ["t-2"], "ac": ["k-tes", "e-k-tes", "o2", "t-3"], "isaret": "k-tes"},
            {"s": "Baştan söyleyelim: {{throw}}, atmak. {{collect}}, toplamak. {{recycling facility}}, geri dönüşüm tesisi.", "kapa": ["t-3"], "vurgu": ["k-at", "k-top", "k-tes"], "isaret": "k-at"},
            {"s": "Akılda kalsın: Şişenin yolu burada bitmiyor.", "kapa": ["e-k-at", "e-k-top", "e-k-tes"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Atıkları kim topluyor? Dokun.", "hedef": "k-top", "dokun": ["k-at", "k-top", "k-tes"], "gizle": ["t-3"]},
         "sor": {"soru": "Kutular doldu, kamyon geldi. {{They ____ the waste.}} Hangisi gelir?", "secenekler": ["{{collect}}", "{{throw}}"], "dogru": 0, "ipucu": "Kamyon atığı bırakıyor mu, alıyor mu?"}},
        {"baslik": "Tesiste neler oluyor?", "sahne": TES, "adimlar": [
            {"s": "Tesisteyiz. Bantta plastik, cam ve metal karışık duruyor.", "vurgu": ["bant0"], "isaret": "bant0"},
            {"s": "{{They sort plastic, glass and metal.}} Plastiği, camı ve metali ayırıyorlar.", "ac": ["kutular", "o1", "t-1"], "vurgu": ["kutular"], "isaret": "kutular"},
            {"s": "{{After that, they remanufacture them.}} Ondan sonra bu malzemeleri yeniden üretime sokuyorlar.", "kapa": ["t-1"], "ac": ["makine", "o2", "t-2"], "vurgu": ["makine"], "isaret": "makine"},
            {"s": "{{Finally, they make new products.}} Son olarak yeni ürünler yapıyorlar.", "kapa": ["t-2"], "ac": ["urun", "o3", "t-3"], "vurgu": ["urun"], "isaret": "urun"},
            {"s": "Ali'nin eski şişesi şimdi yepyeni bir şişe oldu!", "kapa": ["t-3"], "vurgu": ["urun"], "isaret": "urun"},
            {"s": "Akılda kalsın: Sıra sözlerini dinle, işin yolunu bul.", "kapa": ["kutular", "makine", "urun", "o1", "o2", "o3"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "Malzemeleri türüne göre nereye ayırdılar? Dokun.", "hedef": "kutular", "dokun": ["kutular", "makine", "urun"], "gizle": ["t-3"]},
         "sor": {"soru": "Cam, plastik ve metal karışık geldi. Önce ne yapılır?", "secenekler": ["{{make new products}}", "{{sort}}"], "dogru": 1, "ipucu": "Karışık malzeme makineye böyle girebilir mi?"}},
    ],
    "kartlar": {
        "choose the seeds": {"bolum": 0, "kadar": 1, "vurgu": ["tohum"], "klip": [0, 2]},
        "dig a hole": {"bolum": 1, "kadar": 0, "vurgu": ["cukur"], "klip": [0, 1]},
        "water the seeds": {"bolum": 1, "kadar": 2, "vurgu": ["sula"], "klip": [1, 3]},
        "grow": {"bolum": 1, "kadar": 4, "vurgu": ["filiz"], "klip": [3, 5]},
        "throw, collect": {"bolum": 2, "kadar": 2, "vurgu": ["k-at", "k-top"], "klip": [1, 3]},
        "sort": {"bolum": 3, "kadar": 1, "vurgu": ["kutular"], "klip": [0, 2]},
        "make new products": {"bolum": 3, "kadar": 3, "vurgu": ["urun"], "klip": [2, 4]},
    },
}
