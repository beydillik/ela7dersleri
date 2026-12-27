# Türkçe 2. dönem u4k7 — Problem-Çözüm Metin Yapısı · İzle verisi (kitap s. 52–56)
# Kaynak: s. 52 (yapı, ipucu ifadeler, grafik düzenleyici), s. 53 (Geleneksel Müziğimiz Susma Noktasında!), s. 54 (Büyük Deha Koca Sinan: deprem ve nem).
# Kitaptaki şemalar boştur; kutular metinlerin kendi cümlelerinden dolduruldu. Dere örneği bizimdir. Yapı kesiti temsilîdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sanat.py")).items() if not k.startswith("__")})

def kt(id_, x, y, w, h, renk, ic, tik=True, gizli=True): return g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='11' fill='{renk}' stroke='#fff' stroke-width='2'/>" + ic, tik=tik, gizli=gizli)
SEM = sahne("Problem-çözüm şeması", "<rect width='400' height='300' fill='#2c3a63'/>"
    + g("hat", "<path d='M200,126 V150 M72,166 V150 H328 V166 M200,150 V166' stroke='#ffd166' stroke-width='4' fill='none' stroke-linecap='round'/>")
    + kt("m-problem", 92, 50, 216, 76, "#a8404a", koy(kulaklik(), 134, 88, 1.05) + T(232, 84, "Gençler", 16) + T(232, 104, "türküleri unutuyor", 14))
    + kt("c-1", 12, 166, 120, 104, "#2f7a5a", koy(baglama(), 72, 212, .82) + T(72, 258, "yeni müzikle", 14)) + kt("c-2", 140, 166, 120, 104, "#2f7a5a", koy(okul(), 200, 236, .82) + T(200, 258, "okulda çalgı", 14))
    + kt("c-3", 268, 166, 120, 104, "#2f7a5a", koy(kitap("#ffd166"), 328, 232, 1.5) + T(328, 258, "hikâyesiyle", 14))
    + lbl("l-prob", 200, 44, ["problem"], 14, renk="#ffb3b3") + lbl("l-coz", 200, 288, ["çözümler"], 14, renk="#8ff0c0") + bant("BİR MÜZİK METNİ"))

def soz(id_, x, y, s, renk, w=112): return g(id_, f"<rect x='{x - w / 2}' y='{y - 20}' width='{w}' height='32' rx='16' fill='{renk}' stroke='#fff' stroke-width='2'/>" + T(x, y + 2, s, 16), tik=True)
IPU = sahne("İpucu sözler", "<rect width='400' height='300' fill='#34466f'/>" + g("belge", koy(kagit(), 200, 124, 5) + koy(buyutec(), 232, 140, 1.8), gizli=False)
    + soz("w-engel", 72, 86, "engel", "#b8434e") + soz("w-guc", 72, 126, "güçlük", "#b8434e") + soz("w-maal", 72, 166, "maalesef", "#b8434e")
    + soz("w-cunku", 200, 86, "çünkü", "#a8761a") + soz("w-dolayi", 200, 126, "bu nedenle", "#a8761a") + soz("w-care", 328, 86, "çare", "#2f7a5a") + soz("w-oneri", 328, 126, "öneri", "#2f7a5a") + soz("w-cozum", 328, 166, "çözüm", "#2f7a5a")
    + lbl("l-1", 72, 56, ["problem"], 15, renk="#ffb3b3") + lbl("l-2", 200, 56, ["sebep bağı"], 15, renk="#ffd166") + lbl("l-3", 328, 56, ["çözüm yolu"], 15, renk="#8ff0c0")
    + g("ornek", "<rect x='30' y='196' width='340' height='68' rx='10' fill='#fff'/>" + T(200, 224, "Maalesef dere kirlendi.", 17, "#a8303c") + T(200, 250, "Çare, çöpleri toplamak.", 17, "#1f6a48")) + bant("İPUCU SÖZLER"))

