"""Matematik 2. dönem 7. tema (olasılık) konu dosyaları (u7k1–u7k4; 27 Aralık 2026).
Kullanım: python3 -I araclar/mat2/u7.py  → public/mat2/konular/u7k*.json; ardından kendiliğinden izle/uret.py (u7k1, u7k4) ve hizli/uret.py (u7k2, u7k3) çalışır.
Konu JSON'unu elle düzenleme; burada düzelt. Kitap: s. 75–87. Kitaptaki sayılar kullanılınca sayfa yazılı, öteki örnekler bizimdir (cevap anahtarı PDF'te yok).
Yazım: olasılık kesri [[3/5]] (sesli "5'te 3"), yüzde "%60"."""
import json, math, os, re, runpy, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
globals().update({k: v for k, v in runpy.run_path(f"{K}/araclar/izle/mat2/_olasilik.py").items() if not k.startswith("__")})
RENK = ["#1d8f80", "#2364c7", "#d9661f", "#c2255c", "#2f9e44", "#7048c8", "#b7791f"]
yz = lambda x, y, t, r=SARI, s=14, h="middle": yazi(None, x, y, t, r, s, "", h)
def kesirciz(x, y, a, b, renk=ACIK, s=26, w=30): return yz(x, y - 6, a, renk, s) + f"<path d='M{x - w / 2},{y} h{w}' stroke='{renk}' stroke-width='3' stroke-linecap='round'/>" + yz(x, y + s * .9, b, renk, s)

