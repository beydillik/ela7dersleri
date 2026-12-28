"""⚡ Hızlı, animasyonsuz konu verisi: Matematik 2. dönem u8k1, u8k4, u8k5, u8k8 (27–28 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py mat2 u8k1 u8k4 (araclar/mat2/u8.py de çağırır)
Biçim: araclar/hizli/tr1.py. Örnekler bizimdir, kitaptan alınmadı."""
KONU = {
 "u8k1": {
  "ara": {
   "Terim": ("e", "Bu ifadenin son terimi hangisi?", "2p + 5k − 7 ifadesinde: {5k} · {+−7} · {7}"),
   "Gizli 1": ("e", "Hangisinin önünde gizli bir 1 var?", "{3t} · {+t} · {8t}"),
   "Benzer Terim": ("e", "Hangisi 9n ile benzer terimdir?", "{9p} · {n²} · {+−2n}"),
  },
  "hap": [(1, "+ ve − ile ayrılan her parçaya {terim|değişken} denir."), (4, "Harf içermeyen terime {sabit terim|katsayı} denir.")],
 },
 "u8k4": {
  "ara": {
   "Ortak Çarpanı Bulma": ("e", "10x ile 15 hangi sayıya birlikte bölünür?", "Deneyelim: {2} · {+5} · {10}"),
   "Dağıtarak Kontrol Et": ("e", "Kontrol için parantezi nasıl açarız?", "2(k + 8) için: {2k + 8} · {+2k + 16}"),
   "İşlem Önceliği": ("e", "Önce hangisini yaparız?", "9 − 2 · 3n işleminde: {9 − 2} · {+2 · 3n}"),
  },
  "hap": [(1, "Ortak çarpanı parantezin {dışına|içine} yaz."), (4, "Çarpma ve bölme, toplama ve çıkarmadan {önce|sonra} yapılır.")],
 },
 "u8k5": {
  "ara": {
   "Denklem": ("e", "Hangi yazı bir denklem?", "Üç yazı var: {7 − 2 = 5} · {+3y = 21} · {4a + 1}"),
   "Sözü İfadeye Çevirme": ("e", "Sayının 5 fazlasının 2 katı nasıl yazılır?", "Sayı n olsun: {2n + 5} · {+2(n + 5)} · {n + 10}"),
   "Toplamdan Denklem": ("e", "İkinci günü gösteren parça hangisi?", "İkinci gün 4 fazla: {k} + {+(k + 4)} = {30}"),
  },
  "hap": [(0, "İçinde bilinmeyen bulunan {eşitliğe|terime} denklem denir."), (3, "Aynı büyüklüğü {iki|üç} yolla yaz, araya eşittir koy.")],
 },
 "u8k8": {
  "ara": {
   "Toplamı Bilinen İki Sayı": ("e", "Biri t ise öteki nasıl yazılır?", "Toplam 50 kalem: {t − 50} · {+50 − t} · {50 + t}"),
   "Sonra Ne Oldu?": ("e", "6 bilye verince elinde ne kalır?", "Önce z bilye vardı: {z + 6} · {6z} · {+z − 6}"),
   "Kaç Değer Sağlar?": ("e", "Hangisini her değer sağlar?", "Üç denklem: {+x + 1 = x + 1} · {x + 1 = 5} · {x = x + 2}"),
  },
  "hap": [(1, "Toplam belliyse biri x, öteki {toplam − x|toplam + x} olur."), (4, "x'i bulunca {soruyu|denklemi} bir daha oku.")],
 },
 "u8k9": {
  "ara": {
   "Küçüktür, Büyüktür": ("e", "5 hangisine uyar?", "Üç yazı var: {x > 5} · {+x < 6} · {x < 4}"),
   "En Az, En Fazla": ("e", "Hangisi “en az 30” demek?", "Sayı n olsun: {n ≤ 30} · {n < 30} · {+n ≥ 30}"),
   "İki Sınır Arası": ("e", "Üst sınır hangisi?", "Sıcaklık s derece: {10} < {s} < {+25}"),
  },
  "hap": [(1, "İşaretin altında çizgi yoksa sınırdaki sayı {dâhil değildir|dâhildir}."), (5, "Önce {toplamı|sınırı} yaz, sonra sınırla karşılaştır.")],
 },
 "u8k11": {
  "ara": {
   "Yetti mi, Arttı mı?": ("e", "Para tam denk gelebilir, hangisinde?", "Tutar t, para 100 lira: {t < 100} · {+t ≤ 100} · {t > 100}"),
   "Adet Tam Sayıdır": ("e", "En fazla kaç kişi binebilir?", "Kişi sayısı k ≤ 7,8 çıktı: {+7} · {7,8} · {8}"),
   "Her Zaman mı, Hiç mi?": ("e", "Hangisi kalırsa her değer olur?", "Harfler gitti: {9 < 2} · {4 < 4} · {+2 < 9}"),
  },
  "hap": [(1, "Para yettiyse tutar paraya eşit de {olabilir|olamaz}."), (3, "Oyun, bilet, kişi sayısı {tam|kesirli} sayı olmalıdır.")],
 },
 "u8k12": {
  "ara": {
   "Domino ile Tek ve Çift": ("e", "Hangisinde bir nokta açıkta kalır?", "Noktaları eşleştir: {8} · {12} · {+11}"),
   "Karşıt Örnek": ("e", "“Her kuş uçar.” sözünü hangisi çürütür?", "Üç hayvan: {kartal} · {+penguen} · {yarasa}"),
   "En Az Bir": ("e", "Hangisini göstermek için tek örnek yeter?", "İki söz: {+En az bir sayı 7'den büyüktür.} · {Her sayı 7'den büyüktür.}"),
  },
  "hap": [(1, "“Her” diyen ifadede çok örnek denemek ispat yerine {geçmez|geçer}."), (3, "“Her” diyen ifadeyi çürütmek için {tek|en az yüz} karşıt örnek yeter.")],
 },
 "u8k13": {
  "ara": {
   "Tek Sayı: 2a + 1": ("e", "Hangi parça sayıyı tek yapıyor?", "Tek sayı: {2k} {+1 fazlası}"),
   "İki Çift Sayının Toplamı": ("e", "Çift olduğunu hangi çarpan gösteriyor?", "Toplam şöyle yazıldı: {+2} çarpı {(k + n)}"),
   "Ardışık Üç Sayının Toplamı": ("e", "Toplam hangisinin 3 katı?", "Üç sayı var: {8} · {+9} · {10}"),
  },
  "hap": [(1, "Farklı sayılara {farklı|aynı} harf ver."), (4, "Ardışık üç sayının toplamı, {ortadakinin|en küçüğün} 3 katıdır.")],
 },
}
