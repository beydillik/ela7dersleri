"""Own It 2. dönem Unit 5 (Save our planet!) konu dosyaları u5k1–u5k5 (30 Aralık 2026).
Kullanım: python3 -I araclar/own2/u5.py  → public/own2/konular/u5k*.json; ardından kendiliğinden izle/uret.py (u5k3, u5k5) ve hizli/uret.py (u5k1, u5k2, u5k4).
Konu JSON'unu elle düzenleme; burada düzelt. `ornek` cümleleri kitaptan birebir (SB / WB sayfası ornekTr'de; boşluklu alıştırmada boşluk doldurulmuş). Test cümleleri ve metinler bizim.
Kitap bay ve coast için tanım vermez: oradaki açıklama "kitap dışı"."""
import json, os, runpy, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
globals().update({k: v for k, v in runpy.run_path(f"{K}/araclar/izle/own2/_doga.py").items() if not k.startswith("__")})
RENK = ["#2f7fb8", "#c0453f", "#2f9e6e", "#7a5ce0", "#d9822b", "#c2487f", "#1f9e8f"]
def S(soru, sec, dogru, ipucu, acik, kav=None, **k): return {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k}
def D(ses, sec, dogru, ipucu, tr, kav):   # dinleme
    ne = "kelimeyi" if len(ses.split()) <= 2 and not ses.endswith((".", "!")) else "cümleyi"
    return S(f"Dinle. Hangi {ne} duydun?", sec, dogru, ipucu, f"Duyduğun {ne[:-2]} {{{{{ses}}}}} {tr} (cümle bizim)" if ne == "cümleyi" else f"Duyduğun kelime {{{{{ses}}}}}: {tr}.", kav, dinle=ses)
def M(baslik, metin, kanit, kip, serit, soru, sec, dogru, ipucu, acik, kav, istek, anahtar, kanitne, ele):   # kısa metinli, kanıtlı
    return S(soru, sec, dogru, ipucu, acik + " (metin bizim)", kav, metinBaslik=baslik, metin=["{{" + c + "}}" for c in metin], kanit=kanit, kanitIpucu=kip, serit=serit,
             yardim={"adimlar": [f"Soru ne istiyor? {istek}", f"Anahtar kelime: {anahtar}", f"Kanıt: {kanitne}", f"Şıkları ele: {ele}"]})
def V(ad, svg, aciklama, ek, akilda, ornek, tr, soru, formul=None): return {"ad": ad, "svg": svg, "aciklama": aciklama, "ek": ek, "akilda": akilda, "ornek": ornek, "ornekTr": tr, **({"formul": formul} if formul else {}), "soru": soru}
def F(*p): return [{"t": t, "r": r, **({"alt": a} if a else {})} for t, r, a in p]
W = lambda *p: [{"en": a, "tr": b, **({"ornek": c[0][0], "ornekTr": c[0][1]} if c else {})} for a, b, *c in p]
C = lambda *p: [{"en": a, "tr": b} for a, b in p]
deniz = lambda y=62, r="#3f8fd0": f"<path d='M8,{y} q9,-7 18,0 t18,0 t18,0 t18,0 t18,0 t14,0 V92 H8 Z' fill='{r}'/>"

