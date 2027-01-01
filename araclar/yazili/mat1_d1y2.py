"""Matematik 7 · 1. Dönem 2. Yazılı — Yazılıya Hazırlık verisi (#yazili2).
Kapsam: senaryo tablosu, Senaryo 3 (okulun seçtiği; Kemal, 30 Aralık 2026): MAT.7.4.2 (2), MAT.7.4.4 (1), MAT.7.4.5 (1), MAT.7.4.6 (1), MAT.7.6.1 (2) = 7 soru.
Kaynak: MEBİ "Yazılıya Hazırlanıyorum" Matematik 7, 1. Dönem 2. Yazılı (19 soru). Doküman senaryo ve puan vermez; seçim MEB'in "öğrenme çıktısı – soru no" tablosuyla:
7.1.4: 1, 2 · 7.4.1: 3, 4 · 7.4.2: 5, 6, 10 · 7.4.3: 7, 8 · 7.4.4: 8, 9, 10, 13 · 7.4.5: 11, 12, 13, 14, 15 · 7.4.6: 9, 14, 15 · 7.6.1: 16, 17, 18 · 7.6.2: 18, 19.
Kemal'in kararı (30 Aralık 2026): AZ AMA ÖZ. Önce geçer notu getiren çekirdek (★★★: 6, 9, 11, 16, 18), sonra birkaç ek (★★: 8, 13, 17), çok zorlayan ve uzun olanlara enerji yok
(10, 12, 14, 15 kenarda: mebAyrilan). Benzer soru yalnız çekirdekte, 1'er tane. Önceki hâl (12 kitap kalıbı soru, 24 benzer, 2 prova, 7 konu): git 9f516e5.
Animasyon: "anim" = araclar/izle/mat1/d1y2.py'deki bölüm sıraları. Her kartın son maddesi "Takılırsan bunu yaz".
Çalıştır: python3 -I araclar/yazili/mat1_d1y2.py"""
from itertools import permutations
import os, sys
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from yazili import Yazili, BOS, DY, SINAV, SIRALA
import cizim_mat as Z


def A(ad, *k):
    """Anahtar: k öğeleri kök ya da kök listesi (CARP / ARTI çıktısı)."""
    return {"ad": ad, "k": [y for x in k for y in (x if isinstance(x, list) else [x])]}
def _yaz(isaretler, sayilar):
    return [i.join(s) for s in dict.fromkeys(permutations([str(x) for x in sayilar])) for i in isaretler]
def SIRA(ad, *g): return {"ad": ad, "sira": [list(x) if isinstance(x, (list, tuple)) else [x] for x in g]}
def CARP(*s): return _yaz([" · ", "·", " x ", "x", " × ", "×", ".", " . ", "*", " * "], s)   # Ela çarpmayı nasıl yazarsa yazsın
def ARTI(*s): return _yaz([" + ", "+"], s)
def EKSI(a, b): return [f"{a} - {b}", f"{a}-{b}"]
def BOL(a, b): return [f"{a} : {b}", f"{a}:{b}", f"{a} ÷ {b}", f"{a}÷{b}", f"{a}/{b}"]
def M(harf, soru, cevap, an, formul=None, puan=None):
    m = {"harf": harf, "soru": soru, "cevap": cevap, "anahtarlar": an}
    if formul: m["formul"] = formul
    if puan is not None: m["puan"] = puan
    return m
def P(bas, ornek, havuz, k=None, hepsi=None, sira=None, serbest=False):
    d = {"bas": bas, "ornek": ornek, "havuz": havuz}
    if sira: d["sira"] = [list(x) if isinstance(x, (list, tuple)) else [x] for x in sira]
    duz = lambda l: [y for x in l for y in (x if isinstance(x, list) else [x])]
    if k: d["k"] = duz(k)
    if hepsi: d["hepsi"] = [duz(g) for g in hepsi]
    if serbest: d["serbest"] = True
    return d
def Q(m, tetik, notu, kisa, sec=None, *parcalar):
    """Maddeye kısa cevap, tetik, kalıp notu, basamak ekler. sec = (eksik, yanlış, ipucu, açıklama); ikizlerde None (doğrudan yazma)."""
    m.update(kisaCevap=kisa, tetik=tetik, kalipNot=notu, basamak={"parcalar": list(parcalar)})
    if sec: m["basamak"] = {"sec": {"secenekler": [kisa, sec[0], sec[1]], "dogru": 0, "ipucu": sec[2], "aciklama": sec[3]}, "parcalar": list(parcalar)}
    return m


K2, K4, K5, V = "MAT.7.4.2", "MAT.7.4.4-6", "MAT.7.4.5", "MAT.7.6.1"      # K4: MAT.7.4.4 (1 soru) + MAT.7.4.6 (1 soru) tek konu: ikisi de "taban alanı · yükseklik"
KA, KH, KD, KO, KG = K2, K4, K5, "MAT.7.6.1-O", "MAT.7.6.1-K"
KE = "MAT.7.6.1-E"      # küçük ek kart: evren ve örneklem (Kemal, 30 Aralık 2026: MEB dosyasında yok ama kazanımda var)
AD2 = "Dikdörtgenler prizmasının yüzey alanını yorumlayabilme"
AD4 = "Dikdörtgenler prizmasının hacim bağıntısını değerlendirebilme (MAT.7.4.4); günlük hayatta yüzey alanı ve hacim problemleri çözebilme (MAT.7.4.6)"
AD5 = "Hacim ölçme birimleri arasındaki ilişkileri değerlendirebilme"
ADV = "Kategorik veya nicel (sürekli) veri ile çalışabilme ve veriye dayalı karar verebilme"

Y = Yazili("mat1", "d1y2",
    baslik="1. Dönem 2. Yazılı", ders="Matematik", senaryo="Senaryo 3", sure=40, tarih="2027-01-04", anim="d1y2",
    dagilim={K2: 2, K4: 2, K5: 1, V: 2}, kazanimAd="konu",
    soruGiris="Bunlar <b>MEB'in yazılıya hazırlık soruları</b>; 2 “Ek Soru”yu biz yazdık. Önce <b>★★★ Banko</b> olan 5 soruyu öğren: yazılıdaki 7 sorunun 5'i bunlara benzeyebilir. Takılırsan <b>formülü ya da ilk işlemi yaz</b>: o satır da puan getirebilir.",
    giris="Yazılıda <b>7 soru</b> var: yüzey alanı 2, hacim 2, birimler 1, veri 2. Az ama öz çalışıyoruz: <b>oturumları sırayla</b> yap. Yazılıda <b>hiçbir soruyu boş bırakma</b>: formülü ya da ilk işlemi yaz.",
    mebToplam=19,
    mebHaric=[{"no": 1, "kazanim": "MAT.7.1.4", "ad": "rasyonel sayılarla işlem problemleri"}, {"no": 2, "kazanim": "MAT.7.1.4", "ad": "rasyonel sayılarla işlem problemleri"},
              {"no": 3, "kazanim": "MAT.7.4.1", "ad": "yapıların önden, üstten, yandan görünümleri"}, {"no": 4, "kazanim": "MAT.7.4.1", "ad": "yapıların önden, üstten, yandan görünümleri"},
              {"no": 7, "kazanim": "MAT.7.4.3", "ad": "hacmi eş nesnelerle karşılaştırma"}, {"no": 19, "kazanim": "MAT.7.6.2", "ad": "başkalarının grafik ve yorumlarını tartışma"}],
    mebAyrilan=[{"no": 10, "kazanim": "MAT.7.4.2", "neden": "uzun ve zor; önce buradaki soruları sağlamla."}, {"no": 12, "kazanim": "MAT.7.4.5", "neden": "uzun ve zor; önce buradaki soruları sağlamla."},
                {"no": 14, "kazanim": "MAT.7.4.6", "neden": "uzun ve zor; önce buradaki soruları sağlamla."}, {"no": 15, "kazanim": "MAT.7.4.6", "neden": "uzun ve zor; önce buradaki soruları sağlamla."}],
    kapsamDisi=["1. yazılının konuları"],
    puanNotu="Puanlar tahminidir: MEB'in sorularında puan yazmıyor, okul farklı dağıtabilir. Toplam 100.",
    kaynakNotu="MEB soruları: MEBİ “Yazılıya Hazırlanıyorum”, 1. Dönem 2. Yazılı. Uzun sorular küçük maddelere bölündü, çizimler yeniden yapıldı; cevaplar MEB'in çözümleriyle karşılaştırıldı. Ek sorular, benzer sorular ve prova bizim yazdıklarımız. Kitap sayfaları kartlarda.")


def YUZ(a, b): return [f"{x}{s}{y}" for x, y in ((a, b), (b, a)) for s in ("'e ", "'a ", "'ye ", " ve ", " ile ", " cm ve ", "cm ve ", " cm ile ", "cm x ", "cmx", " cm, ", " · ", "·", " x ", "x", " × ", "×", " e ", " a ", ".", " cm · ", " cm x ", " cm × ", "*")]

def DEG(ad, v): return [f"#{a}{j}{v}" for a in (ad, ad + "i") for j in (" ", ": ", " = ", "=", ":", " : ")] + ([f"#tepe{j}{v}" for j in (" ", ": ", " = ", "=")] if ad == "tepe değer" else [])   # "tepe değer 2": sayı adın hemen yanında olmalı

# =====================================================================
# KONULAR (5 + küçük ek kart): Hatırla kartları + boşluklu tekrar
# =====================================================================
Y.kazanim(kod=KA, ust=K2, ad=AD2, kisa="Yüzey Alanı", soru=2, renk="#d9480f",
    konular=["u2k2", "u2k3"], sayfa="s. 127–131", anim=[0, 1], svg=Z.h_acinim(), izle=[{"konu": "u2k2", "ad": "Prizma ve Açınımı"}],
    maddeler=["Kutunun <b>6 yüzü</b> var: <b>3 çift eş yüz</b>. (s. 128)",
              "<b>Yüzey alanı</b> = bütün yüzlerin alanlarının toplamı. <b>A = 2 · (a · b + a · c + b · c)</b> (s. 129)",
              "<b>Kare prizma:</b> 2 kare taban + 4 eş yan yüz. <b>Küp:</b> 6 · a · a. Birim <b>cm²</b>. (s. 131)",
              "<b>Açınım</b> kutunun açılmış hâlidir: 6 yüzün hepsi görünür. Eş yüzler <b>yan yana gelmez</b>. (s. 127)",
              "<b>Takılırsan bunu yaz:</b> üç farklı yüzün alanını tek tek bul. Sonra her birini 2 ile çarp."],
    kelimeler=["3 çift eş yüz", "2 · (a·b + a·c + b·c)", "2 taban + 4 yan yüz", "cm²"],
    hatalar=[{"yanlis": "3 yüzün alanını toplayıp bırakmak.", "dogru": "Her yüzden iki tane var: 2 ile çarp."},
             {"yanlis": "Üç ayrıtı birbiriyle çarpmak.", "dogru": "O hacimdir. Yüzey alanı yüzlerin toplamıdır."},
             {"yanlis": "Sonucu cm³ yazmak.", "dogru": "Alan kare birimle yazılır: cm²."}],
    tekrar=[{"c": "Kutunun {6|4|8} yüzü, {3|2|6} çift eş yüzü vardır.", "s": "s. 128"},
            {"c": "Üç farklı yüzün alanını bulurum, toplarım, {2|3|6} ile çarparım.", "s": "s. 129"},
            {"c": "Kare prizmada 2 kare taban ve {4|2|6} eş yan yüz vardır.", "s": "s. 131"},
            {"c": "Açınımda eş yüzler yan yana {gelmez|gelir}.", "s": "s. 127"},
            {"c": "Yüzey alanının birimi {cm²|cm³|cm} olur.", "s": "s. 131"}])

