# Türkçe 2. dönem u4k2 — Sınıflandırma ve Karşılaştırma · İzle verisi (kitap s. 18–21, 24–27, 40, 61)
# Kaynak: s. 40 (ölçütü seç → grupla → adlandır), s. 21 (sanatlar ve ölçütler: somut ürüne dönüşme, bireysel / grup), s. 24–25 (Geleneksel Türk Tiyatrosu: yazılı metne dayanmaz,
#   meddahlık, Karagöz, orta oyunu), s. 26 (meddah, hayalbaz, doğaçlama), s. 27 (karşılaştırma tablosu).
# Kitap bu grupları ve grup adlarını vermez, öğrenciye bırakır: gruplar s. 21'deki ölçütlerden ve s. 24–25'teki açıklamalardan çıkarıldı. "Tek kişi mi, grup mu" ölçütünde yalnız tartışmasız dört sanat var.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sanat.py")).items() if not k.startswith("__")})

def olcut(id_, s, gizli=True): return g(id_, f"<rect x='30' y='34' width='340' height='30' rx='10' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + T(200, 54, s, 14, SARI), gizli=gizli)
def kutular(id_, gizli=True): return g(id_, "".join(f"<rect x='{x}' y='112' width='184' height='150' rx='14' fill='#3e4c85' stroke='#9fb0ff' stroke-width='2'/>" for x in (10, 206)), gizli=gizli)
def adlik(id_, x, s, gizli=True): return g(id_, etiket(x, 100, s, 172), gizli=gizli)
def eser(id_, ic, x, y, k, alan): return g(id_, koy(ic, x, y, k), gizli=False, tik=True, alan=alan)

ATO = sahne("Beş geleneksel sanat", "<rect width='400' height='300' fill='#34466f'/>" + kutular("kutu")
    + "<g id='sira'>" + eser("n-kilim", kilim(), 48, 200, 1.05, (12, 120, 72, 96)) + eser("n-cini", cini(), 124, 200, 1.05, (90, 120, 68, 96)) + eser("n-hat", hat(), 200, 200, 1.05, (164, 120, 72, 96))
    + eser("n-halk", halkoyunu(), 281, 200, 1.0, (241, 120, 80, 96)) + eser("n-meddah", meddah(), 362, 200, 1.15, (332, 120, 60, 96)) + "</g>"
    + g("g-sol", koy(kilim(), 42, 216, .95) + koy(cini(), 102, 214, .95) + koy(hat(), 158, 214, .82)) + g("g-sag", koy(halkoyunu(), 262, 216, 1.1) + koy(meddah(), 350, 216, 1.2))
    + olcut("olc", "Elde tutulan bir eser kalıyor mu?") + g("l2", T(102, 250, "kalıyor", 15) + T(296, 250, "kalmıyor", 15)) + adlik("ad-sol", 102, "El Sanatları") + adlik("ad-sag", 298, "Gösteri Sanatları") + bant("SINIFLANDIRMA"))

DEG = sahne("Ölçüt değişince gruplar değişir", "<rect width='400' height='300' fill='#34466f'/>" + kutular("kutu", False)
    + "<path id='y-gec' d='M236,222 Q190,120 146,222' fill='none' stroke='none'/>"
    + g("n-hat", koy(hat(), 56, 218, 1.2), gizli=False, tik=True, alan=(18, 140, 76, 90)) + g("n-halk", koy(halkoyunu(), 0, 0, .78), gizli=False, tik=True).replace("<g id='n-halk' data-tik='1'>", "<g id='n-halk' data-tik='1' transform='translate(296 222)'><rect x='-30' y='-60' width='54' height='70' fill='#fff' fill-opacity='0'/>")
    + g("n-orta", koy(ikili(), 356, 222, .92), gizli=False, tik=True, alan=(332, 156, 54, 76))
    + "<g id='n-meddah' data-tik='1' transform='translate(236 222)'><rect x='-24' y='-66' width='46' height='90' fill='#fff' fill-opacity='0'/>" + koy(meddah(), 0, 0, 1.05) + T(0, 24, "meddah", 13) + "</g>"
    + T(56, 250, "hat", 13) + T(296, 240, "halk", 13) + T(296, 254, "oyunu", 13) + T(356, 240, "orta", 13) + T(356, 254, "oyunu", 13)
    + olcut("olc1", "Elde tutulan bir eser kalıyor mu?", False) + olcut("olc2", "Tek kişi mi yapar, grup mu?") + g("e1", T(102, 132, "kalıyor", 14) + T(298, 132, "kalmıyor", 14), gizli=False) + g("e2", T(102, 132, "tek kişi", 14) + T(298, 132, "grup", 14))
    + adlik("ad-sol", 102, "Tek Kişilik Sanatlar") + adlik("ad-sag", 298, "Grup Sanatları") + bant("DÖRT SANAT"))

def oyun(id_, ic, x, w, gizli=True): return g(id_, ic, gizli=gizli, tik=True, alan=(x - w / 2, 70, w, 196))
OYN = sahne("Üç geleneksel oyun", "<rect width='400' height='300' fill='#2c3a63'/><rect y='226' width='400' height='74' fill='#6b4a2b'/>"
    + "".join(f"<rect x='{x}' y='44' width='{w}' height='224' rx='14' fill='#3e4c85' fill-opacity='.75' stroke='#9fb0ff' stroke-width='1.5'/>" for x, w in ((8, 112), (128, 128), (264, 128)))
    + oyun("o-meddah", koy(meddah(), 64, 214, 1.75), 64, 108) + oyun("o-karagoz", koy(perde(), 192, 196, 1.1), 192, 124) + oyun("o-orta", koy(ortaoyunu(), 328, 208, 1.02), 328, 124)
    + g("hayalbaz", koy(kisi(0, 0, "#e08a3a", 1.15), 192, 264) + "<path d='M184,240 L172,180 M200,240 L212,180' stroke='#e9cfa8' stroke-width='3' stroke-linecap='round'/>" )
    + lbl("l-meddah", 64, 66, ["Meddah"], 15) + lbl("l-karagoz", 192, 66, ["Karagöz"], 15) + lbl("l-orta", 328, 66, ["Orta oyunu"], 15)
    + lbl("e-kavuklu", 304, 244, ["Kavuklu"], 13, renk="#ffd166") + lbl("e-pisekar", 354, 262, ["Pişekâr"], 13, renk="#ffd166") + bant("ÜÇ OYUNU TANIYALIM"))

SUT, SAT = (152, 236, 326), (108, 164, 220)
def satir_(id_, i, ad, hucre):
    y = SAT[i]
    return g(id_, f"<rect x='10' y='{y}' width='380' height='52' rx='9' fill='#3e4c85' stroke='#9fb0ff' stroke-width='1.5'/>" + T(58, y + 31, ad, 14, SARI) + "".join("".join(T(x, y + (31 if len(h) == 1 else 23) + 17 * j, s, 13) for j, s in enumerate(h)) for x, h in zip(SUT, hucre)), tik=True)
TAB = sahne("Karşılaştırma tablosu", "<rect width='400' height='300' fill='#2c3a63'/>"
    + g("basliklar", koy(meddah(), 152, 86, .82) + koy(perde(), 236, 88, .52) + koy(ikili(), 326, 88, .95) + T(152, 102, "Meddah", 13) + T(236, 102, "Karagöz", 13) + T(326, 102, "Orta oyunu", 13), gizli=False)
    + satir_("r-oyuncu", 0, "Oyuncular", (["tek kişi"], ["gölge", "figürler"], ["canlı", "oyuncular"])) + satir_("r-yer", 1, "Yer", (["kahvehane"], ["perde"], ["boş alan"])) + satir_("r-metin", 2, "Senaryo", (["yazılı", "metin yok"],) * 3)
    + bant("ORTAK YÖN, AYRI YÖN"))

IZLE = {
    "baslik": "Ayır, adlandır, karşılaştır",
    "hap": [{"i": 1, "c": "Ölçüt değişirse {gruplar|sanatların adları} da değişir."},
            {"i": 4, "c": "Orta oyunu canlı oyuncularla, {boş alanda|perdede} oynanır."}],
    "bolumler": [
        {"baslik": "Beş sanatı ayıralım", "sahne": ATO, "adimlar": [
            {"s": "İşte beş geleneksel sanat: kilim, çini, hat, halk oyunu ve meddah. Bunları nasıl sınıflandırırız?", "vurgu": ["sira"], "isaret": "sira"},
            {"s": "İlk adım, ölçüt seçmek. Ölçüt, ayırırken neye baktığımızdır.", "isaret": "n-hat"},
            {"s": "Ölçütümüz şu olsun: İş bitince elde tutulan bir eser kalıyor mu?", "ac": ["olc"], "vurgu": ["olc"], "isaret": "olc"},
            {"s": "İkinci adım, gruplamak. Kilim, çini ve hat bir yana; halk oyunu ve meddah öbür yana.", "kapa": ["sira"], "ac": ["kutu", "g-sol", "g-sag", "l2"], "isaret": "g-sol"},
            {"s": "Üçüncü adım, gruplara ad vermek. El Sanatları ve Gösteri Sanatları diyebiliriz.", "ac": ["ad-sol", "ad-sag"], "vurgu": ["ad-sol", "ad-sag"], "isaret": "ad-sag"},
            {"s": "Akılda kalsın: Aynı gruptakiler, aynı özelliği taşır.", "isaret": "t-bas"}],
         "ozet": [1, 3, 4],
         "ara": {"sonra": 2, "soru": "İş bitince hangisinden eser kalmaz? Dokun.", "hedef": "n-halk", "dokun": ["n-kilim", "n-cini", "n-halk"]},
         "sor": {"soru": "Sınıflandırmaya başlarken ilk ne yaparız?", "secenekler": ["Gruplara ad veririz", "Neye bakacağımızı seçeriz"], "dogru": 1, "ipucu": "Üç adımın sırasını hatırla."}},
        {"baslik": "Meddah neden yer değiştirdi?", "sahne": DEG, "adimlar": [
            {"s": "Bu kez dört sanat var. Elde eser kalıyor mu diye bakınca hat bir yanda, ötekiler öbür yanda.", "vurgu": ["n-hat"], "isaret": "n-hat"},
            {"s": "Şimdi ölçütü değiştirelim: Bu sanatı tek kişi mi yapar, yoksa bir grup mu?", "kapa": ["olc1", "e1"], "ac": ["olc2", "e2"], "vurgu": ["olc2"], "isaret": "olc2"},
            {"s": "Meddah tek başına oynar. Öyleyse hattın yanına geçer.", "yol": {"n": "n-meddah", "p": ["y-gec"]}, "isaret": "n-hat"},
            {"s": "Halk oyununu ve orta oyununu bir grup oynar. Onlar yerinde kalır.", "vurgu": ["n-halk", "n-orta"], "isaret": "n-halk"},
            {"s": "Grupların adlarını da yenileriz: Tek Kişilik Sanatlar ve Grup Sanatları.", "ac": ["ad-sol", "ad-sag"], "vurgu": ["ad-sol", "ad-sag"], "isaret": "ad-sol"},
            {"s": "Akılda kalsın: Grubun adı, içindekilerin ortak özelliğini anlatır.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 1, "soru": "Bunlardan hangisi tek başına? Dokun.", "hedef": "n-meddah", "dokun": ["n-meddah", "n-halk", "n-orta"]},
         "sor": {"soru": "Gruplar neden değişti?", "secenekler": ["Başka bir ölçüte baktığımız için", "Yeni bir sanat eklediğimiz için"], "dogru": 0, "ipucu": "Meddah yer değiştirmeden hemen önce ne yaptık, hatırla."}},
        {"baslik": "Üç oyunu tanıyalım", "sahne": OYN, "adimlar": [
            {"s": "Geleneksel Türk tiyatrosundan üç oyunu yakından tanıyalım.", "isaret": "t-bas"},
            {"s": "Meddah tek başınadır. Taklitler yaparak, hikâyeler anlatarak halkı eğlendirir.", "ac": ["o-meddah", "l-meddah"], "vurgu": ["o-meddah"], "isaret": "o-meddah"},
            {"s": "Karagöz bir gölge oyunudur. Figürleri, hayalbaz denen sanatçı oynatır.", "ac": ["o-karagoz", "l-karagoz", "hayalbaz"], "vurgu": ["o-karagoz"], "isaret": "o-karagoz"},
            {"s": "Orta oyununda canlı oyuncular vardır. Seyirciler, oyuncuların çevresinde oturur.", "ac": ["o-orta", "l-orta"], "vurgu": ["o-orta"], "isaret": "o-orta"},
            {"s": "Karagöz'ün buradaki karşılığı Kavuklu, Hacivat'ın karşılığı Pişekâr'dır.", "ac": ["e-kavuklu", "e-pisekar"], "isaret": "o-orta"},
            {"s": "Akılda kalsın: Meddah yalnız güldürmez. Acıklı konuları da kahramanlıkları da anlatır.", "kapa": ["e-kavuklu", "e-pisekar"], "isaret": "o-meddah"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Hayalbaz hangi oyunda? Dokun.", "hedef": "o-karagoz", "dokun": ["o-meddah", "o-karagoz", "o-orta"], "gizle": ["hayalbaz"]},
         "sor": {"soru": "Seyirciler hangi oyunda çepeçevre oturur? Dokun.", "hedef": "o-orta", "ad": "Orta oyunu", "ipucu": "Oyuncularla seyircilerin yerinden söz eden cümleyi hatırla."}},
        {"baslik": "Oyunları karşılaştıralım", "sahne": TAB, "adimlar": [
            {"s": "Bu üç oyunu karşılaştıralım. Karşılaştırırken de ölçüt gerekir.", "vurgu": ["basliklar"], "isaret": "basliklar"},
            {"s": "İlk ölçüt, oyuncular. Meddah tek kişidir. Karagöz'de gölge figürler, orta oyununda canlı oyuncular vardır.", "ac": ["r-oyuncu"], "vurgu": ["r-oyuncu"], "isaret": "r-oyuncu"},
            {"s": "İkinci ölçüt, oyunun yeri. Meddahı kahvehanede, Karagöz'ü perdede, orta oyununu boş bir alanda görürüz.", "ac": ["r-yer"], "vurgu": ["r-yer"], "isaret": "r-yer"},
            {"s": "Üçüncü ölçüt, senaryo. Bu oyunlar yazılı bir metne dayanmaz.", "ac": ["r-metin"], "vurgu": ["r-metin"], "isaret": "r-metin"},
            {"s": "Orta oyununda oyuncular, sözleri o anda bulup söyler. Buna doğaçlama denir.", "isaret": "basliklar"},
            {"s": "Artık hem benzerliği hem farklılığı söyleyebiliriz.", "vurgu": ["r-oyuncu", "r-metin"], "isaret": "r-metin"},
            {"s": "Akılda kalsın: Karşılaştırırken her ölçütte aynı soruyu hepsine sorarız.", "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Üç oyun hangi satırda birbirine benziyor? Dokun.", "hedef": "r-metin", "dokun": ["r-oyuncu", "r-yer", "r-metin"]},
         "sor": {"soru": "Sözü o anda bulup söylemeye ne denir?", "secenekler": ["Taşlama", "Doğaçlama"], "dogru": 1, "ipucu": "Orta oyunundaki oyuncuların nasıl konuştuğunu hatırla."}},
    ],
    "kartlar": {
        "Sınıflandırma Adımları": {"bolum": 0, "kadar": 4, "vurgu": ["ad-sol", "ad-sag"], "klip": [1, 4]},
        "Ölçüt Değişince": {"bolum": 1, "kadar": 2, "vurgu": ["olc2"], "klip": [0, 3]},
        "Gruba Ad Vermek": {"bolum": 1, "kadar": 4, "vurgu": ["ad-sol", "ad-sag"], "klip": [2, 5]},
        "Meddah": {"bolum": 2, "kadar": 1, "vurgu": ["o-meddah"], "klip": [0, 1]},
        "Karagöz": {"bolum": 2, "kadar": 2, "vurgu": ["o-karagoz"], "klip": [1, 2]},
        "Orta Oyunu": {"bolum": 2, "kadar": 4, "vurgu": ["o-orta"], "klip": [3, 4]},
        "Ortak ve Ayrı Yönler": {"bolum": 3, "kadar": 5, "vurgu": ["r-metin"], "klip": [1, 5]},
    },
}
