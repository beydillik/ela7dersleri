# Din Kültürü 2. dönem u5k7 — Budizm: Buda, Dört Hakikat, Nirvana · İzle verisi (kitap s. 181–182)
# Buda çizilmez: saray, yol ve incir ağacı. "Oyuncak" örneği ve cevher, hakikat, arzu açıklamaları bizim (kitapta yok).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_dinler.py")).items() if not k.startswith("__")})
BUD = sahne("Saraydan incir ağacına", g("daglar", koy(dag(170, 80, "#7d9a6a"), 200, 216), gizli=False, tik=True, alan=(150, 134, 100, 82)) + g("saray", koy(saray(), 82, 246, 1.05), gizli=False, tik=True, alan=(14, 142, 136, 106)) + g("agac", koy(incir(), 322, 250, 1.35), gizli=False, tik=True, alan=(256, 132, 132, 120))
    + g("ad", plaka(200, 68, "Siddharta Gautama", 216, SARI, 18)) + g("mutlu", koy(balon("#fff", koy(kalp(), 0, -17, .62) + T(13, -12, "?", 15, KOYU)), 96, 136, 1.35)) + ize("yol", "M112,264 Q200,296 288,262") + g("sade", plaka(200, 68, "tek başına, sade bir hayat", 264, SARI, 16)) + g("isik", koy(isinlar(66, 77, 22), 322, 190)) + g("anlam", plaka(200, 68, "Buda: uyanmış, aydınlanmış", 284, SARI, 16))
    + g("anlat", koy(balon("#fff", "<path d='M-16,-27 H16 M-16,-21 H16 M-16,-15 H6' stroke='#1b2340' stroke-width='3' stroke-linecap='round'/>"), 252, 156, 1.3)) + bant("BUDA KİMDİR?"), yer=214, gok="#6d9fc9", cim="#8fae6a")
def cev(id_, x, r, ic): return g(id_, f"<path d='M{x - 54},128 L{x - 32},92 H{x + 32} L{x + 54},128 L{x},226 Z' fill='{r}' stroke='#fff' stroke-width='3'/>" + ic, tik=True)
CEV = sahne("Üç cevher", "".join(f"<path d='M{x - 54},128 L{x - 32},92 H{x + 32} L{x + 54},128 L{x},226 Z' fill='none' stroke='#5a6aa8' stroke-width='2' stroke-dasharray='6 6'/>" for x in (74, 200, 326)) + cev("c1", 74, "#b8862b", koy(incir(), 74, 172, .72)) + cev("c2", 200, "#2f7fb8", koy(kitap("#ffd166"), 200, 166, 1.35)) + cev("c3", 326, "#2f8f5b", koy(kisi(0, 0, "#e08a3a", 1), 306, 168, .95) + koy(kisi(0, 0, "#e08a3a", 1), 346, 168, .95) + koy(kisi(0, 0, "#c0563a", 1), 326, 176, 1.05))
    + e("c1", 74, 250, "Buda", 19) + e("c2", 200, 250, "Dharma", 19) + e("c3", 326, 250, "Sangha", 19) + g("a2", plaka(200, 280, "Buda'nın öğretileri", 170, SARI, 15)) + g("a3", plaka(312, 280, "rahipler topluluğu", 164, SARI, 15)) + g("tanri", plaka(200, 66, "ilk dönemde yaratıcı tanrı inancı yok", 346, SARI, 15)) + g("ulke", plaka(200, 66, "Çin · Tayland · Japonya · Sri Lanka", 320, "#8fe0b0", 16)) + bant("ÜÇ CEVHER"), yer=300, gok=GECE)
def hak(id_, x, y, r, n, ic): return g(id_, f"<rect x='{x - 88}' y='{y}' width='176' height='88' rx='14' fill='{r}' stroke='#fff' stroke-width='2'/><circle cx='{x - 66}' cy='{y + 22}' r='14' fill='#fff'/>" + T(x - 66, y + 28, n, 17, KOYU) + ic, tik=True)
HAK = sahne("Dört temel hakikat", "".join(f"<rect x='{x - 88}' y='{y}' width='176' height='88' rx='14' fill='none' stroke='#5a6aa8' stroke-width='2' stroke-dasharray='6 6'/>" for x in (104, 296) for y in (36, 164)) + hak("h1", 104, 36, "#46639c", "1", koy(damla(1), 104, 78, 1.35)) + hak("h2", 296, 36, "#a63d44", "2", koy(isinlar(26, 35, 12), 300, 78) + koy(kese(), 294, 92, .95)) + hak("h3", 104, 164, "#b9651f", "3", koy(zincir(), 106, 208, 1.35)) + hak("h4", 296, 164, "#2a8259", "4", koy(cark(28), 300, 208))
    + e("h1", 104, 144, "Hayatta acı vardır.", 16) + e("h2", 296, 144, "Nedeni arzulardır.", 16) + e("h3", 104, 272, "Arzudan vazgeç.", 16) + e("h4", 296, 272, "Yolu izle.", 16) + bant("DÖRT TEMEL HAKİKAT"), yer=300, gok=GECE)