def yapi(x, y): return koy(minare(96), x - 74, y) + koy(minare(96), x + 74, y) + koy(camigovde(), x, y, .72) + koy(kubbe(), x, y - 47, .72)
tas = "".join(f"<rect x='{x}' y='{y}' width='30' height='17' fill='#cfc3a4' stroke='{KOYU}'/>" for y in (0, 21, 42) for x in ((-52, -17, 18) if y != 21 else (-35, 0)))
DEP = sahne("Derin temel ve kurşun", "<rect width='400' height='300' fill='#7fb3e0'/>" + g("toprak", "<rect y='150' width='400' height='62' fill='#b58a5a'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='3' fill='#8a6238'/>" for x, y in ((20, 170), (52, 190), (90, 166), (300, 172), (340, 192), (376, 168), (270, 196))), gizli=False, tik=True)
    + g("kaya", "<path d='M0,212 L40,204 L90,214 L150,206 L210,214 L270,205 L330,214 L400,206 V300 H0 Z' fill='#6b7285' stroke='#1b2340' stroke-width='2'/><path d='M40,240 l30,-8 l24,12 M150,262 l34,-10 l20,12 M290,244 l36,-8 l22,14' stroke='#4a5064' stroke-width='3' fill='none'/>", gizli=False, tik=True)
    + g("temel", "".join(f"<rect x='{x}' y='150' width='20' height='90' fill='#efe6cf' stroke='{KOYU}' stroke-width='1.5'/>" for x in (90, 140, 190)) + ok(100, 170, 100, 232, "#e0565b") + ok(200, 170, 200, 232, "#e0565b"))
    + g("yapi", yapi(150, 152), gizli=False, tik=True) + g("sars", "<path d='M34,140 q-10,-8 0,-16 q10,-8 0,-16 M20,140 q-10,-8 0,-16 q10,-8 0,-16 M254,140 q10,-8 0,-16 q-10,-8 0,-16 M268,140 q10,-8 0,-16 q-10,-8 0,-16' stroke='#e0565b' stroke-width='4' fill='none' stroke-linecap='round'/>")
    + g("kursun", f"<circle cx='330' cy='96' r='60' fill='#5f6b80' stroke='{SARI}' stroke-width='4'/>" + koy(f"<rect x='-56' y='-4' width='108' height='67' fill='#8fa0bd'/>" + tas, 331, 66, .84))
    + g("yay", "<path d='M282,184 q8,-14 16,0 t16,0 t16,0 t16,0 t16,0 t16,0' stroke='#ffd166' stroke-width='6' fill='none' stroke-linecap='round'/>")
    + lbl("l-toprak", 340, 184, ["gevşek toprak"], 14) + lbl("l-kaya", 300, 244, ["sağlam kaya"], 14) + lbl("l-kursun", 330, 52, ["kurşun"], 14, renk="#ffd166") + bant("BİRİNCİ SORUN"))

damla = lambda x, y: f"<path d='M{x},{y - 9} Q{x + 8},{y + 2} {x},{y + 6} Q{x - 8},{y + 2} {x},{y - 9} Z' fill='#4fb4f5' stroke='{KOYU}' stroke-width='.8'/>"
NEM = sahne("Dehliz nemi dışarı atar", "<rect width='400' height='300' fill='#7fb3e0'/><rect y='168' width='400' height='132' fill='#a07a4e'/>" + "<g id='su'><path d='M0,276 q25,-9 50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 V300 H0 Z' fill='#3f8fd6'/></g>"
    + g("yapi", koy(camigovde(), 200, 170, .95) + koy(minare(100), 102, 170) + koy(minare(100), 298, 170), gizli=False) + g("kubbe", koy(kubbe(), 200, 107, .95), gizli=False, tik=True) + g("kapi", f"<path d='M186,170 V141 Q200,126 214,141 V170 Z' fill='#6b4a2b' stroke='{KOYU}' stroke-width='1.5'/>", gizli=False, tik=True)
    + g("temel", "".join(f"<rect x='{x}' y='170' width='24' height='52' fill='#efe6cf' stroke='{KOYU}' stroke-width='1.5'/>" for x in (126, 188, 250)), gizli=False)
    + g("dehliz", f"<path d='M112,226 H350 Q366,226 366,206 V160' stroke='#24304f' stroke-width='22' fill='none'/><path d='M112,226 H350 Q366,226 366,206 V160' stroke='#cfe0f5' stroke-width='15' fill='none'/>", tik=True)
    + g("damlalar", "".join(damla(x, y) for x, y in ((120, 214), (160, 200), (180, 216), (220, 204), (242, 218), (284, 206), (138, 246), (206, 248), (268, 250))))
    + g("hava", ok(130, 226, 200, 226, "#2a7fd0") + ok(230, 226, 310, 226, "#2a7fd0") + ok(366, 206, 366, 134, "#2a7fd0"))
    + lbl("l-dehliz", 60, 230, ["dehliz"], 15, renk="#ffd166") + g("sema", "<rect width='400' height='300' fill='#24305a' fill-opacity='.93'/><path d='M200,138 V172' stroke='#ffd166' stroke-width='5'/><rect x='90' y='70' width='220' height='68' rx='12' fill='#a8404a' stroke='#fff' stroke-width='2'/><rect x='90' y='172' width='220' height='68' rx='12' fill='#2f7a5a' stroke='#fff' stroke-width='2'/>" + T(200, 97, "Problem", 14, "#ffd0d0") + T(200, 122, "su ve nem", 19) + T(200, 199, "Çözüm", 14, "#b8f5d6") + T(200, 224, "dehliz", 19)) + bant("İKİNCİ SORUN"))

