"""⚡ Hızlı, animasyonsuz konu verisi: Own It 2. dönem Unit 9 (u9k1, u9k2, u9k3, u9k5, u9k6; 31 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py own2
Biçim ve kurallar ing1.py ile aynı: soru Türkçe, göster cümlesi İngilizce ve bizim."""
KONU = {
 "u9k1": {
  "ara": {
   "journey": ("a", "Yolun ne kadar sürdüğünü hangi cümle söylüyor?", "{The museum has got four floors.} {+It took nine hours by train.} {We slept in a tent.}"),
   "trip": ("a", "Aynı gün gidip dönen kim?", "{Ali} lives in Berlin now, {+Ece} went to Bursa and came back in the evening, and {Mert} stayed at home."),
   "sightseeing": ("a", "Ünlü yerleri gezen kim?", "{Nil} is sleeping on the beach, {+Dad} is visiting the old palace, and {Mum} is buying water."),
  },
  "hap": [(1, "{{trip}} {kısa gezi|tatil gemisi} · {{tour}} tur."), (4, "{{go sightseeing}}: {gezip görmek|yer ayırtmak}.")],
 },
 "u9k2": {
  "ara": {
   "accommodation": ("a", "Nerede uyuyacaklarını hangi cümle söylüyor?", "{Our plane leaves at six.} {+We've got a room in a small guest house.} {The weather is great.}"),
   "abroad": ("a", "Ülkesinden çıkan kim?", "{Ali} from Izmir is in Bodrum, {+Ece} from Ankara is in Spain, and {Mert} from Bursa is in Van."),
   "tourist attraction": ("a", "Gezginlerin görmek istediği yer hangisi?", "Our town has got {a car park}, {a bank} and {+a beautiful old palace}."),
  },
  "hap": [(0, "{{accommodation}}: {kalacak|varılacak} yer."), (2, "{{make a booking}}: {yer ayırtmak|yola çıkmak}.")],
 },
 "u9k3": {
  "ara": {
   "be going to: plan": ("a", "Gelecekten söz eden cümle hangisi?", "{I played chess with my grandad.} {+I'm going to plant a lemon tree.} {I like oranges and apples.}"),
   "present continuous: arrangement": ("a", "Buluşma saatini hangi parça söylüyor?", "{I'm meeting} {my cousin} {outside the cinema} {+at half past six}."),
   "isn't going to": ("a", "Bizimle gelmeyecek olan kim?", "{Ali} is going to come with us, {+Nil} isn't going to come, and {Ece} is going to bring cake."),
  },
  "hap": [(1, "{{be going to}} {tahmin|geçmiş} de anlatır."), (2, "{{present continuous}}: günü saati {belli|belirsiz} plan.")],
 },
 "u9k5": {
  "ara": {
   "set off": ("a", "Yola çıkan kim?", "{Ali} is still packing his bag, {+Ece} is leaving the house with her suitcase, and {Mert} is asleep."),
   "get back": ("a", "Eve dönmüş olan kim?", "{Selin} is still in Italy, {+Arda} came home from London last night, and {Nil} is at the airport."),
   "look around": ("a", "Şehri dolaşan kim?", "{Mum} is sleeping at the hotel, {+Dad} is walking through the old town, and {Ece} is swimming."),
  },
  "hap": [(1, "{{set off}} {yola çıkmak|geri dönmek} · {{take off}} havalanmak."), (2, "{{get in}} {varmak|ayrılmak} · {{get back}} geri dönmek.")],
 },
 "u9k6": {
  "ara": {
   "who": ("a", "Öğretmenin ne yaptığını hangi parça söylüyor?", "{I like} {the teacher} {+who tells funny stories} {in class}."),
   "where": ("a", "O dükkânda ne yaptığımızı hangi parça söylüyor?", "{This is} {the shop} {+where we buy bread} {on Sundays}."),
   "whose": ("a", "“Bisikleti kırmızı olan” anlamını hangi parça veriyor?", "{My friend} {+whose bike is red} {lives} {in Ankara}."),
  },
  "hap": [(0, "{{who}} {kişi|yer} için · {{which}} nesne için."), (2, "{{where}} {yer|kişi} için · {{when}} zaman için.")],
 },
}