KONU = {}
KONU["u5k1"] = {
 "giris": "Dünyamızın sorunlarını anlatan 6 söz öğreneceğiz. Önce kartı dinle, sonra soruyu cevapla.",
 "kavramlar": [
  V("the environment", kart(koy(gunes(9), 26, 28, .9), koy(yaprakli(.95), 38, 88), koy(yaprakli(.7), 66, 88), deniz(84), koy(balik(k=.6), 94, 90), koy(bulut(), 84, 30, .5), alt="çevre"),
    "Çevre. Etrafımızdaki hava, su, toprak ve canlılar, hepsi birden.", "{{protect the environment}}: çevreyi korumak.", "çevre",
    "Cycling or walking is better for the environment than travelling by car.", "Bisiklete binmek ya da yürümek, çevre için arabayla gitmekten daha iyidir. (WB s. 40)",
    S("Hava, su, toprak ve canlılar. Hepsine birden ne denir?", ["waste", "the environment", "energy"], 1, "Kartın ilk cümlesini hatırla.", "{{the environment}}: çevre. (SB s. 59)")),
  V("pollution", kart(koy(fabrika(), 58, 92, 1), alt="kirlilik"),
    "Kirlilik. Havanın, suyun ya da toprağın kirlenmesi.", "{{air pollution}}: hava kirliliği. {{reduce pollution}}: kirliliği azaltmak.", "kirlilik",
    "Traffic causes a lot of air pollution in cities.", "Trafik, şehirlerde çok fazla hava kirliliğine yol açar. (WB s. 40)",
    S("Bacadan çıkan kara duman havayı kirletiyor. Buna ne denir?", ["air pollution", "energy", "the environment"], 0, "Havanın kirlenmesini anlatan sözü ara.", "{{air pollution}}: hava kirliliği. (WB s. 40)")),
  V("waste", kart(koy(cop(), 60, 90, 1.25), alt="atık, çöp"),
    "Atık, çöp. Kullanıp attığımız şeyler.", "{{produce waste}}: atık üretmek. {{plastic waste}}: plastik atık.", "atık, çöp",
    "Every year, we put lots of plastic waste into our seas and oceans.", "Her yıl denizlerimize ve okyanuslarımıza çok fazla plastik atık bırakıyoruz. (WB s. 40)",
    S("Boş şişe, eski kâğıt, yemek artığı. Hepsine ne denir?", ["energy", "carbon dioxide", "waste"], 2, "Bunları çöp kutusuna atarız.", "{{waste}}: atık, çöp. (SB s. 59)")),
  V("climate change", kart(koy(dunya(27), 46, 54), "<rect x='86' y='18' width='13' height='56' rx='6.5' fill='#fff'/><circle cx='92.5' cy='80' r='11' fill='#e0565b'/><path d='M92.5,78 V34' stroke='#e0565b' stroke-width='7' stroke-linecap='round'/>", alt="iklim değişikliği"),
    "İklim değişikliği. Dünya'daki havanın yıllar içinde değişmesi.", "{{climate}} iklim, {{change}} değişiklik demek. Kutuplardaki buzlar bu yüzden eriyor. (SB s. 61)", "iklim değişikliği",
    "Climate change causes hotter weather around the world.", "İklim değişikliği, dünyanın her yerinde havanın daha sıcak olmasına yol açar. (WB s. 40)",
    S("Kutuplardaki buzların erimesine ne yol açıyor?", ["the environment", "climate change", "waste"], 1, "Buzlardan söz eden cümleyi hatırla.", "{{climate change}}: iklim değişikliği. (SB s. 61)")),
  V("carbon dioxide", kart(koy(araba("#e0565b"), 46, 86, 1.05), koy(bulut("#aab3c8"), 84, 40, .78), T(84, 45, "CO₂", 19, KOYU), alt="karbondioksit"),
    "Karbondioksit. Arabalar çok üretir; bir gazdır.", "Fazlası, dünyanın ısınmasına yol açar. (WB s. 46)", "karbondioksit gazı",
    "Too much carbon dioxide causes global warming.", "Çok fazla karbondioksit, küresel ısınmaya yol açar. (WB s. 46)",
    S("Arabanın egzozundan hangisi çıkar?", ["carbon dioxide", "climate change", "the environment"], 0, "Bir gazın adını ara.", "Arabalar {{carbon dioxide}} üretir. (SB s. 63)")),
  V("energy", kart(koy(ampul(), 60, 88, 1.4), alt="enerji"),
    "Enerji. Lambayı, telefonu, arabayı çalıştıran güç.", "{{save energy}}: enerji tasarrufu yapmak. {{use energy}}: enerji kullanmak.", "enerji",
    "I try to save energy at home.", "Evde enerji tasarrufu yapmaya çalışırım. (WB s. 40)",
    S("Televizyon çalışırken neyi kullanır?", ["waste", "pollution", "energy"], 2, "Lambayı ve telefonu çalıştıran gücü hatırla.", "{{use energy}}: enerji kullanmak. (WB s. 40)"))],
 "kelimeler": W(("reduce", "azaltmak"), ("produce", "üretmek"), ("cause", "yol açmak"), ("recycle", "geri dönüştürmek"), ("global warming", "küresel ısınma")),
 "cumleler": C(("Traffic causes a lot of air pollution in cities.", "Trafik, şehirlerde çok fazla hava kirliliğine yol açar. (WB s. 40)"), ("Climate change causes hotter weather around the world.", "İklim değişikliği, dünyanın her yerinde havanın daha sıcak olmasına yol açar. (WB s. 40)"),
   ("Too much carbon dioxide causes global warming.", "Çok fazla karbondioksit, küresel ısınmaya yol açar. (WB s. 46)"), ("I try to save energy at home.", "Evde enerji tasarrufu yapmaya çalışırım. (WB s. 40)"), ("Cars are the main cause of air pollution in cities.", "Şehirlerde hava kirliliğinin ana sebebi arabalardır. (WB s. 46)")),
 "resimEslestir": True,
 "akildaKalsin": ["{{pollution}} kirlilik · {{waste}} atık, çöp.", "{{climate change}}: iklim değişikliği.", "{{reduce pollution}}: kirliliği azaltmak.", "{{produce waste}}: atık üretmek.", "{{save energy}}: enerji tasarrufu yapmak."],
 "sorular": [
  D("climate change", ["carbon dioxide", "climate change", "the environment"], 1, "İki kelimenin de baş harfi aynı. Yavaş dinle düğmesini dene.", "iklim değişikliği", "climate change"),
  D("We want to reduce pollution.", ["We want to reduce waste.", "We want to produce energy.", "We want to reduce pollution."], 2, "Hem fiile hem son kelimeye dikkat et.", "Kirliliği azaltmak istiyoruz.", "pollution"),
  S("Bir fabrikanın kirli suyu göle akıyor. Bu, hangisine örnek?", ["climate change", "pollution", "energy"], 1, "Gölün suyuna ne olduğunu düşün.", "Suyun kirlenmesi de kirliliktir: {{water pollution}}. (SB s. 59; örnek bizim)", "pollution"),
  S("“Çok çöp üretiyoruz” demek istiyorsun. Hangisi doğru?", ["We produce a lot of waste.", "We reduce a lot of waste.", "We produce a lot of energy."], 0, "Önce fiili seç: üretmek mi, azaltmak mı?", "{{produce waste}}: atık üretmek. {{reduce}} azaltmak demek. (SB s. 59; cümle bizim)", "waste"),
  S("{{Turn off the lights, please. We need to save ____.}} Boşluğa hangisi gelir?", ["waste", "pollution", "energy"], 2, "Lambalar kapanınca neyi daha az kullanırız?", "Işıkları kapatınca enerji tasarrufu yaparız: {{save energy}}. (WB s. 40; cümle bizim)", "energy"),
  S("Okula nasıl gidersek en az karbondioksit çıkar?", ["by bike", "by car", "by bus"], 0, "Hangisinin motoru yok?", "Bisikletin motoru yoktur, {{carbon dioxide}} çıkarmaz. (WB s. 40; örnek bizim)", "carbon dioxide"),
  M("The Green Club", ["We have a green club at school.", "On Mondays, we pick up old paper and plastic in the garden.", "On Fridays, we plant flowers.", "Everyone in the school can join us."], [1], "Pazartesi gününün geçtiği cümleyi ara.", "Pazartesi günü toplanan şey",
    "Kulüp pazartesi günleri bahçeden ne topluyor?", ["flowers", "energy", "waste"], 2, "Pazartesi ve cuma işlerini karıştırma. Pazartesi ne topluyorlar?", "{{old paper and plastic}}, yani eski kâğıt ve plastik, atıktır: {{waste}}.", "waste",
    "Bahçeden toplanan şeyi istiyor.", "{{Mondays}}, pazartesi günleri.", "Pazartesi yapılan işi anlatan cümleyi bul.", "Her şık için sor: Bu, kâğıt ve plastik için söylenir mi?"),
  M("The City and the Village", ["Mert lives in a big city.", "There are a lot of cars there, and the air is dirty.", "His cousin lives in a small village.", "People walk to work there, and the air is clean."], [1], "{{dirty}} kirli demek. Bu kelimeyi ara.", "Mert'in yaşadığı yerdeki sorun",
    "Mert'in yaşadığı yerdeki sorun hangisi?", ["air pollution", "plastic waste", "cold weather"], 0, "Mert'in şehrinde hava nasıl?", "Mert'in şehrinde hava kirli: {{air pollution}}.", "pollution",
    "Mert'in şehrindeki sorunu istiyor, köydekini değil.", "{{big city}}, büyük şehir.", "Şehrin havasını anlatan cümleyi bul.", "Her şık için sor: Metin bundan söz ediyor mu?")]}

