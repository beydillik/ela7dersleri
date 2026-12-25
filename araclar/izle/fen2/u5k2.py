# Fen 2. dönem u5k2 — Geçmişten Günümüze Atom · İzle verisi (kitap s. 53 ve 55; merak s. 50)
# Kaynak: Democritus ve beş model teorisi (tarihler dahil) s. 55; bilimsel bilgi, hipotez, teori s. 53.
# Kitap dışı basitleştirme: modellerin renkleri, parçacık sayıları ve boyutları gösterimdir. Bilim insanı yüzü çizilmez, yalnız modeller.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_u5a.py")).items() if not k.startswith("__")})

_dizi = lambda yer: "".join(f"<circle cx='{x}' cy='{y}' r='7' fill='#f2c14e' stroke='#1b2340'/>" for x, y in yer)
ILK = svg("Democritus ve Dalton: ilk atom fikirleri",
    g("soru", tasi(110, 130, "<path d='M-26,16 L-20,-10 L4,-20 L24,-6 L28,16 Z' fill='#8a97b1'/>") + tasi(200, 130, "<path d='M0,-28 C0,-28 -20,-2 -20,8 A20,18 0 0 0 20,8 C20,-2 0,-28 0,-28 Z' fill='#5aa9ff'/>")
      + tasi(290, 130, "<path d='M-22,18 Q-26,-20 22,-24 Q24,16 -22,18 Z' fill='#57d68d'/><path d='M-22,18 L14,-16' stroke='#2f9e6e' stroke-width='3'/>") + yaz(200, 200, "Maddeler neyden oluşur?", 18, "#ffd166", True))
    + g("dem", tasi(104, 104, "<rect x='-70' y='-44' width='140' height='88' rx='6' fill='#f0e2bd'/><path d='M-76,-44 H76 M-76,44 H76' stroke='#b58d4a' stroke-width='9' stroke-linecap='round'/>") + yaz(104, 98, "atomos", 24, "#5b4320", True))
    + g("anlam", yaz(104, 122, "bölünemeyen", 14, "#5b4320")) + etk("l-dem", 104, 174, "Democritus")
    + g("dizi", tasi(64, 220, _dizi([(-22, 0), (-8, 0), (6, 0), (20, 0), (-22, 14), (-8, 14), (6, 14), (20, 14)])) + tasi(150, 220, _dizi([(0, -14), (-8, 0), (8, 0), (-16, 14), (0, 14), (16, 14)])) + yaz(104, 262, "aynı tür atomlar, farklı sıralar", 12, "#c9d3f2"))
    + g("dal", tasi(300, 112, "<g transform='scale(1.35)'>" + m_dalton() + "</g>")) + etk("l-dal", 300, 186, ["Dalton Atom Modeli", "1805"])
    + g("cok", tasi(300, 232, "<circle cx='-56' r='13' fill='#e5484d'/><circle cx='-18' r='13' fill='#3fbf6b'/><circle cx='20' r='13' fill='#9b6cd6'/><circle cx='56' r='13' fill='#d98a4b'/>") + yaz(300, 264, "her maddenin atomu farklı", 12, "#c9d3f2")))

TR = svg("Dalton, Thomson ve Rutherford atom modelleri",
    g("dal", tasi(70, 132, m_dalton()), tik=True) + etk("l-dal", 70, 200, ["Dalton", "1805"])
    + g("tho", tasi(196, 132, "<g transform='scale(1.35)'>" + g("t-kek", m_kek(), acik=True) + g("t-uzum", m_uzum(), acik=True) + "</g>"), tik=True) + etk("l-tho", 196, 210, ["Thomson", "1897"])
    + g("l-kek", tasi(196, 48, "<path d='M-20,4 L-14,22 H14 L20,4 Z' fill='#b5723c'/><path d='M-24,4 Q-22,-16 0,-16 Q22,-16 24,4 Z' fill='#f0a27e'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='2.6' fill='#4b2a5e'/>" for x, y in ((-12, -4), (0, -9), (11, -3), (-3, 0)))) + yaz(230, 50, "üzümlü kek", 13, "#ffd166", True, "start"))
    + g("rut", tasi(328, 132, "<g transform='scale(1.35)'>" + m_ruther() + "</g>"), tik=True) + etk("l-rut", 328, 210, ["Rutherford", "1912"]))

