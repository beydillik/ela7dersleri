# Din Kültürü 2. dönem u4k5 — Hicret · İzle verisi (kitap s. 134–136)
# Kaynak: s. 134 (tanım, kafileler, müşriklerin engeli, Darünnedve), s. 135 (emanetler, Sevr Mağarası, Kuba, Ranuna, karşılama; Darünnedve bilgi kutusu), s. 136 (sebepler ve sonuçlar).
# "Öldürülmesine karar verdiler" → "ona zarar vermeye karar verdiler" (yaş için yumuşatıldı). Haritalar şematik, ölçeksiz; yolcular çizilmez, yalnız yol çizgisi ve yüklü develer var.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_mekke.py")).items() if not k.startswith("__")})
ZEMIN = "<path d='M0,0 H62 Q84,70 58,130 Q86,210 70,300 H0 Z' fill='#2b5d8e' stroke='#7e6f48' stroke-width='1.5'/>" + "".join(f"<path d='M{x - 16},{y} L{x},{y - 18} L{x + 14},{y} Z' fill='#bda06a' stroke='#8a6d3f'/>" for x, y in ((120, 120), (352, 176), (326, 268), (286, 52), (114, 200)))
def hrt(ad, ic): return f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='{ad}'><rect width='400' height='300' fill='#dcc58f'/>{ZEMIN}{ic}</svg>"
def med(x, y, k=.8): return koy(tasev("#f4ecd4"), x - 20, y, k) + koy(tasev("#e8cfa0"), x + 16, y - 4, k) + koy(hurma(), x + 44 * k + 4, y + 3, k)
NED = hrt("Mekke ve Medine", g("mekke", koy(kabe(), 226, 270, .85), gizli=False, tik=True, alan=(182, 206, 84, 70)) + g("medine", med(206, 92), gizli=False, tik=True, alan=(158, 44, 104, 54)) + e("mekke", 226, 291, "Mekke", 16) + e("medine", 206, 114, "Medine", 16)
    + g("baski", koy(bulut("#7d4a4a"), 226, 206, 1.4)) + g("sebep", plaka(330, 196, "baskı", 112, "#ff9f9f", 15) + plaka(330, 226, "tehlike", 112, "#ff9f9f", 15) + plaka(330, 256, "ibadete engel", 124, "#ff9f9f", 15)) + g("davet", koy(balon("#fff", T(0, -17, "Gelin!", 14, KOYU)), 300, 92, 1.4)) + g("yil", koy(yaprak("622", "yılı"), 336, 196, 1.3))
    + "<path id='y-yol' d='M226,196 Q140,190 190,160' fill='none' stroke='none'/>" + ize("rota", "M226,200 Q146,170 192,124") + nesne("kafile", 226, 196, koy(kafile(), 0, 0, .72)) + g("gvn", koy(tikli(0, 0, 14), 146, 74)) + kuzey(366, 58) + bant("NEDEN GÖÇ ETTİLER?"))

EMA = sahne("Darünnedve ve emanetler", g("kabe", koy(kabe(), 200, 256, 1.1), gizli=False, alan=(160, 182, 82, 76)) + g("darun", koy(buyukev(), 78, 256, 1.1), gizli=False, alan=(12, 184, 132, 74)) + g("ev", koy(tasev("#f0dcae", True), 326, 256, 1.75), gizli=False, alan=(276, 172, 100, 86)) + e("darun", 78, 280, "Darünnedve", 15) + e("ev", 326, 280, "evi", 15)
    + g("toplanti", halk(78, 264, 5, .95, 25)) + g("konu", plaka(110, 66, "siyaset, hukuk, yönetim", 196, SARI, 14)) + g("kotu", koy(bulut("#7d4a4a"), 78, 160, 1.3)) + g("vahiy", koy(isinlar(22, 34, 14), 326, 116) + koy(kitap("#2f9e6e"), 326, 128, 1.2))
    + g("emanet", koy(emanet(), 288, 156, 1.25) + koy(emanet(), 356, 156, 1.05) + koy(emanet(), 322, 116, .95)) + g("ali", plaka(322, 74, "Hz. Ali", 104, SARI, 16) + ok(322, 84, 322, 98, SARI, 4))
    + g("uyku", halk(326, 262, 4, .9, 34) + T(250, 200, "z", 18, "#fff") + T(262, 184, "z", 22, "#fff") + T(278, 164, "z", 26, "#fff")) + "<g id='gece' class='iz-gizli'><rect width='400' height='300' fill='#0b1230' fill-opacity='.45'/>" + koy(ay(), 200, 78, .9) + yildiz(((60, 60, 1.8), (140, 50, 1.5), (260, 56, 1.8), (380, 60, 1.6))) + "</g>"
    + bant("EMANETLER"), yer=246, gok="#6d86b5", cim="#c9a56b")

