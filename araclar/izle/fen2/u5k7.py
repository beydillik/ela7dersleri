# Fen u5k7 — Bileşik Formülleri · İzle verisi (2. kitap s. 75–78; 1 Ocak 2027)
# Kaynak: ortak dil s. 75; su, karbon dioksit, sodyum klorür, amonyak formülleri s. 75; karbonmonoksit, glikoz s. 76; "en az iki farklı elementin sembolü", H₂, O₂, Cl₂ s. 76; glikozda toplam atom sorusu s. 78.
# Kitap dışı: su için başka dillerdeki adlar (water, Wasser), H₂O₂ ve N₂ bölüm soruları; glikozda atomlar sayılacak biçimde dizildi, gerçek bağ düzeni değil. Atom renkleri ve boyları temsilî.
# Anlatımda formül harf harf söylenir (ses motoru alt simgeyi okumaz).
import math, os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_canli.py")).items() if not k.startswith("__")})
RA = {"H": ("#f5f6fa", 17, KOYU), "O": ("#e5484d", 25, "#fff"), "C": ("#5d667c", 23, "#fff"), "Na": ("#9b6cd6", 24, "#fff"), "Cl": ("#2f9e57", 29, "#fff"), "N": ("#3b7be0", 25, "#fff")}
def at(e, x, y, k=1):
    c, r, y_ = RA[e]; r *= k
    return f"<circle cx='{x}' cy='{y}' r='{r:.1f}' fill='{c}' stroke='{KOYU}' stroke-width='2'/><circle cx='{x - r * .35:.1f}' cy='{y - r * .4:.1f}' r='{r * .2:.1f}' fill='#fff' opacity='.5'/>" + T(x, round(y + r * .34, 1), e, round(r * (.95 if len(e) == 1 else .8), 1), y_)
def kay(id_, ic, dx, dy, gizli=False, tik=False):   # "+b" olunca yerine kayar; başlangıçta (dx, dy) uzakta
    return f"<g id='{id_}' class='iz-afin{' iz-gizli' if gizli else ''}'{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''} style='--a:matrix(1,0,0,1,{dx},{dy});--b:matrix(1,0,0,1,0,0)'>{ic}</g>"
