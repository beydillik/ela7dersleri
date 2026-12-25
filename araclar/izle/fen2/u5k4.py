# Fen 2. dönem u5k4 — Element ve Bileşik · İzle verisi (kitap s. 61)
# Kaynak: saf madde, ayırt edici özellikler, tek cins / farklı cins örnekleri, element ve bileşik tanımları s. 61; hidrojen, tuz s. 62 tablosu (s. 63 şeması: hidrojen element, tuz bileşik).
# Tuzun sodyum ve klordan oluştuğu s. 75 (sodyum klorür). Suyun ayrılması: kitap yalnız "kimyasal yollarla" der; 2 su → 2 hidrojen + 1 oksijen çizimi kitap dışı canlandırma.
# Kitap dışı basitleştirme: atom renkleri, dizilişler, kaplardaki termometreler gösterimdir (sıcaklık değeri yazılmaz).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_u5a.py")).items() if not k.startswith("__")})

_KY = [(-28, -48), (22, -34), (-24, 0), (26, 14), (-26, 46), (22, 58)]
_kabi = lambda ic: kutu(112, 160) + ic
_term = lambda h, r: f"<path d='M-26,-30 V28 Q-26,36 -18,36 H18 Q26,36 26,28 V-30' fill='none' stroke='#c9d3f2' stroke-width='3'/><path d='M-24,-8 H24 V28 Q24,34 18,34 H-18 Q-24,34 -24,28 Z' fill='{r}' opacity='.75'/><g transform='translate(44 0)'><rect x='-4' y='-40' width='8' height='64' rx='4' fill='#fff'/><circle cy='28' r='8' fill='#ff6b6b'/><rect x='-2' y='{24 - h}' width='4' height='{h}' fill='#ff6b6b'/></g>"
SAF = svg("Saf madde ve saf olmayan madde",
    g("k1", tasi(72, 132, _kabi(izgara("Fe", 5, 3)))) + g("k2", tasi(200, 132, _kabi("".join(tasi(x, y, SU(.8)) for x, y in _KY))))
    + g("k3", tasi(328, 132, _kabi("".join(tasi(x, y, SU(.8) if i % 2 else O2(.8)) for i, (x, y) in enumerate(_KY)))))
    + etk("l-k1", 72, 236, ["tek çeşit atom"], boy=13) + etk("l-k2", 200, 236, ["tek çeşit molekül"], boy=13) + etk("l-k3", 328, 236, ["iki çeşit tanecik"], boy=13)
    + etk("e-saf", 136, 34, "SAF MADDE", renk="#57d68d", boy=16) + etk("e-degil", 328, 34, "saf değil", renk="#ff9d9d", boy=16)
    + g("ozel", tasi(110, 140, _term(44, "#5aa9ff")) + tasi(270, 140, _term(30, "#d7b8ff")) + yaz(110, 206, "Su", 15, "#fff", True) + yaz(270, 206, "Alkol", 15, "#fff", True) + yaz(200, 60, "kaynama noktaları farklı", 15, "#ffd166", True)))

ELE = svg("Elementler: demir, bakır, oksijen",
    g("dem", tasi(72, 130, kutu(112, 140) + izgara("Fe", 4, 3))) + g("bak", tasi(200, 130, kutu(112, 140) + izgara("Cu", 4, 3)))
    + g("oks", tasi(328, 130, kutu(112, 140) + "".join(tasi(x, y, O2(.85)) for x, y in ((-20, -46), (22, -16), (-22, 14), (20, 46)))))
    + etk("l-dem", 72, 222, "Demir") + etk("l-bak", 200, 222, "Bakır") + etk("l-oks", 328, 222, "Oksijen") + etk("t-ele", 200, 36, "ELEMENT", renk="#ffd166", boy=18)
    + g("ayir", tasi(96, 262, "<path d='M-14,-10 H8 V2 H-14 Z M-4,2 L-4,18' fill='#9fb0e0' stroke='#9fb0e0' stroke-width='4'/>") + tasi(150, 262, "<path d='M0,-18 Q15,0 9,12 Q0,20 -9,12 Q-13,4 -5,-3 Q-2,-8 0,-18 Z' fill='#ff9f43'/>") + tasi(204, 262, "<path d='M-12,-12 L12,12 M12,-12 L-12,12' stroke='#ff6b6b' stroke-width='6' stroke-linecap='round'/>") + yaz(288, 267, "ayrıştırılamaz", 15, "#ff9d9d", True)))

