"""⚡ Hızlı, animasyonsuz konu verisi: Own It 2. dönem Unit 5 (u5k1, u5k2, u5k4; 30 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py own2
Biçim ve kurallar ing1.py ile aynı: soru Türkçe, göster cümlesi İngilizce ve bizim."""
KONU = {
 "u5k1": {
  "ara": {
   "pollution": ("a", "Kirlilik hangi cümlede anlatılıyor?", "{The sky is blue today.} {+There is oil all over the river.} {We walk to school.}"),
   "climate change": ("a", "İklimin değiştiğini hangi cümle gösteriyor?", "{+Our winters are warmer than thirty years ago.} {It's raining in the park now.} {I like cold drinks in summer.}"),
   "energy": ("a", "En az enerjiyi kim harcıyor?", "{Mert} watches TV all day, {Ece} never turns off the lights, and {+Selin} reads by the window."),
  },
  "hap": [(0, "{{pollution}} {kirlilik|çevre} · {{waste}} atık, çöp."), (4, "{{{save|cause} energy}}: enerji tasarrufu yapmak.")],
 },
 "u5k2": {
  "ara": {
   "wildlife": ("a", "Yaban hayatına kim yardım ediyor?", "{Mert} walks his dog, {+Ece} puts out water for the wild birds, and {Ali} cleans his room."),
   "endangered species": ("a", "Sayısı çok azalan hayvan hangi cümlede?", "{There are cats in every street.} {+There are only sixty of these birds in the world.} {My uncle has two hundred chickens.}"),
   "solar power": ("a", "Güneş enerjisini hangi cümle anlatıyor?", "{+The sun heats our water at home.} {We put wood on the fire.} {My torch needs two batteries.}"),
  },
  "hap": [(0, "{{wildlife}} yaban hayatı · {{marine life}} {deniz canlıları|güneş enerjisi}."), (4, "{{protect}} {korumak|azaltmak} · {{destroy}} yok etmek.")],
 },
 "u5k4": {
  "ara": {
   "cliff": ("a", "Hangi cümlede dik bir yerden söz ediliyor?", "{The garden is flat and green.} {+Don't fall, the sea is far below us!} {The sand is warm.}"),
   "cave": ("a", "Mağarada olan hangisi?", "{The fish} is in the river, {the bird} is in a tree, and {+the bear} is deep inside the mountain."),
   "waterfall": ("a", "Yüksekten dökülen su hangi cümlede?", "{The lake is very quiet.} {+The river drops from the high rocks.} {The boat is small.}"),
  },
  "hap": [(1, "{{cliff}} {uçurum|vadi} · {{cave}} mağara."), (3, "{{stream}} {dere|kıyı} · {{waterfall}} şelale.")],
 },
}
