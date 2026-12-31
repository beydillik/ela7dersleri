# Din Kültürü 2. dönem u5k9 — Dört Dini Karşılaştır · İzle verisi (kitap s. 163–183)
# Dört sütun her bölümde aynı yerde, aynı renkte ve aynı boydadır; dinler yarıştırılmaz.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_dinler.py")).items() if not k.startswith("__")})
DIN = (("yah", 52, RY, "Yahudilik"), ("hri", 151, RH, "Hristiyanlık"), ("hin", 250, RI, "Hinduizm"), ("bud", 349, RB, "Budizm"))
def tablo(ad, baslik, ic): return sahne(ad, "".join(g(i, f"<rect x='{x - 47}' y='34' width='94' height='216' rx='12' fill='{r}' fill-opacity='.42' stroke='{r}' stroke-width='2.5'/><path d='M{x - 47},62 V46 q0,-12 12,-12 h70 q12,0 12,12 V62 Z' fill='{r}'/>" + T(x, 54, n, 13.5), gizli=False, tik=True) for i, x, r, n in DIN) + ic + bant(baslik), yer=300, gok=GECE)
def huc(id_, i, ic, *s): x = DIN[i][1]; return g(id_, koy(ic, x, 0) + "".join(T(x, 196 + 19 * j, t, 14.5) for j, t in enumerate(s)))
def kur(ic, y, k): return koy(ic, 0, y, k)
TAN = tablo("Dört dinde tanrı inancı", "TANRI İNANCI", huc("t1", 0, "<circle cy='124' r='27' fill='#ffd166'/>" + T(0, 135, "1", 32, KOYU), "tek", "Tanrı") + huc("t2", 1, kur(uchalka(), 124, 1), "teslis:", "üçleme") + huc("t3", 2, "".join(nokta(x, y, SARI, 7) for x in (-24, 0, 24) for y in (100, 124, 148)), "çok", "tanrılı") + huc("t4", 3, "<circle cy='124' r='27' fill='none' stroke='#fff' stroke-width='3' stroke-dasharray='6 6'/>", "ilk dönem:", "yaratıcı", "tanrı yok")
    + g("ortak", plaka(200, 280, "inanç · ibadet · ahlak · törenler", 290, SARI, 16)))
MET = tablo("Dört dinde kutsal metinler", "KUTSAL METİNLER", huc("m1", 0, kur(ferman(), 152, 1.6), "Tanah", "Talmud") + huc("m2", 1, kur(kitap("#e0b090"), 146, 1.3), "Kitab-ı", "Mukaddes") + huc("m3", 2, kur(kitap("#ffd166"), 146, 1.3), "Vedalar") + huc("m4", 3, kur(sepetler(), 148, 1.05), "Tripitaka", "(üç sepet)")
    + g("tevrat", "<path d='M52,254 V268 H151 V254' fill='none' stroke='#ffd166' stroke-width='4' stroke-linejoin='round'/>" + plaka(101, 286, "Tevrat ortak", 130, SARI, 15)))
YER = tablo("Dört dinde ibadet yerleri", "İBADET YERLERİ", huc("y1", 0, kur(sinagog(), 162, .92), "sinagog", "(havra)") + huc("y2", 1, kur(kilise(), 162, .82), "kilise") + huc("y3", 2, kur(mandir(), 162, .92), "mandir") + huc("y4", 3, kur(vihara(), 162, .84), "vihara") + huc("g1", 0, "", "", "", "haham") + huc("g2", 1, "", "", "papaz,", "rahip"))
GUN = tablo("Dört dinde ibadet zamanları", "İBADET ZAMANLARI", huc("z1", 0, kur(yaprak("Cmt", ""), 156, 1.15), "şabat") + huc("z2", 1, kur(yaprak("Paz", ""), 156, 1.15), "pazar", "ayini") + huc("z3", 2, koy(kandil(), 0, 142, 1.15), "evde günde", "üç kez") + huc("z4", 3, koy(ay(), -16, 124, .95) + "<circle cx='20' cy='124' r='15' fill='#ffe58a'/>", "yeni ay,", "dolunay")
    + g("yoga", "<path d='M250,254 V268 H349 V254' fill='none' stroke='#ffd166' stroke-width='4' stroke-linejoin='round'/>" + plaka(299, 286, "yoga ve karma ortak", 184, SARI, 15)))
SEM = tablo("Dört dinin sembolleri", "SEMBOLLER", huc("s1", 0, kur(menora(), 126, .95), "menora") + huc("s2", 1, kur(hac(), 124, 1.1), "haç") + huc("s3", 2, kur(om("#fff"), 128, 1.15), "om") + huc("s4", 3, kur(cark(27), 124, 1), "Dharma", "Çarkı")
    + g("baris", koy(kalp(), 62, 276, .9) + plaka(210, 280, "tanımak → anlamak → barış", 256, SARI, 16)))

