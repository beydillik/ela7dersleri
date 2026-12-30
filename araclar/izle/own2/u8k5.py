# Own It 2. dönem u8k5 — have to, must, need to · İzle verisi (SB s. 99, WB s. 102). Havuz kuralları fikri WB s. 103'ten; cümleler bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_okul.py")).items() if not k.startswith("__")})
GRI, YS, TR, KR, MV = "#5c6a8c", "#2f7a5a", "#b8661a", "#b8434e", "#3b6fc4"
ic = f"<rect width='400' height='300' fill='#3d6a9c'/><rect y='236' width='400' height='64' fill='#8fa9c4'/>"
EC = lambda k=1.9: kisi(0, 0, "#e0565b", k)

KAPI = sahne("Havuzun kapısı", ic + koy(kapi("#4fb8a8"), 200, 238, 1.3) + g("levha", koy(gerek(koy(bone("#ffd166"), 0, 12, .95), 42), 318, 190), gizli=False) + g("ece", koy(EC(), 86, 286), gizli=False)
    + serit("t-kural", 62, "You have to wear a cap.", 19, w=270) + satir(62, ("a-she", "She", 56, GRI), ("a-has", "has to", 74, YS), ("a-wear", "wear", 64, GRI), ("a-cap", "a cap", 66, GRI), ara=20)
    + g("tab", kel("t1", 118, 112, "I, you, we, they: have to", 212, MV, gizli=False, boy=16) + kel("t2", 316, 112, "he, she: has to", 144, YS, gizli=False, boy=16)) + serit("t-soru", 112, "Does she have to wear a cap?", 18, w=290) + bant("HAVUZUN KAPISI"), yer=300)

CANTA = sahne("Ece'nin çantası", ic + g("canta", koy(sira(150), 236, 282, 1.3) + koy(dericanta(), 286, 260, 1.05), gizli=False) + g("goz", koy(gozluk(True), 190, 244, .9), gizli=False) + g("ece", koy(EC(), 70, 288), gizli=False)
    + g("saat", koy(saat(9, 55, 26), 356, 190)) + soz("s-need", 178, 70, 280, 42, "I need to buy new goggles.", (88, 216), 18) + soz("s-must", 262, 132, 160, 42, "I must hurry!", (92, 224), 18, MV, "#fff")
    + g("uclu", kel("u1", 84, 70, "I must", 84, MV, gizli=False) + kel("u2", 200, 70, "she must", 100, MV, gizli=False) + kel("u3", 318, 70, "they must", 104, MV, gizli=False)) + g("yanlis", kel("y1", 176, 124, "must to hurry", 140, KR, gizli=False) + koy(carpi(12), 272, 124)) + bant("SOYUNMA ODASI"), yer=300)

LEVHA = sahne("Havuz kenarı", ic + koy(havuz(170), 306, 292) + g("islak", "<ellipse cx='150' cy='284' rx='56' ry='8' fill='#cfe9ff' fill-opacity='.9'/><ellipse cx='176' cy='262' rx='18' ry='4' fill='#cfe9ff' fill-opacity='.9'/>", gizli=False)
    + g("kaan", koy(kosan("#ff9f5a"), 150, 272, 1.7), gizli=False) + g("gorevli", koy(kisi(0, 0, "#2f7a5a", 2.1), 48, 288)) + soz("s-run", 104, 172, 172, 40, "You mustn't run!", (56, 208), 18)
    + g("k-kos", koy(yasak(koy(kosan("#1b2340"), 0, 17, .95), 38), 258, 106), tik=True) + g("k-dus", koy(gerek(dus(), 38), 352, 106), tik=True)
    + kel("z-run", 92, 62, "You mustn't run.", 158, KR, boy=16) + kel("z-dus", 102, 106, "You must have a shower.", 188, MV, boy=15) + kel("z-uzun", 104, 62, "mustn't = must not", 178, KR, boy=17) + bant("HAVUZ KENARI"), yer=300)

