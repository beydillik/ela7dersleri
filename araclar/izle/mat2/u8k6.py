# Matematik 2. dönem u8k6 — Denklem Çözme: Eşitliği Koru · İzle verisi (kitap s. 115–120)
# Kitaptan: halter diskleri a + 10 = 30, 4b = 60, 3c + 1 = 15 + 1 (s. 115, 116), eşitliğin korunumu (s. 117), 2x − 7 = 11 kısa yolu (s. 120). Bölüm soruları bizimdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cebir.py")).items() if not k.startswith("__")})
soru = lambda t, s=40: "<g id='soruOrn' class='iz-gizli'>" + yazi(None, 200, 130, t, ACIK, s) + "</g>"
GRI = "#c9d2ea"

# 1. bölüm: a + 10 = 10 + 10 + 10
S1 = svg("Solunda a ve 10, sağında üç tane 10 kilogramlık disk olan halter", grup("t-bar", halter()) + tikla("d-a", 66, 40, 38, 96, disk(68, 88, "a")) + tikla("d-10", 110, 40, 38, 96, disk(112, 88, "10", YES)) + grup("d-s", disk(228, 88, "10", YES) + disk(264, 88, "10", YES)) + grup("d-s1", disk(300, 88, "10", YES))
         + grup("c-iki", capraz(112, 42, 32, 92) + capraz(300, 42, 32, 92), "iz-gizli")
         + yazi("e-1", 176, 172, "a + 10 = 30", ACIK, 28, "iz-gizli") + grup("e-2", parca(26, 212, [("a + 10", ACIK, 88), ("− 10", KIR, 60), ("= 30", ACIK, 66), ("− 10", KIR, 60)], 25), "iz-gizli") + yazi("e-3", 176, 254, "a = 20", SARI, 30, "iz-gizli") + soru("x + 6 = 15") + pisi(*PB))
