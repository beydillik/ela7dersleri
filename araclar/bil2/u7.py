"""Teknoloji ve Tasarım 2. dönem, 7. ünite "Enerjinin Dönüşümü ve Tasarım" (31 Aralık 2026). Yaz: python3 araclar/bil2/u7.py
Kaynak: MEB programı (TT.7.7.1–TT.7.7.5), MEB Öğretmen Kılavuzu 2021 s. 137–154, NASA çocuk sayfaları; ayrıntı kaynaklar/bil2/unite7.md. Kinetik / potansiyel ayrıntısı (kütle, hız, sarkaç) Fen 1. dönem u2k2–u2k4'te; burada tekrar edilmez."""
import os, runpy, sys
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
from _ortak import S, V, yaz
globals().update({k: v for k, v in runpy.run_path(os.path.join(B, "..", "izle", "bil2", "_enerji.py")).items() if not k.startswith("__")})
PR = "MEB öğretim programı (https://tymm.meb.gov.tr/teknoloji-tasarim-dersi/unite/1443)"
KL = "MEB Teknoloji ve Tasarım Öğretmen Kılavuzu (2021)"
NS = "https://science.nasa.gov/kids/earth/what-is-the-greenhouse-effect/"
NG = "https://science.nasa.gov/kids/earth/a-guide-to-climate-change/"
K = kartsvg
agac_ = lambda x, y, k=1: koy(agac(), x, y, k)