HAVLU = sahne("Havlu dolabı", ic + g("raf", koy(havlurafi(), 326, 286, 1.2), gizli=False) + g("ece", koy(EC(), 84, 288), gizli=False) + g("kendi", koy(havlu("#ff7a9a"), 128, 262, .95))
    + serit("t-hav", 62, "You don't have to bring a towel.", 19, w=330) + serit("t-hav2", 110, "You don't need to bring a towel.", 19, w=330)
    + g("k-run", "<rect x='26' y='44' width='348' height='38' rx='10' fill='#b8434e' stroke='#fff' stroke-width='2'/>" + T(200, 69, "You mustn't run.", 19), tik=True) + g("k-hav", "<rect x='26' y='102' width='348' height='38' rx='10' fill='#5c6a8c' stroke='#fff' stroke-width='2'/>" + T(200, 127, "You don't have to bring a towel.", 19), tik=True)
    + g("e-yas", T(330, 69, "yasak", 16, SARI)) + g("e-ger", koy(etiket(0, 0, "gerek yok", 92), 200, 164)) + bant("HAVLU DOLABI"), yer=300)

IZLE = {
    "baslik": "Havuzun kuralları",
    "hap": [{"i": 2, "c": "{{mustn't}}: {yasak|gerek yok}, yapma."}, {"i": 3, "c": "{{don't have to}}: {gerek yok|yasak}."}],
    "bolumler": [
        {"baslik": "Kapıdaki levha", "sahne": KAPI, "adimlar": [
            {"s": "Ece yüzmeye geldi. Kapıda mavi bir levha var.", "vurgu": ["levha"], "isaret": "levha"},
            {"s": "Kural şu: {{You have to wear a cap.}} Bone takmak zorundasın.", "ac": ["t-kural"], "isaret": "levha"},
            {"s": "Ece için şöyle deriz: {{She has to wear a cap.}} Ece bone takmak zorunda.", "kapa": ["t-kural"], "ac": ["a-she", "a-has", "a-wear", "a-cap"], "isaret": "ece"},
            {"s": "{{I, you, we, they}} ile {{have to}}. {{he, she}} ile {{has to}}. Fiil hep yalın.", "ac": ["tab"], "vurgu": ["a-has"], "isaret": "t2"},
            {"s": "Soruda başa {{does}} gelir, {{have}} yalın kalır: {{Does she have to wear a cap?}}", "kapa": ["tab"], "ac": ["t-soru"], "vurgu": ["t-soru"], "isaret": "t-soru"},
            {"s": "Akılda kalsın: Cümlede kimin olduğuna bak, sonra seç.", "kapa": ["a-she", "a-has", "a-wear", "a-cap", "t-soru"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "“Zorunda” anlamını hangi kutu veriyor? Dokun.", "hedef": "a-has", "dokun": ["a-she", "a-has", "a-wear", "a-cap"]},
         "sor": {"soru": "{{We ____ feed the cat every morning.}} Boşluğa hangisi gelir?", "secenekler": ["{{has to}}", "{{have to}}"], "dogru": 1, "ipucu": "Özne kim? Bir kişi mi, birden çok kişi mi?"}},
        {"baslik": "Ece'nin çantası", "sahne": CANTA, "adimlar": [
            {"s": "Ece çantasını açtı. Yüzücü gözlüğü kırılmış!", "vurgu": ["goz"], "isaret": "goz"},
            {"s": "{{I need to buy new goggles.}} Yeni gözlük almam gerekiyor.", "ac": ["s-need"], "isaret": "ece"},
            {"s": "Saate baktı. Yüzme dersi beş dakika sonra!", "ac": ["saat"], "vurgu": ["saat"], "isaret": "saat"},
            {"s": "{{I must hurry!}} Acele etmeliyim!", "ac": ["s-must"], "isaret": "ece"},
            {"s": "{{must}} herkes için aynıdır: {{I must, she must, they must}}.", "kapa": ["s-need", "s-must"], "ac": ["uclu"], "vurgu": ["uclu"], "isaret": "u2"},
            {"s": "{{must}} kelimesinden sonra {{to}} gelmez. {{I must hurry}} doğru.", "ac": ["yanlis"], "vurgu": ["yanlis"], "isaret": "yanlis"},
            {"s": "Akılda kalsın: {{need to}} ve {{must}} yapılması gereken işi anlatır.", "kapa": ["uclu", "yanlis"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Gözlük için hangi sözü söyledi? Dokun.", "hedef": "s-need", "dokun": ["s-need", "s-must"]},
         "sor": {"soru": "{{I ____ call Grandma tonight.}} Boşluğa hangisi gelir?", "secenekler": ["{{must}}", "{{must to}}"], "dogru": 0, "ipucu": "Ece saate bakınca ne dedi? {{must}} kelimesinden hemen sonra ne geldi?"}},
        {"baslik": "Islak zemin", "sahne": LEVHA, "adimlar": [
            {"s": "Havuzun kenarı ıslak. Kaan burada koşuyor!", "vurgu": ["kaan"], "isaret": "kaan"},
            {"s": "Görevli seslendi: {{You mustn't run!}} Koşma! Çünkü kayıp düşebilir.", "ac": ["gorevli", "s-run"], "isaret": "gorevli"},
            {"s": "Kenarda iki levha var. Biri “yap”, öteki “yapma” diyor.", "ac": ["k-kos", "k-dus"], "isaret": "gorevli"},
            {"s": "{{You mustn't run. You must have a shower.}} Koşmak yasak. Duş almak zorunlu.", "kapa": ["s-run"], "ac": ["z-run", "z-dus"], "isaret": "k-dus"},
            {"s": "{{mustn't}} sözünün uzunu {{must not}}. Herkes için aynıdır: {{she mustn't, they mustn't}}.", "kapa": ["z-run", "z-dus"], "ac": ["z-uzun"], "isaret": "z-uzun"},
            {"s": "Akılda kalsın: Olumsuz {{must}} çok güçlü bir sözdür.", "kapa": ["z-uzun"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "“Yapma” diyen levha hangisi? Dokun.", "hedef": "k-kos", "dokun": ["k-kos", "k-dus"]},
         "sor": {"soru": "{{You mustn't feed the ducks.}} Bu ne demek?", "secenekler": ["Ördekleri beslemek zorunda değilsin.", "Ördekleri beslemek yasak."], "dogru": 1, "ipucu": "Görevli bu sözü Kaan'a neden söylemişti?"}},
        {"baslik": "Havlu dolabı", "sahne": HAVLU, "adimlar": [
            {"s": "Dolapta temiz havlular var. Herkes bir tane alabilir.", "vurgu": ["raf"], "isaret": "raf"},
            {"s": "{{You don't have to bring a towel.}} Havlu getirmene gerek yok.", "ac": ["t-hav"], "isaret": "raf"},
            {"s": "Ama Ece kendi havlusunu getirmiş. Olur mu? Olur! İsteyen getirir.", "ac": ["kendi"], "vurgu": ["kendi"], "isaret": "kendi"},
            {"s": "{{You don't need to bring a towel}} da aynı anlama gelir.", "ac": ["t-hav2"], "isaret": "t-hav2"},
            {"s": "Şimdi iki cümleyi yan yana koyalım. {{You mustn't run. You don't have to bring a towel.}}", "kapa": ["t-hav", "t-hav2"], "ac": ["k-run", "k-hav"], "isaret": "ece"},
            {"s": "{{mustn't}} yasak demek. {{don't have to}} ise gerek yok demek. Karıştırma!", "ac": ["e-yas", "e-ger"], "isaret": "k-hav"},
            {"s": "Akılda kalsın: Kendine sor. Yasak mı, yoksa gerek mi yok?", "kapa": ["k-run", "k-hav", "e-yas", "e-ger"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 4, "soru": "Hangisinde seçim sana kalmış? Dokun.", "hedef": "k-hav", "dokun": ["k-run", "k-hav"]},
         "sor": {"soru": "Yarın tatil. {{I ____ get up early.}} Boşluğa hangisi gelir?", "secenekler": ["{{don't have to}}", "{{mustn't}}"], "dogru": 0, "ipucu": "Tatilde erken kalksan biri sana kızar mı?"}},
    ],
    "kartlar": {
        "have to": {"bolum": 0, "kadar": 4, "vurgu": ["a-has"], "klip": [1, 4]},
        "must": {"bolum": 1, "kadar": 4, "vurgu": ["s-must"], "klip": [2, 6]},
        "need to": {"bolum": 1, "kadar": 2, "vurgu": ["s-need"], "klip": [0, 2]},
        "mustn't": {"bolum": 2, "kadar": 2, "vurgu": ["s-run"], "klip": [0, 4]},
        "don't have to": {"bolum": 3, "kadar": 3, "vurgu": ["t-hav"], "klip": [0, 4]},
        "Do I have to …?": {"bolum": 0, "kadar": 5, "vurgu": ["t-soru"], "klip": [2, 5]},
    },
}
