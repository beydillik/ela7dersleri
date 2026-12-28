# Matematik 2. dönem u9k2 — Daire Diliminin Alanı · İzle verisi (kitap s. 179–185)
# Kitaptan: merkez açı ve eş dilim sayısı (s. 181, 182), yarıçap 4 cm ve 90° dilim (s. 184), r = 5 çemberi (s. 181), alanı 400 cm² daireden 50 cm² dilim (s. 183). 60° ve 120° örnekleri bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ort9.py")).items() if not k.startswith("__")})

def aci(x, y, t, a1=0, a2=90, r=24): return yayc(x, y, r, a1, a2, KIR, 4) + (T_(x + 44, y - 18, t, KOYU, 17) if t else "")
# 1. bölüm
S1 = svg("4 eş dilime ve 6 eş dilime bölünmüş iki daire", tikla("d-4", 16, 34, 156, 156, grup("t-tam", daire(94, 112, 74, "#46527e")) + sek(94, 112, 74, 0, 90, SARI) + aci(94, 112, "90°")) + grup("p-4", "".join(hat(94, 112, *[round(v, 1) for v in nok(94, 112, 74, a)], ACIK, 3) for a in (0, 90, 180, 270)), "iz-gizli")
         + tikla("d-6", 200, 34, 156, 156, pasta(278, 112, 74, 6, "#46527e", "#46527e") + sek(278, 112, 74, 0, 60, SARI) + aci(278, 112, "", 0, 60) + T_(302, 78, "60°", KOYU, 15), "iz-gizli") + SY("e-4", 94, 224, "360 ÷ 90 = 4 dilim", ACIK, 18) + SY("e-6", 272, 224, "360 ÷ 60 = 6 dilim", ACIK, 18) + soru("merkez açı 45°", s=38) + pisi(*PB))
