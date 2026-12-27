# Türkçe 2. dönem u5k2 — Zarflar 1: Durum ve Zaman · İzle verisi (kitap s. 73)
# Kitap türleri örnek cümlelerle verir, tanım yazmaz: "zarf işi anlatır" tanımı, nasıl / ne zaman soruları ve zarf-sıfat ayrımı kitap dışı dil bilgisi kuralıdır.
# Mehmet, kütüphane, saat 8.00, cumartesi ve sınıfa girince cümleleri kitaptan; Can ve "güzel okudu" örnekleri bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_okuma.py")).items() if not k.startswith("__")})

KOS = sahne("Can koşuyor", "<path d='M0,250 H400' stroke='#d8c08a' stroke-width='30'/>" + koy(agac(), 40, 232, 1.2) + koy(agac(), 358, 232, 1.1)
    + "<path id='y-hizli' d='M70,254 Q200,238 320,254' fill='none' stroke='none'/><g id='can' transform='translate(70 254)'>" + koy(cocuk("#4f7cff"), 0, 0, 1.5) + "</g>"
    + g("iz", "<path d='M96,226 h40 M88,238 h54 M96,250 h40' stroke='#fff' stroke-width='4' stroke-linecap='round'/>")
    + satir(76, ("k-can", "Can", 70, MAVI), ("k-hizli", "hızlı", 84, TURUNCU), ("k-kostu", "koştu", 88, YESIL)) + kel("k-yavas", 191, 76, "yavaş", 84, MOR)
    + g("bag", "<path d='M200,98 Q246,132 288,100' stroke='#ffd166' stroke-width='4.5' fill='none' stroke-linecap='round'/><path d='M280,112 L290,97 L296,113 Z' fill='#ffd166'/>") + lbl("l-is", 288, 134, ["yapılan iş"], 14) + bant("İKİ CÜMLE"))

yol = "<rect y='214' width='400' height='86' fill='#6b7285'/><path d='M0,258 H400' stroke='#fff' stroke-width='3' stroke-dasharray='22 16'/>" + koy(okul(), 330, 214, 1.5)
kut = "<rect y='24' width='400' height='276' fill='#8a6a4a'/>" + "".join(f"<rect x='{x}' y='112' width='110' height='76' fill='#5a3f28' stroke='#3c2a1a' stroke-width='3'/>" + "".join(f"<rect x='{x + 8 + i * 14}' y='{122 + i % 3 * 5}' width='11' height='{58 - i % 3 * 5}' fill='{c}'/>" for i, c in enumerate(("#e0565b", "#4f7cff", "#ffb03a", "#2f9e6e", "#7a5ce0", "#e0565b", "#29a3a3"))) for x in (20, 145, 270)) + "<rect x='70' y='244' width='230' height='12' rx='3' fill='#c98f4a' stroke='#1b2340'/><path d='M88,256 V294 M282,256 V294' stroke='#c98f4a' stroke-width='8'/>" + koy(kisi(0, 0, "#4f7cff", 1.4), 130, 246) + koy(kisi(0, 0, "#e08a3a", 1.4), 236, 246) + koy(acikkitap(), 130, 252, .5) + koy(acikkitap(), 236, 252, .5)
NAS = sahne("Okul yolu ve kütüphane", yol + "<path id='y-bis' d='M54,268 H222' fill='none' stroke='none'/><g id='mehmet' transform='translate(54 268)'>" + koy(bisiklet(), 0, 8, 1.35) + koy(kisi(0, 0, "#e0565b", 1.25), -4, -24) + "</g>"
    + g("kutup", kut) + g("s-nasil", koy(balon("#fff", ""), 86, 176, 1.9) + T(86, 142, "nasıl?", 19, KOYU))
    + satir(62, ("a-okula", "okula", 80, MAVI), ("a-bis", "bisikletle", 118, TURUNCU), ("a-gel", "geliyor", 92, YESIL))
    + satir(62, ("b-kut", "kütüphanede", 130, MAVI), ("b-ses", "sessizce", 100, TURUNCU), ("b-cal", "çalışabiliriz", 126, YESIL), ara=11, boy=16)
    + lbl("l-durum", 200, 100, ["durum zarfı"], 16, renk="#ffd166") + bant("YAPILAN İŞE BAK"), yer=214)