Y.kazanim(kod=KH, ust=K4, ad=AD4, kisa="Hacim: Taban Alanı · Yükseklik", soru=2, renk="#6741d9",
    konular=["u2k5", "u2k8"], sayfa="s. 139–142, 146, 152–154", anim=[2, 3], svg=Z.h_katman(), izle=[{"konu": "u2k5", "ad": "Dikdörtgenler Prizmasının Hacmi"}],
    maddeler=["<b>Hacim = taban alanı · yükseklik</b>. Birim <b>cm³, m³</b>. (s. 140, 146)",
              "Taban alanı hazır verilirse hemen <b>yükseklikle çarp</b>. (MEB soru 9)",
              "Virgüllü çarpma: önce virgülsüz çarp, sonra virgülü koy. 12 · 23 = 276 → <b>12 · 2,3 = 27,6</b>. (hatırlatma)",
              "<b>Kaç tane sığar?</b> Her ayrıtı küçük küpün ayrıtına böl, çıkan <b>üç sayıyı çarp</b>. (MEB soru 8)",
              "<b>Kaplama</b> (boya, kumaş) sorulursa yüzey alanı, <b>doldurma</b> sorulursa hacim. (s. 152–154)",
              "<b>Takılırsan bunu yaz:</b> Hacim = taban alanı · yükseklik. Sonra ilk çarpmayı yap. “Hangisini seçmeli?” derse seçtiğini <b>çünkü</b> ile yaz."],
    kelimeler=["taban alanı · yükseklik", "m³", "üç ayrıtı böl, sonra çarp", "çünkü"],
    hatalar=[{"yanlis": "Taban alanı ile yüksekliği toplamak.", "dogru": "Hacimde çarpılır: taban alanı · yükseklik."},
             {"yanlis": "“80'e kadar” derken 81'i de almak.", "dogru": "81, 80'den büyük: sınırı geçiyor."},
             {"yanlis": "Yalnız “B” yazmak.", "dogru": "İşlemi ve nedenini de yaz: “B, çünkü …”"}],
    tekrar=[{"c": "Hacim = taban alanı {·|+|:} yükseklik", "s": "s. 140"},
            {"c": "Hacmin birimi {m³|m²|m} olur.", "s": "s. 146"},
            {"c": "12 · 23 = 276 ise 12 · 2,3 = {27,6|2,76|276} olur.", "s": "hatırlatma"},
            {"c": "Kaç küp sığar? Her ayrıtı küpün ayrıtına {bölerim|eklerim}, çıkan üç sayıyı {çarparım|toplarım}.", "s": "MEB soru 8"},
            {"c": "Isıtıcı 80 m³'e kadar ısıtıyorsa evin hacmi {en fazla|en az} 80 m³ olmalı.", "s": "MEB soru 9"},
            {"c": "Seçimimin nedenini {çünkü|ama|belki} ile yazarım.", "s": "cevap kalıbı"}])

Y.kazanim(kod=KD, ust=K5, ad=AD5, kisa="Litreye Çevirme", soru=1, renk="#1971c2",
    konular=["u2k6", "u2k7"], sayfa="s. 146–148, 154", anim=[4, 5, 6], svg=Z.h_birim(), izle=[{"konu": "u2k7", "ad": "Sıvı Ölçme Birimleri"}],
    maddeler=["Köprü: <b>1 dm³ = 1 L</b>. Sayı hiç değişmez. (s. 147)",
              "<b>1 m³ = 1000 L</b>: 1000 ile çarp. <b>1000 cm³ = 1 L</b>: 1000'e böl. (s. 146–148)",
              "Sıvıda: 1 L = <b>10 dL</b> = <b>100 cL</b> = <b>1000 mL</b>. Litreye çevirirken bu sayıya <b>böl</b>. (s. 148)",
              "Yükseklik sorulursa: <b>hacim : taban alanı</b>. Önce litreyi cm³ yap: 1 L = 1000 cm³. (s. 154)",
              "<b>Takılırsan bunu yaz:</b> 1 L = 1 dm³ = 1000 cm³ = 1000 mL."],
    kelimeler=["1 dm³ = 1 L", "1 m³ = 1000 L", "mL, cm³ : 1000", "cL : 100", "dL : 10"],
    hatalar=[{"yanlis": "1 L = 100 mL", "dogru": "1 L = 1000 mL (100 olan cL)."},
             {"yanlis": "m³'ü litreye çevirirken bölmek.", "dogru": "m³ büyük birim: litreye geçerken 1000 ile çarpılır."},
             {"yanlis": "2 litreyi 2 cm³ almak.", "dogru": "1 L = 1000 cm³, 2 L = 2000 cm³."}],
    tekrar=[{"c": "1 dm³ = {1|10|1000} L", "s": "s. 147"},
            {"c": "mL'den L'ye çevirirken {1000'e|100'e|10'a} bölerim.", "s": "s. 148"},
            {"c": "cL'den L'ye çevirirken {100'e|1000'e|10'a} bölerim.", "s": "s. 148"},
            {"c": "1 m³ = {1000|100|10} L", "s": "s. 146–147"},
            {"c": "1000 cm³ = {1|10|100} L", "s": "s. 146–147"},
            {"c": "Yükseklik = hacim {:|·|+} taban alanı", "s": "s. 154"}])

Y.kazanim(kod=KO, ust=V, ad=ADV, kisa="Ortanca, Tepe Değer, Açıklık", soru=1, soruNot="Veriden 2 soru (2 konudan)", renk="#2f9e44",
    konular=["u3k5", "u3k6"], sayfa="s. 160, 176, 181", anim=[7, 8], svg=Z.h_ortanca(), izle=[],
    maddeler=["Her şeyden önce verileri <b>küçükten büyüğe sırala</b>. (MEB soru 16)",
              "<b>Ortanca:</b> sıranın ortasındaki sayı. Ortada iki sayı varsa topla, <b>2'ye böl</b>. (MEB soru 16)",
              "<b>Tepe değer:</b> en çok tekrar eden sayı. (s. 160)",
              "<b>Açıklık:</b> en büyük − en küçük. (s. 181)",
              "<b>Uç değer:</b> öbürlerinden çok uzak sayı. Ortalamayı bozar, <b>ortancayı etkilemez</b>. Uç değer varsa <b>ortancayı</b> seç. (s. 160, MEB soru 17)",
              "<b>Takılırsan bunu yaz:</b> sayıları sırala, sonra açıklığı bul. İkisi de kolay adım."],
    kelimeler=["küçükten büyüğe sırala", "ortanca: ortadaki", "tepe değer: en çok tekrar eden", "açıklık: en büyük − en küçük", "uç değer → ortanca"],
    hatalar=[{"yanlis": "Sıralamadan ortadaki sayıyı almak.", "dogru": "Önce küçükten büyüğe sırala, sonra ortaya bak."},
             {"yanlis": "Tepe değere en büyük sayı demek.", "dogru": "Tepe değer en çok tekrar edendir."},
             {"yanlis": "Uç değer varken ortalamayı seçmek.", "dogru": "Uç değer ortalamayı bozar; ortancayı seç."}],
    tekrar=[{"c": "Ortancayı bulmak için önce sayıları {küçükten büyüğe sıralarım|toplarım}.", "s": "MEB soru 16"},
            {"c": "Ortada iki sayı varsa toplar, {2'ye|10'a} bölerim.", "s": "MEB soru 16"},
            {"c": "Tepe değer en çok {tekrar eden|büyük olan} sayıdır.", "s": "s. 160"},
            {"c": "Açıklık = en büyük {−|+|:} en küçük", "s": "s. 181"},
            {"c": "Öbürlerinden çok uzak olan sayıya {uç değer|ortanca|tepe değer} denir.", "s": "MEB soru 17"},
            {"c": "Uç değer varsa {ortancayı|ortalamayı} seçerim, çünkü {ortanca|ortalama} uç değerden etkilenmez.", "s": "s. 160"}])

Y.kazanim(kod=KG, ust=V, ad=ADV, kisa="Hangisini Seçmeli? Ortalama ve Sapma", soru=1, soruNot="Veriden 2 soru (2 konudan)", renk="#c2255c",
    konular=["u3k6", "u3k7"], sayfa="s. 181–185", anim=[9, 10], svg=Z.h_yayilim(), izle=[],
    maddeler=["<b>Aritmetik ortalama</b> = verilerin toplamı : veri sayısı. (MEB soru 17)",
              "<b>Ortalama mutlak sapma</b>: verilerin ortalamadan ne kadar uzak olduğunu söyler. (s. 181)",
              "Sapma <b>küçükse istikrarlı</b>, <b>büyükse dalgalı</b>. (s. 182)",
              "Soruda sınır varsa (“en fazla 38 dakika”) <b>sınırı geçen gün var mı</b>, ona da bak. (MEB soru 18)",
              "<b>Takılırsan bunu yaz:</b> “… daha uygun, çünkü ortalama mutlak sapması daha küçük.”"],
    kelimeler=["sapması küçük = istikrarlı", "sapması büyük = dalgalı", "sınırı geçiyor mu?", "çünkü"],
    hatalar=[{"yanlis": "Yalnız ortalaması küçük olanı seçmek.", "dogru": "Sapmaya da bak: sapması büyükse bazı günler çok uzun sürer."},
             {"yanlis": "Sapması büyük olana istikrarlı demek.", "dogru": "Büyük sapma dalgalı demektir."},
             {"yanlis": "Yalnız adını yazmak.", "dogru": "Nedenini de yaz: “çünkü sapması daha küçük.”"}],
    tekrar=[{"c": "Ortalama = verilerin toplamı {:|·|−} veri sayısı", "s": "MEB soru 17"},
            {"c": "Sapması küçük olan daha {istikrarlıdır|dalgalıdır}.", "s": "s. 182"},
            {"c": "Sapması büyükse değerler bir çok, bir az olur: {dalgalıdır|istikrarlıdır}.", "s": "s. 182"},
            {"c": "Sınır verilmişse sınırı {geçen|yazan} gün var mı diye bakarım.", "s": "MEB soru 18"},
            {"c": "Cevabım: “B, {çünkü|ama|belki} sapması daha küçük.”", "s": "cevap kalıbı"}])

Y.kazanim(kod=KE, ust=V, ad=ADV, kisa="Evren ve Örneklem", soru=1, soruNot="Kısa ek konu", renk="#0c8599",
    konular=["u3k2"], sayfa="s. 165", anim=[11], svg=Z.h_evren(), izle=[],
    maddeler=["<b>Evren:</b> merak ettiğimiz grubun <b>hepsi</b>. (s. 165)",
              "<b>Örneklem:</b> evreni temsil etsin diye <b>seçtiğimiz</b> küçük grup. (s. 165)",
              "<b>Takılırsan bunu yaz:</b> “Evren: hepsi. Örneklem: seçilenler.” Sonra sorudaki sayıları ekle."],
    kelimeler=["evren: hepsi", "örneklem: seçilenler"],
    hatalar=[{"yanlis": "Örnekleme bütün grubu yazmak.", "dogru": "Bütün grup evrendir. Örneklem yalnız seçilenlerdir."}],
    tekrar=[{"c": "Merak ettiğimiz grubun hepsine {evren|örneklem} denir.", "s": "s. 165"},
            {"c": "Seçtiğimiz küçük gruba {örneklem|evren} denir.", "s": "s. 165"},
            {"c": "Evren örneklemden daha {geniştir|dardır}.", "s": "s. 165"},
            {"c": "Örneklem evreni {temsil etmelidir|gizlemelidir}.", "s": "s. 165"}])

