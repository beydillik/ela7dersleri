# Matematik 2. dönem u8k9 — Eşitsizlik Yazma · İzle verisi (kitap s. 131–137; 1 Ocak 2027)
# Kitaptan: tünelde hız en fazla 70 (s. 133), b < 7 ve b ≤ 7 (s. 133), asansör 630 kg cümleleri (s. 134), Kerem 48 sn, Can 53 sn, Selin ikisinin arasında (s. 131), 200 kalori fasulye ve 3 dilim ekmek (s. 136).
# Kitap dışı: sayı doğrusunda gösterim (dolu nokta = sınır dâhil, içi boş halka = dâhil değil; u8k10 ile aynı) ve bölüm soruları.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_gez.py")).items() if not k.startswith("__")})
def dolu(x, y, r=10, renk=SARI): return f"<circle cx='{x:.1f}' cy='{y}' r='{r}' fill='{renk}' stroke='{KOYU}' stroke-width='2'/>"
def bos(x, y, r=10, renk=SARI): return f"<circle cx='{x:.1f}' cy='{y}' r='{r}' fill='{KOYU}' stroke='{renk}' stroke-width='4'/>"
def isin(x1, x2, y, renk=SARI, uc=True):
    k = 1 if x2 > x1 else -1
    return f"<path d='M{x1:.1f},{y} H{x2 - k * 8:.1f}' stroke='{renk}' stroke-width='8' stroke-linecap='round'/>" + (f"<polygon points='{x2 + k * 6:.1f},{y} {x2 - k * 10:.1f},{y - 11} {x2 - k * 10:.1f},{y + 11}' fill='{renk}'/>" if uc else "")
def eksen(X, L, y, s=18, x1=24, x2=356): return dogru(x1, x2, y, SOLUK) + "".join(cizik(X(v), y, 7, SOLUK) + yazi(None, X(v), y + 34, str(v), ACIK, s) for v in L)
def sayit(id_, X, v, y, s=18): return grup(id_, f"<rect x='{X(v) - 19:.1f}' y='{y + 14}' width='38' height='28' rx='8' fill='#26315a'/>" + yazi(None, X(v), y + 34, str(v), ACIK, s))

# 1. bölüm: en fazla 70
X = lambda v: 190 + (v - 70) * 6.4
levha = lambda t, x=70, y=66: f"<circle cx='{x}' cy='{y}' r='38' fill='#ffffff' stroke='#e03131' stroke-width='10'/>" + yazi(None, x, y + 10, t, KOYU, 28)
ads = [ad("Bir tünelin girişinde bu levha var. Hız en fazla 70 olabilir.", vurgu=["t-lev"]),
       ad("Tam 70 ile gidebilir miyiz? Evet. 70 burada sınır ve sınır da dâhil.", ac=["p-70"], vurgu=["p-70"]),
       ad("60 da olur, 50 de. Yani 70 ve ondan küçük bütün sayılar.", ac=["p-isin"], vurgu=["p-isin"]),
       ad("Hıza h diyelim. Kuralı şöyle yazarız: h ≤ 70.", ac=["e-h"], vurgu=["e-h"]),
       ad("İki tarafı böyle karşılaştıran yazıya eşitsizlik denir.", ac=["e-ad"], vurgu=["e-ad"]),
       ad("Akılda kalsın: En fazla dediysek sınırın üstüne çıkamayız.", vurgu=["t-lev", "p-70"]),
       ad("Şimdi sıra sende. Lunaparktaki bir trene binmek için boy en az 120 santimetre olmalı.", kapa=["t-lev", "t-eks", "s-60", "s-70", "s-80", "p-70", "p-isin", "e-h", "e-ad"], ac=["soruOrn"])]
B1 = bolum("Tünelde hız levhası", "70 yazan hız levhası ve sayı doğrusu",
     grup("t-lev", levha("70")) + grup("t-eks", eksen(X, [50, 90], 150)) + "".join(sayit(f"s-{v}", X, v, 150) for v in (60, 70, 80)) + grup("p-isin", isin(X(70), 34, 150), "iz-gizli") + grup("p-70", dolu(X(70), 150), "iz-gizli")
     + yazi("e-h", 240, 78, "h ≤ 70", SARI, 38, "iz-gizli") + yazi("e-ad", 180, 234, "eşitsizlik", ACIK, 24, "iz-gizli")
     + orn(f"<path d='M110,52 V218 M98,52 h24 M98,218 h24' stroke='{SARI}' stroke-width='4' stroke-linecap='round'/>", yazi(None, 66, 142, "120 cm", SARI, 21), f"<circle cx='176' cy='88' r='20' fill='#ffd7b0'/><path d='M150,218 V140 a26,26 0 0 1 52,0 V218 Z' fill='{MAV}'/>", yazi(None, 286, 120, "boy: b", ACIK, 24), yazi(None, 286, 156, "en az 120", ACIK, 22)),
     ads, {1: (190, 112), 3: (330, 110), 4: (284, 226)}, [1, 2, 3],
     {"soru": "Boy b santimetre ise hangisi doğru?", "secenekler": ["b ≥ 120", "b ≤ 120"], "dogru": 0, "ipucu": "130 santimetre boyundaki biri trene binebilir mi?"},
     {"sonra": 2, "soru": "Bu tünelde hangi hız yasak? Dokun.", "hedef": "s-80", "dokun": ["s-60", "s-70", "s-80"]})

