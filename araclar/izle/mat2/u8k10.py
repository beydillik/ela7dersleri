# Matematik 2. dönem u8k10 — Eşitsizlik Çözme · İzle verisi (kitap s. 138–139, 141–142, 144)
# Kitaptan: iki tarafa aynı işlem ve eksi sayıyla çarpınca yönün dönmesi (s. 138, 139, 141), 2x + 3 < 15 ve 5 − 3x ≥ 14 çözümleri (s. 141).
# Kitap dışı: sayı doğrusunda gösterim (2 ve 5 noktaları, "ayna" görünüşü, x < 6 ışını) ve bölüm soruları.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})
soru = lambda t, s=40: "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, t, ACIK, s) + "</g>"
nokta = lambda x, y, renk, r=11: f"<circle cx='{x:.1f}' cy='{y}' r='{r}' fill='{renk}' stroke='{KOYU}' stroke-width='2'/>"
sayi = lambda x, y, t, renk=ACIK, s=18: yazi(None, round(x, 1), y, t, renk, s)

# 1. bölüm: 2 < 5; iki tarafa 3 ekle, 2 ile çarp
X1 = lambda v: 34 + v * 31
D1 = dogru(22, 364, 96) + "".join(cizik(X1(v), 96, 6) + sayi(X1(v), 126, str(v), SOLUK, 16) for v in range(11))
S1 = svg("Sıfırdan ona sayı doğrusu, 2 ve 5 işaretli", grup("t-d", D1) + grup("p-ilk", nokta(X1(2), 96, MAV) + nokta(X1(5), 96, TUR))
         + grup("o-top", yayok(X1(2), 80, X1(5) - 4, 80, 0, -44, MAV) + yayok(X1(5) + 4, 80, X1(8), 80, 0, -44, TUR) + sayi(X1(3.5), 42, "+ 3", MAV, 20) + sayi(X1(6.5), 42, "+ 3", TUR, 20), "iz-gizli")
         + grup("p-top", nokta(X1(5), 96, MAV) + nokta(X1(8), 96, TUR), "iz-gizli") + grup("p-carp", nokta(X1(4), 96, MAV) + nokta(X1(10), 96, TUR), "iz-gizli")
         + yazi("e-1", 176, 168, "2 &lt; 5", ACIK, 28, "iz-gizli") + yazi("e-2", 176, 204, "2 + 3 &lt; 5 + 3 → 5 &lt; 8", SARI, 24, "iz-gizli") + yazi("e-3", 176, 240, "2 · 2 &lt; 5 · 2 → 4 &lt; 10", SARI, 24, "iz-gizli") + soru("9 &lt; 13", 46) + pisi(*PB))
