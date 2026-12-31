# Teknoloji ve Tasarım 2. dönem u8k2 — Alanlar Birlikte Çalışınca · İzle verisi (31 Aralık 2026)
# Kaynak: MEB programı ünite 1444 (ürünü alan alan inceleme: su şişesi, telefon, otomobil). Ürün ayrıntıları ve sandalye örneği bizim; çizimler temsilî.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_steam.py")).items() if not k.startswith("__")})
bosluk = lambda x, y, w, h: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='#fff' fill-opacity='0'/>"

SIS = sahne("Su şişesinin arkasındaki alanlar",
    "<path d='M176,84 H224 V96 Q262,108 262,140 V258 Q262,268 252,268 H148 Q138,268 138,258 V140 Q138,108 176,96 Z' fill='#cfe9ff' fill-opacity='.55' stroke='#e8f3ff' stroke-width='4'/>"
    + g("su", "<path d='M142,132 H258 V256 Q258,264 250,264 H150 Q142,264 142,256 Z' fill='#5ab4f0' fill-opacity='.8'/>" + "".join(f"<path d='M142,{y} h13' stroke='#fff' stroke-width='3'/>" for y in (150, 172, 194, 216, 238)))
    + g("kapak", f"<rect x='172' y='62' width='56' height='24' rx='5' fill='#4f7cff' stroke='{KOYU}' stroke-width='2'/>" + "".join(f"<path d='M{x},64 V84' stroke='#24509a' stroke-width='2.4'/>" for x in range(181, 226, 9)), gizli=False)
    + g("kabart", "".join(f"<path d='M140,{y} Q200,{y + 11} 260,{y}' stroke='#fff' stroke-width='6' fill='none'/>" for y in (222, 238, 254)) + bosluk(138, 214, 124, 52), gizli=False)
    + g("etiket", f"<rect x='139' y='146' width='122' height='56' fill='#f3f6ff' stroke='{KOYU}' stroke-width='1.6'/>", gizli=False)
    + g("renkli", f"<rect x='139' y='146' width='122' height='56' fill='#e0609a' stroke='{KOYU}' stroke-width='1.6'/><path d='M139,190 q15,-14 30,0 t30,0 t30,0 t32,0 V202 H139 Z' fill='#ffd166'/>" + koy(damla_("#fff"), 200, 176, .95))
    + g("olc", ok(284, 196, 284, 136, "#8fe0b0", 5) + ok(284, 200, 284, 260, "#8fe0b0", 5) + T(326, 203, "ne kadar?", 15, "#8fe0b0"))
    + g("kalip", ok(96, 122, 130, 122, "#d9c8ff", 6) + ok(304, 122, 270, 122, "#d9c8ff", 6) + koy(dizustu(), 0, 0, .01))
    + "".join(g("r-" + i, rozet(a, x, y, 1.15)) for i, a, x, y in (("b", "bilim", 60, 78), ("m", "mühendislik", 62, 226), ("s", "matematik", 60, 152), ("t", "teknoloji", 340, 82), ("a", "sanat", 338, 160)))
    + bant("BASİT GÖRÜNEN ŞİŞE"), yer=300, gok="#24406e")

