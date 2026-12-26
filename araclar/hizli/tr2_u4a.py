"""⚡ Hızlı, animasyonsuz konu verisi: Türkçe 2. dönem u4k1, u4k3, u4k4 (26 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py tr2 u4k1 u4k3 u4k4
Biçim: araclar/hizli/tr1.py. Cümleler kitaptan değil, bizim yazdığımız gündelik örnekler."""
KONU = {
 "u4k1": {
  "ara": {
   "Ana Fikrin Kapsamı": ("e", "Hangi cümle ana fikir olabilir?", "{Ustanın önlüğü mavidir.} {+El sanatları geçmişimizi bugüne taşır.} {Tezgâh pencerenin yanındadır.}"),
   "Metindeki Problem": ("e", "Can'ı zor durumda bırakan olay hangisi?", "{Can sergiye erken geldi.} {+Resminin üstüne su döküldü.} {Duvarda on resim asılıydı.}"),
   "Neden Problem?": ("e", "Hangi parça nedeni söylüyor?", "{Boyanın bitmesi} {problemdir} {+çünkü tablo yarım kalır.}"),
  },
  "hap": [(3, "Ana fikir, metnin {bütününü|yalnız ilk cümlesini} kapsar."), (4, "Problem, metindeki kişiyi {zor durumda bırakan|sevindiren} olaydır.")],
 },
 "u4k3": {
  "ara": {
   "Yaygın Görüş": ("e", "Hangi cümle başkalarının düşüncesini söylüyor?", "{+Pek çok kişi ebrunun kolay olduğunu sanıyor.} {Oysa her ebru büyük sabır ister.} {Bence ebru zor bir sanattır.}"),
   "Eksik ya da Hatalı Yan": ("e", "Hangi söz karşı çıkışı haber veriyor?", "Bazıları kilimi eski buluyor. {+Ancak} {onlar} {bir şeyi} {unutuyor.}"),
   "Sonuç Cümlesi": ("e", "Paragraf hangi cümleyle bitmeli?", "{Kimileri masalı gereksiz görür.} {Oysa masal, hayal gücünü besler.} {+Kısacası her çocuk masal dinlemelidir.}"),
  },
  "hap": [(0, "Tartışma paragrafı, bir düşünceyi {kanıtlarla|kafiyelerle} savunur."), (5, "Yazmadan önce {dört|on} kutuluk plan yapılır.")],
 },
 "u4k4": {
  "ara": {
   "Noktalı Virgül": ("e", "Noktalı virgül hangi kelimeden sonra gelir?", "Çarşıda bakırcılar, {dokumacılar} {+vardı} {dedem} önce bakırcıya {girdi.}"),
   "Kısa Çizgi: Ara Söz": ("e", "Hangi bölüm çıkarılsa da cümle bozulmaz?", "{Kilim ustası} {+-dedemin kardeşi-} {bize çay verdi.}"),
   "Tırnak: Eser Adı": ("e", "Hangi bölüm tırnak içine alınmalı?", "{Öğretmenimiz bize} {+Kırmızı Uçurtma} {adlı hikâyeyi} {okudu.}"),
  },
  "hap": [(1, "Sayılar arasındaki kısa çizgi, {aralığı|eşitliği} gösterir."), (4, "Ek bilgi {yay ayraç|tırnak} içine yazılır.")],
 },
}