ZAM = sahne("Saat, takvim ve sınıf kapısı", "<rect width='400' height='300' fill='#e8d9b8'/><rect y='246' width='400' height='54' fill='#b98a5a'/>"
    + g("saat", koy(saat(8, 0), 74, 172, 1.4), tik=True) + g("takvim", "<rect x='150' y='128' width='100' height='88' rx='6' fill='#fff' stroke='#1b2340' stroke-width='2'/><rect x='150' y='128' width='100' height='24' rx='6' fill='#c0392b'/>" + T(200, 145, "CUMARTESİ", 13) + "".join(tikli(x, 184, 10) for x in (170, 200, 230)), tik=True)
    + g("kapi", "<rect x='292' y='118' width='76' height='128' fill='#5a3f28' stroke='#1b2340' stroke-width='2'/><path d='M292,118 L318,130 V246 H292 Z' fill='#a9743f' stroke='#1b2340' stroke-width='2'/>" + koy(kisi(0, 0, "#4f7cff", 1.6), 344, 246), tik=True)
    + satir(66, ("a-saat", "saat 8.00’de", 126, TURUNCU), ("a-yola", "yola çıkıyor", 124, YESIL)) + satir(66, ("b-cts", "her cumartesi", 132, TURUNCU), ("b-spor", "spor sahasına", 134, MAVI), ("b-gid", "gider", 72, YESIL), ara=11, boy=16)
    + satir(66, ("c-gir", "arkadaşım sınıfa girince", 214, TURUNCU), ("c-sur", "sürpriz yaptık", 130, YESIL), boy=16) + lbl("l-zaman", 200, 104, ["zaman zarfı"], 16, renk="#ffd166") + bant("ÜÇ CÜMLE"))

GUZ = sahne("Güzel kelimesinin iki görevi", "<rect width='400' height='300' fill='#34466f'/>" + "<rect x='16' y='36' width='368' height='104' rx='12' fill='#fff' fill-opacity='.08'/><rect x='16' y='150' width='368' height='104' rx='12' fill='#fff' fill-opacity='.08'/>"
    + satir(66, ("a-guz", "güzel", 80, TURUNCU), ("a-kit", "kitabı", 82, MAVI), ("a-oku", "okudu", 82, YESIL), gizli=False) + satir(180, ("b-kit", "kitabı", 82, MAVI), ("b-guz", "güzel", 80, TURUNCU), ("b-oku", "okudu", 82, YESIL))
    + g("ok1", "<path d='M106,88 Q152,116 194,90' stroke='#ffd166' stroke-width='4.5' fill='none'/><path d='M186,101 L197,87 L202,103 Z' fill='#ffd166'/>") + g("ok2", "<path d='M200,202 Q246,230 288,204' stroke='#ffd166' stroke-width='4.5' fill='none'/><path d='M280,215 L291,201 L296,217 Z' fill='#ffd166'/>")
    + lbl("l-sif", 150, 130, ["sıfat"], 17, renk="#ffd166") + lbl("l-zarf", 246, 246, ["zarf"], 17, renk="#ffd166") + bant("AYNI KELİME, İKİ CÜMLE"))

