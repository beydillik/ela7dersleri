"""⚡ Hızlı, animasyonsuz konu verisi: Own It 2. dönem Unit 8 (u8k1–u8k4; 31 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py own2
Biçim ve kurallar ing1.py ile aynı: soru Türkçe, göster cümlesi İngilizce ve bizim."""
KONU = {
 "u8k1": {
  "ara": {
   "pass an exam": ("a", "Sınavı geçen kim?", "{Ali} has to take the exam again, {+Ece} is celebrating her result, and {Mert} didn't go to the exam."),
   "revise for a test": ("a", "Sınava hazırlanan kim?", "{Mert} is watching a film, {+Ece} is learning her history notes, and {Ali} is asleep."),
   "get good grades": ("a", "Güzel haber hangi cümlede?", "{I left my maths book at home.} {+I got 100 in science.} {We've got a test on Monday.}"),
  },
  "hap": [(1, "{{pass}} {geçmek|çalışmak} · {{fail}} kalmak."), (2, "{{revise for a test}}: teste {çalışmak|girmek}.")],
 },
 "u8k2": {
  "ara": {
   "hand in homework": ("a", "Ödevini teslim eden kim?", "{Ali} left his homework at home, {+Nil} gave hers to the teacher, and {Kaan} didn't do it."),
   "pay attention": ("a", "Dersi dikkatle dinleyen kim?", "{Ece} is drawing cats, {+Mert} is listening to the teacher, and {Selin} is looking out of the window."),
   "tell somebody off": ("a", "Kızgın olan kim?", "{+Mum} is shouting at our dog, {Dad} is laughing, and {Grandpa} is reading."),
  },
  "hap": [(1, "{{pay attention}}: {dikkatini vermek|ceza vermek}."), (3, "{{get detention}}: {cezaya kalmak|ödev yapmak}.")],
 },
 "u8k3": {
  "ara": {
   "can: ability": ("a", "Yetenek anlatan cümle hangisi?", "{You can open the window now.} {+My brother can run very fast.} {You can't sit here.}"),
   "be allowed to": ("a", "“İzni var” anlamını hangi parça veriyor?", "{Selin} {+is allowed to} {ride her bike} {to school}."),
   "not allowed to": ("a", "Yasak olan hangi cümlede?", "{We're allowed to swim in the lake.} {+We aren't allowed to climb the trees.} {We can feed the birds.}"),
  },
  "hap": [(2, "{{is allowed to}}: {izni var|izni yok}."), (4, "Soruda {{are}} {başa|sona} geçer: {{Are you allowed to go?}}")],
 },
 "u8k4": {
  "ara": {
   "careful / careless": ("a", "Dikkatsiz olan kim?", "{Ali} checks his answers twice, {+Selin} forgets to write her name, and {Ece} reads the question slowly."),
   "organised / disorganised": ("a", "Dağınık olan yer hangisi?", "{The kitchen} is clean, {the garden} is tidy, but {+the bedroom} has clothes everywhere."),
   "polite / rude": ("a", "Kibar cümle hangisi?", "{Give me the salt!} {+Could I have the salt, please?} {I want the salt now!}"),
  },
  "hap": [(1, "{{mature}} {olgun|uslu} · {{childish}} çocukça."), (3, "{{polite}} {kibar|düzenli} · {{rude}} kaba.")],
 },
}