# ---------- kart çizimleri (120×120) ----------
kk = lambda L, y, k=9, d=22, x0=16, f=None: "".join(harfk(x0 + i * d, y, str(t), (f(t) if f else KAGIT), k) for i, t in enumerate(L))
KART = {
 "Deney ve Çıktı": kart(f"<path d='M20,58 q40,-60 80,0' stroke='{SOLUK}' stroke-width='3' stroke-dasharray='4 6' fill='none'/>", zar(60, 50, 5, 17), yz(60, 98, "bir çıktı: 5", ACIK, 15)),
 "Örnek Uzay": kart(f"<rect x='14' y='18' width='92' height='62' rx='10' fill='none' stroke='{SARI}' stroke-width='3'/>", *[zar(34 + (i % 3) * 26, 36 + (i // 3) * 26, i + 1, 10) for i in range(6)], yz(60, 103, "hepsi", SARI, 16)),
 "Olay": kart(*[zar(34 + (i % 3) * 26, 34 + (i // 3) * 30, i + 1, 10, MAV if i % 2 == 0 else "#7c86ad") for i in range(6)], yz(60, 103, "tek sayı", MAV, 16)),
 "Deneme Arttıkça": kart(dilim(34, 50, 20, [(23, MAV), (77, TUR)]), dilim(86, 50, 20, [(50, MAV), (50, TUR)]), yz(34, 90, "30", ACIK, 15), yz(86, 90, "10 000", ACIK, 15), yz(60, 109, "atış", SOLUK, 13)),
 "Teorik Olasılık": kart(yz(60, 46, "istenen", SARI, 19), f"<path d='M20,60 h80' stroke='{ACIK}' stroke-width='3.4' stroke-linecap='round'/>", yz(60, 84, "bütün", ACIK, 19)),
 "Üç Gösterim": kart(kesirciz(28, 56, "3", "5", ACIK, 22, 26), yz(78, 42, "0,6", MAV, 21), yz(78, 76, "%60", TUR, 21), yz(60, 104, "aynı olasılık", SARI, 13)),
 "Tümleyen Olay": kart(kk((2, 8), 42, 14, 34, 43, lambda t: MAV), kk((9, 11, 15), 82, 14, 34, 26, lambda t: TUR)),
 "Birlikte Örnek Uzay": kart(dilim(60, 56, 40, [(65, TUR), (35, MAV)]), yz(74, 74, "olmaz", KOYU, 13), yz(43, 48, "olur", KOYU, 13), yz(60, 114, "hepsi", SARI, 13)),
 "Toplam 1": kart(serit(14, 32, 92, 24, TUR, 10, 2), serit(14, 32, 64.4, 24, MAV, 7, 2), yz(60, 82, "0,7 + 0,3", ACIK, 17), yz(60, 105, "= 1", SARI, 20)),
 "Tümleyenin Olasılığı": kart(yz(28, 62, "1 −", ACIK, 22), kesirciz(66, 55, "2", "5", MAV, 20, 24), yz(94, 62, "= ?", SARI, 18), yz(60, 102, "bütünden çıkar", ACIK, 12)),
 "Yüzdeyle ve Ondalıkla": kart(yz(60, 46, "%100 − %40", ACIK, 16), yz(60, 68, "= %60", TUR, 18), yz(60, 100, "1 − 0,4 = 0,6", ACIK, 14)),
 "En Az 0, En Çok 1": kart(f"<path d='M22,58 H92' stroke='{ACIK}' stroke-width='3'/>", cizik(22, 58), cizik(92, 58), yz(22, 44, "0", ACIK, 18), yz(92, 44, "1", ACIK, 18), yz(24, 84, "olmaz", KIR, 12), yz(86, 84, "kesin olur", YES, 12)),
 "Eşit Olasılıklı Olaylar": kart(*[top(28 + i * 22, 40, MAV, 9) for i in range(4)], *[top(28 + i * 22, 66, TUR, 9) for i in range(4)], yz(60, 102, "4 = 4", SARI, 20)),
 "Çıktı Sayısı Farklıysa": kart(*[top(22 + i * 19, 40, PEM, 8) for i in range(5)], *[top(22 + i * 19, 64, SARI, 8) for i in range(2)], yz(60, 102, "5 > 2", ACIK, 20)),
 "Her Zaman %50 Değil": kart(dilim(60, 50, 34, [(1, KIR), (1, SARI), (1, MAV), (1, YES)]), yz(60, 107, "her biri %25", ACIK, 14)),
 "Önce Çıktıları Listele": kart(yz(60, 32, "çift", MAV, 15), kk((2, 4, 6), 54, 11, 28, 32, lambda t: MAV), yz(60, 84, "3'ten büyük", TUR, 14), kk((4, 5, 6), 102, 11, 28, 32, lambda t: TUR)),
 "Sayıları Eşitle": kart(*[top(22 + i * 19, 40, KIR, 8) for i in range(5)], *[top(22 + i * 19, 66, MAV, 8) for i in range(3)], f"<path d='M71,32 l16,16 M87,32 l-16,16 M90,32 l16,16 M106,32 l-16,16' stroke='{ACIK}' stroke-width='3' stroke-linecap='round'/>", yz(60, 102, "3 ve 3", SARI, 18)),
 "Çıktıları Yan Yana Yaz": kart(yz(60, 32, "1. olay", MAV, 14), kk((1, 3, 5), 52, 11, 28, 32, lambda t: MAV), yz(60, 82, "2. olay", TUR, 14), kk((2, 4, 6), 101, 11, 28, 32, lambda t: TUR)),
 "Ayrık Olaylar": kart(halka(34, 52, 21, MAV), halka(86, 52, 21, TUR), yz(60, 100, "ortak yok", SARI, 16)),
 "Ayrık Olmayan Olaylar": kart(halka(46, 52, 28, MAV), halka(76, 52, 28, TUR), top(61, 52, SARI, 8), yz(60, 103, "ortak var", SARI, 16)),
 "İki Halka": kart(halka(44, 54, 32, MAV), halka(76, 54, 32, TUR), yz(27, 60, "2", ACIK, 17), yz(60, 60, "6", SARI, 19), yz(94, 60, "9", ACIK, 17), yz(60, 107, "6: ortak", SARI, 14)),
 "Olay ve Tümleyeni": kart(serit(14, 36, 26, 34, MAV, 1, 4), serit(44, 36, 62, 34, TUR, 1, 4), yz(27, 59, "A", KOYU, 17), yz(75, 59, "A değil", KOYU, 14), yz(60, 100, "hep ayrık", SARI, 16)),
}
# ---------- soru çizimleri (300×180) ----------
SV = {
 "torba": gorsel("Torbada 4 mavi, 6 sarı top", torba(70, 16, 160, 146), *[top(x, y, c, 13) for x, y, c in ((118, 58, MAV), (150, 50, "#ffe066"), (184, 60, "#ffe066"), (98, 92, "#ffe066"), (132, 88, MAV), (166, 92, "#ffe066"), (200, 96, MAV), (112, 126, "#ffe066"), (148, 130, "#ffe066"), (184, 126, MAV))]),
 "kart5": gorsel("Üzerinde 3, 4, 7, 10 ve 12 yazan beş kart", kk((3, 4, 7, 10, 12), 90, 22, 52, 46)),
 "cark": gorsel("8 eş bölmeli çark: üç bölmede 10, üç bölmede 20, iki bölmede 30 yazıyor", dilim(150, 94, 74, [(1, c) for c in (MAV, TUR, YES, MAV, TUR, MAV, TUR, YES)]), *[yz(round(150 + 48 * math.sin((i + .5) * math.pi / 4), 1), round(99 - 48 * math.cos((i + .5) * math.pi / 4), 1), t, KOYU, 17) for i, t in enumerate(("10", "20", "30", "10", "20", "10", "20", "30"))], f"<polygon points='150,30 142,10 158,10' fill='{KIR}'/>"),
 "halka": gorsel("A halkasında 4, 8; B halkasında 9, 15; iki halkanın kesiştiği yerde 12 ve 24 var", halka(116, 94, 66, MAV), halka(184, 94, 66, TUR), yz(80, 30, "A", MAV, 18), yz(222, 30, "B", TUR, 18), *[yz(x, y, t, ACIK, 20) for t, x, y in (("4", 76, 84), ("8", 82, 124), ("9", 224, 84), ("15", 216, 124), ("12", 150, 84), ("24", 150, 122))]),
}
S = lambda soru, sec, dogru, ipucu, acik, kav=None, **k: {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k}
N = lambda soru, cevap, ipucu, acik, adim, kav=None, **k: {"soru": soru, "cevap": str(cevap), "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k, "yardim": {"adimlar": adim}}
def KV(ad, aciklama, ek, akilda, soru, cozum=None): return {"ad": ad, "aciklama": aciklama, "ek": ek, "akilda": akilda, **({"cozum": cozum} if cozum else {}), "soru": soru}
CZ = lambda baslik, problem, adimlar, sonuc: {"baslik": baslik, "problem": problem, "adimlar": [{"metin": m, "islem": i} for m, i in adimlar], "sonuc": sonuc}

KONU = {}
KONU["u7k1"] = {"giris": "Para atınca yazı mı gelir, tura mı? Kesin bilemeyiz ama ne kadar olası olduğunu sayarak bulabiliriz. Önce dört sözcük: deney, çıktı, örnek uzay ve olay.",
 "kavramlar": [
  KV("Deney ve Çıktı", "Sonucunu önceden bilmediğimiz bir denemeyi yapıp sonucu gözlemlemek deneydir. Deneyde elde edilebilecek her sonuca çıktı denir.", "Sayı küpünü atıp üst yüze bakmak bir deneydir. 1, 2, 3, 4, 5 ve 6 bu deneyin çıktılarıdır. (s. 75)", "Yapılan deney, gelen çıktı",
     S("Torbada kırmızı ve mavi toplar var, birini çekiyoruz. Hangisi bu deneyin bir çıktısıdır?", ["Torbayı karıştırmak", "Mavi top gelmesi", "Topu torbaya atmak"], 1, "Bilgi kartında küp atılınca neler gelebiliyordu? Burada ne gelebilir?", "Çekince gelebilecek sonuçlardan biri mavi toptur. (s. 75)")),
  KV("Örnek Uzay", "Bir deneyin sonucunda elde edilebilecek çıktıların tamamına örnek uzay denir.", "Madenî para atma deneyinin örnek uzayı yazı ve turadır. İki çıktısı vardır. (s. 76)", "Bütün çıktılar",
     S("K, A ve R yazılı üç karttan biri çekilecek. Örnek uzay hangisidir?", ["Yalnız K", "K, A, R", "KAR sözcüğü"], 1, "Çekilen kartta neler yazabilir? Hepsini düşün.", "Çıktıların tamamı K, A ve R'dir. (s. 76)")),
  KV("Olay", "Örnek uzaydan, bizim ilgilendiğimiz çıktılara olay denir. Bir olayın bir ya da daha çok çıktısı olabilir.", "Sayı küpünde “3'ten küçük sayı gelmesi” bir olaydır. Çıktıları 1 ve 2'dir. (s. 75)", "İstediğimiz çıktılar",
     N("Sayı küpü atılıyor. “4'ten büyük sayı gelmesi” olayının kaç çıktısı vardır?", 2, "Küpün yüzlerini tek tek düşün.", "4'ten büyük olanlar 5 ve 6: 2 çıktı. (s. 75)", ["Küpte hangi sayılar var?", "4'ün kendisi 4'ten büyük mü?"])),
  KV("Deneme Arttıkça", "Az denemede sonuç şaşırtabilir. Deneme sayısı arttıkça gelen yüzde, beklenen olasılığa yaklaşır.", "Para 30 kez atılınca %77 yazı gelmiş. 1000 atışta %52, 10 000 atışta %50 olmuş. (s. 77, 78)", "Çok dene, yaklaş",
     S("Parayı 10 kez attık, %80 yazı geldi. Binlerce kez atarsak yazı yüzdesi hangisine yaklaşır?", ["%50", "%80", "%100"], 0, "Paranın kaç eş yüzü var?", "İki eş yüz var. Çok denemede yazı %50'ye yaklaşır. (s. 78)")),
  KV("Teorik Olasılık", "Olasılık, istenen çıktı sayısının bütün çıktı sayısına oranıdır. Çıktıların hepsinin gelme şansı aynıysa hiç deney yapmadan hesaplarız.", "BİLGE harfleri 5 eş kartta. E çekme olasılığı [[1/5]], sessiz harf çekme olasılığı [[3/5]]'tür. (s. 78)", "İstenen bölü bütün",
     S("Çark 7 eş bölmeli, 2 bölmesi sarı. İbrenin sarıda durma olasılığı kaçtır?", ["[[2/5]]", "[[7/2]]", "[[2/7]]"], 2, "Çarkta toplam kaç bölme var?", "İstenen 2, bütün 7 bölme: [[2/7]]. (s. 78)"),
     CZ("Say ve oranla", "Kutuda 2 kırmızı, 3 beyaz, 5 siyah düğme var. Bakmadan bir düğme çekiyoruz. Beyaz gelme olasılığı kaçtır?", [("Bütün çıktıları say.", "2 + 3 + 5 = 10"), ("İstenen çıktıları say.", "3 beyaz"), ("Üste isteneni, alta bütünü yaz.", "[[3/10]]")], "Beyaz gelme olasılığı [[3/10]]'tür.")),
  KV("Üç Gösterim", "Aynı olasılığı kesirle, ondalık sayıyla ya da yüzdeyle yazabiliriz. Paydayı 100 yapınca yüzdeyi okuruz.", "Paranın yazı gelme olasılığı [[1/2]], 0,50 ya da %50'dir. Üçü de aynıdır. (s. 78)", "Kesir, ondalık, yüzde",
     N("Bir olayın olasılığı [[1/5]]. Bu yüzde kaçtır?", 20, "5'i kaçla çarparsan 100 olur?", "1 · 20 = 20 ve 5 · 20 = 100: %20. (s. 78)", ["Yüzde yazarken paydada hangi sayı olur?", "Payda kaç katına çıktı? Pay da öyle büyür."])),
 ],
 "akildaKalsin": ["Deneyde elde edilebilecek her sonuca çıktı denir.", "Bütün çıktıların tamamına örnek uzay denir.", "İlgilendiğimiz çıktılara olay denir.", "Deneme arttıkça gelen yüzde beklenen olasılığa yaklaşır.", "Olasılık, istenen çıktı sayısının bütün çıktı sayısına oranıdır.", "Olasılığı kesir, ondalık ya da yüzde ile yazabiliriz."],
 "sorular": [
  N("Görseldeki torbadan bakmadan bir top çekiliyor. Mavi gelme olasılığı yüzde kaçtır?", 40, "Yüzde, kaç üzerinden söylenir?", "10 topun 4'ü mavi. [[4/10]] = [[40/100]] = %40. (s. 78)", ["Torbada toplam kaç top var, kaçı mavi?", "Payda 100 olsaydı pay kaç olurdu?"], "Üç Gösterim", svg=SV["torba"]),
  S("Haftanın günlerinden biri rastgele seçiliyor. “Hafta sonu olması” olayının çıktıları hangileridir?", ["Cumartesi ve pazar", "Pazartesi ve cumartesi", "Yedi günün hepsi"], 0, "Olay, örnek uzayın tamamı mı, bir bölümü mü?", "İlgilendiğimiz çıktılar cumartesi ve pazardır. (s. 75, 84)", "Olay"),
  S("Para 30 kez atıldı. Atışların %77'si yazı geldi. Ece “Demek ki yazının olasılığı daha büyük.” dedi. Hangisi doğrudur?", ["Ece haklı, yazı hep daha çok gelir.", "Az deneme yapıldı. İki yüzün olasılığı eşit.", "Bundan sonra yalnız tura gelir."], 1, "Atış sayısı 10 000 olunca ne olmuştu?", "Az denemede fark büyük olabilir. Eş yüzlü parada iki olasılık da %50'dir. (s. 77, 78)", "Deneme Arttıkça"),
  S("A, B, AB ve 0 grupları, kan grubu AB olan hastaya kan verebilir. Kan verecek kişinin grubu için örnek uzay hangisidir?", ["Yalnız AB", "A ve B", "A, B, AB, 0"], 2, "Hastanın grubu değil, verecek kişinin grubu soruluyor.", "Kan verebilecek bütün gruplar örnek uzayı oluşturur. (s. 76)", "Örnek Uzay"),
  S("Sınıfta 12 kız, 18 erkek var. Rastgele seçilen öğrencinin kız olma olasılığı kaçtır?", ["[[12/18]]", "[[18/30]]", "[[12/30]]"], 2, "Paydaya sınıfın hangi sayısı yazılır?", "Bütün sınıf 12 + 18 = 30 kişi. Olasılık [[12/30]]. (s. 78)", "Teorik Olasılık"),
  S("Hangisi deney değil, bir çıktıdır?", ["Sayı küpünü atıp üst yüze bakmak", "Küpün üst yüzüne 5 gelmesi", "Torbadan bir kart çekip okumak"], 1, "Hangisi yapılan iş değil, gelen sonuçtur?", "5 gelmesi, atış sonunda gelen sonuçlardan biridir. (s. 75)", "Deney ve Çıktı"),
  N("Kutuda 3 yeşil, 2 sarı, 5 mor kalem var. Rastgele bir kalem çekiliyor. Mor gelme olasılığını ondalık gösterimle yaz.", "0,5", "Paydası 10 olan bir kesir bulacaksın.", "[[5/10]] = 0,5. (s. 78)", ["Kutuda toplam kaç kalem var?", "Mor kalemlerin sayısı paya mı, paydaya mı yazılır?"], "Üç Gösterim"),
  S("Sayı küpünü üç kez attık, üçünde de 6 geldi. Dördüncü atışta 6 gelme olasılığı kaçtır?", ["[[1/6]]", "[[1/2]]", "0"], 0, "Küp, önceki atışları bilir mi?", "Küpün yine 6 eş yüzü var. Önceki atışlar olasılığı değiştirmez: [[1/6]]. (s. 78)", "Teorik Olasılık"),
 ]}
KONU["u7k2"] = {"giris": "“Yağmur yağar” ve “yağmur yağmaz”. İkisinden biri mutlaka olur. Bir olayın olmama durumunun da bir adı var: tümleyen olay.",
 "kavramlar": [
  KV("Tümleyen Olay", "Örnek uzayda bir olayın çıktıları dışında kalan bütün çıktılara o olayın tümleyeni denir.", "Kartlarda 2, 8, 9, 11 ve 15 var. Çift sayı çekme olayının çıktıları 2 ve 8'dir. Tümleyeninin çıktıları 9, 11 ve 15'tir. (s. 79)", "Dışında kalanların hepsi",
     S("Sayı küpünde “6 gelmesi” olayının tümleyeni hangisidir?", ["1 gelmesi", "1, 2, 3, 4 ya da 5 gelmesi", "Çift sayı gelmesi"], 1, "Olayın çıktısını kaldır. Geriye neler kaldı?", "6'nın dışında kalanların hepsi tümleyendir. (s. 79)")),
  KV("Birlikte Örnek Uzay", "Bir olayın çıktıları ile tümleyeninin çıktılarını birleştirirsek örnek uzayın tamamını elde ederiz.", "Türk alfabesinde 29 harf var. 8 sesli harfi ayırırsak geriye 21 sessiz harf kalır. 8 + 21 = 29. (s. 79)", "Olay + tümleyen = hepsi",
     N("Örnek uzayda 12 çıktı var. Bir olayın 5 çıktısı varsa tümleyeninin kaç çıktısı vardır?", 7, "5 çıktıyı ayırınca geriye ne kalır?", "12 − 5 = 7 çıktı. (s. 79)", ["Olay ile tümleyeni birlikte kaç çıktı?", "5'in üstüne kaç eklersen 12 olur?"])),
  KV("Toplam 1", "Bir olayın olasılığı ile tümleyeninin olasılığının toplamı 1'dir.", "Çekmecede 7 siyah, 3 gri çift çorap var. Siyah olma [[7/10]], siyah olmama [[3/10]]. Toplamı [[10/10]], yani 1. (s. 80)", "Olur + olmaz = 1",
     S("Bir maçı kazanma olasılığı ile kazanmama olasılığının toplamı kaçtır?", ["2", "0,5", "1"], 2, "Bilgi kartındaki çorapların iki olasılığını topla.", "Bir olay ile tümleyeninin olasılıkları toplamı 1'dir. (s. 80)")),
  KV("Tümleyenin Olasılığı", "Tümleyenin olasılığını bulmak için olayın olasılığını 1'den çıkarırız.", "Çift sayılı kart çekme olasılığı [[2/5]] ise çift olmama olasılığı 1 − [[2/5]] = [[3/5]]'tür. (s. 79)", "1'den çıkar",
     S("Bir olayın olasılığı [[3/8]]. Tümleyeninin olasılığı kaçtır?", ["[[5/8]]", "[[3/5]]", "[[8/3]]"], 0, "1'i, paydası 8 olan bir kesir gibi düşün.", "[[8/8]] − [[3/8]] = [[5/8]]. (s. 80)"),
     CZ("Olmama olasılığı", "20 biletten 6'sı ödüllü. Rastgele bir bilet çekiyoruz. Ödülsüz bilet gelme olasılığı kaçtır?", [("Ödüllü çekme olasılığını yaz.", "[[6/20]]"), ("1'i, paydası 20 olan kesir olarak yaz.", "1 = [[20/20]]"), ("Çıkar.", "[[20/20]] − [[6/20]] = [[14/20]]")], "Ödülsüz gelme olasılığı [[14/20]]'tür. Sayarak da bulursun: 14 ödülsüz bilet var.")),
  KV("Yüzdeyle ve Ondalıkla", "Olasılık yüzdeyle verildiyse %100'den, ondalıkla verildiyse 1'den çıkarırız.", "Olma olasılığı 0,7 ise olmama olasılığı 0,3'tür. Yüzdeyle: %70 ve %30. (s. 81)", "%100'den ya da 1'den çıkar",
     N("Yağmur yağma olasılığı %35. Yağmama olasılığı yüzde kaçtır?", 65, "İki olasılık birlikte yüzde kaç eder?", "%100 − %35 = %65. (s. 80)", ["Yağar ya da yağmaz: ikisi birlikte bütün.", "35'in üstüne kaç eklersen 100 olur?"])),
  KV("En Az 0, En Çok 1", "Hiç olmayacak bir olayın olasılığı 0, kesin olacak bir olayın olasılığı 1'dir. Öteki olasılıklar 0 ile 1 arasındadır.", "Sayı küpünde 7 gelme olasılığı 0'dır. 7'den küçük gelme olasılığı 1'dir. Hiçbir olasılık 1'den büyük olamaz. (s. 81)", "0 ile 1 arası",
     S("Hangisi bir olayın olasılığı olamaz?", ["0,4", "%90", "[[7/5]]"], 2, "Her birini 1 ile karşılaştır.", "[[7/5]] 1'den büyüktür. Olasılık 1'den büyük olamaz. (s. 81)")),
 ],
 "akildaKalsin": ["Bir olayın dışında kalan bütün çıktılara tümleyen denir.", "Olay ile tümleyeni birlikte örnek uzayı oluşturur.", "Olay ile tümleyeninin olasılıkları toplamı 1'dir.", "Tümleyenin olasılığı için olayın olasılığını 1'den çıkar.", "Yüzdeyle çalışırken %100'den çıkar.", "Olasılık 0'dan küçük, 1'den büyük olamaz."],
 "sorular": [
  N("Görseldeki kartlardan biri çekiliyor. “Tek sayı çekme” olayının tümleyeninin kaç çıktısı vardır?", 3, "Önce olayın kendi çıktılarını ayır.", "Tek sayılar 3 ve 7. Tümleyenin çıktıları 4, 10 ve 12: 3 çıktı. (s. 79)", ["Tek sayı yazan kartları parmağınla kapat.", "Açıkta kaç kart kaldı?"], "Tümleyen Olay", svg=SV["kart5"]),
  N("Çekilişte 1 bilgisayar, 4 tablet, 5 telefon var. Bir hediye kazanan kişiye tablet dışında bir hediye çıkma olasılığı yüzde kaçtır?", 60, "Tablet çıkma olasılığı işine yarayabilir.", "Tablet %40. %100 − %40 = %60. (s. 81)", ["Toplam kaç hediye var, kaçı tablet?", "Tabletin yüzdesini bul. Bütün hediyeler yüzde kaç eder?"], "Yüzdeyle ve Ondalıkla"),
  S("29 harften biri çekiliyor. Sesli harf çekme olasılığı [[8/29]]. Sesli olmama olasılığı kaçtır?", ["[[8/21]]", "[[21/29]]", "[[29/21]]"], 1, "Payda değişir mi, değişmez mi?", "[[29/29]] − [[8/29]] = [[21/29]]. (s. 79)", "Tümleyenin Olasılığı"),
  N("Bir tohumun filizlenme olasılığı 0,85. Filizlenmeme olasılığı kaçtır?", "0,15", "İki olasılığın toplamını düşün.", "1 − 0,85 = 0,15. (s. 81)", ["1'i 1,00 gibi yaz.", "Hangi sayı 0,85 ile birlikte 1,00 eder?"], "Yüzdeyle ve Ondalıkla"),
  S("Bir olay ve tümleyeni için hangisi her zaman doğrudur?", ["Olasılıkları birbirine eşittir.", "Olasılıkları toplamı %100'dür.", "Olasılıkları toplamı 2'dir."], 1, "Siyah ve gri çoraplarla her şıkkı dene.", "1 ile %100 aynıdır. [[7/10]] ve [[3/10]] eşit değildir ama toplamları 1'dir. (s. 80, 81)", "Toplam 1"),
  S("Çekmecede yalnız siyah ve gri çorap var. “Siyah olmaması” ile aynı olan olay hangisidir?", ["Gri olması", "Gri olmaması", "Siyah olması"], 0, "Çorap siyah değilse ne renk olabilir?", "İki renk var. Siyah değilse gridir. (s. 80)", "Tümleyen Olay"),
  S("Bir uygulama “Kar yağma olasılığı %120.” yazdı. Neden yanlış?", ["Kar için yüzde kullanılmaz.", "Olasılık %50'den büyük olamaz.", "Olasılık %100'den büyük olamaz."], 2, "Kesin olacak bir olay yüzde kaçla gösterilir?", "En büyük olasılık 1, yani %100'dür. (s. 81)", "En Az 0, En Çok 1"),
  N("24 kişilik sınıfta 6 öğrenci gözlüklü. “Gözlüksüz öğrenci seçme” olayının kaç çıktısı vardır?", 18, "Gözlüklü ve gözlüksüz öğrenciler birlikte kaç kişi?", "24 − 6 = 18 çıktı. (s. 79)", ["Bütün sınıf örnek uzaydır.", "Gözlüklüleri ayırınca kaç kişi kalır?"], "Birlikte Örnek Uzay"),
 ]}
KONU["u7k3"] = {"giris": "Bir torbadan kırmızı mı çıkar, mavi mi? Bazen ikisinin şansı aynıdır. Şansların eşit olup olmadığını anlamak için çıktıları sayacağız.",
 "kavramlar": [
  KV("Eşit Olasılıklı Olaylar", "Aynı örnek uzayda eşit sayıda çıktısı olan olaylara eşit olasılıklı olaylar denir.", "Pakette 25'er fındık, üzüm, nohut ve leblebi var. Bakmadan bir tane alırsak dördünün de çıkma olasılığı aynıdır. (s. 82)", "Çıktı sayısı eşitse şans eşit",
     S("Sepette 5 elma, 5 armut, 2 muz var. Rastgele bir meyve alınca hangi iki olay eşit olasılıklıdır?", ["Elma ile armut gelmesi", "Elma ile muz gelmesi", "Armut ile muz gelmesi"], 0, "Her meyveden kaç tane olduğunu karşılaştır.", "Elma da armut da 5 tane. (s. 82, 84)")),
  KV("Çıktı Sayısı Farklıysa", "Çıktı sayıları farklıysa olaylar eşit olasılıklı değildir. Çıktısı çok olan olay daha olasıdır.", "Makinede 80 pembe, 20 turuncu sakız varsa pembe gelmesi daha olasıdır. (s. 83)", "Çok olan daha olası",
     S("Kutuda 6 basketbol, 4 voleybol topu var. Rastgele bir top alınıyor. Hangisi doğrudur?", ["İkisi eşit olasılıklıdır.", "Voleybol topu daha olasıdır.", "Basketbol topu daha olasıdır."], 2, "Hangi toptan daha çok var?", "6, 4'ten büyüktür. Basketbol topu gelmesi daha olasıdır. (s. 84)")),
  KV("Her Zaman %50 Değil", "Eşit olasılık, olasılığın %50 olması demek değildir. Olasılık, örnek uzayda kaç çıktı olduğuna da bağlıdır.", "Torbada 5'er kırmızı, sarı, siyah ve mavi top var. Her rengin olasılığı [[5/20]], yani %25'tir. (s. 83)", "Eşit ama %50 olmayabilir",
     N("Kutuda biri mavi olan 5 farklı renk boncuk var. Her renkten 3 tane var. Rastgele alınan boncuğun mavi olma olasılığı yüzde kaçtır?", 20, "Beş rengin şansı aynı mı? Bütün bu renklere nasıl paylaşılır?", "[[3/15]] = [[1/5]] = %20. (s. 83)", ["Kutuda toplam kaç boncuk var?", "Bunların kaçı mavi? Kesri yazıp sadeleştir."])),
  KV("Önce Çıktıları Listele", "Olay sözle anlatıldıysa önce çıktılarını yaz. Sonra kaç tane olduklarını karşılaştır.", "Sayı küpünde çift sayılar 2, 4 ve 6'dır. 3'ten büyük sayılar 4, 5 ve 6'dır. İkisinin de 3 çıktısı var: eşit olasılıklı. (s. 75, 82)", "Yaz, say, karşılaştır",
     N("1'den 10'a kadar sayılardan biri çekiliyor. “3'ün katı gelmesi” olayının kaç çıktısı vardır?", 3, "Üçer üçer say, 10'u geçme.", "3, 6 ve 9: 3 çıktı.", ["İlk sayı 3. Sonra hangisi gelir?", "10'dan küçük kaç tane yazdın?"]),
     CZ("Yaz, say, karşılaştır", "1'den 10'a kadar kartlarda “5'ten küçük” ile “6'dan büyük” gelmesi eşit olasılıklı mı?", [("Birincinin çıktılarını yaz.", "1, 2, 3, 4 → 4 çıktı"), ("İkincinin çıktılarını yaz.", "7, 8, 9, 10 → 4 çıktı"), ("Karşılaştır.", "4 = 4")], "İki olay eşit olasılıklıdır.")),
  KV("Sayıları Eşitle", "Olayların eşit olasılıklı olması için çıktı sayılarını eşitleriz. En az çıkarma için hepsini en az olana indiririz.", "5 kırmızı, 3 mavi top var. 2 kırmızıyı çıkarırsak ikisi de 3 tane olur ve olasılıkları eşitlenir.", "En aza eşitle",
     N("Torbada 7 yeşil, 4 sarı top var. Olasılıkların eşit olması için en az kaç yeşil top çıkarılmalı?", 3, "Yeşiller kaç tane kalırsa sarılarla eşit olur?", "7 − 3 = 4. İki renkten de 4 top kalır. (s. 82)", ["Sarılar 4 tane.", "7'den kaç eksilirse aynı sayı olur?"], birim="top")),
 ],
 "akildaKalsin": ["Çıktı sayıları eşit olan olaylar eşit olasılıklıdır.", "Çıktısı çok olan olay daha olasıdır.", "Eşit olasılık her zaman %50 demek değildir.", "Olay sözle verildiyse önce çıktılarını yaz.", "Olasılığın paydasına bütün çıktı sayısı yazılır.", "Şansları eşitlemek için çıktı sayılarını eşitle."],
 "sorular": [
  S("Görseldeki çark çevriliyor, bölmeler eş. Hangi iki sonuç eşit olasılıklıdır?", ["10 ile 30", "10 ile 20", "20 ile 30"], 1, "Her sayı çarkta kaç bölmede yazıyor?", "10 üç bölmede, 20 üç bölmede, 30 iki bölmede yazıyor. (s. 84)", "Eşit Olasılıklı Olaylar", svg=SV["cark"]),
  S("Haftanın günlerinden biri rastgele seçiliyor. Hafta içi ile hafta sonu için hangisi doğrudur?", ["Olasılıkları eşittir.", "Hafta sonu daha olasıdır.", "Hafta içi daha olasıdır."], 2, "Bir haftada kaç gün hafta içi, kaç gün hafta sonu?", "Hafta içi 5 gün, hafta sonu 2 gün: [[5/7]] ve [[2/7]]. (s. 84)", "Çıktı Sayısı Farklıysa"),
  N("Makinede 50 kırmızı, 50 sarı, 80 pembe, 20 turuncu sakız var. Kırmızı gelme olasılığı yüzde kaçtır?", 25, "Kırmızı ile sarı eşit. Peki makinede yalnız onlar mı var?", "Toplam 200 sakız. [[50/200]] = [[25/100]] = %25. (s. 83)", ["Bütün sakızları topla.", "Pay ve paydayı aynı sayıya böl, payda 100 olsun."], "Her Zaman %50 Değil"),
  S("1'den 20'ye kadar numaralı dolaplardan biri seçiliyor. “Tek sayı olması” ile hangisi eşit olasılıklıdır?", ["Çift sayı olması", "Asal sayı olması", "13'ten büyük olması"], 0, "Her olay için kaç dolap var, say.", "Tek 10, çift 10 dolap. Asal 8, 13'ten büyük 7 dolap var. (s. 84)", "Önce Çıktıları Listele"),
  N("Sepette 5 armut, 4 elma, 3 portakal var. Üçünün olasılığı eşit olsun diye toplam en az kaç meyve çıkarılmalı?", 3, "Hangi meyve en az? Ötekileri ona göre düşün.", "2 armut ve 1 elma çıkar: 2 + 1 = 3. Her meyveden 3 tane kalır. (s. 82)", ["Her meyveden kaç tane kalmalı?", "Kaç armut ve kaç elma fazla?"], "Sayıları Eşitle", birim="meyve"),
  S("Torbada 4 kırmızı, 4 mavi, 3 sarı top var. Can “Kırmızı ile mavi eşit, ikisi de %50.” dedi. Neyi unuttu?", ["Kırmızı ile mavinin sayısını", "Sarı topları da saymayı", "Topların rengini"], 1, "Olasılığın paydasına ne yazılır?", "Toplam 11 top var. Kırmızı da mavi de [[4/11]]. Eşitler ama %50 değiller. (s. 83)", "Her Zaman %50 Değil"),
  S("Kutuda 9 çikolatalı, 9 vanilyalı kurabiye vardı. 2 çikolatalı yendi. Şimdi rastgele bir tane alınırsa hangisi doğrudur?", ["Olasılıklar hâlâ eşittir.", "Çikolatalı daha olasıdır.", "Vanilyalı daha olasıdır."], 2, "Şimdi her birinden kaç tane kaldı?", "7 çikolatalı, 9 vanilyalı kaldı. (s. 82)", "Çıktı Sayısı Farklıysa"),
  S("Sayı küpü atılıyor. Hangi iki olay eşit olasılıklıdır?", ["Tek sayı ile 4'ten büyük sayı gelmesi", "3'ten küçük ile 4'ten büyük sayı gelmesi", "6 gelmesi ile çift sayı gelmesi"], 1, "Her olayın çıktılarını yaz ve say.", "3'ten küçük olanlar 1 ve 2'dir. 4'ten büyük olanlar 5 ve 6'dır. İkisinin de 2 çıktısı var. (s. 75, 82)", "Önce Çıktıları Listele"),
 ]}
KONU["u7k4"] = {"giris": "İki olayın aynı anda gerçekleşmesi mümkün mü? Bunu anlamak için tek bir soru soracağız: Ortak çıktıları var mı?",
 "kavramlar": [
  KV("Çıktıları Yan Yana Yaz", "İki olayı karşılaştırmak için önce her birinin çıktılarını yaz. Sonra iki listede aynı olan var mı diye bak.", "Forma numaralarında çift olanlar 8, 10, 12 ve 14'tür. Tek olanlar 1, 5, 7, 9, 11, 15, 17 ve 19'dur. İki listede aynı sayı yok. (s. 85)", "Yaz ve karşılaştır",
     S("Sayı küpü atılıyor. “3'ün katı gelmesi” olayının çıktıları hangileridir?", ["3 ve 6", "1 ve 3", "3, 4, 5 ve 6"], 0, "Küpün yüzlerinde üçer üçer say.", "1'den 6'ya kadar 3'ün katları 3 ve 6'dır.")),
  KV("Ayrık Olaylar", "Bütün çıktıları farklı olan, yani ortak çıktısı olmayan olaylara ayrık olaylar denir. İkisi aynı anda gerçekleşemez.", "16 katlı binada asal sayılı katlar 2, 3, 5, 7, 11 ve 13'tür. 4'ün katı olanlar 4, 8, 12 ve 16'dır. Ortak kat yok: ayrık. (s. 87)", "Ortak yoksa ayrık",
     S("Sayı küpünde hangi iki olay ayrıktır?", ["Çift sayı gelmesi ile 4 gelmesi", "3'ten büyük gelmesi ile 5 gelmesi", "Tek sayı gelmesi ile 2 gelmesi"], 2, "Her şıkta iki olaya da uyan bir yüz ara.", "2 tek sayı değildir. Ortak çıktı yoktur. (s. 85)")),
  KV("Ayrık Olmayan Olaylar", "En az bir ortak çıktısı olan olaylara ayrık olmayan olaylar denir. İkisi aynı anda gerçekleşebilir.", "Aynı binada asal sayılı katlar ile tek sayılı katlar ayrık değildir. 3, 5, 7, 11 ve 13 ikisinde de var. (s. 87)", "Bir ortak bile yeter",
     N("1'den 10'a kadar sayılardan biri çekiliyor. Hangi sayı hem “çift” hem “3'ün katı” olayının çıktısıdır?", 6, "3'ün katlarını yaz, içinden çift olanı seç.", "3'ün katları 3, 6, 9. Çift olan yalnız 6. (s. 85)", ["3'ün katları: 3, sonra?", "Bunların hangisi ikiye tam bölünür?"])),
  KV("İki Halka", "Çıktıları iki halkaya yazabiliriz. Ortak çıktılar halkaların kesiştiği yere, hiçbirine uymayanlar dışarıya yazılır.", "1'den 10'a kadar sayılarda iki olay: çift sayılar ve 5'ten büyük sayılar. 6, 8 ve 10 iki halkanın kesiştiği yere yazılır. Orası boş kalsaydı olaylar ayrık olurdu.", "Ortası ortak",
     S("Bir halka “tek sayılar”, öteki “20'den küçük sayılar”. 24 nereye yazılır?", ["İki halkanın kesiştiği yere", "Halkaların dışına", "Yalnız “tek sayılar” halkasına"], 1, "24'ü önce birinci, sonra ikinci halkayla sına.", "24 tek değil, 20'den küçük de değil. İki halkaya da girmez.")),
  KV("Olay ve Tümleyeni", "Bir olay ile tümleyeni her zaman ayrıktır. Birlikte örnek uzayın tamamını oluştururlar.", "“Mangala seçilmesi” ile “mangala dışında bir oyun seçilmesi” aynı anda olamaz. (s. 86)", "Tümleyenler hep ayrık",
     S("“Sarı top gelmesi” ile “sarı top gelmemesi” için hangisi doğrudur?", ["Ortak çıktıları vardır.", "Olasılıkları hep eşittir.", "Ayrık olaylardır."], 2, "Bir top hem sarı hem sarı dışı olabilir mi?", "İkisi birbirinin tümleyenidir, ortak çıktıları yoktur. (s. 86)")),
 ],
 "akildaKalsin": ["İki olayı karşılaştırmak için önce çıktılarını yaz.", "Ortak çıktısı olmayan olaylara ayrık olaylar denir.", "Bir ortak çıktı bile varsa olaylar ayrık değildir.", "Ortak çıktılar iki halkanın kesiştiği yere yazılır.", "Bir olay ile tümleyeni her zaman ayrıktır.", "Ayrık iki olay aynı anda gerçekleşemez."],
 "sorular": [
  N("Görseldeki A ve B olaylarının kaç ortak çıktısı var?", 2, "Hangi sayılar iki halkanın da içinde?", "12 ve 24 iki halkanın da içinde: 2 ortak çıktı. A ve B ayrık değildir. (s. 85)", ["A halkasındaki sayıları oku.", "Bunların kaçı B halkasının da içinde?"], "İki Halka", svg=SV["halka"]),
  S("Furkan bir kurs seçecek. “Spor kursu seçmesi” ile “topla oynanan bir spor seçmesi” nasıl olaylardır?", ["Ayrıktır, ortak kurs yoktur.", "Ayrık değildir, basketbol ikisinde de var.", "Birbirinin tümleyenidir."], 1, "Topla oynanan bir spor düşün. Öteki olaya da uyuyor mu?", "Basketbol, voleybol, futbol ve tenis iki olaya da uyar. (s. 86)", "Ayrık Olmayan Olaylar"),
  S("Kurslar: basketbol, yüzme, yağlı boya, kara kalem, İngilizce, Almanca, gitar, piyano. Biri seçilecek. Hangi iki olay ayrıktır?", ["Dil kursu seçmesi ile müzik kursu seçmesi", "Spor kursu seçmesi ile yüzme seçmesi", "Resim kursu seçmesi ile yağlı boya seçmesi"], 0, "Her şıkta iki olaya da uyan bir kurs ara.", "İngilizce ya da Almanca kursu, gitar ya da piyano kursu değildir. Ortak yok. (s. 86)", "Ayrık Olaylar"),
  N("1'den 12'ye kadar bir sayı çekiliyor. Hangi sayı hem “çift” hem “5'in katı” olayının çıktısıdır?", 10, "Kısa listeden başlamak daha kolay.", "5'in katları 5 ve 10. Çift olan 10. (s. 85)", ["5'in 12'den küçük katlarını yaz.", "Bunlardan hangisi çift?"], "Ayrık Olmayan Olaylar"),
  S("1'den 10'a kadar bir sayı çekiliyor. Deniz “Tek sayı ile asal sayı ayrıktır.” dedi. Hangi sayı yanıldığını gösterir?", ["2", "9", "3"], 2, "Aradığın sayı iki olaya da uymalı.", "3 hem tek hem asaldır. 2 tek değil, 9 asal değildir. (s. 87)", "Ayrık Olmayan Olaylar"),
  S("Sayı küpünde hangi iki olay birbirinin tümleyenidir?", ["Tek sayı gelmesi ile çift sayı gelmesi", "1 gelmesi ile 6 gelmesi", "Çift sayı gelmesi ile 4'ten büyük gelmesi"], 0, "İki olay birlikte altı yüzün hepsini tamamlamalı.", "Tekler 1, 3, 5; çiftler 2, 4, 6. Ortak yok ve altı yüz tamamlanıyor. (s. 86)", "Olay ve Tümleyeni"),
  S("“1 gelmesi” ile “2 gelmesi” ayrıktır ama birbirinin tümleyeni değildir. Neden?", ["Ortak çıktıları olduğu için", "3, 4, 5 ve 6 açıkta kaldığı için", "Olasılıkları eşit olduğu için"], 1, "Bir olay ile tümleyeni birleşince ne oluşuyordu?", "1 gelmesinin tümleyeni 2, 3, 4, 5 ve 6'dır. (s. 79, 86)", "Olay ve Tümleyeni"),
  N("1'den 10'a kadar bir sayı çekiliyor. “Çift” ve “asal” olaylarının çıktılarını yan yana yaz. Kaç ortak sayı var?", 1, "En küçük asal sayıyı unutma.", "Çiftler 2, 4, 6, 8 ve 10'dur. Asallar 2, 3, 5 ve 7'dir. Ortak olan yalnız 2: 1 sayı. (s. 87)", ["Yalnız 1'e ve kendisine bölünen sayıları ara. 1 asal değildir.", "Bunların kaçı çift?"], "Çıktıları Yan Yana Yaz"),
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
for y, ks in (("izle", ["u7k1", "u7k4"]), ("hizli", ["u7k2", "u7k3"])):
    if subprocess.run([sys.executable, "-I", f"{K}/araclar/{y}/uret.py", "mat2", *ks]).returncode: sys.exit(1)
