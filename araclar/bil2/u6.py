"""Teknoloji ve Tasarım 2. dönem, 6. ünite "Doğadan Tasarıma" (31 Aralık 2026). Yaz: python3 araclar/bil2/u6.py
Kaynak: MEB programı (TT.7.6.1–TT.7.6.3) ve MEB Öğretmen Kılavuzu 2021, s. 282–293; ayrıntı kaynaklar/bil2/unite6.md. Ders kitabı elimizde değil: sayfa atfı Ela'ya gösterilmez, kaynak her konunun kaynakNotu alanında."""
import os, runpy, sys
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
from _ortak import S, V, yaz
globals().update({k: v for k, v in runpy.run_path(os.path.join(B, "..", "izle", "bil2", "_doga.py")).items() if not k.startswith("__")})
PR = "MEB öğretim programı (https://tymm.meb.gov.tr/teknoloji-tasarim-dersi/unite/1442)"
KL = "MEB Teknoloji ve Tasarım Öğretmen Kılavuzu (2021)"
K = kartsvg
cerceve = lambda x, y, w, h: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='6' fill='none' stroke='{SARI}' stroke-width='2.4' stroke-dasharray='5 4'/>"

KONU = {
"u6k1": {
 "giris": "Doğa çok iyi bir tasarımcıdır. Bu konuda doğaya tasarımcı gözüyle bakmayı öğreneceğiz.",
 "kaynakNotu": f"Yapısal, biçimsel ve görsel özellik ayrımı: {PR}. Program bu üç terimi tanımlamıyor; kartlardaki açıklamalar terimlerin sadeleştirilmiş anlatımıdır, örnekler bizim. Leonardo da Vinci ve doğadaki tasarımların özellikleri: {KL}, s. 282–283.",
 "kavramlar": [
  V("Doğadan Esinlenme", K(koy(kus(), 46, 46, .8), ok(60, 60, 66, 74, SARI, 4), koy(ucanmakine(), 68, 92, .85)), "Tasarımcı, doğada gördüklerinden yeni fikirler üretir.", "Leonardo da Vinci kuşların uçuşunu inceledi. Sonra uçan makine çizimleri yaptı.", "Doğadan fikir almak",
    S("Leonardo da Vinci uçan makine çizerken neyi inceledi?", ["Balıkları", "Kuşları", "Ağaçları"], 1, "Kartın ikinci cümlesini hatırla.", "Kuşların uçuşunu inceledi, sonra uçan makine çizimleri yaptı.")),
  V("Tasarımcı Gözüyle Gözlem", K(koy(yaprakl(), 54, 58, 1.25), koy(buyutec(), 70, 62, 1.25)), "Bir canlıya dikkatle bakmak ve fark ettiklerini not etmektir.", "Tasarımcı yalnız bakıp geçmez. “Bu neden böyle?” diye sorar.", "Dikkatle bak, not et",
    S("Tasarımcı gözlem yaparken hangi soruyu sorar?", ["“Bu neden böyle?”", "“Bu kaç para?”", "“Bu kimin?”"], 0, "Kartın son cümlesini hatırla.", "Tasarımcı nedenini merak eder: “Bu neden böyle?”")),
  V("Yapısal Özellik", K(koy(petek(17), 60, 60)), "Bir canlının ya da nesnenin nasıl kurulduğunu anlatır.", "Hangi parçalardan oluşur, parçalar nasıl birleşir? Petekte gözler yan yana birleşir.", "Nasıl kurulmuş?",
    S("Yapısal özellik neyi anlatır?", ["Neye benzediğini", "Hangi renkte olduğunu", "Nasıl kurulduğunu"], 2, "Parçaların birleşmesini düşün.", "Yapısal özellik, parçaların nasıl bir araya geldiğini anlatır.")),
  V("Biçimsel Özellik", K(koy(kabuk(), 60, 62, 1.35)), "Dış biçimini anlatır: yuvarlak, uzun, sivri, kıvrımlı gibi.", "Salyangozun kabuğu sarmaldır.", "Biçimi nasıl?",
    S("Salyangoz kabuğunun sarmal olması nasıl bir özelliktir?", ["Biçimsel", "Yapısal", "Görsel"], 0, "Dış biçimini mi, rengini mi anlatıyor?", "Sarmal bir biçimdir. Bu yüzden biçimsel özelliktir.")),
  V("Görsel Özellik", K(koy(kelebek(), 60, 60, 1.35)), "Gözle fark edilen renk, desen ve dokudur.", "Kelebeğin kanadındaki benekler buna örnektir.", "Renk, desen, doku",
    S("Hangisi görsel özelliktir?", ["Kelebeğin uçması", "Kelebeğin kanadındaki benekler", "Kelebeğin bacak sayısı"], 1, "Renk ve deseni düşün.", "Benek bir desendir. Desen, görsel özelliktir.")),
  V("Doğanın Tutumluluğu", K(koy(yaprakl("#8fe0b0"), 40, 52, .95), koy(ampul(), 84, 74, 1.1), ok(24, 96, 96, 96, SARI, 4)), "Doğadaki tasarımlar az malzeme ve az enerjiyle çok iş yapar.", "Doğada atık da işe yarar: Dökülen yaprak toprağa karışır.", "Az malzeme, çok iş",
    S("Doğadaki tasarımlar neyi az kullanır?", ["Rengi ve deseni", "Biçimi ve sesi", "Malzemeyi ve enerjiyi"], 2, "Kartın ilk cümlesini hatırla.", "Doğa az malzeme ve az enerjiyle çok iş yapar."))],
 "akildaKalsin": ["Doğa, tasarımcıya yeni fikirler verir.", "Gözlem: dikkatle bakmak ve not etmek.", "Yapısal özellik nasıl kurulduğunu, biçimsel özellik dış biçimini anlatır.", "Görsel özellik: renk, desen ve doku.", "Doğa, az malzemeyle çok iş yapar."],
 "sorular": [
  S("Ada, yusufçuğun kanadını izleyip yeni bir pervane çizdi. Ada ne yaptı?", ["Hazır bir ürünü kopyaladı", "Doğadan esinlendi", "Eski bir pervaneyi onardı"], 1, "Fikri nereden aldığını bul.", "Ada, fikrini bir canlıdan aldı. Yani doğadan esinlendi.", "Doğadan Esinlenme"),
  S("Hangisi tasarımcı gözüyle gözlemdir?", ["Parkta koşup top oynamak", "Ağaca bakmadan yanından geçmek", "Çam kozalağını inceleyip çizmek"], 2, "Dikkatle bakıp not alanı ara.", "Kozalağı inceleyip çizmek, fark ettiklerini kaydetmektir.", "Tasarımcı Gözüyle Gözlem"),
  S("Mert defterine “Yuva, birbirine geçmiş ince dallardan oluşuyor.” yazdı. Hangi özelliği anlattı?", ["Yapısal", "Görsel", "Biçimsel"], 0, "Parçaları mı, rengi mi, biçimi mi anlatıyor?", "Dalların birbirine geçmesi, yuvanın nasıl kurulduğunu anlatır.", "Yapısal Özellik"),
  S("Hangi not biçimsel özelliktir?", ["“Tüyleri yeşil ve parlak.”", "“Gagası uzun ve sivri.”", "“Üç parçadan oluşuyor.”"], 1, "Dış biçimi anlatan notu ara.", "Uzun ve sivri sözleri gaganın biçimini anlatır.", "Biçimsel Özellik"),
  S("Defne, zebradaki siyah beyaz çizgileri not etti. Bu hangi özelliktir?", ["Yapısal", "Biçimsel", "Görsel"], 2, "Çizgiler bir desendir.", "Desen gözle fark edilir. Bu, görsel özelliktir.", "Görsel Özellik"),
  S("Hangi masa doğanın tutumluluğuna daha uygundur?", ["Az tahtayla yapılan sağlam masa", "Çok tahtayla yapılan ağır masa", "Bir kez kullanılıp atılan masa"], 0, "Az malzemeyle çok iş yapanı ara.", "Doğa gibi: az malzeme, çok iş.", "Doğanın Tutumluluğu"),
  S("Aynı çiçek için üç not yazıldı. Hangisi görsel özelliği anlatır?", ["Yaprakları sapa dizilmiş", "Taç yaprakları huni biçiminde", "Yaprağında mor lekeler var"], 2, "Renk, desen ya da dokuyu ara.", "Mor leke hem renktir hem desendir.", "Görsel Özellik"),
  S("İyi bir gözlemden sonra tasarımcının elinde ne olur?", ["Bitmiş bir ürün", "Notlar ve çizimler", "Yalnız bir tahmin"], 1, "Gözlemde fark edilenler ne yapılır?", "Tasarımcı fark ettiklerini yazar ve çizer.", "Tasarımcı Gözüyle Gözlem")],
},
"u6k2": {
 "giris": "Doğa ile tasarım arasındaki bağı anlatan kelimeler var. Biraz uzunlar ama anlamları kolay.",
 "kaynakNotu": f"Kavramlar programda geçer: {PR}. Biyotaklit: {KL}, s. 282, 287–288. Biyofili tanımı: Sarıca, idil dergisi 111, 2023 (https://idildergisi.com/makale/pdf/1697023565.pdf). Biyomimikrinin kopyalamak olmadığı ve biyomorfik tasarım: Öner ve Satıcı, 2024 (https://dergipark.org.tr/en/download/article-file/3869154). Tanımlar sadeleştirildi. “Bio, biyo: yaşam” kökü kılavuzdaki Latince bios (hayat) açıklamasındandır. Disiplinler arası yaklaşım ve özgünlük: sadeleştirilmiş genel anlatım.",
 "kavramlar": [
  V("Biyofili", K(koy(kalp(), 60, 38, 1.15), koy(yaprakl(), 60, 82, .85)), "İnsanın doğaya ve canlılara duyduğu sevgi ve yakınlıktır.", "Ormanda yürüyünce mutlu olmak gibi. “Biyo” yaşam demektir.", "Doğa sevgisi",
    S("Biyofili hangisidir?", ["Doğadan korkmak", "Doğaya sevgi duymak", "Doğayı ölçmek"], 1, "Kartın ilk cümlesini hatırla.", "Biyofili, doğaya ve canlılara duyulan sevgi ve yakınlıktır.")),
  V("Biyotaklit", K(koy(yaprakl(), 32, 60, .85), ok(50, 60, 70, 60, SARI, 4), koy(disli(18, "#9fb4d8"), 92, 60)), "Doğadaki canlıları inceleyip onların çözümünü taklit etmektir.", "Amaç, insanların işine yarayan araç ve malzeme geliştirmektir.", "Doğanın çözümünü taklit et",
    S("Biyotaklitte ne taklit edilir?", ["Doğanın çözümü", "Başka bir ürün", "Ünlü bir ressam"], 0, "Kartın ilk cümlesini hatırla.", "Biyotaklit, doğanın bulduğu çözümü taklit eder.")),
  V("Biyomimikri", K(koy(buyutec(), 40, 44, 1.2), koy(yaprakl("#8fe0b0"), 38, 44, .4), koy(ampul(), 84, 88, 1.3)), "Biyotaklitin öbür adıdır.", "Görünüşü kopyalamak yetmez. Canlının işini nasıl yaptığı öğrenilir, sonra bir probleme çözüm bulunur.", "Nasıl çalıştığını öğren",
    S("Biyomimikride asıl öğrenilen nedir?", ["Canlının adı", "Canlının rengi", "Canlının işini nasıl yaptığı"], 2, "Görünüş yeter mi?", "Biyomimikri, canlının işini nasıl yaptığını öğrenip çözüme dönüştürür.")),
  V("Biyomorfizm", K(f"<path d='M56,96 V70' stroke='#8a5a2e' stroke-width='8'/><path d='M34,102 H78' stroke='#8a5a2e' stroke-width='7' stroke-linecap='round'/>", koy(f"<path d='M0,30 Q-46,8 -30,-14 Q-18,-24 -14,-10 Q-12,-38 0,-40 Q12,-38 14,-10 Q18,-24 30,-14 Q46,8 0,30 Z' fill='#ff9fb2' stroke='{KOYU}' stroke-width='1.6'/><path d='M0,28 V-16 M-4,26 L-18,-4 M4,26 L18,-4' stroke='#c2487f' stroke-width='2'/>", 56, 50, 1.1)), "Tasarımın görünüşünü doğaya benzetmektir.", "Çiçek biçimli koltuk gibi. Burada bir problem çözmek şart değildir.", "Görünüşü doğaya benzer",
    S("Biyomorfizmde doğaya benzeyen nedir?", ["Tasarımın görünüşü", "Tasarımın fiyatı", "Tasarımın sesi"], 0, "Çiçek biçimli koltuğu düşün.", "Biyomorfizmde tasarımın görünüşü doğaya benzer.")),
  V("Disiplinler Arası Yaklaşım", K("<circle cx='46' cy='48' r='27' fill='#57c07a' fill-opacity='.85'/><circle cx='76' cy='48' r='27' fill='#5aa9ff' fill-opacity='.8'/><circle cx='61' cy='76' r='27' fill='#ff9f43' fill-opacity='.8'/>", koy(ampul(), 61, 70, .9)), "Farklı alanların bilgisini bir işte birleştirmektir.", "Biyolog canlıyı anlatır, mühendis aracı kurar, tasarımcı biçim verir.", "Alanlar el ele",
    S("Disiplinler arası çalışmada kimler buluşur?", ["Aynı yaştaki kişiler", "Aynı sokakta oturanlar", "Farklı alanlardan kişiler"], 2, "Biyolog, mühendis ve tasarımcıyı düşün.", "Farklı alanların bilgisi bir işte birleşir.")),
  V("Özgünlük", K("".join(f"<rect x='{x}' y='{y}' width='24' height='24' rx='5' fill='#8d99b8' stroke='{KOYU}'/>" for x, y in ((18, 30), (48, 30), (78, 30), (18, 66), (78, 66))), koy(f"<path d='M0,-20 L6,-7 L20,-6 L9,4 L13,18 L0,10 L-13,18 L-9,4 L-20,-6 L-6,-7 Z' fill='{SARI}' stroke='{KOYU}' stroke-width='1.4'/>", 60, 78)), "Başkasının aynısı olmayan, kendine ait bir fikir ortaya koymaktır.", "Doğadan esinlenen tasarımcı, kendi yorumunu da katar.", "Kendi fikrin",
    S("Özgün tasarım nasıldır?", ["Başkasının aynısıdır", "Kendine ait bir fikir taşır", "Her zaman pahalıdır"], 1, "Kartın ilk cümlesini hatırla.", "Özgün tasarım, başkasının aynısı değildir."))],
 "akildaKalsin": ["Biyofili: doğaya duyulan sevgi.", "Biyotaklit ve biyomimikri: doğanın çözümünü taklit etmek.", "Biyomorfizm: tasarımın görünüşünü doğaya benzetmek.", "Disiplinler arası çalışmada farklı alanlar birleşir.", "Özgün tasarım, başkasının aynısı değildir."],
 "sorular": [
  S("Kuzey, her sabah kuş sesi dinleyince huzur buluyor. Bu duygu hangisine örnektir?", ["Biyofili", "Biyomorfizm", "Biyotaklit"], 0, "Bir duygu mu, bir tasarım mı anlatılıyor?", "Canlılara duyulan yakınlık biyofilidir.", "Biyofili"),
  S("Bir ekip, su geçirmeyen tüyleri inceleyip yağmurda ıslanmayan bir çanta geliştirdi. Bu hangisidir?", ["Biyofili", "Biyomorfizm", "Biyotaklit"], 2, "Doğanın çözümü mü, görünüşü mü alındı?", "Tüyün çözümü taklit edildi. Bu biyotaklittir.", "Biyotaklit"),
  S("Yaprak biçimli bir ayna yapıldı. Yaprağın çalışması incelenmedi. Bu hangisidir?", ["Biyomimikri", "Biyomorfizm", "Biyofili"], 1, "Yalnız görünüş mü alınmış?", "Yalnız görünüşü yaprağa benziyor. Bu biyomorfizmdir.", "Biyomorfizm"),
  S("Biyomimikri ile biyomorfizmin farkı nedir?", ["Biyomimikri hayvanlara, biyomorfizm bitkilere bakar", "Biyomimikri eskidir, biyomorfizm yenidir", "Biyomimikri çözümü, biyomorfizm görünüşü alır"], 2, "Koltuk örneği ile problem çözmeyi karşılaştır.", "Biyomimikri problemi çözer. Biyomorfizm görünüşü benzetir.", "Biyomimikri"),
  S("Bir robot balık yapılacak. Hangi ekip disiplinler arasıdır?", ["Veteriner, yazılımcı, ressam", "Üç yazılımcı", "Üç veteriner"], 0, "Farklı alanları ara.", "Üç ayrı alan bir arada çalışıyor.", "Disiplinler Arası Yaklaşım"),
  S("Üç öğrenci kaplumbağayla ilgili bir ödev yaptı. Hangisinin çizimi özgündür?", ["İnternetteki çantanın aynısını çizen", "Kabuktan esinlenip yeni bir kask çizen", "Arkadaşının çizimini kopyalayan"], 1, "Kendi fikrini katanı bul.", "Yeni bir kask fikri, başkasının aynısı değildir.", "Özgünlük"),
  S("Hangi cümle doğrudur?", ["Biyotaklit, canlıları evde beslemektir.", "Biyotaklit, doğa resmi çizmektir.", "Biyotaklit, doğadan çözüm öğrenmektir."], 2, "Biyotaklitin amacı neydi?", "Biyotaklit, doğanın çözümünü öğrenip kullanmaktır.", "Biyotaklit"),
  S("“Biyofili” ve “biyotaklit” kelimelerinin ortak parçası ne anlatır?", ["Yaşamı", "Rengi", "Makineyi"], 0, "Biyo ne demekti?", "“Biyo” yaşam demektir.", "Biyofili")],
},
"u6k3": {
 "giris": "Bir tohum, bir kertenkele, bir balık ve bir kuş… Hepsi birer tasarıma fikir verdi. Hikâyelerini izleyelim.",
 "kaynakNotu": f"Dört hikâye ve nilüfer yaprağı: {KL}, s. 287–293. Cırt cırt, geko ve hızlı tren ayrıca Sarıca, idil dergisi 111, 2023 ile karşılaştırıldı (https://idildergisi.com/makale/pdf/1697023565.pdf). Kılavuzdaki köpek balığı mayoları (2008'den sonra yasaklandı) ve sayısal başarımlar konuya alınmadı. Büyütülmüş çizimler temsilîdir.",
 "kavramlar": [
  V("Pıtrak ve Cırt Cırt", K(koy(pitrak(15, 12), 38, 60), ok(62, 60, 74, 60, SARI, 4), koy(ayakkabi(), 92, 74, .55)), "Pıtrak tohumunun minik çengelleri, cırt cırt bandına fikir verdi.", "Bandın bir yüzünde kancalar, öbür yüzünde halkalar vardır.", "Çengel → kanca",
    S("Pıtrak tohumu tüylere neyle tutunur?", ["Yapışkan suyla", "Minik çengellerle", "Uzun iplerle"], 1, "Mikroskopta görüneni hatırla.", "Pıtrak tohumu minik çengelleriyle tutunur.")),
  V("Geko ve Güçlü Bant", K(koy(geko(), 60, 58, .85)), "Geko, ayaklarının altındaki küçücük kıllarla duvara tutunur.", "Bu kıllar, güçlü bir yapıştırıcı banda fikir verdi.", "Küçücük kıllar",
    S("Geko hangi tasarıma fikir verdi?", ["Hızlı trene", "Su geçirmez giysiye", "Güçlü yapıştırıcı banda"], 2, "Duvara tutunmayı düşün.", "Gekonun ayağındaki kıllar yapıştırıcı banda fikir verdi.")),
  V("Köpek Balığı ve Temiz Yüzey", K(koy(kbalik(), 58, 38, .46), koy(deri(3, 2), 62, 84, .9)), "Köpek balığının derisi, diş gibi minik çıkıntılarla kaplıdır.", "Bu deride bakteri kolay barınamaz. Hastanelerdeki temiz yüzey kaplamasına örnek oldu.", "Çıkıntılı deri",
    S("Köpek balığının derisinde ne vardır?", ["Minik çıkıntılar", "Uzun kıllar", "Kancalar ve halkalar"], 0, "Derinin yakından görünüşünü hatırla.", "Deri, diş gibi minik çıkıntılarla kaplıdır.")),
  V("Yalıçapkını ve Hızlı Tren", K(koy(yalicapkini(), 56, 42, .72), koy(burunsivri(), 48, 100, .82)), "Yalıçapkını suya dalarken neredeyse hiç su sıçratmaz.", "Tünelde gürültü çıkaran trenin burnu, bu kuşun gagasına benzetildi. Tren daha sessiz oldu, daha az elektrik harcadı.", "Gaga → trenin burnu",
    S("Trenin burnu neye benzetildi?", ["Kuşun kanadına", "Kuşun gagasına", "Balığın kuyruğuna"], 1, "Suya önce kuşun neresi girer?", "Trenin burnu, yalıçapkınının gagasına benzetildi.")),
  V("Nilüfer ve Kendini Temizleyen Yüzey", K(koy(nilufer(), 60, 72, 1.05), koy(damla(11), 46, 54), koy(damla(7), 76, 62), koy(damla(5), 92, 44)), "Nilüfer yaprağında su damlası yuvarlanır ve kiri götürür.", "Yaprağın yüzeyi minik tümseklerle kaplıdır. Kendini temiz tutan yüzeyler buradan esinlendi.", "Yuvarlanan damla temizler",
    S("Nilüfer yaprağında kiri ne götürür?", ["Yuvarlanan su damlası", "Esen rüzgâr", "Küçük böcekler"], 0, "Kartın ilk cümlesini hatırla.", "Damla yuvarlanırken kiri de götürür."))],
 "akildaKalsin": ["Pıtrağın çengeli, cırt cırtın kancasına fikir verdi.", "Geko, ayağındaki küçücük kıllarla tutunur.", "Köpek balığının derisi temiz yüzey kaplamasına örnek oldu.", "Hızlı trenin burnu yalıçapkınının gagasına benzer.", "Nilüfer yaprağında damla kiri götürür."],
 "sorular": [
  S("Mont cebi, küçük kancalar halkalara takılınca kapanıyor. Bu fikir hangi bitkiden geldi?", ["Nilüfer", "Çam", "Pıtrak"], 2, "Çengeli olan bitkiyi hatırla.", "Kanca ve halka fikri, pıtrağın çengellerinden geldi.", "Pıtrak ve Cırt Cırt"),
  S("Bir robot düz cama tırmanacak. Tasarımcı en çok hangi canlıyı incelemeli?", ["Geko", "Yalıçapkını", "Köpek balığı"], 0, "Duvarda yürüyebileni ara.", "Geko düz yüzeylere tutunur ve tırmanır.", "Geko ve Güçlü Bant"),
  S("Hastane kapılarına bakterinin zor tutunduğu bir kaplama yapılacak. Hangi canlının derisi örnek olabilir?", ["Kurbağa", "Köpek balığı", "Geko"], 1, "Çıkıntılı deriyi hatırla.", "Köpek balığının derisinde bakteri kolay barınamaz.", "Köpek Balığı ve Temiz Yüzey"),
  S("Hızlı tren neden yeniden tasarlandı?", ["Tünelde çok gürültü çıkardığı için", "İçinde az koltuk olduğu için", "Rengi beğenilmediği için"], 0, "Tünelden geçerken ne oluyordu?", "Eski tren tünelden geçerken büyük gürültü çıkarıyordu.", "Yalıçapkını ve Hızlı Tren"),
  S("Yağmur yağınca tozu akıp giden bir dış cephe yapıldı. Hangi fikir kullanıldı?", ["Geko ayağı", "Yalıçapkını gagası", "Nilüfer yaprağı"], 2, "Damlanın kiri götürdüğü örneği ara.", "Nilüfer yaprağında da damla kiri götürür.", "Nilüfer ve Kendini Temizleyen Yüzey"),
  S("Pıtrak ile gekonun ortak yanı nedir?", ["Suda yüzmeleri", "Bir yere tutunmaları", "Gece parlamaları"], 1, "Çengeller ve kıllar ne işe yarar?", "Pıtrak çengelleriyle, geko kıllarıyla tutunur.", "Geko ve Güçlü Bant"),
  S("Mucit, köpeğinin tüyündeki tohumu atmadı, inceledi. Bu davranışı neden önemliydi?", ["Köpeği daha hızlı koştuğu için", "Tohumdan bitki yetiştirdiği için", "Tutunmanın sırrını gördüğü için"], 2, "Mikroskopta ne gördü?", "İnceleyince çengelleri gördü ve cırt cırtı tasarladı.", "Pıtrak ve Cırt Cırt"),
  S("Yeni tren burnu iki iyi sonuç verdi. Biri daha az gürültü. Öbürü hangisi?", ["Daha az elektrik harcaması", "Daha çok yolcu alması", "Daha uzun olması"], 0, "Enerjiyle ilgili sonucu ara.", "Tren daha az elektrik harcadı.", "Yalıçapkını ve Hızlı Tren")],
},
"u6k4": {
 "giris": "Sıra sende! Günlük bir sorunu, doğaya sorarak çözmeyi öğreneceğiz.",
 "kaynakNotu": f"İki yol, işlev sorusu, soyutlama ve değerlendirme: {KL}, s. 287–289 (basamaklar sadeleştirildi). Gözlem, analiz, fikir, taslak ve çizim/maket sırası: {PR}. Çanta, şemsiye, kirpi gibi örnekler bizim.",
 "kavramlar": [
  V("Biyolojiden Tasarıma", K(koy(yaprakl(), 30, 58, .8), ok(48, 58, 72, 58, SARI, 5), koy(ampul(), 94, 80, 1.35), T(30, 104, "1", 17, SARI), T(94, 104, "2", 17, SARI)), "Önce doğada ilginç bir özellik bulunur, sonra ürüne dönüştürülür.", "Cırt cırt böyle doğdu: Önce pıtrak görüldü.", "Önce doğa, sonra ürün",
    S("Biyolojiden tasarıma giderken ilk ne olur?", ["Doğada bir özellik fark edilir", "Ürün mağazaya konur", "Maket yapılır"], 0, "Pıtrak örneğinde önce ne oldu?", "Önce doğada ilginç bir özellik fark edilir.")),
  V("Tasarımdan Biyolojiye", K(T(30, 74, "?", 44, SARI), ok(48, 58, 72, 58, SARI, 5), koy(yaprakl(), 92, 58, .8), T(30, 104, "1", 17, SARI), T(92, 104, "2", 17, SARI)), "Önce bir problem vardır, sonra çözümü doğada aranır.", "Hızlı tren böyle değişti: Önce gürültü sorunu vardı.", "Önce sorun, sonra doğa",
    S("Tasarımdan biyolojiye giderken başlangıç nedir?", ["Bir canlı", "Bir problem", "Bir maket"], 1, "Tren örneğinde önce ne vardı?", "Bu yolda önce bir problem vardır.")),
  V("Doğa Bunu Nasıl Yapar?", K(koy(balon("#fff", ""), 60, 88, 1.75), koy(yaprakl(), 46, 52, .55), T(76, 64, "?", 36, "#1d6fa3")), "Problemi doğaya sorulan bir soruya çevirmektir.", "“Klima yapalım” yerine “Canlılar nasıl serinler?” diye sorarız.", "Doğaya soru sor",
    S("Hangisi doğaya sorulan bir sorudur?", ["Klima kaç lira?", "Klimayı kim taşır?", "Canlılar nasıl serinler?"], 2, "Canlılardan söz eden soruyu ara.", "Bu soru, çözümü canlılarda aramamızı sağlar.")),
  V("Gözlem ve Analiz", K(koy(nilufer(), 48, 46, .7), koy(buyutec(), 62, 44, 1), koy(sayfa(-22, -16, 44, 32), 74, 92), satir(60, 88, (84, 92, 100))), "Canlı incelenir, işini nasıl yaptığı bulunur.", "Sonra işe yarayan yanı kısa ve sade bir cümleyle yazılır.", "İncele, sade yaz",
    S("Analizden sonra ne yazılır?", ["Uzun bir hikâye", "Kısa ve sade bir cümle", "Canlının boyu ve yaşı"], 1, "Kartın son cümlesini hatırla.", "İşe yarayan yan, kısa ve sade bir cümleyle yazılır.")),
  V("Fikirden Ürüne", K(koy(ampul(), 24, 66, .95), ok(36, 58, 46, 58, SARI, 3.5), f"<rect x='48' y='42' width='26' height='32' rx='3' fill='#fff' stroke='{KOYU}'/><path d='M53,66 L61,50 L69,66 Z' fill='none' stroke='#1d6fa3' stroke-width='2' stroke-dasharray='3 2'/>", ok(76, 58, 86, 58, SARI, 3.5), f"<path d='M88,72 L101,44 L114,72 Z' fill='#ff9f43' stroke='{KOYU}' stroke-width='1.4'/><path d='M101,44 L107,72' stroke='{KOYU}'/>"), "Fikir önce taslak olarak çizilir, sonra çizimle ya da maketle gösterilir.", "Taslakta bir hata görürsen kolayca değiştirirsin.", "Fikir → taslak → maket",
    S("Fikri ilk olarak nasıl gösteririz?", ["Taslak çizerek", "Ürünü satarak", "Maketi boyayarak"], 0, "Sıranın başını hatırla.", "Önce taslak çizilir, sonra çizim ya da maket yapılır.")),
  V("Çözümü Değerlendirme", K(koy(yaprakl("#8fe0b0"), 38, 56, .95), *[f"<rect x='66' y='{y}' width='13' height='13' rx='3' fill='#fff'/>" + tikli(73, y + 6, 7) + f"<path d='M86,{y + 7} H104' stroke='#c9d3f2' stroke-width='4' stroke-linecap='round'/>" for y in (32, 54, 76)]), "Çözüm işe yarıyor mu, çevreye uygun mu diye bakılır.", "Az malzeme ve az enerji kullanması, geri dönüştürülebilmesi iyidir.", "İşe yarar mı, çevreci mi?",
    S("Çözümü değerlendirirken neye bakılır?", ["Arkadaşımın en sevdiği renge", "İsminin uzunluğuna", "Çevreye uygun olup olmadığına"], 2, "Doğa dostu olmayı düşün.", "Çözümün işe yaradığına ve çevreye uygun olduğuna bakılır."))],
 "akildaKalsin": ["Biyolojiden tasarıma: önce doğa, sonra ürün.", "Tasarımdan biyolojiye: önce problem, sonra doğa.", "Sihirli soru: Doğa bunu nasıl yapar?", "Önce taslak çizilir, sonra maket yapılır.", "İyi çözüm hem işe yarar hem çevreyi korur."],
 "sorular": [
  S("Elif, kirpinin dikenlerini gördü. Sonra aklına düşünce kırılmayan bir kutu geldi. Hangi yolu izledi?", ["Tasarımdan biyolojiye", "Biyolojiden tasarıma", "Taslaktan makete"], 1, "Önce canlı mı vardı, sorun mu?", "Önce canlıyı gördü, sonra ürünü düşündü.", "Biyolojiden Tasarıma"),
  S("Çantası yağmurda ıslanan Can, “Hangi canlı ıslanmaz?” diye araştırdı. Hangi yolu izledi?", ["Tasarımdan biyolojiye", "Biyolojiden tasarıma", "Maketten taslağa"], 0, "Önce canlı mı vardı, sorun mu?", "Önce ıslanma sorunu vardı. Sonra çözümü doğada aradı.", "Tasarımdan Biyolojiye"),
  S("Sorunumuz: Şemsiye rüzgârda ters dönüyor. Doğaya hangi soruyu sorarız?", ["En ucuz şemsiye hangisi?", "Şemsiyeyi kim buldu?", "Bitkiler rüzgâra nasıl dayanır?"], 2, "Canlılardan söz eden soruyu ara.", "Bu soru, çözümü doğada aramamızı sağlar.", "Doğa Bunu Nasıl Yapar?"),
  S("Tasarımcı deveyi inceledi. Hangi not tasarımda en çok işe yarar?", ["Geniş ayak kuma batmaz.", "Devenin adı Sarı.", "Deve öğlen uyudu."], 0, "Bir işin nasıl yapıldığını anlatan notu ara.", "Bu not, işe yarayan yanı sade bir cümleyle anlatır.", "Gözlem ve Analiz"),
  S("Selin önce maketi yaptı, sonra taslağı çizdi. Neyi yanlış yaptı?", ["Maket yapmamalıydı", "Taslak çizmemeliydi", "Sırayı karıştırdı"], 2, "Hangisi önce gelir?", "Önce taslak çizilir, sonra maket yapılır.", "Fikirden Ürüne"),
  S("İki kutu da işe yarıyor. Doğaya daha uygun olan hangisi?", ["Üç kat plastikle kaplanan", "Az kartonla yapılan", "Bir kez kullanılıp atılan"], 1, "Hangisi daha az çöp çıkarır?", "Az malzeme kullanmak çevreyi korur.", "Çözümü Değerlendirme"),
  S("Hatayı düzeltmek en kolay ne zamandır?", ["Ürün satılınca", "Maket bitince", "Taslak çizerken"], 2, "Hangisi yalnız kâğıt üzerindedir?", "Taslak kâğıttadır, kolayca değişir.", "Fikirden Ürüne"),
  S("Problem: Sırt çantası omuz acıtıyor. İlk adım hangisidir?", ["Yük taşıyan canlıları araştırmak", "Hemen maketi yapıştırmak", "Çantaya süs takmak"], 0, "Sorun belli. Çözümü nerede arayacağız?", "Problem belli olunca, çözüm doğada aranır.", "Tasarımdan Biyolojiye")],
},
}
if __name__ == "__main__": yaz(6, KONU)
