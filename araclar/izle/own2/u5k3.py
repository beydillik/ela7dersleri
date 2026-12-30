# Own It 2. dönem u5k3 — First conditional · İzle verisi (SB s. 61, WB s. 42, 96–97)
# İngilizce'nin ilk animasyonu (deneme; 30 Aralık 2026). Tren cümlesi WB s. 96'dan, telefon cümlesi WB s. 97'den; öteki cümleler bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_doga.py")).items() if not k.startswith("__")})
TUR2 = "#b8661a"
vir = lambda id_, x, y: g(id_, f"<text x='{x}' y='{y}' text-anchor='middle' fill='#ffd166' font-size='44' font-weight='800'>,</text>")

EV = sahne("Yağmurlu bir gün ve ev", koy(yaprakli(1.2), 46, 250) + g("ev", f"<rect x='150' y='172' width='140' height='82' fill='#ffe3b0' {ST}/><path d='M136,174 L220,122 L304,174 Z' fill='#c0563a' {ST}/><rect x='166' y='192' width='46' height='38' fill='#ffd98a' {ST}/><rect x='236' y='194' width='34' height='60' fill='#8a5a2e' {ST}/>" + "<circle cx='189' cy='212' r='8' fill='#f2c79a'/><path d='M176,230 Q189,212 202,230 Z' fill='#7a5ce0'/>", gizli=False)
    + g("gunes", koy(gunes(17), 350, 140), gizli=False) + g("yagmur", koy(yagmurbulut(1.1), 90, 138) + koy(yagmurbulut(1.1), 342, 138))
    + satir(62, ("p-if", "If it rains", 124, TUR2), ("p-son", "we'll stay at home", 188, MAVI), ara=26) + vir("vir", 166, 72)
    + satir(62, ("r-son", "We'll stay at home", 188, MAVI), ("r-if", "if it rains", 116, TUR2), ara=18) + bant("HAFTA SONU"))

