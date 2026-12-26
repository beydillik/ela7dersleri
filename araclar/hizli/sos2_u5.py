"""⚡ Hızlı, animasyonsuz konu verisi: Sosyal 2. dönem u5k1, u5k3, u5k4, u5k6 (26 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py sos2 u5k1 u5k3 u5k4 u5k6
Biçim: araclar/hizli/tr1.py. Cümleler kitaptan değil, bizim yazdığımız gündelik örnekler. Ülke kartlarında "cümlede göster" yok (ülke halkı hakkında genelleme olmasın)."""
KONU = {
 "u5k1": {
  "ara": {
   "Ekonomik Bağımsızlık": ("e", "Kim ihtiyacını kendisi karşılıyor?", "{Mert, kalemini her gün arkadaşından istiyor.} {+Selin, yediği domatesi bahçesinde yetiştiriyor.} {Arda, topu olmadığı için komşusunu bekliyor.}"),
   "Misak-ı İktisadi": ("e", "Hangi davranış israftır?", "{Zehra eski kavanozu kalemlik yaptı.} {Kaan artan ekmekten köfte yaptı.} {+Tolga musluğu açık bırakıp oyuna daldı.}"),
   "Çalışkanlık ve Üretkenlik": ("e", "Kim yeni bir çözüm üretti?", "{+Irmak, kuşlar için plastik şişeden suluk tasarladı.} {Onur, bozuk oyuncağı dolaba kaldırdı.} {Pelin, ödevini arkadaşından kopyaladı.}"),
  },
  "hap": [(2, "Misak-ı İktisadi {yerli|yabancı} üretimi artırmayı hedefledi."), (3, "Millî üretim, dışa bağımlılığı {azaltır|artırır}.")],
 },
 "u5k3": {
  "ara": {
   "AR-GE ve Yenilikçilik": ("e", "Kim araştırıp yeni bir ürün geliştiriyor?", "{Hasan Bey dükkânının camını sildi.} {+Ekip, suda eriyen poşet için deney yapıyor.} {Müşteri iki poşet satın aldı.}"),
   "İHA, SİHA ve KAAN": ("e", "Hangi araç uzaktan yönetiliyor?", "{Kaptan, geminin içinde dümeni çevirdi.} {Sürücü, otobüsü durağa yanaştırdı.} {+Görevli, tarladaki aracı ekran başından uçurdu.}"),
   "TEKNOFEST": ("e", "Kim bir teknoloji projesi hazırlıyor?", "{+Asya, engelden kaçan bir robot kodluyor.} {Doruk, bahçede ip atlıyor.} {Melis, dedesine mektup yazıyor.}"),
  },
  "hap": [(2, "TCG Anadolu, en büyük {askerî|yolcu} gemimizdir."), (4, "Bilişim Vadisi en büyük {teknoloji|tarım} geliştirme üssümüzdür.")],
 },
 "u5k4": {
  "ara": {
   "Mali Unsurlar": ("e", "Hangi cümle parayla ilgili?", "{Köyde her bahar şenlik yapılır.} {+Belediye, bütçesinden köprü için pay ayırdı.} {Kasabada çocuk sayısı arttı.}"),
   "Kültürel Unsurlar": ("e", "Hangi cümle bir geleneği anlatıyor?", "{+Nine, torununa eski bir ninniyi öğretti.} {Banka, iş yerine kredi verdi.} {Mahalleye yüz kişi taşındı.}"),
   "Demografik Unsurlar": ("e", "Hangi cümle nüfusla ilgili?", "{Fabrika yeni makine aldı.} {Müzede resim sergisi açıldı.} {+Kasabanın yarısı altmış yaşın üstünde.}"),
  },
  "hap": [(0, "Ekonomik gelişme için gelir artışı tek başına {yetmez|yeter}."), (4, "Kültür ve ekonomi birbirini karşılıklı {etkiler|engeller}.")],
 },
 "u5k6": {
  "ara": {
   "Gelişmekte Olan Ülke": ("e", "Hangi harcama temel ihtiyaç içindir?", "{Nehir, ikinci oyun konsolunu aldı.} {+Rıza Bey, kışlık un ve pirinç aldı.} {Sude, koleksiyonuna yeni pul ekledi.}"),
   "Gayrisafi Yurt İçi Hasıla": ("e", "Kim yeni bir mal üretiyor?", "{Cem, eski bisikletini kuzenine verdi.} {Lale, sahilde deniz kabuğu topladı.} {+Marangoz, atölyesinde masa yapıyor.}"),
   "Eğitim ve Teknoloji Yatırımı": ("e", "Kim bilime para ayırıyor?", "{+Müdür, okula yeni mikroskoplar aldı.} {Boyacı, okulun kapısını yeşile boyadı.} {Öğrenciler bahçede piknik yaptı.}"),
  },
  "hap": [(1, "Gelişmekte olan ülkelerde gelişme süreci {devam eder|durur}."), (4, "Almanya ve Japonya'da {yaşlı|çocuk} nüfus oranı yüksektir.")],
 },
}
