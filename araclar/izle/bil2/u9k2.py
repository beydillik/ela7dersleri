# Teknoloji ve Tasarım 2. dönem u9k2 — Yapay Zekâ Nasıl Öğrenir? · İzle verisi (31 Aralık 2026)
# Kaynak: MEB programı ünite 1445 (TT.7.9.1–2); eğitim ve test verisi: TÜBİTAK ortaokul yapay zekâ kitabı; tek tip örnek: Experience AI. Kedi–köpek örneği programdan, çizimler temsilî.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_zeka.py")).items() if not k.startswith("__")})
bosluk = lambda x, y, w, h: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='#fff' fill-opacity='0'/>"
SRI, GRI, BYZ, SYH = "#f2a65a", "#9aa4b8", "#f7f7fb", "#5b5b70"
KF = lambda r: koy(kedi(r), 0, 2, .95); DF = lambda r="#c08a55", k="#7a4f2a", s=False: koy(kopekyuz(r, k, s), 0, 0, .95)

OGR = sahne("Çocuk ve robot kediyi öğreniyor", "<path d='M200,36 V232' stroke='#5c78ad' stroke-width='3' stroke-dasharray='8 7'/>"
    + g("cocuk", koy(cocuk("#2f9e6e"), 50, 262, 1.9)) + g("kediler", koy(kedi(SRI), 46, 92, 1.05) + koy(kedi(GRI), 122, 92, 1.05))
    + g("yeni", koy(kedi(SYH), 138, 184, 1.3) + tikli(170, 148, 12))
    + g("robot", koy(robotcuk(), 246, 268, 1.7))
    + g("yigin", "".join(koy(foto(KF(r) if t else DF(r)), x, y, .56) for x, y, r, t in ((232, 74, SRI, 1), (276, 74, GRI, 1), (320, 74, SYH, 1), (364, 74, BYZ, 1), (232, 116, GRI, 1), (276, 116, BYZ, 1), (320, 116, SRI, 1), (364, 116, GRI, 1), (276, 158, SYH, 1), (320, 158, GRI, 1), (364, 158, SRI, 1))))
    + g("piksel", "".join(f"<rect x='{312 + 13 * i}' y='{198 + 13 * j}' width='12' height='12' fill='{c}'/>" for j, sat in enumerate(("gsggsg", "gssssg", "gkskgg", "ggpggg")) for i, c in enumerate({"g": "#cfe6ff", "s": SRI, "k": KOYU, "p": "#e0565b"}[h] for h in sat[:4])) + ok(272, 208, 304, 212, SARI, 4))
    + bant("İKİ ÖĞRENCİ"), yer=232)

FT = ((70, 86, 1), (164, 86, 0), (258, 86, 1), (70, 196, 0), (164, 196, 1), (258, 196, 0)); RN = (SRI, "#c08a55", GRI, "#e6d3a8", SYH, "#8a5a2e")
ETI = sahne("Fotoğraflara etiket yazılıyor", "".join(g(f"f{i + 1}", koy(foto(KF(RN[i]) if t else DF(RN[i], "#5a3a22")), x, y, .95) + bosluk(x - 36, y - 34, 72, 88), tik=True) for i, (x, y, t) in enumerate(FT))
    + g("adlar", "".join(koy(etiketi("kedi" if t else "köpek"), x, y, .95) for i, (x, y, t) in enumerate(FT) if i != 4))
    + g("dogru5", koy(etiketi("kedi"), 164, 196, .95)) + g("yanlis5", koy(etiketi("köpek"), 164, 196, .95))
    + g("robot", koy(robotcuk(), 344, 196, 1.75)) + g("bak", koy(buyutec(), 330, 84, 1.3)) + bant("ROBOTUN DERSİ"), yer=300, gok="#24406e")

