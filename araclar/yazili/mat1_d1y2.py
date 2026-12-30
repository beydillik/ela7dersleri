"""Matematik 7 · 1. Dönem 2. Yazılı — Yazılıya Hazırlık verisi (#yazili2).
Kapsam: senaryo tablosu, Senaryo 3 (okulun seçtiği; Kemal, 30 Aralık 2026): MAT.7.4.2 (2), MAT.7.4.4 (1), MAT.7.4.5 (1), MAT.7.4.6 (1), MAT.7.6.1 (2) = 7 soru.
MAT.7.4.1 (görünümler), MAT.7.4.3 (hacmi eş nesnelerle yorumlama), MAT.7.1.4 ve MAT.7.6.2 bu senaryoda YOK.
MEB'in bu yazılı için hazır örnek sorusu yok: sorular ders kitabındaki soru kalıplarından yeni sayılarla yazıldı (soruBaslik = "Örnek Sorular"); bağlamların çoğu kitap dışıdır.
Kemal'in amacı: Ela önce soruyu kendisi denesin ve bir şey yazsın; çözemezse de puan alsın. Bu yüzden her Hatırla kartının son maddesi "Takılırsan bunu yaz",
anahtarların ilki çoğunlukla formül ya da ilk işlemdir. Animasyon (30 Aralık 2026): her konunun Hatırla adımı 2 kısa sesli bölüm ("anim" = araclar/izle/mat1/d1y2.py'deki bölüm sıraları);
"izle" = konunun uzun animasyonu, katlı yazılı karttan açılır.
Çalıştır: python3 araclar/yazili/mat1_d1y2.py"""
import os, sys
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from yazili import Yazili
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


K2, K4, K5, K6, V = "MAT.7.4.2", "MAT.7.4.4", "MAT.7.4.5", "MAT.7.4.6", "MAT.7.6.1"
KA, KB, KC, KD, KE, KF, KG = "MAT.7.4.2-A", "MAT.7.4.2-B", "MAT.7.4.4-H", "MAT.7.4.5-B", "MAT.7.4.6-P", "MAT.7.6.1-A", "MAT.7.6.1-B"
AD2 = "Dikdörtgenler prizmasının yüzey alanını yorumlayabilme"
AD4 = "Dikdörtgenler prizmasının hacim bağıntısını değerlendirebilme"
AD5 = "Hacim ölçme birimleri arasındaki ilişkileri değerlendirebilme"
AD6 = "Günlük hayat durumlarında dikdörtgenler prizmaları ile modellenen cisimlerin yüzey alanı ve hacmine yönelik problem çözebilme"
ADV = "Kategorik veya nicel (sürekli) veri ile çalışabilme ve veriye dayalı karar verebilme"

Y = Yazili("mat1", "d1y2",
    baslik="1. Dönem 2. Yazılı", ders="Matematik", senaryo="Senaryo 3", sure=40, tarih="2027-01-04", anim="d1y2",
    dagilim={K2: 2, K4: 1, K5: 1, K6: 1, V: 2},
    soruBaslik="Örnek Sorular", soruEtiket="Soru", kazanimAd="konu",
    soruGiris="Bu sorular ders kitabındaki soru kalıplarıyla hazırlandı; yazılıda <b>benzerleri</b> çıkabilir. <b>★★★ Banko</b> olanlarla başla. Önce kendin dene. Takılırsan <b>formülü ya da ilk işlemi yaz</b>: o satır da puan getirir.",
    giris="Okulun seçtiği senaryoda <b>7 soru</b> var: yüzey alanı 2, hacim 1, birimler 1, problem 1, veri 2. Önce <b>★★★ Banko</b> soruları sağlamla. Yazılıda <b>hiçbir soruyu boş bırakma</b>: verilenleri, formülü ya da ilk işlemi yaz. Her kartın sonunda “Takılırsan bunu yaz” satırı var.",
    kapsamDisi=["Yapıların önden, üstten, yandan görünümleri (MAT.7.4.1)", "Hacmi eş nesnelerle karşılaştırma (MAT.7.4.3)", "Rasyonel sayılarla işlem problemleri (MAT.7.1.4)", "Başkalarının grafik ve yorumlarını tartışma (MAT.7.6.2)", "1. yazılının konuları"],
    puanNotu="Puanlar tahminidir: okul soruların puanını farklı dağıtabilir. Toplam 100. Provalarda her konudan 1 soru var; alt konu dağılımı tahmindir.",
    kaynakNotu="Sorular MEB'in örnek soruları değildir. Ders kitabındaki (s. 125–189) soru kalıpları örnek alınarak yeni sayılarla yazıldı; bilgiler ve formüller kitaptandır.")

# =====================================================================
# KONULAR (Hatırla kartları + boşluklu tekrar). "ust" = senaryodaki kazanım. "izle" = karttan açılan hazır animasyonlar.
# =====================================================================
Y.kazanim(kod=KA, ust=K2, ad=AD2, kisa="Yüzey Alanı Bulma", soru=1, soruNot="Yüzey alanından 2 soru (2 konudan)", renk="#d9480f",
    konular=["u2k2", "u2k3"], sayfa="s. 128–132", anim=[0, 1], svg=Z.h_acinim(), izle=[{"konu": "u2k2", "ad": "Prizma ve Açınımı"}],
    maddeler=["Dikdörtgenler prizmasının <b>6 yüzü</b> vardır. Karşılıklı yüzler eştir: <b>3 çift eş yüz</b>. (s. 128)",
              "<b>Yüzey alanı</b> = bütün yüzlerin alanlarının toplamı. (s. 129)",
              "Formül: <b>A = 2 · (a · b + a · c + b · c)</b>. Önce 3 farklı yüzü bul, topla, 2 ile çarp. (s. 129)",
              "<b>Kare prizma:</b> 2 · a² + 4 · a · b (2 kare taban + 4 eş yan yüz). (s. 131)",
              "<b>Küp:</b> 6 · a² (6 eş kare). Sonuç <b>cm²</b> gibi kare birimle yazılır. (s. 131)",
              "<b>Takılırsan bunu yaz:</b> A = 2 · (a · b + a · c + b · c). Sonra a, b, c yerine sorudaki sayıları koy."],
    kelimeler=["3 çift eş yüz", "2 · (a·b + a·c + b·c)", "kare prizma: 2 · a² + 4 · a · b", "küp: 6 · a²", "cm²"],
    hatalar=[{"yanlis": "3 yüzün alanını toplayıp bırakmak.", "dogru": "Her yüzden iki tane var: toplamı 2 ile çarp."},
             {"yanlis": "Ayrıtları çarpmak: 6 · 4 · 3 = 72.", "dogru": "Üç ayrıtın çarpımı hacimdir. Yüzey alanı yüzlerin toplamıdır."},
             {"yanlis": "Sonucu cm ya da cm³ yazmak.", "dogru": "Alan kare birimle yazılır: cm²."}],
    tekrar=[{"c": "Dikdörtgenler prizmasının {6|4|8} yüzü, {3|2|6} çift eş yüzü vardır.", "s": "s. 128"},
            {"c": "Yüzey alanı, bütün yüzlerin alanlarının {toplamıdır|çarpımıdır|farkıdır}.", "s": "s. 129"},
            {"c": "A = {2|3|6} · (a · b + a · c + b · c)", "s": "s. 129"},
            {"c": "Kare prizmanın 2 kare tabanı ve {4|6|3} eş yan yüzü vardır.", "s": "s. 131"},
            {"c": "Küpün yüzey alanı {6|4|3} · a² ile bulunur.", "s": "s. 131"},
            {"c": "Yüzey alanının birimi {cm²|cm³|cm} olur.", "s": "s. 130–131"},
            {"c": "Takılırsam boş bırakmam: önce {formülü|okul numaramı|tarihi} yazarım, sonra sayıları yerine koyarım.", "s": "cevap kalıbı"}])

Y.kazanim(kod=KB, ust=K2, ad=AD2, kisa="Yüzey Alanını Yorumlama", soru=1, soruNot="Yüzey alanından 2 soru (2 konudan)", renk="#1f9e8f",
    konular=["u2k3"], sayfa="s. 131–133", anim=[2, 3], svg=Z.h_kesme(), izle=[{"konu": "u2k2", "ad": "Prizma ve Açınımı"}],
    maddeler=["Bir blok <b>kesilince</b> kesilen yerde <b>2 yeni yüz</b> açılır: yüzey alanı <b>artar</b>. (s. 133'teki sorudan)",
              "İki blok <b>yapıştırılınca</b> değen 2 yüz içeride kalır: yüzey alanı <b>azalır</b>. (kesmenin tersi)",
              "Farkı bul: iki alanı ayrı ayrı hesapla, <b>büyükten küçüğü çıkar</b>. (s. 133'teki sorudan)",
              "Üç farklı yüzün alanı verilirse <b>topla, 2 ile çarp</b>: 20, 30, 40 → 2 · 90 = 180 cm². (s. 132'deki sorudan)",
              "Küpte 12 ayrıt eşittir: ayrıtların toplamı 60 cm ise bir ayrıt 60 : 12 = <b>5 cm</b>, alan 6 · 25 = 150 cm². (s. 132'deki sorudan)",
              "<b>Takılırsan bunu yaz:</b> “Eşit değil, çünkü kesilen yerde 2 yeni yüz oluştu.” Sonra bir alanı hesapla."],
    kelimeler=["2 yeni yüz", "kesilince artar", "yapışınca azalır", "farkı bul", "küpte 12 ayrıt eşit", "çünkü"],
    hatalar=[{"yanlis": "Kesilen bloğun yüzey alanı değişmez.", "dogru": "Kesilen yerde 2 yeni yüz açılır; toplam yüzey alanı artar."},
             {"yanlis": "Yüzleri 20, 30, 40 cm² ise yüzey alanı 90 cm²dir.", "dogru": "Her yüzden iki tane var: 2 · 90 = 180 cm²."},
             {"yanlis": "Yalnız “eşit değil” yazmak.", "dogru": "Nedenini de yaz: “çünkü 2 yeni yüz oluştu.”"}],
    tekrar=[{"c": "Bir blok ortadan kesilince {2|1|4} yeni yüz açılır.", "s": "s. 133"},
            {"c": "Kesilen parçaların toplam yüzey alanı, bloğun yüzey alanından {büyüktür|küçüktür}.", "s": "s. 133"},
            {"c": "İki blok yapıştırılınca değen yüzler içeride kalır, yüzey alanı {azalır|artar|aynı kalır}.", "s": "kesmenin tersi"},
            {"c": "Üç farklı yüzün alanı 20, 30 ve 40 cm² ise yüzey alanı {180|90|270} cm²dir.", "s": "s. 132"},
            {"c": "Küpün {12|6|8} ayrıtı vardır ve hepsi eşittir.", "s": "s. 132"},
            {"c": "“Eşit midir?” sorusunda cevabın yanına {çünkü ile nedenini|yalnız evet ya da hayır} yazarım.", "s": "cevap kalıbı"}])

Y.kazanim(kod=KC, ust=K4, ad=AD4, kisa="Hacim Bağıntısı", soru=1, soruNot="Hacim bağıntısından 1 soru", renk="#6741d9",
    konular=["u2k5"], sayfa="s. 139–143", anim=[4, 5], svg=Z.h_katman(), izle=[{"konu": "u2k5", "ad": "Dikdörtgenler Prizmasının Hacmi"}],
    maddeler=["Bir katmandaki küp sayısı × katman sayısı = <b>birim küp sayısı</b>. (s. 139)",
              "<b>Hacim = taban alanı · yükseklik = a · b · c</b>. (s. 140)",
              "Hangi yüzü taban seçersen seç hacim <b>aynı</b> çıkar. (s. 140)",
              "Kare prizma ve küpte de aynı bağıntı kullanılır; küp: a · a · a. Birim <b>br³, cm³</b>. (s. 142)",
              "<b>Bir</b> ayrıt 2 katına çıkarsa hacim 2 katı olur. <b>Üç</b> ayrıt da 2 katına çıkarsa hacim 2 · 2 · 2 = 8 katı olur. (s. 143'teki sorudan)",
              "<b>Takılırsan bunu yaz:</b> Hacim = taban alanı · yükseklik. Sonra taban alanını bul."],
    kelimeler=["katman", "taban alanı · yükseklik", "a · b · c", "br³", "1 ayrıt 2 kat → 2 katı", "3 ayrıt 2 kat → 8 katı"],
    hatalar=[{"yanlis": "Ayrıtları toplamak: 8 + 5 + 3 = 16.", "dogru": "Hacimde ayrıtlar çarpılır: 8 · 5 · 3 = 120."},
             {"yanlis": "Üç ayrıt da 2 katına çıkınca hacim 2 katı olur.", "dogru": "Her ayrıt için bir 2 gelir: 2 · 2 · 2 = 8 katı."},
             {"yanlis": "Hacmi cm² ile yazmak.", "dogru": "Üç ayrıt çarpıldığı için cm³ yazılır."}],
    tekrar=[{"c": "Bir katmanda 10 küp ve 3 katman varsa toplam {30|13|300} birim küp vardır.", "s": "s. 139"},
            {"c": "Hacim = taban alanı {·|+|:} yükseklik", "s": "s. 140"},
            {"c": "Taban olarak başka bir yüz seçilirse hacim {aynı kalır|büyür|küçülür}.", "s": "s. 140"},
            {"c": "Hacim birimi {br³|br²|br} olur, çünkü üç ayrıt çarpılır.", "s": "s. 142"},
            {"c": "Yalnız yükseklik 2 katına çıkarsa hacim {2|8|4} katına çıkar.", "s": "s. 143"},
            {"c": "Üç ayrıtın hepsi 2 katına çıkarsa hacim {8|2|6} katına çıkar.", "s": "s. 143"}])

Y.kazanim(kod=KD, ust=K5, ad=AD5, kisa="Hacim ve Sıvı Birimleri", soru=1, soruNot="Birimlerden 1 soru", renk="#1971c2",
    konular=["u2k6", "u2k7"], sayfa="s. 145–151", anim=[6, 7], svg=Z.h_birim(), izle=[{"konu": "u2k6", "ad": "Hacim Ölçme Birimleri"}, {"konu": "u2k7", "ad": "Sıvı Ölçme Birimleri"}],
    maddeler=["Hacimde her basamak <b>1000</b>: 1 m³ = 1000 dm³, 1 dm³ = 1000 cm³, 1 cm³ = 1000 mm³. (s. 146)",
              "Küçük birime geçerken <b>1000 ile çarp</b>, büyük birime geçerken <b>1000'e böl</b>. (s. 146)",
              "Köprü: <b>1 dm³ = 1 L</b>. Bu yüzden 1000 cm³ = 1 L ve 1 cm³ = 1 mL. (s. 147–148)",
              "Sıvıda her basamak <b>10</b>: 1 L = 10 dL = 100 cL = 1000 mL. (s. 148)",
              "Suya batan cismin hacmi = <b>su seviyesindeki fark</b> (sonra − önce). (s. 148–149)",
              "<b>Takılırsan bunu yaz:</b> 1 m³ = 1000 dm³, 1 dm³ = 1 L. Bu eşitlikler ilk adımdır."],
    kelimeler=["hacimde × 1000", "sıvıda × 10", "1 dm³ = 1 L", "1 cm³ = 1 mL", "1 L = 1000 mL", "sonra − önce"],
    hatalar=[{"yanlis": "3 m³ = 30 dm³", "dogru": "Hacimde basamak 1000: 3 m³ = 3000 dm³."},
             {"yanlis": "1 L = 100 mL", "dogru": "1 L = 1000 mL (100 olan cL)."},
             {"yanlis": "2 dm, 3 dm ve 50 cm'yi olduğu gibi çarpmak.", "dogru": "Önce aynı birime çevir: 50 cm = 5 dm."}],
    tekrar=[{"c": "1 m³ = {1000|100|10} dm³", "s": "s. 146"},
            {"c": "Küçük birime geçerken 1000 ile {çarparım|bölerim}, büyük birime geçerken 1000'e {bölerim|eklerim}.", "s": "s. 146"},
            {"c": "1 dm³ = {1|10|1000} L", "s": "s. 147"},
            {"c": "1 L = {1000|100|10} mL", "s": "s. 148"},
            {"c": "Sıvı birimlerinde her basamak {10|1000} ile, hacim birimlerinde her basamak {1000|10} ile çarpılır.", "s": "s. 146, 148"},
            {"c": "Su 400 mL'den 650 mL'ye çıkarsa cismin hacmi {250|650|1050} mL'dir.", "s": "s. 149"},
            {"c": "Ayrıtların birimleri farklıysa önce hepsini {aynı birime çeviririm|toplarım}.", "s": "s. 146"}])