IZLE = {
    "baslik": "Sorundan çözüme",
    "hap": [{"i": 0, "c": "Metin önce {sorunu|sonucu}, sonra çözüm yollarını anlatır."},
            {"i": 4, "c": "Derin temel ve yumuşak kurşun, {depreme|neme} karşı çözümdü."}],
    "bolumler": [
        {"baslik": "Metnin iskeleti", "sahne": SEM, "adimlar": [
            {"s": "Bazı metinler önce bir sorunu anlatır, sonra çözüm yollarını sıralar.", "isaret": "t-bas"},
            {"s": "Kitaptaki müzik metnine bakalım. Sorun şu: Gençler türküleri unutuyor.", "ac": ["m-problem", "l-prob"], "vurgu": ["m-problem"], "isaret": "m-problem"},
            {"s": "Birinci çözüm, türküleri yeni müzikle buluşturmak.", "ac": ["hat", "c-1", "l-coz"], "vurgu": ["c-1"], "isaret": "c-1"},
            {"s": "İkinci çözüm, okullarda bağlama ve ney gibi çalgılara daha çok yer vermek.", "ac": ["c-2"], "vurgu": ["c-2"], "isaret": "c-2"},
            {"s": "Üçüncü çözüm, türkülerin hikâyelerini gençlere anlatmak.", "ac": ["c-3"], "vurgu": ["c-3"], "isaret": "c-3"},
            {"s": "Akılda kalsın: Bir sorunun birden çok çözümü olabilir.", "kapa": ["hat", "c-1", "c-2", "c-3", "l-prob", "l-coz"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 5],
         "ara": {"sonra": 3, "soru": "Hangi kutu bir sorunu anlatıyor? Dokun.", "hedef": "m-problem", "dokun": ["m-problem", "c-1", "c-2"]},
         "sor": {"soru": "Türkülerin hikâyelerini gençlere anlatmak, bu metinde nedir?", "secenekler": ["Bir çözüm yolu", "Sorunun kendisi"], "dogru": 0, "ipucu": "Hikâyelerden söz eden cümleyi hatırla."}},
        {"baslik": "İpucu sözler", "sahne": IPU, "adimlar": [
            {"s": "Bir metinde sorunun yerini nasıl buluruz? İpucu sözlere bakarız.", "vurgu": ["belge"], "isaret": "belge"},
            {"s": "Engel, güçlük, maalesef. Bu sözler bir sorunu haber verir.", "kapa": ["belge"], "ac": ["w-engel", "w-guc", "w-maal", "l-1"], "vurgu": ["w-engel", "w-guc", "w-maal"], "isaret": "w-guc"},
            {"s": "Çünkü, bu nedenle. Bu sözler sorunu sebebine bağlar.", "ac": ["w-cunku", "w-dolayi", "l-2"], "vurgu": ["w-cunku", "w-dolayi"], "isaret": "w-dolayi"},
            {"s": "Çare, öneri, çözüm. Bunlardan sonra bir çözüm yolu gelir.", "ac": ["w-care", "w-oneri", "w-cozum", "l-3"], "vurgu": ["w-care", "w-oneri", "w-cozum"], "isaret": "w-oneri"},
            {"s": "Bir örnek okuyalım: Maalesef dere kirlendi. Çare, çöpleri toplamak.", "ac": ["ornek"], "vurgu": ["ornek"], "isaret": "ornek"},
            {"s": "Akılda kalsın: İpucu sözü bulunca ardından geleni dikkatle oku.", "kapa": ["l-1", "l-2", "l-3", "ornek"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 3, "soru": "Bir çözüm yolunu hangisi haber verir? Dokun.", "hedef": "w-care", "dokun": ["w-engel", "w-cunku", "w-care"]},
         "sor": {"soru": "Metinde maalesef sözünü gördün. Ardından ne gelir?", "secenekler": ["Bir çözüm", "Bir sorun"], "dogru": 1, "ipucu": "Engel ve güçlük sözlerinden söz eden cümleyi hatırla."}},
        {"baslik": "Sinan ve deprem", "sahne": DEP, "adimlar": [
            {"s": "Mimar Sinan'ın da büyük bir sorunu vardı. Yaptığı birçok eser deprem kuşağındaydı.", "ac": ["sars"], "vurgu": ["yapi"], "isaret": "yapi"},
            {"s": "Üstteki toprak gevşekti. Koca yapının yükü burada kalmamalıydı.", "kapa": ["sars"], "ac": ["l-toprak"], "vurgu": ["toprak"], "isaret": "toprak"},
            {"s": "Sinan, temelleri derin kazdırdı. Yükü alttaki sağlam kayalara aktardı.", "ac": ["temel", "l-kaya"], "vurgu": ["kaya"], "isaret": "kaya"},
            {"s": "Sonra taşların arasına yumuşak kurşun döktürdü.", "ac": ["kursun", "l-kursun"], "vurgu": ["kursun"], "isaret": "kursun"},
            {"s": "Böylece yapı, deprem anında bir yay gibi esnedi.", "ac": ["yay", "sars"], "vurgu": ["yay"], "isaret": "yay"},
            {"s": "Akılda kalsın: Sinan önce zemini, rüzgârı ve iklimi incelerdi.", "kapa": ["yay", "sars", "l-kursun"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Yapının yükünü şimdi ne taşıyor? Dokun.", "hedef": "kaya", "dokun": ["yapi", "toprak", "kaya"]},
         "sor": {"soru": "Taşların arasındaki kurşun ne işe yaradı?", "secenekler": ["Yapı depremde esneyebildi", "Yapı dışarıdan parlak göründü"], "dogru": 0, "ipucu": "Kurşundan hemen sonraki cümleyi hatırla."}},
        {"baslik": "Sinan'ın gizli düşmanı", "sahne": NEM, "adimlar": [
            {"s": "İkinci sorun toprağın altındaydı: yer altı suları ve nem.", "ac": ["damlalar"], "vurgu": ["damlalar"], "isaret": "damlalar"},
            {"s": "Nem, temelleri kimse fark etmeden çürütüyordu.", "vurgu": ["temel"], "isaret": "temel"},
            {"s": "Sinan, yapının altına gizli hava kanalları yaptırdı. Bu kanalların adı dehliz.", "ac": ["dehliz", "l-dehliz"], "vurgu": ["dehliz"], "isaret": "dehliz"},
            {"s": "Nemli hava dehlizden dışarı çıktı. Temeller hep kuru kaldı.", "kapa": ["damlalar"], "ac": ["hava"], "vurgu": ["hava"], "isaret": "hava"},
            {"s": "Şimdi şemamızı dolduralım. Problem, su ve nem. Çözüm, dehliz.", "ac": ["sema"], "vurgu": ["sema"], "isaret": "sema"},
            {"s": "Akılda kalsın: Şema, önemli bilgileri bir bakışta gösterir.", "kapa": ["sema", "hava"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Nemli hava nereden dışarı çıkar? Dokun.", "hedef": "dehliz", "dokun": ["kubbe", "kapi", "dehliz"], "gizle": ["hava"]},
         "sor": {"soru": "Dehliz hangi soruna çözümdü?", "secenekler": ["Şiddetli rüzgâra", "Yer altı suyuna ve neme"], "dogru": 1, "ipucu": "Temelleri çürüten şeyden söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Problem-Çözüm Yapısı": {"bolum": 0, "kadar": 5, "vurgu": ["m-problem"], "klip": [0, 3]},
        "Sorunu Haber Veren Sözler": {"bolum": 1, "kadar": 2, "vurgu": ["w-engel", "w-guc", "w-maal"], "klip": [0, 1]},
        "Çözümü Haber Veren Sözler": {"bolum": 1, "kadar": 4, "vurgu": ["w-care", "w-oneri", "w-cozum"], "klip": [3, 5]},
        "Sorunun Sebebi": {"bolum": 1, "kadar": 3, "vurgu": ["w-cunku", "w-dolayi"], "klip": [1, 2]},
        "Problem-Çözüm Şeması": {"bolum": 3, "kadar": 5, "vurgu": ["sema"], "klip": [4, 5]},
        "Depreme Karşı Çözüm": {"bolum": 2, "kadar": 4, "vurgu": ["kursun"], "klip": [2, 4]},
        "Neme Karşı Çözüm": {"bolum": 3, "kadar": 4, "vurgu": ["dehliz"], "klip": [1, 3]},
    },
}
