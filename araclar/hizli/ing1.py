"""⚡ Hızlı, animasyonsuz konu verisi: İngilizce (MEB) 3.–5. ünite (25 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py ing1
Biçim tr1.py ile aynı; ek alan "kisa": {kavram: [(alan, eski parça, yeni parça)]} (not kısaltma; yalnız Hızlı'da). "(s. N)" notlarını üretici kendisi siler.
Göster cümlesi İngilizce, soru Türkçe. Cümleler kitaptan değil, bizim yazdığımız gündelik örneklerdir; adlarda "Can" kullanılmaz (İngilizce "can" ile karışır).
Hap boşluğu {{…}} içinde olabilir: "{{study}} → {{{studied|studyed}}} okudu"."""
TANIM = ("ek", "Kitaptaki tanım:", "Tanımı:")
ORNEK = ("ek", "Kitapta:", "Örnek:")
KONU = {
 "u3k1": {
  "ara": {
   "be born": ("a", "“Doğdu” anlamını veren parça hangisi?", "{My cousin} {+was born} {in Bursa} {in winter}."),
   "stay": ("a", "Şehrinden ayrılmayan kim?", "{+Selin} stayed in Antalya, but {Mert} moved to Ankara and {Kerem} moved to Bursa."),
   "graduate": ("a", "Diplomayı hangi cümlede almış?", "{My aunt started university in 2015.} {+She graduated in 2019.} {Now she works at a bank.}"),
  },
  "kisa": {"grow up": [ORNEK], "move": [TANIM], "graduate": [TANIM]},
  "hap": [(2, "{{grow up}} → {{grew up}} {büyüdü|mezun oldu}; {{move}} → {{moved}} taşındı; {{stay}} → {{stayed}} kaldı."),
          (3, "{{study}} → {{{studied|studyed}}} okudu; {{graduate}} → {{graduated}} mezun oldu.")],
 },
 "u3k2": {
  "ara": {
   "get married": ("a", "Evlendiğini söyleyen parça hangisi?", "My sister {got engaged} in June and {+got married} in {September}."),
   "raise": ("a", "Çocuk yetiştiren kim?", "{+Our neighbour} raised two boys, {my aunt} got engaged in May, and {my uncle} got married last year."),
   "award": ("a", "Başarısı için ona verilen şey hangisi?", "Ece won {+an award} for {a short story} in {the school magazine}."),
  },
  "kisa": {"raise": [TANIM], "career": [ORNEK], "award": [TANIM], "die": [TANIM]},
  "hap": [(1, "{{get married}} → {{{got|gets} married}} evlendi."), (3, "{{career}} meslek hayatı; {{award}} {ödül|yarışma}: {{won an award}}.")],
 },
 "u3k3": {
  "ara": {
   "When did you …?": ("a", "Yalın hâlde kalan fiil hangisi?", "When {did} {your brother} {+start} {school}?"),
   "Why did you …?": ("a", "Sebebi hangi parça söylüyor?", "{I stayed at home} {yesterday} {+because I was ill}."),
   "in / on + tarih": ("a", "Hangisinin önüne {{on}} gelir?", "{1998} · {+23rd April 2015} · {2020}", "Yalnız yıl varsa {{in}} gelir."),
  },
  "kisa": {"Why did you …?": [("ek", "Kitapta bir cevap da {{To}} ile:", "Cevap {{To}} ile de başlayabilir:")], "Did you …?": [ORNEK], "at the age of": [ORNEK]},
  "hap": [(1, "Diğer olaylar: {{When did you …?}} — {{did}}'den sonra fiil {yalın|geçmiş hâlde}."),
          (4, "Yıl {{in 1809}}; gün ve ay {{{on|in} 3rd May}}; yaş {{at the age of 72}}.")],
 },
 "u4k1": {
  "ara": {
   "reptile": ("e", "Vücudu pullarla kaplı hayvan hangisi?", "We saw {+a crocodile}, {a horse} and {an owl} at the zoo."),
   "habitat": ("a", "Ayının yaşam alanı hangi parçada?", "{The brown bear} {+lives in the mountains} and {eats fish}."),
   "desert": ("a", "Çok az su olan yer hangisi?", "{The forest} gets a lot of rain and {the lake} is full of water, but {+the desert} is very dry."),
  },
  "kisa": {"jungle": [("ek", "Kitaptaki oyunda:", "Soru:")]},
  "hap": [(1, "Memeliler {sıcakkanlı|soğukkanlı} ve tüylüdür, yavruları sütle beslenir."),
          (4, "Yaşam alanı {{{habitat|wildlife}}}; orman {{jungle}}; çöl {{desert}}.")],
 },
 "u4k2": {
  "ara": {
   "endangered": ("a", "Nesli tehlikede olan hayvanlar hangi cümlede?", "{There aren't any dinosaurs today.} {+There are only a few of these birds in the world.} {There are millions of cats.}", "Çok az kalmışsa nesli tehlikededir."),
   "tusk": ("a", "Filin dişlerini hangi parça söylüyor?", "This old elephant has {small eyes}, {+two white tusks} and {very big ears}."),
   "pollute": ("a", "Suyu kirleten hangisi?", "{The children} cleaned the beach, but {+the old factory} polluted {the river}."),
  },
  "hap": [(0, "{{extinct}}: {hiç kalmadı|çok az kaldı} (Dodo kuşu)."),
          (3, "Hayvanlar kürkleri ({{fur}}), derileri ({{skin}}) ve fildişleri ({{{tusks|wings}}}) için avlandı.")],
 },
 "u4k3": {
  "ara": {
   "shouldn't": ("a", "Yapılmaması gereken şey hangi cümlede?", "{We should be quiet in the library.} {+You shouldn't eat too much sugar.} {I can swim very fast.}"),
   "stop hunting": ("a", "Hangi işi bırakmalıyız?", "We should {clean the beach}, {plant trees} and stop {+using plastic bags}."),
   "feed": ("a", "Köpeğe yiyecek veren kim?", "{Ali} is washing the dog, {+Ece} is feeding it, and {Kerem} is taking photos."),
  },
  "kisa": {"shouldn't": [("ek", "Kitapta emir cümleleri öneriye çevriliyor:", "Emri öneriye çevirelim:")],
           "stop hunting": [("ek", " · ", " ")],   # robot "·" işaretini "çarpı" diye okuyor
           "feed": [("aciklama", " Kitap sokak hayvanlarını beslemeyi öneriyor.", "")]},
  "hap": [(2, "Öneri istemek: {{What {should|did} we do?}}"), (5, "Emirden öneriye: {{Don't destroy …}} → {{We {shouldn't|should} destroy …}}")],
 },
 "u5k1": {
  "ara": {
   "news": ("a", "Fırtınayı hangi programdan öğrenmişler?", "We watched {a funny film} and {a cartoon}. Then we learned about the storm from {+the news}."),
   "documentary": ("a", "Arıları hangi program anlatmış?", "{+A documentary} taught me how bees make honey. My brother watched {a sitcom} and {a football match}."),
   "commercial": ("a", "Bir ürünü satmaya çalışan hangisi?", "We watched {a film}. Then {+a commercial} showed us {a new phone}."),
  },
  "hap": [(1, "{{sitcom}} komedi dizisi; {{soap opera}} {pembe dizi|yarışma}."), (5, "{{commercial}} reklam: {ürünü|haberi} kısa filmle tanıtır.")],
 },
 "u5k2": {
  "ara": {
   "prefer … to …": ("a", "Kız kardeşim hangisini daha az seviyor?", "{My sister} prefers {tea} to {+milk}.", "{{to}}'dan sonra gelen, daha az sevilendir."),
   "Which programmes do you prefer watching?": ("a", "Karşısındakinin tercihini soran cümle hangisi?", "{What time is it?} {+Which games do you prefer playing?} {Did you do your homework?}"),
   "amusing": ("a", "Güldüren film hangisi?", "{The first film} was boring, {+the second one} was amusing, and {the last one} was dull."),
  },
  "hap": [(3, "{{prefer X to Y}}: {X'i Y'ye|Y'yi X'e} tercih etmek ({{than}} değil!)."),
          (5, "Sıfatlar: {{boring}} sıkıcı, {{amusing}} {eğlenceli|üzücü}, {{educational}} eğitici.")],
 },
}