Y.kazanim(kod=KE, ust=K6, ad=AD6, kisa="Kapla mı, Doldur mu? Problemler", soru=1, soruNot="Problemlerden 1 soru", renk="#e8590c",
    konular=["u2k8"], sayfa="s. 146, 152–156", anim=[8, 9], svg=Z.h_problem(), izle=[],
    maddeler=["Önce sor: <b>Kaplamak mı</b> (kumaş, boya, kâğıt → yüzey alanı), <b>doldurmak mı</b> (su, kum, kutu → hacim)? (s. 152–156)",
              "Kaç kutu, kaç paket? <b>Büyük hacim : küçük hacim</b>. Önce birimleri eşitle. (s. 146, 152)",
              "Kaplama maliyeti = <b>yüzey alanı · 1 birim karenin fiyatı</b>. (s. 153)",
              "Suyun yüksekliği = <b>su hacmi : taban alanı</b>. 1 L = 1000 cm³. (s. 154)",
              "Suya atılan cismin hacmi = <b>taban alanı · yükselme</b>. (s. 154)",
              "<b>Takılırsan bunu yaz:</b> Verilen: … İstenen: … “Kaplama → yüzey alanı” ya da “Doldurma → hacim”. Sonra taban alanını hesapla."],
    kelimeler=["kaplamak → yüzey alanı", "doldurmak → hacim", "büyük : küçük", "alan · fiyat", "su hacmi : taban alanı", "birimleri eşitle"],
    hatalar=[{"yanlis": "Kumaş için ayrıtları çarpmak (hacim bulmak).", "dogru": "Kumaş dışını kaplar: yüzey alanı bulunur."},
             {"yanlis": "2 m · 1 m · 50 cm = 100 dm³ yazmak.", "dogru": "Önce hepsini aynı birime çevir: 20 dm · 10 dm · 5 dm = 1000 dm³."},
             {"yanlis": "12 L'yi 12 cm³ almak.", "dogru": "1 L = 1000 cm³: 12 L = 12 000 cm³."}],
    tekrar=[{"c": "Kutuyu kumaşla kaplamak için {yüzey alanı|hacim} bulunur.", "s": "s. 153"},
            {"c": "Kutunun içini kumla doldurmak için {hacim|yüzey alanı} bulunur.", "s": "s. 154"},
            {"c": "“Kaç koli sığar?” sorusunda büyük hacmi küçük hacme {bölerim|eklerim|çarparım}.", "s": "s. 152"},
            {"c": "Kaplama maliyeti = yüzey alanı {·|:|−} 1 birim karenin fiyatı", "s": "s. 153"},
            {"c": "Suyun yüksekliği = su hacmi {:|·|+} taban alanı", "s": "s. 154"},
            {"c": "12 L = {12 000|120|12} cm³", "s": "s. 146–147"}])

Y.kazanim(kod=KF, ust=V, ad=ADV, kisa="Araştırma Sorusu, Veri Türü, Grafik", soru=1, soruNot="Veriden 2 soru (2 konudan)", renk="#2f9e44",
    konular=["u3k1", "u3k2", "u3k4", "u3k5"], sayfa="s. 163–174", anim=[10, 11], svg=Z.h_veri(), izle=[],
    maddeler=["Araştırmanın 4 adımı: <b>soruyu belirle, veri topla, analiz et, yorumla</b>. (s. 164)",
              "Araştırma sorusu bir <b>grubu</b> sorar: “… öğrencilerinin … süresinin <b>eğilimi nasıldır?</b>” (s. 165)",
              "<b>Evren:</b> veri toplanabilecek en geniş grup. <b>Örneklem:</b> evreni temsil eden daha küçük grup. (s. 165)",
              "<b>Kesikli</b> veri: arada değer yok (kardeş sayısı). <b>Sürekli</b> veri: arada sınırsız değer var (boy, süre, sıcaklık). (s. 163)",
              "<b>Çizgi grafiği</b> zamana bağlı değişimi gösterir. Çizgi yukarı: artış, aşağı: azalış. (s. 172)",
              "<b>Takılırsan bunu yaz:</b> “Okulumuzdaki öğrencilerin … eğilimi nasıldır?”, “Evren: bütün öğrenciler”, “Örneklem: her sınıftan seçilenler”."],
    kelimeler=["eğilimi nasıldır?", "evren: en geniş grup", "örneklem: temsil eden küçük grup", "sayılır → kesikli", "ölçülür → sürekli", "çizgi grafiği: zamanla değişim"],
    hatalar=[{"yanlis": "“Günde kaç saat uyursun?” yazmak (araştırma sorusu olarak).", "dogru": "O anket sorusudur; araştırma sorusu grubu sorar: “Öğrencilerin uyku sürelerinin eğilimi nasıldır?”"},
             {"yanlis": "Örneklem için yalnız bir sınıfı seçmek.", "dogru": "Örneklem evreni temsil etmeli: her sınıftan öğrenci seç."},
             {"yanlis": "“Kesin 20 cm olur.” diye tahmin yazmak.", "dogru": "Tahmin eğilime dayanır ama kesin değildir: “artış sürerse … olabilir.”"}],
    tekrar=[{"c": "Araştırma sorusu bir {grubun|tek kişinin} eğilimini sorar.", "s": "s. 165"},
            {"c": "Verilerin toplanabileceği en geniş gruba {evren|örneklem|anket} denir.", "s": "s. 165"},
            {"c": "Evreni temsil eden daha küçük gruba {örneklem|evren|veri} denir.", "s": "s. 165"},
            {"c": "Kardeş sayısı {kesikli|sürekli}, boy uzunluğu {sürekli|kesikli} veridir.", "s": "s. 163"},
            {"c": "Zamanla değişimi en iyi {çizgi grafiği|nokta grafiği} gösterir.", "s": "s. 172"},
            {"c": "En çok artışı bulmak için iki değerin {farkını|toplamını|çarpımını} bulurum.", "s": "s. 172–174"},
            {"c": "Tahminimi grafikteki {eğilime|renge} dayandırırım; tahmin {kesin değildir|hep doğru çıkar}.", "s": "s. 174"}])

Y.kazanim(kod=KG, ust=V, ad=ADV, kisa="Ortalama, Açıklık, Sapma ile Karar", soru=1, soruNot="Veriden 2 soru (2 konudan)", renk="#c2255c",
    konular=["u3k5", "u3k6", "u3k7"], sayfa="s. 176, 180–185", anim=[12, 13], svg=Z.h_yayilim(), izle=[],
    maddeler=["<b>Aritmetik ortalama</b> = verilerin toplamı : veri sayısı. (s. 180'deki tablodan)",
              "<b>Açıklık</b> = en büyük veri − en küçük veri. (s. 181)",
              "<b>Ortalama mutlak sapma:</b> ortalamayı bul → her verinin ortalamaya uzaklığını bul → topla → veri sayısına böl. (s. 181)",
              "Yayılım (açıklık, sapma) <b>küçükse istikrarlı</b>, <b>büyükse dalgalı</b>. (s. 182)",
              "Ortalamalar aynıysa kararı <b>yayılıma bakarak</b> ver. Tabloda olmayan bilgiyle yorum yapma. (s. 182, 185)",
              "<b>Takılırsan bunu yaz:</b> Açıklık = en büyük − en küçük. Sonra “… daha istikrarlı, çünkü açıklığı daha küçük.”"],
    kelimeler=["toplam : veri sayısı", "en büyük − en küçük", "uzaklıkları topla, böl", "küçük yayılım = istikrarlı", "büyük yayılım = dalgalı", "çünkü"],
    hatalar=[{"yanlis": "Açıklık = en büyük + en küçük", "dogru": "Açıklık bir farktır: en büyük − en küçük."},
             {"yanlis": "Uzaklığı eksi yazmak: 4 − 7 = −3.", "dogru": "Uzaklık eksi olmaz: 4 ile 7 arası 3."},
             {"yanlis": "“Ortalamaları aynı, fark etmez.”", "dogru": "Açıklığa da bak: açıklığı küçük olan daha istikrarlıdır."}],
    tekrar=[{"c": "Ortalama = verilerin toplamı {:|·|−} veri sayısı", "s": "s. 180"},
            {"c": "Açıklık = en büyük veri {−|+|:} en küçük veri", "s": "s. 181"},
            {"c": "Ortalama mutlak sapma için uzaklıklar toplanır, {veri sayısına|2'ye|ortalamaya} bölünür.", "s": "s. 181"},
            {"c": "Bir verinin ortalamaya uzaklığı {eksi olmaz|hep eksidir}.", "s": "s. 181"},
            {"c": "Açıklığı küçük olan oyuncu daha {istikrarlıdır|dalgalıdır}.", "s": "s. 182"},
            {"c": "Tabloda olmayan bilgiyle yorum {yapılmaz|yapılır}.", "s": "s. 185"},
            {"c": "Kararımı {çünkü|belki|ama} ile gerekçelendiririm.", "s": "cevap kalıbı"}])

# =====================================================================
# CEVAP KALIPLARI
# =====================================================================
Y.formul(id="yuzey", ad="Yüzey alanı", kalip="A = 2 · (a · b + a · c + b · c)", ne="“Yüzey alanı”, “kaplamak için” sorularında", ornek="6, 4, 3 → 2 · (24 + 18 + 12) = 108 cm²")
Y.formul(id="hacim", ad="Hacim", kalip="Hacim = taban alanı · yükseklik", ne="“Hacim”, “kaç küp”, “doldurmak için” sorularında", ornek="8, 5, 3 → 40 · 3 = 120 br³")
Y.formul(id="birim", ad="Birim çevirme", kalip="hacimde · 1000 / : 1000 · sıvıda · 10 / : 10 · 1 dm³ = 1 L", ne="“Kaç litre”, “kaç cm³” sorularında", ornek="60 000 cm³ = 60 dm³ = 60 L")
Y.formul(id="problem", ad="Problem iskeleti", kalip="Verilen → Kapla mı, doldur mu? → İşlem → Sonuç (birimiyle)", ne="Günlük hayat problemlerinde", ornek="Kumaş → yüzey alanı → 94 dm² · 2 TL = 188 TL")
Y.formul(id="gerekce", ad="Cevap + çünkü", kalip="… , çünkü (sayıyla neden)", ne="“Eşit midir?”, “gerekçesiyle” sorularında", ornek="Eşit değil, çünkü kesilen yerde 2 yeni yüz oluştu.")
Y.formul(id="arastirma", ad="Araştırma planı", kalip="Soru: … eğilimi nasıldır? · Evren: bütün … · Örneklem: her …tan seçilenler", ne="Araştırma sorusu, evren, örneklem sorularında", ornek="Okulumuzdaki öğrencilerin yol sürelerinin eğilimi nasıldır?")
Y.formul(id="karar", ad="Veriyle karar", kalip="Ortalama → açıklık → … daha istikrarlı, çünkü açıklığı küçük", ne="“Hangisini seçmeli?” sorularında", ornek="Ada, çünkü açıklığı 4; Can'ınki 20.")