KONU["u5k2"] = {
 "giris": "Bu konuda gezegenimizi, canlıları ve temiz enerjiyi anlatan 6 söz öğreneceğiz. Önce kartı dinle, sonra soruyu cevapla.",
 "kavramlar": [
  V("the planet", kart(koy(dunya(36), 60, 52), alt="gezegen"),
    "Gezegen. {{the planet}} deyince çoğu zaman Dünya'yı anlarız.", "{{destroy the planet}}: gezegeni yok etmek. {{protect the planet}}: gezegeni korumak.", "gezegen, Dünya",
    "We all live on the planet Earth.", "Hepimiz Dünya gezegeninde yaşıyoruz. (WB s. 40)",
    S("Hepimizin üzerinde yaşadığı yer hangisi?", ["the planet Earth", "solar power", "marine life"], 0, "Dünya'yı anlatan sözü ara.", "{{the planet Earth}}: Dünya gezegeni. (SB s. 132)")),
  V("wildlife", kart(koy(yaprakli(.95), 26, 90), koy(geyik(1.05), 68, 90), alt="yaban hayatı"),
    "Yaban hayatı. Doğada kendi başına yaşayan hayvanlar ve bitkiler.", "{{wild}} yabani demek. {{protect wildlife}}: yaban hayatını korumak.", "yaban hayatı",
    "There used to be a lot of wildlife near here, like birds and butterflies, but not now.", "Eskiden buralarda kuşlar, kelebekler gibi pek çok yabani canlı vardı ama şimdi yok. (WB s. 40)",
    S("Hangisi {{wildlife}} örneğidir?", ["evdeki kedi", "ormandaki geyik", "çiftlikteki inek"], 1, "Doğada kendi başına yaşayanı ara.", "Ormandaki geyik doğada yaşar: {{wildlife}}. (SB s. 59; örnek bizim)")),
  V("endangered species", kart(koy(kaplan(1.25), 60, 52), alt="nesli tehlikede"),
    "Nesli tehlikede olan tür. Sayısı çok azalmış canlılar.", "{{danger}} tehlike, {{species}} tür demek.", "nesli tehlikede olan tür",
    "Tigers are an endangered species.", "Kaplanlar, nesli tehlikede olan bir türdür. (WB s. 40)",
    S("Bir hayvandan dünyada çok az kaldı. Ona ne deriz?", ["solar power", "oxygen", "an endangered species"], 2, "İçinde {{danger}}, yani tehlike geçen sözü ara.", "{{an endangered species}}: nesli tehlikede olan bir tür. (SB s. 132)")),
  V("marine life", kart(deniz(26), koy(balina(.95), 64, 54), koy(balik(k=.7), 34, 80), koy(balik("#ffd166", .6), 90, 82), alt="deniz canlıları"),
    "Deniz canlıları. Balıklar, yunuslar, balinalar.", "{{marine}} denizle ilgili, {{life}} yaşam demek.", "deniz canlıları",
    "Plastic in the sea is bad for all marine life, from large whales to small fish.", "Denizdeki plastik, büyük balinalardan küçük balıklara kadar bütün deniz canlıları için kötüdür. (WB s. 40)",
    S("Hangisi {{marine life}} örneğidir?", ["ahtapot", "kartal", "deve"], 0, "Hangisi denizde yaşar?", "Ahtapot denizde yaşar: {{marine life}}. (SB s. 132; örnek bizim)")),
  V("oxygen", kart(koy(yaprakli(1.15), 40, 92), "<circle cx='88' cy='46' r='20' fill='#8fd0ff' stroke='#fff' stroke-width='2'/>", T(88, 53, "O₂", 20, KOYU), alt="oksijen"),
    "Oksijen. Nefes alırken kullandığımız gaz.", "Havanın yüzde 21'i oksijendir. (SB s. 132) Ağaçlar oksijen üretir. (WB s. 40)", "nefes aldığımız gaz",
    "Trees produce oxygen for us to breathe.", "Ağaçlar, nefes almamız için oksijen üretir. (WB s. 40)",
    S("Ağaçlar bizim için ne üretir?", ["plastic waste", "oxygen", "pollution"], 1, "Nefes alırken ona ihtiyacımız var.", "{{Trees produce oxygen.}} Ağaçlar oksijen üretir. (WB s. 40)")),
  V("solar power", kart(koy(gunes(13), 90, 30), koy(panel(1.15), 52, 90), alt="güneş enerjisi"),
    "Güneş enerjisi. Güneş ışığından elde edilen enerji.", "{{solar}} güneşle ilgili demek. {{solar panel}}: güneş paneli. (SB s. 65)", "güneş enerjisi",
    "Solar power from the sun produces a lot of electricity in hot countries.", "Güneş enerjisi, sıcak ülkelerde bol miktarda elektrik üretir. (WB s. 40)",
    S("Hesap makinesi güneş ışığıyla çalışıyor. Neyi kullanıyor?", ["carbon dioxide", "wildlife", "solar power"], 2, "Güneşle ilgili olan sözü ara.", "{{solar power}}: güneş enerjisi. (SB s. 132; örnek bizim)"))],
 "kelimeler": W(("protect", "korumak"), ("destroy", "yok etmek"), ("breathe", "nefes almak"), ("whale", "balina"), ("butterfly", "kelebek")),
 "cumleler": C(("Trees produce oxygen for us to breathe.", "Ağaçlar, nefes almamız için oksijen üretir. (WB s. 40)"), ("Tigers are an endangered species.", "Kaplanlar, nesli tehlikede olan bir türdür. (WB s. 40)"), ("We all live on the planet Earth.", "Hepimiz Dünya gezegeninde yaşıyoruz. (WB s. 40)"),
   ("Plastic in the sea is bad for all marine life, from large whales to small fish.", "Denizdeki plastik, büyük balinalardan küçük balıklara kadar bütün deniz canlıları için kötüdür. (WB s. 40)"), ("Solar power from the sun produces a lot of electricity in hot countries.", "Güneş enerjisi, sıcak ülkelerde bol miktarda elektrik üretir. (WB s. 40)")),
 "resimEslestir": True,
 "akildaKalsin": ["{{wildlife}} yaban hayatı · {{marine life}} deniz canlıları.", "{{endangered species}}: nesli tehlikede olan tür.", "Ağaçlar {{oxygen}} üretir.", "{{solar power}}: güneş enerjisi.", "{{protect}} korumak · {{destroy}} yok etmek."],
 "sorular": [
  D("solar power", ["solar power", "marine life", "wildlife"], 0, "Kaç kelime duydun? İlk kelimeye dikkat et. Yavaş dinle düğmesini dene.", "güneş enerjisi", "solar power"),
  D("They protect marine life.", ["They protect wildlife.", "They destroy marine life.", "They protect marine life."], 2, "Önce fiili yakala: {{protect}} mi, {{destroy}} mi?", "Deniz canlılarını koruyorlar.", "marine life"),
  S("{{There aren't many gorillas now. We must protect them.}} Goriller için hangisini söyleriz?", ["They're marine life.", "They're an endangered species.", "They're solar power."], 1, "Sayıları az mı, çok mu?", "Sayıları çok azaldı: {{an endangered species}}. (WB s. 40; cümle bizim)", "endangered species"),
  S("Okul, elektriğini güneşten almak istiyor. Çatıya ne koymalı?", ["plastic bags", "a big fire", "solar panels"], 2, "Güneşle ilgili olan kelimeyi ara.", "{{solar panels}}, güneş ışığından elektrik üretir. (SB s. 65; örnek bizim)", "solar power"),
  S("{{We need ____ to breathe, and fish need it too.}} Boşluğa hangisi gelir?", ["oxygen", "waste", "pollution"], 0, "{{breathe}} nefes almak demek.", "Nefes almak için oksijen gerekir: {{oxygen}}. (WB s. 40; cümle bizim)", "oxygen"),
  S("“Gezegenimizi yok ediyoruz” demek istiyorsun. Hangisi doğru?", ["We're protecting our planet.", "We're destroying our planet.", "We're reducing our planet."], 1, "“Yok etmek” fiilini ara.", "{{destroy}}: yok etmek. {{protect}} korumak, {{reduce}} azaltmak demek. (SB s. 59; cümle bizim)", "the planet"),
  M("On the Boat", ["Selin is on a boat with her dad.", "They can see three dolphins in the water.", "Then Selin finds a plastic bag near the boat.", "Her dad takes the bag out of the sea."], [1], "Hayvan adı geçen cümleyi ara.", "Selin'in gördüğü hayvanlar",
    "Selin'in gördüğü hayvanlar hangi gruba girer?", ["farm animals", "pets", "marine life"], 2, "Yunuslar nerede yaşar?", "{{dolphins}}, yani yunuslar denizde yaşar: {{marine life}}.", "marine life",
    "Görülen hayvanların grubunu istiyor.", "{{see}}, görmek.", "Hangi hayvanı gördüğünü söyleyen cümleyi bul.", "Her şık için sor: Bu hayvan orada mı yaşar?"),
  M("The Old Forest", ["There is a very old forest near our village.", "Foxes, owls and deer live there.", "Some people want to build a road in the forest.", "We say no, because the animals need their home."], [3], "{{We say no}}, yani hayır diyoruz. Sebebini söyleyen cümleyi ara.", "Yazanın karşı çıkma sebebi",
    "Yazan kişi neyi korumak istiyor?", ["the wildlife in the forest", "the new road", "the houses in the village"], 0, "Hayır demesinin sebebi ne?", "Hayvanların yuvası orman: {{wildlife}}, yaban hayatı.", "wildlife",
    "Yazanın korumak istediği şeyi istiyor.", "korumak.", "Yola neden hayır dediğini anlatan cümleyi bul.", "Her şık için sor: Yazan kişi bunun için mi hayır diyor?")]}