# 2. bölüm: sınır dâhil mi? (b < 7, b ≤ 7)
X2 = lambda v: 190 + (v - 7) * 42
ads = [ad("b < 7 yazdık. b sayısı 7'den küçük demek.", ac=["e-kuc", "p-isin"], vurgu=["e-kuc"]),
       ad("6 olur. 6,9 bile olur. Ama 7 olmaz. 7'ye içi boş bir halka koyalım.", ac=["p-bos"], vurgu=["p-bos"]),
       ad("Şimdi işaretin altına bir çizgi ekliyorum: b ≤ 7.", kapa=["e-kuc"], ac=["e-esit"], vurgu=["e-esit"]),
       ad("Bu çizgi, eşit de olabilir demek. Artık 7 de oluyor. Halkanın içi doldu.", ac=["p-dolu"], vurgu=["p-dolu"]),
       ad("Akılda kalsın: Çizgi varsa sınır dâhil, çizgi yoksa dâhil değil.", vurgu=["e-esit", "p-dolu"]),
       ad("Şimdi sıra sende. Halkaya ve okun yönüne iyi bak.", kapa=["t-eks", "s-5", "s-7", "s-9", "e-kuc", "e-esit", "p-isin", "p-bos", "p-dolu"], ac=["soruOrn"])]
B2 = bolum("İşaretin altındaki çizgi", "7 sayısında içi boş halka ve dolu nokta",
     yazi("e-kuc", 190, 72, "b &lt; 7", ACIK, 42, "iz-gizli") + yazi("e-esit", 190, 72, "b ≤ 7", SARI, 42, "iz-gizli") + grup("t-eks", eksen(X2, [4, 6, 8, 10], 140)) + "".join(sayit(f"s-{v}", X2, v, 140) for v in (5, 7, 9))
     + grup("p-isin", isin(X2(7) - 10, 34, 140, MAV), "iz-gizli") + grup("p-bos", bos(X2(7), 140, 11, MAV), "iz-gizli") + grup("p-dolu", dolu(X2(7), 140, 12), "iz-gizli")
     + orn(eksen(lambda v: 120 + (v - 4) * 42, range(2, 10), 130), isin(130, 350, 130, MAV), bos(120, 130, 11, MAV)),
     ads, {1: (222, 110), 2: (270, 60), 3: (222, 110)}, [1, 2, 3],
     {"soru": "Bu çizimi hangisi anlatır?", "secenekler": ["x ≥ 4", "x > 4"], "dogru": 1, "ipucu": "Halkanın içi boş mu, dolu mu? İçinin dolması ne demekti?"},
     {"sonra": 1, "soru": "b hangi sayı olabilir? Dokun.", "hedef": "s-5", "dokun": ["s-5", "s-7", "s-9"]})

# 3. bölüm: sınırdaki sayıyı dene (asansör)
kol = lambda x, y, w, h, t, r=TUR: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='4' fill='{r}' stroke='{KOYU}' stroke-width='2'/>" + yazi(None, x + w / 2, y + h / 2 + 6, t, KOYU, 16)
kabin = f"<path d='M95,18 V46' stroke='{SOLUK}' stroke-width='5'/><rect x='30' y='46' width='130' height='170' rx='8' fill='#26315a' stroke='#8fa0cc' stroke-width='5'/>"
ads = [ad("Asansörde bir yazı var: Yük 630 kilogramı geçmemeli. 630 kilogram dâhil mi, emin olamadın.", ac=["e-y1"], vurgu=["e-y1"]),
       ad("O zaman tam sınırdaki sayıyı dene. Asansöre tam 630 kilogram koyalım.", sinif={"d-yuk": "+b"}, ac=["d-yuk", "e-630"], vurgu=["d-yuk"]),
       ad("630'u geçti mi? Hayır, geçmedi. Demek ki 630 olur: x ≤ 630.", ac=["e-a"], vurgu=["e-a"]),
       ad("Yazı değişsin: Yük 630 kilogramdan az olmalı. Aynı yükü yine deneyelim.", kapa=["e-y1", "e-a"], ac=["e-y2"], vurgu=["e-y2", "d-yuk"]),
       ad("630, 630'dan az mı? Değil. Bu kez 630 olmaz: x < 630.", ac=["e-b"], vurgu=["e-b"]),
       ad("Akılda kalsın: Sözden emin değilsen sınırdaki sayıyı dene.", vurgu=["d-yuk"]),
       ad("Şimdi sıra sende. Serada sıcaklık 10 dereceden az olmamalı.", kapa=["t-kab", "d-yuk", "e-630", "e-y2", "e-b"], ac=["soruOrn"])]