BM = svg("Bohr atom modeli ve modern atom teorisi",
    g("boh", tasi(108, 134, "<g transform='scale(2)'>" + m_bohr() + "</g>"), tik=True) + etk("l-boh", 108, 240, ["Bohr Atom Modeli", "1913"])
    + g("mod", tasi(292, 134, "<g transform='scale(2)'>" + m_modern() + "</g>"), tik=True) + etk("l-mod", 292, 240, ["Modern Atom Teorisi", "1930"]) + etk("l-bul", 292, 34, "elektron bulutu", renk="#9ccbff") + etk("l-kat", 108, 34, "katmanlar", renk="#ffd166"))

_SIRA = [("Dalton", "1805", m_dalton()), ("Thomson", "1897", m_thomson()), ("Rutherford", "1912", m_ruther()), ("Bohr", "1913", m_bohr(False)), ("Modern", "1930", m_modern())]
_kt = lambda id_, x, ad, ikon, renk: g(id_, tasi(x, 222, f"<rect x='-50' y='-36' width='100' height='66' rx='12' fill='#2a3563' stroke='{renk}' stroke-width='2.5'/>" + tasi(0, -14, ikon)) + yaz(x, 244, ad, 12, "#fff", True))
BILIM = svg("Atom modellerinin zaman sırası; hipotezden teoriye",
    g("cizgi", ok(24, 132, 380, 132, "#7d9bff", 2), acik=True)
    + "".join(g(f"m{i}", tasi(52 + 74 * i, 66, "<g transform='scale(.74)'>" + m + "</g>") + f"<circle cx='{52 + 74 * i}' cy='132' r='4.5' fill='#ffd166'/>" + yaz(52 + 74 * i, 118, a, 12, "#fff", True) + yaz(52 + 74 * i, 152, t, 12, "#c9d3f2")) for i, (a, t, m) in enumerate(_SIRA))
    + _kt("k-hip", 72, "Hipotez", "<circle cy='-3' r='9' fill='#ffd166'/><path d='M-4,8 H4 M-3,12 H3' stroke='#ffd166' stroke-width='2.5' stroke-linecap='round'/>", "#ffd166") + g("ok1", ok(128, 220, 144, 220))
    + _kt("k-den", 200, "Deney, gözlem", "<path d='M-4,-12 V-3 L-12,11 H12 L4,-3 V-12 M-7,-12 H7' fill='#5aa9ff' stroke='#fff' stroke-width='2' stroke-linejoin='round'/>", "#5aa9ff") + g("ok2", ok(256, 220, 272, 220))
    + _kt("k-teo", 328, "Teori", "<path d='M-14,-9 Q-7,-13 0,-8 Q7,-13 14,-9 V9 Q7,5 0,10 Q-7,5 -14,9 Z M0,-8 V10' fill='#57d68d' stroke='#1b2340' stroke-width='1.5'/>", "#57d68d"))

