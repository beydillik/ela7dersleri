# Own It 2. dönem u9k4 — Future continuous · İzle verisi (SB s. 108–109, WB s. 104). Kamp yeri ve uçan gemi fikri SB s. 108'deki söyleşiden; öteki cümleler bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yolculuk.py")).items() if not k.startswith("__")})
GRI, YS, TR, KR, MV, MO = "#5c6a8c", "#2f7a5a", "#b8661a", "#b8434e", "#3b6fc4", "#7a5ce0"
cerceve = lambda x, ic, s: f"<rect x='{x}' y='134' width='166' height='138' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + ic + T(x + 83, 262, s, 15, SARI)

AY = sahne("Ay'daki otel", "<rect width='400' height='300' fill='#141a38'/>" + yildizlar((30, 130), (70, 96), (140, 150), (180, 176), (380, 140), (300, 150), (24, 200)) + "<path d='M0,300 V246 Q200,214 400,246 V300 Z' fill='#9aa4b8'/><ellipse cx='60' cy='272' rx='26' ry='7' fill='#7b8296'/><ellipse cx='352' cy='278' rx='22' ry='6' fill='#7b8296'/>"
    + g("dunya", koy(dunya(30), 72, 176)) + g("otel", koy(kubbeotel(), 222, 262, 1.45), gizli=False) + g("ece", koy(kisi(0, 0, "#e0565b", 1.8), 222, 260)) + g("yil", "<rect x='316' y='160' width='70' height='32' rx='9' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(351, 182, "2040", 18, SARI), gizli=False)
    + satir(62, ("a-ece", "Ece", 52, GRI), ("a-will", "will be", 72, MV), ("a-ing", "staying", 78, YS), ("a-moon", "on the moon", 112, GRI), ara=19) + g("uclu", kel("u1", 78, 110, "I will be", 92, MV, gizli=False) + kel("u2", 198, 110, "she will be", 110, MV, gizli=False) + kel("u3", 322, 110, "they will be", 116, MV, gizli=False)) + bant("AY'DA TATİL"), yer=300)

PLAJ = sahne("Haftaya bu saatte", "<rect width='400' height='300' fill='#34466f'/>" + g("k-bug", cerceve(22, koy(tahta(T(0, -24, "7 x 8", 18)), 82, 206, .9) + koy(kisi(0, 0, "#4f7cff", 1.4), 146, 244) + koy(sira(46), 146, 246), "BUGÜN 10.00"), tik=True)
    + g("k-haf", cerceve(212, koy(deniz(158), 295, 246, 1) + koy(palmiye(1), 250, 240) + koy(kisi(0, 0, "#4f7cff", 1.4), 312, 244) + "<circle cx='352' cy='160' r='11' fill='#ffd166'/>", "HAFTAYA 10.00"), tik=True)
    + serit("t-bir", 60, "This time next week,", 18, w=230) + serit("t-iki", 104, "he'll be sitting on the beach.", 18, w=300) + g("kisa", kel("z1", 82, 82, "I'll be", 84, MV, gizli=False) + kel("z2", 200, 82, "he'll be", 92, MV, gizli=False) + kel("z3", 322, 82, "they'll be", 104, MV, gizli=False)) + bant("MERT'İN PLANI"), yer=300)

UCAN = sahne("Chen'in anlattıkları", "<rect width='400' height='300' fill='#3d5a96'/><rect y='262' width='400' height='38' fill='#3f7a55'/>" + g("chen", koy(kisi(0, 0, "#2f7a5a", 1.9), 200, 290), gizli=False)
    + g("k-cad", "<rect x='16' y='138' width='136' height='118' rx='14' fill='#46527e' stroke='#fff' stroke-width='2'/>" + koy(cadir(), 84, 236, 1.35), tik=True) + g("k-gem", "<rect x='248' y='138' width='136' height='118' rx='14' fill='#46527e' stroke='#fff' stroke-width='2'/>" + koy(gemi(.95), 316, 204) + koy(bulut(), 290, 236, .5) + koy(bulut(), 344, 238, .5), tik=True)
    + serit("t-yok", 62, "We won't be staying at campsites.", 18, w=330) + serit("t-var", 106, "People will be sleeping on flying ships.", 18, w=366)
    + g("kis", kel("w1", 130, 62, "will not", 88, GRI, gizli=False) + ok(180, 62, 212, 62) + kel("w2", 262, 62, "won't", 78, KR, gizli=False)) + serit("t-bel", 106, "We might be using robots.", 18, w=280) + g("rob", koy(robot(), 200, 210, .95)) + bant("2030'DA TATİL"), yer=300)

SORU = sahne("Katya soruyor", "<rect width='400' height='300' fill='#34466f'/><rect y='256' width='400' height='44' fill='#7a5a44'/>" + g("katya", koy(kisi(0, 0, "#c86bd6", 2), 74, 290), gizli=False) + g("chen", koy(kisi(0, 0, "#2f7a5a", 2), 326, 290), gizli=False) + g("rob", koy(robot(), 200, 274, 1.1))
    + satir(62, ("b-they", "They", 60, GRI), ("b-will", "will", 54, MV), ("b-be", "be using", 88, YS), ("b-rob", "robots.", 76, GRI), ara=20) + satir(116, ("q-will", "Will", 54, MV), ("q-they", "they", 60, GRI), ("q-be", "be using", 88, YS), ("q-rob", "robots?", 80, GRI), ara=20)
    + soz("s-evet", 212, 168, 290, 36, "Yes, they will. / No, they won't.", (312, 222), 17) + bant("SÖYLEŞİ"), yer=300)

IZLE = {
    "baslik": "Gelecekte bir an",
    "hap": [{"i": 1, "c": "Gelecekte o anda {sürüyor|bitmiş} olacak işi anlatır."}, {"i": 3, "c": "Soruda başa {{{will|be}}} geçer."}],
    "bolumler": [
        {"baslik": "Ay'da tatil", "sahne": AY, "adimlar": [
            {"s": "Hayal edelim: Yıl 2040. Ay'da bir otel var!", "vurgu": ["otel"], "isaret": "otel"},
            {"s": "Ece bu otelde. Camdan dünyaya bakıyor.", "ac": ["ece", "dunya"], "vurgu": ["ece"], "isaret": "ece"},
            {"s": "{{In 2040, Ece will be staying on the moon.}} 2040'ta Ece Ay'da kalıyor olacak.", "ac": ["a-ece", "a-will", "a-ing", "a-moon"], "isaret": "ece"},
            {"s": "Kalıp şöyle: {{will be}}, sonra {{-ing}} takılı fiil. Adı {{future continuous}}.", "vurgu": ["a-will", "a-ing"], "isaret": "a-will"},
            {"s": "{{will be}} herkes için aynıdır: {{I will be, she will be, they will be}}.", "ac": ["uclu"], "vurgu": ["uclu"], "isaret": "u2"},
            {"s": "Akılda kalsın: Gelecekteki bir ana git ve çevrene bak.", "kapa": ["a-ece", "a-will", "a-ing", "a-moon", "uclu"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "“Kalıyor” anlamını hangi kutu veriyor? Dokun.", "hedef": "a-ing", "dokun": ["a-ece", "a-will", "a-ing", "a-moon"]},
         "sor": {"soru": "{{At eight o'clock, I will be ____ my book.}} Boşluğa hangisi gelir?", "secenekler": ["{{reading}}", "{{read}}"], "dogru": 0, "ipucu": "O anda iş sürüyor olacak. Fiile ne ekliyorduk?"}},
        {"baslik": "Haftaya bu saatte", "sahne": PLAJ, "adimlar": [
            {"s": "Bugün saat on. Mert sınıfta, matematik dersinde.", "ac": ["k-bug"], "vurgu": ["k-bug"], "isaret": "k-bug"},
            {"s": "Haftaya tatil başlıyor. Aynı saatte Mert başka bir yerde olacak.", "ac": ["k-haf"], "isaret": "k-bug"},
            {"s": "{{This time next week, he'll be sitting on the beach.}} Haftaya bu saatte plajda oturuyor olacak.", "ac": ["t-bir", "t-iki"], "isaret": "t-bas"},
            {"s": "Ne zaman oturdu, ne zaman kalkacak? Bunu söylemiyoruz. Yalnız o anı anlatıyoruz.", "vurgu": ["k-haf"], "isaret": "k-haf"},
            {"s": "Kısaca söyleriz: {{I'll be, he'll be, they'll be}}.", "kapa": ["t-bir", "t-iki"], "ac": ["kisa"], "vurgu": ["kisa"], "isaret": "z2"},
            {"s": "Akılda kalsın: Önce zaman sözünü bul. Hangi andan söz ediyoruz?", "kapa": ["kisa"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Bu cümle hangi resmi anlatıyor? Dokun.", "hedef": "k-haf", "dokun": ["k-bug", "k-haf"]},
         "sor": {"soru": "“Yarın dokuzda uyuyor olacağım” nasıl denir?", "secenekler": ["{{I was sleeping at nine.}}", "{{I'll be sleeping at nine tomorrow.}}"], "dogru": 1, "ipucu": "O an geçmişte mi, gelecekte mi?"}},
        {"baslik": "Belki de robotlar", "sahne": UCAN, "adimlar": [
            {"s": "Kitaptaki söyleşide Chen, 2030 tatillerini anlatıyor.", "vurgu": ["chen"], "isaret": "chen"},
            {"s": "{{We won't be staying at campsites.}} Kamp yerlerinde kalıyor olmayacağız.", "ac": ["k-cad", "t-yok"], "isaret": "chen"},
            {"s": "{{People will be sleeping on flying ships.}} İnsanlar uçan gemilerde uyuyor olacak.", "ac": ["k-gem", "t-var"], "isaret": "chen"},
            {"s": "{{won't}}, {{will not}} sözünün kısasıdır. Arkasından yine {{be}} ve {{-ing}} gelir.", "kapa": ["t-yok", "t-var"], "ac": ["kis"], "vurgu": ["kis"], "isaret": "w2"},
            {"s": "Emin değilsek {{might}} deriz: {{We might be using robots.}} Belki robot kullanıyor olacağız.", "ac": ["t-bel", "rob"], "vurgu": ["rob"], "isaret": "rob"},
            {"s": "Akılda kalsın: Ne kadar eminsin? Kelimeni ona göre seç.", "kapa": ["kis", "t-bel", "rob"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Chen'e göre hangisinde kalıyor olmayacağız? Dokun.", "hedef": "k-cad", "dokun": ["k-cad", "k-gem"]},
         "sor": {"soru": "Emin değilsin. {{I ____ be playing outside at five.}} Hangisi gelir?", "secenekler": ["{{might}}", "{{will}}"], "dogru": 0, "ipucu": "Robotlardan söz ederken hangi kelimeyi kullandık?"}},
        {"baslik": "Katya soruyor", "sahne": SORU, "adimlar": [
            {"s": "Katya, Chen'e gelecekteki otelleri soracak.", "vurgu": ["katya"], "isaret": "katya"},
            {"s": "Önce düz cümle: {{They will be using robots.}} Robot kullanıyor olacaklar.", "ac": ["b-they", "b-will", "b-be", "b-rob", "rob"], "isaret": "rob"},
            {"s": "Şimdi soru: {{Will they be using robots?}} Robot kullanıyor olacaklar mı?", "ac": ["q-will", "q-they", "q-be", "q-rob"], "isaret": "katya"},
            {"s": "{{will}} öne geçti. {{be using}} yerinden hiç kıpırdamadı.", "vurgu": ["q-will"], "isaret": "q-will"},
            {"s": "Kısa cevap: {{Yes, they will.}} Ya da: {{No, they won't.}}", "ac": ["s-evet"], "isaret": "chen"},
            {"s": "Akılda kalsın: Soruda yalnız bir kelime yer değiştirir.", "kapa": ["b-they", "b-will", "b-be", "b-rob", "q-will", "q-they", "q-be", "q-rob", "s-evet"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Alttaki cümlede hangi kutu yer değiştirdi? Dokun.", "hedef": "q-will", "dokun": ["q-will", "q-be", "q-rob"]},
         "sor": {"soru": "“Haftaya çalışıyor olacak mısın?” nasıl sorulur?", "secenekler": ["{{Will you working next week?}}", "{{Will you be working next week?}}"], "dogru": 1, "ipucu": "Yerinden kıpırdamayan iki kelimeyi ara. İkisi de var mı?"}},
    ],
    "kartlar": {
        "will be + -ing": {"bolum": 0, "kadar": 4, "vurgu": ["a-will", "a-ing"], "klip": [0, 5]},
        "this time next week": {"bolum": 1, "kadar": 3, "vurgu": ["t-bir"], "klip": [0, 4]},
        "won't be + -ing": {"bolum": 2, "kadar": 2, "vurgu": ["t-yok"], "klip": [0, 4]},
        "Will … be + -ing?": {"bolum": 3, "kadar": 4, "vurgu": ["q-will"], "klip": [1, 5]},
        "may / might be + -ing": {"bolum": 2, "kadar": 5, "vurgu": ["t-bel"], "klip": [3, 5]},
    },
}