B3 = bolum("Asansöre yük koyalım", "Asansör kabini ve tam 630 kilogram yük",
     grup("t-kab", kabin) + kayan("d-yuk", kol(50, 166, 90, 44, "330 kg") + kol(56, 122, 78, 44, "300 kg", MAV), (1, 0, 0, 1, 0, -60), cls="iz-gizli") + yazi("e-630", 95, 104, "630 kg", SARI, 21, "iz-gizli")
     + grup("e-y1", yazi(None, 278, 74, "630 kg'ı", ACIK, 24) + yazi(None, 278, 104, "geçmemeli", ACIK, 24), "iz-gizli") + yazi("e-a", 278, 166, "x ≤ 630", SARI, 32, "iz-gizli")
     + grup("e-y2", yazi(None, 278, 74, "630 kg'dan", ACIK, 24) + yazi(None, 278, 104, "az olmalı", ACIK, 24), "iz-gizli") + yazi("e-b", 278, 166, "x &lt; 630", SARI, 32, "iz-gizli")
     + orn(f"<rect x='88' y='50' width='26' height='140' rx='13' fill='#26315a' stroke='{ACIK}' stroke-width='4'/><circle cx='101' cy='200' r='24' fill='#e03131' stroke='{ACIK}' stroke-width='4'/><rect x='95' y='120' width='12' height='70' fill='#e03131'/><path d='M118,120 h16' stroke='{SARI}' stroke-width='4'/>", yazi(None, 164, 128, "10 °C", SARI, 22), yazi(None, 276, 92, "10 dereceden", ACIK, 21), yazi(None, 276, 120, "az olmamalı", ACIK, 21)),
     ads, {1: (186, 190), 2: (204, 206), 4: (204, 206)}, [0, 1, 2, 4],
     {"soru": "Serada sıcaklık tam 10 derece. Bu, kurala uyar mı?", "secenekler": ["Evet, uyar.", "Hayır, uymaz."], "dogru": 0, "ipucu": "10 derece, 10 dereceden az mı?"})

# 4. bölüm: iki sınır arası (yüzme)
X4 = lambda v: 190 + (v - 50.5) * 26
ads = [ad("Yüzme yarışında Kerem 48 saniyede birinci oldu. Can 53 saniyede üçüncü oldu.", ac=["e-ker", "e-can"], vurgu=["p-48", "p-53"]),
       ad("Selin ikisinin arasında, ikinci oldu. Süresini bilmiyoruz, x diyelim.", ac=["p-ara"], vurgu=["p-ara"]),
       ad("x, 48'den büyük ve 53'ten küçük. Birlikte yazalım: 48 < x < 53.", ac=["e-yaz"], vurgu=["e-yaz"]),
       ad("Selin Kerem'le aynı anda bitirmedi, Can'la da. O yüzden iki halkanın da içi boş.", vurgu=["p-48", "p-53"]),
       ad("Akılda kalsın: Harf ortada durur. Küçük sınır solda, büyük sınır sağda.", vurgu=["e-yaz"]),
       ad("Şimdi sıra sende. x bir tam sayı ve iki sınırın arasında.", kapa=["t-eks", "s-46", "s-50", "s-55", "p-48", "p-53", "p-ara", "e-ker", "e-can", "e-yaz"], ac=["soruOrn"])]
B4 = bolum("Selin kaçıncı saniyede?", "48 ile 53 arasında kalan süreler",
     grup("t-eks", eksen(X4, [48, 53], 130)) + "".join(sayit(f"s-{v}", X4, v, 130) for v in (46, 50, 55)) + grup("p-ara", isin(X4(48) + 10, X4(53) - 2, 130, TUR, False), "iz-gizli") + grup("p-48", bos(X4(48), 130, 11, MAV)) + grup("p-53", bos(X4(53), 130, 11, MAV))
     + yazi("e-ker", X4(48), 100, "Kerem", MAV, 18, "iz-gizli") + yazi("e-can", X4(53), 100, "Can", MAV, 18, "iz-gizli") + yazi("e-yaz", 190, 224, "48 &lt; x &lt; 53", SARI, 36, "iz-gizli")
     + orn(yazi(None, 190, 136, "11 &lt; x &lt; 14", ACIK, 42)),
     ads, {1: (330, 212), 2: (62, 212), 3: (190, 90)}, [0, 1, 2],
     {"soru": "x hangisi olabilir?", "secenekler": ["11", "13"], "dogru": 1, "ipucu": "İşaretlerin altında çizgi var mı? Sınırlar dâhil mi?"},
     {"sonra": 1, "soru": "Selin hangi sürede bitirmiş olabilir? Dokun.", "hedef": "s-50", "dokun": ["s-46", "s-50", "s-55"]})