# =====================================================================
# CEVAP KALIPLARI
# =====================================================================
Y.formul(id="yuzey", ad="Yüzey alanı", kalip="A = 2 · (a · b + a · c + b · c)", ne="“Yüzey alanı” sorularında", ornek="5, 3, 2 → 2 · (15 + 10 + 6) = 62 cm²")
Y.formul(id="hacim", ad="Hacim", kalip="Hacim = taban alanı · yükseklik", ne="“Hacim”, “kaç tane sığar” sorularında", ornek="Taban 20 m², yükseklik 3 m → 60 m³")
Y.formul(id="birim", ad="Litreye çevirme", kalip="1 L = 1 dm³ = 1000 cm³ = 1000 mL = 100 cL = 10 dL", ne="“Kaç litre” sorularında", ornek="300 mL → 300 : 1000 = 0,3 L")
Y.formul(id="sirala", ad="Sırala, bul", kalip="Sırala → ortanca → tepe değer → açıklık", ne="Ortanca, tepe değer, açıklık sorularında", ornek="2, 2, 3, 5, 9 → 3, 2 ve 7")
Y.formul(id="karar", ad="Seçim + çünkü", kalip="… daha uygun, çünkü …", ne="“Hangisini seçmeli?” sorularında", ornek="B Hattı, çünkü ortalama mutlak sapması daha küçük.")

# =====================================================================
# MEB SORULARI (9): ★★★ 6, 9, 11, 16, 18 · ★★ 8, 13, 17 · ★ 5. Metin MEB'in metni; madde bölmesi bizim.
# =====================================================================
Y.meb(id="m6", no=6, kazanim=KA, oncelik=3, svg=Z.kutu_svg("8 cm", "3 cm", "5 cm", g=160, h=100, d=74, etiket="Ayrıtları 8, 3 ve 5 cm olan prizma"),
    metin=["Ayrıtları 8 cm, 3 cm ve 5 cm olan bir dikdörtgenler prizması verilmiştir.", "Kareli zemindeki her bir karenin kenar uzunluğu 1 cm'dir."],
    maddeler=[
        {**Q(M("a", "Prizmanın bir yüzey açınımını kareli zemine çiziniz. (Kâğıda çiz, sonra yüzlerin kenarlarını buraya yaz.)", "Altı yüz var: iki tane 8'e 5, iki tane 8'e 3, iki tane 5'e 3 dikdörtgen.",
            [A("8'e 5 yüz", YUZ(8, 5)), A("8'e 3 yüz", YUZ(8, 3)), A("5'e 3 yüz", YUZ(5, 3))], "yuzey"),
          ["açınımını", "yüzlerin kenarlarını"], "6 yüz çiz: üç çeşit, her çeşitten iki tane.", "2 tane 8'e 5, 2 tane 8'e 3, 2 tane 5'e 3",
          ("8'e 5, 8'e 3 ve 5'e 3 birer yüz", "6 tane eş kare", "Kutunun kaç yüzü var? Her çeşitten kaç tane?", "Karşılıklı yüzler eştir: her çeşitten iki tane çizilir. (s. 128)"),
          P("Ön ve arka yüzün kenarları (uzunluk ve yükseklik):", "8'e 5", ["8'e 8", "3'e 3"], k=[YUZ(8, 5)]), P("Alt ve üst yüzün kenarları (uzunluk ve genişlik):", "8'e 3", ["5'e 5", "8'e 8"], k=[YUZ(8, 3)]),
          P("İki yan yüzün kenarları (yükseklik ve genişlik):", "5'e 3", ["5'e 5", "3'e 3"], k=[YUZ(5, 3)])), "cevapSvg": Z.kareli_acinim_svg(8, 3, 5, etiket="8, 3, 5 cm'lik kutunun bir açınımı")},
        Q(M("b", "Çizdiğiniz açınımdan yararlanarak prizmanın yüzey alanını hesaplayınız. İşlemlerinizi gösteriniz.", "8 · 5 = 40, iki tane: 80. 8 · 3 = 24, iki tane: 48. 5 · 3 = 15, iki tane: 30. Yüzey alanı: 80 + 48 + 30 = 158 cm².",
            [A("8 · 5 = 40", "#40", "#80"), A("8 · 3 = 24", "#24", "#48"), A("5 · 3 = 15", "#15", "#30"), A("Sonuç: 158 cm²", "158")], "yuzey"),
          ["yüzey alanını hesaplayınız"], "Üç farklı yüzü çarp, topla, 2 ile çarp, cm² yaz.", "2 · 40 + 2 · 24 + 2 · 15 = 158 cm²",
          ("40 + 24 + 15 = 79 cm²", "8 · 3 · 5 = 120 cm³", "Kaç yüzü topladın? Kutunun kaç yüzü var?", "Her yüzden iki tane olduğu için 2 · 79 = 158 cm². 8 · 3 · 5 hacmi verir. (s. 129)"),
          P("Ön yüz, 8 ile 5'in çarpımı:", "40", ["13", "45"], k=["40"]), P("Alt yüz, 8 ile 3'ün çarpımı:", "24", ["11", "32"], k=["24"]), P("Yan yüz, 5 ile 3'ün çarpımı:", "15", ["8", "18"], k=["15"]),
          P("Üçünün toplamı 79. İki katı:", "158 cm²", ["79 cm²", "81 cm²"], k=["158"]))],
    ikizler=[
        {"svg": Z.kutu_svg("4 cm", "4 cm", "10 cm", g=60, h=130, d=60, etiket="Taban ayrıtı 4 cm, yüksekliği 10 cm olan kare prizma"),
         "metin": ["Kare prizma biçimindeki bir parfüm kutusunun taban ayrıtı 4 cm, yüksekliği 10 cm'dir."],
         "maddeler": [
            Q(M("a", "Kutunun bir tabanının ve bir yan yüzünün alanını bulunuz.", "Taban karedir: 4 · 4 = 16 cm². Yan yüz: 4 · 10 = 40 cm².", [A("Taban: 16", "16"), A("Yan yüz: 40", "40")], "yuzey"),
              ["bir tabanının ve bir yan yüzünün alanını"], "Taban kare, yan yüz dikdörtgen: ikisini de çarp.", "Taban 16 cm², yan yüz 40 cm²", None,
              P("Taban kare, alanı:", "16 cm²", ["8 cm²", "12 cm²"], k=["16"]), P("Yan yüzün alanı:", "40 cm²", ["14 cm²", "28 cm²"], k=["40"])),
            Q(M("b", "Kutunun yüzey alanını bulunuz.", "2 taban: 2 · 16 = 32. 4 yan yüz: 4 · 40 = 160. Toplam: 32 + 160 = 192 cm².",
                [A("2 taban: 32", "32"), A("4 yan yüz: 160", "160"), A("Toplam: 192", "192")], "yuzey"),
              ["yüzey alanını"], "2 taban + 4 yan yüz, sonra topla.", "32 + 160 = 192 cm²", None,
              P("İki taban:", "32", ["16", "64"], k=["32"]), P("Dört yan yüz:", "160", ["80", "120"], k=["160"]), P("Toplam:", "192 cm²", ["176 cm²", "56 cm²"], k=["192"]))]}])

Y.meb(id="m9", no=9, kazanim=KH, oncelik=3, svg=Z.tablo_svg(["Model", "Taban alanı", "Yükseklik"], [["A Modeli", "30 m²", "2,7 m"], ["B Modeli", "32 m²", "2,4 m"], ["C Modeli", "33 m²", "2,5 m"]], [100, 110, 100], etiket="Üç ev modelinin taban alanı ve yüksekliği"),
    metin=["Sedef'in ailesi, yayladaki arsalarına yerleştirmek üzere modüler bir ev satın almak istiyor. Katalogdaki dikdörtgenler prizması biçiminde modellenen evlerin iç mekânlarına ait taban alanları ve yükseklikler verilmiştir.",
           "Ailenin mevcut ısıtıcısı 80 m³'e kadar olan mekânları ısıtabiliyor."],
    maddeler=[
        Q(M("a", "Sedef'in ailesi, mevcut ısıtıcısını kullanarak ısıtabileceği hangi modeli seçmelidir? İşlemlerinizi göstererek açıklayınız.",
            "Hacim = taban alanı · yükseklik. A: 30 · 2,7 = 81 m³. B: 32 · 2,4 = 76,8 m³. C: 33 · 2,5 = 82,5 m³. Isıtıcı 80 m³'e kadar ısıtıyor. B modelini seçmelidir, çünkü yalnız onun hacmi 80 m³'ten küçük.",
            [A("A: 81 m³", "81"), A("B: 76,8 m³", "76,8", "76.8"), A("C: 82,5 m³", "82,5", "82.5"), A("Karar: B modeli", "B modeli, ç", "B modeli ç", "B modelini", "B'yi", "B evi", "B seç", "B olmalı", "B uygun", "cevap B", "cevap: B", "B, çünkü", "B çünkü"), A("Neden: 80'den küçük", "küçük", "geçmi", "geçmez", "aşmı", "80'den az", "80 den az", "< 80")], "hacim"),
          ["hangi modeli seçmelidir"], "Üç hacmi bul, 80 ile karşılaştır, seç ve “çünkü” yaz.", "A: 81; B: 76,8; C: 82,5 m³. B modeli, çünkü 80'den küçük.",
          ("B modeli.", "C modeli, çünkü en büyük ev o.", "“İşlemlerinizi göstererek açıklayınız” ne istiyor?", "Üç hacim de hesaplanır; 80 m³'ü geçmeyen yalnız B'dir. (MEB çözümü)"),
          P("A'nın hacmi, 30 · 2,7 =", "81 m³", ["32,7 m³", "57 m³"], k=["81"]), P("B'nin hacmi, 32 · 2,4 =", "76,8 m³", ["34,4 m³", "768 m³"], k=["76,8", "76.8"]), P("C'nin hacmi, 33 · 2,5 =", "82,5 m³", ["35,5 m³", "825 m³"], k=["82,5", "82.5"]),
          P("Isıtıcı 80 m³'e kadar ısıttığı için seçilecek ev:", "B modeli", ["A modeli", "C modeli"], k=["B"]), P("Çünkü hacmi 80 m³'ten", "küçük", ["fazla", "uzun"], k=["küçük", "daha az"]))],
    ikizler=[
        {"svg": Z.tablo_svg(["Oda", "Taban alanı", "Yükseklik"], [["1. oda", "20 m²", "3,1 m"], ["2. oda", "22 m²", "2,5 m"], ["3. oda", "25 m²", "2,6 m"]], [100, 110, 100], etiket="Üç odanın taban alanı ve yüksekliği"),
         "metin": ["Bir klima 60 m³'e kadar olan odaları soğutabiliyor. Dikdörtgenler prizması biçimindeki üç odanın taban alanları ve yükseklikleri tabloda verilmiştir."],
         "maddeler": [
            Q(M("a", "Bu klima hangi odaya takılmalıdır? İşlemlerinizi göstererek açıklayınız.", "1. oda: 20 · 3,1 = 62 m³. 2. oda: 22 · 2,5 = 55 m³. 3. oda: 25 · 2,6 = 65 m³. Klima 2. odaya takılmalıdır, çünkü yalnız onun hacmi 60 m³'ten küçük.",
                [A("1. oda: 62", "62"), A("2. oda: 55", "55"), A("3. oda: 65", "65"), A("Karar: 2. oda", "2. odaya", "2. odayı", "2. odada", "2. oda, ç", "2. oda ç", "2.odaya", "2 odaya", "ikinci oda", "2. oda olmalı", "2. oda seç", "cevap 2"), A("Neden: 60'tan küçük", "küçük", "geçmi", "geçmez", "aşmı", "60'tan az")], "hacim"),
              ["hangi odaya"], "Üç hacmi bul, sınırla karşılaştır, seç ve “çünkü” yaz.", "62, 55 ve 65 m³. 2. oda, çünkü 60'tan küçük.", None,
              P("20 · 3,1 =", "62 m³", ["23,1 m³", "6,2 m³"], k=["62"]), P("22 · 2,5 =", "55 m³", ["24,5 m³", "5,5 m³"], k=["55"]), P("25 · 2,6 =", "65 m³", ["27,6 m³", "6,5 m³"], k=["65"]),
              P("Klimanın takılacağı yer:", "2. oda", ["1. oda", "3. oda"], k=["2. o", "2.o", "ikinci", "2 o"]), P("Çünkü hacmi 60 m³'ten", "küçük", ["fazla", "uzun"], k=["küçük", "daha az"]))]}])