def F(id_, x, y, s, renk="#fff", boy=54): return g(id_, T(x, y, s, boy, renk, "start"))
bas = lambda s: T(200, 30, s, 17, SARI)
pano = lambda id_, x, y, w, h, ic="", tik=False, gizli=True: g(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='14' fill='#2a3a70' stroke='#7d9bff' stroke-width='2'/>" + ic, gizli, tik)

S1 = svg("Su molekülü ve formülü", bas("SUYUN FORMÜLÜ")
    + kay("h1", at("H", 62, 176, 1.25), -24, 60, tik=True) + kay("h2", at("H", 138, 176, 1.25), 24, 60, tik=True) + kay("o1", at("O", 100, 140, 1.35), 0, -34, tik=True)
    + g("l-ad", T(100, 226, "su molekülü", 16, SOLUK))
    + F("f-h", 222, 166, "H", "#fff") + F("f-2", 258, 178, "2", SARI, 34) + F("f-o", 280, 166, "O", "#ff8f7d")
    + g("n-2", ok(268, 214, 268, 188, SARI, 4) + T(268, 236, "2 hidrojen", 16, SARI)) + g("n-1", ok(300, 92, 300, 114, "#ff8f7d", 4) + T(300, 82, "sayı yok: 1 oksijen", 16, "#ff8f7d"))
    + g("soruOrn", at("H", 120, 176, 1.2) + at("O", 168, 150, 1.25) + at("O", 228, 150, 1.25) + at("H", 276, 176, 1.2)))

CO_ = lambda x, y: at("O", x + 36, y, 1.1) + at("C", x, y, 1.1)
S2 = svg("Karbonmonoksit ve karbon dioksit", bas("BİR ATOM FARK EDER")
    + g("m-c", at("C", 140, 110, 1.35)) + kay("m-o1", at("O", 194, 110, 1.35), 90, -30, True) + kay("m-o2", at("O", 86, 110, 1.35), -70, 60, True)
    + F("f-c", 236, 130, "CO") + F("f-2", 322, 142, "2", SARI, 34) + g("l-mon", T(140, 178, "karbonmonoksit", 17, SOLUK)) + g("l-di", T(140, 178, "karbon dioksit", 17, SARI)) + g("n-2", T(300, 178, "2 oksijen", 16, SARI))
    + pano("q-su", 14, 214, 112, 72, koy(at("H", -27, 12) + at("H", 27, 12) + at("O", 0, -6), 70, 250), True) + pano("q-co", 144, 214, 112, 72, CO_(182, 250), True) + pano("q-co2", 274, 214, 112, 72, at("O", 300, 250, .8) + at("O", 360, 250, .8) + at("C", 330, 250, .9), True))

S3 = svg("Sofra tuzu, amonyak ve glikoz", bas("ÜÇ FORMÜL DAHA")
    + g("tuz", at("Na", 76, 130, 1.3) + at("Cl", 140, 130, 1.3)) + g("t-na", f"<circle cx='76' cy='130' r='33' fill='#fff' fill-opacity='0'/>", False, True) + g("t-cl", f"<circle cx='142' cy='130' r='38' fill='#fff' fill-opacity='0'/>", False, True) + F("f-tuz", 220, 148, "NaCl") + g("l-tuz", T(108, 206, "sodyum klorür", 17, SOLUK)) + g("l-tuz2", T(286, 190, "1 sodyum, 1 klor", 16, SARI))
    + g("amo", at("H", 62, 156, 1.25) + at("H", 154, 156, 1.25) + at("N", 108, 128, 1.35) + at("H", 108, 176, 1.25)) + F("f-amo", 220, 148, "NH") + F("f-amo3", 306, 160, "3", SARI, 34) + g("l-amo", T(108, 226, "amonyak", 17, SOLUK)) + g("l-amo2", T(286, 190, "1 azot, 3 hidrojen", 16, SARI))
    + g("gli", "".join(at("C", 42 + 38 * i, 96, .72) for i in range(6)) + "".join(at("H", 32 + 19.5 * i, 140, .55) for i in range(12)) + "".join(at("O", 42 + 38 * i, 186, .72) for i in range(6)))
    + g("s-c", T(262, 102, "6 karbon", 16, "#fff", "start")) + g("s-h", T(262, 145, "12 hidrojen", 16, "#fff", "start")) + g("s-o", T(262, 192, "6 oksijen", 16, "#fff", "start"))
    + g("f-gli", T(90, 262, "C", 46) + T(118, 272, "6", 28, SARI) + T(150, 262, "H", 46) + T(186, 272, "12", 28, SARI) + T(224, 262, "O", 46) + T(253, 272, "6", 28, SARI)))

kisi_ = lambda x, r: f"<g transform='translate({x} 128)'><path d='M-24 40 Q-24 10 0 10 Q24 10 24 40Z' fill='{r}'/><circle cy='-8' r='18' fill='#f3c9a5'/><circle cx='-6' cy='-9' r='2' fill='{KOYU}'/><circle cx='6' cy='-9' r='2' fill='{KOYU}'/><path d='M-6 -1 Q0 5 6 -1' stroke='{KOYU}' stroke-width='2' fill='none'/></g>"
XK = (72, 200, 328)
S4 = svg("Üç çocuk ve suyun adı", bas("DÜNYANIN ORTAK DİLİ")
    + g("cocuk", "".join(kisi_(x, r) for x, r in zip(XK, ("#7d6bff", "#2f9e6e", "#e08a3a")))) + g("ad", "".join(T(x, 84, s, 20) for x, s in zip(XK, ("su", "water", "Wasser")))) + g("form", "".join(f"<rect x='{x - 42}' y='178' width='84' height='46' rx='10' fill='#fff'/>" + T(x, 211, "H₂O", 27, KOYU) for x in XK))
    + pano("m-h2", 18, 78, 110, 130, at("H", 56, 128, 1.2) + at("H", 92, 128, 1.2) + T(73, 192, "H₂", 28), True) + pano("m-o2", 145, 78, 110, 130, at("O", 177, 128, 1) + at("O", 223, 128, 1) + T(200, 192, "O₂", 28), True) + pano("m-su", 272, 78, 110, 130, at("H", 302, 138, 1) + at("H", 352, 138, 1) + at("O", 327, 118, 1) + T(327, 192, "H₂O", 28), True)
    + g("l-el", T(136, 240, "tek cins atom: element", 16, MAVI)) + g("l-bi", T(300, 262, "iki cins atom: bileşik", 16, SARI)))

IZLE = {
    "baslik": "Formülü okuyalım",
    "hap": [{"i": 1, "c": "Küçük sayı, {solundaki|sağındaki} atomdan kaç tane olduğunu söyler."}, {"i": 4, "c": "Sofra tuzu {sodyum klorürdür|hidrojen klorürdür}: NaCl."}],
    "bolumler": [
        {"baslik": "Suyun formülü", "sahne": S1, "adimlar": [
            {"s": "Elimizde bir oksijen atomu, iki de hidrojen atomu var.", "vurgu": ["o1", "h1", "h2"], "isaret": None},
            {"s": "Bir araya geldiler ve bir su molekülü oluştu.", "sinif": {"o1": "+b", "h1": "+b", "h2": "+b"}, "ac": ["l-ad"], "isaret": "l-ad"},
            {"s": "Şimdi bu molekülü kısaca yazalım. Hidrojenin sembolü H, oksijenin sembolü O.", "ac": ["f-h", "f-o"], "vurgu": ["f-h", "f-o"], "isaret": "f-o"},
            {"s": "Hidrojenden iki tane var. Bunu H harfinin sağ altına küçük bir 2 yazarak gösteririz.", "ac": ["f-2", "n-2"], "vurgu": ["f-2", "h1", "h2"], "isaret": "n-2"},
            {"s": "Oksijenden bir tane var. Bir yazmayız. Sayı yoksa, o atomdan bir tane var demektir.", "ac": ["n-1"], "vurgu": ["f-o", "o1"], "isaret": "n-1"},
            {"s": "Akılda kalsın: Küçük sayı, hemen solundaki sembolü sayar.", "kapa": ["n-1", "n-2"], "vurgu": ["f-2"], "isaret": "f-h"},
            {"s": "Şimdi sıra sende. Bu molekül başka bir madde. Atomlarını say.", "kapa": ["h1", "h2", "o1", "l-ad", "f-h", "f-2", "f-o"], "ac": ["soruOrn"], "isaret": None}],
         "ozet": [1, 3, 4],
         "ara": {"sonra": 2, "soru": "Oksijen atomu hangisi? Dokun.", "hedef": "o1", "dokun": ["h1", "h2", "o1"]},
         "sor": {"soru": "Bu molekülün formülü hangisi?", "secenekler": ["H₂O₂", "HO₂"], "dogru": 0, "ipucu": "Her cins atomu ayrı ayrı say. Sayı yazmadığımız durumu hatırla."}},
        {"baslik": "Bir atom fark eder", "sahne": S2, "adimlar": [
            {"s": "Burada bir karbon atomu var. Yanına bir oksijen geliyor.", "ac": ["m-c", "m-o1"], "sinif": {"m-o1": "+b"}, "vurgu": ["m-c"], "isaret": "m-c"},
            {"s": "Bir karbon, bir oksijen. Formülü C ve O. Adı karbonmonoksit.", "ac": ["f-c", "l-mon"], "vurgu": ["f-c"], "isaret": "l-mon"},
            {"s": "Bir oksijen daha geldi. Artık bambaşka bir madde oldu: karbon dioksit.", "kapa": ["l-mon"], "ac": ["m-o2", "l-di"], "sinif": {"m-o2": "+b"}, "vurgu": ["m-o2"], "isaret": "l-di"},
            {"s": "Formülde O harfinin yanına küçük 2 yazdık. Karbon hâlâ bir tane.", "ac": ["f-2", "n-2"], "vurgu": ["f-2"], "isaret": "n-2"},
            {"s": "Akılda kalsın: Harfler aynı olsa da küçük sayı değişirse madde değişir.", "kapa": ["n-2"], "vurgu": ["f-c", "f-2"], "isaret": "f-c"},
            {"s": "Şimdi sıra sende. Üç molekül geldi.", "kapa": ["m-c", "m-o1", "m-o2", "l-di", "f-c", "f-2"], "ac": ["q-su", "q-co", "q-co2"], "isaret": None}],
         "ozet": [1, 2, 3],
         "sor": {"soru": "CO₂ formülü hangi molekülü gösterir? Dokun.", "hedef": "q-co2", "ad": "1 karbon, 2 oksijen", "ipucu": "Formüldeki harfleri oku, sonra küçük sayının hangi harfi saydığını bul."}},
        {"baslik": "Üç formül daha", "sahne": S3, "adimlar": [
            {"s": "Sofra tuzunun bilimsel adı sodyum klorür. Formülü N, a, C, l diye yazılır.", "ac": ["tuz", "f-tuz", "l-tuz"], "vurgu": ["f-tuz"], "isaret": "f-tuz"},
            {"s": "Bu harfler iki sembol eder: biri sodyum, öteki klor. İkisinden de birer tane var.", "ac": ["l-tuz2"], "vurgu": ["l-tuz2"], "isaret": "l-tuz2"},
            {"s": "Amonyakta bir azot, üç hidrojen var. Azotun sembolü N. Küçük 3, hidrojeni sayar.", "kapa": ["tuz", "f-tuz", "l-tuz", "l-tuz2"], "ac": ["amo", "f-amo", "f-amo3", "l-amo", "l-amo2"], "vurgu": ["f-amo3"], "isaret": "l-amo2"},
            {"s": "Glikoz basit bir şekerdir. Formülü uzun ama okuması aynı: 6 karbon, 12 hidrojen, 6 oksijen.", "kapa": ["amo", "f-amo", "f-amo3", "l-amo", "l-amo2"], "ac": ["gli", "f-gli", "s-c", "s-h", "s-o"], "vurgu": ["f-gli"], "isaret": "f-gli"},
            {"s": "Akılda kalsın: Formül ne kadar uzun olursa olsun, harf harf oku.", "vurgu": ["f-gli"], "isaret": "f-gli"}],
         "ozet": [0, 2, 3],
         "ara": {"sonra": 1, "soru": "Klor atomu hangisi? Dokun.", "hedef": "t-cl", "dokun": ["t-na", "t-cl"], "gizle": ["l-tuz2"]},
         "sor": {"soru": "Bir glikoz molekülünde toplam kaç atom vardır?", "secenekler": ["3", "24"], "dogru": 1, "ipucu": "Kaç çeşit atom olduğunu değil, hepsinin kaç tane olduğunu soruyor."}},
        {"baslik": "Dünyanın ortak dili", "sahne": S4, "adimlar": [
            {"s": "Üç çocuk, üç ülke. Biri su diyor, biri {{water}}, biri de Wasser.", "ac": ["cocuk", "ad"], "vurgu": ["ad"], "isaret": None},
            {"s": "Ama formülü hepsi aynı yazıyor. Formüller bilimin ortak dilidir.", "ac": ["form"], "vurgu": ["form"], "isaret": "form"},
            {"s": "Her formül bileşik midir? Hayır. Hidrojen ve oksijen molekülleri de formülle yazılır.", "kapa": ["cocuk", "ad", "form"], "ac": ["m-h2", "m-o2"], "vurgu": ["m-h2", "m-o2"], "isaret": "m-o2"},
            {"s": "Bunlarda tek cins atom var. Öyleyse element. Su ise iki cins atomdan oluşur, bileşiktir.", "ac": ["l-el", "m-su", "l-bi"], "vurgu": ["l-el", "l-bi"], "isaret": "l-bi"},
            {"s": "Akılda kalsın: Küçük sayıya değil, kaç farklı sembol olduğuna bak.", "kapa": ["l-el", "l-bi"], "isaret": None}],
         "ozet": [0, 1, 3],
         "sor": {"soru": "N₂ formülü neyi gösterir?", "secenekler": ["Bir elementi", "Bir bileşiği"], "dogru": 0, "ipucu": "Formülde kaç farklı sembol görüyorsun?"}},
    ],
    "kartlar": {
        "Bileşik Formülü": {"bolum": 3, "kadar": 2, "vurgu": ["form"], "klip": [0, 4]},
        "Su": {"bolum": 0, "kadar": 5, "vurgu": ["f-2"], "klip": [1, 5]},
        "Karbon Dioksit": {"bolum": 1, "kadar": 4, "vurgu": ["f-2"], "klip": [0, 4]},
        "Sodyum Klorür": {"bolum": 2, "kadar": 2, "vurgu": ["f-tuz"], "klip": [0, 2]},
        "Amonyak": {"bolum": 2, "kadar": 3, "vurgu": ["f-amo3"], "klip": [2, 3]},
        "Glikoz": {"bolum": 2, "kadar": 4, "vurgu": ["f-gli"], "klip": [3, 4]},
    },
}