def dil(i, s): x, y = ((268, 66), (324, 118), (324, 222), (268, 274), (132, 274), (76, 222), (76, 118), (130, 66))[i]; return plaka(x, y, s, 126 if len(s) > 9 else 104, SARI, 14)
YOL = sahne("Sekiz Dilimli Yol", g("cark", koy(cark(54), 200, 164)) + g("d1", "".join(dil(i, s) for i, s in enumerate(("bilgi", "düşünce", "konuşma", "davranış")))) + g("d2", "".join(dil(i + 4, s) for i, s in enumerate(("meslek", "çaba", "gözetim", "konsantrasyon")))) + g("dogru", f"<circle cx='200' cy='164' r='30' fill='{KOYU}' stroke='{SARI}' stroke-width='3'/>" + T(200, 170, "doğru", 17, SARI))
    + g("karma", koy(kisi(0, 0, RB, 1), 92, 192, 1.7) + ok(134, 164, 240, 164) + koy(filiz(), 296, 194, 1.9) + plaka(200, 88, "karma", 100, "#8fe0b0", 19) + T(92, 222, "davranışlar", 16) + T(296, 222, "sonraki hayat", 16)) + g("nir", koy(isinlar(70, 92, 24), 200, 164) + koy(lotus(), 200, 192, 1.7)) + e("nir", 200, 284, "nirvana", 20) + bant("NİRVANAYA GİDEN YOL"), yer=300, gok=GECE)

