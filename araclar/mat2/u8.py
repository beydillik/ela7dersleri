"""Matematik 2. dönem 8. tema (cebir) konu dosyaları (u8k1–u8k8; 27–28 Aralık 2026).
Kullanım: python3 -I araclar/mat2/u8.py  → public/mat2/konular/u8k*.json; ardından kendiliğinden izle/uret.py (u8k2, u8k3, u8k6, u8k7) ve hizli/uret.py (u8k1, u8k4, u8k5, u8k8) çalışır.
Konu JSON'unu elle düzenleme; burada düzelt. Kitap: s. 95–130. Kitaptaki sayılar kullanılınca sayfa yazılı, öteki örnekler bizimdir (cevap anahtarı PDF'te yok).
Yazım: harfli cevap tuş takımıyla yazılamaz, seçmeli olur; "m" harfi değişken yapılmaz ("3 m" metre okunur); s. 97'deki +3ab örneği hatalı, kullanılmaz. Sesli okuma: defter.js cebirSay."""
import json, os, re, runpy, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
globals().update({k: v for k, v in runpy.run_path(f"{K}/araclar/izle/mat2/_cebir.py").items() if not k.startswith("__")})
RENK = ["#1d8f80", "#2364c7", "#d9661f", "#c2255c", "#2f9e44", "#7048c8", "#b7791f"]
yz = lambda x, y, t, r=SARI, s=14, h="middle": yazi(None, x, y, t, r, s, "", h)
ok_ = lambda x1, y1, x2, y2, dy, r=SARI: yayok(x1, y1, x2, y2, 0, dy, r, 2.8, 7)