# =====================================================================
# ÖRNEK SORULAR (12) — öncelik: 3 banko, 2 puan topla, 1 bir adım yaz. Her sorunun 2 benzeri.
# =====================================================================
N_UCYUZ, N_YUZEY = "Üç farklı yüz: her birinde iki ayrıtı çarp.", "Üç yüzü topla, 2 ile çarp, cm² yaz."
Y.meb(id="s1", no=1, kazanim=KA, oncelik=3, svg=Z.kutu_svg("6 cm", "4 cm", "3 cm", etiket="Ayrıtları 6, 4 ve 3 cm olan kutu"),
    metin=["Dikdörtgenler prizması biçimindeki bir oyuncak kutusunun ayrıt uzunlukları 6 cm, 4 cm ve 3 cm'dir."],
    maddeler=[
        Q(M("a", "Kutunun birbirinden farklı üç yüzünün alanlarını ayrı ayrı bulunuz.", "Alt yüz: 6 · 4 = 24 cm². Ön yüz: 6 · 3 = 18 cm². Yan yüz: 4 · 3 = 12 cm².",
            [A("Alt yüz: 24", "24"), A("Ön yüz: 18", "18"), A("Yan yüz: 12", "12")], "yuzey"),
          ["farklı üç yüzünün alanlarını"], N_UCYUZ, "24, 18 ve 12 cm²",
          ("24 cm²", "6 + 4 = 10, 6 + 3 = 9, 4 + 3 = 7", "Soru kaç yüzün alanını istiyor? Dikdörtgenin alanı nasıl bulunur?", "Her yüz bir dikdörtgendir: iki kenarı çarpılır. Üç farklı yüz: 24, 18, 12 cm². (s. 129)"),
          P("Alt yüz, 6 ile 4'ün çarpımı:", "24 cm²", ["10 cm²", "20 cm²"], k=["24"]), P("Ön yüz, 6 ile 3'ün çarpımı:", "18 cm²", ["9 cm²", "36 cm²"], k=["18"]),
          P("Yan yüz, 4 ile 3'ün çarpımı:", "12 cm²", ["7 cm²", "14 cm²"], k=["12"])),
        Q(M("b", "Kutunun yüzey alanını bulunuz.", "Üç yüzün toplamı: 24 + 18 + 12 = 54. Her yüzden iki tane var: 2 · 54 = 108 cm².",
            [A("Üç yüzü toplama: 54", ARTI(24, 18, 12), ARTI(48, 36, 24), "54"), A("2 ile çarpıp 108 bulma", "108")], "yuzey"),
          ["yüzey alanını"], N_YUZEY, "2 · 54 = 108 cm²",
          ("24 + 18 + 12 = 54 cm²", "6 · 4 · 3 = 72 cm²", "Kutunun kaç yüzü var? Kaçını topladın?", "Karşılıklı yüzler eş olduğu için toplam 2 ile çarpılır. 6 · 4 · 3 hacmi verir. (s. 129)"),
          P("Üç yüzün toplamı:", "24 + 18 + 12 = 54", ["24 + 18 = 42", "24 · 18"], k=[ARTI(24, 18, 12), "54"]), P("Her yüzden iki tane var, yüzey alanı:", "108 cm²", ["56 cm²", "72 cm²"], k=["108"]))],
    ikizler=[
        {"svg": Z.acinim_svg(100, 50, 20, "10 cm", "5 cm", "2 cm", ad=False, etiket="Ayrıtları 10, 5 ve 2 cm olan kutunun açınımı"),
         "metin": ["Bir kalem kutusunun açınımı verilmiştir. Kutunun ayrıtları 10 cm, 5 cm ve 2 cm'dir."],
         "maddeler": [
            Q(M("a", "Açınımdaki birbirinden farklı üç yüzün alanlarını bulunuz.", "10 · 5 = 50 cm², 10 · 2 = 20 cm², 5 · 2 = 10 cm².",
                [A("50", "50"), A("20", "20"), A("10", "10 cm", "= 10", "=10", "10cm", " 10")], "yuzey"),
              ["farklı üç yüzün alanlarını"], N_UCYUZ, "50, 20 ve 10 cm²", None,
              P("Büyük yüz (uzun ayrıt çarpı 5):", "50 cm²", ["15 cm²", "25 cm²"], k=["50"]), P("Uzun kenar çarpı 2:", "20 cm²", ["12 cm²", "8 cm²"], k=["20"]), P("5 ile 2'nin çarpımı:", "10 cm²", ["7 cm²", "3 cm²"], k=["10"])),
            Q(M("b", "Kutunun yüzey alanını bulunuz.", "50 + 20 + 10 = 80. 2 · 80 = 160 cm².", [A("Toplam: 80", ARTI(50, 20, 10), ARTI(100, 40, 20), "80"), A("160", "160")], "yuzey"),
              ["yüzey alanını"], N_YUZEY, "2 · 80 = 160 cm²", None,
              P("Üç yüzün toplamı:", "80", ["70", "60"], k=["80"]), P("İki katı, yüzey alanı:", "160 cm²", ["100 cm²", "82 cm²"], k=["160"]))]},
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

N_FARK = "Eşit mi? + fark + “çünkü”: yeni yüzleri yaz."
Y.meb(id="s2", no=2, kazanim=KB, oncelik=2, svg=Z.kutu_svg("10 cm", "10 cm", "20 cm", g=66, h=132, d=66, kesik=True, etiket="Ortasından kesilecek kare prizma blok"),
    metin=["Bir marangozun taban ayrıtı 10 cm, yüksekliği 20 cm olan kare prizma biçiminde bir ahşap bloğu vardır. Marangoz bloğu tam ortasından keserek iki eş küp elde etmiştir. Bütün yüzeyler boyanacaktır."],
    maddeler=[
        Q(M("a", "Kesilmeden önce bloğun yüzey alanı kaç cm²dir?", "2 taban: 2 · 100 = 200. 4 yan yüz: 4 · 200 = 800. Toplam: 200 + 800 = 1000 cm².",
            [A("4 yan yüz: 800", "800"), A("Toplam: 1000", "1000", "1 000", "1.000")], "yuzey"),
          ["Kesilmeden önce", "yüzey alanı"], "Tek blok: 2 kare taban + 4 yan yüz.", "200 + 800 = 1000 cm²",
          ("4 · 200 = 800 cm²", "10 · 10 · 20 = 2000 cm²", "Tabanları da ekledin mi?", "Kare prizma: 2 taban + 4 yan yüz. 10 · 10 · 20 hacmi verir. (s. 131)"),
          P("2 kare taban, 2 · 100 =", "200", ["100", "400"], k=["200"]), P("4 yan yüz (her biri 10 · 20):", "800", ["400", "600"], k=["800"]), P("Toplam:", "1000 cm²", ["600 cm²", "2000 cm²"], k=["1000", "1 000", "1.000"])),
        Q(M("b", "Elde edilen iki küpün yüzey alanları toplamı kaç cm²dir?", "Bir küp: 6 · 100 = 600 cm². İki küp: 2 · 600 = 1200 cm².", [A("Bir küp: 600", "600"), A("İki küp: 1200", "1200", "1 200", "1.200")], "yuzey"),
          ["iki küpün", "toplamı"], "Küp: 6 · a². İki küp var, iki katını al.", "2 · 600 = 1200 cm²",
          ("6 · 100 = 600 cm²", "2 · 100 = 200 cm²", "Kaç küp var?", "Bir küpün 6 eş yüzü vardır: 6 · 100 = 600; iki küp 1200 cm². (s. 131)"),
          P("Bir küp, 6 · 100 =", "600", ["400", "100"], k=["600"]), P("İki küp:", "1200 cm²", ["800 cm²", "602 cm²"], k=["1200", "1 200", "1.200"])),
        Q(M("c", "Bulduğunuz iki sonuç eşit midir? Değilse fark kaç cm²dir? Farkın sebebini açıklayınız.", "Eşit değildir; 1200 − 1000 = 200 cm² fark vardır. Çünkü kesilen yerde iki yeni yüz oluşur; her birinin alanı 100 cm²dir.",
            [A("Eşit değil", "eşit değil", "değil", "hayır", "arttı", "artar"), A("Fark: 200", "200 cm", "200cm", "= 200", "=200", "fark 200"), A("Sebep: iki yeni yüz", "yeni yüz", "iki yüz", "2 yüz", "yeni yüzey", "iki kare", "2 kare")], "gerekce"),
          ["eşit midir", "fark kaç", "sebebini"], N_FARK, "Eşit değil; 200 cm² fark var, çünkü kesilen yerde 2 yeni yüz oluştu.",
          ("Eşit değil.", "Eşittir, çünkü ahşap aynı ahşap.", "“Sebebini açıklayınız” ne istiyor?", "Kesilen yerde her küpte bir yeni kare yüz açılır: 2 · 100 = 200 cm². (s. 133)"),
          P("İki sonuç", "eşit değil", ["aynı", "birbirine eş"], k=["değil"]), P("Aradaki fark:", "200 cm²", ["100 cm²", "300 cm²"], k=["200"]), P("Çünkü kesilen yerde", "2 yeni yüz oluştu", ["tahta azaldı", "boya bitti"], k=["yeni yüz", "iki yüz", "2 yüz"]))],
    ikizler=[
        {"svg": Z.kutu_svg("5 cm", "5 cm", "10 cm", g=60, h=120, d=60, kesik=True, etiket="Ortasından kesilecek sabun kalıbı"),
         "metin": ["Taban ayrıtı 5 cm, yüksekliği 10 cm olan kare prizma biçimindeki bir sabun kalıbı tam ortasından kesilip iki eş küp elde ediliyor."],
         "maddeler": [
            Q(M("a", "Kalıbın kesilmeden önceki yüzey alanını bulunuz.", "2 taban: 2 · 25 = 50. 4 yan yüz: 4 · 50 = 200. Toplam: 250 cm².", [A("4 yan yüz: 200", "200"), A("Toplam: 250", "250")], "yuzey"),
              ["kesilmeden önceki yüzey alanını"], "Tek blok: 2 kare taban + 4 yan yüz.", "50 + 200 = 250 cm²", None,
              P("2 kare taban, 2 · 25 =", "50", ["25", "10"], k=["50"]), P("4 yan yüz (her biri 5 · 10):", "200", ["150", "100"], k=["200"]), P("Toplam:", "250 cm²", ["150 cm²", "500 cm²"], k=["250"])),
            Q(M("b", "İki küpün yüzey alanları toplamını bulunuz.", "Bir küp: 6 · 25 = 150. İki küp: 300 cm².", [A("Bir küp: 150", "150"), A("İki küp: 300", "300")], "yuzey"),
              ["İki küpün", "toplamını"], "Küp: 6 · a². İki küp var, iki katını al.", "2 · 150 = 300 cm²", None,
              P("Bir küp, 6 · 25 =", "150", ["100", "31"], k=["150"]), P("İki küp:", "300 cm²", ["152 cm²", "200 cm²"], k=["300"])),
            Q(M("c", "Toplam yüzey alanı kaç cm² artmıştır? Neden? Açıklayınız.", "300 − 250 = 50 cm² artmıştır, çünkü kesilen yerde iki yeni yüz oluşur (her biri 25 cm²).", [A("50 cm² arttı", "50 cm", "50cm", "= 50", "=50", "50 art"), A("İki yeni yüz", "yeni yüz", "iki yüz", "2 yüz", "iki kare", "2 kare")], "gerekce"),
              ["kaç cm² artmıştır", "Neden"], "Kaç arttı? + “çünkü”: yeni yüzleri yaz.", "50 cm² arttı, çünkü 2 yeni yüz oluştu.", None,
              P("Aradaki fark:", "50 cm² arttı", ["25 cm² azaldı", "hiç yok"], k=["50"]), P("Çünkü kesilen yerde", "2 yeni yüz oluştu", ["sabun eridi", "sabun azaldı"], k=["yeni yüz", "iki yüz", "2 yüz"]))]},
        {"svg": Z.iki_kup_svg("3 cm", etiket="Ayrıtı 3 cm olan iki eş küp"),
         "metin": ["Ayrıt uzunluğu 3 cm olan iki eş küp, birer yüzleri tam üst üste gelecek biçimde yapıştırılarak 3 cm, 3 cm, 6 cm ayrıtlı bir prizma yapılıyor."],
         "maddeler": [
            Q(M("a", "Yapıştırılmadan önce iki küpün yüzey alanları toplamını bulunuz.", "Bir küp: 6 · 9 = 54. İki küp: 2 · 54 = 108 cm².", [A("Bir küp: 54", "54"), A("İki küp: 108", "108")], "yuzey"),
              ["iki küpün", "toplamını"], "Küp: 6 · a². İki küp var, iki katını al.", "2 · 54 = 108 cm²", None,
              P("Bir küp, 6 · 9 =", "54", ["36", "15"], k=["54"]), P("İki küp:", "108 cm²", ["56 cm²", "72 cm²"], k=["108"])),
            Q(M("b", "Oluşan prizmanın yüzey alanını bulunuz.", "2 taban: 2 · 9 = 18. 4 yan yüz: 4 · 18 = 72. Toplam: 18 + 72 = 90 cm².", [A("4 yan yüz: 72", "72"), A("Toplam: 90", "90")], "yuzey"),
              ["Oluşan prizmanın yüzey alanını"], "Kare prizma: 2 kare taban + 4 yan yüz.", "18 + 72 = 90 cm²", None,
              P("2 kare taban, 2 · 9 =", "18", ["9", "81"], k=["18"]), P("4 yan yüz (her biri 3 · 6):", "72", ["36", "54"], k=["72"]), P("Toplam:", "90 cm²", ["54 cm²", "108 cm²"], k=["90"])),
            Q(M("c", "Yüzey alanı arttı mı, azaldı mı? Sebebini açıklayınız.", "Azaldı; 108 − 90 = 18 cm² fark var. Çünkü yapışan iki yüz içeride kaldı (her biri 9 cm²).", [A("Azaldı", "azal"), A("Yapışan iki yüz içeride kaldı", "iki yüz", "2 yüz", "içeride", "içerde", "yapışan yüz", "görünmüyor")], "gerekce"),
              ["arttı mı, azaldı mı", "Sebebini"], "Arttı / azaldı + “çünkü”: yapışan yüzleri yaz.", "Azaldı, çünkü yapışan 2 yüz içeride kaldı.", None,
              P("Yüzey alanı", "azaldı", ["arttı", "aynı kaldı"], k=["azal"]), P("Çünkü yapışan", "2 yüz içeride kaldı", ["küpler büyüdü", "küpler küçüldü"], k=["iki yüz", "2 yüz", "içeride", "içerde"]))]}])

N_KATMAN, N_HACIM, N_KAT = "Katman = taban ayrıtlarının çarpımı; katman sayısı = yükseklik.", "Taban alanı · yükseklik, br³ yaz.", "Kaç katına çıktı? Yeni hacmi bul, eskisiyle karşılaştır."
Y.meb(id="s3", no=3, kazanim=KC, oncelik=3, svg=Z.kutu_svg("8 br", "5 br", "3 br", g=170, h=64, d=90, etiket="Ayrıtları 8, 5 ve 3 birim olan prizma"),
    metin=["Taban ayrıtları 8 br ve 5 br, yüksekliği 3 br olan dikdörtgenler prizması biçimindeki bir kutu, birim küplerle boşluk kalmadan doldurulacaktır."],
    maddeler=[
        Q(M("a", "Tabandaki bir katmanda kaç birim küp olur? Kutuda kaç katman oluşur?", "Bir katmanda 8 · 5 = 40 birim küp olur. Yükseklik 3 br olduğu için 3 katman oluşur.",
            [A("Bir katman: 40 küp", "40"), A("3 katman", "3 kat", "üç kat")], "hacim"),
          ["bir katmanda kaç birim küp", "kaç katman"], N_KATMAN, "40 küp, 3 katman",
          ("40 küp", "8 + 5 = 13 küp, 3 katman", "Soru iki şey soruyor.", "Tabana 8 sıra, her sırada 5 küp dizilir: 40. Yükseklik katman sayısını verir. (s. 139)"),
          P("Bir katman, 8 ile 5'in çarpımı:", "40 küp", ["13 küp", "85 küp"], k=["40"]), P("Yükseklik 3 br olduğu için", "3 katman", ["5 katman", "8 katman"], k=["3 kat", "üç kat"])),
        Q(M("b", "Kutunun hacmini bulunuz.", "Hacim = taban alanı · yükseklik = 40 · 3 = 120 br³.", [A("İşlem: 40 · 3", CARP(40, 3), CARP(8, 5, 3), "taban alan"), A("Sonuç: 120", "120")], "hacim"),
          ["hacmini"], N_HACIM, "40 · 3 = 120 br³",
          ("120", "8 + 5 + 3 = 16 br³", "İşlem ve birim yazıldı mı? Hacimde ayrıtlar toplanır mı?", "Hacim = taban alanı · yükseklik; üç ayrıt çarpıldığı için birim br³. (s. 140, 142)"),
          P("Hacim =", "40 · 3", ["40 + 3", "8 + 5 + 3"], k=[CARP(40, 3), CARP(8, 5, 3)]), P("Sonuç:", "120 br³", ["43 br³", "16 br³"], k=["120"])),
        Q(M("c", "Kutunun yalnız yüksekliği 2 katına çıkarılırsa hacmi nasıl değişir? Yeni hacmi bularak gerekçesiyle açıklayınız.", "Yeni yükseklik 6 br olur. Yeni hacim 40 · 6 = 240 br³. Taban aynı kalıp katman sayısı 2 katına çıktığı için hacim de 2 katına çıkar.",
            [A("Yeni hacim: 240", "240"), A("Hacim 2 katına çıkar", "hacim de 2 kat", "hacim 2 kat", "2 katı olur", "2 katına", "iki kat")], "gerekce"),
          ["yüksekliği 2 katına çıkarılırsa", "gerekçesiyle"], N_KAT, "240 br³ olur; hacim de 2 katına çıkar, çünkü taban aynı.",
          ("Hacim artar.", "Hacim 8 katına çıkar.", "Ne kadar arttı? Kaç ayrıt değişti?", "Tek ayrıt 2 katına çıkınca hacim de 2 katına çıkar: 240 = 2 · 120. (s. 143)"),
          P("Yükseklik 6 br olunca yeni hacim:", "240 br³", ["122 br³", "126 br³"], k=["240"]), P("Yani hacim", "2 katına çıkar", ["8 katına çıkar", "değişmez"], k=["2 kat", "iki kat"]))],
    ikizler=[
        {"svg": Z.kutu_svg("3 br", "3 br", "3 br", g=90, h=90, d=90, etiket="Ayrıtı 3 birim olan küp"),
         "metin": ["Ayrıt uzunluğu 3 br olan bir küp biçiminde kutu vardır."],
         "maddeler": [
            Q(M("a", "Kutunun hacmini bulunuz.", "Taban alanı 3 · 3 = 9 br², hacim 9 · 3 = 27 br³.", [A("İşlem: 9 · 3", CARP(9, 3), CARP(3, 3, 3), "taban alan"), A("Sonuç: 27", "27")], "hacim"),
              ["hacmini"], N_HACIM, "9 · 3 = 27 br³", None,
              P("Taban 9 br². Hacim =", "9 · 3", ["9 + 3", "3 + 3 + 3"], k=[CARP(9, 3), "3 · 3 · 3"]), P("Sonuç:", "27 br³", ["12 br³", "9 br³"], k=["27"])),
            Q(M("b", "Küpün her ayrıtı 2 katına çıkarılırsa hacmi kaç katına çıkar? Gerekçesiyle açıklayınız.", "Yeni ayrıt 6 br. Yeni hacim 6 · 6 · 6 = 216 br³. 216 : 27 = 8. Her ayrıttan bir 2 geldiği için (2 · 2 · 2) hacim 8 katına çıkar.",
                [A("Yeni hacim: 216", "216", "2 · 2 · 2", "2x2x2", "2.2.2"), A("8 katına çıkar", "8 kat", "sekiz kat")], "gerekce"),
              ["her ayrıtı 2 katına", "kaç katına"], N_KAT, "216 br³ olur, yani 8 katına çıkar.", None,
              P("Yeni ayrıt 6 br, yeni hacim:", "216 br³", ["54 br³", "36 br³"], k=["216"]), P("Yani hacim", "8 katına çıkar", ["2 katına çıkar", "6 katına çıkar"], k=["8 kat"]))]},
        {"svg": Z.kutu_svg("4 cm", "4 cm", "6 cm", g=80, h=110, d=70, etiket="Taban ayrıtı 4 cm, yüksekliği 6 cm olan kare prizma"),
         "metin": ["Taban ayrıtı 4 cm, yüksekliği 6 cm olan kare prizma biçiminde bir mum kalıbı vardır."],
         "maddeler": [
            Q(M("a", "Kalıbın hacmini bulunuz.", "Taban alanı 4 · 4 = 16 cm², hacim 16 · 6 = 96 cm³.", [A("İşlem: 16 · 6", CARP(16, 6), CARP(4, 4, 6), "taban alan"), A("Sonuç: 96", "96")], "hacim"),
              ["hacmini"], "Taban alanı · yükseklik, cm³ yaz.", "16 · 6 = 96 cm³", None,
              P("Taban 16 cm². Hacim =", "16 · 6", ["16 + 6", "4 + 4 + 6"], k=[CARP(16, 6), CARP(4, 4, 6)]), P("Sonuç:", "96 cm³", ["22 cm³", "24 cm³"], k=["96"])),
            Q(M("b", "Taban ayrıtlarından biri 2 katına çıkarılıp yükseklik yarıya indirilirse hacim değişir mi? Gerekçesiyle açıklayınız.", "Yeni ayrıtlar 8, 4 ve 3 cm. Yeni hacim 8 · 4 · 3 = 96 cm³. Hacim değişmez, çünkü biri 2 katı, biri yarısı oldu.",
                [A("Yeni işlem: 8 · 4 · 3", CARP(8, 4, 3), "yeni hacim 96", "32", "yarı"), A("Hacim değişmez", "değişmez", "aynı", "değişmedi")], "gerekce"),
              ["hacim değişir mi", "Gerekçesiyle"], N_KAT, "8 · 4 · 3 = 96 cm³; hacim değişmez.", None,
              P("Yeni hacim =", "8 · 4 · 3", ["8 + 4 + 3", "8 · 4 · 6"], k=[CARP(8, 4, 3)]), P("Yani hacim", "değişmez", ["2 katına çıkar", "yarıya iner"], k=["değişmez", "aynı"]))]}])

N_BIRIM = "Hangi yöne? Küçüğe · 1000, büyüğe : 1000; dm³ = L."
Y.meb(id="s4", no=4, kazanim=KD, oncelik=3, svg=Z.tablo_svg(["Verilen", "İstenen"], [["5 m³", "… dm³"], ["3000 cm³", "… dm³"], ["2 dm³", "… L"], ["4 L", "… mL"]], [140, 140], etiket="Birim çevirme tablosu"),
    metin=["Tabloda bazı hacim ve sıvı ölçüleri verilmiştir."],
    maddeler=[
        Q(M("a", "Tabloda verilen ölçüleri istenen birimlere çeviriniz.", "5 m³ = 5 · 1000 = 5000 dm³. 3000 cm³ = 3000 : 1000 = 3 dm³. 2 dm³ = 2 L. 4 L = 4 · 1000 = 4000 mL.",
            [A("5 m³ = 5000 dm³", "5000", "5 000", "5.000"), A("3000 cm³ = 3 dm³", "3 dm", "3dm"), A("2 dm³ = 2 L", "2 l", "2l", "2 litre"), A("4 L = 4000 mL", "4000", "4 000", "4.000")], "birim"),
          ["istenen birimlere çeviriniz"], N_BIRIM, "5000 dm³ · 3 dm³ · 2 L · 4000 mL",
          ("5000 dm³ · 3 dm³", "50 dm³ · 300 dm³ · 20 L · 400 mL", "Tabloda kaç satır var? Hacimde basamak 10 mu, 1000 mi?", "Hacimde her basamak 1000'dir; 1 dm³ = 1 L; 1 L = 1000 mL. (s. 146–148)"),
          P("5 m³ (küçük birime, 1000 ile çarp) =", "5000 dm³", ["50 dm³", "500 dm³"], k=["5000", "5 000", "5.000"]), P("3000 cm³ (büyük birime, 1000'e böl) =", "3 dm³", ["30 dm³", "300 dm³"], k=["3 dm", "3dm"]),
          P("2 dm³ (köprü: 1 dm³ = 1 L) =", "2 L", ["20 L", "200 L"], k=["2 l", "2l", "2 litre"]), P("4 L (1 L = 1000 mL) =", "4000 mL", ["40 mL", "400 mL"], k=["4000", "4 000", "4.000"]))],
    ikizler=[
        {"metin": ["1. 3 m³ = … dm³", "2. 7000 dm³ = … m³", "3. 6 dm³ = … cm³", "4. 8 L = … dm³"],
         "maddeler": [Q(M("a", "Noktalı yerlere gelecek sayıları birimleriyle yazınız.", "1. 3 m³ = 3000 dm³. 2. 7000 dm³ = 7 m³. 3. 6 dm³ = 6000 cm³. 4. 8 L = 8 dm³.",
            [A("1. 3000 dm³", "3000", "3 000", "3.000"), A("2. 7 m³", "7 m", "7m"), A("3. 6000 cm³", "6000", "6 000", "6.000"), A("4. 8 dm³", "8 dm", "8dm")], "birim"),
            ["Noktalı yerlere"], N_BIRIM, "3000 dm³ · 7 m³ · 6000 cm³ · 8 dm³", None,
            P("1. m³'ten dm³'e (çarp):", "3000 dm³", ["30 dm³", "300 dm³"], k=["3000", "3 000", "3.000"]), P("2. dm³'ten m³'e (böl):", "7 m³", ["70 m³", "700 m³"], k=["7 m", "7m"]),
            P("3. dm³'ten cm³'e (çarp):", "6000 cm³", ["60 cm³", "600 cm³"], k=["6000", "6 000", "6.000"]), P("4. Litreden dm³'e (köprü):", "8 dm³", ["80 dm³", "800 dm³"], k=["8 dm", "8dm"]))]},
        {"metin": ["1. 2 dm³ = … cm³", "2. 4000 mm³ = … cm³", "3. 9 dm³ = … L", "4. 1 L = … cL"],
         "maddeler": [Q(M("a", "Ölçüleri istenen birimlere çeviriniz.", "1. 2 dm³ = 2000 cm³. 2. 4000 mm³ = 4 cm³. 3. 9 dm³ = 9 L. 4. 1 L = 100 cL.",
            [A("1. 2000 cm³", "2000", "2 000", "2.000"), A("2. 4 cm³", "4 cm", "4cm"), A("3. 9 L", "9 l", "9l", "9 litre"), A("4. 100 cL", "100 c", "100c", "100 santi")], "birim"),
            ["istenen birimlere çeviriniz"], N_BIRIM, "2000 cm³ · 4 cm³ · 9 L · 100 cL", None,
            P("1. dm³'ten cm³'e (çarp):", "2000 cm³", ["20 cm³", "200 cm³"], k=["2000", "2 000", "2.000"]), P("2. mm³'ten cm³'e (böl):", "4 cm³", ["40 cm³", "400 cm³"], k=["4 cm", "4cm"]),
            P("3. dm³'ten litreye (köprü):", "9 L", ["90 L", "900 L"], k=["9 l", "9l", "9 litre"]), P("4. Litreden cL'ye:", "100 cL", ["10 cL", "1000 cL"], k=["100 c", "100c"]))]}])

Y.meb(id="s5", no=5, kazanim=KD, oncelik=2, svg=Z.kutu_svg("40 cm", "30 cm", "50 cm", g=110, h=120, d=80, ust=False, su=118, etiket="Ayrıtları 40, 30 ve 50 cm olan akvaryum"),
    metin=["Taban ayrıtları 40 cm ve 30 cm, yüksekliği 50 cm olan dikdörtgenler prizması biçimindeki bir akvaryum tamamen suyla doldurulacaktır."],
    maddeler=[
        Q(M("a", "Akvaryumun hacmini cm³ cinsinden bulunuz.", "Taban alanı 40 · 30 = 1200 cm². Hacim 1200 · 50 = 60 000 cm³.", [A("Taban alanı: 1200", "1200", "1 200", "1.200", CARP(40, 30)), A("Hacim: 60 000", "60 000", "60000", "60.000")], "hacim"),
          ["hacmini cm³ cinsinden"], "Taban alanı · yükseklik; sonuç cm³.", "1200 · 50 = 60 000 cm³",
          ("40 · 30 = 1200 cm²", "40 + 30 + 50 = 120 cm³", "Yüksekliği de çarptın mı?", "Hacim = taban alanı · yükseklik = 1200 · 50. (s. 140)"),
          P("Taban alanı:", "1200 cm²", ["70 cm²", "120 cm²"], k=["1200", "1 200", "1.200"]), P("Yükseklikle (50) çarpınca hacim:", "60 000 cm³", ["6000 cm³", "1250 cm³"], k=["60 000", "60000", "60.000"])),
        Q(M("b", "Akvaryum kaç litre su alır?", "60 000 cm³ = 60 000 : 1000 = 60 dm³. 1 dm³ = 1 L olduğu için 60 L su alır.", [A("1000'e bölme (1 L = 1000 cm³ ya da 1 dm³ = 1 L)", "1000", "1 dm³ = 1 l", "1 dm3 = 1 l", "60 dm"), A("60 L", "60 l", "60l", "60 litre")], "birim"),
          ["kaç litre"], "cm³ → 1000'e böl → litre.", "60 000 : 1000 = 60 L",
          ("60 000 L", "600 L", "Bir litre kaç cm³?", "1 L = 1 dm³ = 1000 cm³; bu yüzden 1000'e bölünür. (s. 146–147)"),
          P("Litreye çevirmek için böleceğim sayı:", "1000", ["10", "100"], k=["1000"]), P("Bu yüzden akvaryumun aldığı su:", "60 L", ["6 L", "600 L"], k=["60 l", "60l", "60 litre"]))],
    ikizler=[
        {"svg": Z.kutu_svg("3 dm", "2 dm", "50 cm", g=110, h=130, d=70, ust=False, su=128, etiket="Ayrıtları 3 dm, 2 dm ve 50 cm olan bidon"),
         "metin": ["Bir su bidonu dikdörtgenler prizması biçimindedir. Taban ayrıtları 3 dm ve 2 dm, yüksekliği 50 cm'dir."],
         "maddeler": [
            Q(M("a", "Bidonun hacmini dm³ cinsinden bulunuz.", "50 cm = 5 dm. Hacim 3 · 2 · 5 = 30 dm³.", [A("50 cm = 5 dm", "5 dm", "5dm", CARP(3, 2, 5), CARP(6, 5)), A("Hacim: 30", "30 dm", "30dm", "30 l", "= 30", "=30")], "birim"),
              ["hacmini dm³ cinsinden"], "Önce birimleri eşitle, sonra üç ayrıtı çarp.", "50 cm = 5 dm; 3 · 2 · 5 = 30 dm³", None,
              P("Önce yüksekliği dm yap:", "5 dm", ["500 dm", "50 dm"], k=["5 dm", "5dm"]), P("Üç ayrıtın çarpımı, hacim:", "30 dm³", ["10 dm³", "300 dm³"], k=["30 dm", "30dm"])),
            Q(M("b", "Bidon kaç litre su alır?", "1 dm³ = 1 L olduğu için 30 dm³ = 30 L.", [A("1 dm³ = 1 L", "1 l", "1l", "1 litre", "aynı", "30 dm"), A("30 L", "30 l", "30l", "30 litre")], "birim"),
              ["kaç litre"], "dm³ ile litre aynı sayı: 1 dm³ = 1 L.", "30 dm³ = 30 L", None,
              P("1 dm³ kaç litre?", "1 L", ["10 mL", "1000 cL"], k=["1 l", "1l", "1 litre"]), P("Bu yüzden bidonun aldığı su:", "30 L", ["3 L", "300 L"], k=["30 l", "30l", "30 litre"]))]},
        {"svg": Z.dereceli_svg(400, 650, etiket="Dereceli kapta su 400 mL'den 650 mL'ye çıkıyor"),
         "metin": ["Dereceli bir kapta 400 mL su vardır. Kabın içine bir taş atılmış, taş tamamen suya batmış ve su seviyesi 650 mL'ye çıkmıştır."],
         "maddeler": [
            Q(M("a", "Su seviyesindeki farkı bulunuz.", "650 − 400 = 250 mL.", [A("İşlem: 650 − 400", EKSI(650, 400)), A("Fark: 250", "250")], "birim"),
              ["Su seviyesindeki farkı"], "Sonra − önce.", "650 − 400 = 250 mL", None,
              P("Sonra − önce:", "650 − 400", ["650 + 400", "400 − 65"], k=[EKSI(650, 400)]), P("Fark:", "250 mL", ["1050 mL", "350 mL"], k=["250"])),
            Q(M("b", "Taşın hacmi kaç cm³tür? Nedenini açıklayınız.", "Taş kendi hacmi kadar suyu yükseltir. 1 mL = 1 cm³ olduğu için taşın hacmi 250 cm³tür.", [A("250 cm³", "250 cm", "250cm"), A("1 mL = 1 cm³ ya da taş suyu hacmi kadar yükseltir", "1 ml", "1ml", "yer kapla", "hacmi kadar", "yüksel", "fark")], "gerekce"),
              ["hacmi kaç cm³tür", "Nedenini"], "Hacim = fark; 1 mL = 1 cm³.", "250 cm³, çünkü 1 mL = 1 cm³.", None,
              P("Taşın hacmi:", "250 cm³", ["650 cm³", "25 cm³"], k=["250"]), P("Çünkü", "1 mL = 1 cm³", ["taş ağırdır", "su soğuktur"], k=["1 ml", "1ml", "yer kapla", "hacmi kadar"]))]}])

N_KUMAS, N_MALIYET, N_SIGAR = "Kaplamak → yüzey alanı.", "Alan · 1 birim karenin fiyatı = TL.", "Doldurmak → hacim: üç ayrıtı çarp."
Y.meb(id="s6", no=6, kazanim=KE, oncelik=2, svg=Z.kutu_svg("5 dm", "4 dm", "3 dm", g=140, h=84, d=100, etiket="Ayrıtları 5, 4 ve 3 dm olan sandık"),
    metin=["Ayrıtları 5 dm, 4 dm ve 3 dm olan dikdörtgenler prizması biçimindeki bir oyuncak sandığının dışının tamamı kumaşla kaplanacaktır. Kumaşın 1 dm²si 2 TL'dir."],
    maddeler=[
        Q(M("a", "Sandığı kaplamak için en az kaç dm² kumaş gerekir?", "Kaplamak yüzey alanı demektir. 2 · (5 · 4 + 5 · 3 + 4 · 3) = 2 · (20 + 15 + 12) = 2 · 47 = 94 dm².",
            [A("Kaplama → yüzey alanı, 20 + 15 + 12 = 47", "47", ARTI(20, 15, 12), ARTI(40, 30, 24), "yüzey alan"), A("94 dm²", "94")], "problem"),
          ["kaplamak için", "kaç dm² kumaş"], N_KUMAS, "Yüzey alanı: 2 · 47 = 94 dm²",
          ("20 + 15 + 12 = 47 dm²", "5 · 4 · 3 = 60 dm²", "Kumaş kaç yüzü kaplayacak?", "Kaplama yüzey alanıdır; her yüzden iki tane var. 5 · 4 · 3 hacmi verir. (s. 129, 153)"),
          P("Üç farklı yüzün (20, 15 ve 12) toplamı:", "47", ["60", "35"], k=["47"]), P("Her yüzden iki tane, kumaş:", "94 dm²", ["49 dm²", "60 dm²"], k=["94"])),
        Q(M("b", "Kumaş için kaç TL ödenir?", "94 · 2 = 188 TL.", [A("İşlem: 94 · 2", CARP(94, 2)), A("188 TL", "188")], "problem"),
          ["kaç TL"], N_MALIYET, "94 · 2 = 188 TL",
          ("188", "94 + 2 = 96 TL", "İşlemi ve birimi yazdın mı?", "Her 1 dm² 2 TL olduğu için alan fiyatla çarpılır. (s. 153)"),
          P("Alan · fiyat:", "94 · 2", ["94 + 2", "94 : 2"], k=[CARP(94, 2)]), P("Ödenecek para:", "188 TL", ["96 TL", "47 TL"], k=["188"])),
        Q(M("c", "Sandığın hacmi kaç dm³tür?", "Hacim 5 · 4 · 3 = 60 dm³.", [A("İşlem: 5 · 4 · 3", CARP(5, 4, 3), CARP(20, 3)), A("60 dm³", "60")], "hacim"),
          ["hacmi kaç dm³tür"], N_SIGAR, "5 · 4 · 3 = 60 dm³",
          ("60 TL", "94 dm³", "Hacim mi soruluyor, yüzey alanı mı?", "Hacimde üç ayrıt çarpılır, birim dm³ olur. (s. 140)"),
          P("Hacim için üç ayrıtı", "çarparım: 5 · 4 · 3", ["toplarım: 5 + 4 + 3", "çıkarırım"], k=[CARP(5, 4, 3)]), P("Sonuç:", "60 dm³", ["12 dm³", "94 dm³"], k=["60"]))],
    ikizler=[
        {"svg": Z.kutu_svg("20 cm", "10 cm", "5 cm", g=170, h=46, d=80, etiket="Ayrıtları 20, 10 ve 5 cm olan hediye kutusu"),
         "metin": ["Ayrıtları 20 cm, 10 cm ve 5 cm olan bir hediye kutusu paket kâğıdıyla tamamen kaplanacaktır. 100 cm² kâğıt 3 TL'dir."],
         "maddeler": [
            Q(M("a", "En az kaç cm² kâğıt gerekir?", "2 · (20 · 10 + 20 · 5 + 10 · 5) = 2 · (200 + 100 + 50) = 2 · 350 = 700 cm².", [A("Üç yüzün toplamı: 350", "350", ARTI(200, 100, 50), ARTI(400, 200, 100), "yüzey alan"), A("700 cm²", "700")], "problem"),
              ["kaç cm² kâğıt"], N_KUMAS, "Yüzey alanı: 2 · 350 = 700 cm²", None,
              P("Üç farklı yüzün (200, 100 ve 50) toplamı:", "350", ["300", "250"], k=["350"]), P("Her yüzden iki tane, kâğıt:", "700 cm²", ["352 cm²", "1000 cm²"], k=["700"])),
            Q(M("b", "Kâğıt için kaç TL ödenir?", "700 cm² içinde 7 tane 100 cm² vardır. 7 · 3 = 21 TL.", [A("İşlem: 7 · 3", CARP(7, 3), BOL(700, 100)), A("21 TL", "21")], "problem"),
              ["kaç TL"], "Kaç tane 100 cm² var? Fiyatla çarp.", "7 · 3 = 21 TL", None,
              P("700 cm²'de yedi tane 100 cm² var:", "7 · 3", ["7 + 3", "700 + 3"], k=[CARP(7, 3)]), P("Ödenecek para:", "21 TL", ["10 TL", "73 TL"], k=["21"])),
            Q(M("c", "Kutunun hacmini bulunuz.", "20 · 10 · 5 = 1000 cm³.", [A("İşlem: 20 · 10 · 5", CARP(20, 10, 5), CARP(200, 5)), A("1000 cm³", "1000", "1 000", "1.000")], "hacim"),
              ["hacmini"], N_SIGAR, "20 · 10 · 5 = 1000 cm³", None,
              P("Hacim =", "20 · 10 · 5", ["20 + 10 + 5", "2 · 350"], k=[CARP(20, 10, 5)]), P("Sonuç:", "1000 cm³", ["35 cm³", "700 cm³"], k=["1000"]))]},
        {"svg": Z.kutu_svg("10 cm", "10 cm", "10 cm", g=94, h=94, d=94, etiket="Ayrıtı 10 cm olan küp"),
         "metin": ["Ayrıtı 10 cm olan küp biçimindeki bir kumbaranın dışı boyanacaktır. 100 cm²yi boyamak 4 TL tutmaktadır."],
         "maddeler": [
            Q(M("a", "Boyanacak yüzey kaç cm²dir?", "Küpün 6 eş yüzü var: 6 · 100 = 600 cm².", [A("İşlem: 6 · 100", CARP(6, 100), "6 yüz", "yüzey alan"), A("600 cm²", "600")], "problem"),
              ["Boyanacak yüzey"], N_KUMAS, "6 · 100 = 600 cm²", None,
              P("Küpün bütün yüzleri, her biri 100 cm²:", "6 · 100", ["4 · 100", "3 · 100"], k=[CARP(6, 100)]), P("Boyanacak yüzey:", "600 cm²", ["400 cm²", "1000 cm²"], k=["600"])),
            Q(M("b", "Boya için kaç TL ödenir?", "600 cm² içinde 6 tane 100 cm² var. 6 · 4 = 24 TL.", [A("İşlem: 6 · 4", CARP(6, 4)), A("24 TL", "24")], "problem"),
              ["kaç TL"], "Kaç tane 100 cm² var? Fiyatla çarp.", "6 · 4 = 24 TL", None,
              P("Altı tane 100 cm² var, işlem:", "6 · 4", ["6 + 4", "600 + 4"], k=[CARP(6, 4)]), P("Ödenecek para:", "24 TL", ["10 TL", "64 TL"], k=["24"])),
            Q(M("c", "Kumbaranın hacmini bulunuz.", "10 · 10 · 10 = 1000 cm³.", [A("İşlem: 10 · 10 · 10", CARP(10, 10, 10), CARP(100, 10)), A("1000 cm³", "1000", "1 000", "1.000")], "hacim"),
              ["hacmini"], N_SIGAR, "10 · 10 · 10 = 1000 cm³", None,
              P("Hacim =", "10 · 10 · 10", ["10 + 10 + 10", "6 · 100"], k=["10 · 10 · 10", CARP(100, 10)]), P("Sonuç:", "1000 cm³", ["30 cm³", "600 cm³"], k=["1000"]))]}])

N_ESIT, N_KACTANE = "Önce birimleri eşitle, sonra hacmi bul.", "Büyük hacim : küçük hacim."
Y.meb(id="s7", no=7, kazanim=KE, oncelik=2, svg=Z.kutu_svg("2 m", "1 m", "50 cm", g=170, h=50, d=90, etiket="Boyu 2 m, eni 1 m, derinliği 50 cm olan sebze yatağı"),
    metin=["Uzunluğu 2 m, genişliği 1 m, derinliği 50 cm olan dikdörtgenler prizması biçimindeki bir sebze yatağı toprakla tamamen doldurulacaktır. Bir torbada 50 dm³ toprak vardır."],
    maddeler=[
        Q(M("a", "Sebze yatağının hacmi kaç dm³tür?", "2 m = 20 dm, 1 m = 10 dm, 50 cm = 5 dm. Hacim 20 · 10 · 5 = 1000 dm³.", [A("Birimleri eşitleme: 20, 10, 5 dm", "20 dm", "20dm", CARP(20, 10, 5), CARP(200, 5), "1 m³", "1 m3"), A("1000 dm³", "1000", "1 000", "1.000")], "problem"),
          ["hacmi kaç dm³tür"], N_ESIT, "20 · 10 · 5 = 1000 dm³",
          ("1000", "2 · 1 · 50 = 100 dm³", "Üç ayrıtın birimi aynı mı?", "Önce hepsi dm yapılır: 20, 10, 5 dm. Sonra çarpılır. (s. 146)"),
          P("Ayrıtları dm yazıp çarp:", "20 · 10 · 5", ["2 · 1 · 50", "20 + 10 + 5"], k=[CARP(20, 10, 5)]),
          P("Hacim:", "1000 dm³", ["100 dm³", "35 dm³"], k=["1000", "1 000", "1.000"])),
        Q(M("b", "Yatağı doldurmak için kaç torba toprak gerekir?", "1000 : 50 = 20 torba.", [A("İşlem: 1000 : 50", BOL(1000, 50)), A("20 torba", "20")], "problem"),
          ["kaç torba"], N_KACTANE, "1000 : 50 = 20 torba",
          ("20", "1000 · 50 = 50 000 torba", "İşlemi yazdın mı? Bölme mi, çarpma mı?", "Büyük hacim, bir torbanın hacmine bölünür. (s. 146)"),
          P("Büyük hacim : küçük hacim =", "1000 : 50", ["1000 + 50", "1000 · 50"], k=[BOL(1000, 50)]), P("Gereken torba:", "20 torba", ["5 torba", "50 torba"], k=["20"]))],
    ikizler=[
        {"metin": ["Kasasının ayrıtları 4 m, 2 m ve 2 m olan bir kamyon, her birinin hacmi 500 dm³ olan eş kolilerle boşluk kalmadan doldurulacaktır."],
         "maddeler": [
            Q(M("a", "Kasanın hacmi kaç m³ ve kaç dm³tür?", "4 · 2 · 2 = 16 m³. 16 · 1000 = 16 000 dm³.", [A("16 m³", "16 m", "16m", CARP(4, 2, 2)), A("16 000 dm³", "16 000", "16000", "16.000")], "problem"),
              ["kaç m³ ve kaç dm³tür"], "Hacmi m³ bul, sonra 1000 ile çarp.", "16 m³ = 16 000 dm³", None,
              P("Üç ayrıtın çarpımı:", "16 m³", ["8 m³", "10 m³"], k=["16"]), P("dm³ olarak:", "16 000 dm³", ["160 dm³", "1600 dm³"], k=["16 000", "16000", "16.000"])),
            Q(M("b", "Kasaya kaç koli sığar?", "16 000 : 500 = 32 koli.", [A("İşlem: 16 000 : 500", BOL("16 000", 500), BOL(16000, 500), BOL(160, 5), CARP(16, 2)), A("32 koli", "32")], "problem"),
              ["kaç koli"], N_KACTANE, "16 000 : 500 = 32 koli", None,
              P("Büyük hacim : küçük hacim =", "16 000 : 500", ["16 000 · 500", "500 : 16"], k=[BOL("16 000", 500), BOL(16000, 500)]), P("Sığan koli:", "32 koli", ["30 koli", "8 koli"], k=["32"]))]},
        {"metin": ["Ayrıtları 5 m, 4 m ve 2 m olan boş bir havuz, her seferinde 8000 L su getiren bir tankerle doldurulacaktır."],
         "maddeler": [
            Q(M("a", "Havuz kaç litre su alır?", "5 · 4 · 2 = 40 m³. 1 m³ = 1000 L olduğu için 40 000 L.", [A("40 m³", "40 m", "40m", CARP(5, 4, 2)), A("40 000 L", "40 000", "40000", "40.000")], "problem"),
              ["kaç litre"], "Hacmi m³ bul, sonra 1000 ile çarp.", "40 m³ = 40 000 L", None,
              P("Üç ayrıtın çarpımı:", "40 m³", ["11 m³", "22 m³"], k=["40"]), P("Litre olarak (1 m³ = 1000 L):", "40 000 L", ["400 L", "4000 L"], k=["40 000", "40000", "40.000"])),
            Q(M("b", "Tanker en az kaç kez su getirmelidir?", "40 000 : 8000 = 5 kez.", [A("İşlem: 40 000 : 8000", BOL("40 000", 8000), BOL(40000, 8000), BOL("40 000", "8 000"), BOL(40, 8)), A("5 kez", "5 kez", "5 kere", "5 defa", "= 5", "=5", "5 sefer")], "problem"),
              ["kaç kez"], N_KACTANE, "40 000 : 8000 = 5 kez", None,
              P("Büyük hacim : küçük hacim =", "40 000 : 8000", ["40 000 + 8000", "40 000 · 8000"], k=[BOL("40 000", 8000), BOL(40000, 8000)]), P("Tankerin gelişi:", "5 kez", ["8 kez", "32 kez"], k=["5"]))]}])

N_LCM, N_YUKSEK, N_CISIM = "Litreyi cm³ yap: · 1000.", "Su hacmi : taban alanı.", "Taban alanı · yükselme = cismin hacmi."
Y.meb(id="s8", no=8, kazanim=KE, oncelik=1, svg=Z.kutu_svg("50 cm", "20 cm", "30 cm", g=170, h=96, d=70, ust=False, su=38, su_yazi="12 L su", etiket="İçinde 12 litre su olan akvaryum"),
    metin=["Taban ayrıtları 50 cm ve 20 cm, yüksekliği 30 cm olan boş bir akvaryuma 12 L su konulmuştur. Sonra akvaryuma bir taş atılmış ve su 2 cm yükselmiştir. Taş tamamen suya batmıştır."],
    maddeler=[
        Q(M("a", "Akvaryumdaki suyun hacmi kaç cm³tür?", "1 L = 1000 cm³. 12 · 1000 = 12 000 cm³.", [A("1 L = 1000 cm³", "1000", "1 000", "12 000", "12000", "12.000"), A("12 000 cm³", "12 000", "12000", "12.000")], "birim"),
          ["suyun hacmi kaç cm³tür"], N_LCM, "12 · 1000 = 12 000 cm³",
          ("1 L = 1000 cm³", "12 cm³", "Çarpmayı yaptın mı?", "1 L = 1 dm³ = 1000 cm³. 12 L = 12 000 cm³. (s. 146–147)"),
          P("On iki litre su:", "12 000 cm³", ["120 cm³", "1200 cm³"], k=["12 000", "12000", "12.000"])),
        Q(M("b", "Taş atılmadan önce suyun yüksekliği kaç cm'dir?", "Taban alanı 50 · 20 = 1000 cm². Yükseklik 12 000 : 1000 = 12 cm.", [A("Taban alanı: 1000 cm²", CARP(50, 20), "1000", "1 000"), A("12 cm", "12 cm", "12cm", "1000 = 12", "1000=12", "1 000 = 12")], "problem"),
          ["suyun yüksekliği"], N_YUKSEK, "Taban 1000 cm²; 12 000 : 1000 = 12 cm",
          ("Taban 50 · 20 = 1000 cm²", "30 cm", "Yüksekliği bulmak için suyun hacmini neye bölersin?", "Suyun yüksekliği = su hacmi : taban alanı. Taban alanını yazmak ilk adımdır, puan getirir. (s. 154)"),
          P("Önce taban alanı:", "1000 cm²", ["70 cm²", "600 cm²"], k=["1000", "1 000"]), P("Su hacmi : taban alanı, yükseklik:", "12 cm", ["30 cm", "2 cm"], k=["12"])),
        Q(M("c", "Taşın hacmi kaç cm³tür?", "Taş, tabanı 1000 cm² olan suyu 2 cm yükseltti: 1000 · 2 = 2000 cm³.", [A("Taban alanı · yükselme", CARP(1000, 2), "yükselme"), A("2000 cm³", "2000", "2 000", "2.000")], "problem"),
          ["Taşın hacmi"], N_CISIM, "1000 · 2 = 2000 cm³",
          ("2 cm", "12 000 cm³", "Yükselen su da bir prizmadır: tabanı kaç cm², yüksekliği kaç cm?", "Eklenen cismin hacmi = taban alanı · yükselme. (s. 154)"),
          P("Taban alanı · yükselen kısım:", "1000 · 2", ["1000 : 2", "1000 + 2"], k=[CARP(1000, 2)]), P("Taşın hacmi:", "2000 cm³", ["500 cm³", "1002 cm³"], k=["2000", "2 000", "2.000"]))],
    ikizler=[
        {"svg": Z.kutu_svg("30 cm", "20 cm", "25 cm", g=130, h=108, d=80, ust=False, su=43, su_yazi="6 L su", etiket="İçinde 6 litre su olan kap"),
         "metin": ["Taban ayrıtları 30 cm ve 20 cm, yüksekliği 25 cm olan boş bir kaba 6 L su konulmuştur. Sonra kaba atılan bir oyuncak tamamen batmış ve su 3 cm yükselmiştir."],
         "maddeler": [
            Q(M("a", "Kaptaki suyun hacmi kaç cm³tür?", "6 · 1000 = 6000 cm³.", [A("1 L = 1000 cm³", "1000", "6000", "6 000", "6.000"), A("6000 cm³", "6000", "6 000", "6.000")], "birim"),
              ["suyun hacmi kaç cm³tür"], N_LCM, "6 · 1000 = 6000 cm³", None, P("Altı litre su:", "6000 cm³", ["60 cm³", "600 cm³"], k=["6000", "6 000", "6.000"])),
            Q(M("b", "Oyuncak atılmadan önce suyun yüksekliği kaç cm'dir?", "Taban alanı 30 · 20 = 600 cm². Yükseklik 6000 : 600 = 10 cm.", [A("Taban alanı: 600 cm²", CARP(30, 20), "600 cm", ": 600"), A("10 cm", "10 cm", "10cm", "= 10", "=10")], "problem"),
              ["suyun yüksekliği"], N_YUKSEK, "Taban 600 cm²; 6000 : 600 = 10 cm", None,
              P("Önce taban alanı:", "600 cm²", ["50 cm²", "750 cm²"], k=["600"]), P("Su hacmi : taban alanı, yükseklik:", "10 cm", ["25 cm", "3 cm"], k=["10"])),
            Q(M("c", "Oyuncağın hacmi kaç cm³tür?", "600 · 3 = 1800 cm³.", [A("Taban alanı · yükselme", CARP(600, 3), "yükselme"), A("1800 cm³", "1800", "1 800", "1.800")], "problem"),
              ["Oyuncağın hacmi"], N_CISIM, "600 · 3 = 1800 cm³", None,
              P("Taban alanı · yükselen kısım:", "600 · 3", ["600 : 3", "600 + 3"], k=[CARP(600, 3)]), P("Oyuncağın hacmi:", "1800 cm³", ["200 cm³", "603 cm³"], k=["1800", "1 800", "1.800"]))]},
        {"svg": Z.kutu_svg("40 cm", "20 cm", "30 cm", g=150, h=110, d=70, ust=False, su=37, su_yazi="8 L su", etiket="İçinde 8 litre su olan akvaryum"),
         "metin": ["Taban ayrıtları 40 cm ve 20 cm, yüksekliği 30 cm olan boş bir akvaryuma 8 L su konulmuştur. Dibe kum eklenince su 2 cm yükselmiştir."],
         "maddeler": [
            Q(M("a", "Suyun hacmi kaç cm³tür?", "8 · 1000 = 8000 cm³.", [A("1 L = 1000 cm³", "1000", "8000", "8 000", "8.000"), A("8000 cm³", "8000", "8 000", "8.000")], "birim"),
              ["Suyun hacmi kaç cm³tür"], N_LCM, "8 · 1000 = 8000 cm³", None, P("Sekiz litre su:", "8000 cm³", ["80 cm³", "800 cm³"], k=["8000", "8 000", "8.000"])),
            Q(M("b", "Kum eklenmeden önce suyun yüksekliği kaç cm'dir?", "Taban alanı 40 · 20 = 800 cm². Yükseklik 8000 : 800 = 10 cm.", [A("Taban alanı: 800 cm²", CARP(40, 20), "800 cm", ": 800"), A("10 cm", "10 cm", "10cm", "= 10", "=10")], "problem"),
              ["suyun yüksekliği"], N_YUKSEK, "Taban 800 cm²; 8000 : 800 = 10 cm", None,
              P("Önce taban alanı:", "800 cm²", ["60 cm²", "1200 cm²"], k=["800"]), P("Su hacmi : taban alanı, yükseklik:", "10 cm", ["30 cm", "2 cm"], k=["10"])),
            Q(M("c", "Eklenen kumun hacmi kaç cm³tür?", "800 · 2 = 1600 cm³.", [A("Taban alanı · yükselme", CARP(800, 2), "yükselme"), A("1600 cm³", "1600", "1 600", "1.600")], "problem"),
              ["kumun hacmi"], N_CISIM, "800 · 2 = 1600 cm³", None,
              P("Taban alanı · yükselen kısım:", "800 · 2", ["800 : 2", "800 + 2"], k=[CARP(800, 2)]), P("Kumun hacmi:", "1600 cm³", ["400 cm³", "802 cm³"], k=["1600", "1 600", "1.600"]))]}])

N_SORU, N_EVREN, N_TUR = "Grup + ölçülecek şey + “eğilimi nasıldır?”", "Evren: herkes. Örneklem: evrenden seçilen küçük grup.", "Sayılır mı, ölçülür mü? + çünkü."
Y.meb(id="s9", no=9, kazanim=KF, oncelik=3,
    metin=["Ece, okulundaki öğrencilerin sabahları evden okula kaç dakikada geldiğini merak etmiş ve bu konuda bir araştırma yapmaya karar vermiştir. Okulda 600 öğrenci vardır."],
    maddeler=[
        Q(M("a", "Bu araştırmaya uygun bir araştırma sorusu yazınız.", "“Okulumuzdaki öğrencilerin evden okula geliş sürelerinin eğilimi nasıldır?”", [A("Grup: öğrenciler", "öğrenci"), A("Ölçülen şey: süre", "süre", "dakika", "zaman"), A("“Nasıldır?” ile sorma", "nasıl")], "arastirma"),
          ["araştırma sorusu yazınız"], N_SORU, "Okulumuzdaki öğrencilerin okula geliş sürelerinin eğilimi nasıldır?",
          ("Okula nasıl geliyorsun?", "Sen okula kaç dakikada geliyorsun?", "Araştırma sorusu tek kişiye mi, gruba mı sorulur?", "Araştırma sorusu bir grubun eğilimini sorar. “Sen kaç dakikada…” anket sorusudur. (s. 165)"),
          P("Kimler? Okulumuzdaki", "öğrencilerin", ["masaların", "kitapların"], k=["öğrenci"]), P("Neyi ölçeceğiz? Okula geliş", "sürelerinin", ["renklerinin", "adlarının"], k=["süre", "dakika", "zaman"]), P("Soru sonu: eğilimi", "nasıldır?", ["güzeldir.", "vardır."], k=["nasıl"])),
        Q(M("b", "Araştırmanın evrenini ve uygun bir örneklemini yazınız.", "Evren: okuldaki bütün öğrenciler (600 öğrenci). Örneklem: her sınıftan seçilen 5'er öğrenci. Her sınıftan öğrenci olduğu için evreni temsil eder.",
            [A("Evren: bütün öğrenciler", "bütün", "tüm", "600", "hepsi", "okuldaki öğrenciler", "okulun öğrencileri"), A("Örneklem: her sınıftan seçilenler", "her sınıf", "sınıflardan", "seçil", "seçt", "rastgele")], "arastirma"),
          ["evrenini", "örneklemini"], N_EVREN, "Evren: okuldaki bütün öğrenciler. Örneklem: her sınıftan seçilen 5 öğrenci.",
          ("Evren: okuldaki bütün öğrenciler.", "Evren: Ece. Örneklem: Ece'nin ailesi.", "Soru iki şey istiyor: evren ve örneklem.", "Evren en geniş gruptur; örneklem onu temsil eden küçük gruptur. (s. 165–166)"),
          P("Evren, okuldaki", "bütün öğrenciler", ["Ece", "öğretmenler"], k=["bütün", "tüm", "600", "hepsi"]), P("Örneklem:", "her sınıftan seçilen 5 öğrenci", ["yalnız Ece'nin arkadaşları", "okulun servisi"], k=["her sınıf", "sınıflardan", "seçil", "seçt", "rastgele"])),
        Q(M("c", "Toplanacak veriler kesikli mi, sürekli mi? Gerekçesiyle yazınız.", "Süreklidir, çünkü süre ölçülür ve iki değer arasında başka değerler de olabilir (12 ile 13 dakika arasında 12,5 dakika gibi).",
            [A("Sürekli", "sürekli"), A("Gerekçe: ölçülür / arada değer olabilir", "ölç", "arada", "arasında", "ara değer")], "gerekce"),
          ["kesikli mi, sürekli mi", "Gerekçesiyle"], N_TUR, "Sürekli, çünkü süre ölçülür; arada başka değer olabilir.",
          ("Sürekli.", "Kesikli, çünkü dakika sayılır.", "“Gerekçesiyle” ne istiyor? 12,5 dakika olabilir mi?", "Sürekli veride iki ölçüm arasında sınırsız değer olabilir. (s. 163)"),
          P("Bu veri", "süreklidir", ["kategoriktir", "kesiklidir"], k=["sürekli"]), P("Çünkü süre", "ölçülür, arada değer olabilir", ["sayılır, araya değer girmez", "bir sözcüktür"], k=["ölç", "arada", "arasında"]))],
    ikizler=[
        {"metin": ["Bir ilçenin sağlık müdürlüğü, ilçedeki 7. sınıf öğrencilerinin günlük ekran kullanım sürelerini araştıracaktır. İlçede 20 ortaokul vardır."],
         "maddeler": [
            Q(M("a", "Bu araştırmaya uygun bir araştırma sorusu yazınız.", "“İlçemizdeki 7. sınıf öğrencilerinin günlük ekran kullanım sürelerinin eğilimi nasıldır?”", [A("Grup: öğrenciler", "öğrenci"), A("Ölçülen şey: ekran süresi", "ekran"), A("“Nasıldır?”", "nasıl")], "arastirma"),
              ["araştırma sorusu yazınız"], N_SORU, "7. sınıf öğrencilerinin ekran sürelerinin eğilimi nasıldır?", None,
              P("Kimler? İlçedeki 7. sınıf", "öğrencilerinin", ["binalarının", "kitaplarının"], k=["öğrenci"]), P("Neyi ölçeceğiz? Günlük", "ekran sürelerinin", ["yemeklerinin", "adlarının"], k=["ekran"]), P("Soru sonu: eğilimi", "nasıldır?", ["iyidir.", "vardır."], k=["nasıl"])),
            Q(M("b", "Araştırmanın evrenini ve uygun bir örneklemini yazınız.", "Evren: ilçedeki bütün 7. sınıf öğrencileri. Örneklem: her okuldan seçilen 10'ar 7. sınıf öğrencisi.", [A("Evren: bütün 7. sınıflar", "bütün", "tüm", "hepsi"), A("Örneklem: her okuldan seçilenler", "her okul", "okullardan", "okuldan", "seçil", "rastgele")], "arastirma"),
              ["evrenini", "örneklemini"], N_EVREN, "Evren: ilçedeki bütün 7. sınıflar. Örneklem: her okuldan seçilen 10 öğrenci.", None,
              P("Evren, ilçedeki", "bütün 7. sınıf öğrencileri", ["veliler", "öğretmenler"], k=["bütün", "tüm", "hepsi"]), P("Örneklem:", "her okuldan seçilen 10 öğrenci", ["müdürün çocuğu", "yalnız bir sınıf"], k=["her okul", "okuldan", "seçil", "rastgele"]))]},
        {"metin": ["Mert, oturduğu sitedeki evlerde kaç evcil hayvan beslendiğini araştıracaktır. Sitede 8 blok ve 240 ev vardır."],
         "maddeler": [
            Q(M("a", "Araştırmanın evrenini ve uygun bir örneklemini yazınız.", "Evren: sitedeki bütün evler (240 ev). Örneklem: her bloktan seçilen 5'er ev.", [A("Evren: bütün evler", "bütün", "tüm", "240", "hepsi"), A("Örneklem: her bloktan seçilenler", "her blok", "bloktan", "bloklardan", "seçil", "rastgele")], "arastirma"),
              ["evrenini", "örneklemini"], N_EVREN, "Evren: sitedeki bütün evler. Örneklem: her bloktan seçilen 5 ev.", None,
              P("Evren, sitedeki", "bütün evler", ["Mert'in evi", "kediler"], k=["bütün", "tüm", "240", "hepsi"]), P("Örneklem:", "her bloktan seçilen 5 ev", ["yalnız Mert'in komşusu", "sitenin bahçesi"], k=["her blok", "bloktan", "seçil", "rastgele"])),
            Q(M("b", "Evlerdeki hayvan sayısı kesikli mi, sürekli mi bir veridir? Gerekçesiyle yazınız.", "Kesiklidir, çünkü hayvanlar sayılır; 1 ile 2 arasında başka değer (1,5 hayvan) olamaz.", [A("Kesikli", "kesikli"), A("Gerekçe: sayılır / arada değer yok", "sayıl", "sayar", "sayab", "arada", "arasında", "olamaz", "olmaz")], "gerekce"),
              ["kesikli mi, sürekli mi", "Gerekçesiyle"], N_TUR, "Kesikli, çünkü sayılır; 1,5 hayvan olmaz.", None,
              P("Bu veri", "kesiklidir", ["kategoriktir", "süreklidir"], k=["kesikli"]), P("Çünkü hayvanlar", "sayılır, 1,5 hayvan olmaz", ["ölçülür", "tartılır"], k=["sayıl", "sayar", "sayab", "arada", "olmaz", "olamaz"]))]}])

N_NEDEN, N_ENCOK, N_TAHMIN = "Çizgi grafiği + çünkü: zamanla değişim.", "Yan yana iki değerin farkını bul, en büyüğünü seç.", "Eğilime bak: … olabilir, çünkü …"
Y.meb(id="s10", no=10, kazanim=KF, oncelik=2, svg=Z.cizgi_grafik(["1. hf", "2. hf", "3. hf", "4. hf", "5. hf"], [4, 7, 9, 14, 16], 0, 20, 5, "Haftalar", "Boy (cm)", "Fidanın Boyunun Haftalara Göre Değişimi", etiket="Fidan boyu: 4, 7, 9, 14, 16 cm"),
    metin=["Deniz, diktiği fidanın boyunu 5 hafta boyunca ölçmüş ve verileri çizgi grafiğiyle göstermiştir: 4, 7, 9, 14 ve 16 cm."],
    maddeler=[
        Q(M("a", "Bu veriler için çizgi grafiğinin uygun olmasının sebebini yazınız.", "Fidanın boyu zamana bağlı değişen sürekli bir veridir. Çizgi grafiği zamanla değişimi (artışı, azalışı) açık gösterir.", [A("Zamana bağlı değişimi gösterir", "zaman", "haftalara göre", "haftadan haftaya", "değiş", "artış")], "gerekce"),
          ["çizgi grafiğinin uygun olmasının sebebini"], N_NEDEN, "Boy zamanla değişiyor; çizgi grafiği zamanla değişimi gösterir.",
          ("Daha güzel göründüğü için.", "Aynı değerler üst üste yığıldığı için.", "Yatay eksende ne var?", "Çizgi grafiği bir değişkenin zamana bağlı değişimini gösterir. Yığılma nokta grafiğindedir. (s. 172)"),
          P("Çünkü çizgi grafiği", "zamanla değişimi gösterir", ["renkli görünür", "yığılmayı gösterir"], k=["zaman", "değiş"])),
        Q(M("b", "Fidan en çok hangi iki hafta arasında uzamıştır? İşlemle gösteriniz.", "Artışlar: 7 − 4 = 3, 9 − 7 = 2, 14 − 9 = 5, 16 − 14 = 2. En çok 3. ve 4. hafta arasında 5 cm uzamıştır.",
            [A("3. ve 4. hafta", "3. ve 4", "3 ve 4", "3-4", "3. hafta ile 4", "3. hafta ve 4", "3. haftadan 4", "3. ile 4", "üçüncü ve dördüncü", "üçüncü ile dördüncü", "3 ile 4"), A("14 − 9 = 5 cm", EKSI(14, 9), "5 cm", "5cm")], "gerekce"),
          ["en çok hangi iki hafta", "İşlemle"], N_ENCOK, "3. ve 4. hafta arasında: 14 − 9 = 5 cm",
          ("3. ve 4. hafta", "4. ve 5. hafta, çünkü 16 en büyük", "“İşlemle gösteriniz” ne istiyor?", "Artış iki değerin farkıdır: 14 − 9 = 5 en büyük fark. (s. 172–174)"),
          P("En büyük fark:", "14 − 9 = 5 cm", ["16 − 14 = 2 cm", "7 − 4 = 3 cm"], k=[EKSI(14, 9), "5 cm", "5cm"]), P("Bu artış hangi haftalar arasında?", "3. ve 4. hafta", ["1. ve 2. hafta", "4. ve 5. hafta"], k=["3. ve 4", "3 ve 4", "3-4", "3 ile 4", "3. ile 4", "3. hafta ve 4", "3. hafta ile 4", "3. haftadan 4"])),
        Q(M("c", "6. haftada fidanın boyu için ne tahmin edersiniz? Gerekçesiyle yazınız.", "Fidanın boyu her hafta arttığı için 6. haftada 16 cm'den uzun, örneğin 18 cm olabilir. Bu bir tahmindir, kesin değildir.",
            [A("16 cm'den uzun (17, 18, 19…)", "16 cm'den", "16'dan", "16 dan", "17", "18", "19", "20", "21", "daha uzun"), A("Gerekçe: artış eğilimi", "art", "uzuyor", "eğilim", "uzadı", "uzamış", "büyü")], "gerekce"),
          ["ne tahmin edersiniz", "Gerekçesiyle"], N_TAHMIN, "18 cm olabilir, çünkü boyu her hafta artıyor.",
          ("18 cm", "10 cm olur, çünkü fidan küçülür.", "Tahminin nedenini yazdın mı?", "Tahmin grafikteki eğilime dayandırılır; kesin değildir. (s. 174)"),
          P("6. haftada boyu", "18 cm olabilir", ["10 cm olabilir", "4 cm olabilir"], k=["17", "18", "19", "20", "16'dan"]), P("Çünkü boyu her hafta", "artıyor", ["azalıyor", "aynı kalıyor"], k=["art", "uzuyor", "uzadı"]))],
    ikizler=[
        {"svg": Z.cizgi_grafik(["08.00", "10.00", "12.00", "14.00", "16.00"], [12, 15, 21, 23, 20], 0, 25, 5, "Saat", "Sıcaklık (°C)", "Bir Gündeki Hava Sıcaklığı", etiket="Sıcaklık: 12, 15, 21, 23, 20 derece"),
         "metin": ["Bir günde iki saatte bir ölçülen hava sıcaklığı çizgi grafiğinde verilmiştir: 12, 15, 21, 23 ve 20 °C."],
         "maddeler": [
            Q(M("a", "Sıcaklık en çok hangi saatler arasında artmıştır? İşlemle gösteriniz.", "15 − 12 = 3, 21 − 15 = 6, 23 − 21 = 2. En çok 10.00 ile 12.00 arasında 6 °C artmıştır.", [SIRA("10.00 ile 12.00", ["10.00", "10:00", "10 ile", "10-", "10 ve"], "12"), A("21 − 15 = 6", EKSI(21, 15), "6 °", "6 derece", "6°")], "gerekce"),
              ["en çok hangi saatler", "İşlemle"], N_ENCOK, "10.00 ile 12.00 arasında: 21 − 15 = 6 °C", None,
              P("En büyük fark:", "21 − 15 = 6 °C", ["23 − 21 = 2 °C", "15 − 12 = 3 °C"], k=[EKSI(21, 15), "6 °", "6°", "6 derece"]), P("Bu artışın saatleri:", "10.00 ile 12.00", ["14.00 ile 16.00", "12.00 ile 14.00"], k=["10.00", "10:00", "10 ile 12", "10-12"])),
            Q(M("b", "Saat 14.00'ten sonra sıcaklık nasıl değişmiştir? Kaç derece?", "Azalmıştır: 23 − 20 = 3 °C.", [A("Azaldı", "azal", "düş"), A("23 − 20 = 3 °C", EKSI(23, 20), "3 °", "3 derece", "3°")], "gerekce"),
              ["nasıl değişmiştir", "Kaç derece"], "Arttı mı, azaldı mı? + farkı yaz.", "Azaldı: 23 − 20 = 3 °C", None,
              P("Çizgi aşağı iniyor, sıcaklık", "azaldı", ["arttı", "sabit kaldı"], k=["azal", "düş"]), P("Fark:", "23 − 20 = 3 °C", ["23 + 20 = 43 °C", "21 − 15 = 6 °C"], k=[EKSI(23, 20), "= 3 °", "3 derece"]))]},
        {"svg": Z.cizgi_grafik(["Eylül", "Ekim", "Kasım", "Aralık"], [18, 15, 14, 10], 0, 20, 5, "Aylar", "Su (m³)", "Bir Evin Aylık Su Tüketimi", etiket="Su tüketimi: 18, 15, 14, 10 metreküp"),
         "metin": ["Bir ailenin aylık su tüketimi çizgi grafiğinde verilmiştir: Eylül 18, Ekim 15, Kasım 14, Aralık 10 m³."],
         "maddeler": [
            Q(M("a", "Su tüketimi en çok hangi iki ay arasında azalmıştır? İşlemle gösteriniz.", "18 − 15 = 3, 15 − 14 = 1, 14 − 10 = 4. En çok Kasım ile Aralık arasında 4 m³ azalmıştır.", [A("Kasım ile Aralık", "aralık"), A("14 − 10 = 4", EKSI(14, 10), "4 m", "4m")], "gerekce"),
              ["en çok hangi iki ay", "İşlemle"], N_ENCOK, "Kasım ile Aralık arasında: 14 − 10 = 4 m³", None,
              P("En büyük fark:", "14 − 10 = 4 m³", ["18 − 15 = 3 m³", "15 − 14 = 1 m³"], k=[EKSI(14, 10), "4 m", "4m"]), P("Bu azalışın ayları:", "Kasım ile Aralık", ["Eylül ile Ekim", "Ekim ile Kasım"], k=["aralık"])),
            Q(M("b", "Ocak ayındaki su tüketimi için ne tahmin edersiniz? Gerekçesiyle yazınız.", "Tüketim her ay azaldığı için ocakta 10 m³'ten az, örneğin 8 m³ olabilir. Bu bir tahmindir, kesin değildir.",
                [A("10 m³'ten az (9, 8, 7…)", "10 m³'ten az", "daha az", "9 m", "8 m", "7 m", "6 m", "9m", "8m", "7m"), A("Gerekçe: azalma eğilimi", "azal", "düşüyor", "eğilim")], "gerekce"),
              ["ne tahmin edersiniz", "Gerekçesiyle"], N_TAHMIN, "8 m³ olabilir, çünkü tüketim her ay azalıyor.", None,
              P("Ocak ayında tüketim", "8 m³ olabilir", ["20 m³ olabilir", "30 m³ olabilir"], k=["9 m", "8 m", "7 m", "6 m", "daha az"]),
              P("Çünkü tüketim her ay", "azalıyor", ["artıyor", "aynı kalıyor"], k=["azal", "düşüyor"]))]}])

N_ORT, N_ACIK, N_SEC = "Topla, veri sayısına böl.", "En büyük − en küçük.", "Kimi seçersin? + çünkü açıklığı …"
Y.meb(id="s11", no=11, kazanim=KG, oncelik=3, svg=Z.tablo_svg(["Maç", "1", "2", "3", "4", "5"], [["Ada", "14", "16", "15", "17", "13"], ["Can", "5", "25", "10", "20", "15"]], [70, 48, 48, 48, 48, 48], etiket="Ada ve Can'ın 5 maçtaki sayıları"),
    metin=["Tabloda bir basketbol takımındaki Ada ve Can'ın 5 maçta attığı sayılar verilmiştir."],
    maddeler=[
        Q(M("a", "İki oyuncunun attığı sayıların aritmetik ortalamalarını bulunuz.", "Ada: 14 + 16 + 15 + 17 + 13 = 75, 75 : 5 = 15. Can: 5 + 25 + 10 + 20 + 15 = 75, 75 : 5 = 15. İkisinin de ortalaması 15.",
            [A("Toplam: 75", "75"), A("5'e bölüp 15 bulma", "= 15", "=15", "15'tir", "15 tir", "ortalaması 15", "ortalama 15", "de 15", "ada 15", "can 15", "ada: 15")], "karar"),
          ["aritmetik ortalamalarını"], N_ORT, "Ada 75 : 5 = 15, Can 75 : 5 = 15",
          ("75 ve 75", "Ada 17, Can 25", "Toplamı neye bölersin?", "Ortalama = toplam : veri sayısı = 75 : 5. (s. 180)"),
          P("İki oyuncunun toplamı da:", "75", ["70", "80"], k=["75"]), P("5 maça bölünce ortalama:", "15", ["25", "17"], k=["15"])),
        Q(M("b", "İki oyuncunun attığı sayıların açıklıklarını bulunuz.", "Ada: 17 − 13 = 4. Can: 25 − 5 = 20.", [A("Ada: 17 − 13 = 4", EKSI(17, 13), "= 4", "=4", "ada 4", "ada: 4"), A("Can: 25 − 5 = 20", EKSI(25, 5), "20")], "karar"),
          ["açıklıklarını"], N_ACIK, "Ada 17 − 13 = 4, Can 25 − 5 = 20",
          ("Ada 17 − 13 = 4", "Ada 17 + 13 = 30, Can 25 + 5 = 30", "İki oyuncu var; açıklık toplama mı, çıkarma mı?", "Açıklık = en büyük veri − en küçük veri. (s. 181)"),
          P("Ada için işlemi yaz, en büyük − en küçük:", "17 − 13 = 4", ["17 + 13 = 30", "14 − 13 = 1"], k=[EKSI(17, 13)]), P("Can için işlemi yaz, en büyük − en küçük:", "25 − 5 = 20", ["25 + 5 = 30", "15 − 5 = 10"], k=[EKSI(25, 5)])),
        Q(M("c", "Antrenör her maçta benzer sayı atan bir oyuncu istiyor. Hangi oyuncuyu seçmelidir? Gerekçesiyle açıklayınız.", "Ada'yı seçmelidir. Ortalamaları aynı (15) ama Ada'nın açıklığı 4, Can'ın açıklığı 20. Açıklığı küçük olan Ada daha istikrarlıdır.",
            [A("Ada", "ada"), A("Gerekçe: açıklığı küçük, istikrarlı", "küçük", "daha az", "istikrar", "benzer", "yakın", "düzenli")], "karar"),
          ["Hangi oyuncuyu seçmelidir", "Gerekçesiyle"], N_SEC, "Ada; açıklığı küçük (4), bu yüzden daha istikrarlı.",
          ("Ada.", "Can, çünkü bir maçta 25 sayı atmış.", "“Gerekçesiyle” ne istiyor? Hangi ölçü yayılımı gösterir?", "Ortalamalar aynıysa yayılıma bakılır: açıklığı küçük olan istikrarlıdır. (s. 182)"),
          P("Seçilecek oyuncu:", "Ada", ["Can", "ikisi de"], k=["ada"]), P("Çünkü açıklığı", "daha küçük (4)", ["daha büyük", "20"], k=["küçük", "daha az", "4"]), P("Bu yüzden oyunu daha", "istikrarlı", ["dalgalı", "hızlı"], k=["istikrar", "benzer", "düzenli"]))],
    ikizler=[
        {"svg": Z.tablo_svg(["Gün", "1", "2", "3", "4", "5"], [["Efe", "30", "32", "31", "29", "28"], ["Naz", "20", "40", "30", "25", "35"]], [70, 48, 48, 48, 48, 48], etiket="Efe ve Naz'ın bisiklet süreleri"),
         "metin": ["Tabloda Efe ve Naz'ın aynı parkuru 5 gün boyunca kaç dakikada bitirdiği verilmiştir."],
         "maddeler": [
            Q(M("a", "İkisinin sürelerinin aritmetik ortalamalarını bulunuz.", "Efe: 30 + 32 + 31 + 29 + 28 = 150, 150 : 5 = 30. Naz: 20 + 40 + 30 + 25 + 35 = 150, 150 : 5 = 30 dakika.", [A("Toplam: 150", "150"), A("5'e bölüp 30 bulma", "= 30", "=30", "30 dakika", "30 dk", "ortalama 30", "de 30")], "karar"),
              ["aritmetik ortalamalarını"], N_ORT, "Efe 150 : 5 = 30, Naz 150 : 5 = 30", None,
              P("İkisinin toplamı da:", "150", ["130", "140"], k=["150"]), P("5 güne bölünce ortalama:", "30 dakika", ["25 dakika", "35 dakika"], k=["30"])),
            Q(M("b", "Sürelerin açıklıklarını bulunuz.", "Efe: 32 − 28 = 4. Naz: 40 − 20 = 20.", [A("Efe: 32 − 28 = 4", EKSI(32, 28), "= 4", "=4", "efe 4", "efe: 4"), A("Naz: 40 − 20 = 20", EKSI(40, 20), "= 20", "=20", "naz 20", "naz: 20")], "karar"),
              ["açıklıklarını"], N_ACIK, "Efe 32 − 28 = 4, Naz 40 − 20 = 20", None,
              P("Efe için işlemi yaz, en büyük − en küçük:", "32 − 28 = 4", ["32 + 28 = 60", "30 − 28 = 2"], k=[EKSI(32, 28)]), P("Naz için işlemi yaz, en büyük − en küçük:", "40 − 20 = 20", ["40 + 20 = 60", "35 − 20 = 15"], k=[EKSI(40, 20)])),
            Q(M("c", "Hangisinin süreleri daha istikrarlıdır? Gerekçesiyle açıklayınız.", "Efe'nin süreleri daha istikrarlıdır, çünkü ortalamalar aynı ama Efe'nin açıklığı daha küçüktür (4 < 20).", [A("Efe", "efe"), A("Gerekçe: açıklığı daha küçük", "küçük", "daha az", "4")], "karar"),
              ["Hangisinin süreleri daha istikrarlıdır", "Gerekçesiyle"], N_SEC, "Efe, çünkü açıklığı daha küçük (4).", None,
              P("Daha istikrarlı olan:", "Efe", ["Naz", "ikisi de"], k=["efe"]), P("Çünkü açıklığı", "daha küçük (4)", ["daha büyük", "20"], k=["küçük", "daha az", "4"]))]},
        {"svg": Z.tablo_svg(["Deneme", "1", "2", "3", "4"], [["A pili", "10", "11", "9", "10"], ["B pili", "4", "16", "8", "12"]], [84, 56, 56, 56, 56], etiket="A ve B pillerinin çalışma süreleri"),
         "metin": ["Tabloda iki marka pilin 4 denemede kaç saat çalıştığı verilmiştir."],
         "maddeler": [
            Q(M("a", "İki pilin çalışma sürelerinin aritmetik ortalamalarını bulunuz.", "A: 10 + 11 + 9 + 10 = 40, 40 : 4 = 10 saat. B: 4 + 16 + 8 + 12 = 40, 40 : 4 = 10 saat.", [A("Toplam: 40", "40"), A("4'e bölüp 10 bulma", "= 10", "=10", "10 saat", "ortalama 10", "de 10")], "karar"),
              ["aritmetik ortalamalarını"], N_ORT, "A 40 : 4 = 10, B 40 : 4 = 10 saat", None,
              P("İki pilin toplamı da:", "40", ["30", "44"], k=["40"]), P("Deneme sayısına bölünce ortalama:", "10 saat", ["8 saat", "16 saat"], k=["10"])),
            Q(M("b", "Hangi pili alırdınız? Açıklıkları bulup gerekçesiyle yazınız.", "A pilini alırım. A'nın açıklığı 11 − 9 = 2, B'nin açıklığı 16 − 4 = 12. A'nın açıklığı daha küçük, yani daha istikrarlı çalışıyor.",
                [A("A pilini seçme", "A pil", "A'yı", "A marka", "A'nın"), A("A'nın açıklığı: 11 − 9 = 2", EKSI(11, 9), "= 2", "=2", "açıklığı 2", "2 ve 12"), A("B'nin açıklığı: 16 − 4 = 12", EKSI(16, 4), "= 12", "=12", "açıklığı 12", "ve 12"), A("Çünkü açıklığı küçük / istikrarlı", "küçük", "daha az", "istikrar")], "karar"),
              ["Hangi pili alırdınız", "Açıklıkları bulup"], N_SEC, "A: 11 − 9 = 2, B: 16 − 4 = 12. A pili, çünkü açıklığı daha küçük.", None,
              P("Birinci pilin açıklığı, işlemi yaz:", "11 − 9 = 2", ["11 + 9 = 20", "10 − 9 = 1"], k=[EKSI(11, 9)]), P("İkinci pilin açıklığı, işlemi yaz:", "16 − 4 = 12", ["16 + 4 = 20", "12 − 4 = 8"], k=[EKSI(16, 4)]), P("Hangisini alırım?", "A pili, açıklığı daha küçük", ["B pili, açıklığı daha büyük", "B pili, 16 saat çalışmış"], hepsi=[["A pil", "A'yı"], ["küçük", "daha az"]]))]}])

N_UZAK, N_OMS = "Her veri ortalamadan kaç uzakta? Eksi yok.", "Uzaklıkları topla, veri sayısına böl."
Y.meb(id="s12", no=12, kazanim=KG, oncelik=1, svg=Z.tablo_svg(["Gün", "Pzt", "Sal", "Çar", "Per"], [["Sayfa", "4", "6", "8", "10"]], [70, 60, 60, 60, 60], etiket="Dört günde okunan sayfa sayıları"),
    metin=["Tabloda bir öğrencinin 4 günde okuduğu sayfa sayıları verilmiştir: 4, 6, 8, 10."],
    maddeler=[
        Q(M("a", "Verilerin aritmetik ortalamasını bulunuz.", "4 + 6 + 8 + 10 = 28, 28 : 4 = 7.", [A("Toplam: 28", "28", ARTI(4, 6, 8, 10)[:2]), A("Ortalama: 7", "7")], "karar"),
          ["aritmetik ortalamasını"], N_ORT, "28 : 4 = 7", ("28", "10 − 4 = 6", "Toplamı veri sayısına böldün mü?", "Ortalama = toplam : veri sayısı. 10 − 4 açıklıktır. (s. 180–181)"),
          P("Toplam:", "28", ["24", "18"], k=["28"]), P("Dört güne bölünce:", "7", ["6", "14"], k=["7"])),
        Q(M("b", "Her verinin ortalamaya uzaklığını yazınız.", "4 ile 7 arası 3, 6 ile 7 arası 1, 8 ile 7 arası 1, 10 ile 7 arası 3. Uzaklıklar: 3, 1, 1, 3.", [SIRA("Uzaklıklar: 3, 1, 1, 3", "3", "1", "1", "3")], "karar"),
          ["ortalamaya uzaklığını"], N_UZAK, "3, 1, 1, 3", ("3, 1", "−3, −1, 1, 3", "Uzaklık eksi olur mu? Kaç veri var?", "Uzaklık negatif olamaz; her veri için bir uzaklık yazılır. (s. 181)"),
          P("4, 6, 8 ve 10'un 7'ye uzaklıkları sırayla:", "3, 1, 1, 3", ["4, 6, 8, 10", "3, 2, 1, 0"], sira=["3", "1", "1", "3"])),
        Q(M("c", "Ortalama mutlak sapmayı bulunuz.", "3 + 1 + 1 + 3 = 8, 8 : 4 = 2. Ortalama mutlak sapma 2'dir.", [A("Uzaklıkların toplamı: 8", "8", "3 + 1 + 1 + 3", "3+1+1+3"), A("Sonuç: 2", "= 2", "=2", "2'dir", "sapma 2", "2 sayfa")], "karar"),
          ["Ortalama mutlak sapmayı"], N_OMS, "3 + 1 + 1 + 3 = 8, 8 : 4 = 2", ("3 + 1 + 1 + 3 = 8", "10 − 4 = 6", "Toplamı neye bölersin?", "Uzaklıklar toplanır, veri sayısına bölünür: 8 : 4 = 2. (s. 181)"),
          P("Uzaklıkların toplamı:", "8", ["6", "10"], k=["8"]), P("Dört veriye bölünce:", "2", ["7", "6"], k=["2"]))],
    ikizler=[
        {"metin": ["Bir manavda 5 gün boyunca satılan karpuz sayıları: 10, 12, 14, 16, 18."],
         "maddeler": [
            Q(M("a", "Verilerin aritmetik ortalamasını bulunuz.", "10 + 12 + 14 + 16 + 18 = 70, 70 : 5 = 14.", [A("Toplam: 70", "70"), A("Ortalama: 14", "= 14", "=14", "ortalama 14", "14'tür")], "karar"),
              ["aritmetik ortalamasını"], N_ORT, "70 : 5 = 14", None, P("Toplam:", "70", ["60", "56"], k=["70"]), P("Beş güne bölünce:", "14", ["12", "18"], k=["14"])),
            Q(M("b", "Her verinin ortalamaya uzaklığını yazınız.", "Uzaklıklar: 4, 2, 0, 2, 4.", [SIRA("4, 2, 0, 2, 4", "4", "2", "0", "2", "4")], "karar"),
              ["ortalamaya uzaklığını"], N_UZAK, "4, 2, 0, 2, 4", None, P("Verilerin 14'e uzaklıkları sırayla:", "4, 2, 0, 2, 4", ["4, 2, 1, 2, 3", "10, 12, 14, 16, 18"], sira=["4", "2", "0", "2", "4"])),
            Q(M("c", "Ortalama mutlak sapmayı bulunuz.", "4 + 2 + 0 + 2 + 4 = 12, 12 : 5 = 2,4.", [A("Uzaklıkların toplamı: 12", "12", "4 + 2 + 0 + 2 + 4", "4+2+0+2+4"), A("Sonuç: 2,4", "= 2,4", "=2,4", "= 2.4", "=2.4", "sapma 2,4")], "karar"),
              ["Ortalama mutlak sapmayı"], N_OMS, "12 : 5 = 2,4", None, P("Uzaklıkların toplamı:", "12", ["8", "70"], k=["12"]), P("Beş veriye bölünce:", "2,4", ["6", "14"], k=["2,4", "2.4"]))]},
        {"metin": ["Dört arkadaşın bir oyunda aldığı puanlar: 3, 8, 10, 11."],
         "maddeler": [
            Q(M("a", "Puanların aritmetik ortalamasını bulunuz.", "3 + 8 + 10 + 11 = 32, 32 : 4 = 8.", [A("Toplam: 32", "32"), A("Ortalama: 8", "= 8", "=8", "8'dir", "ortalama 8")], "karar"),
              ["aritmetik ortalamasını"], N_ORT, "32 : 4 = 8", None, P("Toplam:", "32", ["28", "30"], k=["32"]), P("Dört kişiye bölünce:", "8", ["11", "10"], k=["8"])),
            Q(M("b", "Her puanın ortalamaya uzaklığını yazınız.", "Uzaklıklar: 5, 0, 2, 3.", [SIRA("5, 0, 2, 3", "5", "0", "2", "3")], "karar"),
              ["ortalamaya uzaklığını"], N_UZAK, "5, 0, 2, 3", None, P("Puanların 8'e uzaklıkları sırayla:", "5, 0, 2, 3", ["3, 8, 10, 11", "5, 1, 2, 4"], sira=["5", "0", "2", "3"])),
            Q(M("c", "Ortalama mutlak sapmayı bulunuz.", "5 + 0 + 2 + 3 = 10, 10 : 4 = 2,5.", [A("Uzaklıkların toplamı: 10", "10", "5 + 0 + 2 + 3", "5+0+2+3"), A("Sonuç: 2,5", "2,5", "2.5")], "karar"),
              ["Ortalama mutlak sapmayı"], N_OMS, "10 : 4 = 2,5", None, P("Uzaklıkların toplamı:", "10", ["8", "32"], k=["10"]), P("Dört veriye bölünce:", "2,5", ["5", "8"], k=["2,5", "2.5"]))]}])

# =====================================================================
# PİSİ'NİN CEVABINI DÜZELT: 8 eksik + 4 yanılgı (yanılgılar yalnız Hatırla'daki sık hatalardan)
# =====================================================================
def KH(kazanim, tur, soru, kuark, dogruSik, yanlis1, yanlis2, ipucu, aciklama, once, ornek, sonra, k, havuz):
    Y.kuark(kazanim=kazanim, tur=tur, soru=soru, kuark=kuark, secenekler=[dogruSik, yanlis1, yanlis2], dogru=0, ipucu=ipucu, aciklama=aciklama,
            dogruCevap=f"{once} {ornek} {sonra}".replace(" .", ".").strip(), tamamla={"once": once, "ornek": ornek, "sonra": sonra, "k": k, "havuz": havuz})

TAM, DOGRU_ = "Tam, eksik yok.", "Doğru, hata yok."
KH(KA, "eksik", "Ayrıtları 5, 2 ve 1 cm olan kutunun yüzey alanını bulunuz.", "10 + 5 + 2 = 17",
   "Eksik: her yüzden iki tane var; 2 ile çarpılmamış.", "Yanlış: yüzler çarpılmalıydı.", TAM, "Kutunun kaç yüzü var, kaçı toplandı?", "Karşılıklı yüzler eştir: 2 · 17 = 34. (s. 129)",
   "10 + 5 + 2 = 17 ve 2 · 17 =", "34 cm²", ".", ["34"], ["17 cm²", "19 cm²"])
KH(KB, "eksik", "Bir blok kesilip iki parçaya ayrılıyor. Toplam yüzey alanı değişir mi? Açıklayınız.", "Evet, artar.",
   "Eksik: “çünkü” yok; neden arttığı yazılmalı.", "Yanlış: yüzey alanı azalır.", TAM, "“Açıklayınız” neden ister.", "Kesilen yerde iki yeni yüz açılır. (s. 133)",
   "Evet, artar; çünkü kesilen yerde", "2 yeni yüz", "oluşur.", ["yeni yüz", "2 yüz", "iki yüz"], ["1 delik", "2 köşe"])
KH(KC, "eksik", "Ayrıtları 6, 5 ve 2 cm olan prizmanın hacmini bulunuz.", "60",
   "Eksik: birim yazılmamış.", "Yanlış: 6 + 5 + 2 = 13 olmalı.", TAM, "60 ne? cm mi, cm² mi, cm³ mü?", "Üç ayrıt çarpıldığı için birim cm³ olur. (s. 142)",
   "6 · 5 · 2 =", "60 cm³", ".", ["60 cm³", "60 cm3", "60cm3", "60cm³"], ["60 cm²", "13 cm³"])
KH(KD, "eksik", "Hacmi 5 dm³ olan kap kaç mL su alır?", "5 L",
   "Eksik: soru mL istiyor; litreden mL'ye çevrilmemiş.", "Yanlış: 5 dm³ = 50 L olmalı.", TAM, "Sorunun sonundaki birime bak.", "1 dm³ = 1 L, 1 L = 1000 mL. (s. 147–148)",
   "5 dm³ = 5 L ve 5 L =", "5000 mL", ".", ["5000", "5 000", "5.000"], ["50 mL", "500 mL"])
KH(KE, "eksik", "Yüzey alanı 40 dm² olan sandık, 1 dm²si 3 TL olan kumaşla kaplanıyor. Kaç TL ödenir?", "40 dm² kumaş gerekir.",
   "Eksik: para sorulmuş; fiyatla çarpılmamış.", "Yanlış: hacim bulunmalıydı.", TAM, "Soru “kaç TL” diyor.", "Maliyet = yüzey alanı · 1 birim karenin fiyatı. (s. 153)",
   "40 · 3 =", "120 TL", "ödenir.", ["120"], ["43 TL", "40 TL"])
KH(KF, "eksik", "Bir okulda öğrencilerin uyku süreleri araştırılacak. Evreni ve örneklemi yazınız.", "Evren: okuldaki bütün öğrenciler.",
   "Eksik: örneklem yazılmamış.", "Yanlış: evren yalnız bir sınıftır.", TAM, "Soru iki şey istiyor.", "Örneklem evreni temsil eden küçük gruptur. (s. 165)",
   "Evren: okuldaki bütün öğrenciler. Örneklem: her sınıftan", "seçilen öğrenciler", ".", ["seçil"], ["öğretmenler", "sıralar"])
KH(KG, "eksik", "Ortalamaları aynı olan iki oyuncudan A'nın açıklığı 3, B'nin açıklığı 18. Hangisi daha istikrarlı? Gerekçesiyle yazınız.", "A.",
   "Eksik: gerekçe yok; açıklıklar karşılaştırılmalı.", "Yanlış: B daha istikrarlı.", TAM, "“Gerekçesiyle” ne istiyor?", "Yayılımı küçük olan istikrarlıdır. (s. 182)",
   "A, çünkü açıklığı daha", "küçük", ".", ["küçük", "daha az"], ["büyük", "uzun"])
KH(KF, "eksik", "Boy uzunluğu kesikli mi, sürekli mi bir veridir? Gerekçesiyle yazınız.", "Sürekli.",
   "Eksik: gerekçe yok.", "Yanlış: kesikli olmalı.", TAM, "Boy sayılır mı, ölçülür mü?", "Sürekli veride iki ölçüm arasında başka değerler olabilir. (s. 163)",
   "Sürekli, çünkü boy", "ölçülür", "ve arada başka değerler olabilir.", ["ölç"], ["sayılır", "bir sözcüktür"])
KH(KD, "yanilgi", "3 m³ kaç dm³tür?", "30 dm³",
   "Yanlış: hacimde basamak 10 değil, 1000'dir.", "Yanlış: 300 dm³ olmalı.", DOGRU_, "1 m³ kaç dm³?", "1 m³ = 1000 dm³. (s. 146)",
   "3 · 1000 =", "3000 dm³", ".", ["3000", "3 000", "3.000"], ["30 dm³", "300 dm³"])
KH(KC, "yanilgi", "Bir prizmanın üç ayrıtı da 2 katına çıkarılırsa hacmi kaç katına çıkar?", "2 katına çıkar.",
   "Yanlış: her ayrıttan bir 2 gelir, 8 katına çıkar.", "Yanlış: hacim hiç değişmez.", DOGRU_, "Kaç ayrıt 2 katına çıktı?", "2 · 2 · 2 = 8. (s. 143)",
   "2 · 2 · 2 = 8, hacim", "8 katına", "çıkar.", ["8"], ["2 katına", "6 katına"])
KH(KB, "yanilgi", "Üç farklı yüzünün alanı 20, 30 ve 40 cm² olan prizmanın yüzey alanı kaç cm²dir?", "90 cm²",
   "Yanlış: her yüzden iki tane var; 180 olmalı.", "Yanlış: alanlar çarpılmalı.", DOGRU_, "Prizmanın kaç yüzü var?", "2 · (20 + 30 + 40) = 180. (s. 132)",
   "2 · 90 =", "180 cm²", ".", ["180"], ["90 cm²", "270 cm²"])
KH(KG, "yanilgi", "Veriler 5, 9, 12, 20. Açıklığı bulunuz.", "20 + 5 = 25",
   "Yanlış: açıklık toplam değil, farktır.", "Yanlış: veriler çarpılmalı.", DOGRU_, "Açıklık = en büyük … en küçük", "Açıklık = en büyük − en küçük. (s. 181)",
   "20 − 5 =", "15", ".", ["15"], ["25", "11"])

# =====================================================================
# PROVA YAZILILARI (2 deneme; her konudan 1 soru, toplam 100; puanlar tahmini). Bağlamlar örnek sorulardan farklı.
# =====================================================================
Y.prova(id="p1", ad="Prova 1", sorular=[
    {"kazanim": KA, "puan": 15, "benzer": "s1", "svg": Z.kutu_svg("8 cm", "5 cm", "2 cm", g=170, h=46, d=100, etiket="Ayrıtları 8, 5 ve 2 cm olan kutu"),
     "metin": ["Bir bisküvi kutusu dikdörtgenler prizması biçimindedir. Ayrıtları 8 cm, 5 cm ve 2 cm'dir."],
     "maddeler": [M("a", "Kutunun birbirinden farklı üç yüzünün alanlarını bulunuz.", "8 · 5 = 40, 8 · 2 = 16, 5 · 2 = 10 cm².", [A("40", "40"), A("16", "16"), A("10", "= 10", "=10", "10 cm", " 10")], "yuzey", puan=9),
                  M("b", "Kutunun yüzey alanını bulunuz.", "2 · (40 + 16 + 10) = 2 · 66 = 132 cm².", [A("Formül ya da toplam: 66", "66", ARTI(40, 16, 10), ARTI(80, 32, 20), "a · b", "a.b", "axb"), A("132", "132")], "yuzey", puan=6)]},
    {"kazanim": KB, "puan": 14, "benzer": "s2", "metin": ["Ali defterine şunu yazmıştır: “Bütün ayrıtlarının uzunlukları toplamı 48 cm olan bir küpün yüzey alanı 96 cm²dir.”"],
     "maddeler": [M("a", "Küpün bir ayrıtı kaç cm'dir?", "Küpün 12 eşit ayrıtı var: 48 : 12 = 4 cm.", [A("48 : 12", BOL(48, 12), "12"), A("4 cm", "4 cm", "4cm", "= 4", "=4")], "yuzey", puan=7),
                  M("b", "Ali'nin yazdığı doğru mudur? İşlemle gösteriniz.", "Doğrudur. Yüzey alanı 6 · 4 · 4 = 6 · 16 = 96 cm².", [A("Doğru", "doğrudur", "evet", "doğru,", "doğru.", "doğru ç"), A("6 · 16 = 96", CARP(6, 16), "6 · 4 · 4", "6x4x4", "6.4.4", "6 x 4 x 4", "6 · 4²")], "gerekce", puan=7)]},
    {"kazanim": KC, "puan": 14, "benzer": "s3", "svg": Z.kutu_svg("10 br", "4 br", "2 br", g=180, h=40, d=80, etiket="Ayrıtları 10, 4 ve 2 birim olan prizma"),
     "metin": ["Taban ayrıtları 10 br ve 4 br, yüksekliği 2 br olan bir kutu birim küplerle dolduruluyor."],
     "maddeler": [M("a", "Kutunun hacmini bulunuz.", "Taban alanı 10 · 4 = 40, hacim 40 · 2 = 80 br³.", [A("Taban alanı · yükseklik", "40", CARP(10, 4, 2), "taban alan"), A("80 br³", "80")], "hacim", puan=7),
                  M("b", "Yüksekliği 3 katına çıkarılırsa hacim kaç br³ olur? Kaç katına çıkar?", "Yükseklik 6 br olur: 40 · 6 = 240 br³. Hacim de 3 katına çıkar.", [A("240 br³", "240"), A("3 katı", "3 kat", "üç kat")], "gerekce", puan=7)]},
    {"kazanim": KD, "puan": 14, "benzer": "s5", "metin": ["Bir dondurma kutusunun ayrıtları 20 cm, 10 cm ve 15 cm'dir."],
     "maddeler": [M("a", "Kutunun hacmi kaç cm³tür?", "20 · 10 · 15 = 3000 cm³.", [A("İşlem: 200 · 15", CARP(20, 10, 15), CARP(200, 15), "200"), A("3000 cm³", "3000", "3 000", "3.000")], "hacim", puan=7),
                  M("b", "Kutu kaç litre, kaç mL dondurma alır?", "3000 cm³ = 3 dm³ = 3 L = 3000 mL.", [A("3 L", "3 l", "3l", "3 litre"), A("3000 mL", "3000 m", "3 000 m", "3.000 m", "3000m")], "birim", puan=7)]},
    {"kazanim": KE, "puan": 14, "benzer": "s7", "metin": ["Ayrıtları 6 dm, 5 dm ve 4 dm olan bir koli, ayrıtı 1 dm olan küp biçimindeki oyuncak kutularıyla boşluk kalmadan dolduruluyor. Kolinin dışı da kâğıtla tamamen kaplanacaktır."],
     "maddeler": [M("a", "Koliye kaç kutu sığar?", "Koli 6 · 5 · 4 = 120 dm³, bir kutu 1 dm³. 120 : 1 = 120 kutu.", [A("Hacim işlemi", CARP(6, 5, 4), CARP(30, 4), "hacim"), A("120", "120")], "problem", puan=7),
                  M("b", "Kolinin dışını kaplamak için en az kaç dm² kâğıt gerekir?", "Yüzey alanı: 2 · (30 + 24 + 20) = 2 · 74 = 148 dm².", [A("Yüzey alanı, toplam 74", "74", ARTI(30, 24, 20), ARTI(60, 48, 40), "yüzey alan"), A("148 dm²", "148")], "problem", puan=7)]},
    {"kazanim": KF, "puan": 15, "benzer": "s9", "metin": ["Bir ortaokulun kantini, öğrencilerin bir günde kaç bardak su içtiğini araştırmak istiyor. Okulda 12 şube vardır."],
     "maddeler": [M("a", "Uygun bir araştırma sorusu yazınız.", "“Okulumuzdaki öğrencilerin bir günde içtiği bardak su sayısının eğilimi nasıldır?”", [A("Grup: öğrenciler", "öğrenci"), A("Ölçülen şey: su", "su ", "suy", "bardak"), A("“Nasıldır?”", "nasıl")], "arastirma", puan=6),
                  M("b", "Evreni ve uygun bir örneklemi yazınız.", "Evren: okuldaki bütün öğrenciler. Örneklem: her şubeden seçilen 4 öğrenci.", [A("Evren: bütün öğrenciler", "bütün", "tüm", "hepsi"), A("Örneklem: her şubeden seçilenler", "her şube", "şubeden", "sınıftan", "seçil", "rastgele")], "arastirma", puan=6),
                  M("c", "Bardak sayısı kesikli mi, sürekli mi bir veridir?", "Kesiklidir, çünkü bardaklar sayılır.", [A("Kesikli", "kesikli")], "gerekce", puan=3)]},
    {"kazanim": KG, "puan": 14, "benzer": "s11", "svg": Z.tablo_svg(["Sınav", "1", "2", "3", "4"], [["Ela", "80", "85", "75", "80"], ["Mia", "60", "100", "70", "90"]], [74, 58, 58, 58, 58], etiket="İki öğrencinin 4 sınav puanı"),
     "metin": ["Tabloda iki öğrencinin 4 deneme sınavında aldığı puanlar verilmiştir."],
     "maddeler": [M("a", "İki öğrencinin puan ortalamalarını bulunuz.", "Ela: 320 : 4 = 80. Mia: 60 + 100 + 70 + 90 = 320, 320 : 4 = 80.", [A("Toplam: 320", "320"), A("Ortalama: 80", "= 80", "=80", "ortalama 80", "de 80")], "karar", puan=6),
                  M("b", "Hangisinin puanları daha istikrarlıdır? Açıklıkları kullanarak açıklayınız.", "Ela: 85 − 75 = 10. Mia: 100 − 60 = 40. Ela daha istikrarlı, çünkü açıklığı daha küçük.", [A("85 − 75 = 10", EKSI(85, 75), "10"), A("100 − 60 = 40", EKSI(100, 60), "40"), A("Ela'nınki", "ela"), A("Açıklığı küçük", "küçük", "daha az")], "karar", puan=8)]}])

Y.prova(id="p2", ad="Prova 2", sorular=[
    {"kazanim": KA, "puan": 14, "benzer": "s1", "svg": Z.kutu_svg("5 cm", "5 cm", "8 cm", g=74, h=118, d=74, etiket="Taban ayrıtı 5 cm, yüksekliği 8 cm olan kare prizma"),
     "metin": ["Kare prizma biçimindeki bir çay kutusunun taban ayrıtı 5 cm, yüksekliği 8 cm'dir."],
     "maddeler": [M("a", "Bir tabanın ve bir yan yüzün alanını bulunuz.", "Taban: 5 · 5 = 25 cm². Yan yüz: 5 · 8 = 40 cm².", [A("25", "25"), A("40", "40")], "yuzey", puan=6),
                  M("b", "Kutunun yüzey alanını bulunuz.", "2 · 25 + 4 · 40 = 50 + 160 = 210 cm².", [A("2 taban: 50", "50"), A("4 yan yüz: 160", "160"), A("210", "210")], "yuzey", puan=8)]},
    {"kazanim": KB, "puan": 15, "benzer": "s2", "svg": Z.kutu_svg("4 cm", "4 cm", "8 cm", g=62, h=124, d=62, kesik=True, etiket="Ortasından kesilecek peynir kalıbı"),
     "metin": ["Taban ayrıtı 4 cm, yüksekliği 8 cm olan kare prizma biçimindeki bir peynir kalıbı ortasından kesilip iki eş küp elde ediliyor."],
     "maddeler": [M("a", "Kalıbın kesilmeden önceki yüzey alanını bulunuz.", "2 · 16 + 4 · 32 = 32 + 128 = 160 cm².", [A("4 yan yüz: 128", "128"), A("160", "160")], "yuzey", puan=5),
                  M("b", "İki küpün yüzey alanları toplamını bulunuz.", "Bir küp 6 · 16 = 96, iki küp 192 cm².", [A("Bir küp: 96", "96"), A("192", "192")], "yuzey", puan=5),
                  M("c", "Toplam yüzey alanı neden değişmiştir?", "192 − 160 = 32 cm² arttı, çünkü kesilen yerde iki yeni yüz oluştu.", [A("Arttı", "art", "32"), A("İki yeni yüz", "yeni yüz", "iki yüz", "2 yüz", "iki kare", "2 kare")], "gerekce", puan=5)]},
    {"kazanim": KC, "puan": 14, "benzer": "s3", "metin": ["Bir kutunun tabanına bir katmanda 12 birim küp yerleştirilebiliyor. Kutu 5 katmanla tamamen doluyor."],
     "maddeler": [M("a", "Kutunun hacmi kaç br³tür?", "12 · 5 = 60 br³.", [A("İşlem: 12 · 5", CARP(12, 5), "taban alan"), A("60 br³", "60")], "hacim", puan=7),
                  M("b", "Tabanın bir ayrıtı 4 br ise diğer taban ayrıtı ve yükseklik kaç br'dir?", "4 · 3 = 12 olduğu için diğer ayrıt 3 br. 5 katman olduğu için yükseklik 5 br.", [A("Diğer ayrıt: 3 br", "3 br", "3br", "= 3", "=3", "3 ve 5"), A("Yükseklik: 5 br", "5 br", "5br", "yükseklik 5", "3 ve 5")], "hacim", puan=7)]},
    {"kazanim": KD, "puan": 14, "benzer": "s4", "metin": ["1. 9 m³ = … dm³", "2. 2000 cm³ = … dm³", "3. 6 dm³ = … L", "4. 3 L = … mL"],
     "maddeler": [M("a", "Ölçüleri istenen birimlere çeviriniz.", "1. 9000 dm³  2. 2 dm³  3. 6 L  4. 3000 mL", [A("9000", "9000", "9 000", "9.000"), A("2 dm³", "2 dm", "2dm"), A("6 L", "6 l", "6l", "6 litre"), A("3000 mL", "3000", "3 000", "3.000")], "birim", puan=8),
                  M("b", "Hacmi 4 dm³ olan boş bir kabı doldurmak için 500 mL'lik bardakla kaç kez su konur?", "4 dm³ = 4 L = 4000 mL. 4000 : 500 = 8 kez.", [A("4000 mL", "4000", "4 000", "4.000"), A("8 kez", "= 8", "=8", "8 kez", "8 bardak", "8 kere", "8 defa")], "birim", puan=6)]},
    {"kazanim": KE, "puan": 14, "benzer": "s8", "svg": Z.kutu_svg("50 cm", "40 cm", "30 cm", g=150, h=90, d=100, ust=False, su=30, su_yazi="20 L su", etiket="İçinde 20 litre su olan akvaryum"),
     "metin": ["Taban ayrıtları 50 cm ve 40 cm, yüksekliği 30 cm olan boş bir akvaryuma 20 L su konuluyor."],
     "maddeler": [M("a", "Suyun hacmi kaç cm³tür?", "20 · 1000 = 20 000 cm³.", [A("1 L = 1000 cm³", "1000", "20 000", "20000", "20.000"), A("20 000", "20 000", "20000", "20.000")], "birim", puan=5),
                  M("b", "Suyun yüksekliği kaç cm olur?", "Taban alanı 50 · 40 = 2000 cm². 20 000 : 2000 = 10 cm.", [A("Taban alanı: 2000 cm²", "2000", "2 000", CARP(50, 40)), A("10 cm", "10 cm", "10cm", "= 10", "=10")], "problem", puan=9)]},
    {"kazanim": KF, "puan": 14, "benzer": "s10", "svg": Z.cizgi_grafik(["1. gün", "2. gün", "3. gün", "4. gün", "5. gün"], [10, 14, 15, 22, 25], 0, 30, 10, "Günler", "Sıcaklık (°C)", "Seranın Sıcaklığı", etiket="Sıcaklık: 10, 14, 15, 22, 25 derece"),
     "metin": ["Bir seranın sıcaklığı 5 gün boyunca aynı saatte ölçülmüş ve grafikte gösterilmiştir: 10, 14, 15, 22 ve 25 °C."],
     "maddeler": [M("a", "Sıcaklık en çok hangi iki gün arasında artmıştır? İşlemle gösteriniz.", "3. ve 4. gün arasında: 22 − 15 = 7 °C.", [SIRA("3. ve 4. gün", ["3. g", "3. v", "3 v", "3. i", "3-", "3 i"], "4"), A("22 − 15 = 7", EKSI(22, 15), "7 °", "7 derece", "7°")], "gerekce", puan=7),
                  M("b", "6. gün için sıcaklık tahmininizi gerekçesiyle yazınız.", "25 °C'den fazla, örneğin 27 °C olabilir, çünkü sıcaklık her gün artmış. Bu bir tahmindir, kesin değildir.", [A("25 °C'den fazla", "25'ten", "25'den", "25 ten", "25 °C'den", "26", "27", "28", "29", "30", "daha fazla"), A("Gerekçe: artıyor", "art", "eğilim")], "gerekce", puan=7)]},
    {"kazanim": KG, "puan": 15, "benzer": "s12", "metin": ["Bir öğrencinin 4 günde çözdüğü soru sayıları: 10, 20, 30, 40."],
     "maddeler": [M("a", "Verilerin ortalamasını ve açıklığını bulunuz.", "Toplam 100, 100 : 4 = 25. Açıklık 40 − 10 = 30.", [A("Ortalama: 25", "25"), A("Açıklık: 30", EKSI(40, 10), "= 30", "=30", "açıklık 30")], "karar", puan=8),
                  M("b", "Ortalama mutlak sapmayı bulunuz.", "Uzaklıklar 15, 5, 5, 15. Toplam 40, 40 : 4 = 10.", [SIRA("Uzaklıklar: 15, 5, 5, 15", "15", "5", "5", "15"), A("Sonuç: 10", "= 10", "=10", "sapma 10")], "karar", puan=7)]}])

Y.yaz()