# 5. bölüm: durumu eşitsizliğe çevir (200 + 3x ≤ 700; 1 kalori = 0,46 birim, dilim x temsilî)
ads = [ad("Orhan bir porsiyon fasulye ve üç dilim ekmek yedi. Fasulye 200 kalori.", vurgu=["k-fas"]),
       ad("Bir dilim ekmeğin kalorisini bilmiyoruz, x diyelim. Yediklerinin toplamı: 200 + 3x.", ac=["e-top"], vurgu=["e-top"]),
       ad("Toplam, 700 kaloriyi geçmedi. 700 burada sınır.", ac=["k-700"], vurgu=["k-700"]),
       ad("Geçmedi demek, en fazla demek. Öyleyse 200 + 3x ≤ 700.", kapa=["e-top"], ac=["e-son"], vurgu=["e-son"]),
       ad("Akılda kalsın: Önce toplamı yaz, sonra sınırla karşılaştır.", vurgu=["e-son"]),
       ad("Şimdi sıra sende. Çantada 2 kilogram kitap ve her biri x kilogram dört şişe var. Toplam 6 kilogramdan az.", kapa=["k-fas", "k-ekm", "k-700", "e-top", "e-son"], ac=["soruOrn"])]
B5 = bolum("Orhan'ın öğle yemeği", "200 kalorilik fasulye ve her biri x kalori olan üç dilim ekmek",
     grup("k-fas", karo(34, 84, 92, "200", YES, 48, 22)) + grup("k-ekm", "".join(karo(126 + i * 62, 84, 62, "x", TUR, 48, 22) for i in range(3))) + grup("k-700", kose(34, 356, 62, KIR) + yazi(None, 195, 48, "en çok 700", KIR, 20) + f"<path d='M356,62 V140' stroke='{KIR}' stroke-width='4' stroke-dasharray='6 6'/>", "iz-gizli")
     + yazi("e-top", 180, 192, "200 + 3x", ACIK, 34, "iz-gizli") + yazi("e-son", 180, 192, "200 + 3x ≤ 700", SARI, 34, "iz-gizli")
     + orn(karo(50, 84, 76, "2", YES, 48, 22), "".join(karo(126 + i * 44, 84, 44, "x", TUR, 48, 20) for i in range(4)), yazi(None, 180, 180, "toplam 6 kg'dan az", ACIK, 24)),
     ads, {0: (80, 58), 1: (304, 190), 2: (340, 166), 3: (48, 222)}, [1, 2, 3],
     {"soru": "Hangisi bu çantayı anlatır?", "secenekler": ["2 + 4x < 6", "2 + 4x ≤ 6"], "dogru": 0, "ipucu": "Toplam tam 6 kilogram olabilir mi?"},
     {"sonra": 1, "soru": "Kalorisini bildiğimiz yiyecek hangi parça? Dokun.", "hedef": "k-fas", "dokun": ["k-fas", "k-ekm"]})
IZLE = {"baslik": "Pisi sınırları çiziyor",
        "hap": [{"i": 0, "c": "Eşitsizlik, iki tarafı {küçük ya da büyük|tam eşit} diye karşılaştırır."}, {"i": 3, "c": "“En az” {büyük|küçük} veya eşittir, “en fazla” küçük veya eşittir demektir."}],
        "bolumler": [B1, B2, B3, B4, B5],
        "kartlar": {"Eşitsizlik": {"bolum": 0, "kadar": 5, "vurgu": ["e-h"], "klip": [3, 5]},
                    "En Az, En Fazla": {"bolum": 0, "kadar": 4, "vurgu": ["p-70", "p-isin"], "klip": [0, 4]},
                    "Küçüktür, Büyüktür": {"bolum": 1, "kadar": 2, "vurgu": ["p-bos"], "klip": [0, 2]},
                    "Eşit de Olabilir": {"bolum": 1, "kadar": 4, "vurgu": ["p-dolu", "e-esit"], "klip": [2, 5]},
                    "Geçmez, Az Değil": {"bolum": 2, "kadar": 3, "vurgu": ["e-a", "d-yuk"], "klip": [0, 5]},
                    "İki Sınır Arası": {"bolum": 3, "kadar": 3, "vurgu": ["e-yaz", "p-ara"], "klip": [0, 4]},
                    "Durumu Eşitsizliğe Çevirme": {"bolum": 4, "kadar": 4, "vurgu": ["e-son"], "klip": [0, 5]}}}