Y.meb(id="m11", no=11, kazanim=KD, oncelik=3, svg=Z.tablo_svg(["No", "Ürün", "Hacim", "Hacim (L)"], [["1", "Su ısıtıcısı", "1700 mL", "?"], ["2", "Termos", "75 cL", "?"], ["3", "Saklama kabı", "2,4 dm³", "?"], ["4", "Buzdolabı", "0,35 m³", "?"], ["5", "Baharat kavanozu", "120 cm³", "?"], ["6", "Kahve fincanı", "0,9 dL", "?"]], [36, 126, 84, 74], etiket="Altı ürünün hacim bilgileri"),
    metin=["Bir mutfak eşyaları mağazası, internet sitesinde satılan ürünlerin iç hacimlerini aynı ölçme birimiyle göstermek istemektedir. Firmalardan gelen bilgiler tabloda farklı birimlerle verilmiştir."],
    maddeler=[
        Q(M("a", "Su ısıtıcısı (1700 mL), termos (75 cL) ve kahve fincanının (0,9 dL) iç hacimlerini litre cinsinden yazınız. İşlemlerinizi gösteriniz.", "1700 : 1000 = 1,7 L. 75 : 100 = 0,75 L. 0,9 : 10 = 0,09 L.",
            [A("Su ısıtıcısı: 1,7 L", "1,7", "1.7"), A("Termos: 0,75 L", "0,75", "0.75"), A("Fincan: 0,09 L", "0,09", "0.09")], "birim"),
          ["litre cinsinden"], "mL'yi 1000'e, cL'yi 100'e, dL'yi 10'a böl.", "1,7 L; 0,75 L; 0,09 L",
          ("1,7 L; 75 L; 0,9 L", "17 L; 7,5 L; 9 L", "Üçünü de çevirdin mi? 1 L kaç cL, kaç dL?", "1 L = 1000 mL = 100 cL = 10 dL. Litreye geçerken bölünür. (s. 148)"),
          P("Su ısıtıcısı, 1700 : 1000 =", "1,7 L", ["17 L", "170 L"], k=["1,7", "1.7"]), P("Termos, 75 : 100 =", "0,75 L", ["7,5 L", "75 L"], k=["0,75", "0.75"]), P("Kahve fincanı, 0,9 : 10 =", "0,09 L", ["9 L", "0,9 L"], k=["0,09", "0.09"])),
        Q(M("b", "Saklama kabı (2,4 dm³), buzdolabı (0,35 m³) ve baharat kavanozunun (120 cm³) iç hacimlerini litre cinsinden yazınız. İşlemlerinizi gösteriniz.", "1 dm³ = 1 L olduğu için 2,4 dm³ = 2,4 L. 0,35 · 1000 = 350 L. 120 : 1000 = 0,12 L.",
            [A("Saklama kabı: 2,4 L", "2,4 L", "2,4L", "2.4 L", "2,4 litre"), A("Buzdolabı: 350 L", "350"), A("Kavanoz: 0,12 L", "0,12", "0.12")], "birim"),
          ["litre cinsinden"], "dm³ aynı kalır, m³ 1000 ile çarpılır, cm³ 1000'e bölünür.", "2,4 L; 350 L; 0,12 L",
          ("2,4 L; 35 L; 120 L", "24 L; 3,5 L; 12 L", "1 m³ kaç litre? 1000 cm³ kaç litre?", "1 dm³ = 1 L, 1 m³ = 1000 L, 1000 cm³ = 1 L. (s. 146–147)"),
          P("Saklama kabı (dm³ ile L aynı):", "2,4 L", ["24 L", "240 L"], k=["2,4", "2.4"]), P("Buzdolabı, 0,35 · 1000 =", "350 L", ["35 L", "3,5 L"], k=["350"]), P("Baharat kavanozu, 120 : 1000 =", "0,12 L", ["12 L", "1,2 L"], k=["0,12", "0.12"]))],
    ikizler=[
        {"svg": Z.tablo_svg(["Kap", "Hacim", "Hacim (L)"], [["Sürahi", "2500 mL", "?"], ["Şişe", "50 cL", "?"], ["Bardak", "3 dL", "?"], ["Tencere", "4,5 dm³", "?"], ["Su deposu", "0,2 m³", "?"], ["Kutu", "600 cm³", "?"]], [120, 100, 90], etiket="Altı kabın hacim bilgileri"),
         "metin": ["Bir kampta kullanılacak kapların hacimleri tabloda farklı birimlerle verilmiştir."],
         "maddeler": [
            Q(M("a", "Sürahi (2500 mL), şişe (50 cL) ve bardağın (3 dL) hacmini litre cinsinden yazınız.", "2500 : 1000 = 2,5 L. 50 : 100 = 0,5 L. 3 : 10 = 0,3 L.", [A("Sürahi: 2,5 L", "2,5", "2.5"), A("Şişe: 0,5 L", "0,5", "0.5"), A("Bardak: 0,3 L", "0,3", "0.3")], "birim"),
              ["litre cinsinden"], "Litreye geç: mL : 1000, cL : 100, dL : 10.", "2,5 L; 0,5 L; 0,3 L", None,
              P("Sürahi, 2500 : 1000 =", "2,5 L", ["25 L", "250 L"], k=["2,5", "2.5"]), P("Şişe, 50 : 100 =", "0,5 L", ["5 L", "50 L"], k=["0,5", "0.5"]), P("Bardak, 3 : 10 =", "0,3 L", ["30 L", "3 L"], k=["0,3", "0.3"])),
            Q(M("b", "Tencere (4,5 dm³), su deposu (0,2 m³) ve kutunun (600 cm³) hacmini litre cinsinden yazınız.", "4,5 dm³ = 4,5 L. 0,2 · 1000 = 200 L. 600 : 1000 = 0,6 L.", [A("Tencere: 4,5 L", "4,5 L", "4,5L", "4.5 L", "4,5 litre"), A("Depo: 200 L", "200"), A("Kutu: 0,6 L", "0,6", "0.6")], "birim"),
              ["litre cinsinden"], "Litreye geç: dm³ aynı, m³ · 1000, cm³ : 1000.", "4,5 L; 200 L; 0,6 L", None,
              P("Tencere (dm³ ile L aynı):", "4,5 L", ["45 L", "450 L"], k=["4,5", "4.5"]), P("Su deposu, 0,2 · 1000 =", "200 L", ["20 L", "2 L"], k=["200"]), P("Kutu, 600 : 1000 =", "0,6 L", ["6 L", "60 L"], k=["0,6", "0.6"]))]}])

Y.meb(id="m16", no=16, kazanim=KO, oncelik=3, svg=Z.tablo_svg(["Çerçeve", "Bal (kg)", "Çerçeve", "Bal (kg)"], [["1.", "0,5", "6.", "2"], ["2.", "1", "7.", "1,5"], ["3.", "1,5", "8.", "1"], ["4.", "2", "9.", "0,5"], ["5.", "2,5", "10.", "0,5"]], [76, 76, 76, 76], baslik="Çıtalardan Alınan Balın Kütlesi (kg)", etiket="10 çerçeveden alınan bal: 0,5; 1; 1,5; 2; 2,5; 2; 1,5; 1; 0,5; 0,5 kg"),
    metin=["Sena, bir arı çiftliğindeki 10 çerçeveli bir kovanın her çerçevesinden alınan balın kütlesini ölçmüştür. Ölçüm sonuçları tabloda gösterilmiştir."],
    maddeler=[
        Q(M("a", "Tablodaki verilerin ortancasını, tepe değerini ve açıklığını gerekli işlemleri yazarak bulunuz.", "Sıralama: 0,5 – 0,5 – 0,5 – 1 – 1 – 1,5 – 1,5 – 2 – 2 – 2,5. Ortanca: (1 + 1,5) : 2 = 1,25 kg. Tepe değer: 0,5 kg (3 kez var). Açıklık: 2,5 − 0,5 = 2 kg.",
            [SIRA("Küçükten büyüğe sıralama", "0,5", "0,5", "0,5", "#1", "#1", "1,5"), A("Ortanca: 1,25", "1,25", "1.25"), A("Tepe değer: 0,5", DEG("tepe değer", "0,5")), SIRA("Açıklık: 2", ["açıklık"], ["#2", *EKSI("2,5", "0,5")])], "sirala"),
          ["ortancasını, tepe değerini ve açıklığını"], "Önce sırala; sonra ortadaki, en çok tekrar eden, en büyük − en küçük.", "Ortanca 1,25; tepe değer 0,5; açıklık 2,5 − 0,5 = 2 kg",
          ("Tepe değer 0,5 ve açıklık 2 kg", "Ortanca 2,5; tepe değer 2; açıklık 3 kg", "Soru üç şey istiyor. Üçü de var mı?", "10 veri var: ortadaki iki sayı 1 ve 1,5; toplayıp 2'ye bölünce 1,25. (MEB çözümü)"),
          P("10 veriyi küçükten büyüğe sırala. İlk beşi:", "0,5  0,5  0,5  1  1", ["0,5  1  1,5  2  2,5", "2,5  2  2  1,5  1,5"], sira=["0,5", "0,5", "0,5", "1", "1"]),
          P("Ortadaki iki sayı 1 ve 1,5. Toplayıp 2'ye bölünce ortanca:", "1,25 kg", ["2,5 kg", "1 kg"], k=["1,25", "1.25"]),
          P("En çok tekrar eden sayı (tepe değer):", "0,5 kg", ["2 kg", "2,5 kg"], sira=["0,5"]), P("Açıklık, en büyük − en küçük:", "2,5 − 0,5 = 2 kg", ["2,5 + 0,5 = 3 kg", "2,5 kg"], k=[EKSI("2,5", "0,5"), "#2"])),
        Q(M("b", "Sena, bir çerçeveden alınan balın kütlesini temsil edecek bir değer belirlemek istemektedir. Ortanca ile tepe değerden hangisini kullanmasının daha uygun olduğunu gerekçesiyle açıklayınız.", "Ortancayı kullanması daha uygundur. Çünkü tepe değer olan 0,5 kg verilerin en küçüğüdür; çerçevelerin çoğundan daha fazla bal alınmıştır. Ortanca ise verilerin tam ortasını gösterir.",
            [A("Ortanca", "ortanca"), A("Neden: tepe değer en küçük veri", "en küçü", "en az", "çok küçük", "daha fazla", "daha çok", "çoğu", "ortası", "ortayı", "ortada", "yarısı", "merkez")], "karar"),
          ["Ortanca ile tepe değerden", "gerekçesiyle"], "İkisinden birini seç, “çünkü” ile nedenini yaz.", "Ortanca, çünkü tepe değer (0,5) verilerin en küçüğü.",
          ("Ortanca.", "Tepe değer, çünkü en çok o tekrar ediyor.", "“Gerekçesiyle” ne istiyor?", "0,5 en küçük veri olduğu için bütün çerçeveleri iyi anlatmaz. (MEB çözümü)"),
          P("Daha uygun olan:", "ortanca", ["tepe değer", "açıklık"], k=["ortanca"]), P("Çünkü tepe değer (0,5) verilerin", "en küçüğü", ["ortalaması", "toplamı"], k=["en küçü", "en az"]))],
    ikizler=[
        {"svg": Z.tablo_svg(["Öğrenci", "Kitap", "Öğrenci", "Kitap"], [["1.", "2", "5.", "5"], ["2.", "3", "6.", "2"], ["3.", "2", "7.", "4"], ["4.", "6", "8.", "8"]], [76, 76, 76, 76], etiket="8 öğrencinin okuduğu kitap sayıları: 2, 3, 2, 6, 5, 2, 4, 8"),
         "metin": ["8 öğrencinin yaz tatilinde okuduğu kitap sayıları tabloda verilmiştir."],
         "maddeler": [
            Q(M("a", "Verilerin ortancasını, tepe değerini ve açıklığını bulunuz.", "Sıralama: 2 – 2 – 2 – 3 – 4 – 5 – 6 – 8. Ortanca: (3 + 4) : 2 = 3,5. Tepe değer: 2 (3 kez var). Açıklık: 8 − 2 = 6.",
                [SIRA("Küçükten büyüğe sıralama", "2", "2", "2", "3", "4", "5", "6", "8"), A("Ortanca: 3,5", "3,5", "3.5"), A("Tepe değer: 2", DEG("tepe değer", 2)), SIRA("Açıklık: 6", ["açıklık"], ["#6", *EKSI(8, 2)])], "sirala"),
              ["ortancasını, tepe değerini ve açıklığını"], "Sırala, sonra üçünü de bul: ortadaki, en çok tekrar eden, en büyük − en küçük.", "Ortanca 3,5; tepe değer 2; açıklık 8 − 2 = 6", None,
              P("8 veriyi küçükten büyüğe sırala. İlk beşi:", "2  2  2  3  4", ["2  3  2  6  5", "8  6  5  4  3"], sira=["2", "2", "2", "3", "4"]), P("Ortadaki 3 ile 4'ü toplayıp 2'ye bölünce ortanca:", "3,5", ["7", "3"], k=["3,5", "3.5"]), P("En çok tekrar eden sayı (tepe değer):", "2", ["8", "4"], k=["2"]), P("Açıklık, en büyük − en küçük:", "8 − 2 = 6", ["8 + 2 = 10", "8"], k=[EKSI(8, 2), "6"])),
            Q(M("b", "Bu öğrencilerin okuduğu kitap sayısını temsil etmek için ortanca mı, tepe değer mi daha uygundur? Gerekçesiyle yazınız.", "Ortanca daha uygundur. Çünkü tepe değer olan 2, verilerin en küçüğüdür; öğrencilerin çoğu daha çok kitap okumuştur.",
                [A("Ortanca", "ortanca"), A("Neden: tepe değer en küçük veri", "en küçü", "en az", "çok küçük", "daha fazla", "daha çok", "çoğu", "ortası", "ortayı", "ortada", "yarısı", "merkez")], "karar"),
              ["ortanca mı, tepe değer mi", "Gerekçesiyle"], "Birini seç, “çünkü” ile nedenini yaz.", "Ortanca, çünkü tepe değer (2) verilerin en küçüğü.", None,
              P("Daha uygun olan:", "ortanca", ["tepe değer", "açıklık"], k=["ortanca"]), P("Çünkü tepe değer (2) verilerin", "en küçüğü", ["ortalaması", "toplamı"], k=["en küçü", "en az"]))]}])