IZLE = {
    "baslik": "Buda ne anlattı?",
    "karesiz": ["Budist Ahlakı"],
    "hap": [{"i": 0, "c": "Budizm, {Buda'nın|Brahma'nın} görüşlerine dayanır."}, {"i": 4, "c": "Sekiz Dilimli Yol, Budist {ahlakını|bayramlarını} gösterir."}],
    "bolumler": [
        {"baslik": "Buda kimdir?", "sahne": BUD, "adimlar": [
            {"s": "Buda'nın asıl adı Siddharta Gautama'ydı. Hindistan'da bir prens olarak doğdu.", "ac": ["ad"], "vurgu": ["saray"], "isaret": "saray"},
            {"s": "Sarayda rahat bir hayatı vardı. Ama mutluluğu arıyordu.", "kapa": ["ad"], "ac": ["mutlu"], "vurgu": ["mutlu"], "isaret": "mutlu"},
            {"s": "Sonunda sarayı bıraktı. Tek başına, sade bir hayat yaşadı.", "kapa": ["mutlu"], "ac": ["yol", "sade"], "isaret": "sade"},
            {"s": "Bir gün incir ağacının altında düşünürken aydınlanmaya ulaştığı rivayet edilir.", "kapa": ["sade"], "ac": ["isik"], "vurgu": ["agac"], "isaret": "agac"},
            {"s": "Bu yüzden ona Buda denildi. Buda, uyanmış ya da aydınlanmış demektir.", "ac": ["anlam"], "vurgu": ["anlam"], "isaret": "anlam"},
            {"s": "Buda, öğretilerini ölene kadar insanlara anlattı. Budizm onun görüşlerine dayanır.", "kapa": ["anlam", "isik", "yol"], "ac": ["anlat"], "vurgu": ["anlat"], "isaret": "anlat"},
            {"s": "Akılda kalsın: Budizm, Hinduizm'e tepki, yani karşı çıkış olarak doğdu.", "kapa": ["anlat"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 4, "soru": "Siddharta nerede aydınlanmıştı? Dokun.", "hedef": "agac", "dokun": ["agac", "saray", "daglar"], "gizle": ["isik", "yol", "anlam"]},
         "sor": {"soru": "Siddharta sarayı neden bıraktı?", "secenekler": ["Savaşa gitmek için", "Mutluluğu aradığı için"], "dogru": 1, "ipucu": "Saraydaki hayatını anlatan cümleyi hatırla."}},
        {"baslik": "Üç cevher", "sahne": CEV, "adimlar": [
            {"s": "Budizm'de üç iman esası vardır. Bunlara üç cevher denir. Cevher, değerli taş demektir.", "isaret": "t-bas"},
            {"s": "Birinci cevher Buda'dır.", "ac": ["c1", "e-c1"], "vurgu": ["c1"], "isaret": "c1"},
            {"s": "İkincisi Dharma'dır. Dharma, Buda'nın öğretileridir.", "ac": ["c2", "e-c2", "a2"], "vurgu": ["c2"], "isaret": "c2"},
            {"s": "Üçüncüsü Sangha'dır. Sangha, rahipler topluluğudur.", "kapa": ["a2"], "ac": ["c3", "e-c3", "a3"], "vurgu": ["c3"], "isaret": "c3"},
            {"s": "Budizm'in ilk dönemlerinde yaratıcı bir tanrı inancı yoktu. Ama zamanla Buda, tanrı gibi görülmeye başlandı.", "kapa": ["a3"], "ac": ["tanri"], "vurgu": ["tanri"], "isaret": "tanri"},
            {"s": "Budizm bugün Çin, Tayland, Japonya ve Sri Lanka gibi ülkelerde yaygındır.", "kapa": ["tanri"], "ac": ["ulke"], "vurgu": ["ulke"], "isaret": "ulke"},
            {"s": "Akılda kalsın: Budizm'in üç iman esası vardır.", "kapa": ["ulke"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3],
         "ara": {"sonra": 3, "soru": "Dharma hangisiydi? Dokun.", "hedef": "c2", "dokun": ["c1", "c2", "c3"], "gizle": ["a3"]},
         "sor": {"soru": "Sangha ne demektir?", "secenekler": ["Rahipler topluluğu", "Buda'nın sarayı"], "dogru": 0, "ipucu": "Üçüncü cevheri anlatan cümleyi hatırla."}},
        {"baslik": "Dört temel hakikat", "sahne": HAK, "adimlar": [
            {"s": "Budizm'de dört temel hakikat vardır. Hakikat, gerçek demektir.", "isaret": "t-bas"},
            {"s": "Birincisi: Dünya hayatında acı ve sıkıntı vardır.", "ac": ["h1", "e-h1"], "vurgu": ["h1"], "isaret": "h1"},
            {"s": "İkincisi: Acının nedeni arzulardır. Arzu, çok güçlü istek demektir.", "ac": ["h2", "e-h2"], "vurgu": ["h2"], "isaret": "h2"},
            {"s": "Şöyle düşün: Bir oyuncağı çok isteyip alamayınca üzülürsün.", "vurgu": ["h2"], "isaret": "h2"},
            {"s": "Üçüncüsü: Arzu ve isteklerden vazgeçince acı da sona erer.", "ac": ["h3", "e-h3"], "vurgu": ["h3"], "isaret": "h3"},
            {"s": "Dördüncüsü: Bunu başarmak için Sekiz Dilimli Yol izlenir.", "ac": ["h4", "e-h4"], "vurgu": ["h4"], "isaret": "h4"},
            {"s": "Akılda kalsın: Bu dört hakikat, Budizm'in öne çıkan inançlarındandır.", "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 4, "soru": "Arzuları anlatan hakikat hangisiydi? Dokun.", "hedef": "h2", "dokun": ["h1", "h2", "h3"]},
         "sor": {"soru": "Budizm'e göre acı ne zaman sona erer?", "secenekler": ["Arzulardan vazgeçince", "Daha çok şey alınca"], "dogru": 0, "ipucu": "Üçüncü hakikati anlatan cümleyi hatırla."}},
        {"baslik": "Nirvanaya giden yol", "sahne": YOL, "adimlar": [
            {"s": "Sekiz Dilimli Yol'un sekiz basamağı vardır. Hepsi doğru sözüyle başlar.", "ac": ["cark", "dogru"], "vurgu": ["cark"], "isaret": "cark"},
            {"s": "Doğru bilgi, doğru düşünce, doğru konuşma ve doğru davranış.", "ac": ["d1"], "vurgu": ["d1"], "isaret": None},
            {"s": "Doğru meslek, doğru çaba, doğru gözetim ve doğru konsantrasyon.", "ac": ["d2"], "vurgu": ["d2"], "isaret": None},
            {"s": "Budistler karmaya da inanır. Buna göre kişinin davranışları, sonraki hayatını belirler.", "kapa": ["cark", "dogru", "d1", "d2"], "ac": ["karma"], "vurgu": ["karma"], "isaret": "karma"},
            {"s": "Bu süreç, nirvanaya ulaşıncaya kadar sürer.", "kapa": ["karma"], "ac": ["nir", "e-nir"], "vurgu": ["nir"], "isaret": "nir"},
            {"s": "Nirvana; bütün acılardan, isteklerden ve karma çarkından kurtulmaktır.", "vurgu": ["nir"], "isaret": "nir"},
            {"s": "Akılda kalsın: Budizm'in son hedefi, insanı nirvanaya ulaştırmaktır.", "isaret": "t-bas"}],
         "ozet": [0, 3, 5],
         "sor": {"soru": "Nirvana nedir?", "secenekler": ["Buda'nın doğduğu şehir", "Acılardan ve isteklerden kurtulmak"], "dogru": 1, "ipucu": "Karma çarkından söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Buda": {"bolum": 0, "kadar": 4, "vurgu": ["agac"], "klip": [0, 5]},
        "Üç Cevher": {"bolum": 1, "kadar": 4, "vurgu": ["c2"], "klip": [0, 4]},
        "Dört Temel Hakikat": {"bolum": 2, "kadar": 6, "vurgu": ["h2"], "klip": [0, 6]},
        "Sekiz Dilimli Yol": {"bolum": 3, "kadar": 3, "vurgu": ["cark"], "klip": [0, 3]},
        "Budizm'de Karma": {"bolum": 3, "kadar": 4, "vurgu": ["karma"], "klip": [3, 5]},
        "Nirvana": {"bolum": 3, "kadar": 6, "vurgu": ["nir"], "klip": [4, 7]},
    },
}