B1 = {"baslik": "Halter dengede", "sahne": S1, "adimlar": [
    ad("Bir halterin iki yanındaki kütleler eşit olmalı. Solda a kilogramlık mavi disk ve 10 kilogramlık yeşil disk var.", vurgu=["d-a", "d-10"]),
    ad("Sağda 10 kilogramlık üç yeşil disk var. Yani a + 10 = 30.", ac=["e-1"], vurgu=["d-s", "d-s1"]),
    ad("Yalnız soldan disk çıkarırsak denge bozulur. İki yandan da 10 çıkaralım.", ac=["c-iki", "e-2"], vurgu=["c-iki"]),
    ad("Solda yalnız a kaldı. Sağda 20 var. Mavi disk 20 kilogram.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Eşitliğin iki tarafına aynı işlemi yaparsan eşitlik bozulmaz.", vurgu=["e-2"]),
    ad("Şimdi sıra sende. x harfini yalnız bırakacağız.", kapa=["t-bar", "d-a", "d-10", "d-s", "d-s1", "c-iki", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 1, "soru": "Solda hangi diski çıkarınca a yalnız kalır?", "hedef": "d-10", "dokun": ["d-a", "d-10"]},
  "sor": {"soru": "x harfini yalnız bırakmak için ne yaparız?", "secenekler": ["İki taraftan 6 çıkarırız.", "İki tarafa 6 ekleriz."], "dogru": 0, "ipucu": "x'in yanındaki sayı orada toplanıyor. Halterde ne yapmıştık?"}}

# 2. bölüm: 4b = 60
S2 = svg("Solunda dört turuncu disk, sağında 60 kilogram olan halter", grup("t-bar", halter()) + grup("d-4", "".join(disk(28 + i * 34, 88, "b", TUR, 30) for i in range(4))) + grup("d-60", "".join(disk(228 + i * 40, 88, "20", MAV, 34) for i in range(3)))
         + yazi("e-1", 176, 172, "4b = 60", ACIK, 29, "iz-gizli") + grup("e-2", parca(60, 212, [("4b", ACIK, 42), ("÷ 4", KIR, 54), ("= 60", ACIK, 72), ("÷ 4", KIR, 54)], 26), "iz-gizli") + yazi("e-3", 176, 254, "b = 15", SARI, 30, "iz-gizli") + soru("5k = 40", 46) + pisi(*PB))
B2 = {"baslik": "Dört turuncu disk", "sahne": S2, "adimlar": [
    ad("Bu kez solda dört eş turuncu disk var. Her biri b kilogram, hepsi 4b eder.", vurgu=["d-4"]),
    ad("Sağda üç mavi disk var: 3 çarpı 20, 60 kilogram. Denklem 4b = 60.", ac=["e-1"], vurgu=["d-60"]),
    ad("b burada 4 ile çarpılıyor. Çarpmanın tersi bölme. İki tarafı 4'e bölelim.", ac=["e-2"], vurgu=["e-2"]),
    ad("Bir turuncu disk 15 kilogram.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Harfi yalnız bırakmak için yanındaki işlemin tersini yap.", vurgu=["e-2"]),
    ad("Şimdi sıra sende.", kapa=["t-bar", "d-4", "d-60", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "sor": {"soru": "5k = 40 ise k kaçtır?", "secenekler": ["35", "8"], "dogru": 1, "ipucu": "k burada 5 ile çarpılıyor. Bunun tersi hangi işlem?"}}

# 3. bölüm: 3c + 1 = 16
S3 = svg("Solunda üç gri disk ve 1, sağında 15 ve 1 kilogram olan halter", grup("t-bar", halter()) + tikla("d-c", 22, 48, 106, 80, "".join(disk(26 + i * 34, 88, "c", GRI, 30, 72) for i in range(3))) + tikla("d-1", 136, 56, 30, 64, disk(139, 88, "1", YES, 24, 52)) + grup("d-15", disk(256, 88, "15", TUR, 36)) + grup("d-s1", disk(228, 88, "1", YES, 24, 52))
         + grup("c-iki", capraz(139, 62, 24, 52) + capraz(228, 62, 24, 52), "iz-gizli")
         + yazi("e-1", 176, 170, "3c + 1 = 16", ACIK, 28, "iz-gizli") + grup("e-2", parca(84, 208, [("3c = 15", ACIK, 104), ("(− 1)", KIR, 80)], 27), "iz-gizli") + grup("e-3", parca(84, 246, [("c = 5", SARI, 104), ("(÷ 3)", KIR, 80)], 27), "iz-gizli") + soru("2x + 5 = 17") + pisi(*PB))
B3 = {"baslik": "İki adım", "sahne": S3, "adimlar": [
    ad("Solda üç gri disk ve 1 kilogramlık küçük disk var. Sağda 15 ve 1 kilogram var.", vurgu=["d-c", "d-1", "d-15", "d-s1"]),
    ad("Önce sadeleştirelim: c + c + c = 3c ve 15 + 1 = 16. Denklem 3c + 1 = 16.", ac=["e-1"], vurgu=["e-1"]),
    ad("Önce iki yandan 1 çıkaralım. 3c = 15 kaldı.", ac=["c-iki", "e-2"], vurgu=["c-iki", "e-2"]),
    ad("Şimdi iki tarafı 3'e bölelim. Bir gri disk 5 kilogram.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Önce toplanan ya da çıkarılan sayıyı, sonra çarpanı yok et.", vurgu=["e-2", "e-3"]),
    ad("Şimdi sıra sende. Burada da iki adım var.", kapa=["t-bar", "d-c", "d-1", "d-15", "d-s1", "c-iki", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 1, 2], "ara": {"sonra": 1, "soru": "3c yalnız kalsın. Soldan hangisini çıkarırız? Dokun.", "hedef": "d-1", "dokun": ["d-c", "d-1"]},
  "sor": {"soru": "Hangisiyle başlamak daha kolay?", "secenekler": ["İki taraftan 5 çıkarmakla", "İki tarafı 5'e bölmekle"], "dogru": 0, "ipucu": "Halterde önce hangi disk gitmişti: harfli olan mı, harfsiz olan mı?"}}

# 4. bölüm: 2x − 7 = 11, kısa yol ve sağlama
S4 = svg("2x eksi 7 eşittir 11 denklemi", tikla("i-2x", 96, 34, 50, 46, yazi(None, 120, 70, "2x", MAV, 34)) + tikla("i-7", 152, 34, 58, 46, yazi(None, 181, 70, "− 7", KIR, 34)) + yazi("t-es", 226, 70, "=", ACIK, 34) + tikla("i-11", 244, 34, 48, 46, yazi(None, 268, 70, "11", ACIK, 34))
         + grup("o-1", yayok(184, 34, 306, 36, 0, -22, SARI) + yazi(None, 322, 70, "+ 7", SARI, 34) + f"<rect x='154' y='36' width='56' height='44' fill='{KOYU}' fill-opacity='.62'/><path d='M156,74 L206,44' stroke='{KIR}' stroke-width='4' stroke-linecap='round'/>", "iz-gizli")
         + yazi("e-1", 176, 116, "2x = 11 + 7 = 18", ACIK, 27, "iz-gizli") + yazi("e-2", 176, 152, "x = 9", SARI, 30, "iz-gizli")
         + grup("e-3", f"<rect x='40' y='176' width='272' height='78' rx='12' fill='#26315a'/>" + yazi(None, 176, 206, "2 · 9 − 7 = 18 − 7 = 11", ACIK, 22) + yazi(None, 176, 240, "11 = 11, doğru!", YES, 22), "iz-gizli") + soru("3x − 2 = 10") + pisi(*PB))
B4 = {"baslik": "Kısa yol", "sahne": S4, "adimlar": [
    ad("Şimdi denklemimiz 2x − 7 = 11. Yine x yalnız kalsın istiyoruz.", vurgu=["i-2x", "i-7", "i-11"]),
    ad("İki tarafa 7 eklesek solda 2x kalır. Sağda 11 + 7 olur.", vurgu=["i-7"]),
    ad("Kısaca şöyle yazarız: Eksi 7, öteki tarafa artı 7 olarak geçer.", ac=["o-1"], vurgu=["o-1"]),
    ad("2x = 18. İki tarafı 2'ye bölünce x = 9.", ac=["e-1", "e-2"], vurgu=["e-2"]),
    ad("Kontrol için x yerine 9 yazalım. İki taraf da 11 çıktı.", ac=["e-3"], vurgu=["e-3"]),
    ad("Akılda kalsın: Terim, öteki tarafa ters işlemle geçer. Sonucu yerine yaz, kontrol et.", vurgu=["o-1", "e-3"]),
    ad("Şimdi sıra sende.", kapa=["i-2x", "i-7", "t-es", "i-11", "o-1", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 3], "ara": {"sonra": 1, "soru": "x yalnız kalsın. Solda önce hangi terim gitmeli?", "hedef": "i-7", "dokun": ["i-2x", "i-7"]},
  "sor": {"soru": "−2 öteki tarafa geçince denklem nasıl olur?", "secenekler": ["3x = 10 − 2", "3x = 10 + 2"], "dogru": 1, "ipucu": "İki tarafa hangi sayıyı eklersek sol tarafta yalnız 3x kalır?"}}
IZLE = {"baslik": "Pisi dengeyi koruyor",
        "hap": [{"i": 0, "c": "Eşitliğin iki tarafına {aynı|farklı} işlemi yaparsan eşitlik bozulmaz."}, {"i": 5, "c": "Terim, öteki tarafa {ters|aynı} işlemle geçer."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Eşitliği Koru": {"bolum": 0, "kadar": 3, "vurgu": ["c-iki"], "klip": [0, 4]},
                    "Bilinmeyeni Yalnız Bırak": {"bolum": 0, "kadar": 4, "vurgu": ["e-3"], "klip": [1, 4]},
                    "Ters İşlem": {"bolum": 1, "kadar": 4, "vurgu": ["e-2"], "klip": [0, 4]},
                    "İki Adımda Çöz": {"bolum": 2, "kadar": 4, "vurgu": ["e-2", "e-3"], "klip": [0, 4]},
                    "Önce Sadeleştir": {"bolum": 2, "kadar": 2, "vurgu": ["e-1"], "klip": [0, 2]},
                    "Karşıya Geçirme": {"bolum": 3, "kadar": 3, "vurgu": ["o-1"], "klip": [0, 3]},
                    "Yerine Yaz, Kontrol Et": {"bolum": 3, "kadar": 5, "vurgu": ["e-3"], "klip": [3, 5]}}}
