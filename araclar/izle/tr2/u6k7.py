# Türkçe 2. dönem u6k7 — Üç Soru: Olay Örgüsü ve Mesaj · İzle verisi (kitap s. 148–151, 154)
# Kaynak: s. 148–150 (Lev Tolstoy, "Üç Soru"), s. 151 (metin soruları), s. 154 (sorun ve çözüm). Kısa sözler alıntıdır; olay örgüsü ve mesaj yorumu bizimdir.
# Yaralı adam yumuşak gösterilir: yara ve kan çizilmez, yalnız mendil ve su görünür.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hak.py")).items() if not k.startswith("__")})
soru = lambda id_, x, renk, ic: g(id_, f"<rect x='{x - 56}' y='40' width='112' height='62' rx='13' fill='{renk}' stroke='#fff' stroke-width='2.5'/>" + ic, gizli=False, tik=True)
SORULAR = soru("q-zaman", 76, MAVI, koy(saat(8, 0, 22), 76, 71)) + soru("q-kim", 200, MOR, koy(kisi(-20, 0, "#ffb35c", .95) + kisi(0, 0, "#57d68d", .95) + kisi(20, 0, "#ff8fb3", .95), 200, 92)) + soru("q-is", 324, TURUNCU, T(324, 88, "★", 46, "#ffd166"))
cev = lambda id_, x, s, w=112, boy=16: g(id_, f"<rect x='{x - w / 2}' y='108' width='{w}' height='30' rx='9' fill='#fff' stroke='{SARI}' stroke-width='2'/>" + T(x, 129, s, boy, KOYU))
ORM = lambda gok, yer: f"<rect width='400' height='300' fill='{gok}'/>" + "".join(koy(agac(), x, 214, k) for x, k in ((22, 1.9), (70, 1.5), (300, 1.6), (346, 2), (386, 1.6))) + f"<path d='M0,204 Q120,190 220,202 T400,198 V300 H0 Z' fill='{yer}'/>"

SARAY = sahne("Saraydaki üç soru", "<rect width='400' height='300' fill='#4a3560'/><rect y='246' width='400' height='54' fill='#8a5a44'/><path d='M60,246 H150 L166,300 H44 Z' fill='#a3343c'/>" + SORULAR
    + cev("n-zaman", 76, "Ne zaman?") + cev("n-kim", 200, "Kimler?") + cev("n-is", 324, "Hangi iş?")
    + g("kral", koy(taht(), 104, 262, .92) + koy(kral(), 104, 268, 1.7), gizli=False)
    + g("bilgin", "".join(koy(balon(b), x, 204, .8) + koy(kisi(0, 0, c, 1.45, sapka="kavuk"), x, 276) for x, b, c in ((218, "#ffd166", "#2f7a5a"), (286, "#9fe0b8", "#3b6fc4"), (354, "#ffb3c6", "#8a6bb8")))) + bant("SARAYDAKİ ÜÇ SORU"))

ORMAN = sahne("Ormandaki kulübe", ORM("#7fb3d8", "#5a9a5e") + g("kulube", koy(kulube(), 226, 222, 1.25), gizli=False)
    + g("muhafiz", koy(at("#8a5a3a", "#4a2f1c", KOYU), 60, 268, .8) + koy(muhafiz(1.35), 122, 274), gizli=False, tik=True)
    + g("tarh1", koy(tarh(), 236, 292, .95)) + g("tarh2", koy(tarh(), 326, 292, .95)) + g("kesis", koy(kesis(1.55), 352, 270), gizli=False, tik=True) + g("kurek", koy(kurek(), 306, 268, 1), gizli=False)
    + g("kral", koy(koylukral(1.55), 266, 270), gizli=False) + serit("s-yor", 60, "“Yoruldun, küreği bana ver …”") + bant("ORMANDAKİ KULÜBE"))

AKSAM = sahne("Koşan yabancı", ORM("#e08a5a", "#4f8a58") + g("gun", koy(gunes(20), 116, 150), gizli=False) + g("gece", "<rect width='400' height='300' fill='#0f1530' fill-opacity='.62'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='2' fill='#fff'/>" for x, y in ((60, 60), (130, 44), (196, 74), (262, 50), (330, 78)))) + g("sabah", ORM("#a9d4ee", "#5a9a5e"))
    + koy(kulube(), 200, 222, 1.45) + g("adam", koy(sakalli(1.6), 316, 274), gizli=False, tik=True) + g("kral", koy(koylukral(1.6), 92, 274), gizli=False, tik=True)
    + g("mendil", koy(mendil(), 160, 284, 1.25), tik=True) + g("su", koy(su(), 214, 288, 1.25), tik=True) + g("kurek", koy(kurek(), 42, 280, .95), gizli=False, tik=True)
    + serit("s-bag", 60, "“Bağışla beni!”", w=200) + bant("KOŞAN YABANCI"))