GUN = ["Pzt.", "Salı", "Çrş.", "Prş.", "Cuma"]
Y.meb(id="m18", no=18, kazanim=KG, oncelik=3,
    svg=Z.iki_sutun_svg(dict(xs=GUN, ys=[19, 41, 20, 40, 30], ust=50, adim=10, baslik="Grafik 1: A Hattı ile Yolculuk Süreleri", y_ad="Süre (dk.)", ort=30, sapma=8.4),
                        dict(xs=GUN, ys=[32, 36, 31, 37, 34], ust=50, adim=10, baslik="Grafik 2: B Hattı ile Yolculuk Süreleri", y_ad="Süre (dk.)", ort=34, sapma=2),
                        etiket="A Hattı 19, 41, 20, 40, 30 dakika; B Hattı 32, 36, 31, 37, 34 dakika", alt="Çizgi: ortalama · Mavi bölge: ortalama mutlak sapmanın olduğu aralık"),
    metin=["Seda okula A Hattı ya da B Hattı otobüsüyle gidebilmektedir. Bir hafta A Hattı, sonraki hafta B Hattı otobüsüyle gitmiştir. Yolculukların kaç dakika sürdüğü grafiklerde verilmiştir.", "Seda'nın sınava geç kalmaması için okula en fazla 38 dakikada ulaşması gerekmektedir."],
    maddeler=[
        Q(M("a", "Seda'nın hangi hattı tercih etmesi daha uygundur? Cevabınızı ortalama mutlak sapma değerlerini kullanarak gerekçeleriyle açıklayınız.",
            "B Hattı daha uygundur. B'nin ortalama mutlak sapması 2, A'nınki 8,4'tür. B'nin sapması küçük olduğu için süreleri istikrarlıdır ve hepsi 38 dakikadan kısadır. A Hattı dalgalıdır: salı 41, perşembe 40 dakika sürmüştür, Seda geç kalabilir.",
            [A("Karar: B Hattı", "B hat", "B'yi", "B otob", "B, çünkü", "B çünkü"), A("B'nin sapması küçük", "sapması küçük", "sapması daha küçük", "sapması en küçük", "sapma küçük", "sapma daha küçük", "sapması az", "sapması daha az", "sapma az", "küçük sapma", "az sapma", "sapması 2"), A("Süreler istikrarlı", "istikrar", "dalgalı", "düzenli", "birbirine yakın"), A("38 dakika sınırı", "38", "geç kal", "41")], "karar"),
          ["hangi hattı", "ortalama mutlak sapma"], "Birini seç; “çünkü sapması küçük, istikrarlı” yaz, sınıra da bak.", "B Hattı, çünkü sapması küçük (2): süreler istikrarlı, hepsi 38 dakikadan kısa.",
          ("B Hattı daha uygundur.", "A Hattı, çünkü ortalaması daha küçük.", "Soru gerekçe istiyor: sapma ne söylüyor?", "A'nın ortalaması küçük ama sapması büyük: salı ve perşembe 38 dakikayı geçmiş. (MEB çözümü)"),
          P("Daha uygun olan:", "B Hattı", ["A Hattı", "ikisi de aynı"], k=["B hat", "B"]), P("Çünkü B'nin ortalama mutlak sapması daha", "küçük", ["büyük", "uzun"], k=["küçük", "az"]), P("Bu yüzden B'nin süreleri", "istikrarlı", ["dalgalı", "yanlış"], k=["istikrar", "düzenli"]),
          P("A Hattı iki gün sınırı aşmış; Seda", "geç kalabilir", ["erken gelir", "yürüyebilir"], k=["geç kal"]))],
    ikizler=[
        {"svg": Z.tablo_svg(["Gün", "Metro (dk.)", "Otobüs (dk.)"], [["Pzt.", "22", "12"], ["Salı", "24", "28"], ["Çrş.", "23", "15"], ["Prş.", "21", "27"], ["Cuma", "20", "18"], ["Ortalama", "22", "20"], ["Ort. mutlak sapma", "1,2", "6"]], [130, 90, 90], etiket="Metro ve otobüs süreleri, ortalamaları ve sapmaları"),
         "metin": ["Ali antrenmana metroyla ya da otobüsle gidebiliyor. Birer hafta denediği yolculukların süreleri tabloda verilmiştir.", "Geç kalmamak için antrenmana en fazla 25 dakikada ulaşmalıdır."],
         "maddeler": [
            Q(M("a", "Ali'nin hangisiyle gitmesi daha uygundur? Ortalama mutlak sapma değerlerini kullanarak açıklayınız.", "Metro daha uygundur. Metronun sapması 1,2, otobüsünki 6'dır. Metronun sapması küçük olduğu için süreleri istikrarlıdır ve hepsi 25 dakikadan kısadır. Otobüs salı 28, perşembe 27 dakika sürmüştür, Ali geç kalabilir.",
                [A("Karar: metro", "metro"), A("Metronun sapması küçük", "sapması küçük", "sapması daha küçük", "sapması en küçük", "sapma küçük", "sapma daha küçük", "sapması az", "sapması daha az", "sapma az", "küçük sapma", "az sapma", "sapması 1,2"), A("Süreler istikrarlı", "istikrar", "dalgalı", "düzenli", "birbirine yakın"), A("25 dakika sınırı", "25", "geç kal", "28")], "karar"),
              ["hangisiyle", "Ortalama mutlak sapma"], "Seç; “çünkü sapması küçük, istikrarlı” yaz, sınırı da kontrol et.", "Metro, çünkü sapması küçük (1,2): süreler istikrarlı, hepsi 25 dakikadan kısa.", None,
              P("Daha uygun olan:", "metro", ["otobüs", "ikisi de aynı"], k=["metro"]), P("Çünkü ortalama mutlak sapması daha", "küçük", ["büyük", "uzun"], k=["küçük", "az"]), P("Bu yüzden süreleri", "istikrarlı", ["dalgalı", "yanlış"], k=["istikrar", "düzenli"]))]}])

Y.meb(id="m8", no=8, kazanim=KH, oncelik=2, svg=Z.kutu_svg("16 cm", "12 cm", "4 cm", g=170, h=46, d=110, etiket="Ayrıtları 16, 12 ve 4 cm olan lokum kutusu", alt="Bir lokum: ayrıtı 2 cm olan küp"),
    metin=["Bir lokum üreticisi, bir ayrıtının uzunluğu 2 cm olan küp biçimindeki lokumları, ayrıt uzunlukları 16 cm, 12 cm ve 4 cm olan dikdörtgenler prizması biçimindeki kutulara aralarında boşluk kalmayacak şekilde yerleştirmektedir."],
    maddeler=[
        Q(M("a", "Kutuda kaç lokum bulunmaktadır? İşlemlerinizi göstererek açıklayınız.", "Her ayrıta kaç lokum sığar: 16 : 2 = 8, 12 : 2 = 6, 4 : 2 = 2. Kutudaki lokum: 8 · 6 · 2 = 96. (Hacimle: 16 · 12 · 4 = 768, bir lokum 8 cm³, 768 : 8 = 96.)",
            [A("Ayrıtları 2'ye bölme (8, 6, 2) ya da hacim (768)", CARP(8, 6, 2), CARP(48, 2), BOL(16, 2), "768"), A("Sonuç: 96 lokum", "96")], "hacim"),
          ["kaç lokum"], "Her ayrıtı 2'ye böl, çıkan üç sayıyı çarp.", "8 · 6 · 2 = 96 lokum",
          ("8, 6 ve 2 lokum", "16 + 12 + 4 = 32 lokum", "Kenarlara kaç tane sığdığını buldun. Kutunun tamamı için ne yapmalı?", "Bir katmanda 8 · 6 = 48 lokum, 2 katman: 96. (MEB çözümü)"),
          P("16, 12 ve 4 cm'lik ayrıtlara sığan lokum sayıları:", "8, 6 ve 2", ["14, 10 ve 2", "18, 14 ve 6"], hepsi=[["8"], ["6"], ["2"]]), P("Bu üç sayının çarpımı:", "96 lokum", ["16 lokum", "48 lokum"], k=["96"]))])