B1 = {"baslik": "Dilimin köşesi", "sahne": S1, "adimlar": [
    ad("Pizza dilimini düşün. İki yarıçap ve aralarındaki yay, bir daire dilimi yapar.", vurgu=["d-4"]),
    ad("Dilimin dairenin merkezindeki açısına merkez açı denir. Burada 90°. Bütün daire 360°.", vurgu=["d-4"]),
    ad("Bu dilimden daireye kaç tane sığar? 360 ÷ 90 = 4 eş dilim.", ac=["p-4", "e-4"], vurgu=["e-4"]),
    ad("Merkez açı 60° olsaydı 360 ÷ 60 = 6 eş dilim çıkardı.", ac=["d-6", "e-6"], vurgu=["d-6", "e-6"]),
    ad("Akılda kalsın: Eş dilim sayısı = 360 ÷ merkez açı.", vurgu=["e-4", "e-6"]),
    ad("Şimdi sıra sende.", kapa=["d-4", "p-4", "d-6", "e-4", "e-6"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 3, "soru": "Hangi dairenin sarı dilimi daha küçük? Dokun.", "hedef": "d-6", "dokun": ["d-4", "d-6"]},
  "sor": {"soru": "Bu daireden kaç eş dilim çıkar?", "secenekler": ["6 dilim", "8 dilim"], "dogru": 1, "ipucu": "Bütün dairenin derecesini düşün. İçine kaç tane 45 sığar?"}}
# 2. bölüm
S2 = svg("Yarıçapı 4 cm dairenin 90 derecelik dilimi", grup("t-d", daire(92, 124, 72, "#46527e") + sek(92, 124, 72, 0, 90, SARI) + yayc(92, 124, 22, 0, 90, KIR, 4) + T_(131, 108, "90°", KOYU, 17) + T_(128, 144, "4 cm", ACIK, 17)) + tikla("y-yar", 78, 56, 26, 36, hat(92, 124, 92, 52, YES, 6)) + tikla("y-yay", 128, 54, 36, 34, yayc(92, 124, 72, 3, 87, KIR, 7))
         + SY("e-1", 282, 62, "daire: 3 · 4 · 4 = 48", ACIK, 19) + SY("e-2", 282, 102, "360 ÷ 90 = 4 dilim", ACIK, 19) + SY("e-3", 282, 146, "48 ÷ 4 = 12 cm²", SARI, 23) + grup("e-4", T_(110, 252, "48 ·", ACIK, 24) + kesr(162, 245, "90", "360", ACIK, 21) + T_(238, 252, "= 12 cm²", ACIK, 24), "iz-gizli") + soru("daire = 300 cm²", "merkez açı 60°", s=32) + pisi(*PB))
B2 = {"baslik": "Bir dilimin payı", "sahne": S2, "adimlar": [
    ad("Yarıçap 4 santimetre, merkez açı 90°. Sarı dilimin alanını arıyoruz.", vurgu=["t-d"]),
    ad("Önce bütün dairenin alanı. Pi sayısını 3 al: 3 · 4 · 4 = 48 cm².", ac=["e-1"], vurgu=["e-1"]),
    ad("Daireden kaç eş dilim çıkar? 360 ÷ 90 = 4 dilim.", ac=["e-2"], vurgu=["e-2"]),
    ad("Alanı 4 eş dilime paylaştır: 48 ÷ 4 = 12 cm².", ac=["e-3"], vurgu=["e-3"]),
    ad("Bunu kesirle de yazarız. 360 derecenin 90 derecesi, dairenin çeyreğidir.", ac=["e-4"], vurgu=["e-4"]),
    ad("Akılda kalsın: Dilimin alanı = dairenin alanı ÷ eş dilim sayısı.", vurgu=["e-3"]),
    ad("Şimdi sıra sende.", kapa=["t-d", "y-yar", "y-yay", "e-1", "e-2", "e-3", "e-4"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 2, "soru": "Dilimin yayı hangi çizgi? Dokun.", "hedef": "y-yay", "dokun": ["y-yar", "y-yay"]},
  "sor": {"soru": "Dilimin alanı kaç cm²?", "secenekler": ["50 cm²", "60 cm²"], "dogru": 0, "ipucu": "Önce kaç eş dilim çıktığını bul, sonra alanı paylaştır."}}
# 3. bölüm
S3 = svg("Çemberin 120 derecelik yayı", grup("t-d", daire(92, 118, 72, "#46527e") + sek(92, 118, 72, 0, 120, SARI, op=.35) + T_(122, 112, "120°", ACIK, 18) + T_(68, 92, "5 cm", ACIK, 15)) + grup("t-yay", yayc(92, 118, 72, 0, 120, KIR, 8)) + SY("e-1", 280, 62, "çember: 2 · 3 · 5 = 30 cm", ACIK, 17) + SY("e-2", 280, 102, "360 ÷ 120 = 3 yay", ACIK, 19) + SY("e-3", 280, 146, "30 ÷ 3 = 10 cm", SARI, 24)
         + sec(("n-uz", "n-al"), 212, ("2 · π · r", "π · r²"), 112, x0=50, s=20) + soru("çember = 24 cm", "merkez açı 90°", s=32) + pisi(*PB))
B3 = {"baslik": "Kırmızı yay ne kadar?", "sahne": S3, "adimlar": [
    ad("Bu kez alanı değil, kırmızı yayın uzunluğunu arıyoruz. Yarıçap 5 santimetre.", vurgu=["t-yay"]),
    ad("Önce bütün çemberin uzunluğu gerekiyor. Hangi kuralı kullanacağız?", ac=["n-uz", "n-al"], vurgu=["n-uz", "n-al"]),
    ad("Çemberin uzunluğu 2 · 3 · 5 = 30 santimetre.", kapa=["n-uz", "n-al"], ac=["e-1"], vurgu=["e-1"]),
    ad("Merkez açı 120°. 360 ÷ 120 = 3 eş yay var.", ac=["e-2"], vurgu=["e-2"]),
    ad("30 santimetreyi 3 yaya paylaştır: 10 santimetre.", ac=["e-3"], vurgu=["e-3", "t-yay"]),
    ad("Akılda kalsın: Yay için çemberin uzunluğunu, dilim için dairenin alanını paylaştır.", vurgu=["t-yay"]),
    ad("Şimdi sıra sende.", kapa=["t-d", "t-yay", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [2, 3, 4], "ara": {"sonra": 1, "soru": "Çemberin uzunluğu hangi kuralla bulunur? Dokun.", "hedef": "n-uz", "dokun": ["n-uz", "n-al"]},
  "sor": {"soru": "Yay kaç cm?", "secenekler": ["6 cm", "4 cm"], "dogru": 0, "ipucu": "Çemberden kaç eş yay çıkar? Uzunluğu o kadar yaya paylaştır."}}
# 4. bölüm
S4 = svg("Alanı 400 santimetrekare dairenin 50 santimetrekarelik dilimi", grup("t-d", daire(92, 112, 72, "#46527e") + T_(80, 152, "400 cm²", ACIK, 18)) + grup("t-1", sek(92, 112, 72, 0, 45, SARI) + T_(116, 70, "50", KOYU, 18)) + grup("t-2", sek(92, 112, 72, 0, 90, SARI) + T_(122, 90, "100", KOYU, 20), "iz-gizli")
         + SY("e-1", 278, 62, "400 ÷ 50 = 8 dilim", ACIK, 20) + SY("e-2", 278, 104, "360 ÷ 8 = 45°", SARI, 24) + SY("e-3", 278, 146, "90° → 100 cm²", ACIK, 21) + sec(("n-a", "n-b"), 212, ("360 ÷ 8", "50 ÷ 8"), 112, x0=50, s=20) + soru("daire = 90 cm²", "dilim = 30 cm²", s=32) + pisi(*PB))
B4 = {"baslik": "Açı kayıp", "sahne": S4, "adimlar": [
    ad("Dairenin alanı 400 cm², sarı dilimin alanı 50 cm². Merkez açı kaç derece?", vurgu=["t-1"]),
    ad("Daireye bu dilimden kaç tane sığar? 400 ÷ 50 = 8 dilim.", ac=["e-1"], vurgu=["e-1"]),
    ad("Açıyı bulmak için hangi işlemi yapalım? Kutulara bak.", ac=["n-a", "n-b"], vurgu=["n-a", "n-b"]),
    ad("360 dereceyi 8 dilim paylaşır. Her birine 45° düşer.", kapa=["n-a", "n-b"], ac=["e-2"], vurgu=["e-2"]),
    ad("Açıyı 2 katına çıkaralım: 90°. Yan yana iki dilim oldu, alan da 100 cm².", kapa=["t-1"], ac=["t-2", "e-3"], vurgu=["t-2", "e-3"]),
    ad("Akılda kalsın: Yarıçap aynıyken açı 2 katına çıkarsa dilimin alanı da 2 katına çıkar.", vurgu=["t-2"]),
    ad("Şimdi sıra sende.", kapa=["t-d", "t-2", "e-1", "e-2", "e-3"], ac=["soruOrn"]),
  ], "ozet": [1, 3, 4], "ara": {"sonra": 2, "soru": "Merkez açıyı hangi işlem verir? Dokun.", "hedef": "n-a", "dokun": ["n-a", "n-b"]},
  "sor": {"soru": "Merkez açı kaç derece?", "secenekler": ["30°", "120°"], "dogru": 1, "ipucu": "Önce daireye kaç dilim sığdığını bul. 360 dereceyi onlar paylaşır."}}
IZLE = {"baslik": "Pisi pizzayı paylaştırıyor", "karesiz": ["Dilimden Açıya"],
        "hap": [{"i": 0, "c": "Eş dilim sayısı = {360|180} ÷ merkez açı."}, {"i": 2, "c": "Yay için {çemberin uzunluğunu|dairenin alanını}, dilim için dairenin alanını paylaştır."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Merkez Açı": {"bolum": 0, "kadar": 2, "vurgu": ["d-4"], "klip": [0, 2]}, "Kaç Eş Dilim?": {"bolum": 0, "kadar": 4, "vurgu": ["e-4", "e-6"], "klip": [2, 5]},
                    "Daire Diliminin Alanı": {"bolum": 1, "kadar": 4, "vurgu": ["e-3"], "klip": [1, 5]}, "Yay Uzunluğu": {"bolum": 2, "kadar": 5, "vurgu": ["e-3"], "klip": [2, 6]}, "Açı 2 Katına Çıkarsa": {"bolum": 3, "kadar": 5, "vurgu": ["t-2"], "klip": [4, 6]}}}