IZLE = {
    "baslik": "Atom fikrinin yolculuğu",
    "hap": [{"i": 2, "c": "Thomson elektronları, Rutherford {çekirdeği|elektron bulutunu} keşfetti."}, {"i": 5, "c": "Bilimsel bilgi {değişebilir|değişmez}, yeni bilgilerle gelişir."}],
    "bolumler": [
        {"baslik": "İlk fikirler", "sahne": ILK, "adimlar": [
            {"s": "İnsanlar çok eski zamanlardan beri merak etti: Maddeler neyden oluşur?", "ac": ["soru"], "vurgu": ["soru"], "isaret": "soru"},
            {"s": "Atom kavramını ilk kez filozof Democritus kullandı. Maddenin en küçük parçasına atomos dedi.", "kapa": ["soru"], "ac": ["dem", "l-dem"], "vurgu": ["dem"], "isaret": "dem"},
            {"s": "Atomos, Yunancada bölünemeyen demektir.", "ac": ["anlam"], "vurgu": ["dem"], "isaret": "anlam"},
            {"s": "Ona göre bütün maddeler aynı tür atomlardan oluşuyordu. Atomların sıralanışı değişince madde de değişiyordu.", "ac": ["dizi"], "vurgu": ["dizi"], "isaret": "dizi"},
            {"s": "1805 yılında Dalton farklı düşündü: Her maddenin kendine özgü bir atomu vardır.", "ac": ["cok", "l-dal"], "vurgu": ["cok", "l-dal"], "isaret": "cok"},
            {"s": "Dalton'a göre atom, içi dolu ve parçalanamayan sert bir küreye benziyordu.", "ac": ["dal"], "vurgu": ["dal"], "isaret": "dal"},
            {"s": "Akılda kalsın: Atom kavramını ilk kullanan Democritus, içi dolu küre modelini öneren Dalton'dur.", "kapa": ["cok", "dizi"], "vurgu": ["dem", "dal"], "isaret": "l-dem"}],
         "ozet": [1, 2, 5, 6],
         "sor": {"soru": "Dalton'a göre farklı maddelerin atomları nasıldır?", "secenekler": ["Birbirinden farklıdır", "Hepsi aynıdır"], "dogru": 0, "ipucu": "“Kendine özgü” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Thomson ve Rutherford", "sahne": TR, "bas": {"ac": ["dal", "l-dal"]}, "adimlar": [
            {"s": "Dalton, atomun parçalanamadığını düşünüyordu. Ama araştırmalar sürdü.", "vurgu": ["dal"], "isaret": "dal"},
            {"s": "1897 yılında Thomson, atomun yapısındaki elektronları keşfetti.", "ac": ["tho", "l-tho"], "vurgu": ["t-uzum"], "isaret": "l-tho"},
            {"s": "Atomu üzümlü keke benzetti. Kek pozitif yükleri, üzümler negatif yükleri temsil ediyordu.", "ac": ["l-kek"], "vurgu": ["tho", "l-kek"], "isaret": "l-kek"},
            {"s": "Bu iki yük, kürenin her yerine eşit biçimde dağılmıştı.", "vurgu": ["tho"], "isaret": "tho"},
            {"s": "1912 yılında Rutherford, atomun çekirdeğini keşfetti.", "ac": ["rut", "l-rut"], "vurgu": ["rut"], "isaret": "rut"},
            {"s": "Çekirdek ile yörüngeler arasında çok büyük boşluklar olduğunu söyledi. Bu model Güneş sistemine benzetilir.", "vurgu": ["rut", "l-rut"], "isaret": "rut"},
            {"s": "Akılda kalsın: Elektronu Thomson, çekirdeği Rutherford keşfetti.", "vurgu": ["l-tho", "l-rut"], "isaret": "l-tho"}],
         "ozet": [1, 2, 4, 6],
         "ara": {"sonra": 3, "soru": "Negatif yükleri hangi parçalar gösteriyor? Birine dokun.", "hedef": "t-uzum", "dokun": ["t-kek", "t-uzum"]},
         "sor": {"soru": "Güneş sistemine benzetilen modele dokun.", "hedef": "rut", "ad": "Rutherford atom modeli", "ipucu": "“Büyük boşluklar” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Bohr ve modern atom teorisi", "sahne": BM, "adimlar": [
            {"s": "1913 yılında Bohr, elektronların nerede dolandığını anlattı.", "ac": ["boh", "l-boh"], "vurgu": ["boh"], "isaret": "l-boh"},
            {"s": "Bohr'a göre elektronlar, çekirdeğin etrafındaki katmanlarda belirli bir düzenle dolanır.", "ac": ["l-kat"], "vurgu": ["boh", "l-kat"], "isaret": "l-kat"},
            {"s": "Her katmanda bulunabilecek elektron sayısı da bellidir.", "vurgu": ["boh"], "isaret": "boh"},
            {"s": "1930 yılında modern atom teorisi geldi. Bu teori, elektronun yerini olasılıkla anlatır.", "ac": ["mod", "l-mod"], "vurgu": ["mod"], "isaret": "l-mod"},
            {"s": "Elektronların bulunma olasılığının yüksek olduğu bölgelere elektron bulutu denir.", "ac": ["l-bul"], "vurgu": ["mod", "l-bul"], "isaret": "l-bul"},
            {"s": "Bu iki modelde de elektronlar çekirdeğin çevresindedir. Günümüzde gerçeğe en yakın kabul edilen model, modern atom teorisidir.", "vurgu": ["l-mod"], "isaret": "l-mod"},
            {"s": "Akılda kalsın: Bohr'da katman, modern atom teorisinde elektron bulutu vardır.", "vurgu": ["l-kat", "l-bul"], "isaret": "l-bul"}],
         "ozet": [1, 4, 5, 6],
         "ara": {"sonra": 4, "soru": "Elektron bulutu hangi modelde var? Dokun.", "hedef": "mod", "dokun": ["boh", "mod"]},
         "sor": {"soru": "Günümüzde gerçeğe en yakın kabul edilen model hangisidir?", "secenekler": ["Bohr atom modeli", "Modern atom teorisi"], "dogru": 1, "ipucu": "“Gerçeğe en yakın” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Bilimsel bilgi değişebilir", "sahne": BILIM, "adimlar": [
            {"s": "Sırayı bir daha görelim: Dalton, Thomson, Rutherford, Bohr ve modern atom teorisi.", "ac": ["m0", "m1", "m2", "m3", "m4"], "vurgu": ["m0", "m1", "m2", "m3", "m4"], "isaret": "m2"},
            {"s": "Atom hakkındaki görüşler zamanla değişti. Çünkü bilimsel bilgi değişmez değildir; yeni bilgilerle gelişir.", "vurgu": ["m0", "m4"], "isaret": "m4"},
            {"s": "Bir bilim insanı, soruna önce geçici bir çözüm önerir. Buna hipotez denir.", "ac": ["k-hip"], "vurgu": ["k-hip"], "isaret": "k-hip"},
            {"s": "Hipotez, uzun süren deney ve gözlemlerle sınanır.", "ac": ["ok1", "k-den"], "vurgu": ["k-den"], "isaret": "k-den"},
            {"s": "Doğrulanırsa teoriye dönüşür. Teoriler, neden ve nasıl sorularına cevap arar.", "ac": ["ok2", "k-teo"], "vurgu": ["k-teo"], "isaret": "k-teo"},
            {"s": "Teoriler de zamanla başka teorilere dönüşebilir.", "vurgu": ["k-teo"], "isaret": "k-teo"},
            {"s": "Akılda kalsın: Bilimsel bilgi değişebilir ve gelişebilir.", "kapa": ["k-hip", "k-den", "k-teo", "ok1", "ok2"], "vurgu": ["m0", "m1", "m2", "m3", "m4"], "isaret": "m2"}],
         "ozet": [1, 2, 4, 6],
         "ara": {"sonra": 4, "soru": "Geçici çözüm önerisi hangi kutuda? Dokun.", "hedef": "k-hip", "dokun": ["k-hip", "k-den", "k-teo"]},
         "sor": {"soru": "Bir hipotez ne zaman teoriye dönüşür?", "secenekler": ["Bir kişi ona inanınca", "Deney ve gözlemlerle doğrulanınca"], "dogru": 1, "ipucu": "“Sınanır” sözünün geçtiği cümleyi ve sonrasını hatırla."}},
    ],
    "kartlar": {
        "Democritus ve Dalton": {"bolum": 0, "kadar": 6, "vurgu": ["dem", "dal"], "klip": [1, 6]},
        "Thomson Atom Modeli": {"bolum": 1, "kadar": 3, "vurgu": ["tho", "l-tho"], "klip": [1, 4]},
        "Rutherford Atom Modeli": {"bolum": 1, "kadar": 6, "vurgu": ["rut", "l-rut"], "klip": [4, 6]},
        "Bohr Atom Modeli": {"bolum": 2, "kadar": 3, "vurgu": ["boh", "l-boh"], "klip": [0, 3]},
        "Modern Atom Teorisi": {"bolum": 2, "kadar": 5, "vurgu": ["mod", "l-bul"], "klip": [3, 6]},
        "Hipotez ve Teori": {"bolum": 3, "kadar": 5, "vurgu": ["k-hip", "k-teo"], "klip": [2, 6]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