ORU = sahne("Robot ortak özellikleri arıyor", g("kedib", koy(kedi(SRI), 88, 124, 2.5) + bosluk(20, 50, 136, 130), tik=True) + g("kopekb", koy(kopekyuz(), 236, 124, 2.4) + bosluk(168, 50, 136, 130), tik=True)
    + g("ozk", "<g fill='none' stroke='#ffd166' stroke-width='5'><circle cx='56' cy='78' r='21'/><circle cx='120' cy='78' r='21'/><circle cx='88' cy='137' r='14'/></g>")
    + g("ozd", "<g fill='none' stroke='#8fe0b0' stroke-width='5'><ellipse cx='182' cy='118' rx='19' ry='40'/><ellipse cx='290' cy='118' rx='19' ry='40'/><ellipse cx='236' cy='143' rx='31' ry='26'/></g>")
    + g("orn", koy(kedi(GRI), 40, 250, .8) + koy(kedi(SYH), 88, 250, .8) + koy(kedi(BYZ), 136, 250, .8) + koy(kopekyuz("#e6d3a8"), 190, 250, .8) + koy(kopekyuz("#8a5a2e", "#4a2f1a"), 238, 250, .8) + koy(kopekyuz("#cfcfe0", SYH), 286, 250, .8))
    + g("robot", koy(robotcuk(), 354, 200, 1.5))
    + g("yenif", koy(foto(koy(kedi("#d8b98a"), 0, 2, .95)), 88, 250, .85) + ok(128, 250, 158, 250) + koy(f"<rect x='-42' y='-16' width='84' height='32' rx='9' fill='#fff' stroke='{KOYU}' stroke-width='1.6'/>" + T(0, 6, "kedi", 18, KOYU), 208, 250))
    + g("sasir", koy(foto(koy(kopekyuz("#cfcfe0", SYH, True), 0, 0, .95)), 88, 250, .85) + ok(128, 250, 158, 250) + koy(f"<rect x='-42' y='-16' width='84' height='32' rx='9' fill='#fff' stroke='{KOYU}' stroke-width='1.6'/>" + T(0, 7, "?", 21, KOYU), 208, 250))
    + bant("NEYE BAKIYOR?"), yer=300, gok="#24406e")

TS = ((116, KF("#d8b98a")), (216, DF("#b5b5c5", "#6b6b80")), (316, KF(BYZ)))
TST = sahne("Robotun sınavı", "".join(g(f"t{i + 1}", koy(foto(ic), x, 94) + bosluk(x - 36, 58, 72, 70), tik=True) for i, (x, ic) in enumerate(TS))
    + g("ilk2", koy(etiketi("kedi", "#fff"), 116, 94) + tikli(149, 62, 11) + koy(etiketi("köpek", "#fff"), 216, 94) + tikli(249, 62, 11))
    + g("hatali", koy(etiketi("köpek", "#fff"), 316, 94) + "<circle cx='349' cy='62' r='13' fill='#fff'/>" + koy(carpi(), 349, 62, .6))
    + g("robot", koy(robotcuk(), 40, 262, 1.6))
    + g("egitim", "".join(koy(foto(ic), x, 222, .72) for x, ic in ((112, KF(SRI)), (170, KF(GRI)), (228, DF()), (286, DF(BYZ, "#dcdce8")))))
    + g("ekle", "".join(koy(foto(koy(kedi(BYZ), 0, 6, .78), "#ffe3b8"), x, 222, .72) for x in (344,)) + f"<path d='M344,186 v-16 M336,178 h16' stroke='#8fe0b0' stroke-width='5' stroke-linecap='round'/>")
    + g("bildi", koy(etiketi("kedi", "#fff"), 316, 94) + tikli(349, 62, 11))
    + bant("SINAV ZAMANI"), yer=300, gok="#34588f")

