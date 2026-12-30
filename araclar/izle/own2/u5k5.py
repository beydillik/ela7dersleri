# Own It 2. dönem u5k5 — Second conditional · İzle verisi (SB s. 63, WB s. 44, 96–97)
# Mağara cümlesi SB s. 63'ten kısaltıldı, pizza cümlesi WB s. 96'dan; öteki cümleler bizim. Şart tarafında was / were ikisi de doğrudur (WB s. 96).
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_doga.py")).items() if not k.startswith("__")})
SRT = "#b8661a"
def daire(): return f"<rect x='-46' y='-130' width='92' height='130' fill='#d9c3a0' {ST}/>" + "".join(f"<rect x='{x}' y='{y}' width='20' height='20' fill='#ffe58a' {ST}/>" for x in (-34, 12) for y in (-118, -84, -50)) + f"<rect x='-11' y='-28' width='22' height='28' fill='#8a5a2e' {ST}/>"

MAG = sahne("Selin ve hayali", g("ev", koy(daire(), 66, 256, .95), gizli=False) + g("selin", koy(kisi(0, 0, "#7a5ce0", 1.7), 148, 280), gizli=False)
    + dusunce("hayal", 208, 96, 180, 130, koy(magara(.95), 298, 218) + koy(kisi(0, 0, "#7a5ce0", 1), 300, 216), ((184, 214, 8), (168, 226, 5)))
    + satir(62, ("a-if", "If we lived in caves,", 186, SRT), ("a-son", "we'd use less energy", 186, MAVI), ara=10, boy=16) + g("l-sc", "<rect x='214' y='240' width='170' height='30' rx='9' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(299, 261, "second conditional", 16, SARI)) + bant("SELİN'İN HAYALİ"))

BIS = sahne("Mert ve bisiklet hayali", "<path d='M0,262 H400' stroke='#d8c08a' stroke-width='26'/>" + g("mert", koy(kisi(0, 0, "#e0565b", 1.7), 60, 270), gizli=False)
    + dusunce("hayal", 118, 100, 150, 108, koy(bisiklet().replace("#fff", KOYU).replace("#ffd166", "#d9661f"), 192, 196, 1.25) + koy(kisi(0, 0, "#e0565b", 1.1), 190, 170), ((106, 206, 8), (90, 220, 5)))
    + kel("k-have", 122, 62, "have", 80, "#5c6a8c") + g("ok", ok(170, 62, 222, 62, "#ffd166", 5)) + kel("k-had", 268, 62, "had", 80, SRT)
    + satir(62, ("a-if", "If I", 50, SRT), ("a-had", "had", 58, SRT), ("a-bi", "a bike,", 78, SRT), ("a-i", "I would", 84, YESIL), ("a-ride", "ride it", 74, MAVI), ara=6, boy=17)
    + g("z-dun", "<rect x='286' y='118' width='100' height='36' rx='10' fill='#5c6a8c' stroke='#fff' stroke-width='2'/>" + T(336, 142, "dün", 18), tik=True) + g("z-simdi", "<rect x='286' y='176' width='100' height='36' rx='10' fill='#7a5ce0' stroke='#fff' stroke-width='2'/>" + T(336, 200, "şimdi", 18), tik=True) + bant("MERT'İN HAYALİ"))

def uk(id_, x, ic, s, alt, renk): return g(id_, f"<rect x='{x - 60}' y='96' width='120' height='158' rx='14' fill='{renk}' stroke='#fff' stroke-width='2.5'/>" + ic + T(x, 208, s, 22) + T(x, 236, alt, 15, SARI), tik=True)
UC = sahne("Üç sonuç", "<rect width='400' height='300' fill='#2d3a66'/>" + serit("s-if", 60, "If it was Saturday, …", 19, w=250)
    + uk("k-would", 70, koy(yatak(1.15), 70, 178), "would", "uyurduk", YESIL) + uk("k-could", 200, koy(pizza(1.35), 200, 146), "could", "gidebilirdik", MAVI) + uk("k-might", 330, koy(gitar(.95), 330, 150), "might", "belki çalardık", MOR) + bant("BUGÜN CUMARTESİ OLSAYDI"), yer=300)

IKI = sahne("Olabilir mi, hayal mi?", "<rect width='200' height='300' fill='#4a5f8c'/><rect x='200' width='200' height='300' fill='#5a4a94'/><path d='M200,24 V300' stroke='#fff' stroke-width='3'/><path d='M0,282 H400' stroke='#3f7a55' stroke-width='36'/>"
    + g("bulut", koy(bulut("#aab3c8"), 60, 172, .95), gizli=False) + g("ece", koy(kisi(0, 0, "#4f7cff", 1.75), 128, 282), gizli=False, tik=True) + g("sems", koy(semsiye(), 154, 248, 1.15)) + g("ali", koy(kisi(0, 0, "#e08a3a", 1.75), 300, 282), gizli=False, tik=True) + g("kanat", koy(kanat(), 300, 262, 1.75))
    + g("s-ece", kel("e-if", 100, 58, "If it rains,", 120, SRT, gizli=False) + kel("e-son", 100, 98, "I'll take my umbrella", 184, MAVI, gizli=False, boy=16)) + g("s-ali", kel("a-if", 300, 58, "If I had wings,", 148, SRT, gizli=False) + kel("a-son", 300, 98, "I'd fly to school", 154, MAVI, gizli=False, boy=16))
    + lbl("l-will", 64, 226, ["will"], 24, renk="#ffd166") + lbl("l-would", 300, 164, ["would"], 24, renk="#ffd166") + serit("s-you", 62, "If I were you, I'd take a hat.", 18, w=300) + bant("ECE VE ALİ"), yer=300)

IZLE = {
    "baslik": "Ya öyle olsaydı?",
    "hap": [{"i": 1, "c": "Şart tarafı: {{if}} + {geçmiş|gelecek} zaman biçimi."}, {"i": 4, "c": "{{If I {were|will} you}}: senin yerinde olsam."}],
    "bolumler": [
        {"baslik": "Selin'in hayali", "sahne": MAG, "adimlar": [
            {"s": "Selin bir apartmanda yaşıyor. Ama şimdi aklından başka bir şey geçiyor.", "vurgu": ["ev"], "isaret": "ev"},
            {"s": "{{If we lived in caves}}: mağaralarda yaşasaydık.", "ac": ["hayal", "a-if"], "vurgu": ["a-if"], "isaret": "hayal"},
            {"s": "{{We'd use less energy}}: daha az enerji kullanırdık. Çünkü mağarada lamba da televizyon da yok.", "ac": ["a-son"], "vurgu": ["a-son"], "isaret": "a-son"},
            {"s": "Selin mağarada yaşamıyor, bunu yalnızca hayal ediyor. Baloncuk bu yüzden var.", "vurgu": ["hayal"], "isaret": "hayal"},
            {"s": "Böyle hayal cümlelerine {{second conditional}} denir.", "ac": ["l-sc"], "isaret": "l-sc"},
            {"s": "Akılda kalsın: Kendine sor, bu şu an gerçek mi?", "kapa": ["l-sc"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 2, "soru": "Selin gerçekte nerede yaşıyor? Dokun.", "hedef": "ev", "dokun": ["ev", "hayal"]},
         "sor": {"soru": "{{If I had a big boat, I'd live on it.}} Bu kişinin büyük bir teknesi var mı?", "secenekler": ["Var", "Yok"], "dogru": 1, "ipucu": "Bu cümle gerçeği mi anlatıyor, hayali mi?"}},
        {"baslik": "Mert'in bisikleti", "sahne": BIS, "adimlar": [
            {"s": "Mert'in bisikleti yok. Okula yürüyerek gidiyor.", "vurgu": ["mert"], "isaret": "mert"},
            {"s": "Hayal kurarken fiilin biçimini değiştiririz. {{have}} fiili {{had}} olur.", "ac": ["k-have", "ok", "k-had", "hayal"], "vurgu": ["k-had"], "isaret": "k-had"},
            {"s": "{{If I had a bike, I would ride it.}} Bisikletim olsaydı ona binerdim.", "kapa": ["k-have", "ok", "k-had"], "ac": ["a-if", "a-had", "a-bi", "a-i", "a-ride"], "vurgu": ["a-had"], "isaret": "hayal"},
            {"s": "{{had}} geçmiş zaman gibi duruyor. Ama Mert geçmişi anlatmıyor; şu an hayal kuruyor.", "ac": ["z-dun", "z-simdi"], "isaret": "mert"},
            {"s": "Sonuç parçasında {{would}} var. Ondan sonra fiil yalın gelir: {{would ride}}.", "vurgu": ["a-i", "a-ride"], "isaret": "a-ride"},
            {"s": "Akılda kalsın: Fiilin biçimi başka, anlattığı zaman başka olabilir.", "kapa": ["a-if", "a-had", "a-bi", "a-i", "a-ride", "z-dun", "z-simdi"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 3, "soru": "Mert'in cümlesi hangi zamanı anlatıyor? Dokun.", "hedef": "z-simdi", "dokun": ["z-dun", "z-simdi"]},
         "sor": {"soru": "{{If we ____ more time, we'd play chess.}} Boşluğa hangisi gelir?", "secenekler": ["{{had}}", "{{have}}"], "dogru": 0, "ipucu": "Sonuç tarafında {{we'd}} var. Bu bir hayal cümlesi."}},
        {"baslik": "Bugün cumartesi olsaydı", "sahne": UC, "adimlar": [
            {"s": "{{If it was Saturday}}: bugün cumartesi olsaydı. Bakalım neler olurdu?", "ac": ["s-if"], "isaret": "s-if"},
            {"s": "{{We would sleep late}}: geç saate kadar uyurduk. Bu sonuçtan eminiz.", "ac": ["k-would"], "vurgu": ["k-would"], "isaret": "k-would"},
            {"s": "{{We could go out for pizza}}: pizza yemeye gidebilirdik. Buna imkânımız olurdu.", "ac": ["k-could"], "vurgu": ["k-could"], "isaret": "k-could"},
            {"s": "{{We might play the guitar}}: belki gitar çalardık. Bundan emin değiliz.", "ac": ["k-might"], "vurgu": ["k-might"], "isaret": "k-might"},
            {"s": "Üç kelimeden sonra da fiil yalın kaldı: {{sleep}}, {{go}}, {{play}}.", "vurgu": ["k-would", "k-could", "k-might"], "isaret": "s-if"},
            {"s": "Akılda kalsın: Hayalin sonucunda bu üç kelimeden birini ara.", "kapa": ["k-would", "k-could", "k-might"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3, 5],
         "ara": {"sonra": 3, "soru": "Emin olmadığımız sonuç hangisi? Dokun.", "hedef": "k-might", "dokun": ["k-would", "k-could", "k-might"]},
         "sor": {"soru": "{{If I had a ticket, I could go to the match.}} Bu kişi ne diyor?", "secenekler": ["Maça gidebilirdim.", "Maça gittim."], "dogru": 0, "ipucu": "Bileti var mı, yok mu? Önce onu düşün."}},
        {"baslik": "Olabilir mi, hayal mi?", "sahne": IKI, "adimlar": [
            {"s": "Solda Ece, sağda Ali var. İkisi de {{if}} ile bir cümle kuracak.", "vurgu": ["ece", "ali"], "isaret": "ece"},
            {"s": "Ece buluta bakıyor: {{If it rains, I'll take my umbrella.}} Yağmur yağarsa şemsiyemi alacağım.", "ac": ["s-ece", "sems"], "vurgu": ["bulut"], "isaret": "bulut"},
            {"s": "Sıra Ali'de: {{If I had wings, I'd fly to school.}} Kanatlarım olsaydı okula uçardım.", "ac": ["s-ali", "kanat"], "vurgu": ["kanat"], "isaret": "ali"},
            {"s": "Yağmur gerçekten yağabilir; Ece {{will}} dedi. Kanat ise bir hayal; Ali {{would}} dedi.", "ac": ["l-will", "l-would"], "isaret": "l-would"},
            {"s": "Tavsiye verirken de hayal kurarız: {{If I were you, I'd take a hat.}} Senin yerinde olsam yanıma şapka alırdım.", "kapa": ["s-ece", "s-ali", "l-will", "l-would", "kanat"], "ac": ["s-you"], "vurgu": ["s-you"], "isaret": "s-you"},
            {"s": "Akılda kalsın: Önce sor, bu gerçekten olabilir mi?", "kapa": ["s-you"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 2, "soru": "Olabilecek bir şeyi kim söylüyor? Dokun.", "hedef": "ece", "dokun": ["ece", "ali"]},
         "sor": {"soru": "{{If I were a fish, …}} Bu cümle nasıl biter?", "secenekler": ["{{I'll live in the sea.}}", "{{I'd live in the sea.}}"], "dogru": 1, "ipucu": "Bir insan gerçekten balık olabilir mi?"}},
    ],
    "kartlar": {
        "second conditional": {"bolum": 0, "kadar": 5, "vurgu": ["hayal"], "klip": [1, 5]},
        "if + past simple": {"bolum": 1, "kadar": 3, "vurgu": ["a-had"], "klip": [1, 4]},
        "would / wouldn't": {"bolum": 1, "kadar": 5, "vurgu": ["a-i"], "klip": [2, 5]},
        "could / might": {"bolum": 2, "kadar": 4, "vurgu": ["k-could", "k-might"], "klip": [2, 4]},
        "If I were you": {"bolum": 3, "kadar": 5, "vurgu": ["s-you"], "klip": [4, 5]},
        "first or second?": {"bolum": 3, "kadar": 4, "vurgu": ["l-will", "l-would"], "klip": [1, 4]},
    },
}