SEV = hrt("Sevr Mağarası yolu", g("mekke", koy(kabe(), 236, 200, .85), gizli=False, tik=True, alan=(196, 138, 78, 66)) + g("medine", med(206, 82), gizli=False, tik=True, alan=(158, 34, 104, 54)) + g("sevr", koy(dag(84, 52, "#8f7048"), 140, 282) + koy(magara(), 140, 278, .62), gizli=False, tik=True, alan=(98, 228, 84, 56))
    + e("mekke", 296, 192, "Mekke", 16) + e("medine", 206, 104, "Medine", 16) + e("sevr", 232, 280, "Sevr Mağarası", 16)
    + ize("beklenen", "M236,136 Q250,122 226,108", "#ff9f9f", 4) + ize("rota", "M220,204 Q190,216 158,240") + g("saskin", koy(balon("#fff", T(0, -14, "?", 22, KOYU)), 326, 154, 1.3)) + kuzey(366, 58)
    + "<g id='yakin' class='iz-gizli'><rect width='400' height='300' fill='#33406e'/><rect y='246' width='400' height='54' fill='#c9a56b'/>" + koy(dag(380, 214, "#8f7048"), 200, 262) + koy(magara(), 200, 258, 2.7) + "</g>"
    + g("izler", "".join(ayakizi(x, y, 1.7, d) for x, y, d in ((30, 288, 70), (64, 282, 74), (98, 286, 78), (290, 288, -74), (326, 283, -70), (362, 287, -66))))
    + g("soz", f"<path d='M96,52 H304 Q312,52 312,60 V104 Q312,112 304,112 H216 L200,134 L188,112 H96 Q88,112 88,104 V60 Q88,52 96,52 Z' fill='#fff' stroke='{KOYU}' stroke-width='1.6'/>" + T(200, 77, "Üzülme, çünkü", 17, KOYU) + T(200, 99, "Allah bizimle beraber.", 17, KOYU))
    + ize("cikis", "M118,232 Q92,170 122,118 T182,92") + bant("SEVR MAĞARASI"))