IZLE = {
    "baslik": "Zarfın peşinde",
    "hap": [{"i": 1, "c": "Durum zarfı, {nasıl|ne zaman} sorusuna cevap verir."}, {"i": 4, "c": "Sıfat adı, zarf ise {işi|kişiyi} anlatır."}],
    "bolumler": [
        {"baslik": "Zarf ne yapar?", "sahne": KOS, "adimlar": [
            {"s": "Can koştu. Bu cümlede nasıl koştuğunu bilmiyoruz.", "ac": ["k-can", "k-kostu"], "vurgu": ["k-kostu"], "isaret": "k-kostu"},
            {"s": "Bir kelime ekleyelim: Can hızlı koştu.", "ac": ["k-hizli", "iz"], "yol": {"n": "can", "p": ["y-hizli"]}, "vurgu": ["k-hizli"], "isaret": "k-hizli"},
            {"s": "Bu kelime, yapılan işi anlattı. Koşmanın nasıl olduğunu öğrendik.", "kapa": ["iz"], "ac": ["bag", "l-is"], "vurgu": ["k-kostu"], "isaret": "k-hizli"},
            {"s": "İşi anlatan böyle kelimelere zarf denir.", "vurgu": ["k-hizli"], "isaret": "k-hizli"},
            {"s": "Kelimeyi değiştirelim: Can yavaş koştu. Can aynı, iş aynı. Ama gözümüzün önüne başka bir koşu geldi.", "kapa": ["k-hizli"], "ac": ["k-yavas"], "vurgu": ["k-yavas"], "isaret": "k-yavas"},
            {"s": "Akılda kalsın: Önce fiili bul. Sonra fiili anlatan kelimeyi ara.", "kapa": ["bag", "l-is"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 5],
         "ara": {"sonra": 2, "soru": "Koşma işini anlatan kelime hangisi? Dokun.", "hedef": "k-hizli", "dokun": ["k-can", "k-hizli", "k-kostu"], "gizle": ["bag"]},
         "sor": {"soru": "Hızlı yerine yavaş deyince ne değişti?", "secenekler": ["İşin yapılış biçimi", "İşi yapan kişi"], "dogru": 0, "ipucu": "Kelimeyi değiştirdiğimiz cümleyi hatırla."}},
        {"baslik": "Mehmet okula geliyor", "sahne": NAS, "adimlar": [
            {"s": "Mehmet okula geliyor. Peki nasıl geliyor?", "ac": ["a-okula", "a-gel", "s-nasil"], "vurgu": ["mehmet"], "isaret": "mehmet"},
            {"s": "Bisikletle geliyor. Bu kelime, işin nasıl yapıldığını söylüyor.", "kapa": ["s-nasil"], "ac": ["a-bis"], "yol": {"n": "mehmet", "p": ["y-bis"]}, "vurgu": ["a-bis"], "isaret": "a-bis"},
            {"s": "Nasıl sorusuna cevap veren zarfa durum zarfı denir.", "ac": ["l-durum"], "vurgu": ["a-bis"], "isaret": "a-bis"},
            {"s": "Şimdi kütüphanedeyiz. Cümlemiz şu: Kütüphanede sessizce çalışabiliriz.", "kapa": ["a-okula", "a-bis", "a-gel", "l-durum", "mehmet"], "ac": ["kutup", "b-kut", "b-ses", "b-cal"], "isaret": "b-cal"},
            {"s": "Nasıl çalışırız? Sessizce. Demek ki bu da bir durum zarfı.", "ac": ["l-durum"], "vurgu": ["b-ses"], "isaret": "b-ses"},
            {"s": "Akılda kalsın: Durum zarfını bulmak için fiile nasıl diye sor.", "kapa": ["l-durum"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 5],
         "ara": {"sonra": 3, "soru": "Durum zarfı hangisi? Dokun.", "hedef": "b-ses", "dokun": ["b-kut", "b-ses", "b-cal"]},
         "sor": {"soru": "Kardeşim odaya gülerek girdi. Nasıl girdi?", "secenekler": ["Odaya", "Gülerek"], "dogru": 1, "ipucu": "Cevap, işin yapılış biçimini anlatmalı."}},
        {"baslik": "Ne zaman oldu?", "sahne": ZAM, "adimlar": [
            {"s": "Okula gitmek için saat sekizde yola çıkıyor.", "ac": ["saat", "a-saat", "a-yola"], "vurgu": ["saat"], "isaret": "saat"},
            {"s": "Ne zaman çıkıyor? Saat sekizde. Buna zaman zarfı denir.", "ac": ["l-zaman"], "vurgu": ["a-saat"], "isaret": "a-saat"},
            {"s": "Bir cümle daha: Her cumartesi spor sahasına gider.", "kapa": ["a-saat", "a-yola", "l-zaman"], "ac": ["takvim", "b-cts", "b-spor", "b-gid"], "isaret": "takvim"},
            {"s": "Gitme işi her hafta aynı günde oluyor. Zarfımız iki kelimeden oluştu.", "vurgu": ["b-cts"], "isaret": "b-cts"},
            {"s": "Zarf daha da uzun olabilir: Arkadaşım sınıfa girince ona bir sürpriz yaptık.", "kapa": ["b-cts", "b-spor", "b-gid"], "ac": ["kapi", "c-gir", "c-sur"], "vurgu": ["c-gir"], "isaret": "kapi"},
            {"s": "Akılda kalsın: Zaman zarfını bulmak için fiile ne zaman diye sor.", "kapa": ["c-gir", "c-sur"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 5],
         "ara": {"sonra": 2, "soru": "Zaman zarfı hangisi? Dokun.", "hedef": "b-cts", "dokun": ["b-cts", "b-spor", "b-gid"], "gizle": ["takvim"]},
         "sor": {"soru": "Arkadaşım sınıfa girince sürpriz yaptık. Zarf kaç kelimeden oluşuyor?", "secenekler": ["Bir kelimeden", "Üç kelimeden"], "dogru": 1, "ipucu": "Sürpriz ne zaman yapıldı, cevabın kelimelerini say."}},
        {"baslik": "Güzel kelimesinin görevi", "sahne": GUZ, "adimlar": [
            {"s": "Güzel kelimesi iki cümlede de geçebilir. Görevi hep aynı mı?", "vurgu": ["a-guz"], "isaret": "a-guz"},
            {"s": "Birinci cümle: Güzel kitabı okudu. Burada kitabın nasıl bir kitap olduğunu öğreniyoruz.", "ac": ["ok1"], "vurgu": ["a-kit"], "isaret": "a-kit"},
            {"s": "Kitap bir varlığın adıdır. Adı anlatan kelimeye sıfat denir.", "ac": ["l-sif"], "vurgu": ["a-guz"], "isaret": "a-guz"},
            {"s": "İkinci cümle: Kitabı güzel okudu. Güzel kelimesi bu kez yer değiştirdi.", "ac": ["b-kit", "b-guz", "b-oku"], "isaret": "b-guz"},
            {"s": "Nasıl okudu? Güzel okudu. Okuma işini anlatıyor, yani zarf oldu.", "ac": ["ok2", "l-zarf"], "vurgu": ["b-guz", "b-oku"], "isaret": "b-oku"},
            {"s": "Akılda kalsın: Kelimenin hangi kelimeyi anlattığına bak.", "kapa": ["ok1", "ok2", "l-sif", "l-zarf"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 3, "soru": "Alttaki güzel, hangi kelimeyi anlatıyor? Dokun.", "hedef": "b-oku", "dokun": ["b-kit", "a-kit", "b-oku"]},
         "sor": {"soru": "Temiz defter sözünde temiz kelimesinin görevi nedir?", "secenekler": ["Zarf", "Sıfat"], "dogru": 1, "ipucu": "Defter bir iş mi, bir varlık mı, düşün."}},
    ],
    "kartlar": {
        "Zarf Nedir?": {"bolum": 0, "kadar": 4, "vurgu": ["k-hizli"], "klip": [1, 3]},
        "Durum Zarfı": {"bolum": 1, "kadar": 3, "vurgu": ["a-bis"], "klip": [0, 2]},
        "Durum Zarfının Kalıpları": {"bolum": 1, "kadar": 5, "vurgu": ["b-ses"], "klip": [3, 5]},
        "Zaman Zarfı": {"bolum": 2, "kadar": 2, "vurgu": ["a-saat"], "klip": [0, 2]},
        "Kelime Grubu Olan Zarf": {"bolum": 2, "kadar": 5, "vurgu": ["c-gir"], "klip": [3, 5]},
        "Zarf mı, Sıfat mı?": {"bolum": 3, "kadar": 5, "vurgu": ["ok1", "ok2"], "klip": [1, 4]},
    },
}