Y.meb(id="m13", no=13, kazanim=KD, oncelik=2, svg=Z.kutu_svg("12,5 cm", "8 cm", "? cm", g=90, h=130, d=70, etiket="Tabanı 12,5 cm ve 8 cm, yüksekliği bilinmeyen şişe", alt="Hacim: 2 L"),
    metin=["Bir ürün tasarımcısı, üç boyutlu yazıcıyla üretmek üzere 2 litre süt alabilen, dikdörtgenler prizması biçiminde bir şişe tasarlamaktadır. Şişenin taban ayrıtları 12,5 cm ve 8 cm'dir."],
    maddeler=[
        Q(M("a", "Şişenin hacminin 2 litre olması için yüksekliği kaç santimetre olmalıdır? İşlemlerinizi gösteriniz.", "2 L = 2000 cm³. Taban alanı: 12,5 · 8 = 100 cm². Yükseklik: 2000 : 100 = 20 cm.",
            [A("2 L = 2000 cm³", "2000", "2 000", "2.000"), A("Taban alanı: 100 cm²", "#100"), A("Yükseklik: 20 cm", "#20")], "birim"),
          ["yüksekliği kaç santimetre"], "Litreyi cm³ yap, taban alanını bul, hacmi taban alanına böl.", "2 L = 2000 cm³, taban 100 cm², 2000 : 100 = 20 cm",
          ("2 L = 2000 cm³", "12,5 + 8 + 2 = 22,5 cm", "Bu ilk adım. Yüksekliği bulmak için hacmi neye bölersin?", "Yükseklik = hacim : taban alanı = 2000 : 100 = 20 cm. (MEB çözümü)"),
          P("2 L kaç cm³?", "2000 cm³", ["200 cm³", "20 cm³"], k=["2000", "2 000", "2.000"]), P("Taban alanı, 12,5 · 8 =", "100 cm²", ["20,5 cm²", "96 cm²"], k=["100"]), P("Yükseklik, hacim bölü taban alanı:", "20 cm", ["200 cm", "2 cm"], k=["#20"]))])

Y.meb(id="m17", no=17, kazanim=KO, oncelik=2, svg=Z.sutun_svg(["1. video", "2. video", "3. video", "4. video", "5. video"], [13, 15, 14, 158, 16], 180, 60, "Bilim Kulübü Videolarının İzlenme Süreleri", "Toplam süre (saat)", etiket="İzlenme süreleri: 13, 15, 14, 158 ve 16 saat"),
    metin=["Bir ortaokulun bilim kulübü, yaptığı deneyleri okulun video kanalında yayımlamaktadır. İlk beş videonun toplam izlenme süreleri grafikte gösterilmiştir. 4. video, bir bilim insanının paylaşmasının ardından çok sayıda kişi tarafından izlenmiştir.",
           "Kulüp başkanı Fatma, afişe “Videolarımızın her biri genellikle toplam … saat izleniyor.” cümlesini yazmak istemektedir."],
    maddeler=[
        Q(M("a", "Fatma'nın boşluğa yazacağı sayıyı belirlerken hangi özetleme aracını kullanması daha uygundur? Gerekçesini grafikteki verilere dayanarak açıklayınız.",
            "Ortancayı kullanması daha uygundur. Sıralama: 13, 14, 15, 16, 158; ortanca 15 saat. 158 bir uç değerdir. Uç değer aritmetik ortalamayı büyütür (43,2 saat) ama ortancayı etkilemez.",
            [A("Ortanca", "ortanca"), A("Uç değer: 158", "uç değer", "158"), A("Neden: uç değer ortancayı etkilemez", "etkile", "büyüt", "değiştirmez", "boz")], "karar"),
          ["hangi özetleme aracını", "Gerekçesini"], "Uç değer var mı bak; varsa ortancayı seç ve “çünkü” yaz.", "Ortanca, çünkü 158 uç değer: ortalamayı büyütür, ortancayı etkilemez.",
          ("Ortanca.", "Aritmetik ortalama, çünkü hep o kullanılır.", "“Gerekçesini” ne istiyor? 158'e dikkat et.", "Ortalama 43,2 saat çıkar; hiçbir video 43 saate yakın değil. Ortanca 15 saattir. (MEB çözümü)"),
          P("Daha uygun özetleme aracı:", "ortanca", ["aritmetik ortalama", "açıklık"], k=["ortanca"]), P("Öbürlerinden çok uzak olan sayının adı:", "uç değer", ["tepe değer", "orta sayı"], k=["uç"]), P("Bu sayı ortalamayı", "büyütür", ["küçültür", "siler"], k=["büyüt", "etkile", "boz"]))])

UC = ["#" + x for x in ("2, 4 ve 6", "2,4 ve 6", "2 4 ve 6", "2 ve 4 ve 6", "2,4,6", "2, 4, 6", "2 4 6", "2-4-6", "2 - 4 - 6", "2 -4 -6", "2., 4. ve 6", "2. 4. ve 6", "2. 4. 6")]
Y.meb(id="m5", no=5, kazanim=KA, oncelik=1, svg=Z.alti_acinim_svg(),
    metin=["Dikdörtgenler prizması şeklindeki bir zımba teli kutusunun ayrıt uzunlukları 5 cm, 3 cm ve 1 cm'dir. Bu kutunun yüzey açınımı olabileceği düşünülen altı çizim kareli kâğıda çizilmiştir.", "Her bir karenin kenar uzunluğu 1 cm'dir. Yüzler A'dan F'ye kadar harflerle adlandırılmıştır."],
    maddeler=[
        Q(M("a", "Hangi açınımlar katlandığında bu kutuyu oluşturur? Numaralarını yazınız.", "2, 4 ve 6. açınımlar kutuyu oluşturur.", [A("2, 4 ve 6", UC)], "yuzey"),
          ["Hangi açınımlar"], "Bak: yüz ölçüleri uyuyor mu, iki yüz üst üste geliyor mu? Numaraları yaz.", "2, 4 ve 6",
          ("Yalnız 2", "1, 3 ve 5", "Her çizimde 6 yüz var. Ölçüsü uymayan ya da üst üste gelen var mı?", "1'de E yüzü 2'ye 3 (uymaz), 3'te A ile F üst üste gelir, 5'te büyük yüzler B ile D yan yana. (MEB çözümü)"),
          P("Kutuyu oluşturan açınımlar:", "2, 4 ve 6", ["1, 3 ve 5", "1, 2 ve 3"], k=[UC])),
        Q(M("b", "Kutuyu oluşturmayan açınımların her biri için kutunun neden oluşmadığını yüzlerin harflerini kullanarak açıklayınız. (Birini yazman bile puan getirebilir.)", "1. açınım: E yüzü 2 cm'ye 3 cm, kutunun hiçbir yüzüne uymaz. 3. açınım: A ve F yüzleri üst üste gelir, alt yüz açık kalır. 5. açınım: 5'e 3'lük B ve D yüzleri yan yana; kutuda bunlar karşılıklı olmalı.",
            [SIRA("1. açınım: E yüzü uymaz", "1", "E ", ["uymaz", "uymuyor", "büyük", "2", "geniş", "yanlış"]), SIRA("3. açınım: A ve F üst üste gelir", "3", "A", "F", ["üst üste", "aynı yer", "çakış"]), SIRA("5. açınım: B ve D yan yana", "5", "B", "D", ["yan yana", "karşılıklı"])], "yuzey"),
          ["neden oluşmadığını", "yüzlerin harflerini"], "Harf + neden: uymuyor, üst üste geliyor ya da yan yana.", "1: E yüzü uymaz. 3: A ve F üst üste gelir. 5: B ve D yan yana.",
          ("1, 3 ve 5 olmaz.", "Kareleri az olduğu için olmaz.", "Harfleri kullandın mı? Neden olmadığını yazdın mı?", "MEB her çizim için yüzün harfini ve nedenini istiyor. (MEB çözümü)"),
          P("1. açınımda E yüzünün ölçüsü kutuya", "uymaz", ["renk verir", "eklenir"], k=["uymaz", "uymuyor", "uymad"]), P("3. açınımda A ve F katlanınca", "üst üste gelir", ["ayrı durur", "kaybolur"], k=["üst üste", "aynı yer", "çakış"]), P("5. açınımda eş olan B ve D", "yan yana", ["çok uzak", "çok küçük"], k=["yan yana"]))])

# EK SORULAR (2; bizim yazdıklarımız, MEB sorusu değil): Kemal'in isteği, 30 Aralık 2026. Kısa ve kolay; yüzey alanı problemi (MAT.7.4.6) + evren ve örneklem (MAT.7.6.1).
Y.meb(id="ek1", ek=True, etiket="Ek Soru 1", kazanim=KA, oncelik=2, svg=Z.kutu_svg("4 dm", "3 dm", "2 dm", g=140, h=70, d=94, etiket="Ayrıtları 4, 3 ve 2 dm olan hediye kutusu"),
    metin=["Ela, ayrıtları 4 dm, 3 dm ve 2 dm olan bir hediye kutusunun bütün yüzlerini kâğıtla kaplayacak. Kâğıdın 1 dm²si 2 TL'dir."],
    maddeler=[
        Q(M("a", "Kutuyu kaplamak için kaç dm² kâğıt gerekir? İşlemlerinizi gösteriniz.", "Kaplama olduğu için yüzey alanı bulunur. 4 · 3 = 12, 4 · 2 = 8, 3 · 2 = 6. Toplam 26. 2 · 26 = 52 dm².", [A("Yüzlerin alanları: 12, 8, 6", "#26", ARTI(12, 8, 6), ARTI(24, 16, 12), "12 + 12", "12+12", "#16", ARTI("4 · 3", "4 · 2", "3 · 2"), ARTI("4·3", "4·2", "3·2"), ARTI("4x3", "4x2", "3x2")), A("Sonuç: 52 dm²", "#52")], "yuzey"),
          ["kaplamak için"], "Kaplama → yüzey alanı: üç yüzü topla, 2 ile çarp.", "2 · 26 = 52 dm²",
          ("12 + 8 + 6 = 26 dm²", "4 · 3 · 2 = 24 dm³", "Kutunun kaç yüzü var? Kaçını topladın?", "Kaplama yüzey alanıdır; her yüzden iki tane var: 2 · 26 = 52 dm². (s. 129, 153)"),
          P("Üç farklı yüz 12, 8 ve 6 dm². Toplamları:", "26", ["20", "18"], k=["#26"]), P("Her yüzden iki tane var. Gereken kâğıt:", "52 dm²", ["28 dm²", "24 dm²"], k=["#52"])),
        Q(M("b", "Kâğıt için kaç TL ödenir?", "52 · 2 = 104 TL.", [A("Kâğıdı fiyatla çarpma", CARP(52, 2), ARTI(52, 52), "#104"), A("Sonuç: 104 TL", "#104")], "yuzey"),
          ["kaç TL"], "Bulduğun alanı fiyatla çarp.", "52 · 2 = 104 TL",
          ("52 TL", "52 + 2 = 54 TL", "1 dm² kâğıt 2 TL. 52 dm² için ne yaparsın?", "Ücret = alan · 1 dm²nin fiyatı. (s. 153)"),
          P("Kâğıdın alanını 2 TL ile çarpınca:", "104 TL", ["54 TL", "26 TL"], k=["#104"]))])