VAR = hrt("Kuba, Ranuna ve Medine", g("kuba", koy("<rect x='-28' y='-26' width='56' height='26' fill='#f1ead8' stroke='#1b2340' stroke-width='1.3'/><path d='M-8,0 V-14 Q0,-22 8,-14 V0 Z' fill='#6b4a2b'/><path d='M-31,-26 H31' stroke='#c98f4a' stroke-width='5'/>", 130, 256, 1.05) + koy(hurma(), 88, 260, .8), gizli=False, tik=True, alan=(74, 206, 98, 54))
    + g("ranuna", "<ellipse cx='226' cy='176' rx='48' ry='20' fill='#a9c27a' stroke='#7c8f4e' stroke-width='2'/>" + koy(hurma(), 200, 180, .7) + koy(hurma(), 252, 180, .7), gizli=False, tik=True, alan=(178, 140, 98, 58)) + g("medine", med(306, 104, 1), gizli=False, tik=True, alan=(248, 50, 116, 58))
    + e("kuba", 128, 280, "Kuba", 16) + e("ranuna", 248, 214, "Ranuna Vadisi", 15) + e("medine", 306, 126, "Medine", 16) + g("sekiz", plaka(296, 268, "8 günlük yol", 126, SARI, 15)) + ize("r0", "M212,298 Q204,270 168,254", SARI, 5) + ize("r1", "M152,226 Q166,196 184,186") + ize("r2", "M264,162 Q288,156 294,136")
    + g("mescit", koy(tikli(0, 0, 11), 104, 216)) + g("cuma", plaka(116, 160, "ilk cuma", 96, SARI, 15)) + g("sevinc", koy(isinlar(44, 58, 18), 306, 82) + koy(balon("#fff", "<path d='M-6,-14 V-27 L8,-30 V-17' stroke='#1b2340' stroke-width='2.4' fill='none'/><circle cx='-9' cy='-14' r='3.4' fill='#1b2340'/><circle cx='5' cy='-17' r='3.4' fill='#1b2340'/>"), 226, 92, 1.2))
    + "<g id='sonuc' class='iz-gizli'><rect width='400' height='300' fill='#24305a'/>" + g("ozgur", koy(isinlar(30, 42, 14), 74, 128) + koy(cami(), 70, 152, .75) + T(74, 200, "özgürce", 15) + T(74, 219, "ibadet", 15)) + g("devlet", koy(buyukev("#e8cfa0"), 200, 156, .9) + T(200, 200, "devletin", 15) + T(200, 219, "temelleri", 15)) + g("takvim", koy(yaprak("1", "hicri yıl"), 326, 160, 1.35) + T(326, 200, "takvimin", 15) + T(326, 219, "başlangıcı", 15)) + "</g>"
    + bant("KUBA'DAN MEDİNE'YE"))

