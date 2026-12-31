# Din Kültürü 2. dönem u5k5 — Hinduizm: Tanrı İnancı, Kast, Karma · İzle verisi (kitap s. 176–178)
# Harita temsilî ve ölçeksizdir. Hindu tanrıları çizilmez, simgeyle anlatılır: ışık = yaratıcı, kalkan = koruyucu, ateş = yok edici (simgeler bizim).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_dinler.py")).items() if not k.startswith("__")})
def ulk(x, y, s): return nokta(x, y, "#e0565b", 6) + f"<text x='{x}' y='{y + 20}' text-anchor='middle' fill='#fff' font-size='14' font-weight='700' stroke='{KOYU}' stroke-width='3' paint-order='stroke'>{s}</text>"
HAR = ("<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Hindistan ve çevresi'><rect width='400' height='300' fill='#2b5d8e'/>"
    + "<path d='M0,0 H400 V150 Q372,160 356,182 Q352,214 340,226 Q330,204 326,178 Q306,150 282,152 L112,152 Q90,176 40,168 Q20,166 0,176 Z' fill='#dcc58f' stroke='#7e6f48' stroke-width='1.5'/><path d='M344,238 q26,4 44,22 q-26,2 -44,-22 Z M300,272 q34,-4 60,10 q-34,10 -60,-10 Z' fill='#dcc58f' stroke='#7e6f48'/>"
    + "<ellipse cx='222' cy='282' rx='10' ry='13' fill='#dcc58f' stroke='#7e6f48'/>" + "".join(f"<path d='M{x - 16},{y} L{x},{y - 18} L{x + 14},{y} Z' fill='#bda06a' stroke='#8a6d3f'/>" for x, y in ((168, 134), (196, 128), (224, 130), (252, 136)))
    + g("asya", "<ellipse cx='92' cy='76' rx='66' ry='34' fill='#b9a05e' stroke='#7e6f48' stroke-width='2' stroke-dasharray='7 6'/>", gizli=False, tik=True) + g("hind", "<path d='M130,144 Q200,132 280,150 Q268,176 244,196 Q226,236 206,274 Q186,240 172,202 Q142,186 130,144 Z' fill='#e8a860' stroke='#8a5a2e' stroke-width='2'/>", gizli=False, tik=True)
    + e("asya", 92, 82, "Orta Asya", 17) + e("hind", 206, 180, "Hindistan", 17) + ize("goc", "M116,96 Q148,118 172,152") + g("ary", plaka(92, 126, "Aryanlar", 96, SARI, 16))
    + g("karis", f"<circle cx='182' cy='222' r='34' fill='#ffd166' fill-opacity='.85' stroke='{KOYU}' stroke-width='2'/><circle cx='230' cy='222' r='34' fill='#8fe0b0' fill-opacity='.8' stroke='{KOYU}' stroke-width='2'/>" + koy(mandir(), 206, 244, .42) + plaka(106, 226, "Aryanlar", 90, SARI, 15) + plaka(310, 226, "yerli halk", 98, "#8fe0b0", 15))
    + g("uzun", "".join(koy(yaprak("…", "yıl"), x, 252, k) for x, k in ((150, .8), (204, .95), (262, 1.1)))) + g("dharma", koy(isinlar(80, 92, 24), 206, 232) + plaka(206, 226, "Sanatana Dharma", 200, SARI, 18) + plaka(206, 258, "ezeli yasa", 110, "#8fe0b0", 16)) + g("ulkeler", ulk(112, 140, "Pakistan") + ulk(236, 104, "Nepal") + ulk(222, 262, "Sri Lanka") + ulk(336, 196, "Malezya") + ulk(332, 272, "Endonezya"))
    + bant("HİNDUİZM NASIL OLUŞTU?") + "</svg>")