IZLE = {
    "baslik": "Dört din, yan yana",
    "hap": [{"i": 1, "c": "Teslis, {Hristiyanlıktaki|Yahudilikteki} tanrı inancıdır."}, {"i": 3, "c": "Sinagoga {havra|katedral} da denir."}],
    "bolumler": [
        {"baslik": "Tanrı inancı", "sahne": TAN, "adimlar": [
            {"s": "Dört dini yan yana koyalım. Bu dinlerin hepsinde inanç, ibadet, ahlak ve törenler vardır.", "ac": ["ortak"], "vurgu": ["ortak"], "isaret": "ortak"},
            {"s": "Ama bunların içeriği farklıdır. Yahudilik, tek Tanrı inancına dayanır.", "kapa": ["ortak"], "ac": ["t1"], "vurgu": ["t1"], "isaret": "yah"},
            {"s": "Hristiyanlar Baba, Oğul ve Kutsal Ruh adı altında tek bir Tanrı'ya inanır. Buna teslis, yani üçleme denir.", "ac": ["t2"], "vurgu": ["t2"], "isaret": "hri"},
            {"s": "Hinduizm çok tanrılı bir dindir.", "ac": ["t3"], "vurgu": ["t3"], "isaret": "hin"},
            {"s": "Budizm'in ilk dönemlerinde ise yaratıcı bir tanrı inancı yoktu.", "ac": ["t4"], "vurgu": ["t4"], "isaret": "bud"},
            {"s": "Akılda kalsın: Konular ortak, ama içerikleri farklıdır.", "kapa": ["t1", "t2", "t3", "t4"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Tek Tanrı inancı hangi dinde? Dokun.", "hedef": "yah", "dokun": ["yah", "hri", "hin", "bud"], "gizle": ["t1", "t2"]},
         "sor": {"soru": "Budizm'in ilk dönemlerinde hangi inanç yoktu?", "secenekler": ["Karma inancı", "Yaratıcı tanrı inancı"], "dogru": 1, "ipucu": "Budizm'i anlatan cümleyi hatırla."}},
        {"baslik": "Kutsal metinler", "sahne": MET, "adimlar": [
            {"s": "Yahudiliğin yazılı metinlerine Tanah, sözlü metinlerine Talmud denir.", "ac": ["m1"], "vurgu": ["m1"], "isaret": "yah"},
            {"s": "Hristiyanların kutsal metni Kitab-ı Mukaddes'tir.", "ac": ["m2"], "vurgu": ["m2"], "isaret": "hri"},
            {"s": "Hinduizm'in en eski kutsal metinleri Vedalardır.", "ac": ["m3"], "vurgu": ["m3"], "isaret": "hin"},
            {"s": "Budizm'in kutsal metinlerine Tripitaka denir. Bu söz, üç sepet demektir.", "ac": ["m4"], "vurgu": ["m4"], "isaret": "bud"},
            {"s": "Tevrat'ı hem Yahudiler hem Hristiyanlar kutsal sayar.", "ac": ["tevrat"], "vurgu": ["tevrat"], "isaret": "tevrat"},
            {"s": "Akılda kalsın: Her dinin kendi kutsal metinleri vardır.", "kapa": ["m1", "m2", "m3", "m4", "tevrat"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Kitab-ı Mukaddes hangi dinin metni? Dokun.", "hedef": "hri", "dokun": ["yah", "hri", "hin", "bud"], "gizle": ["m1", "m2", "m3"]},
         "sor": {"soru": "Yahudiliğin sözlü metinlerine ne denir?", "secenekler": ["Talmud", "Tanah"], "dogru": 0, "ipucu": "İlk anlatılan dinin metinlerini hatırla."}},
        {"baslik": "İbadet yerleri", "sahne": YER, "adimlar": [
            {"s": "Yahudilerin ibadet yeri sinagogdur. Havra da denir. Din görevlilerine haham denir.", "ac": ["y1", "g1"], "vurgu": ["y1"], "isaret": "yah"},
            {"s": "Hristiyanlar kilisede ibadet eder. Din adamlarına papaz ya da rahip denir.", "ac": ["y2", "g2"], "vurgu": ["y2"], "isaret": "hri"},
            {"s": "Hindu tapınaklarının adı mandirdir.", "ac": ["y3"], "vurgu": ["y3"], "isaret": "hin"},
            {"s": "Budistlerin dinî yapılarına genellikle vihara denir.", "ac": ["y4"], "vurgu": ["y4"], "isaret": "bud"},
            {"s": "Akılda kalsın: Dört dinin yapıları da adları da farklıdır.", "kapa": ["y1", "y2", "y3", "y4", "g1", "g2"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Haham hangi dinin görevlisi? Dokun.", "hedef": "yah", "dokun": ["yah", "hri", "hin", "bud"], "gizle": ["y1", "y2", "y3", "g1", "g2"]},
         "sor": {"soru": "Papaz ve rahip hangi dinin din adamlarıdır?", "secenekler": ["Yahudiliğin", "Hristiyanlığın"], "dogru": 1, "ipucu": "Kiliseyi anlatan cümleyi hatırla."}},
        {"baslik": "İbadet zamanları", "sahne": GUN, "adimlar": [
            {"s": "Yahudilerin haftalık günü şabattır. Cuma ikindiden sonra başlar, cumartesi akşamına kadar sürer.", "ac": ["z1"], "vurgu": ["z1"], "isaret": "yah"},
            {"s": "Hristiyanların haftalık ayini pazar günüdür.", "ac": ["z2"], "vurgu": ["z2"], "isaret": "hri"},
            {"s": "Hindular evde günde üç kez ibadet eder.", "ac": ["z3"], "vurgu": ["z3"], "isaret": "hin"},
            {"s": "Budizm'de haftalık gün yoktur. Yeni ay ve dolunayda birlikte meditasyon yapılır.", "ac": ["z4"], "vurgu": ["z4"], "isaret": "bud"},
            {"s": "Yoga ve karma inancı, Hinduizm ile Budizm'de ortaktır.", "ac": ["yoga"], "vurgu": ["yoga"], "isaret": "yoga"},
            {"s": "Akılda kalsın: İbadet zamanları her dinde farklıdır.", "kapa": ["z1", "z2", "z3", "z4", "yoga"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "Evde günde üç kez ibadet kimlerde? Dokun.", "hedef": "hin", "dokun": ["yah", "hri", "hin", "bud"], "gizle": ["z1", "z2", "z3", "z4"]},
         "sor": {"soru": "Yoga hangi iki dinde ortaktır?", "secenekler": ["Hinduizm ve Budizm", "Yahudilik ve Hristiyanlık"], "dogru": 0, "ipucu": "“Ortaktır” diyen cümleyi hatırla."}},
        {"baslik": "Semboller", "sahne": SEM, "adimlar": [
            {"s": "Menora, Yahudiliğin sembolüdür. Yedi kollu bir şamdandır.", "ac": ["s1"], "vurgu": ["s1"], "isaret": "yah"},
            {"s": "Haç, Hristiyanlığın sembolüdür.", "ac": ["s2"], "vurgu": ["s2"], "isaret": "hri"},
            {"s": "Om, Hinduizm'in sembolüdür. Yoga yaparken söylenir.", "ac": ["s3"], "vurgu": ["s3"], "isaret": "hin"},
            {"s": "Dharma Çarkı, Budizm'in sembolüdür. Sekiz Dilimli Yol'u anlatır.", "ac": ["s4"], "vurgu": ["s4"], "isaret": "bud"},
            {"s": "Akılda kalsın: Dinleri tanımak, birbirimizi anlamayı ve barış içinde yaşamayı kolaylaştırır.", "kapa": ["s1", "s2", "s3", "s4"], "ac": ["baris"], "vurgu": ["baris"], "isaret": "baris"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Menora hangi dinin sembolü? Dokun.", "hedef": "yah", "dokun": ["yah", "hri", "hin", "bud"], "gizle": ["s1", "s2", "s3"]},
         "sor": {"soru": "Sekiz Dilimli Yol'u anlatan sembol hangisidir?", "secenekler": ["Om", "Dharma Çarkı"], "dogru": 1, "ipucu": "Budizm'in sembolünü anlatan cümleyi hatırla."}},
    ],
    "kartlar": {
        "Tanrı İnançları": {"bolum": 0, "kadar": 5, "vurgu": ["t2"], "klip": [1, 5]},
        "Kutsal Metinler": {"bolum": 1, "kadar": 4, "vurgu": ["m1"], "klip": [0, 5]},
        "İbadet Yerleri": {"bolum": 2, "kadar": 4, "vurgu": ["y1"], "klip": [0, 4]},
        "İbadet Günleri": {"bolum": 3, "kadar": 4, "vurgu": ["z1"], "klip": [0, 4]},
        "Dinlerin Benzerlikleri": {"bolum": 3, "kadar": 5, "vurgu": ["yoga"], "klip": [4, 5]},
        "Dört Dinin Sembolleri": {"bolum": 4, "kadar": 4, "vurgu": ["s1"], "klip": [0, 4]},
    },
}