simge4 = "".join(f"<rect x='{x}' y='{y}' width='30' height='30' rx='8' fill='{r}'/>" for x, y, r in ((92, 82, "#e0565b"), (130, 82, "#2f9e6e"), (92, 120, "#ffd166"), (130, 120, "#8a63e0"))) + "<path d='M107,106 c-8,-7 -8,-15 -2,-15 l2,3 l2,-3 c6,0 6,8 -2,15 Z M139,92 v10 l10,-5 Z' fill='#fff'/><path d='M100,135 h14 M100,141 h9' stroke='#24305a' stroke-width='3'/><circle cx='145' cy='135' r='7' fill='none' stroke='#fff' stroke-width='3'/>"
TEL = sahne("Telefonun içi", f"<rect x='76' y='50' width='100' height='212' rx='16' fill='#141a33' stroke='#c9d3f2' stroke-width='4'/><rect x='84' y='66' width='84' height='176' rx='4' fill='#cfe6ff'/>"
    + g("simgeler", simge4 + bosluk(86, 74, 80, 84), gizli=False, tik=True)
    + g("foto", f"<rect x='90' y='166' width='72' height='66' rx='4' fill='#7fb8e6'/><circle cx='146' cy='182' r='8' fill='#ffd166'/><path d='M90,232 L114,196 L130,214 L142,202 L162,232 Z' fill='#3f9b52'/>")
    + g("kareler", "".join(f"<path d='M{x},166 V232' stroke='#fff' stroke-width='1.4'/>" for x in range(99, 162, 9)) + "".join(f"<path d='M90,{y} H162' stroke='#fff' stroke-width='1.4'/>" for y in range(175, 232, 9)))
    + g("parmak", koy("<path d='M-10,42 V0 a10,10 0 0 1 20,0 V42 Z' fill='#f1c9a0' stroke='#1b2340' stroke-width='2'/><path d='M-5,-1 a5,6 0 0 1 10,0 v4 h-10 Z' fill='#ffe3cc'/>", 122, 182, 1.3) + "<g fill='none' stroke='#ffd166' stroke-width='4'><circle cx='122' cy='178' r='24'/><circle cx='122' cy='178' r='34' stroke-opacity='.6'/></g>")
    + f"<rect x='226' y='50' width='100' height='212' rx='16' fill='#3d4660' stroke='#c9d3f2' stroke-width='4'/>"
    + g("kamera", f"<circle cx='256' cy='82' r='18' fill='#1b2340' stroke='#dfe6f5' stroke-width='4'/><circle cx='256' cy='82' r='7' fill='#5aa9ff'/>", gizli=False, tik=True)
    + g("pil", f"<rect x='242' y='128' width='68' height='110' rx='8' fill='#2f9e6e' stroke='#dfe6f5' stroke-width='3'/>" + koy(simsek(), 276, 184, 1.2), gizli=False, tik=True) + f"<rect x='288' y='68' width='26' height='40' rx='4' fill='#8a63e0' stroke='#dfe6f5' stroke-width='2'/><path d='M294,78 h14 M294,86 h14 M294,94 h14' stroke='#dfe6f5' stroke-width='2'/>"
    + lbl("e-on", 126, 282, ["ön yüz"], 14, "#fff") + lbl("e-ic", 276, 282, ["içi"], 14, "#fff")
    + "".join(g("r-" + i, rozet(a, x, y, .95, boy=12)) for i, a, x, y in (("b", "bilim", 38, 176), ("s", "matematik", 38, 240), ("a", "sanat", 38, 100), ("m", "mühendislik", 362, 120)))
    + bant("CEPTEKİ KÜÇÜK KUTU"), yer=300, gok="#24406e")

hava = lambda y, d: "".join(f"<path class='iz-akis' d='{x}' stroke='#d9f0ff' stroke-width='5' fill='none' stroke-linecap='round'/>" for x in d)
OTO = sahne("Otomobil tasarlanıyor", "<rect y='232' width='400' height='68' fill='#5c677d'/><path d='M0,284 H400' stroke='#fff' stroke-width='4' stroke-dasharray='26 18'/>"
    + g("ekip", "".join(koy(kisi(0, 0, ALAN[a]) if i % 2 else kadin(ALAN[a]), 60 + 68 * i, 226, 1.7) for i, a in enumerate(ALAN)))
    + g("kutu", koy(otokutu(), 106, 222, 1.35) + bosluk(34, 148, 146, 88), tik=True) + g("yuvar", koy(otoyuvar(), 296, 222, 1.35) + bosluk(214, 154, 166, 82), tik=True)
    + g("havak", "<path d='M4,130 H22 M4,156 H26 M4,182 H22' stroke='#d9f0ff' stroke-width='5' stroke-linecap='round'/>" + ok(40, 178, 14, 160, "#ff7b54", 5) + ok(62, 146, 38, 124, "#ff7b54", 5) + ok(70, 134, 66, 104, "#ff7b54", 5))
    + g("havay", hava(0, ("M196,150 Q250,136 292,142 T392,186", "M196,128 Q256,112 306,122 T394,158")))
    + g("olcu", koy(cetvel(), 296, 84, 1.7) + koy(simsek(), 344, 86, 1) + ok(364, 74, 364, 98, "#8fe0b0", 5))
    + g("ici", koy(sandalye("#4f7cff"), 284, 206, .36) + koy(sandalye("#4f7cff"), 316, 206, .36) + koy(disli(11, SARI), 230, 204, .75) + "<path d='M252,206 h92' stroke='#ffd166' stroke-width='3'/>")
    + bant("OTOMOBİL EKİBİ"), yer=232, gok="#5b9bd5")

