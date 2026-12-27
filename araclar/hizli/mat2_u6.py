"""⚡ Hızlı, animasyonsuz konu verisi: Matematik 2. dönem u6k2, u6k4, u6k6, u6k7 (27 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py mat2 u6k2 u6k4 (araclar/mat2/u6.py de çağırır)
Biçim: araclar/hizli/tr1.py. Örnekler bizimdir, kitaptan alınmadı."""
KONU = {
 "u6k2": {
  "ara": {
   "Sıra Önemli": ("e", "Muzların kivilere oranı hangisi?", "Tabakta 4 muz, 9 kivi var: {+4 : 9} · {9 : 4} · {4 : 13}"),
   "Parça-Bütün Oranı": ("e", "Bütün hangi sayıdır?", "Kavanozda {6 düğme} siyah, {5 düğme} beyaz; hepsi {+11 düğme}."),
   "Birimli Oran": ("e", "Hangi ikilinin birimleri farklı?", "{8 cm ile 3 cm} · {+90 TL ile 2 kg} · {5 L ile 7 L}"),
  },
  "hap": [(1, "Oranda önce söylenen {önce|sonra} yazılır."), (4, "Birimler aynıysa oran {birimsizdir|birimlidir}.")],
 },
 "u6k4": {
  "ara": {
   "İkisini de Aynı Sayıya Böl": ("e", "Bir simidin parasını bulmak için kaça böleriz?", "{+6} simit {72} TL tuttu."),
   "Birimin Anlamı": ("e", "Bir saatte ne kadar yol gidilir?", "Tabelada 80 km/sa. yazıyor: {80 saat} · {+80 km} · {1 km}"),
   "Hangisi Ekonomik?": ("e", "En ekonomik meyve hangisi?", "{Elmanın kilosu 30 TL} · {+Armudun kilosu 25 TL} · {Ayvanın kilosu 40 TL}"),
  },
  "hap": [(0, "Sayılarından biri {1|2} olan orana birim oran denir."), (4, "Birim fiyatı {düşük|yüksek} olan ürün daha ekonomiktir.")],
 },
 "u6k6": {
  "ara": {
   "Önce Tabloya Yaz": ("e", "Soru işareti hangi sayının yanına gelir?", "2 bilet 90 TL. 8 bilet kaç TL? {90} · {2} · {+8}"),
   "1'e İnme": ("e", "Bir kutudaki bardak sayısını hangisi verir?", "3 kutuda 18 bardak: {18 · 3} · {+18 ÷ 3} · {18 − 3}"),
   "İçler-Dışlar Çarpımı": ("e", "Hangi sayı dışlardan biridir?", "{+5} : {8} = {10} : 16"),
  },
  "hap": [(3, "Orantıda içler çarpımı dışlar çarpımına {eşittir|eşit değildir}."), (5, "Oranla paylaştırırken önce oranın sayılarını {topla|çarp}.")],
 },
 "u6k7": {
  "ara": {
   "Bütün, %100": ("e", "Burada bütün hangisidir?", "Sepetteki {+50 meyvenin} %40'ı elma: {20 elma}, {30 armut}."),
   "Yüzde Kaçı?": ("e", "Hangi sayı parçadır?", "{25 öğrencilik} sınıfta {+4 öğrenci} solak."),
   "İndirimli Fiyat": ("e", "Kasada ödenecek para hangisi?", "Eski fiyat {300 TL}, indirim {60 TL}, kalan {+240 TL}."),
  },
  "hap": [(0, "Yüzde problemlerinde bütün {%100'e|%10'a} karşılık gelir."), (4, "İndirimde bulduğun tutarı eski fiyattan {çıkar|böl}.")],
 },
}
