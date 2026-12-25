"""⚡ Hızlı, animasyonsuz konu verisi: Türkçe 3. tema (25 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py tr1
KONU = {konu: {"ara": {kavram: (yer, soru, cümle[, yanlis])}, "gec": {kavram: [ek'ten çıkarılacak cümlenin başı…]}, "hap": [(madde, "… {doğru|çeldirici} …")]}}
yer: "a" = açıklamadan hemen sonra, "e" = kart bitince. Cümlede {+doğru} ve {öbür} dokunulan parçalar.
Cümleler kitaptan değil, bizim yazdığımız gündelik örneklerdir (u3k8'deki dizeler de). "gec": kaynak notları yalnız Hızlı'da okunmaz; Detaylı'da durur."""
KONU = {
 "u3k1": {
  "ara": {
   "Duygunun Sebebi": ("a", "Ece'nin duygusunun sebebi hangisi?", "{Ece}, {+en yakın arkadaşı şehre geri dönünce} {çok sevindi}."),
   "Bölümün Başladığı Cümle": ("a", "Olayların yönü hangi cümlede değişiyor?", "{Ali her sabah köpeğiyle parka giderdi.} {Köpeği topun peşinden koşardı.} {+Bir sabah köpeği ortadan kayboldu.} {Ali bütün gün onu aradı.}"),
   "Hikâye Unsurları": ("a", "Bu cümlede şahıs kadrosundan olan hangisi?", "{O akşam} {+dedem} {eski istasyonda} treni bekledi."),
  },
  "gec": {
   "Duygunun Sebebi": ["Kitap duyguların"], "Duygunun İletişime Etkisi": ["Kitap duyguların"], "Karakterin Gözünden Bakmak": ["Kitap “dil”in", "Bu yorum metinden"],
   "Bölümün Başladığı Cümle": ["Kitap serim", "Bu ayrım metinden"], "Bölümler Arası Geçiş": ["Kitap bölümler"], "Hikâye Unsurları": ["Kitap bu dört"],
  },
  "hap": [(1, "Duygu konuşmayı değiştirir: Yalnız olan {susar|çok konuşur}, sevinen konuşur."), (4, "Fakat, bir gün, nihayet gibi kelimeler bölümleri {bağlar|bitirir}.")],
 },
 "u3k2": {
  "ara": {
   "Eş Sesli Kelimeler": ("a", "“Gül” hangisinde bir çiçeğin adı?", "Dedem anneme {+kırmızı bir gül} verdi. Fotoğraf çekilirken {biraz gül}, {bize bakıp gül}."),
   "Deyim": ("a", "Gerçek anlamından ayrı, kalıplaşmış söz hangisi?", "Ağabeyim {kırık vazoyu} {görünce} {+küplere bindi}."),
   "Öznel ve Nesnel İfade": ("a", "Herkesin kontrol edebileceği bilgi hangisi?", "{Bu kitabı çok sevdim.} {+Kitap 120 sayfadır.} {Kapağı da harika olmuş.}"),
  },
  "gec": {
   "Anahtar Söz Varlığı": ["Kitap, “hayır"], "Metindeki Anlam ve Sözlük Anlamı": ["Kitap kelimelerin"], "Eş Sesli Kelimeler": ["Kitap eş seslisi", "Terim önceki"],
   "Deyim": ["Tanım kitap dışıdır"], "Kalıp İfade": ["Tanım kitap dışıdır"], "Öznel ve Nesnel İfade": ["Kitap metindeki", "Terimler önceki"],
  },
  "hap": [(3, "Deyim {kalıplaşmıştır|her yerde değişir}, çoğunlukla mecaz anlam taşır."), (5, "Nesnel ifade {kanıtlanır|kanıtlanamaz}; öznel ifade kişisel görüştür.")],
 },
 "u3k3": {
  "ara": {
   "Gelişme": ("a", "Gelişme bölümünde yer alacak cümle hangisi?", "{Spor yapmak çok yararlıdır.} {+Örneğin yüzmek kaslarımızı güçlendirir.} {Kısacası spor bizi sağlıklı tutar.}"),
   "Bölümler Arası Akış": ("e", "Bu cümlede sebep hangi parçada?", "{+Elektrik kesildi}, bu yüzden {maçı izleyemedik}; {oysa çok beklemiştik}."),
   "Yolu Metinde Bulma": ("a", "Hangi cümlede karşılaştırma yapılıyor?", "{Tren, raylar üzerinde giden bir taşıttır.} {+Tren, otobüsten daha hızlı gider.} {Tren, ovada yılan gibi kıvrılır.}"),
  },
  "gec": {
   "Giriş": ["Giriş, gelişme ve"], "Yolu Metinde Bulma": ["Kitap bu yolları"], "Anlatıma Katkısı": ["Kitap, bu yollar"],
  },
  "hap": [(1, "Gelişme açıklar ve destekler; {en uzun|en kısa} bölümdür."), (2, "Sonuç toparlar, {ana fikri|başlığı} vurgular: “Sonuç olarak...”")],
 },
 "u3k4": {
  "ara": {
   "Karşılaştırma Ölçütü": ("a", "İki mevsime neye göre bakılmış?", "{Kış}, {+sıcaklık bakımından} {yazdan} çok farklıdır."),
   "Benzerlik ve Farklılık": ("a", "İki kardeşin ortak yönü hangisi?", "{Ali uzun}, {Can ise kısa boyludur}; {+yüzmeyi Ali de Can da çok sever}."),
   "Artış ve Azalma": ("a", "Satış hangi ayda bir önceki aya göre azalmış?", "Kitap satışı: {Ocak 40} · {Şubat 65} · {+Mart 50} · {Nisan 70}"),
  },
  "gec": {
   "Karşılaştırma Ölçütü": ["“Ölçüt” kelimesinin"], "Benzerlik ve Farklılık": ["Kitap da benzerlik"], "Metinleri Karşılaştırma": ["Aşağıdaki çözümde", "Kitaptaki ikinci metin"],
   "Grafik Okuma": ["“Eksen” terimi"], "Grafikten Yargı Doğrulama": ["Kitap, grafikle"],
  },
  "hap": [(3, "Grafikte önce {başlığı ve eksenleri|en uzun çubuğu} oku."), (5, "Yargıyı grafikteki sayıyla kanıtla; grafik {sebebi|sayıları} söylemez.")],
 },
 "u3k5": {
  "ara": {
   "Yargı ve Gerçekleşme Zamanı": ("e", "Zamanı gösteren ek hangi kelimede?", "{Komşumuz} {bize} {sıcak ekmek} {+getirmiş}."),
   "Gerçekleşme Anından Sonrası": ("a", "Henüz olmamış işi hangisi anlatıyor?", "Bisikletimi {tamir ettim}. Tekerleklerini {temizliyorum}. Parkta {+süreceğim}."),
   "Yargının Sürekliliği": ("a", "Her zaman yapılan işi hangisi anlatıyor?", "{okudum} · {okuyorum} · {+okurum} · {okuyacağım}"),
  },
  "gec": {"Yargı ve Gerçekleşme Zamanı": ["“Yargı” tanımı"]},
  "hap": [(2, "Anı: {-iyor, -mekte|-ecek, -acak} (tam şimdi)."), (5, "Zaman kelimesi ile ek {uyuşmalı|farklı olmalı}: “yarın gittim” olmaz.")],
 },
 "u3k6": {
  "ara": {
   "Pekiştirme Nedir?": ("a", "Anlamı güçlendirilmiş kelime hangisi?", "Bahçede {+yepyeni} bir {salıncak} {hafifçe} sallanıyordu."),
   "Pekiştirmeler Bitişik Yazılır": ("e", "Pekiştirme değil, ikileme olan söz hangisi?", "{Dümdüz} yolda {+ağır ağır} yürüdük, {sapsarı} yapraklara bastık."),
   "Ünlemin Parantez İçinde Kullanımı": ("a", "Parantez içinde ünlem hangi sözden sonra gelir?", "O kadar {+hızlı} ki {iki saatte} yalnızca {bir soru} çözdü."),
  },
  "gec": {
   "Pekiştirme Nasıl Yapılır?": ["Bu yapılış kuralı"], "Pekiştirmeler Bitişik Yazılır": ["Kitap bu kuralı"], "Ünlemin Parantez İçinde Kullanımı": ["TDK Yazım"],
  },
  "hap": [(0, "Pekiştirme anlamı {güçlendirir|zayıflatır}: temiz → tertemiz."), (4, "Alaylı sözden hemen sonra (!) gelir: söz {tersini|aynısını} anlatır.")],
 },
 "u3k7": {
  "ara": {
   "Kısa Çizgi: -den -e": ("a", "Başlangıcı ve bitişi gösteren söz hangisi?", "Kurs {cumartesi günü}, {+09.30-11.00 arasında}, {okulun salonunda} yapılacak."),
   "Eğik Çizgi: Adres": ("a", "Bu adreste semt hangisi?", "Menekşe Sokak No.: {12}/{4} {+Alsancak}/{İzmir}"),
   "Kısa Çizgi mi, Eğik Çizgi mi?": ("a", "Eğik çizgi hangi boşluğa gelir?", "{Bursa ( ) Eskişehir yolu} · {+zarftaki Bornova ( ) İzmir} · {2010 ( ) 2016 yılları}"),
  },
  "gec": {"Kısa Çizgi: Arasında, Ve, İle": ["Kitap kuralı"], "Eğik Çizgi: Adres": ["TDK Yazım"]},
  "hap": [(1, "Kısa çizgi “{-den -e kadar|gibi}” anlamı verir: 14.00-16.00."), (3, "Tarihte eğik çizgi: {gün/ay/yıl|ay/gün/yıl}, 12/04/2025.")],
 },
 "u3k8": {
  "ara": {
   "Şiirin Bölümleri ve Mısra Sayısı": ("a", "Bu bölümün üçüncü mısrası hangisi?", "{Yağmur yağar ince ince}\n{Dallar eğilir sessizce}\n{+Kuş konar penceremize}\n{Umut girer evimize}"),
   "Kafiye ve Ahenk": ("a", "“Kış” ile ses benzerliği olan kelime hangisi?", "Bahçemize geldi kış,\n{Dallar} {bembeyaz} {+nakış}."),
   "Dizede Kişileştirme": ("a", "İnsan olmadığı hâlde insan gibi davranan hangisi?", "{Çocuklar} eve koşarken {+rüzgâr} {ağaçların} arasında şarkı söylüyordu."),
  },
  "gec": {
   "Şiirin Bölümleri ve Mısra Sayısı": ["Kitap bunu"], "Kafiye ve Ahenk": ["Kitap, bu ses"], "Dizede Benzetme": ["Kitap söz sanatlarını"], "Dizede Kişileştirme": ["Bu cevap bizim"],
  },
  "hap": [(1, "Mısra sonlarındaki ses benzerliği {kafiyedir|hecedir}; şiire ahenk verir."), (3, "“Gibi” varsa {benzetme|abartma}; insan gibi davranıyorsa kişileştirme.")],
 },
}