KONU["u5k3"] = {
 "giris": "“Yağmur yağarsa evde kalırız.” İngilizcede böyle cümlelere {{first conditional}} denir. Önce animasyonu izle; şartı ve sonucu bulmayı öğreneceksin.",
 "kavramlar": [
  V("if", kart("<rect x='12' y='30' width='44' height='34' rx='8' fill='#b8661a'/>", T(34, 53, "if", 21), "<path d='M60,47 H74' stroke='#ffd166' stroke-width='5'/><path d='M84,47 L72,39 V55 Z' fill='#ffd166'/>", "<rect x='88' y='30' width='22' height='34' rx='8' fill='#3b6fc4'/>", T(60, 92, "şart → sonuç", 15)),
    "{{if}}: eğer. Türkçedeki “-sa, -se” ekinin işini görür.", "Cümlede iki parça vardır: şart ve sonuç. Şart gerçekleşirse sonuç olur.", "eğer, -sa, -se",
    "We'll pass the exam if we work hard.", "Çok çalışırsak sınavı geçeriz. (WB s. 96)",
    S("{{If it snows, we'll make a snowman.}} Şart hangisi?", ["If it snows", "we'll make", "a snowman"], 0, "{{if}} kelimesinin olduğu parçaya bak.", "Şart, {{if}} ile başlar: {{If it snows}}, kar yağarsa. (WB s. 96; cümle bizim)"),
    [F(("If", "kelime", "eğer"), ("we work hard", "fiil", "şart"), (",", "diger", ""), ("we'll pass the exam", "sonuc", "sonuç"))]),
  V("comma (,)", kart(T(34, 52, "If …", 21), T(60, 62, ",", 54, SARI), T(88, 52, "we'll", 19), alt="araya virgül"),
    "Virgül. Cümle {{if}} ile başlarsa iki parçanın arasına virgül koyarız.", "Sonuç başta ise virgül konmaz: {{We'll swim if it's hot.}}", "if başta ise virgül",
    "If I've got enough money, I'll go on holiday.", "Yeterince param olursa tatile gideceğim. (WB s. 96)",
    S("Virgül hangi cümlede doğru yerde?", ["If it's hot we'll, swim.", "If it's, hot we'll swim.", "If it's hot, we'll swim."], 2, "Şart parçası nerede bitiyor?", "Virgül iki parçanın arasındadır: {{If it's hot, we'll swim.}} (WB s. 96; cümle bizim)")),
  V("if + present simple", kart("<rect x='14' y='22' width='92' height='32' rx='8' fill='#b8661a'/>", T(60, 44, "if she calls", 15), "<rect x='14' y='62' width='92' height='30' rx='8' fill='#46527e'/>", T(60, 83, "if she will call", 13, "#c9d3f2"), koy(carpi(11), 60, 77), T(60, 110, "will yok", 13, SARI)),
    "Şart tarafında {{present simple}}, yani geniş zaman kullanırız. Bu tarafta {{will}} olmaz.", "{{he}}, {{she}}, {{it}} gelince fiil {{-s}} alır: {{If she calls …}}", "if tarafında will yok",
    "If you leave your computer on all night, it will waste energy.", "Bilgisayarını bütün gece açık bırakırsan enerjiyi boşa harcar. (WB s. 42)",
    S("{{If our team ____ tomorrow, we'll go out for pizza.}} Hangisi gelir?", ["will win", "wins", "won"], 1, "Boşluk şart tarafında mı, sonuç tarafında mı?", "Şart tarafında geniş zaman: {{If our team wins}}. (WB s. 96; cümle bizim)"),
    [F(("If", "kelime", ""), ("she", "ozne", ""), ("calls", "fiil", "geniş zaman"), (",", "diger", ""), ("I'll answer", "sonuc", "sonuç"))]),
  V("will / won't", kart("<rect x='22' y='20' width='76' height='30' rx='8' fill='#2f7a5a'/>", T(60, 41, "will", 19), "<rect x='22' y='58' width='76' height='30' rx='8' fill='#b8434e'/>", T(60, 79, "won't", 19), alt="sonuç tarafı"),
    "Sonuç tarafında {{will}} ve yalın fiil vardır. Bu sonuçtan eminiz.", "Olumsuzu {{won't}}, yani {{will not}}: “-meyecek, -mayacak”.", "sonuç tarafında",
    "If we don't leave now, we won't catch the 8:30 bus.", "Şimdi çıkmazsak 8.30 otobüsüne yetişemeyiz. (WB s. 96)",
    S("{{If you run, you ____ the bus.}} Hangisi gelir?", ["caught", "catching", "will catch"], 2, "Boşluk sonuç tarafında.", "Sonuç tarafında {{will}} + fiil: {{you will catch}}. (WB s. 96; cümle bizim)"),
    [F(("If we don't leave now", "diger", "şart"), (",", "diger", ""), ("we", "ozne", ""), ("won't", "olumsuz", "will not"), ("catch", "fiil", "yalın"))]),
  V("unless", kart("<rect x='16' y='18' width='88' height='32' rx='8' fill='#7a5ce0'/>", T(60, 40, "unless", 20), T(60, 68, "=", 22, SARI), T(60, 92, "if … not", 19)),
    "{{unless}}: “-mezse, -mazsa”. {{if … not}} ile aynı anlama gelir.", "{{unless}} zaten olumsuzdur; yanına bir daha {{don't}} koymayız.", "-mezse, -mazsa",
    "Unless we hurry up, we'll miss the train.", "Acele etmezsek treni kaçıracağız. (WB s. 96)",
    S("{{Unless you study}} ne demek?", ["çalışırsan", "çalışmazsan", "çalıştığın için"], 1, "{{unless}} olumlu mu, olumsuz mu?", "{{Unless you study}} = {{If you don't study}}: çalışmazsan. (WB s. 96; cümle bizim)"),
    [F(("Unless", "olumsuz", "if … not"), ("we hurry up", "fiil", "şart"), (",", "diger", ""), ("we'll miss the train", "sonuc", "sonuç"))]),
  V("may / might / could", kart(T(60, 72, "?", 46, SARI), T(60, 26, "may", 14), T(26, 84, "might", 14), T(95, 84, "could", 14), alt="belki"),
    "Sonuçtan emin değilsek {{will}} yerine {{may}}, {{might}} ya da {{could}} kullanırız.", "Anlamları “belki, -ebilir” demek. Bunlardan sonra da fiil yalın gelir.", "belki",
    "If I have enough money, I might buy a new phone.", "Yeterince param olursa belki yeni bir telefon alırım. (WB s. 97)",
    S("{{If I finish early, I might call you.}} Bu kişi seni arayacak mı?", ["Belki arar.", "Kesin arar.", "Aramayacak."], 0, "{{might}} ne kadar emin olduğumuzu gösterir.", "{{might}}: belki. Arayabilir de, aramayabilir de. (WB s. 96; cümle bizim)"),
    [F(("If I have enough money", "diger", "şart"), (",", "diger", ""), ("I", "ozne", ""), ("might", "yard", "belki"), ("buy", "fiil", "yalın"))])],
 "kelimeler": W(("hurry up", "acele etmek"), ("miss", "kaçırmak"), ("catch", "yakalamak, yetişmek"), ("enough", "yeterince")),
 "cumleler": C(("We'll pass the exam if we work hard.", "Çok çalışırsak sınavı geçeriz. (WB s. 96)"), ("Unless we hurry up, we'll miss the train.", "Acele etmezsek treni kaçıracağız. (WB s. 96)"), ("If I've got enough money, I'll go on holiday.", "Yeterince param olursa tatile gideceğim. (WB s. 96)"),
   ("If I have enough money, I might buy a new phone.", "Yeterince param olursa belki yeni bir telefon alırım. (WB s. 97)"), ("If we don't leave now, we won't catch the 8:30 bus.", "Şimdi çıkmazsak 8.30 otobüsüne yetişemeyiz. (WB s. 96)")),
 "akildaKalsin": ["Şart tarafı: {{if}} + geniş zaman. Bu tarafta {{will}} yok.", "Sonuç tarafı: {{will}} ya da {{won't}} + yalın fiil.", "{{unless}} = {{if … not}}: -mezse, -mazsa.", "Emin değilsek: {{may}}, {{might}}, {{could}}.", "Cümle {{if}} ile başlarsa araya virgül koyarız."],
 "sorular": [
  D("If we're late, we'll take a taxi.", ["If we're late, we won't take a taxi.", "If we're late, we'll take a taxi.", "If we're early, we'll take a taxi."], 1, "{{we'll}} mi, {{we won't}} mı? {{late}} mi, {{early}} mi?", "Geç kalırsak taksiye bineriz.", "will / won't"),
  D("Unless you ask, you won't know.", ["Unless you ask, you won't know.", "If you ask, you'll know.", "Unless you ask, you might know."], 0, "İlk kelimeyi ve ikinci parçadaki yardımcı fiili yakala.", "Sormazsan bilemezsin.", "unless"),
  S("{{If Mert ____ to the party, we'll be very happy.}} Hangisi gelir?", ["will come", "came", "comes"], 2, "Boşluk hangi tarafta? Mert, {{he}} demek.", "Şart tarafında geniş zaman ve {{-s}}: {{If Mert comes}}. (WB s. 96; cümle bizim)", "if + present simple"),
  S("{{If you don't eat, you'll be hungry.}} Aynı anlama gelen cümle hangisi?", ["Unless you don't eat, you'll be hungry.", "Unless you eat, you'll be hungry.", "Unless you eat, you won't be hungry."], 1, "{{unless}} kendi başına olumsuzdur.", "{{If you don't eat}} = {{Unless you eat}}. Sonuç aynı kalır. (WB s. 96; cümle bizim)", "unless"),
  S("Ece sinemaya gidip gitmeyeceğinden emin değil. Hangisini söyler?", ["If I finish my homework, I might go to the cinema.", "If I finish my homework, I'll go to the cinema.", "If I finish my homework, I won't go to the cinema."], 0, "“Belki” anlamını veren kelimeyi ara.", "{{might}}: belki. Emin olsaydı {{will}} ya da {{won't}} derdi. (WB s. 96; cümle bizim)", "may / might / could"),
  S("Hangi cümleye virgül koymalıyız?", ["I'll say hello if I see Ece.", "I'll call you if I'm late.", "If I see Ece I'll say hello."], 2, "Şart parçası başta mı, sonda mı?", "Cümle {{if}} ile başlıyor: {{If I see Ece, I'll say hello.}} (WB s. 96; cümle bizim)", "comma (,)"),
  M("Saturday Plans", ["Tomorrow is Saturday.", "If the weather is good, we'll have a picnic in the park.", "If it rains, we'll go to the museum.", "My cousin might come with us."], [2], "Yağmur, {{rain}} demek. Bu kelimeyi ara.", "Yağmur yağarsa yapılacak şey",
    "Yarın yağmur yağarsa aile nereye gidecek?", ["the park", "the museum", "the cinema"], 1, "İki şart var. Yağmurlu olanın sonucuna bak.", "{{If it rains, we'll go to the museum.}} Yağmur yağarsa müzeye gidecekler.", "if",
    "Yağmur yağarsa ne olacağını istiyor.", "{{rain}}, yağmur.", "Yağmur şartının geçtiği cümleyi bul.", "Her şık için sor: Bu, hangi havanın sonucu?"),
  M("A Message from Ali", ["Hi Mert! Are you ready for the match?", "The bus leaves at three o'clock.", "Unless you come on time, we'll go without you.", "Please bring your water."], [2], "{{unless}} geçen cümleyi ara.", "Mert geç kalırsa olacak şey",
    "Mert zamanında gelmezse ne olacak?", ["Otobüs onu bekleyecek.", "Maç başka güne kalacak.", "Takım onsuz gidecek."], 2, "{{unless}} geçen cümlede virgülden sonrasını oku.", "{{we'll go without you}}: sensiz gideceğiz.", "unless",
    "Mert geç kalınca olacak şeyi istiyor.", "{{on time}}, zamanında.", "Gelmezsen anlamını veren cümleyi bul.", "Her şık için sor: Bunu mesajda okudum mu?")]}