def ucl(id_, x, ic): return g(id_, f"<rect x='{x - 56}' y='92' width='112' height='128' rx='16' fill='#34407a' stroke='#8fa6ea' stroke-width='2'/>" + ic, tik=True)
TAN = sahne("Hinduizm'deki üç tanrı", ucl("bra", 74, koy(isinlar(24, 38, 14), 74, 152) + "<circle cx='74' cy='152' r='18' fill='#ffd166'/>") + ucl("vis", 200, koy(kalkan(), 200, 154, 1.9)) + ucl("siv", 326, koy(ates(), 326, 170, 2))
    + e("bra", 74, 246, "Brahma", 19) + e("vis", 200, 246, "Vişnu", 19) + e("siv", 326, 246, "Şiva", 19) + g("bra2", plaka(74, 278, "yaratıcı", 100, SARI, 16)) + g("vis2", plaka(200, 278, "koruyucu", 100, SARI, 16)) + g("siv2", plaka(326, 278, "yok edici", 104, SARI, 16))
    + g("cok", plaka(200, 66, "yaklaşık 330 milyon tanrı ve tanrıça", 340, SARI, 15)) + g("kalabalik", "".join(nokta(40 + 32 * i + (j % 2) * 16, 112 + 30 * j, ("#ffd166", "#7fd0f0", "#8fe0b0", "#f29ac0")[(i + j) % 4], 7) for i in range(10) for j in range(6))) + g("tarz", plaka(200, 66, "tek bir inanç sistemi yok", 250, "#8fe0b0", 16)) + bant("TANRI İNANCI"), yer=300, gok=GECE)
def bas(id_, y, w, r, ic): return g(id_, f"<rect x='{150 - w / 2}' y='{y}' width='{w}' height='48' rx='8' fill='{r}' stroke='#fff' stroke-width='2'/>" + ic, tik=True)
KAS = sahne("Kast sistemi", "".join(f"<rect x='{150 - w / 2}' y='{y}' width='{w}' height='48' rx='8' fill='none' stroke='#5a6aa8' stroke-width='2' stroke-dasharray='6 6'/>" for y, w in ((46, 120), (98, 172), (150, 224), (202, 276))) + bas("brah", 46, 120, "#b8862b", "") + bas("ksat", 98, 172, "#c0653a", "") + bas("vais", 150, 224, "#2f8f5b", "") + bas("sudr", 202, 276, "#2f6fa8", "")
    + e("brah", 150, 76, "Brahminler", 17) + e("ksat", 150, 128, "Kşatriyalar", 17) + e("vais", 150, 180, "Vaisyalar", 17) + e("sudr", 150, 232, "Sudralar", 17)
    + g("i1", T(222, 76, "din adamları", 15, SARI, "start")) + g("i2", T(246, 119, "savaşçılar,", 15, SARI, "start") + T(246, 138, "politikacılar", 15, SARI, "start")) + g("i3", T(272, 171, "çiftçiler,", 15, SARI, "start") + T(272, 190, "tüccarlar", 15, SARI, "start")) + g("i4", T(298, 223, "işçiler,", 15, SARI, "start") + T(298, 242, "hizmetçiler", 15, SARI, "start"))
    + g("pary", "<rect x='12' y='262' width='276' height='32' rx='8' fill='none' stroke='#c9d3f2' stroke-width='2.4' stroke-dasharray='8 6'/>" + T(150, 284, "Paryalar: kast dışında kalanlar", 14)) + g("kilit", "".join(ok(344, y, 344, y - 84, "#c9d3f2", 7) + f"<path d='M322,{y - 64} L366,{y - 20} M366,{y - 64} L322,{y - 20}' stroke='#ff6b6b' stroke-width='8' stroke-linecap='round'/>" for y in (186, )) + plaka(326, 82, "geçiş yok", 116, "#ff9f9f", 16)) + bant("KAST SİSTEMİ"), yer=300, gok=GECE)