BIL = svg("Bileşikler: su ve karbon dioksit; kimyasal yolla ayrılma",
    g("su", tasi(106, 128, "<rect x='-78' y='-62' width='156' height='124' rx='12' fill='#232e58' stroke='#7d9bff' stroke-width='2'/>" + SU(1.8))) + g("co2", tasi(294, 128, "<rect x='-86' y='-62' width='172' height='124' rx='12' fill='#232e58' stroke='#7d9bff' stroke-width='2'/>" + CO2(1.8)))
    + etk("l-su", 106, 212, ["Su", "hidrojen + oksijen"]) + etk("l-co2", 294, 212, ["Karbon dioksit", "karbon + oksijen"]) + etk("t-bil", 200, 40, "BİLEŞİK", renk="#ffd166", boy=18)
    + g("ayr", tasi(84, 108, SU(1.4)) + tasi(84, 176, SU(1.4)) + ok(148, 142, 236, 142)
      + tasi(286, 100, H2(1.4)) + tasi(344, 100, H2(1.4)) + tasi(314, 176, O2(1.4))) + etk("l-kim", 192, 126, "kimyasal yol", renk="#ffd166", boy=13)
    + etk("l-a1", 84, 226, "su") + etk("l-a2", 314, 128, "hidrojen", boy=13) + etk("l-a3", 314, 214, "oksijen", boy=13))

_sep = lambda x, ad, r: tasi(x, 214, f"<path d='M-84,-36 H84 L74,46 H-74 Z' fill='#2a3563' stroke='{r}' stroke-width='3' stroke-linejoin='round'/>") + yaz(x, 250, ad, 16, r, True)
_YOL = lambda n, x, y: yol(n, f"M200,76 C200,130 {x},140 {x},{y}")
AYIR = svg("Element mi, bileşik mi?",
    g("sepet", _sep(105, "ELEMENT", "#ffd166") + _sep(295, "BİLEŞİK", "#57d68d"), acik=True)
    + _YOL("y-bak", 68, 206) + _YOL("y-hid", 136, 208) + _YOL("y-tuz", 295, 206)
    + g("n-bak", izgara("Cu", 2, 3, .85), ek=" transform='translate(200 76)'") + g("n-hid", H2(1.3), ek=" transform='translate(200 76)'") + g("n-tuz", tuz(2, 4, .85), ek=" transform='translate(200 76)'")
    + etk("l-bak", 200, 128, "Bakır") + etk("l-hid", 200, 128, "Hidrojen") + etk("l-tuz", 200, 128, "Tuz: sodyum + klor")
    + etk("e-soru", 200, 32, "Atomların hepsi aynı cins mi?", renk="#ffd166", boy=16)
    + g("ortu", "<rect width='400' height='300' rx='22' fill='#1b2340'/>")
    + g("s1", tasi(72, 146, kutu(112, 150) + "".join(tasi(x, y, O2(.72)) for x, y in ((-20, -48), (22, -16), (-22, 16), (20, 48)))), tik=True)
    + g("s2", tasi(200, 146, kutu(112, 150) + "".join(tasi(x, y, CO2(.72)) for x, y in ((-10, -50), (12, -18), (-12, 16), (10, 50)))), tik=True)
    + g("s3", tasi(328, 146, kutu(112, 150) + izgara("Fe", 5, 3, .95)), tik=True))