KONU = {
"u7k1": {
 "giris": "Koşmak, ısınmak, müzik dinlemek… Hepsi enerji ister. Enerjinin türlerini tanıyalım.",
 "kaynakNotu": f"Enerji tanımı ve türleri: {KL}, s. 137–141 (sadeleştirildi). Konu sırası: {PR}. Örneklerin bir bölümü bizim.",
 "kavramlar": [
  V("Enerji", K(koy(simsek(), 60, 60, 2)), "Enerji, iş yapabilme yeteneğidir.", "Yürümek, ısınmak ve lambayı yakmak enerjiyle olur. Dünya'nın en büyük enerji kaynağı Güneş'tir.", "İş yapabilme yeteneği",
    S("Enerji nedir?", ["Bir ağırlık ölçüsü", "İş yapabilme yeteneği", "Bir makine adı"], 1, "Kartın ilk cümlesini hatırla.", "Enerji, iş yapabilme yeteneğidir.")),
  V("Hareket Enerjisi", K("<path d='M14,52 H34 M8,66 H30 M16,80 H34' stroke='#8fb4ee' stroke-width='4' stroke-linecap='round'/>", koy(kosan(), 72, 104, .95)), "Hareket eden her şeyin enerjisidir. Öbür adı kinetik enerjidir.", "Koşan çocukta, akan suda ve esen rüzgârda vardır.", "Hareket varsa vardır",
    S("Hangisinde hareket enerjisi vardır?", ["Akan suda", "Duran taşta", "Park etmiş arabada"], 0, "Hareket edeni ara.", "Akan su hareket eder. Bu yüzden hareket enerjisi vardır.")),
  V("Potansiyel Enerji", K(f"<path d='M8,108 V52 H54 V108 Z' fill='#7a6a55' stroke='{KOYU}' stroke-width='1.5'/><path d='M54,108 H112' stroke='#3f7a55' stroke-width='6'/><circle cx='40' cy='38' r='14' fill='#9aa4b8' stroke='{KOYU}' stroke-width='1.6'/>", ok(76, 44, 76, 88, SARI, 4)), "Yüksekte duran ya da gerilmiş bir şeyde biriken enerjidir.", "Raftaki kitapta ve gerilmiş yayda vardır. Bırakınca harekete dönüşür.", "Birikmiş, bekleyen enerji",
    S("Hangisinde potansiyel enerji birikir?", ["Yerde duran topta", "Kesilmiş ipte", "Gerilmiş yayda"], 2, "Bırakınca harekete dönüşeni düşün.", "Gerilmiş yayda enerji birikir. Bırakınca harekete dönüşür.")),
  V("Isı ve Işık Enerjisi", K(koy(gunes(19), 60, 40), koy(isicizgi(), 60, 100, 1.1)), "Isı bizi ısıtır, ışık görmemizi sağlar.", "Güneş ikisini birden verir. Isı, sıcak olandan soğuk olana geçer.", "Isıtır, aydınlatır",
    S("Isı nereye geçer?", ["Sıcaktan soğuğa", "Soğuktan sıcağa", "Yalnız yukarı"], 0, "Kartın son cümlesini hatırla.", "Isı, sıcak maddeden soğuk maddeye geçer.")),
  V("Elektrik Enerjisi", K(koy(ampul(), 40, 82, 1.5), koy(simsek(), 88, 60, 1.3)), "Tellerle kolayca taşınan enerjidir.", "Lambada ışığa, fırında ısıya, zilde sese dönüşür. Ses de bir enerjidir.", "Tellerle taşınır",
    S("Elektrik enerjisini eve ne taşır?", ["Borular", "Teller", "Kamyonlar"], 1, "Kartın ilk cümlesini hatırla.", "Elektrik enerjisi tellerle kolayca taşınır.")),
  V("Kimyasal Enerji", K(koy(pil(), 60, 34, 1.2), koy(tabak(), 60, 92, .8)), "Maddelerin içinde saklı duran enerjidir.", "Pilde, besinlerde ve odunda vardır.", "Pilde, besinde, odunda",
    S("Kimyasal enerji nerede saklıdır?", ["Gölgede", "Yankıda", "Pilde"], 2, "Kartın ikinci cümlesini hatırla.", "Pilin içinde kimyasal enerji saklıdır."))],
 "akildaKalsin": ["Enerji, iş yapabilme yeteneğidir.", "Hareket eden her şeyde hareket enerjisi vardır.", "Yüksekte duran ya da gerilmiş şeyde potansiyel enerji birikir.", "Elektrik enerjisi tellerle kolayca taşınır.", "Pilde, besinde ve odunda kimyasal enerji vardır."],
 "sorular": [
  S("Kurmalı oyuncak bir süre yürüdü, sonra durdu. Neden durdu?", ["Enerjisi bittiği için", "Rengi solduğu için", "Adı olmadığı için"], 0, "Yürümek için ne gerekiyordu?", "Yürümek bir iştir. Kurunca verdiğimiz enerji bitince oyuncak durur.", "Enerji"),
  S("Salondaki avize tavanda asılı duruyor. Onda hangi enerji birikmiştir?", ["Ses enerjisi", "Hareket enerjisi", "Potansiyel enerji"], 2, "Avize yüksekte duruyor.", "Yüksekte duran şeyde potansiyel enerji birikir.", "Potansiyel Enerji"),
  S("Bisiklet yolda hızla gidiyor. Bu sırada hangi enerjisi vardır?", ["Kimyasal enerji", "Hareket enerjisi", "Işık enerjisi"], 1, "Bisiklet duruyor mu, gidiyor mu?", "Hareket ettiği için hareket enerjisi vardır.", "Hareket Enerjisi"),
  S("Sıcak çayı tutan elin ısınır. Isı nereden nereye geçti?", ["Bardaktan ele", "Elden bardağa", "Tavandan ele"], 0, "Hangisi daha sıcak?", "Isı, sıcak bardaktan daha soğuk ele geçti.", "Isı ve Işık Enerjisi"),
  S("Kampta odun yakıldı. Odunun içinde önceden hangi enerji saklıydı?", ["Elektrik enerjisi", "Ses enerjisi", "Kimyasal enerji"], 2, "Pil ve besinle aynı türü düşün.", "Odunda kimyasal enerji saklıdır. Yanınca ısı ve ışık çıkar.", "Kimyasal Enerji"),
  S("Santral şehirden çok uzakta. Enerji evlere nasıl bu kadar kolay gelir?", ["Ses olarak yayılarak", "Elektrik olarak tellerle", "Işık olarak borularla"], 1, "En kolay taşınan türü hatırla.", "Elektrik enerjisi tellerle kolayca taşınır.", "Elektrik Enerjisi"),
  S("Hangi eşleştirme doğrudur?", ["Gerilmiş lastik – ışık enerjisi", "Esen rüzgâr – kimyasal enerji", "Mum alevi – ısı ve ışık"], 2, "Her şıkta ne olduğunu gözünde canlandır.", "Mum alevi hem ısıtır hem aydınlatır.", "Isı ve Işık Enerjisi"),
  S("Kedi dolabın üstünde uyuyor, sonra yere atlıyor. Atlarken enerjisi neye dönüşür?", ["Hareket enerjisine", "Kimyasal enerjiye", "Elektrik enerjisine"], 0, "Atlarken kedi ne yapıyor?", "Biriken potansiyel enerji, atlarken hareket enerjisine dönüşür.", "Potansiyel Enerji")],
},
"u7k2": {
 "giris": "Barajdaki su nasıl olur da odandaki lambayı yakar? Enerjinin yolculuğunu izleyelim.",
 "kaynakNotu": f"Baraj, pil, besin, vantilatör örnekleri ve enerjinin korunumu: {KL}, s. 138, 141, 153–154. Konu ve besin örneği: {PR}. Animasyondaki “altı birim” sayma için temsilî bir örnektir, gerçek oran değildir.",
 "kavramlar": [
  V("Enerji Dönüşümü", K(koy(simsek(), 28, 58, 1.1), ok(44, 58, 70, 58, SARI, 5), koy(ampul(), 92, 78, 1.35)), "Enerjinin bir türden başka bir türe geçmesidir.", "Vantilatör, elektriği harekete çevirir.", "Tür değiştirir",
    S("Vantilatör elektriği neye çevirir?", ["Kimyasal enerjiye", "Harekete", "Besine"], 1, "Vantilatörün kanatlarını düşün.", "Vantilatör elektriği hareket enerjisine çevirir.")),
  V("Barajdan Eve", K(f"<path d='M6,40 H44 V104 H6 Z' fill='#3f8fd6'/><path d='M44,30 H54 L64,104 H44 Z' fill='#9aa4b8' stroke='{KOYU}'/>", koy(cark(17, False), 80, 84), koy(simsek(), 98, 38, .95)), "Akan su türbini döndürür, jeneratör elektrik üretir.", "Suyun enerjisi önce harekete, sonra elektriğe dönüşür.", "Su → türbin → elektrik",
    S("Barajda elektriği hangisi üretir?", ["Jeneratör", "Kapak", "Balık"], 0, "Türbinin çalıştırdığı makineyi hatırla.", "Jeneratör, hareketi elektriğe çevirir.")),
  V("Pildeki Enerji", K(koy(pil(), 60, 60, 1.6)), "Pilde kimyasal enerji saklanır.", "Cihazı açınca bu enerji elektriğe dönüşür.", "Kimyasal → elektrik",
    S("Fener yanınca pildeki enerji önce neye dönüşür?", ["Sese", "Rüzgâra", "Elektriğe"], 2, "Ampul neyle çalışır?", "Kimyasal enerji önce elektriğe dönüşür. Sonra ampul ışık verir.")),
  V("Besinden Harekete", K(koy(tabak(), 34, 50, .6), ok(62, 52, 76, 60, SARI, 4), koy(kosan("#2f9e6e"), 90, 108, .62)), "Yediklerimizdeki kimyasal enerji, bizi hareket ettirir.", "Bir bölümü de ısıya dönüşür. Koşunca bu yüzden ısınırız.", "Yemek → hareket ve ısı",
    S("Koşarken neden ısınırız?", ["Güneş hep tepede olduğu için", "Enerjinin bir bölümü ısıya dönüştüğü için", "Ayakkabı giydiğimiz için"], 1, "Kartın ikinci cümlesini hatırla.", "Besinden gelen enerjinin bir bölümü ısıya dönüşür.")),
  V("Enerjinin Korunumu", K(f"<path d='M60,28 V96 M36,100 H84 M24,40 H96' stroke='#c9d3f2' stroke-width='4.5' stroke-linecap='round'/>", *[f"<circle cx='{x}' cy='{y}' r='7' fill='{r}' stroke='{KOYU}'/>" for x, y, r in ((16, 66, "#ffd166"), (32, 66, "#ffd166"), (24, 54, "#ffd166"), (88, 66, "#fff3b0"), (104, 66, "#ff7b54"), (96, 54, "#ff7b54"))], "<path d='M24,40 L8,74 H40 Z M96,40 L80,74 H112 Z' fill='none' stroke='#c9d3f2' stroke-width='2.4'/>"), "Enerji yoktan var olmaz, var olan da yok olmaz.", "Yalnız türü değişir. Toplam miktarı aynı kalır.", "Toplam hep aynı",
    S("Enerji dönüşünce toplam miktarı ne olur?", ["Aynı kalır", "Yarıya iner", "İki katına çıkar"], 0, "Kartın son cümlesini hatırla.", "Tür değişir ama toplam aynı kalır."))],
 "akildaKalsin": ["Enerji bir türden başka türe dönüşebilir.", "Barajda su türbini döndürür, jeneratör elektrik üretir.", "Pildeki kimyasal enerji önce elektriğe dönüşür.", "Besindeki enerji harekete ve ısıya dönüşür.", "Enerji yok olmaz, toplam miktarı aynı kalır."],
 "sorular": [
  S("Kapı ziline basınca elektrik hangi enerjiye dönüşür?", ["Kimyasal enerjiye", "Besin enerjisine", "Ses enerjisine"], 2, "Zil çalınca ne duyarsın?", "Zil, elektriği ses enerjisine çevirir.", "Enerji Dönüşümü"),
  S("Yazın baraj gölünde su çok azaldı. Santralde ne olur?", ["Türbinler az döner, elektrik azalır", "Türbinler hızlanır, elektrik artar", "Hiçbir şey değişmez"], 0, "Türbini ne döndürüyordu?", "Türbini akan su döndürür. Su azsa elektrik de azalır.", "Barajdan Eve"),
  S("Pilli oyuncak araba gidiyor. Enerji hangi sırayla dönüşür?", ["Hareket → ışık → kimyasal", "Kimyasal → elektrik → hareket", "Elektrik → kimyasal → ses"], 1, "Enerji önce nerede saklıydı?", "Pilde kimyasal enerji vardır. Önce elektriğe, sonra harekete dönüşür.", "Pildeki Enerji"),
  S("Yunus sabah hiçbir şey yemedi, maçta çabuk yoruldu. Neden olabilir?", ["Forması yeni olduğu için", "Top hafif olduğu için", "Besinden az enerji aldığı için"], 2, "Kaslar enerjiyi nereden alır?", "Kaslarımız besindeki enerjiyle çalışır.", "Besinden Harekete"),
  S("Televizyon, elektriğin bir bölümünü ışığa ve sese çevirdi. Kalan bölüme ne oldu?", ["Yok oldu", "Isıya dönüştü", "Pile geri döndü"], 1, "Uzun süre açık kalan televizyonun arkası nasıl olur?", "Kalan bölüm ısıya dönüşür. Enerji yok olmaz.", "Enerjinin Korunumu"),
  S("Bisikletin dinamosu tekerlekle dönüyor ve far yanıyor. Dinamo ne yapar?", ["Hareketi elektriğe çevirir", "Isıyı harekete çevirir", "Işığı besine çevirir"], 0, "Barajdaki jeneratöre benzer.", "Dinamo, tekerleğin hareketini elektriğe çevirir.", "Enerji Dönüşümü"),
  S("Biri “Hiç enerji almadan sonsuza kadar çalışan makine yaptım.” diyor. Neden inanmayız?", ["Makineler çok pahalı olduğu için", "Makineler ağır olduğu için", "Enerji yoktan var olmadığı için"], 2, "Enerjinin korunumunu hatırla.", "Enerji yoktan var olmaz. Her makine enerji alır.", "Enerjinin Korunumu"),
  S("Fırın ve buzdolabı aynı prizden çalışır. Bu bize ne gösterir?", ["Elektriğin tek işe yaradığını", "Elektriğin farklı işlerde kullanılabildiğini", "Prizin enerji ürettiğini"], 1, "İkisi de aynı enerjiyi alıyor.", "Elektrik farklı aletlerde farklı işlere dönüşür.", "Enerji Dönüşümü")],
},
"u7k3": {
 "giris": "Güneş her gün doğar, rüzgâr yeniden eser. Bitmeyen enerji kaynaklarını izleyelim.",
 "kaynakNotu": f"Kaynakların tanımları ve özellikleri: {KL}, s. 142–150. Sınıflandırma: {PR}. Kılavuzdaki 2017 sayıları eskidiği için alınmadı.",
 "kavramlar": [
  V("Yenilenebilir Kaynak", K(koy(gunes(14), 34, 36, .85), koy(koy(direk(70), 0, 0) + kanatlar(26, False), 84, 40, .85), koy(yaprakl(), 34, 88, .6)), "Kullandıkça doğada yeniden oluşan, bitmeyen kaynaktır.", "Güneş, rüzgâr, su, yer altındaki ısı ve canlı atıkları böyledir.", "Kullanınca bitmez",
    S("Yenilenebilir kaynak nasıldır?", ["Doğada yeniden oluşur", "Bir kez kullanılır, biter", "Yalnız fabrikada yapılır"], 0, "Kartın ilk cümlesini hatırla.", "Yenilenebilir kaynak doğada yeniden oluşur, bitmez.")),
  V("Güneş Enerjisi", K(koy(gunes(15), 84, 32, .9), koy(panel(), 54, 98, 1.35)), "Güneş paneli, ışığı doğrudan elektriğe çevirir.", "Güneş kolektörü ise suyu ısıtır.", "Panel elektrik, kolektör sıcak su",
    S("Güneş paneli ne üretir?", ["Rüzgâr", "Kömür", "Elektrik"], 2, "Kartın ilk cümlesini hatırla.", "Güneş paneli ışığı elektriğe çevirir.")),
  V("Rüzgâr Enerjisi", K("<path d='M6,36 h22 q8,0 6,-8 M8,54 h16 M6,72 h24' stroke='#9fd8ff' stroke-width='4' fill='none' stroke-linecap='round'/>", koy(direk(62) + kanatlar(36, False), 74, 48)), "Rüzgâr türbinin kanatlarını döndürür, elektrik üretilir.", "Çevre dostudur. Rüzgâr durunca üretim de durur.", "Rüzgâr → türbin",
    S("Rüzgâr türbininde rüzgâr neyi döndürür?", ["Güneşi", "Kanatları", "Suyu"], 1, "Türbinin en üstünü düşün.", "Rüzgâr, türbinin kanatlarını döndürür.")),
  V("Suyun Enerjisi", K(f"<path d='M10,24 H50 V48 Q72,50 74,72' stroke='#3f8fd6' stroke-width='13' fill='none'/>", koy(cark(22, False), 74, 82)), "Yüksekten düşen su türbini döndürür. Buna hidroelektrik denir.", "Denizdeki dalgalar da türbin döndürebilir.", "Düşen su → elektrik",
    S("Hidroelektrikte türbini ne döndürür?", ["Yüksekten düşen su", "Yanan kömür", "Esen rüzgâr"], 0, "Kartın ilk cümlesini hatırla.", "Yüksekten düşen su türbini döndürür.")),
  V("Jeotermal Enerji", K("<rect y='58' x='4' width='112' height='50' fill='#8a5a3c'/><ellipse cx='60' cy='94' rx='40' ry='11' fill='#e0565b'/><path d='M60,92 V46' stroke='#c9d3f2' stroke-width='9'/><path d='M60,92 V46' stroke='#ff7b54' stroke-width='4'/>", koy(isicizgi("#fff"), 60, 34, .9)), "Yerin derinlerindeki ısıdan elde edilir.", "Sıcak su ve buhar yukarı çıkar. Evleri ısıtır, elektrik üretir.", "Yerin altındaki ısı",
    S("Jeotermal enerji nereden gelir?", ["Bulutlardan", "Denizin dalgasından", "Yerin derinlerinden"], 2, "Kartın ilk cümlesini hatırla.", "Jeotermal enerji, yerin derinlerindeki ısıdır.")),
  V("Biyokütle Enerjisi", K(koy(musir(), 34, 92, .95), ok(58, 60, 74, 60, SARI, 4), koy(alev(), 94, 66, 1.05)), "Bitki ve hayvan atıklarından elde edilir.", "Mısır sapından, gübreden ve yemek atığından yakıt yapılabilir.", "Atıktan yakıt",
    S("Hangisi biyokütledir?", ["Demir çivi", "Hayvan gübresi", "Cam bardak"], 1, "Canlılardan geleni ara.", "Gübre canlılardan gelir. Ondan yakıt yapılabilir."))],
 "akildaKalsin": ["Yenilenebilir kaynak doğada yeniden oluşur.", "Güneş paneli ışığı elektriğe çevirir.", "Rüzgâr ve düşen su türbini döndürür.", "Jeotermal enerji yerin altından gelir.", "Biyokütle: bitki ve hayvan atıklarından enerji."],
 "sorular": [
  S("Hangi köy yenilenebilir kaynak kullanıyor?", ["Kömür sobasıyla ısınan köy", "Mazotla su çeken köy", "Lambalarını rüzgârla yakan köy"], 2, "Bitmeyen kaynağı ara.", "Rüzgâr doğada yeniden oluşur.", "Yenilenebilir Kaynak"),
  S("Issız bir yaylada tek bir lamba yakılacak. Hava hep açık, rüzgâr yok. Hangisi seçilmeli?", ["Güneş paneli", "Rüzgâr türbini", "Baraj"], 0, "Yaylada en çok ne var?", "Hava açık olduğu için güneş paneli çalışır.", "Güneş Enerjisi"),
  S("Güneş paneli ile güneş kolektörünün farkı nedir?", ["Panel gece, kolektör gündüz çalışır", "Panel elektrik üretir, kolektör su ısıtır", "Panel suda, kolektör havada durur"], 1, "Her birinin ne işe yaradığını düşün.", "Panel ışığı elektriğe çevirir. Kolektör suyu ısıtır.", "Güneş Enerjisi"),
  S("Rüzgâr türbini kurmak için en uygun yer neresidir?", ["Sık ormanın içi", "Kapalı bir otopark", "Sürekli esen bir tepe"], 2, "Kanatlar neye ihtiyaç duyar?", "Kanatların dönmesi için sürekli rüzgâr gerekir.", "Rüzgâr Enerjisi"),
  S("Hangisi gece, rüzgârsız havada da kesilmeden çalışır?", ["Güneş santrali", "Jeotermal santral", "Rüzgâr santrali"], 1, "Güneşe ve rüzgâra bağlı olmayanı ara.", "Yer altındaki ısı gece de oradadır. Santral durmadan çalışır.", "Jeotermal Enerji"),
  S("Tarladan kalan mısır sapları yakıta dönüştürülüyor, okul bu yakıtla ısınıyor. Hangi enerji kullanılıyor?", ["Biyokütle", "Jeotermal", "Hidroelektrik"], 0, "Yakıt neyden yapılıyor?", "Mısır sapı biyokütledir. Ondan yakıt elde edilir.", "Biyokütle Enerjisi"),
  S("Hidroelektrik santral neden yüksekte su biriktirir?", ["Su daha soğuk olsun diye", "Su düşerken türbini döndürsün diye", "Balıklar rahat yüzsün diye"], 1, "Yüksekteki suda ne birikir?", "Yüksekten düşen suyun enerjisi türbini döndürür.", "Suyun Enerjisi"),
  S("Rüzgâr türbini ile barajın ortak yanı nedir?", ["İkisi de su ister", "İkisi de yalnız gündüz çalışır", "İkisinde de bir türbin döner"], 2, "Rüzgâr ve su aynı işi yapar.", "Birinde rüzgâr, öbüründe su türbini döndürür.", "Rüzgâr Enerjisi")],
},
"u7k4": {
 "giris": "Bazı enerji kaynakları bitiyor ve Dünya'yı ısıtıyor. Bunun nasıl olduğunu izleyelim.",
 "kaynakNotu": f"Yenilenemez kaynaklar, fosil yakıtlar, nükleer enerji ve küresel ısınma: {KL}, s. 137, 142, 151–153. Sera etkisi: NASA, {NS} · Isınmanın sonuçları: NASA, {NG} · Konu: {PR}. “Battaniye” benzetmesi bizimdir (NASA sera camına benzetir). Tasarruf örnekleri bizim.",
 "kavramlar": [
  V("Yenilenemez Kaynak", K(f"<path d='M38,18 H82 M38,102 H82' stroke='#c98f4a' stroke-width='7' stroke-linecap='round'/><path d='M42,22 H78 Q78,48 62,60 Q78,72 78,98 H42 Q42,72 58,60 Q42,48 42,22 Z' fill='#e8f3ff' fill-opacity='.8' stroke='{KOYU}' stroke-width='1.6'/><path d='M52,42 H68 L60,56 Z M46,96 Q48,80 60,78 Q72,80 74,96 Z' fill='#2d2d3a'/><path d='M60,56 V80' stroke='#2d2d3a' stroke-width='2.4'/>"), "Miktarı sınırlı olan, kullandıkça azalan kaynaktır.", "Yerine yenisi çok uzun sürede oluşur. Bu yüzden bir gün bitebilir.", "Kullanınca azalır",
    S("Yenilenemez kaynağı kullanınca ne olur?", ["Çoğalır", "Azalır", "Hiç değişmez"], 1, "Kartın ilk cümlesini hatırla.", "Yenilenemez kaynak kullandıkça azalır.")),
  V("Fosil Yakıtlar", K(koy(komur(), 34, 46, 1.05), koy(varil(), 88, 66, 1.05), koy(alev(), 48, 96, .85)), "Kömür, petrol ve doğal gazdır.", "Yerin altında milyonlarca yılda oluşur. Yanınca havaya karbondioksit verir.", "Kömür, petrol, doğal gaz",
    S("Hangisi fosil yakıttır?", ["Rüzgâr", "Güneş", "Kömür"], 2, "Yerin altından çıkarılanı ara.", "Kömür, petrol ve doğal gaz fosil yakıttır.")),
  V("Nükleer Enerji", K("<g fill='none' stroke='#8fb4ee' stroke-width='3.4'><ellipse cx='60' cy='60' rx='42' ry='16'/><ellipse cx='60' cy='60' rx='42' ry='16' transform='rotate(60 60 60)'/><ellipse cx='60' cy='60' rx='42' ry='16' transform='rotate(120 60 60)'/></g>", f"<circle cx='60' cy='60' r='9' fill='#ff9f43' stroke='{KOYU}'/>"), "Atomun çekirdeği bölünürken çıkan enerjidir. Yakıtı yenilenemez.", "Santral, elektrik üretirken duman çıkarmaz. Ama tehlikeli atığı özenle saklanmalıdır.", "Atomun çekirdeğinden",
    S("Nükleer enerji nereden elde edilir?", ["Atomun çekirdeğinden", "Denizin dalgasından", "Odunun külünden"], 0, "Kartın ilk cümlesini hatırla.", "Atomun çekirdeği bölününce enerji çıkar.")),
  V("Sera Etkisi", K("<circle cx='60' cy='66' r='44' fill='none' stroke='#ffb27a' stroke-width='9' stroke-opacity='.75'/>", koy(dunya(30), 60, 66), koy(gunes(9), 22, 22, .8)), "Havadaki bazı gazların, Dünya'nın ısısını tutmasıdır.", "Bu etki olmasa Dünya çok soğuk olurdu. Gazlar artınca ısı da fazla tutulur.", "Isıyı tutan gazlar",
    S("Sera etkisinde ısıyı ne tutar?", ["Havadaki bazı gazlar", "Denizdeki balıklar", "Yerdeki taşlar"], 0, "Kartın ilk cümlesini hatırla.", "Havadaki sera gazları ısıyı tutar.")),
  V("Küresel Isınma", K(koy(dunya(30), 48, 64), f"<rect x='88' y='22' width='15' height='62' rx='7.5' fill='#fff' stroke='{KOYU}' stroke-width='1.6'/><circle cx='95.5' cy='90' r='12' fill='#e0565b' stroke='{KOYU}' stroke-width='1.6'/><path d='M95.5,88 V38' stroke='#e0565b' stroke-width='7' stroke-linecap='round'/>"), "Dünya'nın ortalama sıcaklığının artmasıdır.", "Buzullar erir, deniz yükselir, sıcak hava dalgaları artar.", "Dünya ısınıyor",
    S("Küresel ısınmada buzullara ne olur?", ["Büyür", "Erir", "Renk değiştirir"], 1, "Buz ısınınca ne olur?", "Dünya ısınınca buzullar erir.")),
  V("Enerji Tasarrufu", K(koy(ampul(), 44, 82, 1.55), "<path d='M22,34 L66,84' stroke='#e0565b' stroke-width='6' stroke-linecap='round'/>", koy(tikli(0, 0, 14), 90, 60)), "Enerjiyi boşa harcamamaktır.", "Boş odanın ışığını kapatmak buna örnektir. Az enerji, az yakıt demektir.", "Boşa harcama",
    S("Hangisi enerji tasarrufudur?", ["Televizyonu açık bırakmak", "Pencere açıkken ısıtıcı yakmak", "Boş odanın ışığını kapatmak"], 2, "Boşa harcamayanı ara.", "Boş odada ışık gerekmez. Kapatınca enerji boşa gitmez."))],
 "akildaKalsin": ["Yenilenemez kaynak kullandıkça azalır.", "Fosil yakıtlar: kömür, petrol, doğal gaz.", "Sera gazları Dünya'nın ısısını tutar.", "Fosil yakıt yanınca sera gazları artar, Dünya ısınır.", "Tasarruf ve temiz enerji Dünya'yı korur."],
 "sorular": [
  S("Bir ülke bütün elektriğini tek bir petrol yatağından üretiyor. Hangi sorunla karşılaşabilir?", ["Petrolün bir gün bitmesi", "Petrolün çok ışık vermesi", "Petrolün her gün yenilenmesi"], 0, "Petrol hangi tür kaynaktır?", "Petrol yenilenemez. Kullandıkça azalır.", "Yenilenemez Kaynak"),
  S("Benzin petrolden yapılır. Benzinli araba çalışınca havaya ne karışır?", ["Yalnız temiz su", "Buz", "Karbondioksit"], 2, "Fosil yakıt yanınca ne çıkıyordu?", "Fosil yakıt yanınca havaya karbondioksit karışır.", "Fosil Yakıtlar"),
  S("Nükleer santralin zor yanı hangisidir?", ["Yalnız rüzgârda çalışması", "Atığının özenle saklanması", "Çok duman çıkarması"], 1, "Kartın son cümlesini düşün.", "Nükleer atık tehlikelidir, özenle saklanmalıdır.", "Nükleer Enerji"),
  S("Cam kaplı balkon güneşte ısınır, cam ısıyı içeride tutar. Dünya'da camın işini ne yapar?", ["Sera gazları", "Okyanuslar", "Dağlar"], 0, "Isıyı tutan şeyi hatırla.", "Havadaki sera gazları, cam gibi ısıyı tutar.", "Sera Etkisi"),
  S("Sera gazları gereğinden çok artarsa ne olur?", ["Dünya soğur", "Hiçbir şey değişmez", "Dünya fazla ısınır"], 2, "Isı daha çok mu tutulur, daha az mı?", "Daha çok ısı tutulur ve Dünya fazla ısınır.", "Küresel Isınma"),
  S("Hangisi küresel ısınmanın bir sonucudur?", ["Gecelerin uzaması", "Sıcak hava dalgalarının artması", "Ay'ın küçülmesi"], 1, "Dünya'nın ortalama sıcaklığı artınca ne olur?", "Dünya ısındıkça sıcak hava dalgaları daha sık görülür.", "Küresel Isınma"),
  S("Aynı işi yapan iki buzdolabından biri daha az elektrik harcıyor. Onu seçmek neye yarar?", ["Yemeği tatlandırmaya", "Enerji tasarrufuna", "Fosil yakıtı artırmaya"], 1, "Aynı iş, daha az elektrik.", "Aynı işi az enerjiyle yapmak tasarruftur.", "Enerji Tasarrufu"),
  S("Hangi ikili fosil yakıtları azaltmaya yardım eder?", ["Kömür sobası ve benzinli araba", "Açık ışıklar ve uzun duş", "Güneş paneli ve bisiklet"], 2, "Yakıt yakmayanları ara.", "Güneş paneli ve bisiklet, fosil yakıt yakmaz.", "Fosil Yakıtlar")],
},
"u7k5": {
 "giris": "Artık kaynakları tanıyorsun. Şimdi sıra, bitmeyen enerjiyle çalışan bir ürün tasarlamakta.",
 "kaynakNotu": f"Basamaklar (kaynak seçme, var olan ürünleri inceleme, fikir, eskiz, çevre etkisi, arkadaş önerisi) ve güneş enerjili şarj cihazı, yelkenli, yel değirmeni örnekleri: {PR}. Kaynakların özellikleri: {KL}, s. 142–148. Öteki örnekler bizim.",
 "kavramlar": [
  V("Kaynağı Seçmek", K(koy(gunes(12), 28, 36, .85), koy(direk(44) + kanatlar(22, False), 62, 48, .9), koy(damla_("#5aa9ff"), 96, 42, 1.05), koy(soru(SARI, 30), 96, 92)), "Ürün nerede kullanılacak, orada hangi kaynak bol?", "Güneşli bahçede güneş, esen tepede rüzgâr uygundur.", "Orada ne bolsa",
    S("Kaynak seçerken önce neye bakılır?", ["Ürünün rengine", "Kullanılacağı yere", "Kaynağın adına"], 1, "Kartın ilk cümlesini hatırla.", "Ürünün kullanılacağı yerde hangi kaynak bolsa o uygundur.")),
  V("Var Olan Ürünleri İncelemek", K(koy(yelkenli(), 36, 58, .8), koy(degirmen(), 86, 72, .95), koy(buyutec(), 60, 92, .8)), "Aynı kaynağı kullanan ürünlere bakılır.", "Yelkenli, yel değirmeni ve rüzgâr türbini rüzgârı kullanır. Neyi iyi yaptıkları not edilir.", "Önce var olana bak",
    S("Var olan ürünler neden incelenir?", ["Aynısını kopyalamak için", "Yarışma kazanmak için", "İyi yanlarını öğrenmek için"], 2, "Kartın son cümlesini hatırla.", "İyi yanları öğrenilir, yeni fikre yardım eder.")),
  V("Fikir ve Eskiz", K(f"<rect x='22' y='18' width='64' height='82' rx='4' fill='#fff' stroke='{KOYU}' stroke-width='1.6'/><path d='M36,80 H72 M42,80 V52 H66 V80 M36,52 L54,34 L72,52' fill='none' stroke='#1d6fa3' stroke-width='3' stroke-linejoin='round'/>", f"<g transform='rotate(38 92 62)'><rect x='87' y='30' width='11' height='46' fill='{SARI}' stroke='{KOYU}'/><path d='M87,76 L92.5,90 L98,76 Z' fill='#f1d6ae' stroke='{KOYU}'/></g>"), "Eskiz, fikrin hızlı ve kaba çizimidir.", "Parçaların adı oklarla yazılır. Beğenmezsen kolayca değiştirirsin.", "Hızlı, kaba çizim",
    S("Eskiz nedir?", ["Fikrin hızlı çizimi", "Bitmiş ürün", "Ürünün fiyat listesi"], 0, "Kartın ilk cümlesini hatırla.", "Eskiz, fikrin hızlı ve kaba çizimidir.")),
  V("Güneşle Şarj", K(koy(gunes(11), 24, 28, .85), koy(panel(), 42, 82, .95), ok(66, 70, 80, 70, SARI, 4), koy(telefon(), 98, 92, .95)), "Güneş paneli elektrik üretir, batarya bunu saklar.", "Böylece telefon, prizden uzakta da şarj olur.", "Panel + batarya",
    S("Güneşli şarj cihazında batarya ne yapar?", ["Güneşi büyütür", "Elektriği saklar", "Telefonu temizler"], 1, "Güneş batınca ne gerekir?", "Batarya elektriği saklar. Güneş batınca da kullanılır.")),
  V("Çevreye Etkisini Düşünmek", K(koy(dunya(26), 42, 58), koy(yaprakl("#8fe0b0"), 90, 58, .95)), "Ürün yapılırken, kullanılırken ve atılırken doğaya zarar vermemeli.", "Uzun ömürlü ve geri dönüştürülebilen malzeme seçilir.", "Başından sonuna doğa dostu",
    S("Doğa dostu ürün hangi malzemeden yapılır?", ["Bir kez kullanılıp atılandan", "En ağır olandan", "Geri dönüştürülebilenden"], 2, "Kartın ikinci cümlesini hatırla.", "Geri dönüştürülebilen malzeme çöpü azaltır.")),
  V("Öneri Almak", K(koy(kisi(0, 0, "#4f7cff"), 34, 106, 1.25), koy(kadin("#2f9e6e"), 86, 106, 1.25), koy(balon(SARI, T(0, -14, "+", 22, KOYU)), 60, 56, 1.05)), "Tasarım arkadaşlara anlatılır, önerileri dinlenir.", "Sonra “Yeniden yapsam neyi değiştirirdim?” diye düşünülür.", "Anlat, dinle, geliştir",
    S("Öneri alan tasarımcı sonra ne yapar?", ["Tasarımını geliştirir", "Tasarımını çöpe atar", "Arkadaşına küser"], 0, "Kartın son cümlesini hatırla.", "Öneriler tasarımı geliştirmeye yarar."))],
 "akildaKalsin": ["Önce ürünün kullanılacağı yerdeki kaynağa bakılır.", "Var olan ürünler incelenir, iyi yanları öğrenilir.", "Eskiz, fikrin hızlı ve kaba çizimidir.", "Güneş paneli üretir, batarya saklar.", "Öneri almak tasarımı geliştirir."],
 "sorular": [
  S("Ormanın içinde, gölgeli ve rüzgârsız bir kulübe var. Yanından hızlı bir dere akıyor. Hangi kaynak seçilmeli?", ["Güneş", "Rüzgâr", "Akan su"], 2, "Kulübenin yanında bol olan ne?", "Dere hızlı akıyor. Akan su türbin döndürebilir.", "Kaynağı Seçmek"),
  S("Bahçe lambası gece yanacak ama güneşle çalışacak. Tasarımda mutlaka ne olmalı?", ["Batarya", "Yelken", "Soba"], 0, "Gece güneş yok. Elektrik nereden gelecek?", "Batarya gündüz üretilen elektriği geceye saklar.", "Güneşle Şarj"),
  S("Arya rüzgârla çalışan bir oyuncak tasarlayacak. Önce neyi incelemesi işine yarar?", ["Kömür sobasını", "Fırıldağı", "Masa lambasını"], 1, "Rüzgârla döneni ara.", "Fırıldak da rüzgârla döner. İyi yanları fikir verir.", "Var Olan Ürünleri İncelemek"),
  S("Eskizde okla “Güneş ışığı buradan girer” yazıyor. Bu not ne anlatır?", ["Ürünün fiyatını", "Tasarımcının adını", "Enerjinin geldiği yeri"], 2, "Ok neyi gösteriyor?", "Not, enerjinin ürüne nereden girdiğini anlatır.", "Fikir ve Eskiz"),
  S("Güneşli el feneri üç ay sonra bozulup çöpe gidiyor. Hangi yanı düzeltilmeli?", ["Dayanıklılığı", "Güneşle çalışması", "Işık vermesi"], 0, "Çöpü azaltmak için ne değişmeli?", "Uzun ömürlü ürün daha az çöp çıkarır.", "Çevreye Etkisini Düşünmek"),
  S("Arkadaşı “Panelin yönü değişse daha çok güneş alır.” dedi. Tasarımcı ne yapmalı?", ["Duymamış gibi yapmalı", "Öneriyi denemeli", "Paneli sökmeli"], 1, "Öneri tasarımı iyileştirir mi?", "Öneriyi denemek tasarımı geliştirebilir.", "Öneri Almak"),
  S("Hangi ürün yenilenebilir enerjiyle çalışır?", ["Mazotlu su pompası", "Kömürlü ütü", "Güneşli hesap makinesi"], 2, "Kaynağı bitmeyeni ara.", "Güneş yenilenebilir bir kaynaktır.", "Kaynağı Seçmek"),
  S("Tasarımcı ürünü yapmadan önce eskiz çizdi. Bunun yararı nedir?", ["Ürünü hemen satmak", "Fikri görüp kolayca değiştirmek", "Hiç malzeme kullanmamak"], 1, "Çizimde bir yanlış görsen ne yaparsın?", "Eskizde fikir görünür ve kolayca değişir.", "Fikir ve Eskiz")],
},
}
if __name__ == "__main__": yaz(7, KONU)
