"""⚡ Hızlı, animasyonsuz konu verisi: Teknoloji ve Tasarım 2.–5. ünite (25 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py bil1
Biçim tr1.py ile aynı; ek alanlar: "yeni" {kavram: Hızlı'daki ek}, NOT_SIL / NOT_YASAK (kaynak notları). Cümleler kitaptan değil, bizim yazdığımız gündelik örneklerdir."""
NOT_SIL = [
 (r"Kitap dışı \(MEB programı\)(?:; tanım [^.]*)?[.:]\s*", ""), (r"\s*\([^()]*kitap dışı[^()]*\)", ""),
 (r"\s*\((?:s\. \d[^()]*|program|Çiftçi ve Arpacıoğlu, 2021)\)", ""),
 (r"(?:Programda geçen [^.;]*|Tanım(?:lar)? (?:Görsel|kitap|TDK)[^.]*)\.\s*", ""),
 (r"Kitaba göre i", "İ"), (r"Kitaba göre (\w)", lambda m: m[1].upper()),
]
NOT_YASAK = r"[Kk]itap(?!lar|lık|çı)|Kitab|MEB|TDK|Görsel Sanatlar|Program(?:a|da)\b|\(s\.|Küre Ans"
KONU = {
 "u2k1": {
  "ara": {
   "Nokta": ("a", "Nokta görevi yapan hangisi?", "Haritada {+evimizin üstünde minik kırmızı bir işaret}, {uzun bir yol} ve {geniş bir göl} vardı."),
   "Şekil": ("a", "Geometrik olan hangisi?", "Ece deftere {bir çakıl taşı}, {+bir altıgen} ve {bir su damlası} çizdi."),
   "Aralık": ("a", "Aralığı hangi cümle anlatıyor?", "{Ağaçlar çok uzundu.} {Salıncak kırmızıydı.} {+İki ağacın ortasına bir hamak sığdı.}"),
  },
  "yeni": {"Şekil": "", "Biçim-Form": "", "Mekân": ""},
  "hap": [(2, "Şekil {iki|üç} boyutludur: geometrik ya da organik."), (5, "Mekân: dolu (pozitif) ve boş ({negatif|organik}) alanlar.")],
 },
 "u2k2": {
  "ara": {
   "Renk": ("e", "Rengi dinlendiren yer hangisi?", "{Mutfak ateş rengine}, {koridor portakal rengine}, {+yatak odası ise deniz rengine} boyandı."),
   "Işık-Gölge": ("a", "Hangi iş gölgenin yönünü değiştirir?", "{Vazoyu boyadık.} {+Feneri pencereden kapıya taşıdık.} {Vazoya su koyduk.}"),
   "Oran": ("a", "Oranı yanlış çizilen hangisi?", "Resimde {dağ evden büyük}, {çiçek ağaçtan küçük}, {+kedi otobüsten büyük} çizilmiş."),
  },
  "yeni": {"Renk": "Sıcak renkler (kırmızı, turuncu) uyarır; soğuk renkler (mavi, yeşil) gevşetir ve dinlendirir.", "Valör (Değer)": "Açıktan koyuya sıralanan renk tonlarıyla gölgelendirme yapılır."},
  "hap": [(1, "Sıcak renk uyarır, soğuk renk {dinlendirir|kızdırır}."), (2, "Valör: bir rengin {açıklık-koyuluk|sıcaklık-soğukluk} derecesi.")],
 },
 "u2k3": {
  "ara": {
   "Denge": ("a", "Dengeli görünen raf hangisi?", "{Birinci rafta bütün kitaplar solda.} {+İkinci rafta solda üç, sağda üç kitap var.} {Üçüncü rafta tek kitap var, o da sağda.}"),
   "Hareket": ("a", "Resimde hareket hissini hangisi veriyor?", "Resimde {+saçları geriye uçan bir koşucu}, {gri bir duvar} ve {kapalı bir kapı} var."),
   "Zıtlık": ("a", "Zıtlık hangi cümlede var?", "{Mavi duvara mavi tablo astık.} {Yan yana iki küçük kutu koyduk.} {+Dev bir vazonun yanına minik bir fincan koyduk.}"),
  },
  "yeni": {"Hareket": "Eğik çizgiler, oklar ve hız çizgileri hareket hissi verir.", "Zıtlık": "Zıtlık, tasarımı ilgi çekici yapar; çeşitlilik ilkesi de zıtlıkları içerir."},
  "hap": [(1, "Ritim: elemanların uyumlu {tekrarı|zıtlığı}."), (3, "Vurgu: göz alıcı {odak noktası|boşluk}.")],
 },
 "u2k4": {
  "ara": {
   "Birlik (Bütünlük)": ("a", "Odanın birliğini bozan eşya hangisi?", "Deniz temalı odada {dalga desenli perde}, {balıklı halı} ve {+uzay gemili yastık} var."),
   "Çeşitlilik": ("a", "Çeşitlilik hangi cümlede var?", "{Bütün balonlar aynı boyda ve kırmızıydı.} {+Balonların biri yıldız, biri kalp, biri kocaman bir ayıydı.} {Hiç balon asmadık.}"),
   "Eleman mı, İlke mi?": ("a", "Parçayı değil, düzeni anlatan cümle hangisi?", "{Afişte üç mavi çizgi var.} {Kâğıdın yüzeyi pürüzlü.} {+Yazılar iki yana eşit dağılmış.}", "Çizgi ve doku birer parçadır."),
  },
  "yeni": {"Birlik (Bütünlük)": "Çizgi, renk, malzeme ve doku tutarlı kullanılır: klasik mobilyalı bir odaya klasik perde uyar.",
           "Eleman mı, İlke mi?": "Oran ikisinde de geçer: eleman olarak büyüklük karşılaştırması, ilke olarak parçanın bütünle ilişkisi."},
  "hap": [(2, "Çeşitlilik: {farklılık|aynılık} ve zıtlıklar bir arada."), (4, "Elemanlar parçalardır, ilkeler parçaların {düzenidir|adıdır}.")],
 },
 "u2k5": {
  "ara": {
   "Analoji": ("a", "Hangi cümlede analoji kurulmuş?", "{Şemsiyeyi dolaba koydum.} {+Şemsiyeyi mantar şapkası gibi çizdim.} {Şemsiyem yağmurda ıslandı.}"),
   "Biçimsel ve İşlevsel Değişiklik": ("a", "Yaptığı iş değişen ürün hangisi?", "{Bardağı maviye boyadık}, {tabağı kare yaptık}, {+eski merdiveni kitaplık olarak kullandık}."),
   "Ürün Analizi": ("a", "Ürün analizi sorusu hangisi?", "{“Bu lambayı kim aldı?”} {+“Bu lamba çocuğun elini yakar mı?”} {“Lamba hangi gün geldi?”}"),
  },
  "yeni": {"Biçimsel ve İşlevsel Değişiklik": "Yaptığımız değişikliğin özgün taraflarını çizim üstünde gösteririz.", "Ürün Analizi": ""},
  "hap": [(0, "Analoji: birbirine {benzeyen|hiç benzemeyen} iki şeyi ilişkilendirmek."), (1, "Yeniden yorumlama: anlamını {bozmadan|bozarak} kendi fikrinle dönüştürmek.")],
 },
 "u3k1": {
  "ara": {
   "Problem Odaklı Düşünme": ("a", "Problem odaklı düşünen kim?", "{Ali “Telefonum bozuk” deyip üzüldü.} {+Ece “Şarjı mı, ekranı mı, sesi mi bozuk?” diye baktı.} {Mert hemen yeni telefon istedi.}"),
   "Görselleştirme": ("a", "Fikrini görselleştiren kim?", "{+Selin düşündüğü köprüyü oyun hamuruyla yaptı}, {Ali aklında tuttu}, {Mert ise vazgeçti}."),
   "Değerlendirme ve Sunma": ("a", "Değerlendirme aşamasını hangi parça anlatıyor?", "Kuş evi için {problemi yazdık}, {malzeme seçtik}, {+işe yarıyor mu diye baktık}."),
  },
  "yeni": {"Tasarım Süreci": "Altı aşaması var: problemi tanımlama, öneri geliştirme-araştırma, görselleştirme, planlama, uygulama, değerlendirme ve sunma.",
           "Problem Odaklı Düşünme": "Problemin parçaları ve neyle ölçüleceği belirlenir. Örnek: 'Çantam ağır' → kitaplar mı, çanta mı, askısı mı?"},
  "kisa": {"Beş Temel Basamak": [("aciklama", "Kitap tasarımı beş basamaklı bir merdivenle anlatır:", "Tasarımı beş basamaklı bir merdiven gibi düşün:")]},
  "hap": [(1, "Beş basamak: problem, bilgi, yaratıcılık-buluş, {çözüm|satış}, uygulama."), (2, "En önemli basamak: {yaratıcılık ve buluş|uygulama} (hipotez).")],
 },
 "u3k2": {
  "ara": {
   "Teknik Resim": ("a", "Teknik resim olan hangisi?", "{bir tatil fotoğrafı} · {+bir pompanın parçalarını ve ölçülerini gösteren çizim} · {bir masal kahramanının resmi}"),
   "Perspektif": ("e", "Resimde en uzakta duran hangisi?", "Yol boyunca {kocaman bir araba}, {orta boy bir araba} ve {+minicik bir araba} çizilmiş."),
   "Üç Görünüş": ("a", "Üstten görünüşü çizen kim?", "{Ali masanın ön ayaklarını çizdi}, {+Ece yalnız masanın yuvarlak yüzünü çizdi}, {Mert masanın yan ayaklarını çizdi}."),
  },
  "kisa": {"Üç Görünüş": [("ek", "Kitabın ipucu: Nesneyi", "İpucu: Nesneyi")]},
  "hap": [(0, "Teknik resim: üç boyutlu nesnenin {iki|üç} boyutlu çizimi."), (3, "Önce ufuk çizgisi çizilir; çizgiler {kaçma noktasında|cismin içinde} buluşur.")],
 },
 "u3k3": {
  "ara": {
   "Problem": ("a", "Problem olan durum hangisi?", "{Bugün hava güneşli.} {+Kapı gıcırdayıp bebeği uyandırıyor.} {En sevdiğim renk mavi.}"),
   "Beyin Fırtınası": ("a", "Beyin fırtınasının kuralını bozan kim?", "{Ali üç fikir söyledi}, {Selin hepsini tahtaya yazdı}, {+Mert “Bu çok saçma!” dedi}."),
   "Kontrol Diyagramı": ("a", "Olması gereken aralığa girmeyen ölçüm hangisi?", "Sınırlar 20 ile 25 arası. Ölçümler: {21} · {24} · {+31} · {22}"),
  },
  "hap": [(2, "Hipotez: {geçici|kesin} çözüm."), (3, "Beyin fırtınası: çok fikir, {eleştiri|yazı} yok.")],
 },
 "u3k4": {
  "ara": {
   "Sorun": ("e", "Araştırmaya hangisiyle başlanabilir?", "{“Acaba ne araştırsam?”} {“Okulumuz çok güzel, değil mi?”} {+“Bahçede günde kaç şişe çöpe atılıyor?”}"),
   "Araştırma": ("a", "Veri toplayan kim?", "{Ali afiş boyadı}, {+Ece yirmi kişiye kaçta uyuduğunu sordu}, {Mert slayt hazırladı}."),
   "Sunum": ("a", "Öneri olan cümle hangisi?", "{+Şişelerimizi yeniden doldurmalıyız.} {Elli kişiyle konuştuk.} {Kitaplardan yararlandık.}"),
  },
  "hap": [(1, "Plan: {amaca|soruna} giden yol."), (3, "Veriler güvenilir ve {eksiksiz|eğlenceli} olmalı.")],
 },
 "u3k5": {
  "ara": {
   "Ergonomi": ("a", "İnsana uygun olan eşya hangisi?", "Odada {eli acıtan bir kulp}, {+sırtı destekleyen bir sandalye} ve {çok alçak bir masa} var."),
   "Antropometri": ("a", "Antropometri bilgisi hangi iş için gerekir?", "{bisikletin rengini seçmek} · {bisiklete zil almak} · {+bisikletin selesini bacak boyuna göre ayarlamak}"),
   "Ergonomik Düzenleme": ("a", "Gereksiz hareketi kaldıran iş hangisi?", "Babam yemek yaparken yorulmamak için {+tuzluğu ocağın yanına koydu}, {şarkı söyledi}, {önlüğünü değiştirdi}."),
  },
  "kisa": {"Ergonomik Düzenleme": [("aciklama", "Kitaptaki örnekte çalışan,", "Bir çalışan,")]},
  "hap": [(2, "Antropometri: insanın {vücut ölçüleri|duyguları}."), (4, "Ergonomik düzenleme gereksiz hareketi {kaldırır|artırır}.")],
 },
 "u3k6": {
  "ara": {
   "Estetik": ("a", "Estetik hakkında konuşan kim?", "{Ali: “Tutması rahat.”} {Ece: “Çok dayanıklı.”} {+Mert: “Rengi ve şekli çok hoş.”}"),
   "İşlevsel": ("a", "İşlevsel olmayan ürün hangisi?", "Çantada {sağlam bir cetvel}, {+kâğıdı kesmeyen bir makas} ve {iyi yazan bir kalem} var."),
   "Sürdürülebilirlik": ("a", "Gelecek nesilleri de düşünen davranış hangisi?", "{+aynı matarayı yıllarca kullanmak} · {ışıkları bütün gece açık bırakmak} · {kâğıdın tek yüzüne yazıp atmak}"),
  },
  "yeni": {"İşlevsel": "Ürün zorlanmadan, kolayca kullanılabilmelidir.", "Yalın": "Şunu da sor: Bakımı kolay mı? Tamir edilebilir mi?", "Sürdürülebilirlik": ""},
  "hap": [(1, "Özgün-yenilikçi: benzerlerinden {ayrı|pahalı} ve üstün."), (2, "İşlevsel: işe yarar; yalın: {sade|süslü} ve anlaşılır.")],
 },
 "u3k7": {
  "ara": {
   "Maket": ("a", "Maket olan hangisi?", "Masada {köprünün fotoğrafı}, {+köprünün kartondan, yüz kat küçük kopyası} ve {köprünün kâğıda çizimi} vardı."),
   "Prototip": ("a", "Prototip hangi cümlede yapılmış?", "{Kalemliğin resmini çizdik.} {+Fabrikaya vermeden önce bir tane yapıp denedik.} {Mağazada bin tane sattık.}"),
   "Uygulama Takvimi": ("a", "Uygulama takviminden alınan cümle hangisi?", "{+Kesme işi pazartesi başlar, salı biter.} {Kutu çok güzel oldu.} {Karton kahverengi olsun.}"),
  },
  "hap": [(2, "Maket: ölçekle {küçültülmüş|büyütülmüş} kopya; ölçüler doğru olmalı."), (3, "Prototip: üretimden {önceki|sonraki} ilk örnek.")],
 },
 "u3k8": {
  "ara": {
   "Kişisel Korunma": ("a", "Kendini doğru koruyan kim?", "{Ali gözlüğünü cebine koydu}, {+Ece gözlüğünü takıp çalıştı}, {Mert eldivenini evde unuttu}."),
   "Kazaya Karşı Dikkat": ("a", "Kazaya yol açabilecek davranan kim?", "{Selin makası yerine koydu}, {Ece masayı temizledi}, {+Ali elinde makasla arkadaşını kovaladı}."),
   "İkincil Kullanım": ("a", "İkincil kullanım hangi cümlede var?", "{Cam şişeler eritilip yeni cam yapıldı.} {+Eski çoraptan kukla yaptık.} {Kâğıtları çöpe attık.}", "Eritilen cam ham madde olur; o geri dönüşümdür."),
  },
  "yeni": {"İkincil Kullanım": "Burada ürün ham maddeye dönüşmez, olduğu gibi başka işe kullanılır."},
  "hap": [(3, "Geri dönüşüm: atık yeniden {ham madde|çöp} olur."), (4, "İkincil kullanım: biten ürünü {başka|aynı} işe kullan.")],
 },
 "u3k9": {
  "ara": {
   "Yeniden Tasarım": ("a", "Tasarımını geliştiren kim?", "Çantalar çok ağır çıktı. {Ali çantasını attı}, {+Ece daha hafif kumaşla bir daha yaptı}, {Mert hiçbir şey yapmadı}."),
   "Afiş": ("e", "Afişe en uygun mesaj hangisi?", "{“Musluğu açık bırakırsak su boşa akar ve bu yüzden zamanla hepimiz susuz kalabiliriz.”} {+“Suyu boşa harcama, musluğu hemen kapat!”} {“Bu afişi iki günde hazırladık.”}"),
   "Göze ve Kulağa Hitap Eden Araçlar": ("a", "En etkili tanıtım hangisi?", "Ürünümüzü {radyoda anlattık}, {gazetede yazdık}, {+sergide gösterip anlattık}."),
  },
  "hap": [(1, "Eksikler düzeltilir; tasarım süreci {döngüseldir|tek seferliktir}."), (3, "Afiş: kısa mesaj (5–6 kelime), {canlı|soluk} renk.")],
 },
 "u4k1": {
  "ara": {
   "Bilgisayar Destekli Tasarım": ("a", "Bilgisayar destekli tasarım yapan kim?", "{Ali koltuğu kâğıda çizdi}, {+Ece koltuğu ekranda çizip parçalarını birleştirdi}, {Mert koltuğun fotoğrafını çekti}."),
   "Simülasyon": ("a", "Simülasyon hangi cümlede var?", "{+Köprüden geçen kamyonlar önce ekranda denendi.} {Köprü yapıldı, üstünden kamyon geçti.} {Köprünün önünde fotoğraf çekildi.}"),
   "Yapım Sürecinin Takibi": ("a", "Yapım işini takip eden kim?", "Bilgisayarda {Ali oyun oynadı}, {Mert müzik dinledi}, {+Ayşe Hanım bugün kaç işçinin geldiğine baktı}."),
  },
  "kisa": {"Simülasyon": [("aciklama", " Kitapta 'simule etmek: bilgisayar yoluyla modelleme' diye açıklanır.", "")]},
  "hap": [(1, "BDT: parça {önce|en son} bilgisayarda oluşturulur."), (2, "Konstrüksiyon: yapıyı {taşıyan|süsleyen} parçaların bütünü.")],
 },
 "u4k2": {
  "ara": {
   "İki Boyut": ("a", "İki boyutlu olan hangisi?", "Odada {bir top}, {+duvara düşen bir gölge} ve {bir ayakkabı kutusu} var."),
   "Üç Boyut": ("a", "Derinliği de olan hangisi?", "{tahtaya çizilmiş bir üçgen} · {deftere çizilmiş bir çizgi} · {+bir parça buz}"),
   "Koordinat": ("a", "Koordinat gibi yer bildiren hangisi?", "Sinema biletinde {filmin adı}, {+“C sırası, 7. koltuk”} ve {biletin fiyatı} yazıyor."),
  },
  "hap": [(0, "Nokta boyutsuz; çizgi {tek|iki} boyutlu (uzunluk)."), (2, "Üç boyut: en, boy, derinlik; {hacim|açı} bulunur.")],
 },
 "u4k3": {
  "ara": {
   "Taslak Çizim": ("a", "Taslak çizen kim?", "{+Ece robotunu kâğıda karaladı}, {Ali robotunu ekranda boyadı}, {Mert robotunu yazıcıda bastı}."),
   "CAD Programları": ("a", "CAD programı hangi iş için gerekir?", "{arkadaşına mektup yazmak} · {+bir evin planını milimetresine kadar çizmek} · {şarkı dinlemek}"),
   "Işık, Doku ve Malzeme": ("a", "Topu daha gerçek gösteren iş hangisi?", "Ece ekrandaki topu {küçülttü}, {başka klasöre taşıdı}, {+gölgelendirip deri gibi gösterdi}."),
  },
  "yeni": {"İki Boyutlu Çizim": "Temel iki boyutlu şekiller: çokgen, elips, dikdörtgen, daire. Paint programıyla 2B çizim yapılabilir.", "Taslak Çizim": "Önce taslak hazırlanır, sonra taslak tasarım programlarıyla bilgisayarda ürüne dönüştürülür.",
           "CAD Programları": "CAD programlarından bazıları: AutoCAD, Solid Edge 2D Drafting, KitchenDraw, ZWCAD Standart, Autodesk Alias Automotive, Autodesk Maya. Üç boyutlu tasarımlar bu programlarla yapılabilir.",
           "Resim ve Grafik Programları": "Canva ile görsel iletişim tasarımı (afiş, davetiye gibi) ürünler hazırlanabilir; birçok web 2.0 aracıyla da tasarım yapılabilir.",
           "Üç Boyutlu Çizim": "Taslak çizimler üç boyutlu görsele dönüştürülür. Temel üç boyutlu nesneler: piramit, küp, küre.",
           "Işık, Doku ve Malzeme": "Işık parlaklık ve gölge verir, doku yüzeyin pürüzünü gösterir, malzeme nesnenin neyden yapıldığını (ahşap, metal gibi) hissettirir."},
  "kisa": {"Resim ve Grafik Programları": [("aciklama", "Kitapta Photoshop, Corel ve Picasa gibi programlar sayılır.", "Photoshop, Corel ve Picasa bunlardandır.")]},
  "hap": [(0, "Önce {elle taslak|üç boyutlu baskı}, sonra bilgisayarda çizim."), (4, "Tinkercad: {kurulumsuz|kurulumlu}, çevrimiçi, 2B-3B.")],
 },
 "u4k4": {
  "ara": {
   "Çoklu Ortam": ("a", "Çoklu ortam kullanan kim?", "{Ali konuyu yalnız okudu}, {Ece konuyu yalnız tahtaya yazdı}, {+Selin film, müzik ve resimle anlattı}."),
   "Tutarlılık ve Gereksizlik": ("a", "Sunudan çıkarılması gereken hangisi?", "Penguen sunusunda {penguen fotoğrafı}, {+yarış arabası sesi} ve {buzul videosu} var."),
   "Parçalara Bölme ve Dikkat Çekme": ("a", "Dikkat çekme ilkesini kullanan kim?", "{+Ece önemli tarihi büyük ve kırmızı yazdı}, {Ali her şeyi aynı renk yaptı}, {Mert slaytı sildi}."),
  },
  "yeni": {"Sunu": "Slayta resim, film, ses, şekil, metin kutusu ve animasyon eklenebilir. PowerPoint sunu hazırlama programlarından biridir.",
           "Sunum İlkeleri": "Bu ilkelerden bazıları: tutarlılık, dikkat çekme, gereksizlik, parçalara bölme."},
  "kisa": {"Sunum İlkeleri": [("aciklama", "Kitapta bilgisayarla sunu hazırlarken dikkat edilecek ilkeler üç grupta verilir:", "Bilgisayarla sunu hazırlarken dikkat edilecek ilkeler üç gruptur:")]},
  "hap": [(3, "İlk basamak {konu tespiti|müzik seçimi}, son basamak değerlendirme ve sunma."), (4, "İlkeler üç grupta; gereksizi çıkar, konuyu {parçala|uzat}, önemliyi belirt.")],
 },
 "u5k1": {
  "ara": {
   "Mimar": ("a", "Mimar olan kim?", "{Ahmet Usta duvarı ördü}, {+Defne Hanım okulun planını hazırlayıp ustaları yönlendirdi}, {Kerem Bey daireyi satın aldı}."),
   "Peyzaj Tasarımı": ("a", "Peyzaj tasarımıyla ilgili iş hangisi?", "Okul için {sınıfları boyadılar}, {yeni sıralar aldılar}, {+girişin önüne çiçekli bir meydan çizdiler}."),
   "Estetik Algı": ("a", "Estetik algıyı anlatan cümle hangisi?", "{Köprü iki yılda bitti.} {+Köprünün kemerlerine bakmaya doyamadım.} {Köprüden her gün kamyonlar geçiyor.}"),
  },
  "yeni": {"Peyzaj Tasarımı": "Mimarlık evrensel bir meslektir. Dinî yapılardan saraylara, basit evlere kadar her açık ve kapalı mekân mimarlığın konusudur.",
           "Mimari Mekân": "Mekânlar kapalı (oda, sınıf) ya da açık (avlu, bahçe) olabilir.", "Estetik Algı": "Bir bina yalnız işe yaramamalı, göze de güzel gelmelidir."},
  "hap": [(3, "Mimar Sinan: {Osmanlı'nın|Roma'nın} büyük mimarı, 375 eser."), (4, "Peyzaj tasarımı: binayı saran {dış çevrenin|duvarların} tasarımı.")],
 },
 "u5k2": {
  "ara": {
   "Hizmet Binaları": ("a", "Hizmet binası olan hangisi?", "Otobüsten {bir villa}, {+bir tiyatro} ve {bir fabrika} gördük."),
   "İşlev-Mekân İlişkisi": ("a", "Işığı işine uygun olan yer hangisi?", "{karanlık bir ameliyathane} · {karanlık bir sınıf} · {+karanlık bir sinema salonu}"),
   "Mekânsal Analoji": ("a", "Mekânsal analoji yapan kim?", "{+Ece yurt ile otelin ortak yanlarını yazdı}, {Ali otelin katlarını saydı}, {Mert otelin resmini çizdi}."),
  },
  "yeni": {"İş Merkezleri": "", "Konut": "Örnekler: daire, villa, yalı, köşk.", "Hizmet Binaları": "Örnekler: hastane, okul, liman, tiyatro, sinema, camiler, kiliseler.", "Mühendislik Yapıları": "Bunlara sanat yapıları da denir.",
           "İşlev-Mekân İlişkisi": "Bir mekânı incelerken dört soru sorulur: En önemli işlevi nedir? Fiziksel ve biçimsel özellikleri nelerdir? Aydınlatma ve ses yalıtımı nasıldır? Nerelere yapılmalıdır?",
           "İşlevsellik": "Örneğin bir okulda sınıflar aydınlık, koridorlar kalabalığa yetecek kadar geniş olmalıdır.",
           "Mekânsal Analoji": "İkinci ünitedeki analojiyi hatırla: iki şey arasında benzerlik kurmak. Örneğin kütüphanede de müzede de sessiz ve aydınlık bir ortam gerekir. İki binayı ışık, renk, doku ve ölçü yönünden karşılaştırabilirsin."},
  "hap": [(3, "Mühendislik (sanat) yapıları: köprü, viyadük, {baraj|villa}, kanalizasyon, yol."), (5, "Mekânsal analoji: mekânları karşılaştırıp {benzerlik|hata} bulmak.")],
 },
 "u5k3": {
  "ara": {
   "Yaşam Biçimi": ("a", "Evin yaşam biçimine göre yapıldığını hangisi gösteriyor?", "{Evin kapısı yeşil.} {Ev geçen yıl satıldı.} {+Balıkçı, ağları için evine depo ekledi.}"),
   "Toplu Konut": ("a", "Toplu konut olan hangisi?", "{ormanda tek bir kulübe} · {+aynı sitede yan yana yirmi apartman} · {eski bir değirmen}"),
   "Harran Evleri": ("a", "Harran evini anlatan cümle hangisi?", "{Kayaya oyulmuştu.} {Alt katında inekler vardı.} {+Çatısı ters duran bir dondurma külahına benziyordu.}"),
  },
  "yeni": {"Yaşam Biçimi": "Barınma günlük yaşamla doğrudan ilgilidir. İnsanlar yapım teknikleri geliştirdi; evler bölgeye, iklime ve teknik olanaklara göre zamanla değişti.",
           "Karadeniz Evi": "Karadeniz'de yöresel malzeme olarak ahşap kullanılır."},
  "hap": [(2, "Yapılar {kültürün|havanın} kanıtıdır."), (5, "Safranbolu: UNESCO mirası; Harran: {tuğladan|ahşaptan} konik kubbeli evler.")],
 },
 "u5k4": {
  "ara": {
   "İklim": ("a", "İklimi anlatan cümle hangisi?", "{Bugün öğlen yağmur yağdı.} {+Burada kışlar her yıl uzun ve karlı geçer.} {Şu an rüzgâr esiyor.}", "Tek bir günün havası iklim değildir."),
   "Topografya": ("a", "Topografyayı anlatan cümle hangisi?", "{+Köy, iki yüksek tepenin arasında.} {Köyde beş yüz kişi yaşıyor.} {Köyde çok yağmur yağıyor.}"),
   "Torf Ev": ("a", "Torf ev hangi cümlede anlatılıyor?", "{Duvarları kar bloklarındandı.} {Yuvarlaktı ve bir kaleye benziyordu.} {+Çatısında ot büyüyordu.}"),
  },
  "yeni": {"Topografya": "Ev yapılacak arazinin düz mü eğimli mi olduğu tasarımı değiştirir.",
           "İnanç ve Kültür": "Bir Müslüman ailenin evinin düzenini; ailenin yapısı, çocukların eğitimi, yaşlılara saygı ve mahremiyet belirler. Başka inançtakilerin evlerini de kendi değerleri belirler. Çizimdeki pagoda, Budistlerin dinî yapısıdır; katları farklı büyüklüktedir."},
  "hap": [(1, "İklim: {uzun süreli|bir günlük} hava olaylarının ortalaması."), (2, "Kuzeyde {küçük|geniş} pencere, dik çatı; güneyde geniş avlu, büyük pencere, kalın duvar.")],
 },
 "u5k5": {
  "ara": {
   "Doğal Işık Durumu": ("a", "Gün ışığından yararlanan kim?", "{Ali perdeyi kapatıp lambayı yaktı}, {+Ece masasını pencerenin önüne taşıdı}, {Mert el feneriyle okudu}."),
   "Gürültü": ("a", "Gürültü olan ses hangisi?", "Evin önünde {kuşlar ötüyor}, {yapraklar hışırdıyor}, {+iş makineleri gece gündüz çalışıyor}."),
   "Erişilebilirlik": ("a", "Tekerlekli sandalye kullananı zorlayan hangisi?", "Kütüphanede {+girişte yüksek bir basamak}, {geniş bir kapı} ve {büyük bir asansör} var."),
  },
  "yeni": {"Antropometri ve Konut": "Bunu Ergonomi konusunda da görmüştük. Örneğin mutfak tezgâhı çok alçak ya da çok yüksek olursa kullanmak zorlaşır.", "Manzara": "Ev tasarlanırken güzel bir manzaraya bakan pencereler düşünülür. Deniz ve göl kıyısındaki evlerde büyük camlar ve teras yapılır.",
           "Gürültü": "Taşıtlardan, sanayiden, inşaatlardan ve eğlence yerlerinden gelen istenmeyen sesler çevresel gürültüdür. Ev yapılırken gürültü kaynaklarından uzak durulur ya da ses yalıtımı yapılır.",
           "Sürdürülebilir Konut": "Üçüncü ünitedeki sürdürülebilirliği hatırla. Konutta yöreye özgü malzeme kullanmak önerilir: Karadeniz'de ahşap, İç Anadolu'da kerpiç ya da taş.",
           "Erişilebilirlik": "Örneğin merdiven yanındaki rampa ve geniş kapılar tekerlekli sandalyeyle girişi kolaylaştırır."},
  "hap": [(0, "Yön ve gün ışığı: soğukta {güneye|kuzeye} bak; gün ışığı enerji tasarrufu sağlar."), (2, "Gürültü: {istenmeyen|sevilen} ses; ses yalıtımı yapılır.")],
 },
 "u5k6": {
  "ara": {
   "Ev Planı": ("a", "Ev planından öğrenilen bilgi hangisi?", "{evin fiyatı} · {evde kimin oturduğu} · {+mutfağın salona açıldığı}"),
   "Kolon ve Kiriş": ("a", "Kolon gibi görev yapan hangisi?", "Kampta {+çadırı ayakta tutan direkler}, {yumuşak bir minder} ve {bir fener} var."),
   "Konut Tasarım Soruları": ("a", "Dayımın evini tasarlarken hangi bilgi işe yarar?", "{Dayım dün sinemaya gitti.} {+Dayım resim yapmayı seviyor.} {Dayımın adı Kerem.}", "Hobiler evin tasarımını etkiler."),
  },
  "yeni": {"Ev Planı": "Planlarda yatak odaları, banyo, mutfak, salon ve veranda görülür.",
           "Kuş Bakışı Çizim": "Önce evin yapılacağı arazi coğrafi koşullara göre kuş bakışı çizilir, sonra ev bu arsanın üstüne yerleştirilir.",
           "Çatı Tipleri": "Çatı yapının üst örtüsüdür; kar, yağmur, rüzgâr ve güneşe karşı korur.",
           "Kolon ve Kiriş": "Kiriş, döşeme ve duvarlardan gelen yükü kolonlara iletir.", "Temel": "Temel kirişi ve temel pabucu temelin parçalarıdır. Ağacın kökü gibi düşünebilirsin.",
           "Mimari Tasarımın Sunumu": "Sunum planlanır, tasarlanır, uygulanır ve değerlendirilir. Tanıtım kartı, afiş, broşür, video ya da dijital sunu hazırlanabilir."},
  "kisa": {"Çatı Tipleri": [("aciklama", "Kitapta beşik, düz, tek eğimli, piramit, kelebek ve M şekli gibi çatı tipleri gösterilir.", "Beşik, düz, tek eğimli, piramit, kelebek ve M şekli bunlardandır.")]},
  "hap": [(0, "Ev planı odaları gösterir; kuş bakışı {yukarıdan|karşıdan} bakıştır."), (3, "Temel, yükü {zemine|çatıya} verir.")],
 },
}