# ---------- kart çizimleri (120×120) ----------
KART = {
 "Değişken": kart(yz(60, 58, "2x + 3y", ACIK, 24), f"<circle cx='40' cy='51' r='12' fill='none' stroke='{SARI}' stroke-width='3'/><circle cx='99' cy='52' r='12' fill='none' stroke='{SARI}' stroke-width='3'/>", yz(60, 100, "harfler", SARI, 16)),
 "Terim": kart(karo(10, 40, 30, "2a", MAV, 32, 16), karo(45, 40, 30, "+5b", TUR, 32, 14), karo(80, 40, 30, "−7", YES, 32, 16), yz(60, 100, "3 terim", SARI, 16)),
 "Katsayı": kart(parca(32, 64, [("7", SARI, 26), ("k", ACIK, 26)], 40), yz(60, 100, "7 · k", ACIK, 17)),
 "Gizli 1": kart(yz(60, 48, "a = 1a", ACIK, 26), yz(60, 86, "−a = −1a", TUR, 24)),
 "Sabit Terim": kart(yz(60, 48, "180 + 30n", ACIK, 21), f"<path d='M14,56 h38' stroke='{SARI}' stroke-width='4' stroke-linecap='round'/>", yz(60, 92, "180 hiç değişmez", SARI, 12)),
 "Benzer Terim": kart(karo(16, 24, 40, "3a", MAV, 32), karo(64, 24, 40, "−5a", MAV, 32), karo(16, 66, 40, "3b", TUR, 32), karo(64, 66, 40, "a²", PEM if "PEM" in globals() else "#f783ac", 32)),
 "Benzerleri Topla, Çıkar": kart(yz(60, 48, "4x + 3x", ACIK, 24), yz(60, 86, "= 7x", SARI, 28)),
 "Farklı Harfler Birleşmez": kart(karo(20, 28, 36, "4a", MAV, 34), karo(64, 28, 36, "5b", TUR, 34), yz(60, 96, "4a + 5b kalır", SARI, 14)),
 "En Sade Hâl": kart(yz(60, 40, "7k − 2n − k", ACIK, 18), yz(60, 62, "↓", SOLUK, 18), yz(60, 92, "6k − 2n", SARI, 24)),
 "Toplamanın Özellikleri": kart(yz(60, 38, "a + b = b + a", ACIK, 16), yz(60, 68, "a + 0 = a", MAV, 17), yz(60, 100, "toplam aynı", SARI, 14)),
 "Çıkarmak, Tersini Eklemek": kart(yz(60, 48, "a − (−b)", ACIK, 23), yz(60, 86, "= a + b", SARI, 24)),
 "Parantezi Çıkarma": kart(yz(60, 48, "5 − (x + 1)", ACIK, 20), yz(60, 86, "5 − x − 1", SARI, 21)),
 "Katsayıyla Çarpma": kart(yz(60, 48, "2x · 5", ACIK, 26), yz(60, 88, "= 10x", SARI, 28)),
 "Dağılma Özelliği": kart(yz(60, 58, "a · (b + c)", ACIK, 20), ok_(20, 40, 56, 40, -18), ok_(20, 40, 88, 40, -34), yz(60, 98, "ab + ac", SARI, 20)),
 "Çıkarmada Dağılma": kart(yz(60, 48, "7(k − 4)", ACIK, 23), yz(60, 88, "7k − 28", SARI, 23)),
 "İki Yol, Aynı Sonuç": kart(karo(14, 24, 92, "(100 + 50) · n", MAV, 28, 12), karo(14, 62, 92, "100n + 50n", TUR, 28, 13), yz(60, 109, "= 150n", SARI, 14)),
 "Eksiyi Dağıtma": kart(yz(60, 48, "−(x − 1)", ACIK, 24), yz(60, 88, "−x + 1", SARI, 25)),
 "Ortak Çarpanı Bulma": kart(yz(60, 46, "6x + 9", ACIK, 24), yz(60, 72, "3·2x + 3·3", TUR, 17), yz(60, 102, "ortak: 3", SARI, 17)),
 "Paranteze Alma": kart(yz(60, 48, "4a + 4b", ACIK, 23), yz(60, 88, "4(a + b)", SARI, 25)),
 "Dağıtarak Kontrol Et": kart(yz(60, 40, "3(a + 4)", ACIK, 21), yz(60, 66, "↓ ↑", YES, 20), yz(60, 96, "3a + 12", ACIK, 21)),
 "Eksi Ortak Çarpan": kart(yz(60, 48, "−6a − 12b", ACIK, 20), yz(60, 88, "−6(a + 2b)", SARI, 20)),
 "İşlem Önceliği": kart(karo(14, 10, 92, "1. parantez", MAV, 22, 13), karo(14, 36, 92, "2. üs", "#c3a6ff", 22, 13), karo(14, 62, 92, "3. çarp, böl", TUR, 22, 13), karo(14, 88, 92, "4. topla, çıkar", YES, 22, 12)),
 "Denk mi? Sayı Dene": kart(yz(60, 38, "a = 2 yaz", SARI, 17), yz(60, 68, "3(a+1) → 9", ACIK, 16), yz(60, 94, "3a+3 → 9", ACIK, 16)),
}
# ---------- soru çizimleri (300×180) ----------
SV = {
 "kart4": gorsel("Dört kartta 6p, eksi p, 0,5p ve 6p kare yazıyor", *[karo(18 + i * 68, 62, 60, t, MAV, 54, 21) for i, t in enumerate(("6p", "−p", "0,5p", "6p²"))]),
 "tabela": gorsel("Taksi tabelası: açılış 45 TL, her kilometre 30 TL", f"<rect x='46' y='24' width='208' height='124' rx='12' fill='{SARI}'/>", yazi(None, 150, 54, "TAKSİ", KOYU, 22), yazi(None, 150, 92, "Açılış: 45 TL", KOYU, 22), yazi(None, 150, 126, "1 km: 30 TL", KOYU, 22)),
 "ucgen": gorsel("Kenarları x, x ve 5 olan üçgen", f"<polygon points='150,24 70,140 230,140' fill='{MAV}' fill-opacity='.25' stroke='{ACIK}' stroke-width='4' stroke-linejoin='round'/>", yazi(None, 92, 84, "x", MAV, 24), yazi(None, 208, 84, "x", MAV, 24), yazi(None, 150, 168, "5", TUR, 24)),
 "dikd": gorsel("Kısa kenarı 6, uzun kenarı y artı 2 olan dikdörtgen; y ve 2 olarak ikiye ayrılmış", f"<rect x='70' y='48' width='130' height='90' fill='{MAV}' stroke='{KOYU}' stroke-width='2'/><rect x='200' y='48' width='50' height='90' fill='{TUR}' stroke='{KOYU}' stroke-width='2'/>", yazi(None, 135, 38, "y", MAV, 22), yazi(None, 225, 38, "2", TUR, 22), yazi(None, 48, 100, "6", ACIK, 24)),
}
S = lambda soru, sec, dogru, ipucu, acik, kav=None, **k: {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k}
N = lambda soru, cevap, ipucu, acik, adim, kav=None, **k: {"soru": soru, "cevap": str(cevap), "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k, "yardim": {"adimlar": adim}}
def KV(ad, aciklama, ek, akilda, soru, cozum=None): return {"ad": ad, "aciklama": aciklama, "ek": ek, "akilda": akilda, **({"cozum": cozum} if cozum else {}), "soru": soru}
CZ = lambda baslik, problem, adimlar, sonuc: {"baslik": baslik, "problem": problem, "adimlar": [{"metin": m, "islem": i} for m, i in adimlar], "sonuc": sonuc}

KONU = {}
KONU["u8k1"] = {"giris": "2x + 3y − 5 gibi yazılara cebirsel ifade denir. İçinde sayılar ve harfler var. Bu konuda her parçanın adını öğreneceğiz. Sonraki konularda hep bu adları kullanacağız.",
 "kavramlar": [
  KV("Değişken", "Bilinmeyen bir niceliği göstermek için kullandığımız harfe değişken denir.", "2x + 3y − 5 ifadesinde iki değişken var: x ve y. (s. 96)", "Harf",
     N("4a + 7b − 1 ifadesinde kaç farklı değişken vardır?", 2, "Yalnız harflere bak.", "Değişkenler a ve b: 2 tane. (s. 96)", ["İfadedeki harfleri parmağınla göster.", "Aynı harfi iki kez sayma."])),
  KV("Terim", "Cebirsel ifadede + ya da − işaretiyle birbirinden ayrılan her parçaya terim denir. Terimi önündeki işaretle birlikte alırız.", "−3ab + 2a − 5 ifadesinin üç terimi var: −3ab, 2a ve −5. (s. 96)", "İşaretiyle bir parça",
     S("6x − 4y + 9 ifadesinin terimleri hangileridir?", ["6x, 4y ve 9", "x ve y", "6x, −4y ve 9"], 2, "İlk parça 6x. İkinci parça hangi işaretle başlıyor?", "4y'nin önünde eksi var, terim −4y'dir. (s. 96)")),
  KV("Katsayı", "Bir terimde harfle çarpım durumunda olan sayıya katsayı denir. İşareti de katsayıya aittir.", "2a, 2 · a demektir: Katsayısı 2. −3ab teriminin katsayısı −3'tür. (s. 96)", "Harfin önündeki sayı",
     S("−8y teriminin katsayısı kaçtır?", ["−8", "8", "y"], 0, "Bu terimi çarpma işlemi olarak yaz. y hangi sayıyla çarpılıyor?", "−8y, −8 · y demektir. Katsayı −8. (s. 96)")),
  KV("Gizli 1", "Harfin önünde sayı yoksa katsayı 1'dir. Harfin önünde yalnız eksi varsa katsayı −1'dir.", "−e + 6f − 10 ifadesinde −e'nin katsayısı −1, 6f'nin katsayısı 6'dır. (s. 96)", "a = 1a, −a = −1a",
     N("k teriminin katsayısı kaçtır?", 1, "Bir tane k var. Bunu çarpma ile nasıl yazarsın?", "k = 1 · k. Katsayı 1'dir. (s. 96)", ["Burada kaç tane k var?", "5k için katsayı 5. Tek k için ne olur?"])),
  KV("Sabit Terim", "Harf içermeyen terime sabit terim denir. Harfin değeri değişse de o hep aynı kalır. Sabit terim de katsayılardan biri sayılır.", "İnternet ücreti 180 + 30 · n TL. n, ek kullanılan GB. 180 TL hiç ek kullanmasan da ödenir. (s. 95, 96)", "Harfsiz terim",
     S("12 − 5x ifadesinin sabit terimi hangisidir?", ["−5", "12", "5x"], 1, "Hangi parçada harf yok?", "12'de harf yoktur. Sabit terim 12'dir. (s. 96)")),
  KV("Benzer Terim", "Harfleri ve harflerinin üsleri aynı olan terimlere benzer terim denir. Katsayıları farklı olabilir.", "3a ile −5a benzer terimdir. 7k ile 7k² benzer değildir, çünkü üsleri farklıdır. (s. 97)", "Aynı harf, aynı üs",
     S("Hangisi 4x ile benzer terimdir?", ["4y", "4x²", "−9x"], 2, "Sayılara değil, harflere ve üslere bak.", "−9x'in harfi de üssü de 4x ile aynı. (s. 97)"),
     CZ("Parçalara ayır", "5a − 2b + a − 7 ifadesini inceleyelim.", [("Terimleri işaretleriyle yaz.", "5a, −2b, a, −7"), ("Katsayıları yaz.", "5, −2, 1, −7"), ("Benzer terimleri bul.", "5a ile a"), ("Harfsiz terimi bul.", "−7")], "4 terim var. 5a ile a benzer. Sabit terim −7.")),
 ],
 "akildaKalsin": ["Cebirsel ifadedeki harflere değişken denir.", "+ ve − ile ayrılan her parçaya terim denir.", "Harfin önündeki sayı, işaretiyle birlikte katsayıdır.", "Harf tek başınaysa katsayısı 1'dir.", "Harf içermeyen terime sabit terim denir.", "Harfi ve üssü aynı olan terimler benzerdir."],
 "sorular": [
  S("Görseldeki taksinin n kilometrelik ücreti 45 + 30n TL. İfadedeki 45 neyi gösterir?", ["Yol uzasa da değişmeyen ücreti", "Her kilometrenin ücretini", "Gidilen kilometreyi"], 0, "Taksi hiç gitmese ne ödenir?", "45, n değişse de aynı kalan sabit terimdir. (s. 95, 96)", "Sabit Terim", svg=SV["tabela"]),
  N("Bir fidanın boyu t ay sonra 20 + 3t santimetre oluyor. Fidan her ay kaç santimetre uzuyor?", 3, "t bir artınca hangi parça büyür?", "Uzama t'nin katsayısı kadardır: 3 cm. (s. 95, 96)", ["t yerine 0, sonra 1 yaz.", "İki sonuç arasındaki farka bak."], "Katsayı", birim="cm"),
  S("−x + 6 ifadesinde x'li terimin katsayısı kaçtır?", ["1", "−1", "6"], 1, "x'in önünde sayı görünmüyor ama bir işaret var.", "−x = −1 · x. Katsayı −1'dir. (s. 96)", "Gizli 1"),
  N("2a − 5b + 8c − 1 ifadesi kaç terimden oluşur?", 4, "İşaretlerden bölerek say.", "2a, −5b, 8c ve −1: 4 terim. (s. 96)", ["İlk parça 2a. Sonra hangi işaret geliyor?", "Harfsiz parçayı da saydın mı?"], "Terim"),
  S("Görseldeki dört karttan üçü birbirine benzer terim. Benzer olmayan hangisidir?", ["−p", "0,5p", "6p²"], 2, "Dört kartta da p var. Peki üsleri nasıl?", "6p² teriminde p'nin üssü 2, ötekilerde 1'dir. (s. 97)", "Benzer Terim", svg=SV["kart4"]),
  S("Mert “7x ile 7y benzer terimdir, çünkü ikisinde de 7 var.” dedi. Neyi karıştırdı?", ["Benzerlik için katsayıya değil, harfe bakılır.", "7 çift sayı değildir.", "Benzer terimlerin katsayıları farklı olmalıdır."], 0, "Benzer terimlerde neyin aynı olması gerekiyordu?", "x ile y farklı harflerdir. Katsayının aynı olması yetmez. (s. 97)", "Benzer Terim"),
  N("Görseldeki üçgenin çevresi x + x + 5. Bu ifadede kaç farklı değişken vardır?", 1, "Farklı harfleri sayıyorsun, terimleri değil.", "Yalnız x var: 1 değişken. (s. 97)", ["Kenarlarda hangi harf yazıyor?", "İki kenarda aynı harf mi var, farklı mı?"], "Değişken", svg=SV["ucgen"]),
  S("Hangi ifadede sabit terim yoktur?", ["3x − 2", "7 − y", "5a + 4b"], 2, "Her ifadede harfsiz bir parça ara.", "5a + 4b ifadesinin iki terimi de harflidir. (s. 96)", "Sabit Terim"),
 ]}
KONU["u8k2"] = {"giris": "Bir pakette x kilogram mama var. 4 paket ile 3 paket, 7 paket eder. Yani 4x + 3x = 7x. Harfli terimleri böyle toplayıp çıkaracağız.",
 "kavramlar": [
  KV("Benzerleri Topla, Çıkar", "Benzer terimleri toplarken ya da çıkarırken katsayılarla işlem yaparız. Harfi aynen yazarız.", "4 paket ve 3 paket mama: 4x + 3x = 7x. 20 paketten 14'ü verilince 20x − 14x = 6x kalır. (s. 98, 99)", "Sayılar toplanır, harf kalır",
     S("8y + 2y kaçtır?", ["10y", "10", "10y²"], 0, "Paketleri sayınca üstündeki harfe ne olmuştu?", "8 + 2 = 10, harf aynen kalır: 10y. (s. 99)")),
  KV("Farklı Harfler Birleşmez", "Benzer olmayan terimler tek terimde birleşmez. Onları yan yana, aynen yazarız.", "3a + 5b + a işleminin sonucu 4a + 5b'dir. 4a ile 5b'yi birleştirip 9ab yazamayız. (s. 99)", "Farklı harf aynen kalır",
     S("6x + 2y ifadesi için hangisi doğrudur?", ["8xy olur.", "8x olur.", "Böyle kalır, daha kısa yazılamaz."], 2, "x ile y benzer terim mi?", "6x ile 2y benzer değildir, birleşmez. (s. 99)")),
  KV("En Sade Hâl", "Bir ifadede birleşecek benzer terim kalmadıysa ifade en sade hâldedir. Önce benzerleri bul, yan yana getir, sonra işlemi yap.", "Tek başına duran a, 1a demektir. 9k − k − 4k = 4k eder. (s. 99)", "Bul, topla, sadeleş",
     S("5a + 3 + 2a ifadesinin en sade hâli hangisidir?", ["10a", "7a + 3", "7a + 3a"], 1, "Hangi iki terimde aynı harf var?", "5a + 2a = 7a. Sabit terim 3 aynen kalır. (s. 99)"),
     CZ("Adım adım sadeleştir", "7k − 2n − k ifadesini en sade hâle getirelim.", [("Benzer terimleri bul.", "7k ile −k"), ("Yan yana getir.", "7k − k − 2n"), ("Katsayılarla işlem yap.", "7 − 1 = 6"), ("Harfi yaz, ötekini ekle.", "6k − 2n")], "En sade hâli 6k − 2n.")),
  KV("Toplamanın Özellikleri", "Toplanan terimlerin yerini ya da gruplarını değiştirince toplam değişmez. Bir terime 0 ekleyince de terim aynı kalır.", "a + b = b + a (değişme). (a + b) + c = a + (b + c) (birleşme). a + 0 = a (etkisiz eleman). (s. 102)", "Yer değişir, toplam değişmez",
     S("“3x + 5y = 5y + 3x” eşitliğinde ne değişti?", ["Toplam", "Terimlerin yeri", "Katsayılar"], 1, "Eşitliğin iki yanındaki terimleri karşılaştır.", "Terimler yer değiştirdi, toplam aynı kaldı: değişme özelliği. (s. 102)")),
  KV("Çıkarmak, Tersini Eklemek", "Bir terimi çıkarmak, o terimin ters işaretlisini eklemek demektir.", "a − b = a + (−b) ve a − (−b) = a + b. Eksi b'yi çıkarınca artı b gelir. (s. 100)", "Çıkarma: tersini ekle",
     S("6a − (−4a) kaçtır?", ["2a", "−10a", "10a"], 2, "Çıkarılan terimin ters işaretlisi nedir?", "6a − (−4a) = 6a + 4a = 10a. (s. 100)")),
  KV("Parantezi Çıkarma", "Bir parantezi çıkarırken içindeki her terimi çıkarırız. Yani her terimin işareti değişir.", "3x + 2 metre kumaşın x + 1 metresi kullanılırsa: (3x + 2) − (x + 1) = 3x + 2 − x − 1 = 2x + 1. (s. 100)", "İçerideki hepsi çıkar",
     S("(4a + 5) − (a + 2) işleminde parantezler nasıl açılır?", ["4a + 5 − a + 2", "4a + 5 − a − 2", "4a + 5 + a + 2"], 1, "Çıkarılan parantezde kaç terim var?", "a da 2 de çıkar: 4a + 5 − a − 2. (s. 100)")),
 ],
 "akildaKalsin": ["Benzer terimlerde katsayılarla işlem yap, harfi aynen yaz.", "Benzer terimler birleşir, ötekiler aynen yazılır.", "Tek başına duran a, 1a demektir.", "Terimlerin yeri değişince toplam değişmez.", "Bir terimi çıkarmak, onun ters işaretlisini eklemektir.", "Parantez çıkarılırken içindeki her terimin işareti değişir."],
 "sorular": [
  S("Manavda bir paket meyve x lira. Sabah 5 paket, öğleden sonra 9 paket satıldı. Toplam kaç lira kazanıldı?", ["14", "45x", "14x"], 2, "Aynı harfli iki terimi birleştiriyorsun.", "5x + 9x = 14x. (s. 99)", "Benzerleri Topla, Çıkar"),
  S("3t − 7t kaçtır?", ["−4t", "4t", "−4"], 0, "Önce harfsiz düşün: 3 − 7 kaç eder?", "3 − 7 = −4, harf aynen kalır: −4t. (s. 99)", "Benzerleri Topla, Çıkar"),
  S("Görseldeki üçgenin çevresini gösteren en sade ifade hangisidir?", ["7x", "x² + 5", "2x + 5"], 2, "Üç kenarı topla. Hangileri benzer?", "x + x + 5 = 2x + 5. (s. 97, 99)", "En Sade Hâl", svg=SV["ucgen"]),
  S("Selin 2a + 3b için “5ab” yazdı. Doğrusu hangisidir?", ["5a", "2a + 3b", "6ab"], 1, "a ile b aynı harf mi?", "a ile b benzer değildir. İfade zaten en sade hâlindedir. (s. 99)", "Farklı Harfler Birleşmez"),
  N("10k − k − 3k ifadesi en sade hâle getirilince k'nin katsayısı kaç olur?", 6, "Ortadaki k'nin katsayısı görünmüyor ama var.", "10 − 1 − 3 = 6, yani 6k. (s. 99)", ["Üç katsayıyı sırayla yaz.", "Soldan sağa çıkar."], "En Sade Hâl"),
  S("Bir sporcu ilk gün önce a, sonra b kalori aldı. Ertesi gün önce b, sonra a kalori aldı. Günlük toplamları karşılaştır. Hangisi doğru?", ["İki günün toplamı eşittir.", "İlk günün toplamı daha fazladır.", "İkinci günün toplamı daha fazladır."], 0, "Terimlerin yeri değişince toplam değişir mi?", "a + b = b + a: değişme özelliği. (s. 101, 102)", "Toplamanın Özellikleri"),
  S("“4 − q” ile aynı olan hangisidir?", ["4 + q", "4 + (−q)", "q − 4"], 1, "Çıkarmayı toplamaya çevir. Ne değişir?", "q'yu çıkarmak, −q eklemektir: 4 + (−q). (s. 100, 108)", "Çıkarmak, Tersini Eklemek"),
  S("Bir rafta 5x + 1 kitap vardı. 2x + 3 kitap ödünç verildi. Geriye kaç kitap kaldı?", ["3x − 2", "3x + 4", "7x + 4"], 0, "Verilen kitapların iki terimi de raftan gider.", "(5x + 1) − (2x + 3) = 5x + 1 − 2x − 3 = 3x − 2. (s. 100)", "Parantezi Çıkarma"),
 ]}
KONU["u8k3"] = {"giris": "5 koli süt aldık, her kolide 2x litre süt var. Toplam kaç litre? Harfli ifadeleri sayıyla çarpmayı ve parantezi açmayı öğreneceğiz.",
 "kavramlar": [
  KV("Katsayıyla Çarpma", "Bir terimi sayıyla çarparken katsayı ile sayıyı çarparız. Harfi aynen yazarız.", "2x · 5 = 2 · 5 · x = 10x. (s. 103)", "Sayılar çarpılır, harf kalır",
     S("6y · 3 kaçtır?", ["9y", "18", "18y"], 2, "3 tane 6y'yi yan yana düşün.", "6 · 3 = 18, harf aynen kalır: 18y. (s. 103)")),
  KV("Dağılma Özelliği", "Parantezin dışındaki sayı, içerideki her terimle ayrı ayrı çarpılır. Sonra çarpımlar toplanır.", "a · (b + c) = a · b + a · c. Buna göre 4(a + 3) = 4a + 12. (s. 105)", "Dıştaki herkese dağılır",
     S("3(x + 5) hangisine eşittir?", ["3x + 15", "3x + 5", "x + 15"], 0, "3, içerideki kaç terimle çarpılır?", "3 · x = 3x ve 3 · 5 = 15. (s. 105)")),
  KV("Çıkarmada Dağılma", "Çarpma, çıkarma üzerine de dağılır. İçerideki eksi işareti yerinde kalır.", "a · (b − c) = a · b − a · c. Buna göre 7(k − 4) = 7k − 28. (s. 105)", "Eksi yerinde kalır",
     S("2(p − 6) hangisine eşittir?", ["2p − 6", "2p − 12", "2p + 12"], 1, "İçeride kaç terim var? Aradaki işaret ne?", "2 · p = 2p, 2 · 6 = 12: 2p − 12. (s. 105)")),
  KV("İki Yol, Aynı Sonuç", "Bir durumu iki yolla yazabiliriz: önce toplayıp sonra çarparız ya da ayrı ayrı çarpıp toplarız. Sonuç aynı çıkar.", "Bisiklet 100, kask 50 TL. n kişi (100 + 50) · n ya da 100n + 50n öder. İkisi de 150n TL. (s. 104)", "Yol farklı, sonuç aynı",
     N("Bir defter 20 TL, bir kalem 10 TL. k öğrencinin her birine bir defter ve bir kalem alınıyor. Toplam ücret ? · k TL. Soru işareti yerine kaç gelir?", 30, "Bir öğrenci için ne kadar ödenir?", "(20 + 10) · k = 30k ya da 20k + 10k = 30k. (s. 104)", ["Önce bir öğrencinin defteri ve kalemini düşün.", "Bu ücret k kez ödenecek."])),
  KV("Eksiyi Dağıtma", "Parantezin önünde yalnız eksi varsa parantez −1 ile çarpılır. İçerideki her terimin işareti değişir.", "2x − (x − 1) = 2x − x + 1 = x + 1. Çünkü −1 · (−1) = +1 olur. (s. 105)", "İçerideki işaretler değişir",
     S("−(a − 6) hangisine eşittir?", ["−a + 6", "−a − 6", "a − 6"], 0, "Parantezin önündeki eksi hangi sayıyla çarpmak demekti?", "−1 · a = −a ve −1 · (−6) = +6. (s. 105)"),
     CZ("Eksi sayıyı dağıt", "−2(6 − x) işlemini yapalım.", [("−2 ile ilk terimi çarp.", "−2 · 6 = −12"), ("−2 ile ikinci terimi çarp.", "−2 · (−x) = +2x"), ("İkisini yan yana yaz.", "−12 + 2x")], "−2(6 − x) = −12 + 2x.")),
 ],
 "akildaKalsin": ["Bir terimi sayıyla çarparken katsayıyı çarp, harfi aynen yaz.", "Dıştaki sayı, içerideki her terimle çarpılır.", "Çıkarmada dağıtırken aradaki eksi yerinde kalır.", "Önce toplayıp çarpmak ile ayrı ayrı çarpıp toplamak aynı sonucu verir.", "Parantezin önünde eksi varsa içerideki her terimin işareti değişir."],
 "sorular": [
  S("Görseldeki dikdörtgenin alanını gösteren ifade hangisidir?", ["6y + 2", "8y", "6y + 12"], 2, "Mavi ve turuncu parçanın alanını ayrı ayrı bul.", "6 · y = 6y ve 6 · 2 = 12: 6y + 12. (s. 105)", "Dağılma Özelliği", svg=SV["dikd"]),
  S("Bir karenin bir kenarı 3x birim. Çevresi hangisidir?", ["12x", "7x", "12"], 0, "Karenin kaç eş kenarı var?", "4 · 3x = 12x birim. (s. 103)", "Katsayıyla Çarpma"),
  S("Arda 5(n + 4) için “5n + 4” yazdı. Neyi unuttu?", ["5'i n ile çarpmayı", "n ile 4'ü toplamayı", "5'i 4 ile de çarpmayı"], 2, "Dıştaki sayının içeride çarpmadığı bir terim var mı?", "5, iki terimle de çarpılır: 5n + 20. (s. 105)", "Dağılma Özelliği"),
  N("9(y − 3) = 9y − ? eşitliğinde soru işareti yerine kaç gelir?", 27, "Dıştaki 9, içerideki 3'e de uğrar.", "9 · 3 = 27: 9y − 27. (s. 105)", ["9, y ile çarpıldı. Başka hangi sayıyla çarpılacak?", "9 tane 3'ü düşün."], "Çıkarmada Dağılma"),
  S("8x · [[1/2]] kaçtır?", ["16x", "4x", "4"], 1, "8 tane x'in yarısını al.", "8 · [[1/2]] = 4, harf aynen kalır: 4x. (s. 103)", "Katsayıyla Çarpma"),
  S("Sinema bileti 90 TL, mısır 60 TL. Herkes bir bilet ve bir mısır alıyor. Kişi başı 20 TL indirim var. n kişinin ödeyeceği ücret hangisidir?", ["130n", "150n − 20", "170n"], 0, "Önce bir kişinin indirimden sonra ne ödediğini bul.", "(90 + 60 − 20) · n = 130n. Ayrı ayrı: 90n + 60n − 20n = 130n. (s. 104)", "İki Yol, Aynı Sonuç"),
  S("5a − (2a − 3) işleminin sonucu hangisidir?", ["3a − 3", "3a + 3", "7a − 3"], 1, "Parantez açılınca hangi işaretler değişir?", "5a − 2a + 3 = 3a + 3. (s. 105)", "Eksiyi Dağıtma"),
  S("−3(x + 2) hangisine eşittir?", ["−3x + 6", "−3x + 2", "−3x − 6"], 2, "Eksi 3, artı 2 ile çarpılınca sonucun işareti ne olur?", "−3 · x = −3x ve −3 · 2 = −6. (s. 105)", "Eksiyi Dağıtma"),
 ]}
KONU["u8k4"] = {"giris": "Geçen konuda parantezi açtık: 4(a + b) = 4a + 4b. Şimdi tersini yapacağız: 4a + 4b'yi yeniden paranteze alacağız. Sonra da işlem sırasını harflerle kullanacağız.",
 "kavramlar": [
  KV("Ortak Çarpanı Bulma", "Terimlerin hepsinde bulunan çarpana ortak çarpan deriz. Bizim örneklerimizde bu bir sayı olacak. Hepsini bölen en büyük sayıyı seçeriz.", "6x + 9 ifadesinde 6 da 9 da 3'e bölünür: 3 · 2x + 3 · 3. Ortak çarpan 3'tür.", "Hepsini bölen sayı",
     N("8a + 12 ifadesinde 8 ile 12'yi birlikte bölen en büyük sayı kaçtır?", 4, "2'yi dene. Daha büyüğü de olur mu?", "8 = 4 · 2 ve 12 = 4 · 3. En büyük ortak çarpan 4. (s. 106)", ["8'i bölen sayılar: 1, 2, 4, 8.", "Bunlardan hangileri 12'yi de böler?"])),
  KV("Paranteze Alma", "Ortak çarpanı parantezin dışına yazarız. İçeriye her terimden kalanı yazarız. Buna ortak çarpan parantezine alma denir.", "a · b + a · c = a · (b + c). Buna göre 4a + 4b = 4(a + b). (s. 106)", "Ortak dışarı, kalan içeri",
     S("5x + 5y hangisine eşittir?", ["10xy", "5(x + y)", "5x(y)"], 1, "İki terimde de olan sayıyı dışarı al. İçeride ne kalır?", "Ortak çarpan 5 dışarıda, x + y içeride. (s. 106)"),
     CZ("Paranteze al", "6x + 9 ifadesini ortak çarpan parantezine alalım.", [("İkisini de bölen en büyük sayıyı bul.", "3"), ("Her terimi 3 ile bölüp kalanı yaz.", "6x ÷ 3 = 2x ve 9 ÷ 3 = 3"), ("3'ü dışarı, kalanları içeri yaz.", "3(2x + 3)")], "6x + 9 = 3(2x + 3).")),
  KV("Dağıtarak Kontrol Et", "Paranteze almak, dağıtmanın tersidir. Bulduğun sonucu dağıt. İlk ifade geri geliyorsa doğrudur.", "3(a + 4) yazdıysan dağıt: 3a + 12. (s. 105, 106)", "Dağıt, ilk ifadeye dön",
     S("6a + 24 için hangisi doğru parantezdir? Dağıtarak dene.", ["6(a + 24)", "6(a + 18)", "6(a + 4)"], 2, "Her şıkta 6'yı içeriye dağıt.", "6 · a = 6a ve 6 · 4 = 24. (s. 105, 106)")),
  KV("Eksi Ortak Çarpan", "Bütün terimler eksiyse eksi sayıyı da ortak çarpan yapabiliriz. O zaman içerideki işaretler artı olur.", "−6a − 12b = −6(a + 2b). Kontrol: −6 · 2b = −12b. (s. 106)", "Eksi dışarı, artı içeri",
     S("−3x − 15 hangisine eşittir?", ["−3(x + 5)", "−3(x − 5)", "3(x + 5)"], 0, "−3'ü içeri dağıtınca eksi 15 çıkmalı.", "−3 · x = −3x ve −3 · 5 = −15. (s. 106)")),
  KV("İşlem Önceliği", "Harfli ifadelerde de sıra aynıdır: önce parantezin içi, sonra üs, sonra çarpma ve bölme, en son toplama ve çıkarma.", "4 + 3 · (7a − 2a · 3) işleminde önce içerideki çarpma: 7a − 6a = a. Sonra 3 · a = 3a. Sonuç 4 + 3a. (s. 107)", "Parantez, üs, çarp-böl, topla-çıkar",
     S("5 + 2 · 4x işleminin sonucu hangisidir?", ["28x", "5 + 8x", "13x"], 1, "Toplama mı önce yapılır, çarpma mı?", "Önce çarpma yapılır: 2 · 4x = 8x. Sabit terim 5 ile 8x benzer değildir. Sonuç 5 + 8x kalır. (s. 107)")),
  KV("Denk mi? Sayı Dene", "Denk ifadeler, harfin yerine hangi sayıyı yazarsan yaz aynı sonucu verir. Bir sayıda farklı çıkarsa denk değildir. Bir sayıda aynı çıkması ise yetmez.", "2(2a − b) − b = 4a − 2b − b = 4a − 3b. İkisi denktir. a = 2, b = 1 yazınca ikisi de 5 eder. (s. 107)", "Harfe sayı yaz, karşılaştır",
     N("x = 3 için 2(x + 1) kaç eder?", 8, "x'in yerine 3 yaz. Önce hangi işlem yapılır?", "2 · (3 + 1) = 2 · 4 = 8. (s. 107)", ["Parantezin içinde 3 + 1 var.", "Çıkan sayıyı 2 ile çarp."])),
 ],
 "akildaKalsin": ["Ortak çarpan, terimlerin hepsinde bulunan çarpandır.", "Ortak çarpanı parantezin dışına yaz.", "Kontrol için parantezi dağıt, ilk ifade geri gelmeli.", "Bütün terimler eksiyse eksi sayıyı dışarı alabilirsin.", "Çarpma ve bölme, toplama ve çıkarmadan önce yapılır.", "Denk ifadeler her sayı için aynı sonucu verir."],
 "sorular": [
  N("10x + 25 = 5(2x + ?) eşitliğinde soru işareti yerine kaç gelir?", 5, "Dıştaki 5 ile hangi sayının çarpımı 25'tir?", "5 · 5 = 25. (s. 106, 109)", ["5'i içeriye dağıttığını düşün.", "İkinci terim 25 olmalı."], "Paranteze Alma"),
  S("12a + 18 ifadesinde dışarıya alınabilecek en büyük sayı hangisidir?", ["6", "3", "12"], 0, "Her şık için iki terimi de bölmeyi dene.", "12 = 6 · 2 ve 18 = 6 · 3 olur. 18 sayısı 12'ye tam bölünmez. (s. 106)", "Ortak Çarpanı Bulma"),
  S("Alanı 6x + 21 olan dikdörtgenin bir kenarı 3 birim. Öteki kenarı hangisidir?", ["2x + 21", "2x + 7", "3x + 18"], 1, "3 ile hangi ifadeyi çarparsan 6x + 21 olur?", "6x + 21 = 3(2x + 7). (s. 106, 109)", "Paranteze Alma"),
  S("Ece 4a + 20 için “4(a + 20)” yazdı. Dağıtınca ne buluruz?", ["4a + 20, doğru yazmış.", "4a + 24, yanlış yazmış.", "4a + 80, yanlış yazmış."], 2, "Dıştaki 4 hangi terimlerle çarpılır?", "4 · 20 = 80. Doğrusu 4(a + 5). (s. 105, 106)", "Dağıtarak Kontrol Et"),
  S("−8k − 2 hangisine eşittir?", ["−2(4k + 1)", "−2(4k − 1)", "−2(4k)"], 0, "Şıkları dağıt. İki terim de eksi çıkmalı.", "−2 · 4k = −8k ve −2 · 1 = −2. (s. 106)", "Eksi Ortak Çarpan"),
  S("10 − 2 · (5x − 3x) işleminin sonucu hangisidir?", ["16x", "10 − 4x", "8 · 2x"], 1, "Parantezin içinden başla.", "Önce parantez: 5x − 3x = 2x. Sonra çarpma: 2 · 2x = 4x. Sonuç 10 − 4x. (s. 107)", "İşlem Önceliği"),
  S("Hangisi 4a − 3b ifadesine denk değildir?", ["7a − 3a − 3b", "10a − 6a − 3b", "6a − 2a − 4b"], 2, "Her şıkkı en sade hâle getir.", "6a − 2a − 4b = 4a − 4b olur. (s. 107)", "Denk mi? Sayı Dene"),
  S("x = 1 için 3x + 2 ile 5x aynı sonucu veriyor: 5. Bu ikisi denk midir?", ["Evet, bir sayıda eşitlik yeter.", "Evet, çünkü 3 + 2 = 5.", "Hayır, x = 2 için farklı çıkar."], 2, "x yerine bir sayı daha yazıp karşılaştır.", "x = 2 için 3 · 2 + 2 = 8, 5 · 2 = 10. Denk değildir. (s. 107)", "Denk mi? Sayı Dene"),
 ]}
# ================= u8k5–u8k8 (28 Aralık 2026; kitap s. 110–130) =================
KS = lambda x, y, a, b, r=ACIK, s=22, w=None: kesr(x, y, a, b, r, s, w)
KART.update({
 "Denklem": kart(yz(60, 48, "3a = 18", ACIK, 26), f"<circle cx='41' cy='41' r='10.5' fill='none' stroke='{SARI}' stroke-width='3'/>", yz(60, 80, "harf var", SARI, 15), yz(60, 102, "eşittir var", SARI, 15)),
 "Bilinmeyeni Seçme": kart(karo(16, 18, 34, "x", MAV, 26, 17), yz(84, 37, "hikâye", ACIK, 14), karo(16, 50, 34, "2x", TUR, 26, 17), yz(84, 69, "roman", ACIK, 14), karo(12, 82, 48, "2x−15", YES, 26, 14), yz(86, 101, "şiir", ACIK, 14)),
 "Sözü İfadeye Çevirme": kart(yz(60, 38, "2 katından", ACIK, 16), yz(60, 58, "100 eksik", ACIK, 16), yz(60, 96, "2x − 100", SARI, 24)),
 "Eşitliği Kurma": kart(f"<rect x='16' y='16' width='40' height='84' fill='none' stroke='{ACIK}' stroke-width='3'/>", karo(20, 58, 32, "a", MAV, 40, 18), yz(36, 44, "8", TUR, 16), f"<path d='M66,16 V100 M60,16 h12 M60,100 h12' stroke='{SARI}' stroke-width='3'/>", yz(92, 64, "28", SARI, 20)),
 "Toplamdan Denklem": kart(karo(12, 22, 28, "a", MAV, 28, 15), karo(44, 22, 28, "a", MAV, 28, 15) + karo(74, 22, 32, "+3", TUR, 28, 15), yz(60, 78, "a + (a + 3)", ACIK, 18), yz(60, 104, "= toplam", SARI, 17)),
 "İki Tarafta Bilinmeyen": kart(yz(60, 50, "5x = 2x + 6", ACIK, 18), f"<path d='M18,58 h22 M56,58 h20' stroke='{SARI}' stroke-width='4' stroke-linecap='round'/>", yz(60, 92, "iki yanda da x", SARI, 14)),
 "Eşitliği Koru": kart(karo(12, 30, 38, "x+5", MAV, 28, 15), karo(70, 30, 38, "12", TUR, 28, 16), f"<path d='M8,60 H54 M66,60 H112 M31,64 H89 M60,64 V80' stroke='#c9d2ea' stroke-width='4' stroke-linecap='round'/>", yz(31, 100, "− 5", KIR, 17), yz(89, 100, "− 5", KIR, 17)),
 "Bilinmeyeni Yalnız Bırak": kart(yz(60, 38, "x − 15 = 12", ACIK, 18), yz(60, 62, "↓", SOLUK, 18), yz(60, 94, "x = 27", SARI, 27)),
 "Ters İşlem": kart(yz(30, 52, "+", YES, 34), yz(60, 48, "↔", ACIK, 22), yz(90, 52, "−", KIR, 34), yz(30, 102, "·", YES, 60), yz(60, 92, "↔", ACIK, 22), yz(90, 94, "÷", KIR, 32)),
 "İki Adımda Çöz": kart(yz(60, 36, "4a + 3 = 15", ACIK, 18), yz(60, 66, "4a = 12", TUR, 20), yz(60, 98, "a = 3", SARI, 24)),
 "Önce Sadeleştir": kart(yz(60, 32, "2(x + 1) + 3x", ACIK, 15), yz(60, 54, "↓", SOLUK, 17), yz(60, 78, "2x + 2 + 3x", TUR, 16), yz(60, 104, "5x + 2", SARI, 20)),
 "Karşıya Geçirme": kart(yz(50, 60, "2x − 7 = 11", ACIK, 16), ok_(52, 44, 100, 46, -20), yz(60, 96, "2x = 11 + 7", SARI, 18)),
 "Yerine Yaz, Kontrol Et": kart(yz(60, 34, "x = 9", SARI, 20), yz(60, 66, "2 · 9 − 7", ACIK, 20), yz(60, 98, "= 11 ✓", YES, 22)),
 "Harfliler Bir Tarafa": kart(yz(60, 40, "7x = 4x + 9", ACIK, 17), karo(12, 62, 42, "3x", MAV, 32, 19), yz(62, 84, "=", ACIK, 20), karo(72, 62, 34, "9", TUR, 32, 19)),
 "İşaret Değiştirerek Geçer": kart(yz(60, 62, "5x = 12 − x", ACIK, 16), ok_(100, 46, 38, 46, -28), yz(66, 26, "+x", SARI, 14), yz(60, 98, "5x + x = 12", SARI, 17)),
 "Önce Parantezi Aç": kart(yz(60, 36, "4(a − 3)", ACIK, 20), yz(60, 60, "↓", SOLUK, 18), yz(60, 92, "4a − 12", SARI, 23)),
 "Kesirli Denklem": kart(KS(40, 42, "x", "2"), yz(78, 51, "= 11", ACIK, 21), yz(60, 104, "x = 11 · 2", SARI, 19)),
 "Hepsi Bölünüyorsa": kart(KS(44, 42, "k − 4", "2", ACIK, 19, 56), yz(94, 50, "= 7", ACIK, 19), yz(60, 102, "önce · 2", SARI, 19)),
 "Paydaları Yok Et": kart(KS(26, 36, "x", "3", MAV, 20, 24), yz(46, 43, "+", ACIK, 18), KS(66, 36, "x", "5", YES, 20, 24), yz(97, 43, "· 15", KIR, 17), yz(60, 98, "5x + 3x", SARI, 22)),
 "Problemi Adım Adım Çöz": kart(karo(14, 10, 92, "1. harf ver", MAV, 22, 13), karo(14, 36, 92, "2. denklemi kur", "#c3a6ff", 22, 11), karo(14, 62, 92, "3. çöz", TUR, 22, 13), karo(14, 88, 92, "4. kontrol et", YES, 22, 13)),
 "Toplamı Bilinen İki Sayı": kart(karo(12, 34, 38, "x", MAV, 30, 17), karo(50, 34, 58, "72 − x", TUR, 30, 15), f"<path d='M12,78 v6 H108 v-6' stroke='{SARI}' stroke-width='3' fill='none'/>", yz(60, 106, "72", SARI, 20)),
 "Adet Çarpı Değer": kart(karo(14, 20, 40, "4 kg", MAV, 28, 14), karo(66, 20, 40, "10 kg", TUR, 28, 13), yz(34, 72, "4 · a", MAV, 18), yz(86, 72, "10 · b", TUR, 18), yz(60, 102, "topla", SARI, 18)),
 "Sonra Ne Oldu?": kart(karo(16, 24, 30, "b", MAV, 30, 18), ok_(48, 38, 72, 38, -10), karo(74, 24, 38, "b+10", TUR, 30, 13), yz(60, 88, "değişeni ekle", SARI, 14)),
 "Soru Neyi İstiyor?": kart(yz(60, 40, "x = 5", ACIK, 24), yz(60, 72, "cevap x mi?", SARI, 16), yz(60, 98, "11 − x mi?", SARI, 16)),
 "Kaç Değer Sağlar?": kart(yz(60, 34, "tek değer", YES, 16), yz(60, 66, "her değer", MAV, 16), yz(60, 98, "hiçbir değer", KIR, 16)),
})
SV.update({
 "raf": gorsel("50 santimetre yüksekliğinde rafta üst üste iki k kutusu ve 10 santimetre boşluk", f"<rect x='80' y='16' width='90' height='150' fill='none' stroke='{ACIK}' stroke-width='4'/>", karo(95, 104, 60, "k", MAV, 60, 24), karo(95, 44, 60, "k", MAV, 60, 24), yazi(None, 125, 37, "10 cm", TUR, 16), f"<path d='M196,16 V166 M188,16 h16 M188,166 h16' stroke='{SARI}' stroke-width='3'/>", yazi(None, 240, 98, "50 cm", SARI, 21)),
 "terazi": gorsel("Dengede terazi: solda dört kutu ve 1 kilogram, sağda iki kutu ve 11 kilogram", kefeler(112, 78, 222, 132), *[kutu(16 + i * 26, 88, "x", MAV, 24, 15) for i in range(4)], karo(121, 88, 20, "1", TUR, 24, 14), kutu(164, 88, "x", MAV, 24, 15), kutu(190, 88, "x", MAV, 24, 15), karo(222, 74, 50, "11", TUR, 38, 19)),
 "ipler": gorsel("Kısa ip x santimetre, uzun ip kısa ipin üç katı, toplam 60 santimetre", f"<path d='M40,56 h54' stroke='{MAV}' stroke-width='10' stroke-linecap='round'/><path d='M40,108 h162' stroke='{TUR}' stroke-width='10' stroke-linecap='round'/>", yazi(None, 67, 38, "x", MAV, 22), yazi(None, 122, 92, "uzun ip", TUR, 19), yazi(None, 150, 156, "toplam 60 cm", SARI, 20)),
 "paket": gorsel("4 kilogramlık ve 10 kilogramlık paketler, 30 paket, 180 kilogram", *[f"<rect x='{30 + i * 50}' y='54' width='42' height='38' rx='5' fill='{MAV}'/>" + yazi(None, 51 + i * 50, 79, "4 kg", KOYU, 15) for i in range(2)], *[f"<rect x='{146 + i * 66}' y='34' width='58' height='58' rx='5' fill='{TUR}'/>" + yazi(None, 175 + i * 66, 69, "10 kg", KOYU, 17) for i in range(2)], yazi(None, 150, 126, "30 paket", ACIK, 20), yazi(None, 150, 156, "toplam 180 kg", SARI, 20)),
})
KONU["u8k5"] = {"giris": "“3 katının 5 fazlası 20 ediyor.” Bu cümleyi matematikle yazabiliriz: 3n + 5 = 20. Problemleri böyle eşitliğe çevirmeyi öğreneceğiz. Çözmeyi sonraki konuya bırakıyoruz.",
 "kavramlar": [
  KV("Denklem", "İçinde en az bir bilinmeyen bulunan eşitliğe denklem denir.", "3a = 18 bir denklemdir. 2x − 10 denklem değildir, çünkü eşittir işareti yok. (s. 111)", "Harf ve eşittir",
     S("Hangisi bir denklemdir?", ["2x − 9", "4y + 1 = 13", "15 = 20 − 5"], 1, "İki şeyi birden ara: bir harf ve bir işaret.", "4y + 1 = 13 hem harf hem eşittir içerir. (s. 111)")),
  KV("Bilinmeyeni Seçme", "Problemde bilmediğimiz bir sayıya harf veririz. Ötekiler hangi sayıya göre anlatılıyorsa harfi ona vermek işi kolaylaştırır.", "Roman sayısı hikâye kitaplarının 2 katı, şiir kitapları romanlardan 15 eksik. Hikâye x olsun: roman 2x, şiir 2x − 15. (s. 114)", "Ötekiler ona göre",
     S("Ayşe'nin parası Can'ın parasının 3 katı. Hangisine x demek daha kolay?", ["Ayşe'nin parasına", "İkisinin toplamına", "Can'ın parasına"], 2, "“3 katı” sözü kimin parasına göre söylenmiş?", "Can'ın parası x olursa Ayşe'nin parası 3x olur. (s. 114)")),
  KV("Sözü İfadeye Çevirme", "“Fazlası” toplama, “eksiği” çıkarma, “katı” çarpma, “yarısı” bölmedir. Önce söylenen işlem önce yapılır. İlk işlem toplama ya da çıkarmaysa onu paranteze alırız.", "Büyük bardak, küçük bardağın 2 katından 100 mL az alıyor: 2x − 100. “5 fazlasının 3 katı” ise 3(n + 5) olur. (s. 113)", "Önce söylenen önce",
     S("“a sayısının 4 katının 7 eksiği” nasıl yazılır?", ["4a − 7", "4(a − 7)", "7 − 4a"], 0, "Sayıya ilk ne yapılıyor? Baştan oku.", "Önce 4 katı: 4a. Sonra 7 eksiği: 4a − 7. (s. 113)")),
  KV("Eşitliği Kurma", "Aynı büyüklüğü iki yolla yaz: bir kez harfli ifadeyle, bir kez sayıyla. Araya eşittir koy.", "Bir kutunun üstünde 8 cm boşluk kalıyor. Rafın yüksekliği 28 cm. Kutu a cm ise a + 8 = 28. (s. 110)", "İki yol, bir eşittir",
     S("6 eş taş yan yana 90 cm ediyor. Bir taş t cm. Denklem hangisidir?", ["t + 6 = 90", "6t = 90", "t = 90 · 6"], 1, "6 taşın toplam boyunu t ile yaz.", "6 taşın boyu 6t, ölçüsü 90 cm: 6t = 90. (s. 110)")),
  KV("Toplamdan Denklem", "Her parçayı ayrı yaz. Hepsini topla ve verilen toplama eşitle.", "Selin her gün bir önceki günden 100 metre fazla yürüyor: x, x + 100, x + 200. Üç günün toplamı 7650 metre. (s. 114)", "Yaz, topla, eşitle",
     S("Ela ilk gün p sayfa, ikinci gün 10 sayfa fazla okudu. İki günde 90 sayfa okudu. Denklem hangisidir?", ["p + 10 = 90", "2p = 90 + 10", "p + (p + 10) = 90"], 2, "İki günün sayfalarını ayrı ayrı yaz, sonra topla.", "İlk gün p, ikinci gün p + 10. Toplam 90. (s. 114)"),
     CZ("Mert'in kelimeleri", "Mert her gün bir önceki günden 3 kelime fazla öğrendi. Dört günde 54 kelime öğrendi. Denklemi kuralım.", [("İlk güne harf ver.", "a"), ("Öteki günleri yaz.", "a + 3, a + 6, a + 9"), ("Hepsini topla.", "a + (a + 3) + (a + 6) + (a + 9)"), ("Toplama eşitle.", "… = 54")], "a + (a + 3) + (a + 6) + (a + 9) = 54")),
  KV("İki Tarafta Bilinmeyen", "Eşit olan iki büyüklük de harfle yazılabilir. O zaman eşitliğin iki tarafında da bilinmeyen olur.", "20 küçük bardak 20x, 12 büyük bardak 12(2x − 100) mL. Miktarlar eşit: 20x = 12(2x − 100). (s. 113)", "İki yanda da harf",
     S("Elif'in 4k, Kaan'ın k + 9 bilyesi var. Sayılar eşit. Denklem hangisidir?", ["4k = k + 9", "4k + k = 9", "4k + 9 = k"], 0, "Bir tarafa Elif'i, öteki tarafa Kaan'ı yaz.", "İki sayı eşit: 4k = k + 9. (s. 113)")),
 ],
 "akildaKalsin": ["İçinde bilinmeyen bulunan eşitliğe denklem denir.", "Ötekiler hangi sayıya göre anlatılıyorsa harfi ona ver.", "Sözde önce söylenen işlem önce yapılır.", "Aynı büyüklüğü iki yolla yaz, araya eşittir koy.", "Parçaları topla, verilen toplama eşitle.", "Eşitliğin iki tarafında da bilinmeyen olabilir."],
 "sorular": [
  S("18 = 21 − 3 neden denklem değildir?", ["Bilinmeyen yok.", "Eşittir işareti yok.", "İşlemin sonucu yanlış."], 0, "Denklemde bulunması gereken iki şey neydi?", "Eşitlik doğru ama içinde harf yok. (s. 111)", "Denklem"),
  S("Hangisi denklem değildir?", ["−k = 5", "a = 10", "5 + x"], 2, "Denklemde iki şey bulunmalı. Hangi şıkta biri eksik?", "5 + x bir cebirsel ifadedir, eşitlik değildir. (s. 111)", "Denklem"),
  S("Deniz'in ablası ondan 4 yaş büyük. Dedesinin yaşı, Deniz'in yaşının 6 katı. Hangisine x dersek ötekileri kolayca yazarız?", ["Dedenin yaşına", "Deniz'in yaşına", "Ablanın yaşına"], 1, "İki cümlede de kimin yaşı geçiyor?", "Deniz x olursa abla x + 4, dede 6x olur. (s. 114)", "Bilinmeyeni Seçme"),
  S("Tam bilet, öğrenci biletinin 3 katından 50 TL eksik. Öğrenci bileti b TL ise tam bilet kaç TL?", ["3b − 50", "3(b − 50)", "50 − 3b"], 0, "Öğrenci biletine ilk hangi işlem yapılıyor?", "3 katı 3b, 50 eksiği 3b − 50. (s. 113, 117)", "Sözü İfadeye Çevirme"),
  S("Görseldeki rafta iki eş kutu üst üste duruyor. Hangi denklem doğru?", ["2k = 50 + 10", "k + 10 = 50", "2k + 10 = 50"], 2, "Aşağıdan yukarı say: kaç kutu, ne kadar boşluk?", "İki kutu 2k, boşluk 10, rafın tamamı 50 cm. (s. 111)", "Eşitliği Kurma", svg=SV["raf"]),
  S("Sıcaklık gündüze göre 7 °C azaldı ve −5 °C oldu. Gündüz sıcaklığı g ise denklem hangisidir?", ["g + 7 = −5", "g − 7 = −5", "7 − g = −5"], 1, "g'den başla. Sıcaklığa ne oldu, sonunda kaç oldu?", "g'den 7 azaldı, −5 oldu: g − 7 = −5. (s. 114)", "Eşitliği Kurma"),
  S("Deniz her gün bir önceki günden 5 sayfa fazla okudu. Üç günde 75 sayfa okudu. İlk gün z sayfa okuduysa denklem hangisidir?", ["z + (z + 5) + (z + 10) = 75", "z + (z + 5) + (z + 5) = 75", "z + 10 = 75"], 0, "Üçüncü gün, ilk günden kaç sayfa fazla okudu?", "Günler z, z + 5, z + 10. Toplam 75. (s. 114)", "Toplamdan Denklem"),
  S("Bir kalemin boyu 7x + 6 cm. Uç uca üç eş silginin boyu 3x cm. Kalem, silgilerden 8 cm uzun. Denklem hangisidir?", ["7x + 6 + 8 = 3x", "7x + 6 = 3x − 8", "7x + 6 = 3x + 8"], 2, "Hangisi kısa? Eşit olmaları için kısa olana ne yaparsın?", "Silgilere 8 cm eklenince kaleme eşit olur: 7x + 6 = 3x + 8. (s. 114)", "İki Tarafta Bilinmeyen"),
 ]}
KONU["u8k6"] = {"giris": "Geçen konuda denklem kurduk. Şimdi bilinmeyenin kaç olduğunu bulacağız. Bir denklem, dengede duran halter gibidir. Dengeyi hiç bozmadan harfi yalnız bırakacağız.",
 "kavramlar": [
  KV("Eşitliği Koru", "Eşitliğin iki tarafına aynı sayıyı ekleyebilir, iki tarafından aynı sayıyı çıkarabilirsin. İki tarafı 0'dan farklı aynı sayıyla çarpabilir ya da aynı sayıya bölebilirsin.", "Buna eşitliğin korunumu ilkesi denir. Yalnız bir tarafı değiştirirsen eşitlik bozulur. (s. 117)", "İki tarafa aynısı",
     S("x + 5 = 12 denkleminde yalnız sol taraftan 5 çıkarırsak ne olur?", ["Eşitlik bozulur.", "x = 12 bulunur, doğrudur.", "Hiçbir şey değişmez."], 0, "Halterin yalnız bir yanından disk çıkarsa ne olur?", "Sağdan da 5 çıkmalı: x = 7. (s. 117)")),
  KV("Bilinmeyeni Yalnız Bırak", "Bilinmeyenin değerini bulmaya denklem çözme denir. Bunun için harfi eşitliğin bir tarafında tek başına bırakırız.", "x − 15 = 12 için iki tarafa 15 ekleriz: x = 27. 27, denklemi sağlayan değerdir. (s. 117)", "Harf tek kalsın",
     N("a − 5 = 10 ise a kaçtır?", 15, "a'nın yanındaki eksi 5 gitsin istiyoruz.", "İki tarafa 5 ekle: a = 15. (s. 117, 119)", ["Hangi sayıyı eklersen −5 yok olur?", "Aynı sayıyı sağ tarafa da ekle."])),
  KV("Ters İşlem", "Harfin yanındaki sayıyı yok etmek için ters işlemi yaparız. Toplama ile çıkarma, çarpma ile bölme birbirinin tersidir.", "4b = 12 için iki tarafı 4'e böleriz: b = 3. −k = 6 için iki tarafı −1 ile çarparız: k = −6. (s. 117, 119)", "+ ile −, · ile ÷",
     S("7n = 42 denkleminde n'yi bulmak için ne yaparız?", ["İki taraftan 7 çıkarırız.", "İki tarafı 7 ile çarparız.", "İki tarafı 7'ye böleriz."], 2, "7n, 7 ile n arasında hangi işlem demekti?", "Çarpmanın tersi bölme: n = 6. (s. 117)")),
  KV("İki Adımda Çöz", "Harfin yanında iki sayı varsa önce toplanan ya da çıkarılan sayıyı yok ederiz. Sonra harfin önündeki sayıya böleriz.", "4a + 3 = 15 için önce 3 çıkar: 4a = 12. Sonra 4'e böl: a = 3. (s. 117)", "Önce + −, sonra çarpan",
     S("5y − 8 = 27 denkleminde hangisiyle başlamak daha kolaydır?", ["İki tarafı 8'e bölmekle", "İki tarafa 8 eklemekle", "İki taraftan 5 çıkarmakla"], 1, "5y terimi tek başına kalsın istiyoruz.", "8 ekleyince 5y = 35 kalır, sonra 5'e böleriz: y = 7. (s. 117)")),
  KV("Önce Sadeleştir", "Çözmeye başlamadan iki tarafı da en sade hâle getiririz: parantezi açar, benzer terimleri birleştiririz.", "2(x + 1) + 3(x − 1) = 34 denkleminde sol taraf 5x − 1 olur. Sonra 5x = 35 ve x = 7. (s. 118)", "Sadeleştir, sonra çöz",
     S("a + 3a + 5a = 27 denkleminin sade hâli hangisidir?", ["15a = 27", "8a = 27", "9a = 27"], 2, "Tek başına duran a, kaç tane a eder?", "1 + 3 + 5 = 9: 9a = 27. (s. 118, 121)"),
     CZ("Sadeleştir ve çöz", "3(x − 1) + 2x = 17 denklemini çözelim.", [("Parantezi aç.", "3x − 3 + 2x = 17"), ("Benzerleri birleştir.", "5x − 3 = 17"), ("İki tarafa 3 ekle.", "5x = 20"), ("İki tarafı 5'e böl.", "x = 4")], "x = 4. Kontrol: 3 · 3 + 2 · 4 = 17.")),
  KV("Karşıya Geçirme", "İki tarafa aynı işlemi yapmanın kısa yazılışıdır. Terim, eşitliğin öteki tarafına ters işlemle geçer.", "2x − 7 = 11 yerine 2x = 11 + 7 yazarız. Eksi 7, sağa artı 7 olarak geçti. (s. 120)", "Ters işlemle geçer",
     S("6x + 4 = 40 denkleminde 4 sağa geçince ne olur?", ["6x = 40 + 4", "6x = 40 − 4", "6x = 40 ÷ 4"], 1, "Sol tarafta 4 toplanıyor. Bunun tersi ne?", "Artı 4, sağa eksi 4 olarak geçer. (s. 120)")),
  KV("Yerine Yaz, Kontrol Et", "Bulduğun sayıyı harfin yerine yaz. İki taraf eşit çıkarsa doğru çözdün.", "2x − 7 = 11 için x = 9 bulduk. 2 · 9 − 7 = 11, doğru. (s. 119, 120)", "İki taraf eşit mi?",
     N("x = 6 için 3x + 2 ifadesinin değeri kaçtır?", 20, "x'in yerine 6 yaz. Önce hangi işlem?", "3 · 6 + 2 = 20. (s. 119)", ["3x, 3 çarpı x demektir.", "Çarpımın üstüne 2 ekle."])),
 ],
 "akildaKalsin": ["Eşitliğin iki tarafına aynı işlemi yaparsan eşitlik bozulmaz.", "Harfi yalnız bırakmak için yanındaki işlemin tersini yap.", "Önce toplanan ya da çıkarılan sayıyı, sonra çarpanı yok et.", "Çözmeden önce iki tarafı da sadeleştir.", "Bulduğun sayıyı harfin yerine yaz, kontrol et.", "Terim, öteki tarafa ters işlemle geçer."],
 "sorular": [
  N("p + 9 = 4 ise p kaçtır?", -5, "Sonuç eksi de çıkabilir.", "İki taraftan 9 çıkar: 4 − 9 = −5. (s. 117, 119)", ["9'un yanındaki işlemin tersi ne?", "4'ten 9 çıkarınca sıfırın hangi tarafına geçersin?"], "Bilinmeyeni Yalnız Bırak"),
  S("Ali, 3x = 24 denkleminde iki tarafı 3 ile çarptı. x neden yalnız kalmadı?", ["Yalnız bir tarafla işlem yaptı.", "Çarpmanın tersini kullanmadı.", "24 yerine 3 yazdı."], 1, "3x'te hangi işlem var? Ali hangi işlemi yaptı?", "Çarpmanın tersi bölme: x = 24 ÷ 3 = 8. (s. 117)", "Ters İşlem"),
  N("Bir sayının 6 katının 10 fazlası 52 ediyor. Bu sayı kaçtır?", 7, "Önce denklemi yaz: 6 kat, sonra 10 fazla.", "6n + 10 = 52, 6n = 42, n = 7. (s. 117)", ["Sayıya n de, cümleyi soldan sağa yaz.", "Önce toplanan sayıyı yok et."], "İki Adımda Çöz"),
  N("−t = 8 ise t kaçtır?", -8, "Soru t'yi soruyor, −t'yi değil.", "İki tarafı −1 ile çarp: t = −8. (s. 119)", ["−t, −1 çarpı t demektir.", "İki tarafın da işareti değişecek."], "Ters İşlem"),
  S("2(x + 4) = 22 denkleminde parantez açılınca hangisi olur?", ["2x + 8 = 22", "2x + 4 = 22", "x + 8 = 22"], 0, "Dıştaki 2 içeride kaç terimle çarpılır?", "2 · x = 2x ve 2 · 4 = 8. (s. 118)", "Önce Sadeleştir"),
  S("23 = 4x + 3 için hangisi doğru yazılmıştır?", ["23 + 3 = 4x", "23 − 3 = x", "23 − 3 = 4x"], 2, "Artı 3 bu kez sağda. Sola nasıl geçer?", "Artı 3, sola eksi 3 olarak geçer: 20 = 4x, x = 5. (s. 120)", "Karşıya Geçirme"),
  S("Zeynep 4x − 5 = 7 için x = 3 buldu. Doğru mu?", ["Hayır, 4 · 3 − 5 = 2 eder.", "Evet, 4 · 3 − 5 = 7 eder.", "Hayır, x = 7 olmalı."], 1, "x yerine 3 yaz ve sol tarafı hesapla.", "12 − 5 = 7, iki taraf eşit. (s. 119, 120)", "Yerine Yaz, Kontrol Et"),
  S("Dengedeki bir terazinin iki tarafını da 5'e böldük. Ne olur?", ["Sol taraf ağır gelir.", "Sağ taraf ağır gelir.", "Denge korunur."], 2, "İki tarafa yapılan işlem aynı mı?", "İki taraf aynı sayıya (0 hariç) bölünürse eşitlik korunur. (s. 117)", "Eşitliği Koru"),
 ]}
KONU["u8k7"] = {"giris": "Bazen x eşitliğin iki tarafında da olur: 3x + 2 = x + 10. Bazen de x'in altında bir payda bulunur. İkisinde de yaptığımız aynı: dengeyi koruyup x'i yalnız bırakmak.",
 "kavramlar": [
  KV("Harfliler Bir Tarafa", "İki tarafta da bilinmeyen varsa harfli terimleri bir tarafta, sayıları öteki tarafta toplarız. Hangi tarafı seçtiğin sonucu değiştirmez.", "4x + 6 = 10x denkleminde x'leri sağda toplayabiliriz: 6 = 10x − 4x, yani 6 = 6x ve x = 1. (s. 123)", "Harfliler bir yana",
     S("9x = 5x + 8 denkleminde x'li terimler solda toplanınca hangisi olur?", ["14x = 8", "4x = 8", "4x = −8"], 1, "Sağ tarafta x kalmasın. İki taraftan ne çıkarırız?", "9x − 5x = 8, yani 4x = 8. (s. 123)")),
  KV("İşaret Değiştirerek Geçer", "Toplanan ya da çıkarılan bir terim öteki tarafa geçince işareti değişir. Çünkü iki tarafa aynı işlemi yapıyoruz. Harfin önündeki çarpan böyle geçmez, ona böleriz.", "9 + 4x = 24 − x denkleminde −x sola +x, 9 sağa −9 olarak geçer: 4x + x = 24 − 9. (s. 123)", "Karşıda işaret değişir",
     S("8 + 3x = 20 − x denkleminde −x sola nasıl geçer?", ["−x olarak", "+x olarak", "20x olarak"], 1, "Sağ tarafta x kalmasın diye iki tarafa ne ekleriz?", "+x olarak geçer: 3x + x = 20 − 8. (s. 123)")),
  KV("Önce Parantezi Aç", "Parantez varsa önce dağıtırız. Sonra terimleri taraflara ayırırız.", "4(a − 3) = 3(a + 1) → 4a − 12 = 3a + 3 → a = 15. (s. 123)", "Aç, ayır, çöz",
     S("3(x − 2) = x + 4 denkleminde ilk adım hangisidir?", ["3x − 6 = x + 4", "3x − 2 = x + 4", "x − 6 = x + 4"], 0, "Dıştaki 3 içeride kaç terimle çarpılır?", "3 · x = 3x ve 3 · 2 = 6. (s. 123)"),
     CZ("Adım adım çöz", "2(y + 5) = 6y − 2 denklemini çözelim.", [("Parantezi aç.", "2y + 10 = 6y − 2"), ("Harflileri sağda, sayıları solda topla.", "10 + 2 = 6y − 2y"), ("Sadeleştir.", "12 = 4y"), ("4'e böl.", "y = 3")], "y = 3. Kontrol: 2 · 8 = 16 ve 6 · 3 − 2 = 16.")),
  KV("Kesirli Denklem", "Payda, bölme demektir. Bölmenin tersi çarpmadır. Harfli kesir yalnız kalınca iki tarafı paydayla çarparız.", "[[x/2]] − 4 = 7 için önce 4 ekle: [[x/2]] = 11. Sonra 2 ile çarp: x = 22. (s. 124)", "Payda ile çarp",
     N("[[x/5]] = 6 ise x kaçtır?", 30, "x, 5'e bölünmüş ve 6 çıkmış. Geri dön.", "İki tarafı 5 ile çarp: x = 30. (s. 124)", ["Kesir çizgisi hangi işlemi anlatır?", "O işlemin tersini 6'ya uygula."])),
  KV("Hepsi Bölünüyorsa", "Kesir çizgisinin üstünde bir toplama ya da çıkarma varsa hepsi bölünüyor demektir. O zaman önce iki tarafı paydayla çarparız.", "[[(k − 4)/2]] = 7 → k − 4 = 14 → k = 18. (s. 124)", "Önce paydayla çarp",
     S("[[(p + 1)/4]] = 3 denkleminde önce ne yaparız?", ["İki taraftan 1 çıkarırız.", "İki tarafı 4'e böleriz.", "İki tarafı 4 ile çarparız."], 2, "4'e bölünen yalnız p mi, yoksa p + 1'in hepsi mi?", "4 ile çarpınca p + 1 = 12, sonra p = 11. (s. 124)")),
  KV("Paydaları Yok Et", "İki farklı payda varsa iki tarafı paydaların ortak katıyla çarparız. Böylece paydalar gider.", "[[x/3]] + [[x/5]] = 48 denklemini 15 ile çarp: 5x + 3x = 720. 8x = 720, x = 90. (s. 125)", "Ortak katla çarp",
     N("[[x/2]] + [[x/5]] = 14 denkleminde paydaları yok eden en küçük çarpan kaçtır?", 10, "Hem 2'nin hem 5'in katı olan en küçük sayı kaç?", "2 ile 5'in en küçük ortak katı 10. (s. 125)", ["5'in katlarını sırayla say.", "Hangisi 2'ye de bölünüyor?"])),
 ],
 "akildaKalsin": ["Harfli terimleri bir tarafta, sayıları öteki tarafta topla.", "Öteki tarafa geçen terimin işareti değişir.", "Parantez varsa önce dağıt.", "Payda bölme demektir, tersi çarpmadır.", "Bir tarafın hepsi bölünüyorsa önce paydayla çarp.", "Farklı paydaları, ortak katla çarparak yok et."],
 "sorular": [
  N("Görseldeki terazi dengede. Bir kutu kaç kilogramdır?", 5, "İki kefeden de aynı sayıda kutu al.", "4x + 1 = 2x + 11, 2x = 10, x = 5. (s. 123)", ["İki kefeden de ikişer kutu al. Ne kaldı?", "Sonra iki kefeden 1 kilogram al."], "Harfliler Bir Tarafa", svg=SV["terazi"]),
  S("Can 6x = 2x + 20 için “8x = 20” yazdı. Neyi yanlış yaptı?", ["20'yi sola geçirmeyi unuttu.", "6x'i ikiye bölmedi.", "2x'i geçirirken işaretini değiştirmedi."], 2, "Can 2x'i sola nasıl yazmış?", "6x − 2x = 20 olmalıydı: 4x = 20, x = 5. (s. 123)", "İşaret Değiştirerek Geçer"),
  S("10 − 2a = a + 1 denkleminde a'lı terimler sağda toplanınca hangisi olur?", ["10 − 1 = a + 2a", "10 + 1 = a − 2a", "10 − 1 = a − 2a"], 0, "Hangi iki terim taraf değiştirdi?", "−2a sağa +2a, 1 sola −1 olarak geçer. 9 = 3a, a = 3. (s. 123)", "İşaret Değiştirerek Geçer"),
  N("5(y − 1) = 3y + 9 ise y kaçtır?", 7, "Önce parantezden kurtul.", "5y − 5 = 3y + 9, 2y = 14, y = 7. (s. 123)", ["5'i içerideki iki terimle de çarp.", "y'leri solda, sayıları sağda topla."], "Önce Parantezi Aç"),
  N("Bir sayının üçte birinin 2 fazlası 6 ediyor. Bu sayı kaçtır?", 12, "Denklemi yaz: önce üçte biri, sonra 2 fazlası.", "[[x/3]] + 2 = 6, [[x/3]] = 4, x = 12. (s. 124)", ["Önce hangi sayıyı yok edersin?", "Kalan kesri paydasıyla çarp."], "Kesirli Denklem"),
  S("“Bir sayının 5 eksiğinin yarısı 8 ediyor.” Hangi denklem bu cümleyi anlatır?", ["[[n/2]] − 5 = 8", "[[(n − 5)/2]] = 8", "2(n − 5) = 8"], 1, "Yarısı alınan şey yalnız sayı mı?", "Önce 5 eksiliyor, sonra hepsinin yarısı alınıyor: [[(n − 5)/2]] = 8. (s. 124)", "Hepsi Bölünüyorsa"),
  S("[[x/4]] + [[x/6]] = 10 denkleminde iki tarafı hangi sayıyla çarparsak iki payda da gider?", ["10", "4", "12"], 2, "Seçtiğin sayı 4'e de 6'ya da bölünmeli.", "12, hem 4'ün hem 6'nın katıdır: 3x + 2x = 120, x = 24. (s. 125)", "Paydaları Yok Et"),
  S("[[x/3]] − 5 = 2 denkleminde hangi yol daha kolaydır?", ["Önce iki tarafa 5 eklemek", "Önce iki tarafa 2 eklemek", "Önce iki tarafı 5'e bölmek"], 0, "Kesir tek başına kalsın istiyoruz.", "5 ekleyince [[x/3]] = 7 kalır, x = 21. (s. 124)", "Kesirli Denklem"),
 ]}
KONU["u8k8"] = {"giris": "Denklem kurmayı ve çözmeyi biliyorsun. Şimdi ikisini birleştirip problem çözeceğiz. Her problemde aynı dört adımı kullanacağız.",
 "kavramlar": [
  KV("Problemi Adım Adım Çöz", "Dört adım var: Bilinmeyene harf ver. Denklemi kur. Çöz. Bulduğunu problemde dene.", "İki yelek için 2(x + 15) gram ip gitti, 30 gram arttı. Yumak 200 gramdı: 2(x + 15) + 30 = 200. (s. 121)", "Harf, denklem, çöz, dene",
     S("Bir problemi denklemle çözerken ilk iş hangisidir?", ["İşlemi yapıp sonucu bulmak", "Bilinmeyene bir harf vermek", "Cevabı kontrol etmek"], 1, "Denklemi yazabilmek için önce neye ihtiyacın var?", "Önce bilinmeyene harf veririz, sonra denklemi kurarız. (s. 121)")),
  KV("Toplamı Bilinen İki Sayı", "İki sayının toplamını biliyorsan birine x de. Öteki, toplamdan x çıkarılarak yazılır.", "Toplam 72 kilogram. Biri x kilogramsa öteki 72 − x kilogramdır. (s. 128)", "Biri x, öteki toplam − x",
     S("30 kişilik sınıfta k kız var. Erkek sayısı hangisidir?", ["30 − k", "k − 30", "30 + k"], 0, "10 kız olsaydı erkek sayısını nasıl bulurdun?", "Toplamdan kızları çıkar: 30 − k. (s. 128)")),
  KV("Adet Çarpı Değer", "Kaç tane olduğunu, bir tanesinin değeriyle çarp. Sonra çarpımları toplayıp verilen toplama eşitle.", "11 videonun a tanesi 8, kalanı 13 dakika. Toplam 118 dakika: 8a + 13(11 − a) = 118. (s. 127)", "Adet · değer",
     S("Bir kutuda 4 kilogramlık a tane paket var. Paketlerin toplam kütlesi kaç kilogramdır?", ["a + 4", "a ÷ 4", "4a"], 2, "3 paket olsaydı kaç kilogram ederdi?", "Adet çarpı bir paketin kütlesi: 4a. (s. 128)"),
     CZ("Otoparktaki tekerlekler", "Otomobil ve motosiklet toplam 20 araç, 64 tekerlek var. Kaç otomobil var?", [("Otomobile x de. Motosikleti yaz.", "20 − x"), ("Tekerlekleri yaz: 4'er ve 2'şer.", "4x + 2(20 − x) = 64"), ("Parantezi aç, sadeleştir.", "2x + 40 = 64"), ("Çöz.", "2x = 24, x = 12")], "12 otomobil, 8 motosiklet. Kontrol: 48 + 16 = 64.")),
  KV("Sonra Ne Oldu?", "Problemde bir değişiklik olursa her ifadeyi yeniden yaz. Eklendiyse topla, verildiyse çıkar.", "Berk'in b, Arda'nın 2b + 5 kartı var. İkisi de 10 kart ekleyince b + 10 ve 2b + 15 olur. (s. 128)", "Değişeni işle",
     S("Nil bugün y yaşında. 5 yıl sonra kaç yaşında olur?", ["5y", "y + 5", "y − 5"], 1, "Her yıl yaşına kaç eklenir?", "5 yılda 5 yaş eklenir: y + 5. (s. 128)")),
  KV("Soru Neyi İstiyor?", "x'i bulunca durma. Soruyu bir daha oku: Senden x mi isteniyor, başka bir şey mi?", "Videolarda a = 5 çıktı, bu ders anlatım videosu. Soru ise soru çözüm videosunu istiyor: 11 − 5 = 6. (s. 127, 128)", "x cevap olmayabilir",
     N("Kısa kenar x, uzun kenar x + 4 cm. x = 6 bulduk. Soru uzun kenarı istiyor. Uzun kenar kaç cm?", 10, "Uzun kenar hangi ifadeyle yazılmış?", "6 + 4 = 10 cm. (s. 127, 128)", ["Bulduğun x, hangi kenar?", "x + 4 ifadesinde x yerine 6 yaz."], birim="cm")),
  KV("Kaç Değer Sağlar?", "Çoğu denklemi tek bir değer sağlar. Bazılarını her değer sağlar, bazılarını hiçbir değer sağlamaz.", "4x + 200 = 4x + 200 her x için doğrudur. 4x + 200 = 4x − 150 hiçbir x için doğru olmaz. (s. 129, 130)", "Tek, her, hiç",
     S("x + 3 = x + 3 denklemini hangi değerler sağlar?", ["Yalnız 3", "Hiçbir değer", "Her değer"], 2, "x yerine birkaç farklı sayı dene.", "İki taraf birbirinin aynısı, her x için doğru. (s. 129, 130)")),
 ],
 "akildaKalsin": ["Harf ver, denklemi kur, çöz, sonra dene.", "Toplam belliyse biri x, öteki toplam − x olur.", "Adet ile bir tanesinin değerini çarp.", "Değişiklik olursa her ifadeyi yeniden yaz.", "x'i bulunca soruyu bir daha oku.", "Bir denklemi tek bir değer ya da her değer sağlayabilir. Bazı denklemleri hiçbir değer sağlamaz."],
 "sorular": [
  N("Görseldeki araçta 4 ve 10 kilogramlık paketler var. Kaç tane 4 kilogramlık paket var?", 20, "4 kilogramlıklara p de. 10 kilogramlıklar kaç tane olur?", "4p + 10(30 − p) = 180, 300 − 6p = 180, p = 20. (s. 128)", ["10 kilogramlık paket sayısı: 30 − p.", "Kütleleri topla: 4p + 10(30 − p) = 180."], "Adet Çarpı Değer", svg=SV["paket"]),
  S("Görseldeki iki ipin toplam boyu 60 cm. Uzun ip, kısa ipin 3 katı. Kısa ip x cm ise hangi denklem doğru?", ["60 + x = 3x", "60 − x = 3x", "x − 60 = 3x"], 1, "Uzun ipi iki yolla yaz: toplamdan ve kattan.", "Uzun ip 60 − x ve aynı zamanda 3x. x = 15. (s. 128)", "Toplamı Bilinen İki Sayı", svg=SV["ipler"]),
  S("Video süresi sosyal ağ süresinin 3 katı. Oyun süresi videodan 5 dakika az. Toplam 128 dakika. Sosyal ağa s dersek hangi denklem doğru?", ["s + 3s + (3s − 5) = 128", "s + 3s + (s − 5) = 128", "3s + (3s − 5) = 128"], 0, "Kaç ayrı süre var? Her birini s ile yaz.", "Sosyal ağ s, video 3s, oyun 3s − 5. 7s = 133, s = 19. (s. 121)", "Problemi Adım Adım Çöz"),
  N("Ece'nin bir miktar parası var. 30 TL daha alınca parası ilk parasının 3 katı oldu. İlk parası kaç TL idi?", 15, "Para arttıktan sonrasını iki yolla yaz.", "e + 30 = 3e, 30 = 2e, e = 15. (s. 128)", ["İlk parasına e de. 30 TL alınca ne olur?", "Aynı para, ilk paranın 3 katı."], "Sonra Ne Oldu?", birim="TL"),
  N("Kumbarada 5 TL'lik ve 10 TL'lik toplam 18 banknot var. 5 TL'liklerin sayısına x dedik ve x = 11 bulduk. Kaç tane 10 TL'lik var?", 7, "x neyin sayısıydı? Soru neyi soruyor?", "18 − 11 = 7. (s. 127, 128)", ["11, 5 TL'liklerin sayısı.", "Toplam 18 banknot var. Geriye kaç kalır?"], "Soru Neyi İstiyor?"),
  N("200 gramlık yumaktan iki eş yelek örüldü, 30 gram ip arttı. Bir yelekte x + 15 gram ip var ve x = 70 bulundu. Bir yelekte kaç gram ip var?", 85, "Bir yelek hangi ifadeyle yazılmış?", "x + 15 = 70 + 15 = 85. Kontrol: 85 + 85 + 30 = 200. (s. 121)", ["x bulundu ama soru yeleği soruyor.", "x + 15 ifadesinde x yerine 70 yaz."], "Soru Neyi İstiyor?"),
  S("2x + 5 = 2x + 9 denklemini hangi değerler sağlar?", ["x = 4", "Her değer", "Hiçbir değer"], 2, "İki taraftan 2x çıkar. Ne kaldı?", "5 = 9 kalır, bu hiç doğru olmaz. (s. 130)", "Kaç Değer Sağlar?"),
  S("Yemeğin kişi başı ücreti x TL. Dört arkadaş bir lokantada 4(x + 100) − 200 TL, ötekinde 4x + 200 TL ödüyor. Bu iki tutar x'in hangi değerleri için eşittir?", ["Her değer için", "Yalnız 100 için", "Hiçbir değer için"], 0, "Parantezi aç ve ilk ifadeyi sadeleştir.", "4x + 400 − 200 = 4x + 200. İki ifade aynı. (s. 129)", "Kaç Değer Sağlar?"),
 ]}
BIN = lambda x: re.sub(r"(?<!\d)(\d{1,3}) (\d{3})(?!\d)", "\\1\u00a0\\2", x) if isinstance(x, str) else [BIN(y) for y in x] if isinstance(x, list) else {a: b if a == "svg" else BIN(b) for a, b in x.items()} if isinstance(x, dict) else x   # "24 000" satır sonunda bölünmesin, tek sayı okunsun

D = json.load(open(f"{K}/public/mat2/ders.json", encoding="utf-8")); KB = {k["id"]: (u["ad"], k) for u in D["uniteler"] for k in u["konular"]}
for k, v in KONU.items():
    u, m = KB[k]
    for i, x in enumerate(v["kavramlar"]): x["renk"] = RENK[i]; x["svg"] = KART[x["ad"]]
    kv = [{a_: x[a_] for a_ in ("ad", "renk", "svg", "aciklama", "ek", "akilda", "cozum", "soru") if a_ in x} for x in v["kavramlar"]]
    ad = {x["ad"] for x in kv}; assert all(q["kavram"] in ad for q in v["sorular"]) and len(v["sorular"]) == 8 and len({q["soru"] for q in v["sorular"]}) == 8, k
    assert ad == {q["kavram"] for q in v["sorular"]}, (k, ad - {q["kavram"] for q in v["sorular"]})
    d_ = {"id": k, "unite": u, "baslik": m["baslik"], "sayfalar": m["sayfalar"], "giris": v["giris"], "kavramlar": kv, "akildaKalsin": v["akildaKalsin"], "sorular": v["sorular"], "isinma": False, "eskiKonu": False}; d_ = BIN(d_)
    open(f"{K}/public/mat2/konular/{k}.json", "w", encoding="utf-8").write(json.dumps(d_, ensure_ascii=False, indent=1) + "\n")
    s = [q["dogru"] for q in [x["soru"] for x in kv] + v["sorular"] if "dogru" in q]; print(k, "kavram", len(kv), "| Test", len(v["sorular"]), "| tuş takımı", sum("cevap" in q for q in v["sorular"]), "| doğru şık yeri", [s.count(i) for i in range(3)])
for y, ks in (("izle", ["u8k2", "u8k3", "u8k6", "u8k7"]), ("hizli", ["u8k1", "u8k4", "u8k5", "u8k8"])):
    if subprocess.run([sys.executable, "-I", f"{K}/araclar/{y}/uret.py", "mat2", *ks]).returncode: sys.exit(1)
