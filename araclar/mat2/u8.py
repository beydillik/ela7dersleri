"""Matematik 2. dönem 8. tema (cebir) konu dosyaları (u8k1–u8k4; 27 Aralık 2026).
Kullanım: python3 -I araclar/mat2/u8.py  → public/mat2/konular/u8k*.json; ardından kendiliğinden izle/uret.py (u8k2, u8k3) ve hizli/uret.py (u8k1, u8k4) çalışır.
Konu JSON'unu elle düzenleme; burada düzelt. Kitap: s. 95–109. Kitaptaki sayılar kullanılınca sayfa yazılı, öteki örnekler bizimdir (cevap anahtarı PDF'te yok).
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
for y, ks in (("izle", ["u8k2", "u8k3"]), ("hizli", ["u8k1", "u8k4"])):
    if subprocess.run([sys.executable, "-I", f"{K}/araclar/{y}/uret.py", "mat2", *ks]).returncode: sys.exit(1)
