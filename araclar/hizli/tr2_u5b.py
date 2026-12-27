"""⚡ Hızlı, animasyonsuz konu verisi: Türkçe 2. dönem u5k6–u5k10 (27 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py tr2 u5k6 u5k7 u5k8 u5k9 u5k10
Biçim: araclar/hizli/tr1.py. Kütüphane sayıları kitap s. 97'den; öbür cümleler bizim. Şiirden yalnız kısa parça."""
KONU = {
 "u5k6": {
  "ara": {
   "Metindeki Yüzdeler": ("e", "Okumayanların payını hangi parça söylüyor?", "{Yüz kişiden} {+altmış dokuzu} {ders dışında} {kitap okumamış.}"),
   "Tabloyu Okumak": ("e", "Hangi şehrin sayısından söz ediliyor?", "{2024 yılında} {+Ankara’da} {1.008.906} {kullanıcı} vardı."),
   "Yıldan Yıla Değişim": ("e", "Azalma ne zaman olmuş?", "{Ankara’nın kullanıcı sayısı} {2023’te arttı,} {+2024’te} {düştü.}"),
  },
  "hap": [(1, "Yaş ilerledikçe kitap okuma oranı {düşüyor|yükseliyor}."), (3, "Tabloda satır ile sütunun {kesiştiği|başladığı} kutuya bakarız.")],
 },
 "u5k7": {
  "ara": {
   "Üçlü Gruplar ve Nokta": ("e", "Nokta kullanılan sayı hangisi?", "{Üç arkadaş} {+2.450} {adım} {yürüdü.}"),
   "Sıra Sayıları": ("e", "Sıra bildiren sözcük hangisi?", "{Dört kardeşin} {+ikincisi} {on yaşında.}"),
   "Üleştirme Sayıları": ("e", "Paylaştırma bildiren sözcük hangisi?", "{Annem} {iki çocuğa} {+beşer} {ceviz} verdi."),
  },
  "hap": [(2, "Virgül, tam sayı ile {kesri|birimi} ayırır."), (4, "Üleştirme sayıları {yazıyla|rakamla} yazılır: üçer, beşer.")],
 },
 "u5k8": {
  "ara": {
   "Kitaplarla Çoğalmak": ("e", "Şairi kalabalıklaştıran ne olmuş?", "{Şair} {tek başınaydı,} {+okuduğu kahramanlar} ona {arkadaş oldu.}"),
   "Eşit Olmayan Heceler": ("e", "Kısa olan dize hangisi?", "{Dolaştım Karacaoğlan’la dağ tepe.} {+Aradım}"),
   "Şairin Tavsiyesi": ("e", "Şair neyin yıkılmadığını söylüyor?", "{Her dostluk} {yıkılabilir ama} {+kitapla kurulan dostluk} {sürer.}"),
  },
  "hap": [(2, "Bu şiirin dizelerinde hece sayısı {eşit değildir|eşittir}."), (4, "Yaz ortasında kar yağması {abartmadır|benzetmedir}.")],
 },
 "u5k9": {
  "ara": {
   "Keşke": ("e", "Bu cümle hangi dilek sözüyle başlıyor?", "{+Keşke} {bugün} {denize} {gitsek.}"),
   "Çözer misin?": ("e", "Ricayı bildiren parça hangisi?", "{Kapının önündeki} {kutuyu} {içeri} {+alır mısın?}"),
   "Ne Olur": ("e", "Yalvarma anlatan söz hangisi?", "{+Ne olur,} {beni de} {maça} {götürün.}"),
  },
  "hap": [(0, "“Keşke” sözü, {gerçekleşmesini istediğimiz|gerçekleşmesinden korktuğumuz} bir dileği bildirir."), (3, "Rica ederken fiile {soru eki|çoğul eki} getirebiliriz.")],
 },
 "u5k10": {
  "ara": {
   "Birinin Sözü": ("e", "Aynen aktarılan bölüm hangisi?", "{Dedem} {bana} {+“Acele etme.”} {dedi.}"),
   "Dikkat Çeken Söz": ("e", "Yazar hangi ifadeyi öne çıkarıyor?", "{Sınıfımızda} {bu köşeye} {+“sessiz ada”} {diyoruz.}"),
   "Ayraçla Açıklama": ("e", "Açıklama nerede verilmiş?", "{Çocuk} {gülümsedi} {+(Haberi yeni almıştı).}"),
  },
  "hap": [(0, "Birinin sözünü hiç değiştirmeden aktarırken {tırnak|yay ayraç} kullanırız."), (3, "İç içe iki ayraç gerekirse dıştaki {köşeli|yay} ayraç olur.")],
 },
}