yerc = "<path d='M0,232 H400' stroke='#7a5a34' stroke-width='3'/>"
SAN = sahne("Üç sandalye", "<rect y='232' width='400' height='68' fill='#c9a26a'/>" + yerc
    + g("s1", koy(f"<g transform='rotate(-7)'>{sandalye(ayak=(0, 12))}</g>", 72, 234, 1.25) + bosluk(30, 116, 86, 122), tik=True) + g("salla", "<path d='M20,130 q-9,12 0,24 M116,130 q9,12 0,24' stroke='#fff' stroke-width='5' fill='none' stroke-linecap='round'/>")
    + g("s2", koy(sandalye(kirik=True), 178, 234, 1.25) + bosluk(140, 116, 80, 122), tik=True)
    + g("s3", koy(sandalye("#8d99a8"), 284, 234, 1.25) + bosluk(244, 116, 80, 122), tik=True)
    + g("k-1", rozet("matematik", 72, 84, 1)) + g("k-2", rozet("mühendislik", 178, 84, 1)) + g("k-3", rozet("sanat", 284, 84, 1))
    + "<g id='son' class='iz-gizli'><rect y='24' width='400' height='276' fill='#34588f'/><rect y='246' width='400' height='54' fill='#c9a26a'/>" + koy(sandalye(sus=True), 200, 250, 1.9) + "".join(rozet(a, x, y, 1) for a, x, y in (("bilim", 60, 74), ("teknoloji", 340, 74), ("mühendislik", 56, 158), ("sanat", 340, 158), ("matematik", 60, 238))) + "</g>"
    + bant("UNUTULAN ALAN"), yer=232, gok="#34588f", cim="#c9a26a")