KONU["u5k4"] = {
 "giris": "Doğadaki yerlerin İngilizce adlarını öğreneceğiz: kıyı, mağara, vadi, şelale… Önce kartı dinle, resme bak, sonra soruyu cevapla.",
 "kavramlar": [
  V("coast", kart(deniz(52), "<path d='M8,92 V44 Q36,40 50,60 Q62,78 66,92 Z' fill='#e8cf94'/>", koy(gunes(10), 90, 28), "<path d='M58,64 q10,-6 18,0 M64,76 q10,-6 18,0' stroke='#fff' stroke-width='3' fill='none'/>", alt="kıyı"),
    "Kıyı, sahil. Karanın denizle buluştuğu yer.", "{{on the coast}}: kıyıda. (SB s. 122) {{along the coast}}: kıyı boyunca. (WB s. 46)", "kıyı, sahil",
    "You can find seabirds, seals and crabs on the coast.", "Kıyıda deniz kuşları, foklar ve yengeçler bulabilirsin. (SB s. 122)",
    S("Ayağımız kumda, önümüz deniz. Neredeyiz?", ["in the mountains", "on the coast", "in a forest"], 1, "Karanın denizle buluştuğu yeri ara.", "{{on the coast}}: kıyıda. (SB s. 122; örnek bizim)")),
  V("bay", kart("<rect x='8' y='16' width='104' height='76' fill='#6bab6a'/><path d='M8,92 V72 H26 Q28,34 60,34 Q92,34 94,72 H112 V92 Z' fill='#3f8fd0'/><path d='M26,72 Q28,34 60,34 Q92,34 94,72' stroke='#e8cf94' stroke-width='6' fill='none'/><path d='M52,66 h18 l-4,7 h-10 Z' fill='#fff'/><path d='M60,64 V48 L70,62 Z' fill='#ffd166'/>", alt="koy"),
    "Koy, körfez. Denizin karanın içine girdiği yer.", "Yukarıdan bakınca yarım aya benzer. (kitap dışı tanım)", "koy, körfez",
    "If I had time, I would take a trip to the bay.", "Zamanım olsaydı koya bir gezi yapardım. (WB s. 47)",
    S("Haritada denizin karaya yarım ay gibi girdiği yer hangisi?", ["a bay", "a cliff", "a cave"], 0, "Deniz, karanın içine girmiş.", "{{bay}}: koy, körfez. (SB s. 62; tanım kitap dışı)")),
  V("cliff", kart(deniz(74), "<path d='M8,92 V26 H60 L66,40 L60,56 L68,74 L64,92 Z' fill='#a9825a' stroke='#6b4a2b' stroke-width='1.5'/><path d='M8,20 H62 V28 H8 Z' fill='#5ea35a'/><path d='M74,30 V64' stroke='#ff5c5c' stroke-width='4'/><path d='M74,72 L67,60 H81 Z' fill='#ff5c5c'/>", alt="uçurum"),
    "Uçurum, yar. Dik ve yüksek kaya.", "Çoğu zaman denizin yanındadır. (WB s. 43) Kenarında durmak tehlikelidir. (WB s. 46)", "dik ve yüksek kaya",
    "A cliff is a high area of vertical rock, usually near the sea.", "{{cliff}}, dik ve yüksek bir kayalıktır; genellikle denize yakındır. (WB s. 43)",
    S("Tabelada “Kenara yaklaşma, düşersin!” yazıyor. Neredeyiz?", ["in a stream", "in a valley", "on a cliff"], 2, "Yüksek ve dik olan yeri ara.", "{{on a cliff}}: uçurumun üstünde. (WB s. 43; örnek bizim)")),
  V("cave", kart(koy(magara(.78), 60, 92), koy(gunes(7), 100, 26), alt="mağara"),
    "Mağara. Dağın içindeki ya da yerin altındaki büyük boşluk.", "İçi karanlıktır. {{in a cave}}: mağarada.", "mağara",
    "Bears sometimes live in a cave.", "Ayılar bazen mağarada yaşar. (SB s. 122)",
    S("Dağın içine girdik, güneş görünmüyor. Neredeyiz?", ["on the coast", "in a cave", "on a cliff"], 1, "İçi karanlık olan yeri ara.", "{{in a cave}}: mağarada. (WB s. 43; örnek bizim)")),
  V("valley", kart(tepeler(), "<path d='M0,92 L46,66 H72 L120,92 Z' fill='#8fce7a'/><path d='M60,66 q-8,8 0,14 q8,6 -4,12' stroke='#3f8fd0' stroke-width='6' fill='none'/>", koy(gunes(8), 60, 26), alt="vadi"),
    "Vadi. Dağların ya da tepelerin arasındaki alçak yer.", "Çoğu zaman dibinden bir nehir geçer. (WB s. 43)", "dağların arası",
    "There are butterflies living in the valley near where I live.", "Yaşadığım yerin yakınındaki vadide kelebekler var. (SB s. 122)",
    S("İki tepenin arasındaki alçak yere ne denir?", ["a valley", "a cliff", "a bay"], 0, "Kartın ilk cümlesini hatırla.", "{{valley}}: vadi. (WB s. 43)")),
  V("stream", kart("<rect x='8' y='16' width='104' height='76' fill='#6bab6a'/><path d='M22,16 Q56,34 48,54 Q42,72 86,92' stroke='#3f8fd0' stroke-width='13' fill='none'/><path d='M30,24 Q52,38 48,52' stroke='#bfe3ff' stroke-width='3' fill='none'/><circle cx='64' cy='58' r='6' fill='#c9d3f2'/><circle cx='34' cy='66' r='5' fill='#c9d3f2'/>", koy(yaprakli(.5), 92, 54), alt="dere"),
    "Dere. Küçük akarsu.", "{{river}} nehir demek. {{stream}} ondan daha küçüktür. (WB s. 43)", "dere",
    "You can find fish in a stream.", "Derede balık bulabilirsin. (SB s. 122)",
    S("Nehirden küçük akarsu hangisi?", ["a volcano", "a bay", "a stream"], 2, "Küçük bir nehir arıyoruz.", "{{A stream is a small river.}} Dere, küçük bir nehirdir. (WB s. 43)")),
  V("waterfall", kart("<path d='M8,92 V24 H46 V92 Z M112,92 V24 H78 V92 Z' fill='#8a7a6a'/><path d='M8,18 H46 V27 H8 Z M78,18 H112 V27 H78 Z' fill='#5ea35a'/><rect x='46' y='22' width='32' height='62' fill='#5cb3ef'/><path d='M53,26 V78 M62,24 V74 M71,26 V80' stroke='#e6f5ff' stroke-width='3.5' stroke-linecap='round'/><ellipse cx='62' cy='86' rx='38' ry='8' fill='#bfe3ff'/>", alt="şelale"),
    "Şelale. Suyun yüksekten aşağı döküldüğü yer.", "{{water}} su, {{fall}} düşmek demek.", "şelale",
    "A waterfall is where a river falls from a high point to a lower point.", "Şelale, nehrin yüksek bir yerden daha alçak bir yere döküldüğü yerdir. (WB s. 43)",
    S("“Düşen su” sözünden hangi kelimeyi kurarız?", ["rainforest", "waterfall", "iceberg"], 1, "Su, {{water}} demek.", "{{water}} + {{fall}} = {{waterfall}}: şelale. (WB s. 43)"))],
 "kelimeler": W(("iceberg", "buzdağı", ("You only find icebergs in very cold places like the Arctic.", "Buzdağlarını yalnızca Arktik gibi çok soğuk yerlerde bulursun. (WB s. 43)")), ("rainforest", "yağmur ormanı", ("A rainforest is a hot place with trees and lots of animals.", "Yağmur ormanı, ağaçları ve çok sayıda hayvanı olan sıcak bir yerdir. (WB s. 43)")),
   ("volcano", "yanardağ", ("A volcano is a mountain with a hole at the top.", "Yanardağ, tepesinde delik olan bir dağdır. (WB s. 43)")), ("river", "nehir")),
 "cumleler": C(("Bears sometimes live in a cave.", "Ayılar bazen mağarada yaşar. (SB s. 122)"), ("You can find fish in a stream.", "Derede balık bulabilirsin. (SB s. 122)"), ("A volcano is a mountain with a hole at the top.", "Yanardağ, tepesinde delik olan bir dağdır. (WB s. 43)"),
   ("A rainforest is a hot place with trees and lots of animals.", "Yağmur ormanı, ağaçları ve çok sayıda hayvanı olan sıcak bir yerdir. (WB s. 43)"), ("You can find seabirds, seals and crabs on the coast.", "Kıyıda deniz kuşları, foklar ve yengeçler bulabilirsin. (SB s. 122)")),
 "resimEslestir": True,
 "akildaKalsin": ["{{coast}} kıyı · {{bay}} koy, körfez.", "{{cliff}} uçurum · {{cave}} mağara.", "{{valley}}: dağların arasındaki alçak yer.", "{{stream}} dere · {{waterfall}} şelale.", "{{iceberg}} buzdağı · {{rainforest}} yağmur ormanı.", "{{volcano}}: yanardağ."],
 "sorular": [
  D("valley", ["volcano", "bay", "valley"], 2, "İki kelime aynı harfle başlıyor; sonlarını dinle. Yavaş dinle düğmesini dene.", "vadi", "valley"),
  D("We walked along the coast.", ["We walked along the coast.", "We walked along the stream.", "We walked to the cave."], 0, "Son kelimeye dikkat et.", "Kıyı boyunca yürüdük.", "coast"),
  S("Hep sıcak, çok yağmurlu, hayvanlarla dolu bir orman. Bu hangisi?", ["iceberg", "rainforest", "valley"], 1, "Kelimeyi ikiye böl. İkinci parçası “orman” demek mi?", "{{rain}} yağmur, {{forest}} orman: {{rainforest}}. (WB s. 43)"),
  S("Kaptan soğuk denizde yavaş gidiyor. Suda dev buz parçaları var. Neye çarpmak istemiyor?", ["a waterfall", "a volcano", "an iceberg"], 2, "Hangisi denizde yüzer?", "{{iceberg}}: denizde yüzen büyük buz parçası. (SB s. 132; örnek bizim)"),
  S("{{The ____ is very small. We can jump over it.}} Boşluğa hangisi gelir?", ["stream", "bay", "valley"], 0, "Hangisinin üstünden atlayabilirsin?", "{{stream}}, küçük bir akarsudur; üstünden atlanabilir. (WB s. 43; cümle bizim)", "stream"),
  S("{{There is smoke at the top of the mountain, and it's very hot.}} Bu dağ hangisi?", ["a cliff", "a volcano", "a cave"], 1, "Dağın tepesinden ne çıkıyor?", "{{volcano}}: yanardağ. Tepesinden bazen gaz ve sıcak sıvılar çıkar. (WB s. 43; cümle bizim)"),
  M("Our Holiday", ["We are on holiday in a small village.", "There is a high mountain on the left and another one on the right.", "A river goes through the village.", "We swim there every morning."], [1], "{{mountain}} dağ demek. Bu kelimeyi ara.", "Köyün etrafında olan şey",
    "Bu köy nerede?", ["on an island", "on the coast", "in a valley"], 2, "Köyün sağında ve solunda ne var?", "Köy iki dağın arasında: {{in a valley}}, vadide.", "valley",
    "Köyün bulunduğu yeri istiyor.", "nerede.", "Köyün sağını ve solunu anlatan cümleyi bul.", "Her şık için sor: Orada iki yanda dağ olur mu?"),
  M("Mert and the Rain", ["Mert was on the beach.", "Suddenly, it started to rain.", "He saw a big, dark hole in the rocks and went in.", "After an hour, the rain stopped."], [2], "Mert'in içeri girdiğini söyleyen cümleyi ara.", "Mert'in yağmurda girdiği yer",
    "Yağmur başlayınca Mert nereye sığındı?", ["in a cave", "on the beach", "on a cliff"], 0, "{{hole}} delik, {{rocks}} kayalar demek.", "Kayaların içindeki büyük, karanlık boşluk mağaradır: {{cave}}.", "cave",
    "Mert'in sığındığı yeri istiyor, ilk bulunduğu yeri değil.", "{{went in}}, içeri girdi.", "Yağmur başlayınca nereye girdiğini söyleyen cümleyi bul.", "Her şık için sor: Burası karanlık ve kapalı mı?")]}