def GRUP(ad, v): return [f"#{a}{j}{x}" for a in (ad, ad + "i", ad + " ise") for j in (" ", ": ", ":", " : ", " = ", "=", ", ", " - ", "-", "\n", ":\n", ": \n") for x in v]
Y.meb(id="ek2", ek=True, etiket="Ek Soru 2", kazanim=KE, oncelik=2,
    metin=["Bir kütüphanenin 800 üyesi var. Üyelerin en sevdiği kitap türü araştırılacak. 800 kişiye sormak zor olduğu için her yaştan toplam 60 üye seçiliyor ve onlara soruluyor."],
    maddeler=[
        Q(M("a", "Bu araştırmanın evrenini ve örneklemini yazınız.", "Evren: kütüphanenin 800 üyesinin hepsi. Örneklem: seçilen 60 üye.",
            [A("Evren: 800 üye", GRUP("evren", ["800", "toplam 800", "bütün", "tüm", "hepsi", "üyelerin hepsi", "üyelerin tama"] + [f"{k} {x}" for k in ("kütüphanenin", "kütüphanedeki", "kütüphaneye", "kütüphane") for x in ("800", "bütün", "tüm", "üye")]), "#800 üye evren", "#800 kişi evren", "#800 üyenin hepsi evren", "hepsi evren"),
             A("Örneklem: seçilen 60 üye", GRUP("örneklem", ["60", "toplam 60", "seçil", "üyelerden seçil", "her yaştan"]), "#60 üye örneklem", "#60 kişi örneklem", "seçilenler örneklem")]),
          ["evrenini ve örneklemini"], "Evren: hepsi. Örneklem: seçilenler.", "Evren: 800 üye. Örneklem: seçilen 60 üye.",
          ("Evren: 800 üye.", "Evren: 60 üye. Örneklem: 800 üye.", "Soru kaç şey istiyor? Hepsi kaç kişi, seçilen kaç kişi?", "Evren merak edilen grubun hepsi, örneklem seçilen küçük gruptur. (s. 165)"),
          P("Merak edilen grubun hepsi, yani evren =", "800 üye", ["60 üye", "kitaplar"], k=["#800", "bütün", "tüm", "hepsi"]), P("Seçilen küçük grup, yani örneklem =", "60 üye", ["800 üye", "kitap türü"], k=["#60"]))])

# =====================================================================
# PİSİ'NİN CEVABINI DÜZELT (5; konu başına 1)
# =====================================================================
def KH_(kazanim, tur, soru, kuark, dogruSik, yanlis1, yanlis2, ipucu, aciklama, once, ornek, sonra, k, havuz):
    Y.kuark(kazanim=kazanim, tur=tur, soru=soru, kuark=kuark, secenekler=[dogruSik, yanlis1, yanlis2], dogru=0, ipucu=ipucu, aciklama=aciklama,
            dogruCevap=f"{once} {ornek} {sonra}".replace(" .", ".").strip(), tamamla={"once": once, "ornek": ornek, "sonra": sonra, "k": k, "havuz": havuz})

TAM, DOGRU_ = "Tam, eksik yok.", "Doğru, hata yok."
KH_(KA, "eksik", "Ayrıtları 5, 2 ve 1 cm olan kutunun yüzey alanını bulunuz.", "10 + 5 + 2 = 17",
   "Eksik: her yüzden iki tane var; 2 ile çarpılmamış.", "Yanlış: yüzler çarpılmalıydı.", TAM, "Kutunun kaç yüzü var, kaçı toplandı?", "Karşılıklı yüzler eştir: 2 · 17 = 34. (s. 129)",
   "10 + 5 + 2 = 17 ve 2 · 17 =", "34 cm²", ".", ["34"], ["17 cm²", "19 cm²"])
KH_(KH, "eksik", "Taban alanı 40 m² olan bir evin yüksekliği 3 m. Isıtıcı 100 m³'e kadar ısıtıyor. Bu ev uygun mu? Açıklayınız.", "40 · 3 = 120",
   "Eksik: karar yok; uygun mu, değil mi yazılmamış.", "Yanlış: 40 ile 3 toplanmalıydı.", TAM, "Soru “uygun mu” diyor. Cevapta bu var mı?", "120, 100'den büyük: ısıtıcı yetmez. (MEB soru 9'daki kalıp)",
   "40 · 3 = 120 m³. Uygun değil, çünkü 120, 100'den", "büyük", ".", ["büyük", "fazla"], ["küçük", "kısa"])
KH_(KD, "yanilgi", "250 mL kaç litredir?", "250 : 100 = 2,5 L",
   "Yanlış: mL'den litreye 1000'e bölünür.", "Yanlış: 1000 ile çarpılmalıydı.", DOGRU_, "1 litre kaç mL?", "1 L = 1000 mL: 250 : 1000 = 0,25 L. (s. 148)",
   "250 : 1000 =", "0,25 L", ".", ["0,25", "0.25"], ["2,5 L", "25 L"])
KH_(KO, "yanilgi", "Veriler: 4, 1, 9, 6, 2. Ortancayı bulunuz.", "Ortada 9 var. Ortanca 9.",
   "Yanlış: önce küçükten büyüğe sıralanmalıydı.", "Yanlış: ortanca en küçük sayıdır.", DOGRU_, "Ortaya bakmadan önce ne yapılır?", "Sıralama: 1, 2, 4, 6, 9. Ortadaki 4. (MEB soru 16'daki yol)",
   "Sıralarım: 1, 2, 4, 6, 9. Ortanca", "4", ".", ["4"], ["9", "6"])
KH_(KG, "eksik", "A servisinin sapması 7, B servisinin sapması 2. Hangisi daha istikrarlı? Gerekçesiyle yazınız.", "B servisi.",
   "Eksik: “çünkü” yok; neden yazılmalı.", "Yanlış: A daha istikrarlı.", TAM, "“Gerekçesiyle” ne istiyor?", "Sapması küçük olan istikrarlıdır. (s. 182)",
   "B servisi, çünkü ortalama mutlak sapması daha", "küçük", ".", ["küçük", "daha az"], ["büyük", "uzun"])

# =====================================================================
# PROVA (1): 7 soru, senaryo dağılımında, 100 puan (tahmini). Hepsi MEB kalıbında, kolay sayılar.
# =====================================================================
Y.prova(id="p1", ad="Prova", sorular=[
    {"kazanim": KA, "puan": 15, "benzer": "m6", "svg": Z.kutu_svg("6 cm", "4 cm", "3 cm", etiket="Ayrıtları 6, 4 ve 3 cm olan kutu"),
     "metin": ["Bir oyuncak kutusunun ayrıtları 6 cm, 4 cm ve 3 cm'dir."],
     "maddeler": [M("a", "Kutunun birbirinden farklı üç yüzünün alanlarını bulunuz.", "6 · 4 = 24, 6 · 3 = 18, 4 · 3 = 12 cm².", [A("24", "24"), A("18", "18"), A("12", "12")], "yuzey", puan=9),
                  M("b", "Kutunun yüzey alanını bulunuz.", "2 · (24 + 18 + 12) = 2 · 54 = 108 cm².", [A("Toplam: 54", "54", ARTI(24, 18, 12), ARTI(48, 36, 24)), A("108 cm²", "108")], "yuzey", puan=6)]},
    {"kazanim": KA, "puan": 14, "benzer": "m6", "svg": Z.kutu_svg("5 cm", "5 cm", "8 cm", g=74, h=118, d=74, etiket="Taban ayrıtı 5 cm, yüksekliği 8 cm olan kare prizma"),
     "metin": ["Kare prizma biçimindeki bir çay kutusunun taban ayrıtı 5 cm, yüksekliği 8 cm'dir."],
     "maddeler": [M("a", "Bir tabanın ve bir yan yüzün alanını bulunuz.", "Taban: 5 · 5 = 25 cm². Yan yüz: 5 · 8 = 40 cm².", [A("25", "25"), A("40", "40")], "yuzey", puan=8),
                  M("b", "Kutunun yüzey alanını bulunuz.", "2 · 25 + 4 · 40 = 50 + 160 = 210 cm².", [A("2 taban: 50", "50"), A("4 yan yüz: 160", "160"), A("210", "210")], "yuzey", puan=6)]},
    {"kazanim": KH, "puan": 14, "benzer": "m9", "svg": Z.tablo_svg(["Oda", "Taban alanı", "Yükseklik"], [["1. oda", "18 m²", "2,5 m"], ["2. oda", "21 m²", "2,5 m"]], [100, 110, 100], etiket="İki odanın taban alanı ve yüksekliği"),
     "metin": ["Bir nem alma cihazı 50 m³'e kadar olan odalarda kullanılabiliyor."],
     "maddeler": [M("a", "Cihaz hangi odada kullanılabilir? İşlemlerinizi göstererek açıklayınız.", "1. oda: 18 · 2,5 = 45 m³. 2. oda: 21 · 2,5 = 52,5 m³. 1. odada kullanılabilir, çünkü hacmi 50 m³'ten küçük.", [A("1. oda: 45", "45"), A("2. oda: 52,5", "52,5", "52.5"), A("Karar: 1. oda", "1. odada", "1. odaya", "1. odayı", "1. oda, ç", "1. oda ç", "1.odada", "1 odada", "birinci oda", "1. oda olmalı", "1. oda seç", "cevap 1"), A("Neden: 50'den küçük", "küçük", "geçmi", "geçmez", "aşmı", "50'den az")], "hacim", puan=14)]},
    {"kazanim": KH, "puan": 14, "benzer": "m8", "svg": Z.kutu_svg("10 cm", "8 cm", "6 cm", g=140, h=84, d=100, etiket="Ayrıtları 10, 8 ve 6 cm olan kutu"),
     "metin": ["Ayrıtları 10 cm, 8 cm ve 6 cm olan bir kutu, ayrıtı 2 cm olan küp şekerlerle boşluk kalmadan dolduruluyor."],
     "maddeler": [M("a", "Kutuya kaç küp şeker sığar? İşlemlerinizi gösteriniz.", "10 : 2 = 5, 8 : 2 = 4, 6 : 2 = 3. 5 · 4 · 3 = 60 küp şeker.", [A("Ayrıtları bölme (5, 4, 3) ya da hacim (480)", CARP(5, 4, 3), BOL(10, 2), "480"), A("60", "60")], "hacim", puan=14)]},
    {"kazanim": KD, "puan": 14, "benzer": "m11", "metin": ["1. 2300 mL = … L", "2. 40 cL = … L", "3. 3,5 dm³ = … L", "4. 700 cm³ = … L"],
     "maddeler": [M("a", "Ölçüleri litreye çeviriniz.", "1. 2,3 L  2. 0,4 L  3. 3,5 L  4. 0,7 L", [A("2,3 L", "2,3", "2.3"), A("0,4 L", "0,4", "0.4"), A("3,5 L", "3,5 L", "3,5L", "= 3,5", "=3,5", "3,5 litre"), A("0,7 L", "0,7", "0.7")], "birim", puan=14)]},
    {"kazanim": KO, "puan": 15, "benzer": "m16", "metin": ["Yedi çocuğun kalem sayıları: 4, 9, 4, 8, 6, 4, 7"],
     "maddeler": [M("a", "Verileri küçükten büyüğe sıralayınız.", "4, 4, 4, 6, 7, 8, 9", [SIRA("Sıralama", "4", "4", "4", "6", "7", "8", "9")], "sirala", puan=3),
                  M("b", "Ortancayı, tepe değeri ve açıklığı bulunuz.", "Ortanca 6, tepe değer 4, açıklık 9 − 4 = 5.", [A("Ortanca: 6", DEG("ortanca", 6), "ortancası 6"), A("Tepe değer: 4", DEG("tepe değer", 4)), SIRA("Açıklık: 5", ["açıklık"], ["#5", *EKSI(9, 4)])], "sirala", puan=12)]},
    {"kazanim": KG, "puan": 14, "benzer": "m18", "svg": Z.tablo_svg(["Gün", "1. servis (dk.)", "2. servis (dk.)"], [["Pzt.", "10", "20"], ["Salı", "28", "22"], ["Çrş.", "16", "21"], ["Prş.", "26", "23"], ["Cuma", "20", "19"], ["Ortalama", "20", "21"], ["Ort. mutlak sapma", "5,6", "1,2"]], [130, 95, 95], etiket="İki servisin süreleri, ortalamaları ve sapmaları"),
     "metin": ["Can okula 1. servis ya da 2. servisle gidebiliyor. Yolculuk süreleri tabloda verilmiştir. Geç kalmamak için en fazla 25 dakikada okulda olmalıdır."],
     "maddeler": [M("a", "Can hangi servisi seçmelidir? Ortalama mutlak sapma değerlerini kullanarak açıklayınız.", "2. servisi seçmelidir, çünkü ortalama mutlak sapması daha küçük (1,2). Süreleri istikrarlıdır ve hepsi 25 dakikadan kısadır. 1. servis iki gün 25 dakikayı geçmiştir.",
                   [A("Karar: 2. servis", "2. servis", "2.servis", "2 servis", "ikinci"), A("Sapması küçük", "sapması küçük", "sapması daha küçük", "sapması en küçük", "sapma küçük", "sapma daha küçük", "sapması az", "sapması daha az", "sapma az", "küçük sapma", "az sapma", "sapması 1,2"), A("İstikrarlı", "istikrar", "dalgalı", "düzenli"), A("25 dakika sınırı", "25", "geç kal", "28", "26")], "karar", puan=14)]}])