def oda(id_, x, renk, ad): return g(id_, f"<rect x='{x}' y='104' width='172' height='152' rx='10' fill='{renk}' fill-opacity='.55' stroke='#fff' stroke-width='3'/><rect x='{x + 26}' y='92' width='120' height='28' rx='8' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + T(x + 86, 112, ad, 16, SARI), gizli=False)
ODA = sahne("Şart odası ve sonuç odası", "<rect width='400' height='300' fill='#2d3a66'/>" + oda("oda-if", 18, TUR2, "ŞART") + oda("oda-son", 210, MAVI, "SONUÇ")
    + "<path id='y-sol' d='M200,58 Q150,56 104,70' fill='none' stroke='none'/><path id='y-sag' d='M104,70 Q200,30 296,82 L296,222' fill='none' stroke='none'/>"
    + kel("a-cal", 104, 160, "If she calls,", 142, TUR2) + kel("b-ans", 296, 160, "I'll answer", 124, MAVI) + kel("c-bus", 104, 222, "If I'm busy,", 136, TUR2) + kel("d-won", 296, 160, "I won't answer", 154, KIRMIZI)
    + g("will", "<rect x='-36' y='-17' width='72' height='34' rx='17' fill='#2f7a5a' stroke='#fff' stroke-width='2.5'/>" + T(0, 6, "will", 18), gizli=False).replace("<g id='will'", "<g id='will' transform='translate(200 58)'") + g("x-kapi", koy(carpi(12), 160, 72)) + bant("İKİ ODA"), yer=300)

def cocuklar(k=1.35): return koy(kisi(0, 0, "#4f7cff", k), 0, 0) + koy(kisi(0, 0, "#ffb03a", k), 32, 0)
TRN = sahne("Tren istasyonu", "<rect y='226' width='400' height='74' fill='#7b8296'/><path d='M0,222 H400' stroke='#3a3f52' stroke-width='6'/>" + "<path id='y-tren' d='M232,220 H620' fill='none' stroke='none'/><path id='y-coc' d='M34,284 H92' fill='none' stroke='none'/>"
    + "<g id='tren' transform='translate(232 220)'>" + tren(1.05) + "</g>" + "<g id='coc' transform='translate(34 284)'>" + cocuklar() + "</g>"
    + satir(62, ("a-if", "If", 40, MOR), ("a-we", "we don't hurry up,", 168, TUR2), ("a-miss", "we'll miss the train", 170, MAVI), ara=5, boy=16) + satir(62, ("b-un", "Unless", 78, MOR), ("b-we", "we hurry up,", 118, TUR2), ("b-miss", "we'll miss the train", 170, MAVI), ara=8, boy=16)
    + g("esit", "<rect x='88' y='92' width='224' height='34' rx='10' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(200, 115, "if … not  =  unless", 18, SARI)) + g("iki", kel("i-don", 200, 109, "Unless we don't hurry", 210, KIRMIZI, gizli=False) + koy(carpi(13), 322, 109)) + bant("İSTASYONDA"), yer=226)

KAD = sahne("Ne kadar eminiz?", "<rect width='400' height='300' fill='#34466f'/><path d='M120,262 A80,80 0 0 1 280,262' stroke='#c9d3f2' stroke-width='22' fill='none'/><path d='M120,262 A80,80 0 0 1 176,186' stroke='#ff9f5a' stroke-width='22' fill='none'/><path d='M224,186 A80,80 0 0 1 280,262' stroke='#57d68d' stroke-width='22' fill='none'/>"
    + T(78, 262, "belki", 17, YUR) + T(326, 262, "eminim", 17, YAR) + g("kadran", "<circle cx='200' cy='262' r='11' fill='#fff'/>", gizli=False) + g("ib-tam", "<path d='M200,262 L258,232' stroke='#fff' stroke-width='7' stroke-linecap='round'/>") + g("ib-yari", "<path d='M200,262 L146,226' stroke='#fff' stroke-width='7' stroke-linecap='round'/>")
    + satir(62, ("a-if", "If I win,", 92, TUR2), ("a-i", "I", 30, MAVI), ("a-will", "will", 58, YESIL), ("a-be", "be very happy", 138, MAVI), ara=6, boy=16)
    + satir(62, ("b-if", "If I have enough money,", 226, TUR2), boy=16) + satir(104, ("b-i", "I", 30, MAVI), ("b-might", "might", 74, MOR), ("b-buy", "buy", 60, YESIL), ("b-ph", "a new phone", 124, MAVI), ara=8, boy=16)
    + satir(150, ("c-may", "may", 66, MOR), ("c-could", "could", 74, MOR), ara=24) + bant("EMİN MİSİN?"), yer=300)

IZLE = {
    "baslik": "Şart ve sonuç",
    "hap": [{"i": 2, "c": "{{unless}} = {{{if … not|if … will}}}: -mezse, -mazsa."}, {"i": 3, "c": "Emin değilsek: {{may}}, {{might}}, {{{could|won't}}}."}],
    "bolumler": [
        {"baslik": "Hafta sonu planı", "sahne": EV, "adimlar": [
            {"s": "Hafta sonu ne yapacağız? Cevap havaya bağlı.", "vurgu": ["ev"], "isaret": "ev"},
            {"s": "{{If it rains}}, yani yağmur yağarsa. Cümlenin bu parçasına şart denir.", "kapa": ["gunes"], "ac": ["yagmur", "p-if"], "vurgu": ["p-if"], "isaret": "p-if"},
            {"s": "{{We'll stay at home}}, yani evde kalacağız. Bu parçaya sonuç denir.", "ac": ["p-son"], "vurgu": ["p-son", "ev"], "isaret": "p-son"},
            {"s": "Cümle {{if}} ile başlıyor. O zaman iki parçanın arasına virgül koyarız.", "ac": ["vir"], "vurgu": ["vir"], "isaret": "vir"},
            {"s": "Parçaların yerini değiştirelim: {{We'll stay at home if it rains.}} Anlam aynı kaldı, virgül gitti.", "kapa": ["p-if", "p-son", "vir"], "ac": ["r-son", "r-if"], "vurgu": ["r-if"], "isaret": "r-if"},
            {"s": "Akılda kalsın: Uzun cümle görünce onu iki parçaya ayır.", "kapa": ["r-son", "r-if"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 2, "soru": "Şart olan parça hangisi? Dokun.", "hedef": "p-if", "dokun": ["p-if", "p-son"]},
         "sor": {"soru": "{{I'll call you if I'm late.}} Bu cümlede sonuç hangi parça?", "secenekler": ["{{I'll call you}}", "{{if I'm late}}"], "dogru": 0, "ipucu": "Önce cümleyi iki parçaya ayır. Biri olursa öbürü olacak."}},
        {"baslik": "Will hangi odaya girer?", "sahne": ODA, "adimlar": [
            {"s": "Cümlemizin iki odası var. Soldaki şart odası, sağdaki sonuç odası.", "vurgu": ["oda-if", "oda-son"], "isaret": "oda-if"},
            {"s": "{{will}}, şart odasına girmek istiyor. Ama kapı ona kapalı!", "yol": {"n": "will", "p": ["y-sol"]}, "ac": ["x-kapi"], "isaret": "will"},
            {"s": "Şart odasında geniş zaman oturur: {{If she calls}}. Yani, o ararsa.", "ac": ["a-cal"], "vurgu": ["a-cal"], "isaret": "a-cal"},
            {"s": "{{will}} sağ tarafa geçti: {{I'll answer}}. Yani, cevap vereceğim.", "kapa": ["x-kapi"], "ac": ["b-ans"], "yol": {"n": "will", "p": ["y-sag"]}, "vurgu": ["b-ans"], "isaret": "b-ans"},
            {"s": "Bir cümle daha: {{If I'm busy}}, meşgulsem. {{I won't answer}}, cevap vermeyeceğim.", "kapa": ["b-ans", "a-cal", "will"], "ac": ["c-bus", "d-won"], "vurgu": ["d-won"], "isaret": "d-won"},
            {"s": "Olumsuz sonuçta {{will}} yerine {{won't}} geldi.", "vurgu": ["d-won"], "isaret": "d-won"},
            {"s": "Akılda kalsın: Cümle kurunca iki odayı da kontrol et.", "kapa": ["c-bus", "d-won"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Geniş zaman hangi parçada? Dokun.", "hedef": "a-cal", "dokun": ["a-cal", "b-ans"]},
         "sor": {"soru": "{{If you ____ tired, we'll stop.}} Boşluğa hangisi gelir?", "secenekler": ["{{will be}}", "{{are}}"], "dogru": 1, "ipucu": "Boşluk hangi odada, ona bak."}},
        {"baslik": "Tren kaçıyor", "sahne": TRN, "adimlar": [
            {"s": "Tren birazdan kalkacak. Çocuklar ise yavaş yavaş yürüyor.", "yol": {"n": "coc", "p": ["y-coc"]}, "isaret": "coc"},
            {"s": "{{If we don't hurry up, we'll miss the train.}} Acele etmezsek treni kaçıracağız.", "ac": ["a-if", "a-we", "a-miss"], "vurgu": ["a-we"], "isaret": "a-we"},
            {"s": "{{if}} ile {{not}} yerine tek bir kelime söyleyebiliriz: {{unless}}.", "ac": ["esit"], "isaret": "esit"},
            {"s": "{{Unless we hurry up, we'll miss the train.}} Anlam değişmedi.", "kapa": ["a-if", "a-we", "a-miss", "esit"], "ac": ["b-un", "b-we", "b-miss"], "isaret": "b-we"},
            {"s": "Dikkat! {{unless}} zaten olumsuz. Yanına bir de {{don't}} koyarsak cümle bozulur.", "ac": ["iki"], "isaret": "iki"},
            {"s": "Çocuklar acele etmedi. Tren de onları beklemedi!", "kapa": ["iki"], "yol": {"n": "tren", "p": ["y-tren"]}, "isaret": "coc"},
            {"s": "Akılda kalsın: Bu kelimeyi görünce cümleyi bir de {{if}} ile kur.", "kapa": ["b-un", "b-we", "b-miss"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Olumsuz anlamı hangi kelime veriyor? Dokun.", "hedef": "b-un", "dokun": ["b-un", "b-we", "b-miss"]},
         "sor": {"soru": "{{Unless it rains, we'll play outside.}} Ne zaman dışarıda oynarız?", "secenekler": ["Yağmur yağarsa", "Yağmur yağmazsa"], "dogru": 1, "ipucu": "Cümleyi {{if}} ile yeniden kurmayı dene."}},
        {"baslik": "Emin misin, belki mi?", "sahne": KAD, "adimlar": [
            {"s": "Bu gösterge, sonuçtan ne kadar emin olduğumuzu gösteriyor.", "vurgu": ["kadran"], "isaret": "kadran"},
            {"s": "{{If I win, I will be very happy.}} Kazanırsam çok mutlu olacağım. Bundan eminim!", "ac": ["a-if", "a-i", "a-will", "a-be", "ib-tam"], "vurgu": ["a-will"], "isaret": "a-will"},
            {"s": "Başka bir cümle: {{If I have enough money, I might buy a new phone.}}", "kapa": ["a-if", "a-i", "a-will", "a-be", "ib-tam"], "ac": ["b-if", "b-i", "b-might", "b-buy", "b-ph"], "isaret": "b-if"},
            {"s": "Param yeterse belki telefon alırım, belki almam. İbre bu kez “belki” yazısına döndü.", "ac": ["ib-yari"], "vurgu": ["ib-yari"], "isaret": "ib-yari"},
            {"s": "Bu “belki” anlamını {{might}} verdi. {{may}} ve {{could}} da aynı işi yapar.", "ac": ["c-may", "c-could"], "vurgu": ["b-might"], "isaret": "b-might"},
            {"s": "Akılda kalsın: Konuşan kişi ne kadar emin, ona dikkat et.", "kapa": ["ib-yari", "c-may", "c-could", "b-if", "b-i", "b-might", "b-buy", "b-ph"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 3, "soru": "“Belki” diyen kelime hangisi? Dokun.", "hedef": "b-might", "dokun": ["b-if", "b-might", "b-ph"], "gizle": ["ib-yari"]},
         "sor": {"soru": "{{If the bus is late, we could be late too.}} Bu kişi ne diyor?", "secenekler": ["Kesin geç kalacağız.", "Belki geç kalırız."], "dogru": 1, "ipucu": "Sonuç parçasındaki yardımcı kelimeye bak."}},
    ],
    "kartlar": {
        "if": {"bolum": 0, "kadar": 3, "vurgu": ["p-if"], "klip": [1, 3]},
        "comma (,)": {"bolum": 0, "kadar": 4, "vurgu": ["vir"], "klip": [3, 5]},
        "if + present simple": {"bolum": 1, "kadar": 3, "vurgu": ["a-cal"], "klip": [1, 3]},
        "will / won't": {"bolum": 1, "kadar": 5, "vurgu": ["d-won"], "klip": [3, 6]},
        "unless": {"bolum": 2, "kadar": 4, "vurgu": ["b-un"], "klip": [1, 5]},
        "may / might / could": {"bolum": 3, "kadar": 5, "vurgu": ["b-might"], "klip": [2, 5]},
    },
}
