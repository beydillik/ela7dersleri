"""⚡ Hızlı, animasyonsuz konu verisi: Own It 2. dönem Unit 6 (u6k1, u6k2, u6k4, u6k5; 30 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py own2
Biçim ve kurallar ing1.py ile aynı: soru Türkçe, göster cümlesi İngilizce ve bizim."""
KONU = {
 "u6k1": {
  "ara": {
   "boil": ("a", "Fokurdayan sıvı hangi cümlede?", "{The milk is cold.} {+There are bubbles in the hot water.} {The cup is empty.}"),
   "stir": ("a", "Kaşıkla döndüren kim?", "{Mert} eats an apple, {+Ece} turns a spoon in her soup, and {Ali} opens the fridge."),
   "freeze": ("a", "Katı hâle gelen su hangi cümlede?", "{The tea is sweet.} {The rain is warm.} {+The lake is hard and white today.}"),
  },
  "hap": [(0, "{{add}} eklemek · {{stir}} {karıştırmak|örtmek}."), (2, "{{pour}}: {dökmek|dondurmak}, boşaltmak.")],
 },
 "u6k2": {
  "ara": {
   "pull": ("a", "Eşyayı kendine getiren kim?", "{Mert} kicks the ball, {Ali} sits on the box, and {+Selin} brings the chair towards her."),
   "increase": ("a", "Çoğalma hangi cümlede?", "{+We had ten books, and now we have fifty.} {We had ten books, and now we have two.} {We had ten books, and we still have ten.}"),
   "dip": ("a", "Kısa süre suya giren hangisi?", "{The cat} sleeps on the sofa, {+my hand} goes in the water and comes out, and {the soap} is dry."),
  },
  "hap": [(0, "{{press}} basmak · {{pull}} {çekmek|artırmak}."), (2, "{{increase}} artırmak · {{reduce}} {azaltmak|batırmak}.")],
 },
 "u6k4": {
  "ara": {
   "cardboard": ("a", "Kalın kâğıttan yapılan hangisi?", "We've got {a metal spoon}, {+a cereal box} and {a wooden chair}."),
   "rubber": ("a", "Esneyen malzeme hangi cümlede?", "{The plate falls and breaks.} {The stone is very heavy.} {+The balloon gets bigger and bigger.}"),
   "can": ("a", "Teneke kutuyu hangi cümle anlatıyor?", "{+You open the metal lid and drink the cola.} {You put the pencils in a soft bag.} {You see the honey through the glass.}"),
  },
  "hap": [(0, "{{leather}} deri · {{silk}} {ipek|karton}."), (2, "{{jar}} {kavanoz|kutu} · {{can}} teneke kutu.")],
 },
 "u6k5": {
  "ara": {
   "was / were": ("a", "Birden çok şeyi hangi cümle anlatıyor?", "{The door was closed.} {+The songs were written in 2010.} {The book was sold.}"),
   "wasn't / weren't": ("a", "Olumsuz cümle hangisi?", "{The lights were turned off.} {The dog was washed.} {+The letters weren't sent.}"),
   "by": ("a", "İşi yapanı gösteren parça hangisi?", "{The story} {was written} {+by my sister}."),
  },
  "hap": [(0, "Geçmişte: bir şey {{was made}}, çok şey {{{were|is} made}}."), (3, "{{by}}: “{tarafından|içinde}”.")],
 },
}