# Prova maddelerinin adımları (Kemal, 2 Ocak 2027: yanlışların doğrusunu babasıyla adım adım çözebilsin)
Y.adim("p1",
    s1a=[P("6 · 4 =", "24 cm²", ["10 cm²", "20 cm²"], k=["#24"]), P("6 · 3 =", "18 cm²", ["9 cm²", "16 cm²"], k=["#18"]), P("4 · 3 =", "12 cm²", ["7 cm²", "14 cm²"], k=["#12"])],
    s1b=[P("Üç yüzün toplamı, 24 + 18 + 12 =", "54", ["44", "64"], k=["#54"]), P("Her yüzden iki tane var, 2 · 54 =", "108 cm²", ["56 cm²", "98 cm²"], k=["#108"])],
    s2a=[P("Taban kare, 5 · 5 =", "25 cm²", ["10 cm²", "20 cm²"], k=["#25"]), P("Yan yüz, 5 · 8 =", "40 cm²", ["13 cm²", "45 cm²"], k=["#40"])],
    s2b=[P("İki taban, 2 · 25 =", "50", ["27", "100"], k=["#50"]), P("Dört yan yüz, 4 · 40 =", "160", ["80", "44"], k=["#160"]), P("Toplam, 50 + 160 =", "210 cm²", ["110 cm²", "200 cm²"], k=["#210"])],
    s3a=[P("1. odanın hacmi, 18 · 2,5 =", "45 m³", ["20,5 m³", "36 m³"], k=["#45"]), P("2. odanın hacmi, 21 · 2,5 =", "52,5 m³", ["23,5 m³", "42 m³"], k=["#52,5"]),
         P("Sınır 50 m³. Cihazın kullanılacağı yer:", "1. oda", ["2. oda", "iki oda da"], k=["1. o", "1.o", "1 o", "#1", "birinci"]), P("Çünkü hacmi 50 m³'ten", "küçük", ["fazla", "uzun"], k=["küçük", "^az"])],
    s4a=[P("10, 8 ve 6'yı 2'ye böl. Çıkan üç sayı:", "5, 4 ve 3", ["8, 6 ve 4", "12, 10 ve 8"], sira=["5", "4", "3"]), P("Bu üç sayının çarpımı:", "60 küp şeker", ["12 küp şeker", "30 küp şeker"], k=["#60"])],
    s5a=[P("2300 mL, 2300 : 1000 =", "2,3 L", ["23 L", "230 L"], k=["#2,3"]), P("40 cL, 40 : 100 =", "0,4 L", ["4 L", "40 L"], k=["#0,4"]), P("3,5 dm³ (dm³ ile L aynı):", "3,5 L", ["35 L", "350 L"], k=["#3,5"]), P("700 cm³, 700 : 1000 =", "0,7 L", ["7 L", "70 L"], k=["#0,7"])],
    s6a=[P("Küçükten büyüğe yedi sayı:", "4, 4, 4, 6, 7, 8, 9", ["4, 9, 4, 8, 6, 4, 7", "9, 8, 7, 6, 4, 4, 4"], sira=["4", "4", "4", "6", "7", "8", "9"])],
    s6b=[P("Yedi sayının ortadakisi (4. sıradaki), ortanca:", "6", ["4", "8"], k=["#6"]), P("En çok tekrar eden sayı, tepe değer:", "4", ["9", "7"], k=["#4"]), P("Açıklık, 9 − 4 =", "5", ["13", "9"], k=["#5"])],
    s7a=[P("Can'ın seçeceği servis:", "2. servis", ["1. servis", "ikisi de olur"], k=["2. s", "2.s", "2 s", "#2", "ikinci"]), P("Çünkü ortalama mutlak sapması daha", "küçük", ["büyük", "uzun"], k=["küçük", "^az"]),
         P("Bu yüzden süreleri", "istikrarlı", ["dalgalı", "karışık"], k=["istikrarlı", "düzenli"]), P("1. servis iki gün 25 dakikayı geçmiş. Onu seçerse Can", "geç kalabilir", ["erken gelir", "yürüyebilir"], k=["geç kalab", "geç kalır", "geç kalac", "gecik"])])

# =====================================================================
# HIZLI TEKRAR (Kemal, 2 Ocak 2027): kâğıtta provadan önce. Sayılar MEB sorularından, benzerlerden ve provadan farklı.
# =====================================================================
Y.hizli(KA, 0, ["Kutunun <b>6 yüzü</b> var: 3 çift eş yüz.", "Yüzey alanı = <b>2 · (üç farklı yüzün toplamı)</b>. Birim cm²."],
    BOS("Üç farklı yüzün alanını toplarım, sonra {2|3|6} ile çarparım.", "Her yüzün karşısında bir eşi var."),
    SINAV("Kutunun ayrıtları 5, 4 ve 2 cm. Yüzey alanı soruluyor. İlk ne yaparsın?", "Yüzler 20, 10 ve 8. Toplamı 38, iki katı 76 cm².", "Üç yüzü bulurum: 5 · 4, 5 · 2, 4 · 2", "Üç ayrıtı çarparım: 5 · 4 · 2", "Üç ayrıtı toplarım: 5 + 4 + 2"),
    DY("Kutunun dışını kâğıtla kaplamak için hacim bulunur.", False, "Kaplama yüzey alanıdır. Hacim, içini doldurmaktır."))
Y.hizli(KH, 2, ["Hacim = <b>taban alanı · yükseklik</b>. Birim cm³ ya da m³.", "Kaç küp sığar? Her ayrıtı <b>küpün ayrıtına böl</b>, çıkan üç sayıyı <b>çarp</b>.", "Seçtiğini <b>“çünkü”</b> ile yaz."],
    BOS("Hacim = taban alanı {·|+} yükseklik"),
    SINAV("Bir odanın taban alanı 15 m², yüksekliği 3 m. Hacmi kaç m³?", "15 · 3 = 45. Taban alanı hazırsa hemen yükseklikle çarp.", "45 m³", "18 m³", "5 m³"),
    SINAV("Kutunun ayrıtları 6, 4 ve 2 cm. İçine ayrıtı 2 cm olan küplerden kaç tane sığar?", "6 : 2 = 3, 4 : 2 = 2, 2 : 2 = 1. Üçünü çarp: 6 küp.", "3 · 2 · 1 = 6", "6 · 4 · 2 = 48", "6 + 4 + 2 = 12"),
    SIRALA("“Hangi modeli seçmelidir?” sorusunda ne yaparsın? Sırayla dokun.", "Her modelin hacmini bul", "Sonuçları sınırla karşılaştır", "“… çünkü …” diye yaz"))
Y.hizli(KD, 5, ["<b>1 dm³ = 1 L</b>. Sayı değişmez.", "<b>1 m³ = 1000 L</b>. 1000 ile çarp.", "mL ve cm³: <b>1000'e</b> böl. cL: <b>100'e</b> böl. dL: <b>10'a</b> böl."],
    BOS("900 mL = 900 : {1000|100|10} = 0,9 L"),
    BOS("60 cL = 60 : {100|1000|10} = 0,6 L"),
    SINAV("0,5 m³ kaç litredir?", "1 m³ = 1000 L. 0,5 · 1000 = 500.", "500 L", "50 L", "0,5 L"),
    DY("3,2 dm³ = 3,2 L", True, "dm³ ile litre aynıdır, sayı değişmez."))
Y.hizli(KO, 7, ["Önce <b>küçükten büyüğe sırala</b>.", "Ortanca: <b>ortadaki</b>. Tepe değer: <b>en çok tekrar eden</b>. Açıklık: <b>en büyük − en küçük</b>.", "Uç değer varsa <b>ortancayı</b> seç."],
    SIRALA("Ortancayı nasıl bulursun? Sırayla dokun.", "Sayıları küçükten büyüğe sırala", "Ortadaki sayıya bak", "Ortada iki sayı varsa topla, 2'ye böl"),
    SINAV("2, 2, 5, 6, 8 sayılarının tepe değeri kaç?", "2 iki kez geçiyor. 8 en büyük sayı, 5 ortanca.", "2", "8", "5"),
    BOS("2, 2, 5, 6, 8 için açıklık: 8 {−|+} 2 = 6"))
Y.hizli(KG, 10, ["Sapması <b>küçükse istikrarlı</b>, büyükse dalgalı.", "Kalıp: “… daha uygun, <b>çünkü ortalama mutlak sapması daha küçük</b>.”", "Sınır verilmişse <b>sınırı geçen gün</b> var mı, ona da bak."],
    SINAV("Yol sürelerinin ortalama mutlak sapması: 1. otobüs 1, 2. otobüs 6. Hangisi daha istikrarlı?", "Sapması küçük olan istikrarlıdır.", "1. otobüs", "2. otobüs"),
    BOS("Sapması 1 olan, sapması 6 olandan daha uygun, {çünkü|ama|belki} sapması daha {küçük|büyük}."))
Y.hizli(KE, 11, ["<b>Evren:</b> hepsi. <b>Örneklem:</b> seçilenler."],
    SINAV("Okulda 500 öğrenci var. 40 öğrenciye soru soruldu. Örneklem hangisi?", "Seçilen küçük grup örneklemdir. 500 öğrenci evrendir.", "40 öğrenci", "500 öğrenci"),
    BOS("Merak ettiğimiz grubun hepsine {evren|örneklem} denir."))

# =====================================================================
# OTURUMLAR (Kemal, 1 Ocak 2027: önce Ela tek başına, DUR, sonra birlikte; 2 Ocak 2027: Matematikte baba desteği artırıldı)
# Tek başına yalnız animasyon (ve provadan önce Hızlı Tekrar); boşluklar, bütün sorular ve tekrarlar babasıyla. Konu konu: doldur → soru.
# =====================================================================
Y.oturum("Yüzey Alanı ve Hacim", [f"izle:{KA}", f"izle:{KH}"], [f"doldur:{KA}", "soru:m6", f"doldur:{KH}", "soru:m9"])
Y.oturum("Litre ve Ortanca", [f"izle:{KD}", f"izle:{KO}"], ["tekrar:m6", f"doldur:{KD}", "soru:m11", f"doldur:{KO}", "soru:m16"])
Y.oturum("Sapma, Evren ve Örneklem", [f"izle:{KG}", f"izle:{KE}"], ["tekrar:m11", f"doldur:{KG}", "soru:m18", f"doldur:{KE}", "soru:ek2", "soru:ek1", "soru:m8"])
Y.oturum("Prova", ["hizli"], ["prova:p1", "eksik"])
Y.d["vakit"] = ["m17", "m13", "m5"]

Y.yaz()
