"""⚡ Hızlı, animasyonsuz konu verisi: Fen 2. dönem u7k3 Su Kaynakları ve Atık Su, u7k4 Su Ayak İzi ve Tasarruf (25 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py fen2 u7k3 u7k4
Biçim araclar/hizli/tr1.py ile aynı. Cümleler kitaptan değil, bizim yazdığımız gündelik örneklerdir."""
KONU = {
 "u7k3": {
  "ara": {
   "Tuzlu ve Tatlı Su": ("e", "Tatlı suda yüzen kim?", "{Ada yazın Ege Denizi’nde yüzdü.} {+Kaan köydeki derede yüzdü.} {Zeynep okyanus kıyısında yüzdü.}"),
   "Atık Su": ("a", "Atık su hangi cümlede oluşuyor?", "{Bulutlar denizin üstünde toplandı.} {+Annem kovadaki suyla yerleri sildi.} {Irmak taşların arasından aktı.}", "Bir iş için kullanılıp kirlenen suyu ara."),
   "Su Arıtma Tesisi": ("e", "Daha az su kirleten kim?", "{Ozan meyveleri açık musluğun altında yıkadı.} {+Nil meyveleri bir kap suda yıkadı.} {Emre bulaşık makinesini yarı boş çalıştırdı.}"),
  },
  "hap": [(1, "Tatlı suyun en büyük kısmı {buzullardadır|göllerdedir}."), (4, "Kullanılmış yağ lavaboya dökülmez, {toplama merkezine|çöp kamyonuna} verilir.")],
 },
 "u7k4": {
  "ara": {
   "Dolaylı Su Kullanımı": ("e", "Görmediğimiz su hangi cümlede harcandı?", "{Deniz ellerini yıkadı.} {+Fabrikada yeni bir masa yapıldı.} {Ece bir bardak su içti.}", "Suyun bir ürün yapılırken harcandığı cümleyi ara."),
   "İzi Küçültmek": ("e", "Daha az su harcanmasını sağlayan kim?", "{Arda çok kalem aldı, çoğunu hiç kullanmadı.} {+Selin tabağına yiyeceği kadar yemek aldı.} {Kerem yarım ekmeği çöpe attı.}"),
   "Mavi Su Ayak İzi": ("a", "Mavi su ayak izini hangisi büyütür?", "{Buğdaylar yalnız yağmurla büyüdü.} {+Fabrika kumaş boyamak için gölden su aldı.} {Yelkenli denizde yol aldı.}", "Nehirden, gölden ya da yer altından su alınan cümleyi ara."),
  },
  "hap": [(1, "Su ayak izi, doğrudan ve dolaylı kullanılan suyun {toplamıdır|farkıdır}."), (3, "Küçük su ayak izi, daha {az|çok} atık su demektir.")],
 },
}