def yay(a, b):   # derece; ok başı bir sonraki dairenin önünde
    import math
    n = lambda d, r=96: (200 + r * math.cos(math.radians(d)), 172 + r * math.sin(math.radians(d)))
    (x1, y1), (x2, y2), u, i, o = n(a), n(b - 8), n(b), n(b - 9, 85), n(b - 9, 107)
    return f"<path d='M{x1:.1f},{y1:.1f} A96,96 0 0 1 {x2:.1f},{y2:.1f}' fill='none' stroke='#ffd166' stroke-width='6'/><path d='M{u[0]:.1f},{u[1]:.1f} L{i[0]:.1f},{i[1]:.1f} L{o[0]:.1f},{o[1]:.1f} Z' fill='#ffd166'/>"
SAM = sahne("Samsara döngüsü", g("dongu", yay(-68, 8) + yay(52, 128) + yay(172, 248))
    + g("dogum", "<circle cx='200' cy='76' r='34' fill='#34407a' stroke='#8fa6ea' stroke-width='2'/>" + koy(filiz(), 200, 96, 1.05), tik=True) + g("olum", "<circle cx='283' cy='220' r='34' fill='#34407a' stroke='#8fa6ea' stroke-width='2'/>" + koy(kuruyaprak(), 279, 232, .95), tik=True) + g("yeni", "<circle cx='117' cy='220' r='34' fill='#34407a' stroke='#8fa6ea' stroke-width='2'/>" + koy(cicek(), 117, 242, 1), tik=True)
    + e("dogum", 274, 64, "doğum", 18) + e("olum", 340, 274, "ölüm", 18) + e("yeni", 92, 274, "yeniden doğum", 17) + g("sam", plaka(200, 172, "samsara", 116, SARI, 19)) + g("karma", plaka(200, 156, "karma", 100, "#8fe0b0", 19) + T(200, 184, "düşünce, söz", 13) + T(200, 201, "ve davranış", 13))
    + g("kast", koy("".join(f"<rect x='{-w / 2}' y='{y}' width='{w}' height='9' rx='2' fill='{r}' stroke='#fff'/>" for w, y, r in ((20, -44, "#b8862b"), (34, -33, "#c0653a"), (48, -22, "#2f8f5b"), (62, -11, "#2f6fa8"))), 200, 206, 1.1)) + g("ahlak", koy(terazi("#ffd166", 1.05), 200, 150) + T(200, 190, "bilgelik", 14) + T(200, 208, "ve iyilik", 14)) + bant("SAMSARA VE KARMA"), yer=300, gok=GECE)

