"""⚡ Hızlı, animasyonsuz konu verisi: İngilizce (Own It) Unit 3–4 (25 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py own1
Biçim ve kurallar ing1.py ile aynı ("kisa" yalnız Hızlı'da; "(SB s. N)" / "(WB s. N)" notlarını üretici siler). Cümleler kitaptan değil, bizim yazdığımız örneklerdir."""
def D(alan, eski, yeni): return (alan, eski, yeni)
TANIM_A = D("aciklama", "Kitaptaki tanım:", "Tanımı:")
TANIM_B = D("aciklama", "Kitabın tanımı:", "Tanımı:")
TANIM = D("ek", "Kitap:", "Tanımı:")
ORNEK = D("ek", "Kitap:", "Örnek:")
WB = D("ek", "Workbook:", "Örnek:")
KONU = {
 "u3k1": {
  "ara": {
   "greet": ("a", "Yeni komşuları karşılayan kim?", "{+Grandpa} greeted the new neighbours, {my sister} was sleeping, and {Dad} was cooking."),
   "gesture": ("a", "Jest olan hareket hangi cümlede?", "{She ate a sandwich.} {+She put a finger on her lips.} {She slept for an hour.}"),
   "wave": ("a", "Hangi durumda el sallarız?", "{We're doing an exam.} {We're cooking dinner.} {+Our friends are leaving on a bus.}"),
  },
  "kisa": {"smile": [D("ek", "Kitap: herkes", "Herkes")]},
  "hap": [(0, "{{greet}} {selamlamak|bağırmak} · {{smile}} gülümsemek."), (3, "Geçmiş: {{greeted}}, {{smiled}}, {{waved}}, {{{shook|shaked} hands}}.")],
 },
 "u3k2": {
  "ara": {
   "describe": ("a", "Kediyi tarif eden cümle hangisi?", "{We lost our cat last night.} {+It's small and grey, with a white nose.} {Please call us.}"),
   "post": ("a", "İnternette paylaştığı şey hangisi?", "Selin wrote {a poem}, made {a cake} and posted {+a short video}."),
   "translate": ("a", "Yazıyı çeviren kim?", "{+Ali} translated the letter, {Selin} interpreted the speech, and {Mert} posted a photo."),
  },
  "kisa": {"describe": [TANIM_A], "interpret": [TANIM_A], "post": [TANIM_A], "translate": [D("ek", "Kitap: makineler", "Makineler")]},
  "hap": [(1, "{{translate}} {yazıyı|konuşmayı} çevirmek · {{interpret}} konuşmayı çevirmek."), (2, "{{describe}} {tarif etmek|çevirmek} · {{post}} internette paylaşmak.")],
 },
 "u3k3": {
  "ara": {
   "could": ("a", "Geçmişteki yeteneği hangi cümle anlatıyor?", "{My sister can draw well.} {+My grandpa could draw well.} {I'm drawing a tree now.}"),
   "will be able to": ("a", "Bugün yapamadığı, ileride yapabileceği iş hangisi?", "Selin can {ride a bike} and {swim}. In ten years, she'll be able to {+drive a car}."),
   "won't be able to": ("a", "Maça gelemeyecek olan kim?", "{Ali} can come to the match, {+Mert} won't be able to come, and {Ece} will be able to come later."),
  },
  "kisa": {"can": [D("aciklama", "Kitap: {{can}}", "{{can}}")], "couldn't": [D("ek", "Kitap: makineler", "Makineler")]},
  "hap": [(1, "Hepsinden sonra fiil {yalın|-ing ile} gelir: {{can speak}}, {{could read}}, {{will be able to chat}}."), (3, "Gelecek sorusu: {{{Will|Can} you be able to help me?}}")],
 },
 "u3k4": {
  "ara": {
   "say sorry": ("a", "Hangi durumda özür dileriz?", "{We win a race.} {+We break a friend's phone.} {We eat breakfast.}"),
   "tell a joke": ("a", "Komik bir şey anlatan kim?", "{Ece} is telling us her address, {Selin} is telling us the time, and {+Mert} is telling a joke."),
   "tell a lie": ("a", "Ali'nin yalanı hangi cümlede?", "Ali doesn't have any pets. He said, {“I'm twelve.”} {+“My dog ate my homework.”} {“I'm tired.”}", "Ali'nin köpeği yok."),
  },
  "kisa": {"say yes/no": [D("ek", "Kitap: istemediğin", "İstemediğin")]},
  "hap": [(1, "{{tell}}: {{a joke}}, {{{a lie|sorry}}}, {{the truth}}, {{a story}}, {{someone a secret}}."), (3, "Geçmiş: {{said}}, {{{told|telled}}}.")],
 },
 "u3k5": {
  "ara": {
   "for": ("a", "Ne kadar sürdüğünü hangi parça söylüyor?", "{My aunt} has worked {in Ankara} {+for three years}."),
   "since": ("a", "Başlangıç zamanını hangi parça söylüyor?", "{My parents} have had {this car} {+since May}."),
   "haven't / hasn't … for / since": ("a", "Uzun süredir yapılmayan iş hangi cümlede?", "{I visit my grandma every Sunday.} {+I haven't visited my aunt since last summer.} {I'm going to the park now.}"),
  },
  "kisa": {"for": [D("ek", "Kitap: {{We use", "Kural: {{We use")], "since": [D("ek", "Kitap: {{since}}", "{{since}}")]},
  "hap": [(0, "Süre → {{for}}: {{for hours}}, {{for {ten years|Monday}}}, {{for ages}}."), (1, "Başlangıç → {{since}}: {{since 1 pm}}, {{since 2015}}, {{since {this morning|two hours}}}.")],
 },
 "u3k6": {
  "ara": {
   "past simple": ("a", "Bitmiş, zamanı belli iş hangi cümlede?", "{I've had this bag for years.} {+I lost my keys yesterday.} {I'm learning to cook.}"),
   "present perfect": ("a", "Hâlâ süren durum hangi cümlede?", "{+Ece has had a cat since 2019.} {Mert had a cat in 2010.} {Ali lost his cat last week.}"),
   "before / later on": ("a", "En son yapılan iş hangisi?", "We {cooked some pasta} and {ate it}. Later on, we {+went for a walk}."),
  },
  "kisa": {"past simple": [ORNEK], "present perfect": [ORNEK], "all my life": [D("ek", "Kitaptaki anlamı:", "Anlamı:")],
           "over the last few years": [D("aciklama", "Kitaptaki anlamı:", "Anlamı:"), D("ek", "{{over the last few years}}: son birkaç yıldır. Kitaptaki listicle bu ifadeyle başlıyor.", "")],
           "before / later on": [D("ek", "Kitaptaki anlamlar:", "Anlamları:")], "these days / soon": [D("ek", "Kitaptaki anlamlar:", "Anlamları:")]},
  "hap": [(0, "Bitti, zamanı {belli|belli değil} → {{past simple}}: {{I went to Liverpool in June.}}"), (3, "Önce {{Have you ever ...?}}, sonra ayrıntı {{When {did|have} you ...?}}")],
 },
 "u4k1": {
  "ara": {
   "have a fever": ("a", "Ateşi olan kim?", "{Ece} has a headache, {+Ali} has a fever, and {Mert} has a broken arm."),
   "get better": ("a", "Artık hasta olmadığını hangi cümle anlatıyor?", "{I got ill on Sunday.} {I stayed in bed for two days.} {+I got better on Wednesday.}"),
   "get stressed": ("a", "Hangi durum bizi strese sokar?", "{+You can't find your passport at the airport.} {You're lying on the beach.} {You're eating ice cream.}"),
  },
  "kisa": {"get ill": [TANIM_B], "have a fever": [D("ek", "Kitaptaki hasta:", "Hasta böyle der:")], "sneeze": [D("ek", "Kitap: {{imagine", "Örnek: {{Imagine")], "get better": [TANIM_B]},
  "hap": [(2, "{{get stressed}} stres olmak; zıddı {{{relax|get ill}}}."), (3, "Geçmiş: {{got ill}}, {{{had|has} a fever}}, {{got better}}.")],
 },
 "u4k2": {
  "ara": {
   "warm up": ("a", "Hangi iş spordan önce yapılmış?", "First we {+warmed up}, then we {played basketball}, and finally we {had a shower}."),
   "sweat": ("a", "Hangisini yapınca çok terleriz?", "{We watch a film.} {+We run up a hill in the sun.} {We drink cold water.}"),
   "get enough sleep": ("a", "Yeterince uyumuş olan kim?", "{Ali} slept for three hours, {+Selin} slept for nine hours, and {Mert} slept for four hours."),
  },
  "kisa": {"go jogging": [D("ek", "Kitaptaki soru:", "Soru:")], "warm up": [TANIM_B, D("ek", "Kitap hatırlatıyor: koşmadan", "Koşmadan")],
           "sweat": [D("ek", " Kitaptaki çocuk çok terliyor, elbiseleri sırılsıklam oluyor.", "")], "get enough sleep": [D("ek", "Kitap: herkesin", "Herkesin")]},
  "hap": [(0, "Spordan {önce|sonra} {{warm up}}: ısın."), (3, "{{relax}} {rahatla|terle} · {{get enough sleep}} yeterince uyu.")],
 },
 "u4k3": {
  "ara": {
   "too + adjective": ("a", "Çorbanın içilemediğini hangi cümle anlatıyor?", "{This soup is very hot, and I love it.} {+This soup is too hot to eat.} {This soup isn't hot.}", "{{too}} varsa bir şey olmuyor."),
   "too much": ("a", "Hangisinin önüne {{too much}} gelir?", "{cars} · {+sugar} · {questions}", "Sayılamayan isim arıyoruz."),
   "a little": ("a", "Az miktarda olan yiyecek hangisi?", "There's {lots of bread} and {too much rice}, but only {+a little cheese}."),
  },
  "kisa": {"too + adjective": [ORNEK, D("ek", "Liste o kadar uzun ki hepsini cevaplayamıyorlar.", "Soru listesi o kadar uzun ki hepsi cevaplanamıyor.")], "too many": [ORNEK], "too much": [ORNEK], "a few": [ORNEK], "a little": [ORNEK]},
  "hap": [(1, "Sayılamayan: {{a little}} · {{too {much|many}}} · {{enough}}."), (2, "{{too}} + sıfat: {{too long}} · sıfat + {{enough}}: {{{old enough|enough old}}}.")],
 },
 "u4k4": {
  "ara": {
   "carbohydrates": ("a", "Karbonhidratı bol olan yiyecek hangisi?", "For lunch, we had {+pasta}, {a tomato} and {some cheese}."),
   "dairy products": ("a", "Sütten yapılan yiyecek hangisi?", "There are {two oranges}, {+some yoghurt} and {a loaf of bread} in the kitchen."),
   "a balanced diet": ("a", "Dengeli beslenen kim?", "{Ali} only eats chips and {Mert} only eats sweets, but {+Ece} eats fish, vegetables, fruit and bread."),
  },
  "kisa": {"carbohydrates": [TANIM], "fat": [D("ek", "Kitap: dengeli", "Dengeli")], "fibre": [ORNEK], "vitamins": [ORNEK], "dairy products": [TANIM],
           "calories": [TANIM], "nutrition": [TANIM], "a balanced diet": [TANIM]},
  "hap": [(0, "{{carbohydrates}} {enerji|sindirim} · {{protein}} büyüme ve güç."), (2, "{{vitamins}} meyve ve sebzede · {{dairy products}} {sütten|etten} yapılanlar.")],
 },
 "u4k5": {
  "ara": {
   "should": ("a", "Tavsiye veren cümle hangisi?", "{You look tired.} {+You should drink some water.} {You were at the gym.}"),
   "shouldn't": ("a", "Kötü bir fikir olan hangisi?", "You should {wear a helmet} and {check your bike}, but you shouldn't {+ride at night without lights}."),
   "What should …?": ("a", "Tavsiye isteyen cümle hangisi?", "{+Where should I put all these books?} {My room is very small.} {Do you like reading?}"),
  },
  "kisa": {"shouldn't": [ORNEK], "Should I …?": [ORNEK], "What should …?": [D("ek", "Kitaptaki örnek ve cevabı:", "Örnek ve cevabı:")]},
  "hap": [(3, "Soru: {{{Should I|I should} ...?}} · {{What should I do?}}"), (4, "Kısa cevap: {{Yes, you {should|do}.}} / {{No, you shouldn't.}}")],
 },
 "u4k6": {
  "ara": {
   "How about + -ing?": ("a", "Öneri yapan cümle hangisi?", "{I'm bored at home.} {+How about playing chess?} {Is it raining outside?}"),
   "Why don't you …?": ("a", "Önerilen iş hangisi?", "You {can't sleep} and you {feel tired}. Why don't you {+turn off your phone}?"),
   "Make sure you …": ("a", "Mutlaka yapılması gereken iş hangisi?", "You can {take photos} or {buy a snack}, but make sure you {+bring your ticket}."),
  },
  "kisa": {"How about + -ing?": [D("ek", "Robby, stresli Nicole'e koşuyu öneriyor. ", "")],
           "You could always/just …": [D("ek", "Robby: {{You could just go for a walk.}} Brightongirl:", "Örnek: {{You could just go for a walk.}}")],
           "Have you tried + -ing?": [D("ek", "Workbook'taki Tom da soruyor:", "Örnek:")], "Why don't you …?": [WB], "Make sure you …": [D("ek", " Kitaptaki Beatriz bu hatayı yapıyor.", "")], "I recommend + -ing": [WB]},
  "hap": [(0, "{{-ing}} alanlar: {{{How about|Why don't you} going ...?}} · {{Have you tried making ...?}} · {{I recommend having ...}}"),
          (1, "Yalın fiil alanlar: {{Why don't you look ...?}} · {{You could always ask ...}} · {{{Make sure you|I recommend} listen ...}}")],
 },
}