CEVAP = sahne("Son sorular", ORM("#8fc4e6", "#5a9a5e") + SORULAR + cev("a-zaman", 76, "şu an") + cev("a-kim", 200, "yanındaki") + cev("a-is", 324, "iyilik")
    + g("tarhlar", koy(tarh(True), 200, 256, 1) + koy(tarh(True), 200, 290, 1), gizli=False) + g("kral", koy(koylukral(1.6), 92, 280), gizli=False, tik=True) + g("kesis", koy(kesis(1.6), 280, 280), gizli=False, tik=True) + g("adam", koy(sakalli(1.4), 356, 272), gizli=False, tik=True) + bant("SON SORULAR"))

IZLE = {
    "baslik": "Kral cevabı arıyor",
    "hap": [{"i": 1, "c": "Bilginlerin cevapları {birbirini tutmaz|hep aynıdır}."}, {"i": 4, "c": "En önemli vakit {şu andır|yarındır}."}],
    "bolumler": [
        {"baslik": "Saraydaki üç soru", "sahne": SARAY, "adimlar": [
            {"s": "Bir kral şöyle düşündü: Üç şeyi bilirsem hiçbir işte başarısız olmam.", "vurgu": ["kral"], "isaret": "kral"},
            {"s": "Birincisi, bir işe başlamanın doğru zamanı.", "ac": ["n-zaman"], "vurgu": ["q-zaman"], "isaret": "q-zaman"},
            {"s": "İkincisi, sözünü dinleyeceği en gerekli insanlar. Üçüncüsü, yapılacak en önemli iş.", "ac": ["n-kim", "n-is"], "vurgu": ["q-kim", "q-is"], "isaret": "q-kim"},
            {"s": "Cevabı öğretene büyük bir ödül vadetti. Bilginler saraya geldi.", "ac": ["bilgin"], "vurgu": ["bilgin"], "isaret": "bilgin"},
            {"s": "Ama her bilgin başka bir şey söyledi. Kral hiçbirini kabul etmedi.", "vurgu": ["bilgin"], "isaret": "bilgin"},
            {"s": "Akılda kalsın: Hikâye, kralın üç sorusuyla başlar.", "kapa": ["n-zaman", "n-kim", "n-is"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 4],
         "ara": {"sonra": 2, "soru": "“Şimdi mi, yarın mı?” hangi karta girer? Dokun.", "hedef": "q-zaman", "dokun": ["q-zaman", "q-kim", "q-is"], "gizle": ["n-zaman", "n-kim", "n-is"]},
         "sor": {"soru": "“Bilim”, “savaş becerisi” cevapları hangi soru için verildi?", "secenekler": ["En gerekli insanlar", "En önemli iş"], "dogru": 1, "ipucu": "Bunlar birer kişi mi, birer uğraş mı?"}},
        {"baslik": "Ormandaki kulübe", "sahne": ORMAN, "adimlar": [
            {"s": "Kral, ormanda yaşayan bilge bir keşişe danışmaya karar verdi.", "vurgu": ["kesis"], "isaret": "kesis"},
            {"s": "Keşiş yalnız sıradan halkı kabul ederdi. Kral köylü gibi giyindi, atından indi, muhafızını geride bıraktı.", "vurgu": ["muhafiz"], "isaret": "muhafiz"},
            {"s": "Keşiş toprağı kazıyordu. Zayıftı, her vuruşta soluk soluğa kalıyordu.", "vurgu": ["kesis", "kurek"], "isaret": "kesis"},
            {"s": "Kral üç sorusunu sordu. Keşiş dinledi ama cevap vermedi, kazmaya devam etti.", "vurgu": ["kral"], "isaret": "kral"},
            {"s": "Kral, yoruldun, küreği bana ver, dedi. Sonra iki tarh kazdı.", "ac": ["s-yor", "tarh1", "tarh2"], "vurgu": ["kurek", "tarh1", "tarh2"], "isaret": "kurek"},
            {"s": "Akılda kalsın: Kral, cevap beklerken keşişe yardım etti.", "kapa": ["s-yor"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Kral yanına kimi almadı? Dokun.", "hedef": "muhafiz", "dokun": ["muhafiz", "kesis"]},
         "sor": {"soru": "Kral ilk kez sorunca keşiş ne yaptı?", "secenekler": ["Susup kazmaya devam etti", "Üç soruyu da cevapladı"], "dogru": 0, "ipucu": "Kralın sorularını sorduğu cümleyi hatırla."}},
        {"baslik": "Koşan yabancı", "sahne": AKSAM, "adimlar": [
            {"s": "Güneş batarken ormandan sakallı bir adam koşarak geldi. Yaralıydı, yere yığıldı.", "vurgu": ["adam"], "isaret": "adam"},
            {"s": "Kral yarayı temizledi. Kendi mendili ve keşişin havlusuyla sardı, adama su verdi.", "ac": ["mendil", "su"], "vurgu": ["mendil", "su"], "isaret": "mendil"},
            {"s": "Hava karardı. Kral ve keşiş adamı kulübeye taşıdı. Kral çok yorulmuştu, eşikte uyuyakaldı.", "kapa": ["mendil", "su", "gun"], "ac": ["gece"], "vurgu": ["kral"], "isaret": "kral"},
            {"s": "Sabah kral uyandı. Adam ona, bağışla beni, dedi. Kral onu tanımıyordu.", "kapa": ["gece"], "ac": ["sabah", "s-bag"], "vurgu": ["adam"], "isaret": "adam"},
            {"s": "Meğer adam, krala saldırmak için gelmişti. Ama kral onun yarasını sarınca barıştılar.", "vurgu": ["adam", "kral"], "isaret": "adam"},
            {"s": "Akılda kalsın: Bir olay öbürünü doğurur. Sıraya dikkat et.", "kapa": ["s-bag"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3, 4],
         "ara": {"sonra": 1, "soru": "Yarayı sarmak için kullanılan ne? Dokun.", "hedef": "mendil", "dokun": ["mendil", "su", "kurek"]},
         "sor": {"soru": "Adamın krala düşmanlığı neden bitti?", "secenekler": ["Kral ona ödül verdiği için", "Kral ona yardım ettiği için"], "dogru": 1, "ipucu": "Akşam kulübenin önünde olanları hatırla."}},
        {"baslik": "Son sorular", "sahne": CEVAP, "adimlar": [
            {"s": "Kral gitmeden sorularını son kez sordu. Tohum eken keşiş, sen zaten cevabını aldın, dedi.", "vurgu": ["kesis"], "isaret": "kesis"},
            {"s": "Önemli olan tek vakit, şu andır. Çünkü gücümüz yalnız içinde bulunduğumuz zamana yeter.", "ac": ["a-zaman"], "vurgu": ["q-zaman"], "isaret": "q-zaman"},
            {"s": "En gerekli insan, o an yanında olandır. Kral için bu, önce keşiş, sonra yaralı adamdı.", "ac": ["a-kim"], "vurgu": ["q-kim"], "isaret": "q-kim"},
            {"s": "En önemli iş de ona iyilik yapmaktır.", "ac": ["a-is"], "vurgu": ["q-is"], "isaret": "q-is"},
            {"s": "Kral cevabı bilginlerden duyamamıştı. Kazarken ve yardım ederken yaşayarak öğrendi.", "vurgu": ["kral"], "isaret": "kral"},
            {"s": "Akılda kalsın: Şimdi, yanındaki insana iyilik yap.", "kapa": ["a-zaman", "a-kim", "a-is"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Kral kazarken yanında kim vardı? Dokun.", "hedef": "kesis", "dokun": ["kesis", "adam"], "gizle": ["a-zaman", "a-kim"]},
         "sor": {"soru": "Keşiş cevabı nasıl açıkladı?", "secenekler": ["Yaşanan olayları hatırlatarak", "Kralı bilginlere geri göndererek"], "dogru": 0, "ipucu": "“Sen zaten cevabını aldın.” sözünü düşün."}},
    ],
    "kartlar": {
        "Kralın Üç Sorusu": {"bolum": 0, "kadar": 3, "vurgu": ["q-zaman", "q-kim", "q-is"], "klip": [0, 2]},
        "Bilginlerin Cevapları": {"bolum": 0, "kadar": 5, "vurgu": ["bilgin"], "klip": [3, 4]},
        "Sade Kıyafet": {"bolum": 1, "kadar": 2, "vurgu": ["kral"], "klip": [0, 1]},
        "Kürek ve Tarhlar": {"bolum": 1, "kadar": 5, "vurgu": ["kurek", "tarh1", "tarh2"], "klip": [2, 4]},
        "Yaralıya Yardım": {"bolum": 2, "kadar": 2, "vurgu": ["mendil", "su"], "klip": [0, 3]},
        "Keşişin Cevabı": {"bolum": 3, "kadar": 4, "vurgu": ["q-zaman", "q-kim", "q-is"], "klip": [1, 3]},
        "Sorundan Çözüme": {"bolum": 3, "kadar": 5, "vurgu": ["kral"], "klip": [0, 4]},
    },
}