IZLE = {
    "baslik": "Element mi, bileşik mi?",
    "hap": [{"i": 0, "c": "Saf maddede {tek|iki} çeşit atom ya da molekül bulunur."}, {"i": 2, "c": "Bileşik {farklı|aynı} cins atomlardan oluşur: su, karbon dioksit."}],
    "bolumler": [
        {"baslik": "Saf madde nedir?", "sahne": SAF, "adimlar": [
            {"s": "Üç maddenin taneciklerine bakalım. Birinci kutuda tek çeşit atom var.", "ac": ["k1", "k2", "k3", "l-k1"], "vurgu": ["k1"], "isaret": "l-k1"},
            {"s": "İkinci kutuda ise tek çeşit molekül var.", "ac": ["l-k2"], "vurgu": ["k2"], "isaret": "l-k2"},
            {"s": "Yapısında tek çeşit atom ya da molekül bulunduran maddelere saf madde denir.", "ac": ["e-saf"], "vurgu": ["k1", "k2", "e-saf"], "isaret": "e-saf"},
            {"s": "Üçüncü kutuda iki çeşit tanecik karışık duruyor. Bu madde saf değildir.", "ac": ["l-k3", "e-degil"], "vurgu": ["k3"], "isaret": "l-k3"},
            {"s": "Saf maddelerin ayırt edici özellikleri vardır: yoğunluk, erime noktası ve kaynama noktası gibi.", "kapa": ["k1", "k2", "k3", "l-k1", "l-k2", "l-k3", "e-saf", "e-degil"], "ac": ["ozel"], "vurgu": ["ozel"], "isaret": None},
            {"s": "Örneğin suyun kaynama noktası ile alkolün kaynama noktası birbirinden farklıdır.", "vurgu": ["ozel"], "isaret": None},
            {"s": "Akılda kalsın: Saf maddede tek çeşit atom ya da tek çeşit molekül bulunur.", "kapa": ["ozel"], "ac": ["k1", "k2", "l-k1", "l-k2", "e-saf"], "vurgu": ["k1", "k2"], "isaret": "e-saf"}],
         "ozet": [2, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Saf olmayan madde hangi kutuda? Dokun.", "hedef": "k3", "dokun": ["k1", "k2", "k3"]},
         "sor": {"soru": "Hangisi saf maddelerin ayırt edici özelliğidir?", "secenekler": ["Kaynama noktası", "Konulduğu kabın rengi"], "dogru": 0, "ipucu": "“Ayırt edici özellikler” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Element", "sahne": ELE, "adimlar": [
            {"s": "Aynı cins atomlardan oluşan saf maddelere element denir.", "ac": ["t-ele", "dem", "l-dem"], "vurgu": ["t-ele", "dem"], "isaret": "dem"},
            {"s": "Demirin bütün atomları aynı cinstir. Bakırın atomları da kendi içinde aynı cinstir.", "ac": ["bak", "l-bak"], "vurgu": ["dem", "bak"], "isaret": "bak"},
            {"s": "Oksijenin atomları ikişer ikişer moleküller oluşturur. Ama hepsi oksijen atomudur.", "ac": ["oks", "l-oks"], "vurgu": ["oks"], "isaret": "oks"},
            {"s": "Öyleyse oksijen de bir elementtir. Demek ki elementler molekül hâlinde de olabilir.", "vurgu": ["oks", "l-oks"], "isaret": "l-oks"},
            {"s": "Elementler, fiziksel ya da kimyasal yollarla başka maddelere ayrıştırılamaz.", "ac": ["ayir"], "vurgu": ["ayir"], "isaret": "ayir"},
            {"s": "Akılda kalsın: Element, tek cins atomdan oluşan saf maddedir.", "kapa": ["ayir"], "vurgu": ["t-ele"], "isaret": "t-ele"}],
         "ozet": [0, 2, 4, 5],
         "ara": {"sonra": 2, "soru": "Molekül hâlinde bulunan element hangisi? Dokun.", "hedef": "oks", "dokun": ["dem", "bak", "oks"]},
         "sor": {"soru": "Demir, kimyasal yolla başka maddelere ayrıştırılabilir mi?", "secenekler": ["Evet, ayrıştırılabilir", "Hayır, ayrıştırılamaz"], "dogru": 1, "ipucu": "“Fiziksel ya da kimyasal yollarla” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Bileşik", "sahne": BIL, "adimlar": [
            {"s": "Farklı cins atomların belirli oranlarda bir araya gelmesiyle oluşan saf maddelere bileşik denir.", "ac": ["t-bil", "su"], "vurgu": ["t-bil"], "isaret": "t-bil"},
            {"s": "Su bir bileşiktir. Yapısında hidrojen ve oksijen atomları vardır.", "ac": ["l-su"], "vurgu": ["su"], "isaret": "l-su"},
            {"s": "Karbon dioksit de bir bileşiktir. Yapısında karbon ve oksijen atomları vardır.", "ac": ["co2", "l-co2"], "vurgu": ["co2"], "isaret": "l-co2"},
            {"s": "Bileşikler bileşenlerine ayrılabilir, ama yalnız kimyasal yollarla.", "kapa": ["su", "co2", "l-su", "l-co2"], "ac": ["ayr", "l-kim", "l-a1", "l-a2", "l-a3"], "vurgu": ["ayr", "l-kim"], "isaret": "l-kim"},
            {"s": "Su ayrılınca yeniden su kalmaz. Hidrojen ve oksijen ortaya çıkar.", "vurgu": ["l-a2", "l-a3"], "isaret": "l-a3"},
            {"s": "Akılda kalsın: Bileşik, farklı cins atomlardan oluşan saf maddedir.", "kapa": ["ayr", "l-kim", "l-a1", "l-a2", "l-a3"], "ac": ["su", "co2", "l-su", "l-co2"], "vurgu": ["t-bil"], "isaret": "t-bil"}],
         "ozet": [0, 1, 3, 5],
         "ara": {"sonra": 2, "soru": "İçinde karbon atomu olan bileşik hangisi? Dokun.", "hedef": "co2", "dokun": ["su", "co2"]},
         "sor": {"soru": "Bileşik, bileşenlerine hangi yolla ayrılır?", "secenekler": ["Kimyasal yolla", "Fiziksel yolla"], "dogru": 0, "ipucu": "“Bileşenlerine ayrılabilir” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Element mi, bileşik mi?", "sahne": AYIR, "adimlar": [
            {"s": "Şimdi ayıralım. Tek soru yeter: Atomların hepsi aynı cins mi?", "ac": ["e-soru"], "vurgu": ["e-soru"], "isaret": "e-soru"},
            {"s": "Bakır: Atomların hepsi aynı cins. Öyleyse element.", "ac": ["n-bak", "l-bak"], "yol": {"n": "n-bak", "p": [{"p": "y-bak", "a": 0, "b": 1}]}, "isaret": "l-bak"},
            {"s": "Hidrojen: Molekülündeki iki atom da aynı cins. Bu da element.", "kapa": ["l-bak"], "ac": ["n-hid", "l-hid"], "yol": {"n": "n-hid", "p": ["y-hid"]}, "isaret": "l-hid"},
            {"s": "Tuz: Sodyum ve klor atomları var. Atomlar farklı cins, öyleyse bileşik.", "kapa": ["l-hid"], "ac": ["n-tuz", "l-tuz"], "yol": {"n": "n-tuz", "p": ["y-tuz"]}, "isaret": "l-tuz"},
            {"s": "Dikkat! Molekül görünce hemen bileşik deme. Önce atomların cinsine bak.", "kapa": ["l-tuz"], "vurgu": ["n-hid", "e-soru"], "isaret": "e-soru"},
            {"s": "Akılda kalsın: Aynı cins atomlar element, farklı cins atomlar bileşik oluşturur.", "vurgu": ["sepet"], "isaret": "e-soru"},
            {"s": "Şimdi sıra sende. Üç modeli dikkatle incele.", "kapa": ["e-soru"], "ac": ["ortu", "s1", "s2", "s3"], "isaret": None}],
         "ozet": [0, 3, 4, 5, 6],
         "sor": {"soru": "Bileşik olan maddenin modeline dokun.", "hedef": "s2", "ad": "Karbon dioksit", "ipucu": "“Tek soru yeter” diye başlayan kuralı hatırla."}},
    ],
    "kartlar": {
        "Saf Madde": {"bolum": 0, "kadar": 3, "vurgu": ["k1", "k2", "e-saf"], "klip": [0, 4]},
        "Element": {"bolum": 1, "kadar": 2, "vurgu": ["dem", "t-ele"], "klip": [0, 2]},
        "Oksijen": {"bolum": 1, "kadar": 3, "vurgu": ["oks", "l-oks"], "klip": [2, 4]},
        "Demir ve Bakır": {"bolum": 1, "kadar": 2, "vurgu": ["dem", "bak"], "klip": [1, 2]},
        "Bileşik": {"bolum": 2, "kadar": 3, "vurgu": ["t-bil"], "klip": [0, 2]},
        "Su ve Karbon Dioksit": {"bolum": 2, "kadar": 3, "vurgu": ["su", "co2"], "klip": [1, 3]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