IZLE = {
    "baslik": "Yapay zekâ nasıl öğrenir?",
    "hap": [{"i": 1, "c": "Etiket, fotoğrafta {ne|kaç kişi} olduğunu söyler."}, {"i": 4, "c": "Test verisi, robotun {hiç|çok} görmediği örneklerdir."}],
    "bolumler": [
        {"baslik": "İki öğrenci", "sahne": OGR, "adimlar": [
            {"s": "Küçük bir çocuk, kediyi tanımayı nasıl öğrenir?", "ac": ["cocuk"], "vurgu": ["cocuk"], "isaret": "cocuk"},
            {"s": "Birkaç kedi görür. Kulağına, bıyığına ve sesine dikkat eder.", "ac": ["kediler"], "vurgu": ["kediler"], "isaret": "kediler"},
            {"s": "Sonra hiç görmediği siyah bir kediyi de tanır.", "ac": ["yeni"], "vurgu": ["yeni"], "isaret": "yeni"},
            {"s": "Bu robot ise kediyi tanımak için pek çok fotoğraf ister.", "ac": ["robot", "yigin"], "vurgu": ["yigin"], "isaret": "yigin"},
            {"s": "Kediyi sevemez, sesini duymaz. Yalnız fotoğraftaki renkli noktalara bakar.", "ac": ["piksel"], "vurgu": ["piksel"], "isaret": "piksel"},
            {"s": "Akılda kalsın: İkisi de örneklerden öğrenir, ama farklı yolla.", "kapa": ["piksel"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Yeni bir meyveyi yalnız iki kez gördü, sonra tanıdı. Bu kim olabilir?", "secenekler": ["Çocuk", "Robot"], "dogru": 0, "ipucu": "“Birkaç” sözü geçen cümleyi hatırla."}},
        {"baslik": "Robotun dersi", "sahne": ETI, "adimlar": [
            {"s": "Robotu eğitelim. Önce kedi ve köpek fotoğrafları topluyoruz.", "ac": ["f1", "f2", "f3", "f4", "f5", "f6"], "isaret": "f1"},
            {"s": "Her fotoğrafın altına, içinde ne olduğunu yazıyoruz. Buna etiket denir.", "ac": ["adlar", "dogru5"], "vurgu": ["adlar", "dogru5"], "isaret": "f2"},
            {"s": "Etiketli fotoğrafların hepsine birden eğitim verisi denir.", "vurgu": ["f1", "f2", "f3", "f4", "f5", "f6"], "isaret": "f4"},
            {"s": "Robot onları tek tek inceler. Senin çözümlü örneklere bakman gibi.", "ac": ["robot", "bak"], "vurgu": ["robot"], "isaret": "bak"},
            {"s": "Dur! Bir etiket yanlış yazılmış. Böyle kalırsa robot da yanlış öğrenir.", "kapa": ["dogru5", "bak"], "ac": ["yanlis5"], "isaret": "robot"},
            {"s": "Etiketi düzelttik. Şimdi robot doğru öğrenebilir.", "kapa": ["yanlis5"], "ac": ["dogru5"], "vurgu": ["dogru5"], "isaret": "f5"},
            {"s": "Akılda kalsın: Örnekler doğruysa robot da doğru öğrenir.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 4, "soru": "Hangi fotoğrafın adı yanlış? Dokun.", "hedef": "f5", "dokun": ["f2", "f3", "f5", "f6"]},
         "sor": {"soru": "Meyveleri tanıyan bir robot eğitiyoruz. Elma fotoğrafına hangi etiketi yazarız?", "secenekler": ["“Güzel fotoğraf”", "“Elma”"], "dogru": 1, "ipucu": "Fotoğrafın altına yazılan sözden bahseden cümleyi hatırla."}},
        {"baslik": "Neye bakıyor?", "sahne": ORU, "adimlar": [
            {"s": "Robot fotoğraflarda ne arıyor? Yakından bakalım.", "ac": ["kedib", "kopekb", "robot"], "isaret": "robot"},
            {"s": "Kedilerde sık sık sivri kulak ve küçük burun görüyor.", "ac": ["ozk"], "vurgu": ["ozk"], "isaret": "kedib"},
            {"s": "Köpeklerin çoğunda sarkık kulak ve büyük burun görüyor.", "ac": ["ozd"], "vurgu": ["ozd"], "isaret": "kopekb"},
            {"s": "Başka fotoğraflarda da aynısı var. Tekrar eden bu ortak özelliklere örüntü denir.", "ac": ["orn"], "vurgu": ["orn"], "isaret": "orn"},
            {"s": "Yeni bir fotoğraf geldi. Robot örüntüye bakıp tahmin ediyor: Kedi!", "kapa": ["orn"], "ac": ["yenif"], "vurgu": ["yenif"], "isaret": "yenif"},
            {"s": "Ama bu köpeğin kulakları sivri! Robot şaşırabilir. Çünkü yalnız tahmin yapar.", "kapa": ["yenif"], "ac": ["sasir"], "vurgu": ["sasir"], "isaret": "sasir"},
            {"s": "Akılda kalsın: Robot, neye bakacağını örneklerden çıkarır.", "kapa": ["sasir", "ozk", "ozd"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Sarkık kulak hangisinde var? Dokun.", "hedef": "kopekb", "dokun": ["kedib", "kopekb"], "gizle": ["ozk", "ozd", "orn"]},
         "sor": {"soru": "Robot masaları tanımayı öğreniyor. Hangisi masalarda bir örüntüdür?", "secenekler": ["Düz bir üst ve ayaklar", "Masayı satın alan kişi"], "dogru": 0, "ipucu": "Tekrar eden özelliklerden söz eden cümleyi hatırla."}},
        {"baslik": "Sınav zamanı", "sahne": TST, "adimlar": [
            {"s": "Robot öğrendi mi? Sınav yapalım. Ona hiç görmediği fotoğrafları gösteriyoruz.", "ac": ["robot", "t1", "t2", "t3"], "vurgu": ["t1", "t2", "t3"], "isaret": "t1"},
            {"s": "Bu yeni fotoğraflara test verisi denir. İlk ikisini bildi!", "ac": ["ilk2"], "vurgu": ["ilk2"], "isaret": "t2"},
            {"s": "Ama beyaz kediye köpek dedi. Neden acaba?", "ac": ["hatali"], "vurgu": ["hatali"], "isaret": "t3"},
            {"s": "Derste gösterdiklerimize bakalım. Beyaz köpek var, ama hiç beyaz kedi yok!", "ac": ["egitim"], "vurgu": ["egitim"], "isaret": "egitim"},
            {"s": "Derse başka beyaz kedi fotoğrafları ekledik. Robot yeniden çalıştı ve bu kez bildi.", "kapa": ["hatali"], "ac": ["ekle", "bildi"], "vurgu": ["ekle", "bildi"], "isaret": "ekle"},
            {"s": "Akılda kalsın: Örnekler çeşitli olursa robot daha iyi öğrenir.", "kapa": ["ekle", "bildi", "ilk2"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 4],
         "ara": {"sonra": 3, "soru": "Robot hangisinde yanıldı? Dokun.", "hedef": "t3", "dokun": ["t1", "t2", "t3"], "gizle": ["ilk2", "hatali"]},
         "sor": {"soru": "Robota yalnız kırmızı elma gösterdik. Hangisinde şaşırabilir?", "secenekler": ["Kırmızı elmada", "Yeşil elmada"], "dogru": 1, "ipucu": "Beyaz kediden söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "İnsan ve Makine Öğrenmesi": {"bolum": 0, "kadar": 4, "vurgu": ["yigin"], "klip": [1, 5]},
        "Etiket": {"bolum": 1, "kadar": 2, "vurgu": ["adlar"], "klip": [0, 2]},
        "Eğitim Verisi": {"bolum": 1, "kadar": 4, "vurgu": ["f1", "f2", "f3"], "klip": [2, 4]},
        "Örüntü": {"bolum": 2, "kadar": 4, "vurgu": ["ozk", "ozd"], "klip": [1, 4]},
        "Test Verisi": {"bolum": 3, "kadar": 2, "vurgu": ["t1", "t2", "t3"], "klip": [0, 2]},
        "Çeşitli Örnek": {"bolum": 3, "kadar": 5, "vurgu": ["ekle"], "klip": [2, 5]},
    },
}