IZLE = {
    "baslik": "Alanlar birlikte çalışınca ne olur?",
    "hap": [{"i": 0, "c": "Her ürünün arkasında {birden çok|yalnız bir} alan vardır."}, {"i": 4, "c": "Bütünleşik tasarımda alanlar {birlikte|ayrı ayrı} çalışır."}],
    "bolumler": [
        {"baslik": "Basit görünen şişe", "sahne": SIS, "adimlar": [
            {"s": "Bir su şişesi ne kadar basit görünür, değil mi? Bakalım arkasında kimler var.", "isaret": "kapak"},
            {"s": "Bilim, malzemeyi araştırır. Su geçirmeyen plastiği seçer.", "ac": ["r-b", "su"], "vurgu": ["r-b"], "isaret": "su"},
            {"s": "Mühendislik, şişeyi sağlamlaştırır. Şu kabartma çizgiler ezilmeyi zorlaştırır.", "ac": ["r-m"], "vurgu": ["kabart"], "isaret": "kabart"},
            {"s": "Matematik ölçer. Şişeye ne kadar su sığacağını hesaplar.", "ac": ["r-s", "olc"], "vurgu": ["olc"], "isaret": "r-s"},
            {"s": "Teknoloji, üretimi sağlar. Makineler plastiği kalıpta şişirip biçim verir.", "kapa": ["olc"], "ac": ["r-t", "kalip"], "vurgu": ["r-t"], "isaret": "kalip"},
            {"s": "Sanat da rengi ve etiketi seçer. Şişe artık göze hoş gelir.", "kapa": ["kalip"], "ac": ["r-a", "renkli"], "vurgu": ["renkli"], "isaret": "renkli"},
            {"s": "Akılda kalsın: Küçük bir üründe bile beş alanın emeği var.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 3, "soru": "Şişenin ezilmesini zorlaştıran yer neresi? Dokun.", "hedef": "kabart", "dokun": ["kabart", "kapak", "etiket"], "gizle": ["olc"]},
         "sor": {"soru": "Şişe yarım litre su alacak. Bunu hangi alan hesaplar?", "secenekler": ["Sanat", "Matematik"], "dogru": 1, "ipucu": "Ölçmekten söz eden cümleyi hatırla."}},
        {"baslik": "Cepteki küçük kutu", "sahne": TEL, "adimlar": [
            {"s": "Bir telefonun önüne ve içine bakalım.", "ac": ["e-on", "e-ic"], "isaret": "simgeler"},
            {"s": "Ekran, parmağının yaptığı küçücük elektrik değişimini fark eder. Bunu bilim keşfetti.", "ac": ["r-b", "parmak"], "vurgu": ["parmak"], "isaret": "parmak"},
            {"s": "Fotoğraf, minik renkli karelerden oluşur. Her karenin rengi bir sayıdır. Bu da matematik.", "kapa": ["parmak"], "ac": ["r-s", "foto", "kareler"], "vurgu": ["kareler"], "isaret": "foto"},
            {"s": "Pil, kamera ve öbür parçalar küçücük yere sığmalı. Bunu mühendis çözer.", "ac": ["r-m"], "vurgu": ["pil", "kamera"], "isaret": "pil"},
            {"s": "Renkler ve biçimler ise sanatın işidir. Telefonu kullanmak keyifli olur.", "ac": ["r-a"], "vurgu": ["r-a"], "isaret": "r-a"},
            {"s": "Akılda kalsın: Beş alan birleşti, ortaya bu teknoloji çıktı.", "kapa": ["r-b", "r-s", "r-m", "r-a"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Sanatın katkısı en çok nerede görünür? Dokun.", "hedef": "simgeler", "ad": "Ekrandaki simgeler", "ipucu": "Renklerden ve biçimlerden söz eden cümleyi hatırla."}},
        {"baslik": "Otomobil ekibi", "sahne": OTO, "adimlar": [
            {"s": "Bir ekip yeni bir otomobil tasarlıyor. Her alandan bir kişi var.", "ac": ["ekip"], "vurgu": ["ekip"], "isaret": "ekip"},
            {"s": "Çizer iki taslak hazırladı. Biri köşeli, öbürü yuvarlak hatlı.", "kapa": ["ekip"], "ac": ["kutu", "yuvar"], "vurgu": ["kutu", "yuvar"], "isaret": "kutu"},
            {"s": "Bilim insanı ikisine de rüzgâr üfledi. Hava, köşeli arabaya çarpıp dağıldı. Yuvarlak arabanın üstünden kolayca aktı.", "ac": ["havak", "havay"], "vurgu": ["havay"], "isaret": "yuvar"},
            {"s": "Matematikçi ölçtü. Havayı kolay yaran araba, daha az enerji harcıyor.", "kapa": ["havak"], "ac": ["olcu"], "vurgu": ["olcu"], "isaret": "olcu"},
            {"s": "Ama yuvarlak arabanın çatısı daha alçak! Mühendis koltukların ve motorun yerini yeniden düşündü.", "kapa": ["havay"], "ac": ["ici"], "vurgu": ["ici"], "isaret": "ici"},
            {"s": "Akılda kalsın: Ekip, kararları konuşarak alır.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Hava hangi arabaya çarpıp dağılıyor? Dokun.", "hedef": "kutu", "dokun": ["kutu", "yuvar"], "gizle": ["olcu", "havay"]},
         "sor": {"soru": "Yalnız çatının çizimi değişti. Bundan kim etkilendi?", "secenekler": ["Yalnız çizer", "Mühendis de etkilendi"], "dogru": 1, "ipucu": "Koltuklardan söz eden cümleyi hatırla."}},
        {"baslik": "Unutulan alan", "sahne": SAN, "adimlar": [
            {"s": "Üç kişi birer sandalye yaptı. Ama her biri bir alanı unuttu.", "ac": ["s1", "s2", "s3"], "vurgu": ["s1", "s2", "s3"], "isaret": "s2"},
            {"s": "Birinci sandalye sallanıyor. Ayaklar eşit ölçülmemiş. Matematik eksik.", "ac": ["salla", "k-1"], "vurgu": ["s1"], "isaret": "s1"},
            {"s": "İkincisinin ayağı kırıldı. Yük taşıyacak kadar sağlam değil. Mühendislik eksik.", "ac": ["k-2"], "vurgu": ["s2"], "isaret": "s2"},
            {"s": "Üçüncüsü düzgün ve sağlam. Ama kimse ona oturmak istemiyor. Sanat eksik.", "ac": ["k-3"], "vurgu": ["s3"], "isaret": "s3"},
            {"s": "Dördüncüsünü beş alan birlikte tasarladı. Buna bütünleşik tasarım denir.", "ac": ["son"], "vurgu": ["son"], "isaret": "son"},
            {"s": "Akılda kalsın: Unutulan alan, üründe kendini belli eder.", "kapa": ["son", "k-1", "k-2", "k-3", "salla"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Ayakları eşit olmayan hangisi? Dokun.", "hedef": "s1", "dokun": ["s1", "s2", "s3"], "gizle": ["salla", "k-1", "k-2", "k-3"]},
         "sor": {"soru": "Oyuncak sağlam, ölçüsü de tam. Ama kimse beğenmiyor. Hangi alan eksik?", "secenekler": ["Sanat", "Matematik"], "dogru": 0, "ipucu": "Üçüncü sandalyeyi hatırla."}},
    ],
    "kartlar": {
        "Ürüne Beş Gözle Bakmak": {"bolum": 0, "kadar": 6, "vurgu": ["renkli"], "klip": [0, 4]},
        "Telefondaki Alanlar": {"bolum": 1, "kadar": 5, "vurgu": ["simgeler"], "klip": [1, 5]},
        "Alanların Birbirini Etkilemesi": {"bolum": 2, "kadar": 5, "vurgu": ["ici"], "klip": [2, 5]},
        "Eksik Alan": {"bolum": 3, "kadar": 4, "vurgu": ["s1"], "klip": [1, 4]},
        "Bütünleşik Tasarım": {"bolum": 3, "kadar": 5, "vurgu": ["son"], "klip": [3, 6]},
    },
}