KONU["u5k5"] = {
 "giris": "“Kanatlarım olsaydı uçardım.” Böyle hayalleri İngilizcede {{second conditional}} ile anlatırız. Önce animasyonu izle, sonra hayal cümlelerini birlikte çözelim.",
 "kavramlar": [
  V("second conditional", kart(koy(bulut(), 64, 44, 1.05), koy(magara(.36), 62, 56), koy(kisi(0, 0, "#7a5ce0", .8), 24, 94), "<circle cx='34' cy='68' r='4' fill='#fff'/>", T(76, 104, "hayal", 14, SARI)),
    "Hayal cümlesi. Şu an gerçek olmayan bir durumu anlatır.", "Türkçesi “olsaydı, yapardım” gibidir.", "hayal: olsaydı",
    "If we lived in caves, we would reduce the energy we use.", "Mağaralarda yaşasaydık kullandığımız enerjiyi azaltırdık. (SB s. 63)",
    S("{{If I lived by the sea, I'd swim every day.}} Türkçesi hangisi?", ["Deniz kenarında yaşasaydım her gün yüzerdim.", "Deniz kenarında yaşarsam her gün yüzeceğim.", "Deniz kenarında yaşarken her gün yüzdüm."], 0, "{{lived}} ile {{I'd}} birlikte ne anlatır?", "Deniz kenarında yaşamıyor, hayal kuruyor. (WB s. 96; cümle bizim)")),
  V("if + past simple", kart("<rect x='10' y='34' width='42' height='32' rx='8' fill='#46527e'/>", T(31, 56, "have", 15), "<path d='M55,50 H64' stroke='#ffd166' stroke-width='5'/><path d='M74,50 L62,42 V58 Z' fill='#ffd166'/>", "<rect x='76' y='34' width='38' height='32' rx='8' fill='#b8661a'/>", T(95, 56, "had", 16), alt="if tarafı"),
    "Şart tarafında fiil {{past simple}}, yani geçmiş zaman biçimindedir: {{had}}, {{lived}}.", "Ama anlamı geçmiş değildir. Şu an için hayal kurarız.", "biçim geçmiş, anlam şimdi",
    "We wouldn't use so much water if we had shorter showers.", "Daha kısa duş alsaydık bu kadar çok su kullanmazdık. (SB s. 63)",
    S("{{If I ____ a robot, it would clean my room.}} Hangisi gelir?", ["have", "had", "will have"], 1, "Boşluk şart tarafında, cümle ise hayal.", "Hayalde şart tarafı geçmiş biçimdedir: {{If I had}}. (WB s. 96; cümle bizim)"),
    [F(("If", "kelime", ""), ("I", "ozne", ""), ("had", "fiil", "geçmiş biçim"), ("a bike", "diger", ""), (",", "diger", ""), ("I would ride it", "sonuc", "sonuç"))]),
  V("would / wouldn't", kart("<rect x='16' y='20' width='88' height='30' rx='8' fill='#2f7a5a'/>", T(60, 41, "would", 19), "<rect x='16' y='58' width='88' height='30' rx='8' fill='#b8434e'/>", T(60, 79, "wouldn't", 18), alt="sonuç tarafı"),
    "Sonuç tarafında {{would}} ve yalın fiil vardır.", "{{I would}} kısaca {{I'd}} olur. Olumsuzu {{wouldn't}}.", "sonuç: yapardım",
    "If he didn't like you, he wouldn't talk to you.", "Senden hoşlanmasaydı seninle konuşmazdı. (WB s. 96)",
    S("{{If we had a boat, we ____ to that island.}} Hangisi gelir?", ["went", "will go", "would go"], 2, "Hayalin sonuç tarafında hangi yardımcı fiil vardı?", "Sonuç tarafında {{would}} + yalın fiil: {{we would go}}. (WB s. 96; cümle bizim)"),
    [F(("If he didn't like you", "diger", "şart"), (",", "diger", ""), ("he", "ozne", ""), ("wouldn't", "olumsuz", "would not"), ("talk", "fiil", "yalın"))]),
  V("could / might", kart(koy(pizza(.95), 34, 48), koy(gitar(.8), 86, 56), T(34, 96, "could", 15, SARI), T(86, 96, "might", 15, SARI)),
    "{{could}}: “-ebilirdi”. {{might}}: “belki -erdi”.", "İkisi de sonuç tarafında, {{would}} yerine gelir.", "-ebilirdi, belki",
    "If it was Saturday, we could go out for pizza.", "Bugün cumartesi olsaydı pizza yemeye çıkabilirdik. (WB s. 96)",
    S("{{If I had more time, I might learn chess.}} Bu kişi ne diyor?", ["Satranç öğrendim.", "Belki satranç öğrenirdim.", "Satranç öğreneceğim."], 1, "{{might}} “belki” anlamı katar.", "{{I might learn}}: belki öğrenirdim. (WB s. 96; cümle bizim)")),
  V("If I were you", kart(koy(kisi(0, 0, "#4f7cff", 1.3), 32, 88), koy(kisi(0, 0, "#e0565b", 1.3), 88, 88), "<path d='M40,30 Q60,12 78,26' stroke='#ffd166' stroke-width='4.5' fill='none'/><path d='M86,32 L73,31 L81,20 Z' fill='#ffd166'/>", alt="yerinde olsam"),
    "Senin yerinde olsam. Tavsiye verirken söyleriz.", "{{I, he, she, it}} ile {{was}} da {{were}} de olur. {{you, we, they}} ile yalnız {{were}} olur. (WB s. 96)", "senin yerinde olsam",
    "If I were you, I'd find out more information.", "Senin yerinde olsam daha çok bilgi toplardım. (WB s. 44)",
    S("Arkadaşın çok yorgun. Ona hangi tavsiyeyi verirsin?", ["If I were you, I'd go to bed.", "If I were you, I'd run a race.", "If I were you, I'd play all night."], 0, "Yorgun birine ne iyi gelir?", "{{I'd go to bed}}: gidip yatardım. (WB s. 44; cümle bizim)")),
  V("first or second?", kart("<path d='M60,14 V92' stroke='#ffd166' stroke-width='2.5' stroke-dasharray='6 5'/>", koy(yagmurbulut(.55), 32, 44), koy(kisi(0, 0, "#4f7cff", 1) + kanat(), 90, 78, .74), T(31, 104, "olabilir", 13, SARI), T(90, 104, "hayal", 13, SARI)),
    "Olabilecek bir şeyse {{first conditional}}: {{if}} ve {{will}}. Hayalse {{second conditional}}: {{if}} ve {{would}}.", "Kendine sor: Bu gerçekten olabilir mi?", "olabilir mi, hayal mi",
    "If people didn't use so much plastic, there wouldn't be so much waste.", "İnsanlar bu kadar çok plastik kullanmasaydı bu kadar çok atık olmazdı. (WB s. 44)",
    S("Hangi cümle hayal anlatıyor?", ["If I see Ece, I'll say hello.", "If it's sunny, we'll swim.", "If I were a bird, I'd fly home."], 2, "Hangisi gerçekten olamaz?", "İnsan kuş olamaz; bu bir hayal: {{If I were a bird}}. (WB s. 96; cümle bizim)"))],
 "kelimeler": W(("imaginary", "hayalî"), ("spend time", "zaman geçirmek"), ("invisible", "görünmez"), ("spicy", "acı, baharatlı")),
 "cumleler": C(("If it was Saturday, we could go out for pizza.", "Bugün cumartesi olsaydı pizza yemeye çıkabilirdik. (WB s. 96)"), ("If he didn't like you, he wouldn't talk to you.", "Senden hoşlanmasaydı seninle konuşmazdı. (WB s. 96)"), ("If I were you, I'd find out more information.", "Senin yerinde olsam daha çok bilgi toplardım. (WB s. 44)"),
   ("If we lived in caves, we would reduce the energy we use.", "Mağaralarda yaşasaydık kullandığımız enerjiyi azaltırdık. (SB s. 63)"), ("Madison might lend you her laptop if you asked her.", "İstesen Madison sana dizüstü bilgisayarını belki ödünç verirdi. (WB s. 96)")),
 "akildaKalsin": ["{{second conditional}}: şu an gerçek olmayan bir hayal.", "Şart tarafı: {{if}} + geçmiş zaman biçimi.", "Sonuç tarafı: {{would}} ya da {{wouldn't}} + yalın fiil.", "{{could}}: -ebilirdi · {{might}}: belki -erdi.", "{{If I were you}}: senin yerinde olsam."],
 "sorular": [
  D("If I had a dog, I'd be happy.", ["If I have a dog, I'll be happy.", "If I had a dog, I'd be happy.", "If I had a dog, I'd be busy."], 1, "{{have}} mi, {{had}} mi? Son kelime ne?", "Köpeğim olsaydı mutlu olurdum.", "if + past simple"),
  D("If I were you, I wouldn't wait.", ["If I were you, I'd wait.", "If I were late, I wouldn't wait.", "If I were you, I wouldn't wait."], 2, "{{I'd}} mi, {{I wouldn't}} mı?", "Senin yerinde olsam beklemezdim.", "If I were you"),
  S("{{If my cousin ____ near us, we would play every day.}} Hangisi gelir?", ["lived", "lives", "will live"], 0, "Sonuç tarafında {{would}} var. Şart tarafı nasıl olmalı?", "{{would}} varsa bu bir hayaldir; şart tarafı geçmiş biçimdedir: {{lived}}. (WB s. 96; cümle bizim)", "if + past simple"),
  S("{{We ____ more fish if we lived near the sea.}} Hangisi gelir?", ["will eat", "would eat", "ate"], 1, "Boşluk sonuç tarafında. Şart tarafındaki fiile bak.", "{{lived}} hayali gösteriyor; sonuç {{would eat}}. (WB s. 96; cümle bizim)", "would / wouldn't"),
  S("{{If Ece knew the answer, she could help us.}} Bu cümleden ne anlarız?", ["Ece bize yardım etti.", "Ece cevabı biliyor.", "Ece cevabı bilmiyor."], 2, "Cümle gerçeği mi anlatıyor, hayali mi?", "Bilseydi yardım edebilirdi; demek ki şu an bilmiyor. (WB s. 96; cümle bizim)", "could / might"),
  S("Yarın hava soğuk olabilir. Hangi cümle uygun?", ["If it's cold, I'll wear my coat.", "If it was cold, I'd wear my coat.", "If it was cold, I wore my coat."], 0, "Bu hayal mi, olabilecek bir şey mi?", "Olabilecek bir şey için {{first conditional}}: {{If it's cold, I'll …}} (WB s. 96; cümle bizim)", "first or second?"),
  M("My Dream House", ["I live in a small flat in the city.", "If I had a big house, I would have a garden.", "I would grow tomatoes there.", "My dog would love it."], [0], "İçinde {{would}} geçmeyen cümleyi ara.", "Yazanın şu an yaşadığı yer",
    "Yazan kişi şu an nerede yaşıyor?", ["büyük bir evde", "küçük bir dairede", "bahçeli bir köy evinde"], 1, "Hangi cümle gerçeği, hangileri hayali anlatıyor?", "{{I live in a small flat}}: küçük bir dairede yaşıyorum. Büyük ev ve bahçe yalnız hayal.", "second conditional",
    "Şu an yaşadığı yeri istiyor, hayalini değil.", "şu an.", "Gerçeği anlatan cümleyi bul.", "Her şık için sor: Bu gerçek mi, hayal mi?"),
  M("The Lost Book", ["I lost my friend's book yesterday.", "I don't know what to do.", "My brother says, “If I were you, I'd buy a new one.”", "I think he's right."], [2], "Tavsiye kalıbının geçtiği cümleyi ara.", "Kardeşinin tavsiyesi",
    "Erkek kardeşi ne yapmasını öneriyor?", ["yeni bir kitap almasını", "kitabı evde aramasını", "arkadaşından saklamasını"], 0, "{{If I were you}} sözünden sonra ne diyor?", "{{I'd buy a new one}}: yenisini alırdım. Bu bir tavsiye.", "If I were you",
    "Kardeşinin tavsiyesini istiyor.", "{{My brother says}}, kardeşim diyor.", "Kardeşinin sözünü bul.", "Her şık için sor: Kardeşi bunu söyledi mi?")]}

DJ = json.load(open(f"{K}/public/own2/ders.json", encoding="utf-8")); U = next(u for u in DJ["uniteler"] if u["no"] == 5)
for id_, d in KONU.items():
    t = next(k for k in U["konular"] if k["id"] == id_)
    for i, k in enumerate(d["kavramlar"]): k["renk"] = RENK[i]
    p = f"{K}/public/own2/konular/{id_}.json"
    json.dump({"id": id_, "unite": U["ad"], "baslik": t["baslik"], "sayfalar": t["sayfalar"], **d, "isinma": False, "eskiKonu": False}, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print(id_, "kavram", len(d["kavramlar"]), "| test", len(d["sorular"]), "| doğru", [[q["dogru"] for q in L].count(i) for L in ([k["soru"] for k in d["kavramlar"]], d["sorular"]) for i in range(3)])
for a in (["araclar/hizli/uret.py", "own2", "u5k1", "u5k2", "u5k4"], ["araclar/izle/uret.py", "own2", "u5k3", "u5k5"]):
    if os.path.exists(f"{K}/araclar/hizli/own2_u5.py") and os.path.exists(f"{K}/araclar/izle/own2/u5k5.py"): subprocess.run([sys.executable, "-I", *a], cwd=K, check=False)