IZLE = {
    "baslik": "Hindular neye inanır?",
    "hap": [{"i": 2, "c": "Kast sistemi, toplumu {dört|yedi} sınıfa ayırır."}, {"i": 5, "c": "Hindu ahlakının temelinde {karma|teslis} inancı vardır."}],
    "bolumler": [
        {"baslik": "Hinduizm nasıl oluştu?", "sahne": HAR, "adimlar": [
            {"s": "Hinduizm, bugün en çok Hindistan'da yaygın olan bir dindir.", "ac": ["e-hind"], "vurgu": ["hind"], "isaret": "hind"},
            {"s": "Aryanlar adlı bir halk, Orta Asya'dan Hindistan'a göç etti.", "ac": ["e-asya", "ary", "goc"], "vurgu": ["asya"], "isaret": "asya"},
            {"s": "Aryanların inanç ve gelenekleri, yerli halkın inançlarıyla karıştı. Hinduizm böyle doğdu.", "kapa": ["ary", "goc", "e-hind"], "ac": ["karis"], "vurgu": ["karis"], "isaret": "karis"},
            {"s": "Bu, bir anda olmadı. Çok uzun bir süre aldı.", "kapa": ["karis"], "ac": ["uzun"], "vurgu": ["uzun"], "isaret": "uzun"},
            {"s": "Hindular kendi dinlerine Sanatana Dharma der. Bu, ezeli yasa demektir. Ezeli, başlangıcı olmayan demektir.", "kapa": ["uzun"], "ac": ["dharma"], "vurgu": ["dharma"], "isaret": "dharma"},
            {"s": "Hinduizm; Nepal, Sri Lanka, Pakistan, Malezya ve Endonezya gibi ülkelerde de yaygındır.", "kapa": ["dharma", "e-asya"], "ac": ["ulkeler", "e-hind"], "vurgu": ["ulkeler"], "isaret": None},
            {"s": "Akılda kalsın: Hinduizm, farklı inançların karışımından doğdu.", "kapa": ["ulkeler"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4],
         "ara": {"sonra": 1, "soru": "Aryanlar nereye göç etti? Dokun.", "hedef": "hind", "dokun": ["hind", "asya"], "gizle": ["goc", "ary"]},
         "sor": {"soru": "Hindular kendi dinlerine ne der?", "secenekler": ["Hinduizm", "Sanatana Dharma"], "dogru": 1, "ipucu": "“Ezeli yasa” diyen cümleyi hatırla."}},
        {"baslik": "Tanrı inancı", "sahne": TAN, "adimlar": [
            {"s": "Hinduizm çok tanrılı bir dindir. Yaklaşık 330 milyon tanrı ve tanrıça vardır.", "ac": ["cok", "kalabalik"], "vurgu": ["cok"], "isaret": "cok"},
            {"s": "Halk arasında en yaygın olanı, üç tanrıya inanmaktır.", "kapa": ["kalabalik"], "ac": ["bra", "vis", "siv"], "isaret": None},
            {"s": "Hindu inancına göre Brahma yaratıcıdır.", "kapa": ["cok"], "ac": ["e-bra", "bra2"], "vurgu": ["bra"], "isaret": "bra"},
            {"s": "Vişnu koruyucudur.", "ac": ["e-vis", "vis2"], "vurgu": ["vis"], "isaret": "vis"},
            {"s": "Şiva ise yok edicidir.", "ac": ["e-siv", "siv2"], "vurgu": ["siv"], "isaret": "siv"},
            {"s": "Hinduizm'in tek bir inanç sistemi yoktur. Birbirinden çok farklı öğretiler bir aradadır.", "kapa": ["bra2", "vis2", "siv2"], "ac": ["tarz"], "vurgu": ["tarz"], "isaret": "tarz"},
            {"s": "Akılda kalsın: Hinduizm, Hinduların yaşam tarzı olarak görülür.", "kapa": ["tarz"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 4, "soru": "Vişnu hangisiydi? Dokun.", "hedef": "vis", "dokun": ["bra", "vis", "siv"], "gizle": ["bra2", "vis2", "siv2"]},
         "sor": {"soru": "Hindu inancına göre Şiva'nın özelliği nedir?", "secenekler": ["Yok edici olması", "Yaratıcı olması"], "dogru": 0, "ipucu": "Üç tanrıdan sonuncusunu anlatan cümleyi hatırla."}},
        {"baslik": "Kast sistemi", "sahne": KAS, "adimlar": [
            {"s": "Hinduizm'de toplum sınıflara ayrılır. Buna kast sistemi denir.", "isaret": "t-bas"},
            {"s": "En üstte brahminler vardır. Onlar din adamlarıdır.", "ac": ["brah", "e-brah", "i1"], "vurgu": ["brah"], "isaret": "brah"},
            {"s": "Sonra kşatriyalar gelir. Onlar savaşçılar ve politikacılardır.", "ac": ["ksat", "e-ksat", "i2"], "vurgu": ["ksat"], "isaret": "ksat"},
            {"s": "Vaisyalar, çiftçiler ve tüccarlardır.", "ac": ["vais", "e-vais", "i3"], "vurgu": ["vais"], "isaret": "vais"},
            {"s": "Sudralar ise işçiler ve hizmetçilerdir.", "ac": ["sudr", "e-sudr", "i4"], "vurgu": ["sudr"], "isaret": "sudr"},
            {"s": "Bu dört sınıfın dışında kalanlara parya denir. Paryaların bazı yerlere girmesi yasaktır.", "ac": ["pary"], "vurgu": ["pary"], "isaret": "pary"},
            {"s": "Kast doğumla kazanılır. Bir sınıftan ötekine geçmeye izin verilmez.", "kapa": ["i1", "i2", "i3", "i4"], "ac": ["kilit"], "vurgu": ["kilit"], "isaret": "kilit"},
            {"s": "Akılda kalsın: Kast sisteminde dört sınıf vardır.", "kapa": ["kilit"], "isaret": "t-bas"}],
         "ozet": [0, 1, 4, 6],
         "ara": {"sonra": 4, "soru": "Din adamları hangi basamakta? Dokun.", "hedef": "brah", "dokun": ["brah", "vais", "sudr"], "gizle": ["i1", "i2", "i3", "i4"]},
         "sor": {"soru": "Bir Hindu sonradan başka bir kasta geçebilir mi?", "secenekler": ["Evet, çok çalışırsa geçer", "Hayır, geçemez"], "dogru": 1, "ipucu": "Kastın nasıl kazanıldığını anlatan cümleyi hatırla."}},
        {"baslik": "Samsara ve karma", "sahne": SAM, "adimlar": [
            {"s": "Hindu inancına göre bütün canlılar bir döngü içindedir: doğum, ölüm ve yeniden doğum.", "ac": ["dogum", "olum", "yeni", "dongu", "e-dogum", "e-olum", "e-yeni"], "isaret": None},
            {"s": "Dünyaya tekrar tekrar gelmeye reenkarnasyon, yani ruh göçü denir. Hindular bu döngüye samsara der.", "ac": ["sam"], "vurgu": ["sam"], "isaret": "sam"},
            {"s": "Peki kişi nasıl bir hayata doğar? Hindulara göre bunu karma belirler.", "kapa": ["sam"], "ac": ["karma"], "vurgu": ["karma"], "isaret": "karma"},
            {"s": "Karma şudur: Kişinin düşündüğü, söylediği ve yaptığı her şey, gelecek yaşamını etkiler.", "vurgu": ["karma"], "isaret": "karma"},
            {"s": "Bu inanca göre hangi kastta doğulacağını da geçmiş yaşamda yapılanlar belirler.", "kapa": ["karma"], "ac": ["kast"], "vurgu": ["kast"], "isaret": "kast"},
            {"s": "Hindu ahlakının temelinde de karma vardır. Ahlaklı olmak için bilgelik ve iyilik gerekir.", "kapa": ["kast"], "ac": ["ahlak"], "vurgu": ["ahlak"], "isaret": "ahlak"},
            {"s": "Akılda kalsın: Samsara, doğum ve ölümün tekrar tekrar yaşanmasıdır.", "kapa": ["ahlak"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3],
         "ara": {"sonra": 1, "soru": "Doğumdan sonra ne geliyordu? Dokun.", "hedef": "olum", "dokun": ["yeni", "olum"], "gizle": ["sam"]},
         "sor": {"soru": "Hindulara göre karma neyi etkiler?", "secenekler": ["Kişinin gelecek yaşamını", "Mevsimlerin sırasını"], "dogru": 0, "ipucu": "“Karma şudur” diyen cümleyi hatırla."}},
    ],
    "kartlar": {
        "Hinduizm": {"bolum": 0, "kadar": 3, "vurgu": ["karis"], "klip": [1, 5]},
        "Brahma, Vişnu ve Şiva": {"bolum": 1, "kadar": 5, "vurgu": ["vis"], "klip": [1, 5]},
        "Kast Sistemi": {"bolum": 2, "kadar": 6, "vurgu": ["brah"], "klip": [0, 7]},
        "Reenkarnasyon": {"bolum": 3, "kadar": 2, "vurgu": ["sam"], "klip": [0, 2]},
        "Karma": {"bolum": 3, "kadar": 4, "vurgu": ["karma"], "klip": [2, 5]},
        "Hindu Ahlakı": {"bolum": 3, "kadar": 6, "vurgu": ["ahlak"], "klip": [5, 6]},
    },
}
