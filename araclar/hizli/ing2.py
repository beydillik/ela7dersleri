"""⚡ Hızlı, animasyonsuz konu verisi: İngilizce MEB 2. dönem (Unit 6–10; 31 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py ing2
Biçim ve kurallar ing1.py ile aynı: soru Türkçe, göster cümlesi İngilizce ve bizim."""
KONU = {
 "u6k1": {
  "ara": {
   "wrap": ("a", "Hediyeyi paketleyen kim?", "{Ali} is blowing up balloons, {+Nil} is putting colourful paper around the present, and {Mert} is cutting the cake."),
   "guest": ("a", "Partiye dışarıdan gelen kim?", "{Mum} is in the kitchen, {+Aunt Selin} is at the door with a cake, and {Dad} is setting the table."),
   "fancy": ("a", "Kostüm giyen kim?", "{Mert} is wearing his school uniform, {+Ece} is dressed as a lion, and {Nil} is wearing jeans."),
  },
  "hap": [(1, "{{decorate}} {süslemek|davet etmek} · {{wrap}} paketlemek."), (3, "{{beverage}}: {içecek|misafir}.")],
 },
 "u6k2": {
  "ara": {
   "First": ("a", "En başta yapılan iş hangisi?", "{After that, stir the soup.} {+First, chop the carrots.} {Finally, turn off the cooker.}"),
   "should": ("a", "Öneri veren cümle hangisi?", "{My sister is at school now.} {+You should drink more water.} {We went to the park.}"),
   "Let's …": ("a", "Birlikte yapmayı öneren cümle hangisi?", "{I played chess with Ali yesterday.} {+Let's play chess after school.} {Ali is good at chess.}"),
  },
  "hap": [(2, "{{Finally}}: {son|ilk} olarak."), (3, "{{should}} + {yalın fiil|-ing}: -meli, -malı.")],
 },
 "u6k3": {
  "ara": {
   "Would you like …?": ("a", "İkram eden cümle hangisi?", "{I don't eat chocolate.} {+Would you like some chocolate?} {The chocolate is in the box.}"),
   "No, thanks.": ("a", "İkramı kabul etmeyen kim?", "{Ece} takes two biscuits, {+Mert} says he isn't hungry, and {Nil} asks for more tea."),
   "a little": ("a", "Tek tek sayılmayan hangisi?", "We've got {a few oranges}, {+a little honey} and {four tomatoes}."),
  },
  "hap": [(1, "{{Yes, please.}} {kabul|soru} · {{No, thanks.}} ret."), (3, "{{a little}} {sayılmayanlar|sayılanlar} için: {{a little milk}}.")],
 },
 "u7k1": {
  "ara": {
   "dream": ("a", "Hayalini söyleyen kim?", "{Ali} had eggs for breakfast, {+Nil} wants to be a singer one day, and {Mert} is late for school."),
   "guess, predict": ("a", "Tahmin yapan cümle hangisi?", "{We had fish last night.} {+I think our team will win.} {My shoes are under the bed.}"),
   "peaceful": ("a", "Huzurlu yeri hangi cümle anlatıyor?", "{Two men are shouting in the street.} {+The village is quiet and everyone is kind.} {The dogs are fighting again.}"),
  },
  "hap": [(1, "{{guess}}, {{predict}}: {tahmin etmek|hediye almak}."), (2, "{{believe}} {inanmak|hayal etmek} · {{receive}} almak.")],
 },
 "u7k2": {
  "ara": {
   "won't": ("a", "Bugün gelmeyecek olan kim?", "{Nil} will come at three, {+Arda} won't come today, and {Selin} will come after lunch."),
   "Will you …?": ("a", "Geleceği soran cümle hangisi?", "{Did you see the new film?} {+Will you watch the match tonight?} {Are you reading a book?}"),
   "may": ("a", "Emin olmayan kim?", "{Ali} will go to Izmir, {+Ece} may go to Izmir, and {Mert} won't go anywhere."),
  },
  "hap": [(1, "{{won't}}: {olmayacak, yapmayacak|olacak, yapacak}."), (2, "{{may}}: {belki|kesinlikle}.")],
 },
 "u8k1": {
  "ara": {
   "bakery": ("a", "Fırında olan kim?", "{Ali} is looking at a painting, {+Nil} is buying hot bread, and {Mert} is watching a film."),
   "movie theatre": ("a", "Sinemada olan kim?", "{+Arda} is sitting in front of a huge screen, {Ece} is choosing some apples, and {Selin} is drinking tea."),
   "amusement park": ("a", "Lunaparkta olan kim?", "{Dad} is buying a newspaper, {Mum} is at work, and {+Kerem} is riding a roller coaster."),
  },
  "hap": [(0, "{{bakery}} {fırın|sinema} · {{grocery}} market, bakkal."), (4, "{{amusement park}}: {lunapark|alışveriş merkezi}.")],
 },
 "u8k2": {
  "ara": {
   "chemist's": ("a", "Eczaneye gitmesi gereken kim?", "{Ece} wants some bread, {+Dad} needs cough medicine, and {Mert} is looking for a novel."),
   "police station": ("a", "Karakola gitmesi gereken kim?", "{Nil} wants to read a story, {Ali} has got a toothache, and {+Selin} saw a thief in the shop."),
   "library": ("a", "Kütüphanede olan kim?", "{+Kerem} is in a silent room full of books, {Mum} is talking to a doctor, and {Dad} is buying aspirin."),
  },
  "hap": [(0, "{{chemist's}}: {eczane|hastane}."), (3, "{{fire station}}: {itfaiye|karakol}.")],
 },
 "u8k3": {
  "ara": {
   "to + fiil": ("a", "Amacı hangi parça söylüyor?", "{Mert} {opened the box} {+to feed the kitten} {on Monday}."),
   "because": ("a", "Nedeni hangi parça söylüyor?", "{I drank} {two glasses of water} {+because I was thirsty}."),
   "so": ("a", "Sonucu hangi parça söylüyor?", "{The lift was broken} {yesterday,} {+so we used the stairs}."),
  },
  "hap": [(2, "{{because}}: {çünkü|bu yüzden}."), (3, "{{so}}: {bu yüzden|çünkü}.")],
 },
 "u9k1": {
  "ara": {
   "recycle": ("a", "Geri dönüşüm yapan kim?", "{Ali} is throwing a can into the sea, {+Nil} is putting empty boxes in the paper bin, and {Mert} is burning leaves."),
   "pollution": ("a", "Kirliliği hangi cümle anlatıyor?", "{The birds are singing.} {+There is oil all over the beach.} {The sun is shining today.}"),
   "eco-friendly": ("a", "Çevre dostu davranan kim?", "{Dad} is driving to the shop next door, {Ece} is leaving the lights on, and {+Mum} is cycling to work."),
  },
  "hap": [(0, "{{pollution}} {kirlilik|iklim} · {{waste}} atık."), (3, "{{recycle}}: {geri dönüştürmek|kirletmek}.")],
 },
 "u9k2": {
  "ara": {
   "should": ("a", "Öneri veren cümle hangisi?", "{I walked to the park yesterday.} {+You should take a cloth bag with you.} {My bag is blue and white.}"),
   "mustn't": ("a", "Yasağı hangi cümle söylüyor?", "{You can sit on the grass.} {You must close the gate.} {+You mustn't feed the animals.}"),
   "Because …": ("a", "Nedeni hangi parça söylüyor?", "{We planted} {ten trees} {in the garden} {+because we need shade}."),
  },
  "hap": [(1, "{{must}}: kesinlikle {yapmalı|yapmamalı}."), (3, "{{have to}}: {zorunda olmak|izin istemek}.")],
 },
 "u10k1": {
  "ara": {
   "orbit": ("a", "Bir şeyin çevresinde dönen hangisi?", "{The stars are shining.} {+The Moon goes around the Earth.} {Ali is looking at the sky.}"),
   "gravity": ("a", "Yer çekimini hangi cümle gösteriyor?", "{The sky is very dark tonight.} {+The cup fell off the table.} {The stars are far away.}"),
   "meteor": ("a", "Gök taşı gören kim?", "{Nil} saw a big white bird, {Mert} saw a plane, and {+Kerem} saw a burning rock in the sky."),
  },
  "hap": [(0, "{{solar system}}: {Güneş Sistemi|güneş enerjisi}."), (3, "{{gravity}} yer çekimi · {{surface}} {yüzey|yörünge}.")],
 },
 "u10k3": {
  "ara": {
   "explore": ("a", "Keşfe çıkan kim?", "{Ece} is sleeping in her tent, {+Kerem} is walking around the new island with a map, and {Dad} is making tea."),
   "there was, there were": ("a", "Geçmişi anlatan cümle hangisi?", "{There is a clock on the wall.} {+There was a clock on the wall.} {There are two clocks on the desk.}"),
   "When did …?": ("a", "Zamanı soran cümle hangisi?", "{Who closed the door?} {+When did the bus leave?} {Where is my coat?}"),
  },
  "hap": [(0, "{{explore}} araştırmak · {{discover}} {keşfetmek|kurtarmak}."), (3, "{{When did …?}} + {yalın fiil|geçmiş fiil}: ne zaman?")],
 },
}