IZLE = {
    "baslik": "Hicret yolculuğu nasıl geçti?",
    "hap": [{"i": 3, "c": "Hz. Muhammed ve Hz. Ebu Bekir, {Sevr|Hira} Mağarası'nda kaldı."}, {"i": 4, "c": "İlk cuma namazı {Ranuna Vadisi'nde|Safa Tepesi'nde} kılındı."}],
    "bolumler": [
        {"baslik": "Neden göç ettiler?", "sahne": NED, "adimlar": [
            {"s": "Hicret, Hazreti Muhammed'in ve sahabenin 622 yılında Mekke'den Medine'ye göç etmesidir.", "ac": ["e-mekke", "e-medine", "yil"], "vurgu": ["yil"], "isaret": "yil"},
            {"s": "Mekke'de baskı artmıştı. Müslümanların canı tehlikedeydi, ibadet etmelerine de engel olunuyordu.", "kapa": ["yil"], "ac": ["baski", "sebep"], "vurgu": ["sebep"], "isaret": "sebep"},
            {"s": "Medineli Müslümanlar ise onları şehirlerine davet etmişti.", "ac": ["davet"], "vurgu": ["davet"], "isaret": "davet"},
            {"s": "Hazreti Muhammed izin verince, sahabe kafileler hâlinde yola çıktı.", "kapa": ["baski", "davet"], "ac": ["kafile", "rota"], "yol": {"n": "kafile", "p": ["y-yol"]}, "isaret": None},
            {"s": "Müşrikler bunu engellemeye çalıştı. Yine de Müslümanların büyük kısmı kısa sürede Medine'ye göç etti.", "kapa": ["kafile", "sebep"], "ac": ["gvn"], "vurgu": ["medine"], "isaret": "medine"},
            {"s": "Akılda kalsın: Hicret kolay bir karar değildi. Müslümanlar evlerini geride bıraktı.", "kapa": ["rota", "gvn"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2],
         "ara": {"sonra": 2, "soru": "Davet hangi şehirden geldi? Dokun.", "hedef": "medine", "dokun": ["medine", "mekke"], "gizle": ["davet", "baski", "sebep"]},
         "sor": {"soru": "Müslümanlar Mekke'den niçin ayrıldı?", "secenekler": ["Daha büyük evlerde oturmak için", "Güven içinde yaşayıp ibadet etmek için"], "dogru": 1, "ipucu": "Müslümanların canından söz eden cümleyi hatırla."}},
        {"baslik": "Emanetler", "sahne": EMA, "adimlar": [
            {"s": "Müşrikler, Hazreti Muhammed'in de Medine'ye gitmesinden çekiniyordu. Darünnedve'de toplandılar.", "ac": ["toplanti", "e-darun"], "vurgu": ["darun"], "isaret": "darun"},
            {"s": "Darünnedve, Kureyş'in ileri gelenlerinin önemli konuları görüştüğü yerdi.", "ac": ["konu"], "vurgu": ["konu"], "isaret": "konu"},
            {"s": "Burada Hazreti Muhammed'e zarar vermeye karar verdiler. O, bunu vahiy yoluyla öğrendi.", "kapa": ["konu"], "ac": ["kotu", "vahiy", "e-ev"], "vurgu": ["vahiy"], "isaret": "ev"},
            {"s": "Evinde, insanların ona bıraktığı emanetler vardı. Bunları sahiplerine vermesi için Hazreti Ali'ye teslim etti.", "kapa": ["vahiy", "kotu", "toplanti"], "ac": ["emanet", "ali"], "vurgu": ["emanet"], "isaret": "emanet"},
            {"s": "Hazreti Muhammed evinden çıktı. Evin etrafını saran müşrikler uyuyakalmıştı.", "kapa": ["emanet", "ali"], "ac": ["gece", "uyku"], "vurgu": ["uyku"], "isaret": "ev"},
            {"s": "Akılda kalsın: Hazreti Muhammed, tehlike anında bile emanetleri unutmadı.", "kapa": ["gece", "uyku"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3],
         "ara": {"sonra": 1, "soru": "Kureyş'in ileri gelenleri nerede toplanıyordu? Dokun.", "hedef": "darun", "dokun": ["darun", "kabe", "ev"], "gizle": ["toplanti", "konu"]},
         "sor": {"soru": "Emanetler kime teslim edildi?", "secenekler": ["Hz. Ali'ye", "Hz. Ebu Bekir'e"], "dogru": 0, "ipucu": "Emanetlerin sahiplerinden söz eden cümleyi hatırla."}},
        {"baslik": "Sevr Mağarası", "sahne": SEV, "adimlar": [
            {"s": "Hazreti Muhammed, Hazreti Ebu Bekir'le birlikte Mekke'den gizlice ayrıldı.", "ac": ["e-mekke"], "vurgu": ["mekke"], "isaret": "mekke"},
            {"s": "Medine kuzeydeydi. Onlar ise güneybatıdaki Sevr Mağarası'na gitti.", "ac": ["e-medine", "e-sevr", "rota"], "vurgu": ["sevr"], "isaret": "sevr"},
            {"s": "Böylece müşrikleri şaşırtmak istediler.", "ac": ["saskin"], "vurgu": ["saskin"], "isaret": "saskin"},
            {"s": "Müşrikler iz sürerek mağaranın önüne kadar geldi. Hazreti Ebu Bekir telaşlandı.", "kapa": ["saskin", "rota", "e-mekke", "e-medine", "e-sevr"], "ac": ["yakin", "izler"], "vurgu": ["izler"], "isaret": None},
            {"s": "Hazreti Muhammed ona şöyle dedi: Üzülme, çünkü Allah bizimle beraber.", "ac": ["soz"], "vurgu": ["soz"], "isaret": "soz"},
            {"s": "Mağarada birkaç gün kaldılar. Sonra Medine'ye doğru yola çıktılar.", "kapa": ["yakin", "izler", "soz"], "ac": ["cikis", "e-medine"], "vurgu": ["medine"], "isaret": "medine"},
            {"s": "Akılda kalsın: Hazreti Muhammed hem önlem aldı hem Allah'a güvendi.", "kapa": ["cikis"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4],
         "ara": {"sonra": 1, "soru": "Kuzeydeki şehir hangisi? Dokun.", "hedef": "medine", "dokun": ["medine", "mekke", "sevr"], "gizle": ["rota"]},
         "sor": {"soru": "Neden önce Medine'nin ters yönüne gittiler?", "secenekler": ["Yol daha kısa olduğu için", "Müşrikleri şaşırtmak için"], "dogru": 1, "ipucu": "Mağaraya niçin gittiklerini anlatan cümleyi hatırla."}},
        {"baslik": "Kuba'dan Medine'ye", "sahne": VAR, "adimlar": [
            {"s": "Sekiz günlük bir yolculuktan sonra Medine yakınındaki Kuba'ya ulaştılar.", "ac": ["r0", "sekiz", "e-kuba"], "vurgu": ["kuba"], "isaret": "kuba"},
            {"s": "Hazreti Muhammed burada birkaç gün kaldı ve bir mescit yaptırdı.", "kapa": ["sekiz"], "ac": ["mescit"], "vurgu": ["kuba"], "isaret": "kuba"},
            {"s": "Cuma günü yeniden yola çıktılar. Ranuna Vadisi'nde ilk cuma namazı kılındı.", "ac": ["r1", "cuma", "e-ranuna"], "vurgu": ["ranuna"], "isaret": "ranuna"},
            {"s": "Medine halkı onları büyük bir sevinçle karşıladı.", "kapa": ["cuma"], "ac": ["r2", "sevinc", "e-medine"], "vurgu": ["medine"], "isaret": "medine"},
            {"s": "Artık Müslümanlar ibadetlerini özgürce yapabiliyordu. İslam devletinin de temelleri atıldı.", "kapa": ["r0", "r1", "r2", "sevinc", "mescit", "e-kuba", "e-ranuna", "e-medine"], "ac": ["sonuc", "ozgur", "devlet"], "vurgu": ["ozgur", "devlet"], "isaret": "devlet"},
            {"s": "Hicret, Hazreti Ömer Dönemi'nde hicri takvimin başlangıcı kabul edildi.", "ac": ["takvim"], "vurgu": ["takvim"], "isaret": "takvim"},
            {"s": "Akılda kalsın: Hicret, Müslümanlar için yeni bir hayatın başlangıcıdır.", "kapa": ["sonuc", "ozgur", "devlet", "takvim"], "isaret": "t-bas"}],
         "ozet": [0, 2, 4, 5],
         "ara": {"sonra": 2, "soru": "Mescit nerede yapıldı? Dokun.", "hedef": "kuba", "dokun": ["kuba", "ranuna", "medine"], "gizle": ["mescit", "cuma", "r0", "r1"]},
         "sor": {"soru": "Hicret kimin döneminde takvimin başlangıcı kabul edildi?", "secenekler": ["Hz. Ömer", "Hz. Ali"], "dogru": 0, "ipucu": "Takvimden söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Hicret": {"bolum": 0, "kadar": 4, "vurgu": ["medine"], "klip": [0, 1]},
        "Hicret'in Sebepleri": {"bolum": 0, "kadar": 3, "vurgu": ["sebep"], "klip": [1, 3]},
        "Darünnedve": {"bolum": 1, "kadar": 2, "vurgu": ["darun"], "klip": [0, 2]},
        "Emanetler": {"bolum": 1, "kadar": 4, "vurgu": ["emanet"], "klip": [3, 5]},
        "Sevr Mağarası": {"bolum": 2, "kadar": 2, "vurgu": ["sevr"], "klip": [0, 3]},
        "Kuba ve Ranuna": {"bolum": 3, "kadar": 3, "vurgu": ["ranuna"], "klip": [0, 3]},
        "Hicret'in Sonuçları": {"bolum": 3, "kadar": 6, "vurgu": ["takvim"], "klip": [4, 6]},
    },
}