B1 = {"baslik": "Birlikte kayan noktalar", "sahne": S1, "adimlar": [
    ad("Sayı doğrusunda soldaki sayı daha küçüktür. Mavi nokta 2, turuncu nokta 5 sayısında. Yani 2 < 5.", ac=["e-1"], vurgu=["p-ilk"]),
    ad("İki sayıya da 3 ekleyelim. Noktalar birlikte sağa, aynı kadar kayar.", ac=["o-top"], vurgu=["o-top"]),
    ad("Mavi nokta yine solda. İşaretin yönü değişmedi: 5 < 8.", kapa=["p-ilk", "o-top"], ac=["p-top", "e-2"], vurgu=["p-top", "e-2"]),
    ad("Başa dönelim. Bu kez 2 ile 5 sayılarını artı 2 ile çarpalım. Mavi yine solda: 4 < 10.", kapa=["p-top"], ac=["p-carp", "e-3"], vurgu=["p-carp", "e-3"]),
    ad("Akılda kalsın: Aynı sayıyı ekler, çıkarır ya da artı sayıyla çarpar, bölersen yön aynı kalır.", vurgu=["e-2", "e-3"]),
    ad("Şimdi sıra sende.", kapa=["t-d", "p-carp", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "sor": {"soru": "İki taraftan da 4 çıkarınca hangisi doğru olur?", "secenekler": ["5 > 9", "5 < 9"], "dogru": 1, "ipucu": "Çıkarınca iki nokta da sola kayar. Hangisi solda kalır?"}}

# 2. bölüm: eksi 1 ile çarpınca ayna
X2 = lambda v: 193 + v * 27
D2 = dogru(18, 366, 96) + "".join(cizik(X2(v), 96, 9 if v == 0 else 5) + (sayi(X2(v), 126, "0", SOLUK, 17) if v == 0 else "") for v in range(-6, 7))
S2 = svg("Ortasında sıfır olan sayı doğrusu; 2 ve 5 ile eksi 2 ve eksi 5", grup("t-d", D2) + grup("p-ilk", nokta(X2(2), 96, MAV) + nokta(X2(5), 96, TUR) + sayi(X2(2), 126, "2", MAV, 20) + sayi(X2(5), 126, "5", TUR, 20))
         + grup("o-2", yayok(X2(2), 80, X2(-2), 80, 0, -34, MAV), "iz-gizli") + tikla("p-2", X2(-2) - 26, 76, 52, 62, nokta(X2(-2), 96, MAV) + sayi(X2(-2), 126, "−2", MAV, 20), "iz-gizli")
         + grup("o-5", yayok(X2(5), 80, X2(-5), 80, 0, -80, TUR), "iz-gizli") + tikla("p-5", X2(-5) - 26, 76, 52, 62, nokta(X2(-5), 96, TUR) + sayi(X2(-5), 126, "−5", TUR, 20), "iz-gizli")
         + yazi("e-1", 176, 172, "2 &lt; 5", ACIK, 30, "iz-gizli") + yazi("e-2", 176, 214, "−2 &gt; −5", SARI, 34, "iz-gizli") + yazi("e-3", 176, 248, "yön döndü", KIR, 21, "iz-gizli") + soru("3 &lt; 7", 46) + pisi(*PB))
B2 = {"baslik": "Aynadaki sayılar", "sahne": S2, "adimlar": [
    ad("Yine 2 < 5 ile başlayalım. Bu kez iki sayıyı da eksi 1 ile çarpalım.", ac=["e-1"], vurgu=["p-ilk"]),
    ad("Mavi nokta sıfırın öbür yanına geçti: eksi 2 oldu. Turuncu da geçti: eksi 5 oldu.", ac=["o-2", "p-2", "o-5", "p-5"], vurgu=["o-2", "o-5"]),
    ad("Turuncu nokta sıfırdan daha uzaktaydı. Şimdi en solda o var, yani küçük olan o.", kapa=["o-2", "o-5"], vurgu=["p-5"]),
    ad("Sayıların sırası döndü. İşareti de çeviririz: −2 > −5.", ac=["e-2", "e-3"], vurgu=["e-2"]),
    ad("Akılda kalsın: İki tarafı eksi sayıyla çarpar ya da bölersen işaret yön değiştirir.", vurgu=["e-2", "e-3"]),
    ad("Şimdi sıra sende. İki tarafı eksi 1 ile çarpacağız.", kapa=["t-d", "p-ilk", "p-2", "p-5", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 1, "soru": "Şimdi hangi nokta daha küçük? Dokun.", "hedef": "p-5", "dokun": ["p-2", "p-5"], "gizle": ["o-2", "o-5", "p-ilk"]},
  "sor": {"soru": "İki tarafı eksi 1 ile çarpınca hangisi doğru olur?", "secenekler": ["−3 > −7", "−3 < −7"], "dogru": 0, "ipucu": "İki sayıyı sayı doğrusunda sıfırın soluna koy. Hangisi daha solda?"}}

# 3. bölüm: 2x + 3 < 15
X3 = lambda v: 48 + (v - 3) * 46
S3 = svg("2x artı 3 küçüktür 15 eşitsizliğinin çözümü ve sayı doğrusu", grup("i-1", yazi(None, 176, 48, "2x + 3 &lt; 15", ACIK, 31))
         + grup("i-2", parca(76, 86, [("2x &lt; 12", ACIK, 122), ("(− 3)", KIR, 80)], 28), "iz-gizli") + grup("i-3", parca(76, 124, [("x &lt; 6", SARI, 122), ("(÷ 2)", KIR, 80)], 30), "iz-gizli")
         + grup("t-d", dogru(30, 330, 172) + "".join(cizik(X3(v), 172, 6) for v in range(3, 9)), "iz-gizli")
         + "".join(tikla(f"n-{v}", X3(v) - 13, 156, 26, 54, sayi(X3(v), 204, str(v), ACIK, 21), "iz-gizli") for v in (5, 6, 7)) + grup("n-o", "".join(sayi(X3(v), 204, str(v), SOLUK, 18) for v in (3, 4, 8)), "iz-gizli")
         + grup("e-isin", f"<path d='M{X3(6) - 11},172 H32' stroke='{SARI}' stroke-width='8' stroke-linecap='round'/><circle cx='{X3(6)}' cy='172' r='10' fill='{KOYU}' stroke='{SARI}' stroke-width='4'/>", "iz-gizli")
         + yazi("e-d", 176, 240, "x = 5: 2 · 5 + 3 = 13, 13 &lt; 15 ✓", YES, 20, "iz-gizli") + yazi("e-y", 176, 268, "x = 7: 2 · 7 + 3 = 17, 17 &lt; 15 ✗", KIR, 20, "iz-gizli") + soru("x + 4 &lt; 11", 44) + pisi(*PB))
B3 = {"baslik": "Denklem gibi çöz", "sahne": S3, "adimlar": [
    ad("2x + 3 < 15 eşitsizliğini çözelim. Denklemdeki gibi x yalnız kalsın istiyoruz.", vurgu=["i-1"]),
    ad("İki taraftan 3 çıkaralım, 2x < 12 kalır. Sonra iki tarafı 2'ye bölelim: x < 6.", ac=["i-2", "i-3"], vurgu=["i-3"]),
    ad("Denklemde x tek bir sayıydı. Burada x birçok sayı olabilir.", ac=["t-d", "n-5", "n-6", "n-7", "n-o"], vurgu=["i-3"]),
    ad("6 sayısından küçük her sayı olur. Bu sayıların hepsine aralık deriz. 6 olmaz, çünkü işaretin altında çizgi yok.", ac=["e-isin"], vurgu=["e-isin"]),
    ad("Deneyelim. x yerine 5 yazınca 13 < 15, doğru. x yerine 7 yazınca 17 < 15, yanlış.", ac=["e-d", "e-y"], vurgu=["e-d", "e-y"]),
    ad("Akılda kalsın: Denklem gibi çöz. Sonra bulduğun aralıktan bir sayı dene.", vurgu=["i-3", "e-d"]),
    ad("Şimdi sıra sende.", kapa=["i-1", "i-2", "i-3", "t-d", "n-5", "n-6", "n-7", "n-o", "e-isin", "e-d", "e-y"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 3], "ara": {"sonra": 2, "soru": "x yerine hangisi yazılabilir? Dokun.", "hedef": "n-5", "dokun": ["n-5", "n-6", "n-7"], "gizle": ["n-o"], "yanlis": "Aradığımız sayı 6'dan küçük olmalı."},
  "sor": {"soru": "x için hangisi doğrudur?", "secenekler": ["x > 7", "x < 7"], "dogru": 1, "ipucu": "İki taraftan 4 çıkar. Çıkarmada işaretin yönüne ne oluyordu?"}}

# 4. bölüm: 5 − 3x ≥ 14
S4 = svg("5 eksi 3x büyük veya eşittir 14 eşitsizliğinin çözümü", grup("i-1", yazi(None, 176, 48, "5 − 3x ≥ 14", ACIK, 31))
         + tikla("i-3x", 84, 66, 62, 44, yazi(None, 115, 98, "−3x", MAV, 30), "iz-gizli") + tikla("i-ge", 152, 66, 40, 44, yazi(None, 172, 98, "≥", ACIK, 32), "iz-gizli") + tikla("i-9", 198, 66, 40, 44, yazi(None, 218, 98, "9", ACIK, 30), "iz-gizli") + grup("n-5c", yazi(None, 292, 98, "(− 5)", KIR, 26), "iz-gizli")
         + grup("e-2", yazi(None, 115, 146, "x", MAV, 32) + yazi(None, 172, 146, "≤", SARI, 36) + yazi(None, 218, 146, "−3", ACIK, 30) + yazi(None, 292, 146, "(÷ −3)", KIR, 26), "iz-gizli")
         + grup("o-don", f"<circle cx='172' cy='135' r='21' fill='none' stroke='{SARI}' stroke-width='3.5'/>" + yazi(None, 172, 182, "yön döndü", SARI, 18), "iz-gizli")
         + grup("e-3", f"<rect x='36' y='196' width='286' height='66' rx='12' fill='#26315a'/>" + yazi(None, 179, 222, "x = −4: 5 + 12 = 17 ≥ 14 ✓", YES, 20) + yazi(None, 179, 250, "x = 0: 5 − 0 = 5 ≥ 14 ✗", KIR, 20), "iz-gizli") + soru("−2x &lt; 10", 44) + pisi(*PB))
B4 = {"baslik": "Harfin önünde eksi", "sahne": S4, "adimlar": [
    ad("5 − 3x ≥ 14 eşitsizliğini çözelim. Bu işaret, büyük veya eşittir demek.", vurgu=["i-1"]),
    ad("Önce iki taraftan 5 çıkaralım. −3x ≥ 9 kaldı. Çıkarma yaptık, yön aynı.", ac=["i-3x", "i-ge", "i-9", "n-5c"], vurgu=["n-5c"]),
    ad("Şimdi iki tarafı eksi 3'e bölelim. Eksi sayıya böldük, işaret döner: x ≤ −3.", ac=["e-2", "o-don"], vurgu=["o-don"]),
    ad("Deneyelim. x yerine eksi 4 yazınca 17 ≥ 14, doğru. x yerine 0 yazınca 5 ≥ 14, yanlış.", kapa=["o-don"], ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Eksi sayıyla çarptığın ya da böldüğün an işareti çevir.", vurgu=["e-2"]),
    ad("Şimdi sıra sende.", kapa=["i-1", "i-3x", "i-ge", "i-9", "n-5c", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 1, "soru": "Eksi 3'e bölünce hangisi yön değiştirecek? Dokun.", "hedef": "i-ge", "dokun": ["i-3x", "i-ge", "i-9"]},
  "sor": {"soru": "x için hangisi doğrudur?", "secenekler": ["x > −5", "x < −5"], "dogru": 0, "ipucu": "x yalnız kalsın diye iki tarafı hangi sayıya böleceksin? Bu sayı artı mı, eksi mi?"}}
IZLE = {"baslik": "Pisi işaretin yönünü izliyor", "karesiz": ["Harfliler İki Taraftaysa"],
        "hap": [{"i": 1, "c": "Eksi sayıyla çarpar ya da bölersen işaretin yönünü {çevir|koru}."}, {"i": 4, "c": "Bulduğun aralıktan bir sayı seç, {ilk|son} eşitsizlikte dene."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Ekle, Çıkar: Yön Aynı": {"bolum": 0, "kadar": 3, "vurgu": ["p-top"], "klip": [0, 3]},
                    "Artı Sayıyla Çarp, Böl": {"bolum": 0, "kadar": 4, "vurgu": ["p-carp"], "klip": [3, 5]},
                    "Eksi Sayıyla Çarp, Böl": {"bolum": 1, "kadar": 4, "vurgu": ["e-2"], "klip": [0, 5]},
                    "Eşitsizliği Çözme": {"bolum": 2, "kadar": 4, "vurgu": ["i-3"], "klip": [0, 4]},
                    "Bir Sayı Dene": {"bolum": 2, "kadar": 5, "vurgu": ["e-d"], "klip": [3, 6]},
                    "Harfin Önünde Eksi": {"bolum": 3, "kadar": 3, "vurgu": ["o-don"], "klip": [0, 4]}}}
