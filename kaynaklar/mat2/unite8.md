# Matematik 7. Sınıf — 8. Tema: İşlemlerle Cebirsel Düşünme ve Değişimler

> Kaynak: MEB Matematik 7. Sınıf Ders Kitabı, 2. Kitap (2026). PDF metin katmanı; [s. N] işaretleri kitabın sayfa numarasıdır (işaretin ÜSTÜNDEKİ metin o sayfadadır; PDF sayfası = kitap sayfası). Kesirler, formüller ve şekiller metinde dağınık olabilir.

8.
TEMA

İŞLEMLERLE CEBİRSEL
DÜŞÜNME VE DEĞİŞİMLER
Cebirsel İfadelerle İşlemler
Denklem ve Eşitsizlikler
İspat
Cebirsel İfadelerle İşlemler ve Algoritma

Anahtar Kavramlar
• algoritma
• benzer terim
• cebirsel ifadeler
• denklem
• eşitsizlik
• ispat
• katsayı
• sabit terim
Sembol ve Gösterimler
≤, ≥

Bu tema sonunda
• Cebirsel ifadelerle toplama, çıkarma ve bir rasyonel sayıyı bir cebirsel ifadeyle çarpma
işlemini yorumlayabileceksiniz.
• Denklem ve eşitsizlikleri kullanarak matematiksel problemleri çözebileceksiniz.
• Sayılar ve özellikleri üzerine muhakeme yapabileceksiniz.
• Temel aritmetik ve cebirsel ifadelerle işlem içeren durumlardaki süreci algoritma ifade
yöntemlerini kullanarak yapılandırabileceksiniz.

Tema İçeriği

Özet İçerik

[s. 91]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

NELER BİLİYORUZ?
Yöresel Ürün Pazarı
Bir okuldaki öğrenciler, Türkiye’nin farklı coğrafi bölgelerine ait ürünleri tanıtmak ve satmak için “Yöresel
Ürün Pazarı” adlı bir etkinlik düzenlemiştir. Öğrenciler
bu etkinlikten elde ettikleri gelirle okulları adına bir
hatıra ormanı oluşturmayı amaçlamaktadır. Etkinlik
için her bölgeden ürünler seçilmiş ve öğrenciler tarafından paketlenerek satışa hazır hâle getirilmiştir.
Buna göre aşağıdaki soruları cevaplayınız.
1) Aşağıdaki tabloda bu etkinlikte satılan farklı ürün çeşitlerinin paket sayılarının, incir paketlerinin sayısına bağlı olarak ifade edildiği sözel ve cebirsel ifadeler birlikte verilmiştir. İncir paketlerinin sayısı “n” olmak üzere tablodaki sözel ifadelerin karşılık geldiği cebirsel ifadeler ile cebirsel
ifadelerin karşılık geldiği sözel ifadeleri yazınız.
Sözel İfade

Cebirsel İfade

Çay paketlerinin sayısı, incir paketlerinin sayısının 5 eksiğidir.
Fındık paketlerinin sayısı, incir paketlerinin sayısının 4 katının 1 fazlasıdır.
Tarhana paketlerinin sayısı, incir paketlerinin sayısının yarısının 7 eksiğidir.
Kayısı paketlerinin sayısı,

n+2
_____
4

Narenciye paketlerinin sayısı,

3n

Zeytin paketlerinin sayısı,

(n + 6) · 2

2) Yöresel Ürün Pazarı etkinliğine giden Mehmet, ailesinden aldığı 350 TL ile Antep fıstığı veya
kayısı satın almak istemektedir. Bir paket Antep fıstığının fiyatı a TL, bir paket kayısının fiyatı ise
b TL’dir. Mehmet’in parası, satın aldığı ürünlerin toplam tutarını karşıladığına göre aşağıdaki
cebirsel ifadelerin ne anlama geldiğini sözel olarak ifade ediniz.
a
a) __
2
b) 3b
c) 2a + 3b
ç) 350 - 2a - 3b
___
d) 350
b

[s. 92]

Cebirsel İfadelerle İşlemler

3) Etkinlikte tarhana paketlemekle görevli bir öğrenci, paketleme işlemine başlamadan önce
tezgâhı ve gerekli malzemeleri düzenlemek için 20 sn. hazırlık yapmaktadır. Her bir tarhana
paketini hazırlaması (uygun miktarda tarhana almak, poşete koymak, tartmak ve ağzını bağlamak) ise 35 sn. sürmektedir. Aşağıda bu öğrencinin x adet tarhana paketi hazırlaması için
gereken toplam süreyi hesaplayan sözde kod ve akış şeması verilmiştir.
Sözde Kod

Akış Şeması

1. Adım: Başla.
2. Adım: Hazırlık süresini “20 sn.” gir.
3. Adım: Her bir paketin hazırlanma süresini
“35 sn.” gir.
4. Adım: Hazırlanacak paket sayısını “x”
olarak gir.
5. Adım: Hazırlanacak paket sayısı ile her bir
paketin hazırlanma süresini çarp.
6. Adım:
7. Adım: Sonucu “Gerekli Süre” olarak yazdır.
8. Adım: Bitir.

Buna göre sözde kodu ve akış şemasını inceleyerek aşağıdaki soruları cevaplayınız.
a) Sözde kod ve akış şemasında boş bırakılan adımlara uygun ifadeleri yazınız.

b) Akış şemasının hangi adımlarında bilgi girişi yapılmıştır? Bu adımlarda kullanılan şeklin
adını yazınız.

c) Bu algoritmayı kullanarak 10 adet tarhana paketinin hazırlanması için gereken toplam
süreyi hesaplayınız.

[s. 93]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

BAŞLAYALIM
Lavanta Bahçesi
Türkiye, iklim çeşitliliği ve zengin bitki örtüsü sayesinde tıbbi ve aromatik bitki yetiştiriciliğinde önde gelen
ülkelerden biridir. Bu bitkilerden biri mor çiçekleri,
hoş kokusu ve geniş kullanım alanıyla öne çıkan lavantadır. Lavantadan elde edilen uçucu yağ, çeşitli
kozmetik ve aromaterapi ürünlerinde kullanılırken
lavanta yetiştiriciliği, özellikle kadınlar ve gençler için
yeni istihdam olanakları da sağlamaktadır.
Lavanta yetiştiriciliği yapacak olan Elif Hanım, kenar uzunlukları 29 metre ve 14 metre olan
dikdörtgen şeklinde bir tarla satın almıştır.
Buna göre aşağıdaki soruları cevaplayınız.
a) Elif Hanım, bu tarlanın çevresine bir sıra tel çit çektirmeye karar vermiştir. Tarlanın çevresine
çekilecek çitin uzunluğunu farklı stratejiler kullanarak bulunuz. Kullandığınız stratejilerde
hangi işlem özelliklerinden yararlandığınızı açıklayınız.

b) Aşağıda tarlanın çevresine çekilecek çitin uzunluğunu bulmaya yönelik bazı stratejiler verilmiştir. Bu stratejilerden hatalı olanları belirleyerek neden hatalı olduklarını açıklayınız.
(29 + 14) + (29 + 14)

2 � (29 �14)

29 + 29 + 14 + 14

2 � (29 + 14)

2 + (29 � 14)

2 � 29 + 2 � 14

29 + 29 + 2 � 14

2 � 29 + 14

c) Elif Hanım, her 1 m2ye 1 adet lavanta dikeceğine göre tarlaya dikilecek toplam lavanta
sayısını farklı stratejiler kullanarak bulunuz. Kullandığınız stratejilerde hangi işlem özelliklerinden yararlandığınızı açıklayınız.

ç) Aşağıda tarlaya dikilecek toplam lavanta sayısını bulmaya yönelik bazı stratejiler verilmiştir.
Bu stratejilerden hatalı olanları belirleyerek neden hatalı olduklarını açıklayınız.

2 (29 + 14)

2 � (29 � 14)

29 �14

29 (10 + 4)

29 � 10 + 29 � 4

(30 - 1) � 14

[s. 94]

Cebirsel İfadelerle İşlemler

ÖĞRENELİM

CEBİRSEL
İFADELERLE İŞLEMLER_
_________________________________
İnternet Tarifesi
Özlem Hanım kullandığı internet tarifesine göre 20 GB internet için 180 TL ücret ödemekte ve
paketindeki internet bittiğinde kullandığı her ek 1 GB internet 30 TL ile ücretlendirilmektedir.
Aşağıdaki tabloda Özlem Hanım’ın ek internet kullanımı karşılığında ödemesi gereken toplam
ücretler verilmiştir.
Sabit Ücret (TL)

Ek Kullanım Miktarı (GB)

Ek Ücret (TL)

Toplam Ücret (TL)

180

0

0

180 + 30.0

180

1

30

180 + 30.1

180

2

30 + 30

180 + 30.2

180

3

30 + 30 + 30

180 + 30.3

...

...

...

...

180

n

?

?

Tabloda verilenlere göre aşağıdaki soruları cevaplayınız.
a) Toplam ücreti ifade eden işlemlerde değişen niceliği belirleyiniz. Bu niceliğin neyi ifade
ettiğini açıklayınız.

b) Toplam ücreti ifade eden işlemlerde değişmeyen (ek internet kullanılmadığı durumda dahi
ödenen) niceliği belirleyiniz. Bu niceliğin neyi ifade ettiğini açıklayınız.

c) Ek internet kullanımının her 1 GB artışına karşılık toplam ücrette meydana gelen artış miktarını temsil eden niceliği belirleyiniz.

ç) Herhangi bir miktarda (n GB) ek internet kullanılması durumunda ödenmesi gereken toplam ücreti temsil eden cebirsel ifadeyi yazınız.

[s. 95]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

HATIRLATMA

1

Matematiksel bir ifadede bilinmeyen nicelikleri temsil etmek için kullanılan harflere değişken
denir. Örneğin 2x + 3y − 5 cebirsel ifadesinde yer alan değişkenler “x” ve “y”dir.

BİLGİ KUTUSU
Cebirsel ifadelerde toplama (+) veya çıkarma (−) işaretleriyle birbirinden ayrılan her bir ögeye
terim denir. Terimler sayı, değişken veya bunların çarpımlarından oluşabilir. Değişken içermeyen terimlere sabit terim, bir terimde çarpım durumunda bulunan sayıya katsayı denir.
Sabit terim de aynı zamanda bir katsayı belirtir.
Örneğin −3ab + 2a − 5 cebirsel ifadesi üç terimden oluşur. "−3ab", "2a" ve "−5" toplama (+) ve
çıkarma (−) işaretleriyle ile birbirlerinden ayrıldıkları için birer terim belirtir. Bu terimlerden
−5, herhangi bir değişken içermediğinden sabit terimdir. Terimlerin katsayıları ise sırasıyla
−3, 2 ve −5’tir. Bir cebirsel ifade; bir veya birden fazla değişken, terim, katsayı ve sabit terim
içerebilir. Bununla birlikte bazı cebirsel ifadelerde sabit terim bulunmayabilir.
Cebirsel İfade

Değişkenler

Terimler

Katsayılar

Sabit Terim

- 3ab + 2a - 5

a, b

- 3ab, +2a, - 5

-3, +2, -5

-5

UYGULAYALIM 1
Aşağıdaki tabloda verilen cebirsel ifadelerin değişken, terim, sabit terim ve katsayılarını
belirleyerek tabloyu doldurunuz.
Cebirsel İfadeler
2x
- 5 - 3y
4
__
a - 2b - 5
3
- e + 6f - 10
2t + 9u2
n
m - __ + 4
2

Değişken(ler)

Terim(ler)

Katsayı(lar)

Sabit Terim

[s. 96]

Cebirsel İfadelerle İşlemler

DÜŞÜN-TARTIŞ-AÇIKLA 1
Bir okulda spor şenliği kapsamında “Flama Tasarım Yarışması” düzenlenmiştir. Aşağıdaki görselde bu yarışmaya katılan üç farklı modelde üçgen flama tasarımı yer almaktadır. Öğrencilerin,
tasarladıkları flamaların kenarlarına dekoratif şerit dikecekleri bilinmektedir.
a
a

b

a
a

b
a

a

c

a
1. Flama Modeli
2. Flama Modeli
3. Flama Modeli
Verilen modelleri inceleyerek aşağıdaki soruları cevaplayınız.

a) Dekoratif şeritlerin uzunlukları flamaların çevre uzunluklarına eşit olduğuna göre her
flamada kullanılan dekoratif şeridin uzunluğunu temsil eden cebirsel ifadeleri aşağıdaki
tabloya yazınız.
Flama Modeli

Flamanın Kenar Uzunlukları

Dekoratif Şerit Uzunluğu

1.
2.
3.

b) Tabloya yazdığınız cebirsel ifadeleri karşılaştırınız ve bu cebirsel ifadelerin her birinde kaç
farklı değişken kullanıldığını gerekçesiyle açıklayınız.

Cebirsel ifadelerde bazı terimlerin aynı değişkenle temsil edilebildiğini fark ettiniz mi?

BİLGİ KUTUSU
Bir cebirsel ifadede değişkenleri ve değişkenlerinin üsleri aynı olan terimlere benzer terim
denir. Örneğin 3a + 4b2 − 5a − b + 3ab cebirsel ifadesinde 3a ile −5a terimleri, değişkenleri
ve değişkenlerinin üsleri aynı olduğundan benzer terimlerdir ancak bu cebirsel ifadede
4b2, −b ve −3ab terimlerinin benzer terimleri yoktur.

UYGULAYALIM 2
a) Aşağıda bir cebirsel ifadenin terimleri verilmiştir. Bu terimlerden benzer terim olmayanı
“ ” ile işaretleyiniz.
k
__
12k
−0,4k
300k
7k2
−21k
4
b) Aşağıdaki terim çiftlerinden benzer terim olanları “
-12 p ile 0,05 p

4x ile 4y

” ile işaretleyiniz.
1
__
r ile 30 r
2

-8 ile + 8z

[s. 97]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

KATIL-UYGULA-KEŞFET 1
Deniz, bir hayvan barınağına mama bağışı yapmak
için 20 paket kedi ve köpek maması satın almıştır.
Barınağa üç farklı günde giden Deniz; ilk gün 4 paket,
ikinci gün 3 paket kedi maması, son gün ise 7 paket
köpek maması bağışlamıştır.

Her bir mama paketi eşit kütlede olduğuna göre aşağıdaki soruları cevaplayınız.
1) a) Yandaki tabloda farklı paket kütleleri
için bağışlanan mama miktarlarını (kg)
gösteren işlemler verilmiştir. Tablodaki
işlemleri inceleyerek kedi ve köpekler
için bağışlanan mama miktarlarını (kg)
karşılaştırınız.

Paket Kütlesi
(kg)

Kedi Maması
Miktarı (kg)

Köpek Maması
Miktarı (kg)

0

4�0+3�0

7�0

1

4�1+3�1

7�1

2

4�2+3�2

7�2

3

4�3+3�3

7�3

...

...

...

x

b) Her bir mama paketinin kütlesinin x kg olması durumunda bağışlanan mama miktarlarını
temsil eden cebirsel ifadeleri yukarıdaki tabloda uygun yerlere yazınız. Karşılaştırma sonucunuzu bu cebirsel ifadeleri kullanarak gösteriniz.

2) a) Yandaki tabloda Deniz’in bağış yaptıktan
sonra elinde kalan mama miktarlarının
(kg) iki farklı stratejiyle bulunduğu işlemler verilmiştir. Tablodaki işlemleri inceleyerek bu iki stratejinin farkını açıklayınız
ve sonuçlarını karşılaştırınız.

Paket Kütlesi
(kg)

Kalan Mama
Miktarı (kg)

Kalan Mama
Miktarı (kg)

0

20 � 0 – 14 � 0

6�0

1

20 � 1 – 14 � 1

6�1

2

20 � 2 – 14 � 2

6�2

3

20 � 3 – 14 � 3

6�3

...

...

...

x

b) Her bir mama paketinin kütlesinin x kg olması durumunda kalan mama miktarlarını temsil
eden cebirsel ifadeleri yukarıdaki tabloda uygun yerlere yazınız . Karşılaştırma sonucunuzu
bu cebirsel ifadeleri kullanarak gösteriniz.

3) Yukarıda oluşturduğunuz eşitlikleri dikkate alarak cebirsel ifadelerde toplama çıkarma işlemlerinin nasıl yapıldığıyla ilgili çıkarımlarınızı yazınız.

[s. 98]

Cebirsel İfadelerle İşlemler

BİLGİ KUTUSU
Cebirsel ifadelerde toplama ve çıkarma işlemleri yapılırken benzer terimlerin katsayıları
toplanır veya çıkarılır, değişken aynen yazılır. Örneğin aşağıda verilen toplama ve çıkarma
işlemlerinin en sade hâllerini, işlem adımlarını izleyerek bulalım.
İşlem Adımları

Toplama İşlemi Çıkarma İşlemi

1. Benzer terimler belirlenir.

3a + 5b + a

7m - 2n - m

2. Benzer terimler bir araya getirilir ve benzer olmayan terimler
aynen yazılır.

3a + a + 5b

7m - m - 2n

3. Benzer terimlerin katsayıları arasında işlem yapılır.

(3 + 1)a + 5b

(7 - 1)m - 2n

4. Değişkenler aynen yazılır ve en sade hâle ulaşılır.

4a + 5b

6m - 2n

UYGULAYALIM 3
Aşağıdaki toplama ve çıkarma işlemlerini yapınız.
a) 6x + 4x =

ç) – 4a – a =

b) 5y – 3y =

d) 8b – 2b – 5c =

c) 3t – 7t =

e) 9k – k – 4k =

f) 5a2 – 3a2 + a =
g) 7y + 3y2 – 2y2 + 3y =

ğ) 3m + 2n – m + n + 4 =

KATIL-UYGULA-KEŞFET 2
Düz bir çizgi üzerinde hareket edebilen oyuncak bir
robot, önce başlangıç noktasından a birim ileri sonra
b birim geri hareket etmiştir.

Buna göre aşağıdaki soruları cevaplayınız.

Başlangıç noktası

a) Robotun başlangıç noktasına göre kaç birim yer değiştirdiğini çıkarma işlemi kullanarak yazınız.

b) Robotun başlangıç noktasına göre kaç birim yer değiştirdiğini toplama işlemi kullanarak yazınız.

c) a ve b sorularının cevaplarında yazdığınız cebirsel ifadelerin denk olduğunu gösteriniz.

[s. 99]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

!

DİKKAT
Rasyonel sayılarda olduğu gibi cebirsel ifadelerde de bir terimden diğer bir terimi çıkarmak
demek; bu terime, çıkarılan terimin ters işaretlisini (toplama işlemine göre tersini) eklemek
demektir. Örneğin b ve – b terimleri toplama işlemine göre birbirinin tersi olduğundan
• Bir terimden “b’yi çıkarmak” o terime “– b’yi eklemek” anlamına gelir: a – b = a + (– b)
Benzer şekilde
• Bir terimden “– b’yi çıkarmak” o terime “b’yi eklemek” anlamına gelir: a – ( – b) = a + (b)

UYGULAYALIM 4
1) Aşağıdaki eşitliklerde boş bırakılan kutucuklara uygun ifadeleri yazınız.
a) 3x – 7 = 3x +

b) –5y –

= –5y + 2

c) 4a +

= 4a – 9

2) Aşağıdaki işlemleri toplama işlemi şeklinde yazınız.
a) 6x − 4y =

b) −3a – 5 =

c) 10a – (– 4b) =

DÜŞÜN-TARTIŞ-AÇIKLA 2
Bir öğretmen ve öğrencileri arasında geçen aşağıdaki konuşmayı inceleyiniz.
Öğretmen

: Bir terzi, elindeki (3x + 2) metre kumaşın (x + 1) metresini kullanmıştır. Terzinin elinde kalan kumaş miktarını temsil eden işlem nedir?

Ada

: Kalan kumaş miktarını temsil eden işlem (3x + 2) – (x + 1)’dir.

Öğretmen

: Evet Ada çok doğru, toplam kumaş miktarından kullanılan kumaş miktarını
çıkararak kalan kısmı buldun. Peki bu çıkarma işlemini nasıl yaparız çocuklar?

Mira

: 3x metre kumaştan x metre kumaşı, 2 metre kumaştan da 1 metre kumaşı
keseriz, elinde kalan kumaş (3x − x) + (2 − 1) = 2x + 1 olur.

Öğretmen

: İbrahim sence Mira haklı mı? Sen soruyu nasıl çözdün?

İbrahim

: Toplam kumaş miktarından (x + 1)’i çıkarmak (–x) ve (–1) eklemek demekti. Bu
sebeple (3x + 2) – (x + 1) işlemini 3x + 2 + (–x) + (–1) şeklinde yazdım. Sonra
benzer terimleri bir araya getirerek topladım ve 3x + (–x) + 2 + (–1) = 2x + 1
buldum.

Buna göre Mira ve İbrahim’in cevaplarının doğru olup olmadığını tartışarak düşüncelerinizi gerekçeleriyle açıklayınız. (5x + 1) – (2x + 3) işleminin sonucunu Mira ve İbrahim’in
yöntemlerini kullanarak bulunuz.

[s. 100]

Cebirsel İfadelerle İşlemler

UYGULAYALIM 5
Bir tuhafiyecide başlangıçta 4x + 3 metre sarı, 2x metre
mavi, 3x metre pembe kurdele vardır. Gün içinde sarı kurdelenin 2x + 1 metresi, mavi kurdelenin x + 1 metresi ve
pembe kurdelenin x − 3 metresi satılmıştır.
Bu tuhafiyecide gün sonunda her bir kurdeleden kaç metre kaldığını bulunuz.

DÜŞÜN-TARTIŞ-AÇIKLA 3
Millî sporcu Ergün, sağlıklı beslenmek ve antrenman performansını artırmak için her bir öğünde aldığı kalori miktarını (kcal) hesaplamaktadır.

Ergün’ün günde iki öğün beslendiği bilindiğine göre aşağıdaki soruları cevaplayınız.
a) Ergün pazartesi ilk öğünde a kcal, ikinci öğünde b kcal; salı ilk öğünde b kcal, ikinci öğünde
a kcal almıştır. Buna göre aşağıdaki tabloyu doldurunuz ve Ergün’ün bu iki günde aldığı
kalori miktarlarının denk olup olmadığını gerekçesiyle açıklayınız.
Günler/Öğünler

1. Öğün

2. Öğün

3. Öğün

Toplam

Pazartesi
Salı

b) Ergün cuma ilk öğünde c + d, ikinci öğünde e; cumartesi ilk öğünde c, ikinci öğünde d + e
kcal almıştır. Buna göre aşağıdaki tabloyu doldurunuz ve Ergün’ün bu iki günde aldığı kalori
miktarlarının denk olup olmadığını gerekçesiyle açıklayınız.
Günler/Öğünler

1. Öğün

2. Öğün

3. Öğün

Toplam

Cuma
Cumartesi

c) Ergün’ün üçüncü öğünlerde kalori almıyor olması günlük toplam kalori miktarını nasıl etkilemiştir? Düşüncenizi gerekçesiyle açıklayınız.
ç) a, b ve c sorularının cevaplarında toplama işleminin hangi işlem özelliklerinin kullanıldığını
arkadaşlarınızla tartışarak ulaştığınız sonuçları açıklayınız.

[s. 101]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

BİLGİ KUTUSU
Cebirsel ifadelerde toplama işleminin değişme, birleşme ve etkisiz eleman özellikleri vardır.
Değişme Özelliği

Birleşme Özelliği

Etkisiz Eleman Özelliği

Bir cebirsel ifadede terimlerin yerleri değiştirildiğinde toplam değişmez.

Bir cebirsel ifadede terimler
farklı şekillerde gruplanarak
toplandığında toplam değişmez.

Bir cebirsel ifade 0 ile toplandığında sonuç cebirsel
ifadenin kendisine eşit
olur.

Örnek:

Örnek:

Örnek:

a+b=b+a

(a + b) + c = a + (b + c)

a+0=a

UYGULAYALIM 6
Aşağıdaki eşitliklerde boş bırakılan kutucuklara uygun terimleri yazınız.
a) 4x +
b)

– 3x + 6y = x + 9y

+ 7m – 5n + 3m = 12m – 5n

c) 9a –

– 4b +

ç) 14k + 9p –

= 5a + 7b

+ 6p = 3k +

DÜŞÜN-TARTIŞ-AÇIKLA 4
Aşağıda kenar uzunlukları farklı üç adet dikdörtgen ile bu dikdörtgenlerin alanlarının hesaplandığı işlemler verilmiştir.
8
2
3y
4
(III)
2,5z
__
(I)
x
(II)
3
Alan:
x � 2 = 2x

Alan:
4
4
__
� 3y = __ � 3 � y = 4y
3
3

Alan:
2,5z � 8 = 2,5 � 8 � z = 20z

İşlemleri inceleyerek soruları cevaplayınız.
a) Cebirsel ifadelerle çarpma işleminin nasıl uygulandığı hakkında arkadaşlarınızla tartışarak
düşüncelerinizi açıklayınız.
b) Dikdörtgenlerin alanlarını bulmak için uygulanan işlem adımlarındaki cebirsel ifadelerin
birbirlerine denk olup olmadıklarını x, y ve z değişkenlerine birer değer vererek inceleyiniz.

c) İşlem adımlarında çarpma işleminin hangi özelliklerinden yararlanıldığını açıklayınız.

[s. 102]

Cebirsel İfadelerle İşlemler

BİLGİ KUTUSU
Bir cebirsel ifade ile bir rasyonel sayının çarpımı yapılırken cebirsel ifadenin katsayısı ile
rasyonel sayı çarpılır ve çarpım sonucu katsayı olarak yazılır. Cebirsel ifadenin değişkeni
sonucun değişkeni olarak aynen yazılır.
Örnek: 2x · 5 = 2 · 5 · x = 10x

KATIL-UYGULA-KEŞFET 3
Aşağıda kenar uzunlukları farklı iki adet dikdörtgen ile bu dikdörtgenlerden birinin çevre
uzunluğunu hesaplamak için uygulanan işlem adımları verilmiştir.
10 br

10 br
3 br

x br

(I)

1. Adım

3 + 3 + 10 + 10

2. Adım

2 � 3 + 2 � 10

3. Adım

2 � (3 +10)

(II)

İşlem adımlarını inceleyerek aşağıdaki soruları cevaplayınız.
a) II numaralı dikdörtgenin çevre uzunluğunu veren işlem adımlarını temsil eden cebirsel
ifadeleri bu dikdörtgenin altındaki boş bırakılan yerlere yazınız.

b) I numaralı dikdörtgenin işlem adımlarında tam sayılardaki işlem özelliklerinden hangisinin
kullanıldığını belirleyiniz ve bu özelliği II numaralı dikdörtgenin işlem adımları üzerinde
inceleyiniz.

c) Cebirsel ifadelerde çarpma işleminin, bu soruda karşınıza çıkan özelliğinden yararlanarak
aşağıdaki boşluklara uygun harfleri yazınız.

a(

+ c) = a � b + a �

[s. 103]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 5
Bir grup arkadaş doğa gezisi için bisiklet kiralamaya
karar vermiştir. Bisikletin 1 saatlik ücreti 100 TL, kaskın
1 saatlik ücreti 50 TL’dir. Kiralanan bisiklet ve kask sağlam şekilde teslim edilirse kiralayan kişiye 25 TL geri
ödeme yapılmaktadır.

Buna göre aşağıdaki soruları cevaplayınız.
a) Kiralama esnasında ödenen ücretin hesaplanmasıyla ilgili aşağıdaki stratejileri inceleyerek bu
stratejilerin farkını açıklayınız. n kişi için ödenecek tutarı temsil eden cebirsel ifadeleri tablolarda uygun yerlere yazınız ve bu ifadelerin denk olup olmadığını arkadaşlarınızla tartışınız.
Strateji 1
Strateji 2
Kişi
Sayısı

Kiralama Esnasında
Ödenen Ücret (TL)

Kişi
Sayısı

Bisiklet
Ücreti (TL)

Kask
Ücreti (TL)

Kiralama Esnasında
Ödenen Ücret (TL)

1

(100 + 50) � 1

1

100 � 1

50 � 1

100 � 1 + 50 � 1

2

(100 + 50) � 2

2

100 � 2

50 � 2

100 � 2 + 50 � 2

3

(100 + 50) � 3

3

100 � 3

50 � 3

100 � 3 + 50 � 3

...

...

...

...

...

...

n

n

b) Bisiklet ve kaskların sağlam teslim edildiğini varsayarak gün sonunda ödenen net ücretle
ilgili aşağıdaki stratejileri inceleyiniz ve bu stratejilerin farkını açıklayınız. n kişi için ödenen
net ücretle ilgili cebirsel ifadeleri tabloda uygun yerlere yazınız. Bu ifadelerin denk olup
olmadığını arkadaşlarınızla tartışınız.
Strateji 1
Kişi
Sayısı

Net Ödenen
Ücret (TL)

Kişi
Sayısı

Kiralama Esnasında
Ödenen Ücret (TL)

Geri Ödenen
Ücret (TL)

Net Ödenen
Ücret (TL)

1

(150 - 25) � 1

1

150 � 1

25 � 1

150 � 1 – 25 � 1

2

(150 - 25) � 2

2

150 � 2

25 � 2

150 � 2 – 25 � 2

3

(150 - 25) � 3

3

150 � 3

25 � 3

150 � 3 – 25 � 3

...

...

...

...

...

...

n

Strateji 2

n

[s. 104]

Cebirsel İfadelerle İşlemler

BİLGİ KUTUSU
Tam sayılarda çarpma işleminin toplama ve çıkarma işlemleri üzerine dağılma özelliği cebirsel ifadelerde de geçerlidir. Parantez içine dağıtılan terim parantez içindeki her bir terimle
ayrı ayrı çarpılır. Ardından bu çarpımlar toplanır veya çıkarılır.
Örnek:
a � (b + c) = a � b + a � c

veya a � (b – c) = a � b – a � c

UYGULAYALIM 7
Aşağıdaki çarpma işlemlerini yapınız.

!

a) 4 (a + 3)

=

b) 7 (k – 4)

=

c) –2 (6 – x)

=

3m
ç) 5 ( ___ – 2)
5
1
d) (4p – 8) � __
2
4
e) – __ (3t – 6)
3

=
=
=

DİKKAT
Cebirsel ifadelerde çıkarma işlemi yapılırken çarpma işleminin dağılma özelliğinden yararlanılabilir.
Örnek:

2x – (x – 1) = 2x – 1(x – 1)
= 2x – 1 � x – 1 � (– 1)
= 2x – x + 1
=x+1

Bu işlemde (x − 1) ifadesinin önündeki
“−” işareti, ifadenin −1 ile çarpılması
anlamına gelir ve −1 katsayısı parantez
içindeki her terimle ayrı ayrı çarpılır.

KATIL-UYGULA-KEŞFET 4
Bir okulun kantinini işleten Ali Bey, kantinde sade,
kakaolu ve muzlu olmak üzere üç çeşit süt satmaktadır
ve sütlerin satış fiyatı 19,50 TL’dir. Ali Bey bir haftada x
adet sade, y adet kakaolu ve z adet muzlu süt satmıştır.
Buna göre aşağıdaki soruları cevaplayınız.
a) Süt satışından elde edilen haftalık toplam kazancı temsil eden cebirsel ifadeyi, her bir süt
çeşidinden elde edilen haftalık kazancı ayrı ayrı bularak oluşturunuz. Oluşturduğunuz ifadeyi çarpma işlemini kullanarak daha sade bir şekilde yazınız.

b) Bu iki cebirsel ifadede değişkenlere farklı değerler vererek bu ifadelerin denk olduğunu
gösteriniz. Bu denkliği çarpma işleminin özelliklerinden yararlanarak açıklayınız.

[s. 105]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

BİLGİ KUTUSU
Birden çok terim içeren cebirsel ifadelerde terimlerin ortak bir çarpanı varsa bu çarpan parantez dışına yazılabilir. Bu işleme ortak çarpan parantezine alma denir.
a � b + a � c = a � (b + c)

UYGULAYALIM 8
Aşağıdaki cebirsel ifadeleri ortak çarpan parantezine alarak çarpma işlemine dönüştürünüz.
1
1
=
a) 4a + 4b
=
c) __ x + __ y
2
2
1
3
=
=
b) – 6m – 12n
ç) __ p – __ r
4
4

KATIL-UYGULA-KEŞFET 5
Çiftçiler suyu boşa harcamadan tarlalarını sulamak
için damla sulama sistemi adı verilen özel bir yöntem
kullanırlar. Damla sulama boruları, suyu doğrudan
bitkinin köküne taşıdığı için suyun buharlaşması veya
toprağın derinliklerinde kaybolması önlenmiş olur.
Bir çiftçi bahçesinde damla sulama sistemi kurmak istemektedir. Bunun için birbirine eşit
uzunlukta iki damla sulama borusu almış ve döşeyeceği yerin ölçülerine uydurmak için her bir
borunun uzunluğunu 15 cm keserek kısaltmaya karar vermiştir.
Kesme işlemleri sonucunda çiftçinin elinde kalan toplam boru uzunluğu ile ilgili aşağıdaki soruları cevaplayınız.
a) Çiftçinin elinde kalan toplam boru uzunluğunu aşağıdaki iki farklı stratejiyi kullanarak önce
çizimle modelleyiniz ardından cebirsel olarak ifade ediniz.
Strateji 1:

Önce her bir borudan 15’er cm kesilir
ardından kesilen iki boru birleştirilir.

Strateji 2:

Önce iki boru birleştirilir ardından
kesme işlemi yapılır.

Çizim
Cebirsel İfade

b) Belirlediğiniz değişkene farklı değerler vererek a seçeneğinde oluşturduğunuz cebirsel
ifadelerin bu değerler için aynı sonucu verip vermediğini inceleyiniz ve ulaştığınız sonucu
gerekçeleriyle açıklayınız.

[s. 106]

Cebirsel İfadelerle İşlemler

!

DİKKAT
Cebirsel ifadelerle işlem yapılırken işlem önceliği kuralları dikkate alınır. Buna göre önce
parantez içindeki işlemler, ardından üslü işlemler, daha sonra soldan sağa doğru çarpma ve
bölme işlemleri, en son ise toplama ve çıkarma işlemleri yapılır.
Örnek: 4 + 3 � (7a – 2a � 3)
4 + 3 � (7a – 6a)
4+3�a
4 + 3a

KATIL-UYGULA-KEŞFET 6
Öğretmeninizin rehberliğinde 4’er kişilik gruplar oluşturunuz. Ardından aşağıda verilen
adımları uygulayınız.
1. Adım

Aşağıdaki cebirsel ifadelerden 4a – 3b'ye denk olmayan cebirsel ifadeyi bulunuz.

2. Adım

Denk olduğunu düşündüğünüz her bir cebirsel ifade için değişkenlere değer vererek denkliği kontrol ediniz.

3. Adım

Ulaştığınız sonuçları sınıf arkadaşlarınızla paylaşınız. Ardından aşağıda verilen öz
değerlendirme ve grup değerlendirme formlarını doldurunuz.

Öz Değerlendirme
Formu

Grup Değerlendirme
Formu

Konu Anlatım Videosu
“Cebirsel İfadelerle
İşlemler”

[s. 107]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

NELER ÖĞRENDİK?
1) Zeynep, telefonunun şarjı %70 iken bir oyun oynamaya başlamıştır. Telefonun şarjı, oyun başladığı andan itibaren her bir dakikada %1,4 azalmıştır.
Telefonun şarjı sabit hızla azaldığına göre Zeynep x süre oyun oynadığında kalan şarj
yüzdesini temsil eden cebirsel ifade ile ilgili tablodaki boşlukları doldurunuz.
Cebirsel İfade

Değişken(ler)

Terim(ler)

Katsayı(lar)

Sabit Terim

2) Aşağıdaki toplama ve çıkarma işlemlerini yapınız.
a) 6a + 3a

=

h) 5x + y – (3x + 2y + x)

=

b) 9m – 4m

=

ı) 2t + 3u – t + 5 – u

=

c) 7x + 2y + x

=

i) (3m + 4n) – (2m + 6 – n)

=

ç) 8p – 5p + q

=

j) 3p + 8 - p + 2p

=

d) 5k – 2k + 3k

=

k) (5a2 – 3a) + (a2 – 4)

=

e) 7y – 3y + 9

=

l) 7x – 4x + 3x2 + x2

=

f) 4m2 + 2m – m2

=

m) 4y2 + 3y – y2 + 2y

=

g) 6x2 – 2x + 3x2

=

=

ğ) 6r – 2s + r – 3s

=

n) 10k2 – 6k + 4 + k2
9b b 3b 4b
o) __ – __ – __ + __
2
3
2
3

=

3) Aşağıdaki piramitlerde yan yana basamaklarda yazan iki cebirsel ifadenin toplamı bu cebirsel
ifadelerin hemen üstündeki basamakta yazan cebirsel ifadeye eşittir.
Buna göre boş basamaklara gelmesi gereken cebirsel ifadeleri bulunuz ve en sade şekilde yazınız.
a)

b)
x – 4y + 5
4a + 3
4a

2x + 5
5a

–2y + x
5

–2y

4) Aşağıdaki eşitliklerden hatalı olanı işaretleyiniz.
A) p − (−6) = p + 6

B) −7k − 5 = −7k + (−5)

C) 8m – 3 = 8m + 3

D) 4 – q = 4 + (−q)

[s. 108]

Cebirsel İfadelerle İşlemler

5) Aşağıdaki eşitliklerde boş bırakılan kutucuklara uygun sayıları veya terimleri yazınız.
) = 2x – 16

c)

� (8k − 12) = −104k + 156

� (3a + 4) = 18a + 24

ç) 5(

+ 7) = 40y +

a) 2(x −
b)

6) Aşağıdaki şekillerde mavi renkle boyalı bölgelerin çevre ve alanlarını temsil eden cebirsel ifadeleri yazınız.
a)

b)

3x + 2y

4
2

2x − y

6k

7

5

2

Çevre:

			Çevre:

Alan :

Alan :

7) Alanı (6x + 21) birimkare ve bir kenar uzunluğu 3 birim olan bir dikdörtgenin çevre uzunluğunu temsil eden cebirsel ifadeyi yazınız.

8) Bir koşu takımındaki öğrencilerin ilk gün 4x + 6 metre, ikinci gün 3x metre, üçüncü gün 2x + 4,5
metre koşmaları planlanmıştır. Üçüncü gün için planlanan koşunun x + 2,5 metrelik kısmı yağmur
nedeniyle yapılamamıştır.
Üç günde koşulan toplam mesafeyi (m) temsil eden cebirsel ifadeyi yazmak için aşağıdaki tabloyu doldurunuz.
İşlemi Temsil Eden Cebirsel İfade

İşlemin Sonucunu Temsil Eden Cebirsel İfade
Toplama ile

Çarpma ile

[s. 109]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DENKLEMLER
Düzen İçinde Matematik
Hatice, eşyalarını düzenli bir biçimde saklayabilmek için ek depolama alanına ihtiyaç duymuştur.
Bu amaçla birbirleriyle özdeş küp şeklinde kutular almıştır. Hatice, bu kutuları yükseklikleri eşit iki
bölmeden oluşan dolabına en uygun şekilde yerleştirebilmek için farklı seçenekler denemiştir.
Hatice’nin, kutuları dolabına yerleştirirken yaptığı denemeler aşağıda verilmiştir.
Buna göre aşağıdaki soruları cevaplayınız.
1) Hatice bir adet kutuyu görseldeki gibi alt bölmeye
yerleştirmiş ve bu şekilde kutunun üst yüzeyi ile
bölmeleri ayıran raf arasında 8 cm boşluk kalmıştır.

8 cm

a) Kutunun ayrıt uzunluğu ile bölmenin yüksekliği arasındaki ilişkiyi açıklayınız. Kutunun ayrıt
uzunluğunu dikkate alarak bölmenin yüksekliğini cebirsel olarak ifade ediniz.

b) Hatice, bölmenin yüksekliğini metre ile 28 cm ölçmüştür. Buna göre bölmenin yüksekliğine
karşılık gelen cebirsel ifade ile ölçüm arasındaki ilişkiyi sembol kullanarak gösteriniz.

2) Hatice beş adet kutuyu dolabın alt bölmesine aralarında
boşluk kalmayacak şekilde yandaki görseldeki gibi yerleştirmiştir.

a) Bir kutunun ayrıt uzunluğu ile kutuların yerleştirildiği bölmenin uzunluğu arasındaki ilişkiyi
açıklayınız. Bir kutunun ayrıt uzunluğunu dikkate alarak kutuların yerleştirildiği bölmenin
uzunluğunu cebirsel olarak ifade ediniz.

b) Hatice kutuların yerleştirildiği bölmenin uzunluğunu metre ile 100 cm ölçmüştür. Buna
göre bölmenin uzunluğuna karşılık gelen cebirsel ifade ile ölçüm arasındaki ilişkiyi sembol
kullanarak gösteriniz.

[s. 110]

Denklemler

3) Hatice, her bir bölmesinin yüksekliği 28 cm olan
dolabın iç hacmini artırmak için bölmeler arasındaki
rafı çıkarmıştır (Rafın kalınlığı ihmal edilecektir.). Rafı
çıkardıktan sonra iki adet kutuyu görseldeki gibi üst
üste yerleştirdiğinde üstteki kutunun üst yüzeyi ile
dolabın üst kısmı arasında 16 cm boşluk kalmıştır.

16 cm

Raf çıkarıldıktan sonra dolabın iç yüksekliği ile üst üste yerleştirilen iki kutunun toplam yüksekliği ve bu kutuların üstünde kalan boşluk arasındaki ilişkiyi açıklayınız. Bu ilişkiyi sembol
kullanarak gösteriniz.

BİLGİ KUTUSU
İçerisinde en az bir bilinmeyen bulunan eşitliklere denklem denir. Örneğin

3a = 18

6 � (b - 4) = –12

2x + 8 = 12

6e + 1 = 5e – 9

15 = b – 20

–1 = 3 � ( –x + 5)

UYGULAYALIM 9
Aşağıdaki ifadeleri inceleyerek denklem olanları işaretleyiniz. Denklem olmayan ifadelerin
neden denklem olmadığını açıklayınız.
a) y + 3 = 6

b) 2x – 10

c) x + (x – 7) = 23

ç) 18 = 21 – 3

d) 2x + 2y

e) –2x – 13 = 0

f) 1 + 2 + 3 = 6

g) 17 = 3m – 1

ğ) –k = 5

h) a = 10

[s. 111]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 6

Mert, yabancı dil öğrenmek amacıyla cep telefonuna
bir uygulama yüklemiştir. Bu uygulamada oluşturduğu plana göre ilk dört gün boyunca her gün öğrendiği kelime sayısı, bir önceki gün öğrendiği kelime
sayısından 3 fazladır.

Dört günün sonunda öğrendiği toplam kelime sayısının 54 olduğu bilindiğine göre aşağıdaki soruları cevaplayınız.
a) Mert’in dört gün boyunca öğrendiği kelime sayıları arasındaki ilişkiyi açıklayınız. Yandaki tabloda Mert’in birinci
gün öğrendiği kelime sayısı “a” ile ifade edildiğine göre diğer günlerde öğrendiği kelime sayılarına karşılık gelecek
cebirsel ifadeleri “a” cinsinden yazınız.

Günler

Kelime Sayısı

1. Gün

a

2. Gün
3. Gün
4. Gün

b) Mert’in dört gün boyunca öğrendiği toplam kelime sayısına karşılık gelen cebirsel ifadeyi
yazınız. Bu cebirsel ifade ile dört gün sonunda öğrendiği toplam kelime sayısını kullanarak
denklemi kurunuz.

c) Mert’in dördüncü gün öğrendiği kelime sayısını “b” ile ifade ediniz ve diğer günlerde öğrendiği kelime sayılarına karşılık gelen cebirsel ifadeleri “b” cinsinden yazınız. Mert'in 4 gün
sonunda öğrendiği toplam kelime sayısının 54 olduğunu ifade eden denklemi kurunuz.

ç) a + 2a + 4a = 210 denklemi ile ifade edilebilecek bir gerçek yaşam durumu yazınız.

[s. 112]

Denklemler

DÜŞÜN-TARTIŞ-AÇIKLA 7

Bir belediye tarafından düzenlenen sağlıklı yaşam
etkinliğinde katılımcılara ücretsiz portakal suyu ikram
edilmiştir. Portakal suları, her biri kendi içinde özdeş
olan büyük ve küçük boy bardaklarda sunulmuştur.

Büyük bardakların hacmi, küçük bardakların hacminin iki katından 100 mL daha azdır. Etkinlik
sonunda 20 küçük bardak ve 12 büyük bardak portakal suyu tüketildiği belirlenmiştir. Küçük
bardaklarla tüketilen toplam portakal suyu miktarı ile büyük bardaklarla tüketilen toplam portakal suyu miktarının eşit olduğu görülmüştür.
Denklemi kurabilmek için aşağıdaki soruları cevaplayınız.
a) Küçük bardağın hacmini “x” ile ifade ederek büyük bardağın hacmine karşılık gelen cebirsel
ifadeyi “x” cinsinden yazınız.

b) Etkinlik boyunca küçük boy bardaklarda tüketilen toplam portakal suyu ile büyük boy bardaklarda tüketilen toplam portakal suyu miktarlarını ifade eden cebirsel ifadeleri yazınız.

c) Gün sonunda küçük boy bardaklarda ikram edilen toplam portakal suyu miktarı ile büyük
boy bardaklarda ikram edilen toplam portakal suyu miktarının birbirine eşit olduğunu gösteren denklemi yazınız.

ç) 3 � ( x + 5) = 4x – 12 denklemine uygun bir problem durumu yazınız.

Bir denklemde eşitliğin her iki tarafında da bilinmeyen bulunabileceğini fark ettiniz mi?

[s. 113]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 10
Aşağıdaki gerçek yaşam durumlarını inceleyiniz. Gerçek yaşam durumlarında kullanılan nicelikleri birbirleri cinsinden ifade ederek örnekteki gibi denklemleri kurunuz.
a) Selin, yürüyüş bandında her gün bir önceki günden 100 metre
fazla yürümüştür. Selin’in 3 gün boyunca toplam 7650 metre
yürüdüğü bilindiğine göre ilk gün yürüdüğü mesafeyi bulmaya
yönelik denklemi kurunuz.
1. Gün

2. Gün

3. Gün

Denklem

x

x + 100

x + 200

x + (x + 100) + (x + 200) = 7650

b) Kars’ta gece sıcaklığı gündüze göre 7 °C azalarak −5 °C olmuştur. Buna
göre gündüz hava sıcaklığını ifade eden denklemi kurunuz.

c) İki gün açık kalan bir sergiye ikinci gün gelen ziyaretçi
sayısı ilk gün gelen ziyaretçi sayısından 40 fazladır.
Sergiyi toplam 1500 kişi ziyaret ettiğine göre ilk gün
ziyaret eden kişi sayısını ifade eden denklemi kurunuz.

ç) Bir kitaplıktaki romanların sayısı hikâye kitaplarının 2 katıdır.
Şiir kitaplarının sayısı ise romanların sayısından 15 eksiktir. Kitaplıkta bu üç tür kitaptan toplam 315 adet vardır. Buna göre
hikâye kitaplarının sayısını ifade eden denklemi kurunuz.

(7x+6) cm

8 cm

x

d) Yanda bir kalemin uzunluğu ile uç uca eklenen üç eş silginin
uzunlukları arasındaki ilişki gösterilmiştir. Kalemin uzunluğu
(7x + 6) cm, bir silginin uzunluğu x cm’dir. Kalemin uzunluğu silgilerin toplam uzunluğundan 8 cm fazla olduğuna göre silginin
uzunluğunu ifade eden denklemi kurunuz.

[s. 114]

Denklemler

DÜŞÜN-TARTIŞ-AÇIKLA 8

Halter, kütlesi diskler yardımıyla artırılabilen bir demir
çubuğun (barın) belirli tekniklerle baş üstüne kaldırıldığı spor dalıdır. Halterde barın iki tarafındaki toplam
kütlelerin birbirine eşit olması gerekir. Bu eşitlik,
güvenli ve kurallara uygun bir kaldırış için önemlidir.
Türk halter tarihinin en önemli sporcularından Naim
Süleymanoğlu azmi, kuvveti ve kırdığı rekorlarla dünya çapında tanınmış bir sporcudur.

(Genel ağdan alınmıştır.)

Aşağıda bazı disklerinin kütleleri verilmiş, bazı disklerin kütleleri ise harflerle gösterilmiştir.

25 kg

a kg

b kg

10 kg

c kg

d kg

1 kg

Aşağıdaki halterler güvenli ve kurallara uygun bir kaldırış için hazırlanmış olduğuna
göre soruları cevaplayarak harflerle gösterilen kütleleri bulunuz.
a) Yanda verilen görseldeki barın sol tarafına bir büyük
mavi ve bir büyük yeşil disk, sağ tarafına üç büyük
yeşil disk takılmıştır. Bu durumu ifade eden denklemi
yazınız.

b) Büyük mavi diskin kütlesini bulmak için farklı çözüm stratejileri geliştiriniz ve geliştirdiğiniz
stratejileri arkadaşlarınızla tartışınız. Yazdığınız denklemde bu stratejilerden birini uygulayarak büyük mavi diskin kütlesini bulunuz. Bulduğunuz sonucu aşağıdaki görselde ilgili
boşluğa yazınız.
: ........

[s. 115]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

c) Yanda verilen görseldeki barın sol tarafına dört
büyük turuncu disk, sağ tarafına üç büyük mavi disk
takılmıştır. Bu durumu ifade eden denklemi yazınız.

ç) Turuncu diskin kütlesini bulmak için farklı çözüm stratejileri geliştiriniz ve geliştirdiğiniz
stratejileri arkadaşlarınızla tartışınız. Yazdığınız denklemde bu stratejilerden birini uygulayarak turuncu diskin kütlesini bulunuz. Bulduğunuz sonucu aşağıdaki görselde ilgili
boşluğa yazınız.
= .......

d) Yanda verilen görseldeki barın sol tarafına üç gri
disk ile bir küçük yeşil disk, sağ tarafına ise bir büyük
turuncu disk ile bir küçük yeşil disk takılmıştır. Bu
durumu ifade eden denklemi yazınız.

e) Gri diskin kütlesini bulmak için farklı çözüm stratejileri geliştiriniz ve geliştirdiğiniz stratejileri arkadaşlarınızla tartışınız. Yazdığınız denklemde bu stratejilerden birini uygulayarak gri
diskin kütlesini bulunuz. Bulduğunuz sonucu aşağıdaki görselde ilgili boşluğa yazınız.
= .......
f) Yanda verilen görseldeki barın sol tarafına iki büyük
yeşil disk ile dört küçük mavi disk; sağ tarafına bir büyük
kırmızı disk, bir küçük mavi disk ve bir küçük yeşil disk
takılmıştır. Bu durumu ifade eden denklemi yazınız.

g) Küçük mavi diskin kütlesini bulmak için farklı çözüm stratejileri geliştiriniz ve geliştirdiğiniz
stratejileri arkadaşlarınızla tartışınız. Yazdığınız denklemde bu stratejilerden birini uygulayarak küçük mavi diskin kütlesini bulunuz. Bulduğunuz sonucu aşağıdaki görselde ilgili
boşluğa yazınız.
= .......

[s. 116]

Denklemler

BİLGİ KUTUSU
• Bir denklemde bilinmeyen değeri bulmak için yapılan işlemlere denklem çözme denir.
• Denklem çözme süreci sonunda elde edilen değere denklemi sağlayan değer denir.
• Bir denklemde bilinmeyenin değerini bulmak için eşitliğin korunumu ilkesine göre eşitliğin
her iki tarafına aynı işlemler uygulanarak bilinmeyen yalnız bırakılır. Eşitliğin korunumu ilkesine göre:
Eşitliğin her iki tarafı aynı sayı ile toplanabilir.
Eşitliğin her iki tarafından aynı sayı çıkarılabilir.
Eşitliğin her iki tarafı aynı sayı ile (0 hariç) çarpılabilir veya aynı sayıya bölünebilir.
x – 15 = 12

4a + 3 = 15

18 – 2y = –20

x – 15 + 15 = 12 + 15

4a + 3 – 3 = 15 – 3

0
x + 0 = 27
x = 27

0
4a + 0 = 12
4a = 12
4
4
a=3

18 – 2y – 18 = –20 – 18
18 – 2y – 18 = –20 – 18
0
–2y –38
=
–2
–2
y = 19

UYGULAYALIM 11
1) Bir sinemada tam bilet ücreti, öğrenci bileti ücretinin üç katından 50 TL eksiktir. Tam bilet ücreti 250 TL olduğuna göre
öğrenci biletinin ücretini bulmaya yönelik denklemi kurunuz
ve kurduğunuz denklemi çözünüz.

MA
SİNE İ
T
BİLE

Öğrenci bileti :
Tam bilet
:
Denklem
:

2) Yanda beş eş kareden oluşan bir şekil verilmiştir. Karelerin bir
kenar uzunluğu x birimdir. Şeklin çevresi 96 birim olduğuna
göre bir karenin kenar uzunluğunu bulmaya yönelik denklemi kurunuz ve kurduğunuz denklemi çözünüz.

[s. 117]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

!

DİKKAT
Denklemlerin çözüm sürecinde, eşitliğin her iki tarafındaki ifadelerin kendi içinde en sade
hâline getirilmesi (varsa dağılma özelliğinin uygulanması ve benzer terimler arasında işlemlerin yapılması) çözüm sürecini daha kolay ve anlaşılır hâle getirir.
Örneğin

2(x + 1) + 3(x – 1) = 34
2x + 2 + 3x –3 = 34
5x – 1 = 34
5x – 1 + 1 = 34 + 1
0
5x = 35
x=7

– (–c + 6) = 12
c - 6 = 12
c – 6 + 6 = 12 + 6
0
c = 18

UYGULAYALIM 12
1) Dikdörtgen şeklindeki bir tablet ekranının kenar uzunluklarından biri, diğerinden 8 cm kısadır. Tablet ekranının çevre
uzunluğu 84 cm olduğuna göre kısa kenarın uzunluğunu
bulmaya yönelik denklemi kurunuz ve çözünüz.

Bir kenar uzunluğu
:
Diğer kenar uzunluğu :
Denklem		 :

2) Bir bahçeye 30 cm uzunluğunda bambular dikilmiş ve bu
bambular 2 yılın sonunda 180 cm olmuştur. Bambular her yıl
bir önceki yıl uzadığı miktarın 2 katı kadar uzadığına göre bir
bambunun ilk yılın sonunda kaç cm uzadığını bulmaya yönelik denklemi kurunuz ve kurduğunuz denklemi çözünüz.

Başlangıç uzunluğu
:
Birinci yıl uzama miktarı :
İkinci yıl uzama miktarı :
Denklem		 :

[s. 118]

Denklemler

UYGULAYALIM 13
Aşağıdaki denklemlerde bilinmeyen değerleri bulunuz.
a) x + 7 = –4

b) 10 = a – 5

c) 4b = 12

ç) –k = 6

d) –20 = –5c

e) 3a = 7

f) 3m – 12 = –18

g) (2b + 1) – (b + 2) = 9

ğ) 1 = 15 + 2m

DÜŞÜN-TARTIŞ-AÇIKLA 9
Ali, kenar uzunluğu (3x+1) cm olan eşkenar üçgen şeklindeki bir
panonun çevresine pembe renkli; kenar uzunluğu x cm olan kare
şeklindeki bir panonun çevresine ise mavi renkli LED şerit döşemiştir.
Mavi LED şeridin toplam uzunluğu 20 cm olduğuna göre pembe LED şeridin toplam
uzunluğunu bulmak için aşağıdaki soruları cevaplayınız.
a) Kare panonun bir kenar uzunluğunu bulunuz. Bulduğunuz değerin doğruluğunu nasıl
kontrol edebileceğinizi arkadaşlarınızla tartışınız ve sonucunuzu kontrol ediniz.

b) Bir önceki soruda bulduğunuz bilinmeyen değerini pembe LED şeridin uzunluğunu bulmak
için nasıl kullanabileceğinizi açıklayınız. Pembe LED şeridin uzunluğunu bulunuz.

Denklemi çözerek bulduğunuz bilinmeyen değerinin her zaman problemin istenen
sonucunu vermediğini fark ettiniz mi?

[s. 119]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 10
İki öğrenci, bir problemin çözümü için kurulan “6x – 12 = 30” denklemini aşağıdaki gibi farklı
adımları takip ederek çözmüştür. Öğrencilerin çözüm stratejilerini inceleyiniz.
1. Öğrencinin Çözümü

2. Öğrencinin Çözümü

6x – 12 = 30

6x –12 = 30 +12

6x – 12 + 12 = 30 + 12
0
6x = 42

6x = 30 + 12
6x = 42
x=7

x=7
Buna göre aşağıdaki soruları cevaplayınız.

a) Öğrenciler denklemi çözerken farklı stratejiler kullanmalarına rağmen aynı sonuca ulaşmışlardır. Bu durumun nedenini arkadaşlarınızla tartışınız ve ulaştığınız sonucu yazınız.

b) Birinci ve ikinci öğrencinin işlemlerini karşılaştırınız. İkinci öğrencinin yaptığı işlemlerin
eşitliğin korunumu ilkesine uygun olup olmadığını açıklayınız.

c) Öğrencilerin çözüm stratejilerini karşılaştırarak hangi stratejinin daha kullanışlı olduğunu
gerekçeleriyle açıklayınız.

!

DİKKAT
Denklemlerin çözümünde, bilinmeyeni yalnız bırakmak için eşitliğin korunumu ilkesi uygulanır. Eşitliğin korunumu ilkesi denklemde yer alan bilinmeyenin yanındaki terimlerin ters
işlemle eşitliğin diğer tarafına aktarılmasıyla aynı anlama gelir. Bu durum, eşitliğin korunumu ilkesinin doğal bir sonucudur ve işlem kolaylığı sağlar.
2x – 7 = 11
2x – 7 = 11 + 7
2x = 18
18
2x = __
2
x=9

[s. 120]

Denklemler

UYGULAYALIM 14
1) Zeynep, cep telefonunun bir günlük ekran süresini kontrol etmiş ve
128 dakikalık toplam ekran süresinin oyun, sosyal ağ uygulamaları ve
video izleme sürelerinden oluştuğunu görmüştür. Video izleme süresi
sosyal ağ uygulamalarında geçirilen sürenin 3 katıdır ve oyun oynadığı
süre video izlediği süreden 5 dakika azdır. Buna göre Zeynep’in sosyal
ağ uygulamalarında geçirdiği süreyi bulmak için denklem kurunuz ve
bu denklemi çözünüz.
Sosyal ağ süresi :
Video süresi
:
Oyun süresi
:
Denklem
:
2) Semiha teyze, aynı ölçülerde iki bebek yeleğini 200 gramlık bir yumak
ipi kullanarak örmüş ve her bir yelek için (x + 15) gram ip kullanmıştır.
Yeleklerin örgüsü bittiğinde 30 gram ip arttığına göre Semiha teyzenin
bir yelekte kaç gram ip kullandığını bulmak için denklem kurunuz ve
bu denklemi çözünüz.
Bir yelek için kullanılan ip miktarı:
İki yelek için kullanılan ip miktarı:
Artan ip miktarı:
Denklem:

UYGULAYALIM 15
Aşağıdaki denklemlerde bilinmeyen değerleri bulunuz.
a) 8x + 8 = –8

b) 6e + 10 = 11

c) a + 3a + 5a = 27

ç) 2(x – 1) = 6

d) 3 � (x – 1) + 2 (x + 1) = 14

e) 17 – (2h – 3) = 26

[s. 121]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 11
(2x - 10) cm

(x + 5) cm

Geleneksel Türk dokuma sanatlarıyla ilgilenen bir tasarımcı, kare şeklindeki bir kilimin
iç kısmına, kenarlarıyla çakışacak şekilde bir
sıra özdeş bereket motifi yerleştirecektir.
Dikdörtgen biçimindeki bu motiflerin kenar uzunlukları (x+5) cm ve (2x−10) cm'dir.
Tasarımcı, motiflerin (x+5) cm'lik kenarlarını kilimin bir kenarı boyunca dizdiğinde 6
motif; (2x−10) cm'lik kenarlarını dizdiğinde
ise 5 motif sığdığını fark etmiştir.

Buna göre bereket motiflerinin kısa ve uzun kenar uzunluklarının kaç cm olduğunu bulmak için aşağıdaki soruları cevaplayınız.
a) Kilimin kenar uzunluğu ile bu kenarlara yerleştirilen motif sayıları arasındaki ilişkiyi açıklayınız. Her bir kenar uzunluğunu gösteren cebirsel ifadeleri yazınız.

b) Yazdığınız cebirsel ifadeler arasındaki ilişkiyi denklem kurarak açıklayınız.

c) Kurduğunuz denklemi çözmek için kullanılabilecek stratejileri arkadaşlarınızla tartışınız.
Seçtiğiniz bir strateji ile denklemi çözünüz ve bulduğunuz bilinmeyen değerini denklemde
yerine yazarak çözümünüzün doğruluğunu kontrol ediniz.

ç) Eşitliğin her iki tarafında bilinmeyen bulunan bir denklem yazınız ve yazdığınız denklemi
çözünüz.

[s. 122]

Denklemler

BİLGİ KUTUSU
Eşitliğin her iki tarafında bilinmeyen bulunan denklemleri çözerken bilinmeyen içeren terimlerin eşitliğin herhangi bir tarafında yalnız bırakılması gerekir. Bu nedenle “bilinmeyen
içeren terimler” eşitliğin bir tarafına, “sabit terimler” ise eşitliğin diğer tarafına aktarılır.
Örneğin
9 + 4x = 24 – x
+x

9 + 4x = 24 – x – 9
4x + x = 24 – 9
5x = 15
5x = 15
5 5
x=3

UYGULAYALIM 16
Bir caddenin iki kenarında farklı peyzaj düzenlemeleri yapılmıştır. Caddenin sağ tarafına ardışık
iki fidan arasındaki mesafe (x + 2) metre olacak
biçimde 16 adet akasya fidanı, sol tarafına ardışık
iki fidan arasındaki mesafe (2x − 2) metre olacak
biçimde 13 adet akçaağaç fidanı dikilmiştir.

Caddenin iki kenarına da baştan sona kadar fidan dikildiğine göre akasya fidanlarının
arasındaki mesafenin kaç metre olduğunu bulunuz. (Fidanların gövde kalınlıkları ihmal
edilecektir.)

UYGULAYALIM 17
Aşağıdaki denklemlerde bilinmeyen değerleri bulunuz.
a) 4x + 6 = 10x

b) y – 5 = 2y – 8

c) 32 + 3x = 12 – 2x

ç) 2 � (2m + 5) = 6m

d) 4 � (a – 3) = 3 � (a + 1)

e) 7x – (x + 9) = x + 1

[s. 123]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 12
Bir öğretmen sınıfta oynatacağı bir oyun için önce 4 öğrenciyi hakem olarak görevlendirmiştir.
Daha sonra kalan öğrencileri iki takıma ayırmıştır.
Her takımda 7 öğrenci olduğuna göre sınıf mevcudunu bulabilmek için aşağıdaki soruları cevaplayınız.
a) Sınıf mevcudu ile bir takımdaki öğrenci sayısı arasında nasıl bir ilişki olduğunu açıklayınız.
Sınıf mevcudunu “k” kabul ederek bir takımdaki öğrenci sayısına karşılık gelen cebirsel ifadeyi ve sınıf mevcudunu bulmayı sağlayan denklemi yazınız.

b) Yazdığınız denklemi çözebilmek için nasıl bir çözüm stratejisi kullanabileceğinizi arkadaşlarınızla tartışınız ve belirlediğiniz strateji ile denklemi çözünüz.

c) Sınıf mevcudu ile takımların öğrenci sayıları arasındaki
ilişkiyi yanda verilen model üzerinde gösteriniz ve sınıf
mevcudunu bulunuz. Denklem çözerek bulduğunuz sonuç
ile model üzerinde elde ettiğiniz sonucu karşılaştırınız.

Sınıf Mevcudu

ç) Denklemi farklı bir çözüm stratejisi kullanarak tekrar çözünüz. Bu stratejilerden hangisinin
daha kullanışlı olduğunu gerekçeler sunarak arkadaşlarınızla tartışınız ve ulaştığınız sonucu
yazınız.

m
d) __ – 4 = 7 denklemine karşılık gelen sözel ifadeyi yazınız.
2
Denklemi çözünüz ve sonucunu yandaki modeli kullanarak
k–4
m
kontrol ediniz. ____ = 7 denkleminin çözümü ile __ – 4 = 7
2
2
denkleminin çözümü arasındaki farklılıkları tartışınız.

Sınıf Mevcudu

[s. 124]

Denklemler

DÜŞÜN-TARTIŞ-AÇIKLA 13
Bir okuldaki öğrenciler 23 Nisan Ulusal Egemenlik ve Çocuk Bayramı için renkleri dışında özdeş
olan dikdörtgen şeklindeki mavi ve yeşil kartonları kullanarak pano hazırlamışlardır. Panonun
etrafını süslemek amacıyla aşağıda verilen görseldeki gibi mavi kartonu üç, yeşil kartonu beş
eş parçaya ayırmışlardır. Elde ettikleri bir parça mavi karton ile bir parça yeşil kartonu aralarında boşluk kalmayacak ve üst üste gelmeyecek şekilde yan yana yerleştirdiklerinde oluşan yeni
parçanın uzunluğu 48 cm olmuştur.

Buna göre kartonların her birinin başlangıçtaki uzunluğunu bulmak için aşağıdaki soruları cevaplayınız.
a) Öğrencilerin elde ettikleri mavi ve yeşil parçaların birer tanesinin uzunluklarına karşılık
gelen cebirsel ifadeleri yazınız.

b) Mavi ve yeşil kartonlardan kesilen birer parçayı soruda ifade edildiği gibi yan yana yerleştirerek bir model oluşturunuz. Bu model üzerinde parçaların ayrı ayrı uzunlukları ile toplam
uzunluğu gösteriniz. Kartonların her birinin başlangıçtaki uzunluğunu bulmaya yönelik
denklemi modelden yararlanarak yazınız.

c) Denklemi çözmek için nasıl bir strateji kullanabileceğinizi arkadaşlarınızla tartışınız ve belirlediğiniz strateji ile denklemi çözünüz.

ç) Bulduğunuz değeri denklemde yerine yazarak cevabınızın doğruluğunu kontrol ediniz.

[s. 125]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

d) Denklemin çözümünde kullanılabilecek aşağıdaki farklı çözüm stratejisini inceleyiniz. Bu
stratejinin kullanışlı olduğu durumları arkadaşlarınızla tartışınız.
Kartonların başlangıçtaki uzunluğunu 15x kabul edelim. Bu durumda
15x
Mavi kartondan kesilen bir parçanın uzunluğu: ___ = 5x
3
15x
Yeşil kartondan kesilen bir parçanın uzunluğu: ___ = 3x
5
Mavi ve yeşil kartonlardan kesilen birer parçanın yan yana yerleştirilmesiyle elde edilen toplam
uzunluk 48 cm olduğuna göre
					3x + 5x = 48
8x = 48
x = 6 olarak bulunur.
Kartonların kesilmeden önceki uzunlukları 15x = 15 � 6 = 90 cm olur.
e) “Turuncu ve sarı renkli özdeş iki kartondan turuncu karton beş eşit, sarı karton üç eşit parçaya ayrılacaktır. Elde edilen sarı parçanın uzunluğu turuncu parçanın uzunluğundan 8 cm
fazla olsaydı kartonların başlangıçtaki uzunlukları kaç cm olurdu?” Probleminin çözümünde
daha önce kullandığınız stratejilerin kullanılıp kullanılamayacağını arkadaşlarınızla tartışınız
ve problemi çözünüz.

İçinde rasyonel ifadeler bulunan denklemlerin çözümünde rasyonel sayılarda öğrendiğiniz işlem bilgilerini kullanmanız gerektiğini fark ettiniz mi?

UYGULAYALIM 18
Şanlıurfa’da bulunan Göbeklitepe Arkeolojik Alanı’na bir
okul tarafından gezi planlanmaktadır. Geziye katılacak
öğrenci grubu, yolcu taşıma kapasiteleri birbirine eşit
olan minibüslerle ulaşım sağlayacaktır.
Öğrenci grubuna 6 öğrenci daha katıldığında 4 minibüs,
öğrenci grubundan 3 öğrenci ayrıldığında ise 3 minibüs
tam dolmaktadır.
Buna göre başlangıçta geziye katılması planlanan öğrenci sayısı kaçtır?

[s. 126]

Denklemler

DÜŞÜN-TARTIŞ-AÇIKLA 14

Bir matematik öğretmeni, İşlemlerle Cebirsel Düşünme ve Değişimler temasına ilişkin 8'er dakikalık
ders anlatım ve 13'er dakikalık soru çözüm videoları
çekerek bu videoları EBA'ya yüklemiştir. Öğretmen,
gün sonunda EBA verilerine baktığında şu bilgileri
görmüştür:
• EBA'ya gün içinde toplam 11 video yüklenmiştir.
• Yüklenen videoların toplam süresi 118 dakikadır.
Buna göre öğretmenin EBA'ya yüklediği soru çözüm videolarının sayısını bulmak için
aşağıdaki soruları cevaplayınız.
a) Ders anlatım videolarının sayısını “a” kabul ederek soru çözüm videolarının sayısını cebirsel
olarak ifade ediniz.

b) Ders anlatım ve soru çözüm videolarının toplam süresini cebirsel olarak ifade ediniz. Yazdığınız cebirsel ifadeler ile toplam video süresi arasındaki ilişkiyi denklem kurarak gösteriniz.

c) Ders anlatım videolarının sayısına bağlı olarak video sürelerinin kaç dakika olacağına ilişkin
örnekler aşağıdaki tabloda gösterilmiştir. Tabloyu inceleyerek örneklerdeki gibi doldurunuz
ve toplam video süresinin 118 dakikaya eşit olduğu "a" değerini bulunuz.
Ders Anlatım Videolarının
Toplam Süresi
8a

Soru Çözüm Videolarının
Toplam Süresi
13 � (11 – a)

Toplam Video Süresi

a=0

8�0=0

13 � (11 – 0) = 143

0 + 143 = 143

a=1

8�1=8

13 � (11 – 1) = 130

8 + 130 = 138

a=2
a=3
a=4
a=5
a=6

[s. 127]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

ç) Kurduğunuz denklemi çözünüz ve ders anlatım videolarının sayısını bulunuz. Bulduğunuz
değeri kullanarak soru çözüm videolarının sayısını belirleyiniz.

d) Aşağıdaki problemde bazı bilgiler verilmemiştir. Bu bilgiler için bırakılan boşlukları problemdeki diğer bilgilerle tutarlı olacak şekilde doldurunuz.
"Otomobil ve motosikletlerin bulunduğu bir otoparkta toplam 20 adet araç vardır. Otomobillerin
her birinin 4, motosikletlerin ise her birinin 2 tekeri olduğuna göre bu otoparktaki toplam tekerlek
’dir. Buna göre otoparktaki
sayısını bulunuz."
sayısı

!

DİKKAT
Toplamları bilinen iki nicelikten biri “x” ile ifade edildiğinde diğer nicelik toplamdan “x” çıkarılarak ifade edilir. Örneğin kütleleri toplamı 72 kilogram olan iki nicelikten birinin kütlesi “x”
kilogram ise diğerinin kütlesi (72 − x) kilogramdır.

UYGULAYALIM 19
1) Bir kargo aracında kütleleri 4 kg ve 10 kg olan toplam 30 paket vardır. Bu paketlerin toplam
kütlesi 180 kg olduğuna göre 4 kg’lık paketlerin sayısını bulunuz.

2) Oyun kartı koleksiyonu yapan Arda'nın kart sayısı, Berk’in kart sayısının 2 katından 5 fazladır.
Her ikisi de koleksiyonlarına 10’ar kart eklediğinde Arda’nın kart sayısı, Berk’in kart sayısından
15 fazla olacaktır. Buna göre Berk’in başlangıçtaki kart sayısını bulunuz.

[s. 128]

Denklemler

DÜŞÜN-TARTIŞ-AÇIKLA 15
Dört kişilik bir arkadaş grubu, farklı zamanlarda farklı restoranlara gitmiş ve gittikleri her restoranda kişi başı ücreti x TL olan aynı yemeği sipariş etmişlerdir. Servis ücretlerinin ve uygulanan
indirimlerin farklı olduğu bu restoranlarda yapılan ödemelere ilişkin bilgiler aşağıdaki görsellerde verilmiştir.

Birinci Restoran
• Gruptaki kişilerin her
biri siparişlerine ek
100 TL servis ücreti
ödemiştir.
• Restoran ödenen
toplam tutardan
200 TL indirim
uygulamıştır.

İkinci Restoran
• Grubun üyeleri
toplam 200 TL servis
ücreti ödemiştir.

Üçüncü Restoran
• Gruptaki kişilerin her
birinin ödeyeceği
tutardan 100 TL indirim yapılmıştır.
• Grubun üyeleri toplamda 250 TL servis
ücreti ödemiştir.

Verilen bilgilere göre aşağıdaki soruları cevaplayınız.
a) Aşağıdaki tabloda yemek ücretinin alabileceği iki farklı değere göre birinci ve ikinci restoranda ödenecek toplam tutarlar belirlenmiştir. Yemek ücretinin alabileceği üç farklı değer
daha belirleyerek tabloda boş bırakılan satırları uygun şekilde doldurunuz.
Yemek Ücreti (TL)

x

Birinci Restoranda Ödenen
Toplam Tutar (TL)

İkinci Restoranda Ödenen
Toplam Tutar (TL)

200

4(200 + 100) – 200 = 1000

4 � 200 + 200 = 1000

300

4(300 + 100) – 200 = 1400

4 � 300 + 200 = 1400

b) Yukarıdaki tabloya göre her bir restoranda ödenen toplam tutarların eşit olup olmadığını
arkadaşlarınızla tartışınız. Bu durumun yemek ücretinin alabileceği her değer için geçerli
olup olmadığını açıklayınız.

c) Birinci ve ikinci restoranlarda ödenecek toplam tutarların eşit olma durumunu ifade eden
denklemi yazınız ve çözünüz. Denklemi çözerken dikkatinizi çeken noktaları açıklayınız.

[s. 129]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

ç) Aşağıdaki tabloda yemek ücretinin alabileceği iki farklı değere göre ikinci ve üçüncü restoranda ödenecek toplam tutarlar belirlenmiştir. Yemek ücretinin alabileceği üç farklı değer
daha belirleyerek tabloda boş bırakılan satırları uygun şekilde doldurunuz.
Yemek Ücreti (TL)

x

İkinci Restoranda Ödenen
Toplam Tutar (TL)

Üçüncü Restoranda Ödenen
Toplam Tutar (TL)

200

4 � 200 + 200 = 1000

4(200 – 100) + 250 = 650

300

4 � 300 + 200 = 1400

4(300 – 100) + 250 = 1050

d) Yukarıdaki tabloya göre her bir restoranda ödenen toplam tutarların eşit olup olmadığını
arkadaşlarınızla tartışınız. Bu durumun yemek ücretinin alabileceği her değer için geçerli
olup olmadığını açıklayınız.

e) İkinci ve üçüncü restoranlarda ödenecek toplam tutarların eşit olma durumunu ifade eden
denklemi yazınız ve çözünüz. Denklemi çözerken dikkatinizi çeken noktaları açıklayınız.

f) İkinci ve üçüncü restoranda ödenen toplam tutarlar için kurulan denklemin çözümünü tek
bir değerin sağlaması için üçüncü restoranda ödenen toplam tutarda nasıl bir değişiklik
yapılması gerektiğini tartışınız.

Denklemlerin çözümünün değişkenin alabileceği tek bir değer için doğru olabileceği
gibi bazı durumlarda değişkenin alabileceği her değer için doğru olabildiğini, bazı
durumlarda ise hiçbir değer için doğru olamayacağını fark ettiniz mi?

[s. 130]

Eşitsizlikler

EŞİTSİZLİKLER
_______________
Saniyelerle Yarış

Yüzme yarışları ve antrenmanları belirli ölçülere sahip
olimpik ve yarı olimpik havuzlarda yapılır. Bu havuzlarda sporcuların performansları aynı mesafeyi kaç
saniyede tamamladıklarına göre değerlendirilir.

Yarı olimpik bir yüzme havuzunda yapılan antrenmanda Kerem ve arkadaşları aynı mesafeyi
yüzerek performanslarını karşılaştırmıştır. Kerem, parkuru 48 saniyede tamamlayarak antrenmanı birinci olarak bitirmiştir.
Buna göre aşağıdaki soruları cevaplayınız.
a) Selin’in antrenmanı ikinci olarak tamamlayabilmesi için parkuru tamamlama süresinin alabileceği değerlerin neler olabileceğini arkadaşlarınızla tartışınız.

b) Selin’in parkuru tamamlama süresinin alabileceği üç farklı rasyonel sayı yazınız. Bu rasyonel
sayıları 48 ile "<" ve ">" sembollerini kullanarak karşılaştırınız.

c) Selin’in parkuru ikinci olarak tamamladığı ve parkuru tamamlama süresinin x ile ifade
edildiği bilindiğine göre x ‘in alabileceği değerleri gösteren ifadeyi "<" ve ">" sembollerini
kullanarak ifade ediniz.

ç) Selin’den sonra parkuru 53 saniyede tamamlayan Can, antrenmanda üçüncü olmuştur.
Buna göre Kerem ve Can’ın parkuru bitirme sürelerini dikkate alarak Selin’in parkuru bitirme süresi için üç farklı rasyonel sayı yazınız. Yazdığınız değerleri “<” ve “>” sembollerini
kullanarak karşılaştırınız.

d) Kerem, Selin ve Can’ın parkuru bitirme süreleri arasındaki ilişkiyi “>” ve “<” sembollerini
kullanarak iki ayrı sıralama şeklinde ifade ediniz.

[s. 131]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 16

Bir ortaokul öğrencisinin takdir veya teşekkür belgesi alabilmesi için haftalık ders saatlerine göre belirlenen ağırlıklı dönem sonu not ortalaması esas alınır. Bu ortalama 100
tam puan üzerinden hesaplanır. Bu hesaplama sonucunda tüm derslerden başarılı olan
öğrencilerden
• Dönem sonu not ortalaması 85 ve üzeri olan öğrenciler takdir belgesi,
• Dönem sonu not ortalaması en az 70 ve üzeri olup 85’in altında olan öğrenciler teşekkür
belgesi almaya hak kazanır.
Verilen bilgilere göre aşağıdaki soruları cevaplayınız.
a) Tüm derslerden başarılı olan Ceyda’nın dönem sonu not ortalaması 92,4; Nisan’ın 85; Akın’ın
ise 82,2’dir. Buna göre takdir belgesi almaya hak kazanan ve kazanamayan öğrencileri gerekçeleriyle birlikte açıklayınız.

b) Takdir belgesi almaya hak kazanan bir öğrencinin dönem sonu not ortalamasının alabileceği ve alamayacağı üçer farklı rasyonel sayı değeri yazınız.

c) Takdir belgesi almaya hak kazanan bir öğrencinin dönem sonu not ortalaması x kabul
edildiğine göre bu durumu ifade etmek için ">" veya "=" sembollerinden sadece birini kullanmanın yeterli olup olmayacağını tartışınız. Her iki sembolün anlamını da içeren tek bir
sembol kullanmak mümkün müdür? Tartışma sonucunuza göre x’in alabileceği değerleri
uygun bir sembolle gösteriniz.

ç) Tüm derslerden başarılı olan Tuna’nın dönem sonu not ortalaması 73,5; Meriç’in 69,7; Giray’ın ise
70’tir. Buna göre teşekkür belgesi almaya hak kazanan ve kazanamayan öğrencileri gerekçeleriyle birlikte açıklayınız.

[s. 132]

Eşitsizlikler

d) Teşekkür belgesi almaya hak kazanan bir öğrencinin dönem sonu not ortalamasının alabileceği ve alamayacağı üçer farklı rasyonel sayı değeri yazınız.

e) Teşekkür belgesi almaya hak kazanan bir öğrencinin dönem sonu not ortalaması y kabul
edildiğine göre y’nin alabileceği değerleri sembol kullanarak gösteriniz.

BİLGİ KUTUSU
İçinde “< , > , ≤ , ≥” sembollerinden en az birini bulunduran ifadeler eşitsizlik olarak adlandırılır.
< : küçüktür

> : büyüktür

≤ : küçük veya eşittir

≥ : büyük veya eşittir

Örneğin b < 7 eşitsizliği b’nin 7’den küçük olduğu,
b > 7 eşitsizliği b’nin 7’den büyük olduğu,
b ≤ 7 eşitsizliği b’nin 7’ye eşit olabileceği veya 7’den küçük olabileceği,
b ≥ 7 eşitsizliği b’nin 7’ye eşit olabileceği veya 7’den büyük olabileceği anlamına gelir.

UYGULAYALIM 20
Aşağıdaki gerçek yaşam durumlarına karşılık gelen eşitsizlikleri yazınız.
Gerçek Yaşam Durumu

Eşitsizlik

a) Sinema salonunda bir seansta satılan bilet sayısı 250’den fazla olduğuna göre
satılan bilet sayısı
b) Bir dağın zirvesinin deniz seviyesine göre yüksekliği 5 km’den küçük olduğuna
göre dağın yüksekliği
c) Bir sosyal medya platformunda canlı yayın açabilmek için kullanıcının en az 1000
takipçisinin olması gerektiğine göre takipçi sayısı
ç) Karayolları yönetmeliğine göre şehir içi tünellerde araçların hızı en fazla 70 km/sa
olması gerektiğine göre hız
d) Van’ın ocak ayındaki sıcaklık değerleri -12 °C ile 4 °C arasında değiştiğine göre
ocak ayındaki sıcaklık değer aralığı

[s. 133]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 21
1) Aşağıdaki eşitsizliklere karşılık gelen gerçek yaşam durumları yazınız.
Eşitsizlik

Gerçek Yaşam Durumu

a) a > 35
b) y < 22
c) x ≥ 800
ç) b ≤ 6
d) 2 ≤ p ≤ 10

2) Aşağıdaki cümlelerden ”x ≤ 630” eşitsizliğini ifade edenleri “

” ile işaretleyiniz.

Asansörde taşınan toplam yük 630 kilogram veya daha az olmalıdır.
Bir asansörün güvenli şekilde çalışması için taşıdığı yük 630 kilogramı geçmemelidir.
Bir asansörün güvenli şekilde çalışabilmesi için taşıdığı yük 630 kilogramdan az olmalıdır.
Asansörün taşıma kapasitesi en fazla 630 kilogram olarak belirlenmiştir.
Asansörün taşıyabileceği toplam yük 630 kilogramdan fazla değildir.
Asansörün taşıdığı toplam yük en az 630 kilogramdır.
Güvenli kullanım için asansör yükü 630 kilogramın üzerinde olamaz.
Asansörün toplam taşıma kapasitesi 630 kilograma eşit veya daha büyüktür.
3) Aşağıdaki cümlelerden ”x ≥18” eşitsizliğini ifade edenleri “

” ile işaretleyiniz.

Ülkemizde oy kullanma yaşı en az 18’dir.
Ülkemizde oy kullanmak için belirlenen yaş sınırı 18’dir.
Ülkemizde oy kullanmak için en fazla 18 yaşında olmak gerekir.
Ülkemizde 18 yaşından büyükler oy kullanabilir.
Ülkemizde oy kullanma yaşı 18’den fazla değildir.
Ülkemizde oy kullanabilmek için en az 18 yaşında olmak gerekir.
Ülkemizde oy kullanma yaşı 18’den az değildir.
Ülkemizde 18 yaş ve üzeri kişiler oy kullanabilir.

[s. 134]

Eşitsizlikler

DÜŞÜN-TARTIŞ-AÇIKLA 17
Yenilenebilir enerji, doğal kaynaklardan elde edilen ve
sürekli olarak kendini yenileyebilen enerjidir. Türkiye,
coğrafi ve jeolojik özellikleri sayesinde yenilenebilir
enerji üretimi açısından yüksek bir potansiyele sahiptir. Ülkemizde toplam elektrik enerjisinin yaklaşık
%65’i yenilenebilir enerji kaynaklarından sağlanmaktadır.
(Genel ağdan alınmıştır.)
Bir ilçede günlük tüketilen enerji miktarı 1500 MW (megawatt) olarak ölçülmüştür. Bu ilçede
yenilenebilir enerji kaynaklarından elde edilen enerjinin, günlük tüketimin en az %40’ını karşılaması amaçlanmaktadır.
Yenilenebilir enerji kaynaklarından elde edilen günlük enerji miktarı “a” ile ifade edildiğine göre aşağıdaki soruları cevaplayınız.
a) İlçede günlük tüketilen enerji miktarının en az %40’ının yenilenebilir enerji kaynaklarından
karşılanmasını ifade eden eşitsizliği yazınız. Üretilmesi gereken yenilenebilir enerji miktarının günlük en az kaç MW olduğunu bulunuz.

b) İlçede üretilmesi gereken yenilenebilir enerji miktarını dikkate alarak amacı karşılayan ve
karşılamayan üçer farklı değer yazınız.

c) Şehirlerin enerji tüketiminin sürdürülebilir olması için hangi sistemlerin kullanılabileceğini
ve tüketimi azaltmak için neler yapılabileceğini arkadaşlarınızla tartışınız. Sürdürülebilirlikle
ilgili sorunlara yönelik çözüm önerilerinizi açıklayınız.

ç) Temiz enerji kaynaklarının kullanımının önemini açıklayınız ve gerçek yaşamda enerji tasarrufu sağlamak için uygulayabileceğiniz planları arkadaşlarınız ile tartışınız.

[s. 135]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 18

Sağlıklı bir bireyin bir öğünde aldığı toplam
kalori miktarının 700 kaloriyi geçmemesi
önerilmektedir. Bir üniversitenin yemekhanesinde hazırlanan yemeklerin 1 porsiyonu için
hesaplanan kalori değerleri yemekhanenin
panosunda duyurulmaktadır. Yemekhanede
sunulan bazı yiyeceklerin 1 porsiyondaki
kalori değerleri yanda verilmiştir.

Mercimek Çorbası: 160 kalori
Ezogelin Çorbası: 180 kalori
Taze fasulye: 200 kalori
Bulgur pilavı: 290 kalori
Yoğurt: 120 kalori

Tahin helvası: 300 kalori

Yemekhanede verilen 1 dilim ekmeğin kalori değeri "x" kabul edildiğine göre aşağıdaki
soruları cevaplayınız.
a) Seval bir porsiyon ezogelin çorbası, bir porsiyon bulgur pilavı ve bir dilim ekmek yemiştir.
Seval’in bu öğünde tükettiği besinlerden aldığı toplam kalori miktarının 700 kaloriden az
olduğu bilindiğine göre bir dilim ekmeğin kalori miktarını ifade eden eşitsizliği yazınız.

b) Orhan bir porsiyon taze fasulye ve 3 dilim ekmek yemiştir. Orhan’ın bu öğünde tükettiği
besinlerden aldığı toplam kalori miktarının 700 kaloriyi geçmediği bilindiğine göre bir dilim
ekmeğin kalori miktarını ifade eden eşitsizliği yazınız.

c) Bekir bir porsiyon mercimek çorbası, taze fasulye, tahin helvası ve bir dilim ekmek yemiştir.
Bekir’in bu öğünde tükettiği besinlerden aldığı toplam kalori miktarı 700 kaloriden fazla
olduğuna göre bir dilim ekmeğin kalori miktarını ifade eden eşitsizliği yazınız.

ç) İki dilim ekmek ve bir porsiyon bulgur pilavı yiyen Gülhan’ın aldığı toplam kalori, üç dilim
ekmek ve bir porsiyon taze fasulye yiyen İsmail’in aldığı toplam kaloriden daha azdır. Bu
durumu ifade eden eşitsizliği yazınız.

[s. 136]

Eşitsizlikler

UYGULAYALIM 22
1) Bir sporcunun günlük tüketmesi gereken su miktarı en az 2,5
litredir. Sabahtan 1,5 litre su tüketen bu sporcunun gün içinde
tüketmesi gereken su miktarını ifade eden eşitsizliği yazınız.

2) Öznur, fiyatları birbirine eşit 12 adet kitaptan oluşan bir serideki kitapların tamamını almak istemektedir ve bu alışveriş için 1500 TL biriktirmiştir. Öznur’un parası bu kitapların tamamını satın almaya yettiğine
göre bir kitabın ücretini ifade eden eşitsizliği yazınız.

3) Bir restoranın toplam kapasitesi 120 kişidir. Bu restoranda
45 kişinin yemek yediği sırada her birinde x kişi bulunan
6 grup restorana gelmiştir. Son durumda restoranın tam
dolmadığı bilindiğine göre gruplardaki kişi sayısını ifade
eden eşitsizliği yazınız.

4) Bir bahçede bulunan çınar ağacı dikildiğinde 30 cm
uzunluğundadır ve her ay 5 cm uzamaktadır. Kavak
ağacı ise dikildiğinde 20 cm uzunluğundadır ve her ay
7 cm uzamaktadır. Kavak ağacının boyunun çınar ağacının boyundan uzun olması için aradan geçen ay sayısını
ifade eden eşitsizliği yazınız.

[s. 137]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 19
Bir bilgisayar programı iki sayıyı karşılaştırmak için
oluşturulmuştur. Program, başlangıçta verilen eşitsizliğin her iki tarafına aynı komutu uygulamakta ve
elde edilen yeni değerleri tekrar karşılaştırmaktadır.
Bu programda kullanılan komutlar aşağıdaki gibidir.

TOPLA n

͢ Her iki sayıya n ekler.

ÇARP n

͢ Her iki sayıyı n ile çarpar. (n ≠ 0)

ÇIKAR n

͢ Her iki sayıdan n çıkarır.

BÖL n

͢ Her iki sayıyı n’ye böler. (n ≠ 0)

Program başlangıçta “−6 < 6” ve “18 > 12” karşılaştırmalarını yapmıştır. Buna göre aşağıdaki
tabloda yer alan komutları sırasıyla uygulayınız. Komutlar uygulandıktan sonra elde edilen karşılaştırmaların doğruluk durumlarını (Doğru/Yanlış) belirleyerek tabloyu örnekte gösterildiği
gibi doldurunuz.

KOMUT

-6 < 6

18 > 12

Komutlardan Sonra
Karşılaştırmanın
Doğruluğu

TOPLA 7

−6 + 7 < 6 + 7
1 < 13

18 + 7 > 12 + 7
25 > 19

Doğru

TOPLA (-3)

ÇIKAR 5

ÇIKAR (-2)

ÇARP 4

ÇARP (-1)

BÖL 2

BÖL (-3)

[s. 138]

Eşitsizlikler

Tabloya göre aşağıdaki soruları cevaplayınız.
a) Komutlar uygulandıktan sonra elde edilen karşılaştırmalardan doğru olanları belirleyiniz.
Bu komutlarda uygulanan işlemleri ve işlemlerde kullanılan sayıların özelliklerini açıklayınız.

b) Komutlar uygulandıktan sonra elde edilen karşılaştırmalardan yanlış olanları belirleyiniz. Bu
komutlarda uygulanan işlemleri ve işlemlerde kullanılan sayıların özelliklerini açıklayınız.

c) Komutlar uygulandıktan sonra yanlış olarak belirlenen karşılaştırmaların doğru olabilmesi
için eşitsizlik sembollerinde (<, >) nasıl bir değişiklik yapılması gerektiğini arkadaşlarınız ile
tartışınız. Bu duruma ilişkin bir çıkarım yazınız.

ç) Aşağıdaki ifadede boş bırakılan yerleri yazdığınız çıkarıma uygun bir şekilde tamamlayınız.
“Bir eşitsizliğin her iki tarafını negatif bir sayı ile çarparken veya negatif bir sayıya bölerken eşitsizliğin doğru kalması için eşitsizlik sembolünün

gerekir.”

d) Seçtiğiniz iki rasyonel sayıyı karşılaştırarak bir eşitsizlik yazınız. Yazdığınız eşitsizliklerin her
iki tarafını aynı negatif sayıyla çarpınız veya aynı negatif sayıya bölünüz. Elde edilen ifadelerin doğru olabilmesi için eşitsizlik sembolünü uygun şekilde değiştiriniz.

"Eşitsizliklerin her iki tarafı aynı negatif sayı ile çarpıldığında veya aynı negatif sayıya
bölündüğünde eşitsizliğin yön değiştirdiğini fark ettiniz mi?"

[s. 139]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 20

Ramazan Bayramı boyunca büyüklerinden aldıkları
harçlıkları biriktiren Ela, Gizem ve Miraç isimli üç
kardeş bayram sonrası bu paraları harcamak için
birlikte bir alışveriş merkezine gitmişlerdir. Biriktirdikleri harçlık miktarı birbirinden farklı olan kardeşler
alışveriş merkezinden farklı ürünler satın almışlardır.
Kardeşlerin aldıkları ürünler ve bu ürünlerin fiyatları
aşağıda verilmiştir.

ÖZEL
SAYI

YENİ HİKAYE

HAFTALIK EĞLEN

SAYI 1

HER CUMA
SATIŞTA!!

AN!!

M
ÇİZGİ RO

POSTER HEDİYELİ

Telefon
Kılıfı
250 TL

Ekran
Koruyucu
220 TL

Kalem
x TL

Çizgi
Roman
y TL

Tangram

Tişört

Bileklik

380 TL

z TL

150 TL

Buna göre aşağıdaki soruları cevaplayınız.
a) Ela bayramda biriktirdiği 800 TL ile alışveriş merkezinden bir tangram seti, bir bileklik ve
bir adet kalem satın almıştır. Ela’nın bu ürünleri almak için biriktirdiği para yeterli olmuş ve
harcamadan sonra bir miktar parası artmıştır. Bu durumu ifade eden eşitsizliği yazınız.

b) Yazdığınız eşitsizliği nasıl çözebileceğinizi arkadaşlarınız ile tartışınız. Bir adet kalemin fiyatının alabileceği üç farklı değer yazınız.

c) Gizem, bayramda biriktirdiği 960 TL ile alışveriş merkezinden üç adet çizgi roman satın
almak istemiş ancak biriktirdiği para yetmemiştir. Bu durumu ifade eden eşitsizliği yazınız.

[s. 140]

Eşitsizlikler

ç) Yazdığınız eşitsizliği nasıl çözebileceğinizi arkadaşlarınız ile tartışınız. Bir çizgi romanın fiyatının alabileceği üç farklı değer yazınız.

d) Miraç bayramda biriktirdiği 1400 TL ile alışveriş merkezinden bir adet telefon kılıfı, bir adet
ekran koruyucu ve iki adet tişört satın almıştır. Miraç’ın biriktirdiği para satın aldığı bu ürünlerin toplam tutarını karşılamaya yettiğine göre durumu ifade eden eşitsizliği yazınız.

e) Yazdığınız eşitsizliği nasıl çözebileceğinizi arkadaşlarınız ile tartışınız. Bir adet tişörtün fiyatının alabileceği en büyük değerin kaç TL olduğunu bulunuz.

f) Ela ve Miraç, fiyatı a TL olan bir satranç takımını satın almış ve ücreti eşit olarak paylaşmıştır.
Her birinin ödediği tutar 175 TL’den fazladır. Satranç takımının fiyatı doğal sayı olduğuna
göre a’nın alabileceği en küçük değeri bulunuz.

BİLGİ KUTUSU
Bir eşitsizlikte değişkenin alabileceği değerleri bulmak için eşitsizliğin her iki tarafına aynı işlemler
uygulanarak değişken yalnız bırakılır.
• Eşitsizliğin her iki tarafına aynı sayı eklenir veya her iki tarafından aynı sayı çıkarılırsa eşitsizliğin
yönü değişmez. Benzer şekilde eşitsizliğin her iki tarafına aynı cebirsel ifade eklenir veya her iki
tarafından aynı cebirsel ifade çıkarılırsa eşitsizliğin yönü değişmez.
• Eşitsizliğin her iki tarafı aynı pozitif sayı ile çarpılır veya aynı pozitif sayıya bölünürse eşitsizliğin
yönü aynı kalır.
• Eşitsizliğin her iki tarafı aynı negatif sayı ile çarpılır veya aynı negatif sayıya bölünürse eşitsizliğin
yönü ters çevrilir.
2x + 3 < 15
5 – 3x ≥ 14
2x + 3 – 3 < 15 – 3
5 – 3x – 5 ≥ 14 – 5
2x < 12
– 3x ≥ 9
2x
<
12
– __
3x ≥__
9
__ __
2 2
-3 -3
x<6
x ≤ –3

[s. 141]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 23
1) Bir online alışveriş uygulaması 500 TL ve üzeri alışverişlerde
kargo ücreti almamaktadır. Sepetinde 305 TL tutarında bir tişört
bulunan Sanem’in kargo ücreti ödememek için tanesi 65 TL olan
çoraplardan en az kaç tane alması gerektiğini bulunuz.
SATIN AL

2) Bir hastanede görev yapan dört teknisyenin kütleleri sırasıyla 70
kg, 65 kg, 60 kg ve 55 kg’dır. Bu teknisyenler eşit kütleli üç cihazı
asansörle üst kata tek seferde taşıyabilmektedir. Asansörün taşıma kapasitesi 690 kg olduğuna göre her bir cihazın kütlesinin
alabileceği en büyük doğal sayı değerini kilogram cinsinden
bulunuz.

UYGULAYALIM 24
Aşağıda verilen eşitsizlikleri çözünüz ve değişkenlerin alabileceği değerleri gösteren ifadeleri
bulunuz.

a) x + 4 < 15

b) y – 6 ≤ 10

c) m + 9 ≥ 3

ç) 14 > 2k

d) –x < 5

e) 2x ≥ 8

f) __ > 4

a
3

g) – __ > 3

x
4

ğ) __ > 8

h) 4c + 6 > 2

ı) 6 – 2x > 0

i) –4(x – 1) < 8

2x
3

[s. 142]

Eşitsizlikler

DÜŞÜN-TARTIŞ-AÇIKLA 21
Bir alışveriş merkezinde aynı marka kablosuz
kulaklığı satan iki teknoloji mağazası arasında
fiyat rekabeti vardır. Birinci mağaza kulaklığı
(3x+40) TL’ye alıp (5x−20) TL’ye satarken ikinci
mağaza aynı ürünü (4x+60) TL’ye alıp (6x−100)
TL’ye satmaktadır.

Buna göre aşağıdaki soruları cevaplayınız.
a) Birinci mağazanın kablosuz kulaklık satışından kâr ettiği bilinmektedir. Bu durumu ifade
eden eşitsizliği yazınız ve denklemleri çözerken öğrendiğiniz stratejileri kullanarak eşitsizliği çözünüz.

b) İkinci mağazanın kablosuz kulaklık satışından zarar ettiği bilinmektedir. Bu durumu ifade
eden eşitsizliği yazınız ve denklemleri çözerken öğrendiğiniz stratejileri kullanarak eşitsizliği çözünüz.

c) Eşitsizliklerin çözümlerinden elde ettiğiniz sonuçlara göre x’in alabileceği değerleri gösteren eşitsizliği yazınız.

ç) x’in alabileceği değerleri ifade eden eşitsizlikten yararlanarak birinci mağazada satılan kulaklığın satış fiyatının alabileceği değerleri gösteren eşitsizliği yazınız.

[s. 143]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 25
Bir mutfak gereçleri mağazasında satılan ve iç içe geçebilen iki farklı
boy saklama kabının genişlikleri aşağıda verilmiştir:
• Büyük Boy Kap : (7x − 12) cm
• Küçük Boy Kap : (2x + 10) cm
Her iki kabın genişliği de birer doğal sayı olduğuna göre x'in alabileceği
en küçük tam sayı değeri kaçtır?

!

DİKKAT
Eşitsizlik çözümünde değişken içeren benzer terimlerin eşitsizliğin sol veya sağ tarafında bir
araya getirilmesi değişkenin alacağı değerleri değiştirmez.
Aşağıda aynı eşitsizliğin farklı iki çözümü gösterilmiştir. Bu çözümlerden birinde değişken
içeren benzer terimler eşitsizlik sembolünün sol tarafında; diğerinde ise sağ tarafında bir
araya getirilmiştir. Her iki durumda da eşitsizliğin çözümü aynı ifadeye karşılık gelmektedir.
3 – x < 3x + 15
–x – 3x < 15 – 3
–4x < 12
–4x
12
__ < __
-4 -4
x > –3

3 – x < 3x + 15
3 – 15 < 3x + x
–12 < 4x
–12
4x
__ < __
4
4
–3 < x

UYGULAYALIM 26
Aşağıda verilen eşitsizlikleri çözerek değişkenin alabileceği değerleri gösteren ifadeleri bulunuz.
a) 3x + 2 < 5x + 10

x
2

d) __ + 3 < x – 1

b) 6x + 2 ≥ 4x – 6

c) 7x + 1 > 2x – 9

ç) 3x – 4 ≤ x – 10

e) x + 7 > 4x + 1

f) 5x + 4 ≥ 3x – 8

g) 2x – 5 ≥ 6x + 3

[s. 144]

Eşitsizlikler

DÜŞÜN-TARTIŞ-AÇIKLA 22
Sağlıklı bir yaşam için düzenli spor yapmaya karar veren Turan evine yakın üç farklı spor salonunun ödeme planlarını incelemiştir. Spor salonlarına ait ödeme planlarını gösteren afişler
aşağıda verilmiştir.
Dinamik Spor Salonu
Dinç Yaşam Spor Salonu

Güç Park Spor Salonu

• Kayıt sırasında 5000 TL
sabit üyelik ücreti
• Devam edilen her ay için
2000 TL aidat

• Kayıt sırasında sabit
ücret yok
• Devam edilen her ay için
3000 TL aidat

• Kayıt sırasında 3500 TL
sabit üyelik ücreti
• Devam edilen her ay için
2000 TL aidat
Kampanya:
Arkadaşını Getir,
Kayıt Ücreti Bizden!

Turan’ın herhangi bir spor salonuna kayıt yaptırmayı planladığı ay sayısı x olmak üzere
aşağıdaki soruları cevaplayınız.
a) Turan, Dinç Yaşam Spor Salonunun Güç Park Spor Salonuna göre daha ekonomik olacağını
düşünmektedir. Turan’ın bu düşüncesini ifade eden eşitsizliği yazınız ve bu eşitsizliği çözünüz. Elde ettiğiniz sonucu yorumlayarak Turan’ın düşüncesinin hangi durumlarda doğru
olduğunu açıklayınız.

b) Turan, Dinamik Spor Salonuna bir arkadaşıyla kayıt yaptırırsa Güç Park Spor Salonuna göre
daha az ödeme yapacağını düşünmektedir. Turan’ın bu düşüncesini ifade eden eşitsizliği
yazınız ve bu eşitsizliği çözünüz. Elde ettiğiniz sonucu yorumlayarak Turan’ın düşüncesinin
doğru olup olmadığını değerlendiriniz.

c) Turan, Dinç Yaşam Spor Salonu’nun Dinamik Spor Salonu’na göre daha ekonomik olacağını düşünmektedir. Turan’ın bu düşüncesini ifade eden eşitsizliği yazınız ve bu eşitsizliği
çözünüz. Elde ettiğiniz sonucu yorumlayarak Turan’ın düşüncesinin doğru olup olmadığını
değerlendiriniz.

ç) Eşitsizliklerin geçerlilik durumlarını (değişkenin alacağı her değer için doğru olduğu, bir
veya bazı değerleri için doğru olduğu ya da hiçbir değer için doğru olmadığı) eşitsizlikleri
çözdükten sonra elde ettiğiniz sonuçlardan yola çıkarak yorumlayınız.

[s. 145]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

PROBLEM
Cansu, sütlü kahvesine kahve ve sütü dengeli bir
şekilde eklemek istediği için önce bardağın çeyreği
kadar kahve koymuş sonra üzerine 18 mL süt eklemiştir. Böylece yarım bardaktan fazla sütlü kahve
hazırlamıştır. Kahve miktarının mililitre cinsinden
tam sayı olduğu ve bardağın hacminin (4x) mL
olduğu bilindiğine göre bardağın hacminin alabileceği en büyük tam sayı değeri nedir?
Problemi çözebilmek için aşağıdaki soruları cevaplayınız.
a) Problemdeki nicelikleri belirleyerek bu nicelikler arasındaki ilişkileri açıklayınız.

b) Problemde yer alan nicelikleri cebirsel olarak ifade ediniz. Sütlü kahve miktarı ile bardağın
bu miktara karşılık gelen hacmi arasındaki ilişkiyi uygun sembolle ifade ediniz.

c) Bardağın hacminin en fazla kaç mL olduğunu bulabilmek için nasıl bir strateji belirleyebileceğinizi arkadaşlarınız ile tartışınız. Belirlediğiniz stratejiyi kullanarak eşitsizliği çözünüz ve
bardağın hacminin en fazla kaç mL olduğunu bulunuz.

ç) Nicelikler arasındaki ilişkiyi bir model üzerinde gösteriniz ve bardağın hacminin en fazla
kaç mL olduğunu bulunuz. Eşitsizliğin çözümünden elde ettiğiniz sonuç ile model üzerinde
elde ettiğiniz sonucu karşılaştırarak cevabınızı kontrol ediniz.

d) Problemin çözümü için olası farklı çözüm stratejilerinin neler olabileceğini arkadaşlarınız ile
tartışınız. Belirlediğiniz stratejiyi kullanarak problemi çözünüz.

e) Geliştirdiğiniz stratejileri aşağıdaki probleme uyarlayarak problemi çözünüz.
“Bir su deposunun başlangıçta yarısı su ile doludur. Bu depodan 30 litre su boşaltıldığında
depoda kalan su miktarının deponun toplam hacminin çeyreğinden az olduğu görülmektedir.”

[s. 146]

Eşitsizlikler

PERFORMANS GÖREVİ
Sevgili öğrenciler, bu performans görevinde sizden denklem ve eşitsizliklerin çözümünde tarihsel süreçte
kullanılan bazı yöntemleri araştırmanız beklenmektedir. Çalışmanızda, Antik Mısır matematiğinde kullanılan Yanlış Varsayım yöntemi ile İslam matematik geleneğinde geliştirilen Hisâb el-Hataeyn yöntemine
odaklanmanız istenmektedir. Bu yöntemlerin temel düşüncesini ve günümüzde öğrendiğiniz çözüm yollarıyla ilişkisini açıklayarak çalışmanızı poster hâline getirip sunmanız gerekmektedir.

Çalışma
Öncesinde

Çalışmada şu noktalara dikkat ediniz:
•
•
•
•
•
•

Çalışma
Sırasında

•

•
•

Öğretmeninizin rehberliğinde dörder kişilik gruplar oluşturunuz.
Yapacağınız çalışma ile ilgili planlama ve görev dağılımı yapınız.
Araştırma yapacağınız güvenilir genel ağ adreslerini (edu.tr, gov.tr vb.), ansiklopedi, kitap ve dergileri belirleyiniz.
Belirlediğiniz kaynakların güvenilirliğini öğretmeninizle birlikte kontrol ediniz.
Araştırma konusunun dışına çıkmayınız.
Denklem ve eşitsizliklerin tarihsel süreçte çözümünde kullanılan bazı yöntemleri araştırınız. Bu kapsamda, Antik Mısır matematiğinde kullanılan Yanlış Varsayım
yöntemi ile İslam matematik geleneğinde geliştirilen Hisâb el-Hataeyn (Çift Yanlış
Hesap) yöntemini inceleyiniz.
İncelediğiniz yöntemlerin varsayımda bulunma, kontrol etme ve sonuca ulaşma süreçlerini nasıl kullandığını açıklayınız. Bu yöntemlerin, günümüzde kullanılan denklem ve eşitsizlik çözme stratejileriyle benzer yönlerini kendi ifadelerinizle belirtiniz.
Seçtiğiniz basit bir problem üzerinden, bu yöntemlerden en az birini kullanarak
çözüm sürecini adım adım gösteriniz ve sonucun nasıl kontrol edildiğini açıklayınız.
Çalışmanızı aşağıda verilen kriterleri dikkate alarak poster hâline getiriniz ve sergileyiniz. (Posterde tarihsel bilgi, yöntem açıklaması, örnek problem, çözüm adımları,
görsel ve kısa açıklamalar yer almalıdır.)

Çalışma
Sonrasında

Poster, Afiş, Broşür ve Sunum Hazırlama Kriterleri
Metin dilinin anlaşılır ve etkili olmasına dikkat ediniz.
Yazı biçimlerindeki tutarlılığa dikkat ediniz.
Görsel zenginliğine önem veriniz.
Renklerin uyumuna dikkat ediniz.
Gereksiz detaylardan kaçınınız.
•
•

Çalışmanızın sonunda verilen öz değerlendirme formunu ve grup değerlendirme formunu doldurunuz.
Performans göreviniz öğretmeniniz tarafından analitik dereceli puanlama
anahtarı ile değerlendirilecektir.

Grup Değerlendirme
Formu

Öz Değerlendirme
Formu

Analitik Dereceli
Puanlama Anahtarı

[s. 147]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

NELER ÖĞRENDİK?
1) Aşağıdaki gerçek yaşam durumlarını inceleyiniz. Verilen durumların denklemle mi yoksa eşitsizlikle mi ifade edilebileceğini belirleyiniz. Uygun cebirsel ifadeleri kullanarak her bir duruma
karşılık gelen denklem veya eşitsizliği yazınız.
Gerçek Yaşam Durumu

Denklem / Eşitsizlik

a) Bir koşucunun yarışı bitirme süresi 12 saniyeden uzun olduğuna göre yarışı
bitirme süresi
b) Bir depodaki su miktarı 120 litre kullanıldıktan sonra 380 litre kalmıştır. Buna
göre başlangıçta depodaki su miktarı
c) Bir su ısıtıcısı, içindeki su miktarı 250 mL’den az olduğunda çalışmamaktadır.
Isıtıcının güvenli bir şekilde çalışması için içerisinde bulunması gereken su
miktarı
ç) Bir lunaparkta bulunan hızlı trene binebilmek için boy uzunluğunun en az 130
cm olması, güvenlik gerekçesiyle de 195 cm’yi geçmemesi gerekmektedir.
Buna göre bu trene binebilecek bir kişinin boy uzunluğu
d) Bir geziye katılan iki öğrencinin her birinden aynı tutarda gezi ücreti ve
150 TL sigorta bedeli alınmıştır. İki öğrencinin ödediği toplam tutar 900 TL
olduğuna göre bir öğrencinin gezi ücreti
e) Bir kamp alanında ateş yakılabilmesi için hava sıcaklığının 30 °C’yi geçmemesi
gerekmektedir. Buna göre ateşin yakılabileceği hava sıcaklığı
f) Bir sinema bileti ve 60 TL tutarındaki mısır menüsü için toplam 210 TL
ödenmiştir. Buna göre sinema bileti ücreti

2) Yandaki görselde bir öğrencinin denklem çözümüne ilişkin
adımlar verilmiştir. Bu adımları inceleyerek öğrencinin yaptığı
hatayı belirleyiniz ve hatanın nedenini açıklayınız.

4 � (x – 3) + 2x = 21
4x – 3 + 2x = 21
6x – 3 = 21
6x = 21 + 3
6x = 24
x=4

3) Ulaştırma ve Altyapı Bakanlığının yayımladığı trafik yönetmeliğine göre, tehlikeli madde taşıyan araçların yerleşim birimleri dışındaki karayollarında diğer araçlarla aralarındaki takip mesafesi
en az 50 metre olmalıdır. (Genel ağdan alınmıştır.)
Takip mesafesinin alabileceği değerleri gösteren eşitsizliği yazınız. Yazdığınız eşitsizliğe göre takip mesafesine uygun olan ve
uygun olmayan üçer rasyonel sayı değeri belirleyiniz.

[s. 148]

Eşitsizlikler

4) Bir okulun spor salonunda x tane basketbol topu vardır. Futbol
topu sayısı basketbol topu sayısının 3 eksiği, voleybol topu sayısı
ise futbol topu sayısının 2 katı kadardır. Spor salonunda toplam 75
adet top olduğuna göre kaç tane futbol topu olduğunu bulunuz.

5) Bir eğlence merkezine giriş ücreti 75 TL, her bir oyun makinesinin kullanım ücreti ise 90 TL'dir.
Cebinde 650 TL bulunan bir çocuğun oynayabileceği oyun sayısını (x) bulmaya yönelik eşitsizliği
yazınız. Yazdığınız eşitsizliği çözerek çocuğun en fazla kaç oyun oynayabileceğini bulunuz.

6) Yandaki karesel bölgenin bir kenar uzunluğu (15−3x) birimdir. Bu
karesel bölgenin çevre uzunluğu 24 birimden büyük olduğuna
göre x'in birim cinsinden alabileceği en büyük tam sayı değerini
bulunuz.

(15 – 3x) birim
7) Bir grup arkadaş bir kafede toplam 12 içecek siparişi vermiştir. Sipariş verilen içeceklerin bir kısmı tanesi 25 TL olan çay,
bir kısmı ise tanesi 70 TL olan filtre kahvedir. Toplam 525 TL
ödeme yapıldığına göre kaç adet filtre kahve sipariş verildiğini bulunuz.

8) Bahçede bulunan bir ağacın boyu yeni dikilmiş bir fidanın boyunun 4 katından 10 cm daha uzundur. Her iki bitkinin boyu da 50
cm arttığında ağacın boyu fidanın boyunun 3 katına eşit olmaktadır. Buna göre fidanın başlangıçtaki boyu kaç santimetredir?

Etkileşimli İçerik
“Bulmaca”

[s. 149]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

İSPAT
DÜŞÜN-TARTIŞ-AÇIKLA 23
Bilginin Doğruluğundan Nasıl Emin Olabiliriz?
Aşağıda Aras ve Aslı arasında geçen bir konuşmaya yer verilmiştir.
Matematikte öğrendiğimiz bir bilginin her zaman doğru
olduğundan nasıl emin olabiliriz? Örneğin iki çift sayının
toplamının her zaman çift sayı olduğunu söyleyebilir miyiz?
Birkaç örnek üzerinde uygulayarak doğruluğunu kontrol edebiliriz.
Birkaç örneğin doğru çıkması, bence bir iddianın her zaman
doğru olduğunu göstermek için yeterli olmaz. Bütün çift
sayıları da tek tek deneyemeyiz.

Aras

Aslı

Matematiksel bir bilgi veya kuralın her durumda geçerli olduğundan nasıl emin olabileceğinizi Aslı ve Aras'ın karşılıklı konuşmalarını dikkate alarak arkadaşlarınızla tartışınız.
Farklı düşünceleri yazınız.

Aşağıdaki soruları cevaplayarak iki çift sayının toplamının her zaman çift sayı olup olmadığını inceleyiniz.
1) İki çift sayı toplandığında sonuç çift sayı mı yoksa tek sayı mı olur?

2) İki çift sayının toplamına ilişkin varsayımınızı doğrulamak için üç farklı örnek yazınız.

3) Varsayımınızın tüm çift sayılar kullanılarak tek tek doğrulanması mümkün müdür? İki çift sayının toplandığı tüm durumlarda bu sonucun geçerli olduğunu ispatlamak için nasıl bir yöntem
kullanılması gerektiğini tartışınız.

BİLGİ KUTUSU
• Matematikte, bir ifadenin her durumda doğru olduğunu göstermek için ispat yöntemleri
kullanılır. Bir ispat sürecine başlamadan önce, doğruluğu henüz kesin olarak kanıtlanmamış
bir varsayımın ortaya konulması gerekir.
• Varsayımlar, tüm durumlar için geçerli olduğu düşünülen ancak henüz ispatlanmamış matematiksel ifadelerdir. Bu tür ifadelerin doğruluğunu tek tek tüm örnekler üzerinden sınamak
mümkün olmadığından genel geçerliliği ortaya koymak amacıyla ispatlara başvurulur.

[s. 150]

İspat

DÜŞÜN-TARTIŞ-AÇIKLA 24
Aras, yandaki görselde verilen iki domino taşını kullanarak tek ve çift sayıları modellemektedir. Bu modellemede sayılar domino taşlarının üstündeki noktalarla
temsil edilmektedir. Örneğin Şekil 1'deki modelde 3 sayısı temsil edilmiştir.
Bu örnekten yola çıkarak aşağıdaki soruları cevaplayınız.

Şekil 1

1) Görselde verilen iki domino taşını kullanarak 4 ve 5 sayılarının modellerini aşağıdaki boşluğa çiziniz.

2) Noktaların ikili gruplar halinde eşleştirilmesini, modellenen sayının tek ya da çift olduğunu
anlamak için nasıl kullanabilirsiniz?

3) Yandaki modelde hangi iki sayının toplamı temsil edilmektedir?

?

Şekil 2
a) Modeldeki noktaları ikişerli eşleştirerek elde edilen toplamın çift veya tek sayı olduğunu
belirleyiniz.

b) Bu modellerden hareketle “tek sayı ile tek sayının toplamı” ve “tek sayı ile çift sayının toplamı”na ilişkin varsayımlarınızı yazınız.

BİLGİ KUTUSU
• "İki tek sayının toplamı her zaman çift sayıdır." gibi ifadeler matematiksel birer yargı taşır. Matematikte doğruluğu veya yanlışlığı kesin bir hüküm (yargı) bildiren ifadelere önerme denir.
• Bir ifadenin önerme olabilmesi için içerdiği yargının her zaman doğru ya da her zaman
yanlış olacak şekilde kesinlik taşıması gerekir. Bu nedenle matematiksel önermelerde “bazı
durumlarda”, “çoğu zaman” gibi belirsizlik içeren ifadeler yerine, “her zaman”, “tüm”, “herhangi bir” gibi genelleyici ifadelerin kullanılması gereklidir.

[s. 151]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 27
Yan tarafta verilen görselde ardışık çift sayıların toplamı birim kareler
kullanılarak modellenmiştir. Modelde, her bir farklı renkteki küçük
karelerin toplam sayısı bir çift sayıyı temsil etmektedir.

2

4

6

Bu modeli inceleyerek çift sayıların toplamlarını ve bu toplamların oluşturduğu şekilleri göz önünde bulundurarak aşağıdaki
soruları cevaplayınız.
a) Yukarıdaki modeli inceleyerek ardışık çift sayıların toplamına ilişkin bir varsayım oluşturunuz.

b) Yukarıdaki modeli farklı çift sayılar için farklı renklerle boyayarak tamamlayınız ve aşağıdaki
tabloyu doldurunuz. Daha önce oluşturduğunuz varsayımın doğruluğunu tablodan yararlanarak kontrol ediniz.
Toplanan Terim
Sayısı

Ardışık Çift Sayıların
Toplamı

Toplam Sonuç
(Toplam Birim Kare
Sayısı)

Oluşan Dikdörtgenin
Kenar Uzunluklarının
Çarpımı

2

2+4

6

2 �3

3

2+4+6

12

3�4

c) Varsayımınız tablodaki tüm değerler için geçerli değilse varsayımınızı gözden geçirerek
yeniden ifade ediniz.

Etkileşimli İçerik
“Sayılar ve Özellikleri”

Etkileşimli İçerik
“Devirli Ondalık
Gösterimlerin Rasyonel
Sayı Biçiminde Temsil
Edilmesi”

[s. 152]

İspat

DÜŞÜN-TARTIŞ-AÇIKLA 25

Herkes sayılarla ilgili bir varsayım üretsin. Sonra bunların
doğruluğunu kontrol edelim. Benim varsayımım “iki tek
sayının toplamı tek sayıdır.”
Benimki “iki tek sayının çarpımı tek sayıdır.”
“Üç ardışık sayının toplamı tek sayıdır.”

Yukarıda üç öğrencinin sayılarla ilgili varsayımları verilmiştir. Bu varsayımları göz önünde bulundurarak aşağıdaki soruları yanıtlayınız.
1) Yukarıdaki varsayımları “Her zaman doğrudur.”, “Bazen doğrudur.” veya “Hiçbir zaman doğru
değildir” biçiminde sınıflandırınız.

2) “Bazen doğrudur.” veya “Hiçbir zaman doğru değildir.” şeklinde sınıflandırdığınız varsayımları
"Her zaman doğrudur." şeklinde ifade edebilmek için gerekli düzenlemeleri yapınız.

DÜŞÜN-TARTIŞ-AÇIKLA 26
İpek “İki sayının toplamı her zaman bu iki sayıdan büyüktür.” şeklinde bir varsayımda bulunmuştur. Bu varsayımla ilgili aşağıdaki soruları cevaplayınız.
a) İpek'in bu varsayımını destekleyen en az iki farklı örnek yazınız.
Örnek 1:
Örnek 2:
b) Aşağıdaki toplama işlemlerini yapınız ve bulduğunuz sonuçların bu varsayımı destekleyip
desteklemediğini arkadaşlarınızla tartışınız.
3 + (–3) =
5 + (–7) =
Matematikte bazı varsayımların yalnızca belirli durumlarda geçerli olduğunu, bazılarının ise tanımlandıkları koşullar altında her zaman doğru olduğunu fark ettiniz mi?
Örneğin “İki sayının toplamı her zaman bu iki sayıdan büyüktür.” ifadesi, pozitif tam
sayılar için her zaman doğrudur ancak negatif sayılarla toplama yapıldığında her
zaman doğru olmaz. Bu durum matematiksel ifadelerin hangi koşullarda geçerli
olduğunu da açıkça belirtmek gerektiğini gösterir.

[s. 153]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

BİLGİ KUTUSU
• Matematiksel bir varsayımda “her” ifadesi kullanılıyorsa bu varsayımın yanlış olduğunu gös­
termek için varsayımı geçersiz kılan tek bir örnek bulmak yeterlidir. Bu tür örneklere karşıt
örnek denir. Örneğin “Her çift sayı 4 ile tam bölünür.” varsayımı yanlıştır çünkü 6 çift bir sayı
olmasına rağmen 4 ile tam bölünmez. Bu durum, varsayımın yanlış olduğunu gösteren bir
karşıt örnektir.
• “En az bir” ifadesiyle kurulan önermelerin doğruluğunu göstermek için tek bir örnek yeterlidir. Buna karşılık bu tür önermelerin yanlışlığını ortaya koymak için varsayımın geçerli olabileceği tüm durumların incelenmesi ve hiçbirinin önermeyi sağlamadığının gösterilmesi
gerekir. Örneğin “En az bir çift asal sayı vardır.” önermesinin doğruluğu yalnızca 2 sayısı örnek
gösterilerek ispatlanabilir çünkü 2 hem çift hem de asal bir sayıdır ve bu durum önermeyi
doğrular. Buna karşın bu önermenin yanlış olduğunu gösterebilmek için çift ve asal olabilecek tüm sayıların incelenmesi ve hiçbirinin bu özelliği taşımadığının gösterilmesi gerekir.

DÜŞÜN-TARTIŞ-AÇIKLA 27

“İki çift sayının toplamı her zaman çift sayıdır.” önermesinin cebirsel olarak ispatını nasıl yapabiliriz?
Öncelikle çift sayıları tanımlayalım. Ardından önermeyi
cebirsel olarak ispatlayalım.

Aras

Aslı

Sıra arkadaşınızla birlikte grup oluşturarak aşağıda verilen soruları cevaplayınız.
1) Bir tam sayı, 2’nin katı olarak ifade edilebiliyorsa çift sayıdır. Bir çift sayıyı, a herhangi bir tam
sayı olmak üzere a’ya bağlı olarak nasıl ifade edebilirsiniz?

2) “İki çift sayının toplamı her zaman çift sayıdır.” önermesini cebirsel olarak ispatlamak için aşağıdaki adımları takip ediniz.
a) İlk sayıyı a , ikinci sayıyı b değişkeni ile ifade ediniz.
b) Bu sayıların toplamını bulunuz.
c) Elde ettiğiniz toplamın neden çift sayı olduğunu gerekçeleri ile açıklayınız.

3) Bu önerme üç çift sayının toplamı için geçerli midir? Cebirsel olarak bu önermenizin doğruluğunu gösteriniz.

[s. 154]

İspat

DÜŞÜN-TARTIŞ-AÇIKLA 28
1) ‘Ardışık üç sayının toplamı her zaman ortadaki sayının üç katına eşittir’ önermesini aşağıdaki
adımları takip ederek ispatlayınız.
a) Ardışık sayılar, aralarındaki fark 1 olan ve art arda gelen sayılardır. Bu üç ardışık sayıdan en
küçük olanını n ile gösteriniz. Ortadaki ve en büyük sayıyı n’ye bağlı olarak cebirsel biçimde
ifade ediniz.

b) Cebirsel olarak ifade ettiğiniz bu üç ardışık sayıyı toplayınız ve elde ettiğiniz toplamı ortak
çarpan parantezine alınız.

c) Elde ettiğiniz toplamın, ardışık sayıların ortasındaki sayı ile ilişkisini açıklayınız.

2) ‘’Ardışık üç sayının toplamı her zaman ortadaki sayının üç katına eşittir’’ önermesinin, ardışık
beş tek sayının toplamı için de her zaman geçerli olup olmadığını arkadaşlarınızla tartışarak
değerlendiriniz.

n � (n + 1)
1’den n’ye kadar ardışık sayma sayıların toplamını ________ şeklinde hesaplayabileceğinizi bili2
yor musunuz?

1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 = A
+ 10 + 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = A
11 + 11 + 11 + 11 + 11 + 11 + 11 + 11 + 11 + 11 = 2A
10 tane

10 · 11 = 2A
10 · 11 = A
2
55 = A

Rivayete göre ünlü matematikçi Carl Friedrich Gauss (Karl Friydrih Gauss), ilkokuldayken öğretmeninin verdiği, “1’den 100’e kadar olan doğal sayıların toplamını bulunuz.” ödevini birkaç dakika
içinde çözmüştür. Gauss aslında yukarıdaki gibi sayıları alt alta eşleştirerek toplama yöntemini
kullanmış ve sonucu 5050 olarak doğru hesaplamıştır.
(Genel ağdan alınmıştır.)
Doğruluğundan emin olunan veya ispatlanan önermelerin problem çözümlerinde
kullanıldığını ve sayılarla yapılan işlemleri daha kolay ve sistematik hâle getirdiğini
fark ettiniz mi?

[s. 155]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 28
“Ardışık beş sayının toplamı her zaman 5’in katıdır.” önermesini, bu sayılardan en küçük olanı
"n" ile diğer sayıları "n" ye bağlı biçimde ifade ederek cebirsel olarak ispatlayınız.

NELER ÖĞRENDİK?
1) Aşağıdaki varsayımların her zaman doğru olmadığını en az bir karşıt örnek vererek gösteriniz.
a) İki asal sayının toplamı her zaman tektir.
b) Bir sayma sayısı, her zaman karesinden küçüktür.
c) Bir çarpma işleminde çarpım, çarpanlardan her zaman büyüktür.

2) Aşağıdaki işlemleri inceleyerek soruları cevaplayınız.
3+5=8

7 + 9 = 16

11 + 13 = 24

a) Toplanan sayıların ortak özelliklerini belirleyiniz.

b) Toplama işlemlerinin sonuçlarıyla ilgili çıkarımınızı yazınız.

c) Bu örneklerden yola çıkarak bir önerme oluşturunuz ve oluşturduğunuz önermeyi cebirsel
olarak ispatlayınız.

[s. 156]

İspat

3) Üç çift sayının toplamı her zaman 2 ile kalansız bölünür." önermesini aşağıdaki adımları takip
ederek cebirsel olarak ispatlayınız.
Adımlar

Cebirsel Gösterim

Birinci çift sayının cebirsel gösterimi
İkinci çift sayının cebirsel gösterimi
Üçüncü çift sayının cebirsel gösterimi
Üç çift sayının toplamının cebirsel gösterimi
Toplamın ortak çarpan parantezine alınması

4) Aşağıda verilen önermeleri tüm olası durumlar için inceleyerek “Her Zaman Doğru” veya “Bazen
Doğru” şeklinde sınıflandırınız.
a) Tek sayıların karesi alındığında elde edilen sonuç tek sayıdır.
b) İki sayının toplamı, bu sayıların çarpımından büyüktür.
c) Bir asal sayının tek bir sayı ile toplamı çift sayıdır.
ç) Bir sayıyı 5 ile çarptığınızda elde edilen sonucun birler basamağı 5 olur.

5) Aşağıdaki eşitlikleri inceleyerek bir önerme oluşturunuz ve bu önermeyi cebirsel olarak ispatlayınız.
6 + 8 + 10 + 12 + 14 = 5 x 10

9 + 11 + 13 + 15 + 17 = 5 x 13

2+3+4+5+6=5x4

5 + 10 + 15 + 20 + 25 = 5 x 15

[s. 157]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

ALGORİTMAYI YAPILANDIRMA
DÜŞÜN-TARTIŞ-AÇIKLA 29
Bir babanın yaşı 38, çocuklarının yaşları 10 ve 14'tür. Babanın yaşının kaç yıl sonra çocukların
yaşlarının toplamına eşit olacağını bulmak için oluşturulan algoritmanın sözde kodu ve akış
şeması aşağıda verilmiştir.
Akış Şeması

Sözde Kod
1. Adım

: Başla.

2. Adım

: Babanın yaşını 38 gir.

3. Adım

: Çocukların yaşlarının toplamını
24 olarak gir.

4. Adım

: Yıl sayısını 0 gir.

5. Adım

: Babanın yaşını 1 artır.

6. Adım

: Çocukların yaşlarının toplamını
2 artır.

7. Adım

: Yıl sayısını 1 artır.

8. Adım

: Eğer babanın yaşı çocukların
yaşları toplamına eşit değilse 5.
adıma geri dön.

9. Adım

: Yıl sayısını yazdır.

10. Adım

: Bitir.

Başla

Babanın yaşı 38.

Çocukların yaşları toplamı 24.

Yıl sayısı 0.

Babanın yaşını 1 artır.

Çocukların yaşlarının toplamını 2 artır.

Yıl sayısını 1 artır.

Hayır

Babanın yaşı
çocukların yaşlarının toplamına
eşit mi?
Evet
Yıl sayısını yazdır.

Bitir.

Buna göre aşağıdaki soruları cevaplayınız.
a) Akış şemasında yer alan döngünün algoritma içindeki işlevini açıklayınız.

b) Babanın yaşının kaç yıl sonra çocukların yaşlarının toplamıyla eşitlendiğini sözde kod ve
akış şemasındaki döngüyü takip ederek bulunuz ve bu işleme ait denklemi yazınız.

[s. 158]

Algoritmayı Yapılandırma

c) Akış şemasındaki döngü ile işlem adımlarını dikkate alarak ve cebirsel ifadeler kullanarak
algoritmayı yeniden yazınız.

DÜŞÜN-TARTIŞ-AÇIKLA 30
25 x 111 = ?
Yukarıdaki çarpma işleminin sonucunu bulmaya yönelik oluşturulmuş doğal dil, sözde kod ve
akış şemasını inceleyiniz.
Doğal Dil
25’i önce 10’la sonra 100’le çarp ve bu çarpımların sonuçlarını topla. Toplam sonuca 25
ekle ve elde ettiğin sonucu yazdır.

Akış Şeması
Başla
Birinci çarpan.

Sözde Kod

İkinci çarpan.

2. Adım: 10 sayısını birinci çarpan olarak gir.

Üçüncü çarpan.

1. Adım: Başla.
3. Adım: 25 sayısını ikinci çarpan olarak gir.
4. Adım: 100 sayısını üçüncü çarpan olarak gir.

(Birinci çarpan) x (İkinci Çarpan)

5. Adım: Birinci ve ikinci çarpanları çarparak
sonucunu hesapla.

(Birinci çarpan) x (Üçüncü Çarpan)

6. Adım: Birinci ve üçüncü çarpanları çarparak sonucunu hesapla.

Çarpım sonuçlarını topla.

7. Adım: Hesaplanan her iki çarpım sonucunu topla ve toplam sonuca ulaş.

Toplama sonucuna 25 ekle.

8. Adım: Elde edilen toplam sonuca 25 sayısını ilave ederek sonucu hesapla.

Sonucu yazdır.

9. Adım: Sonucu yazdır.
10. Adım: Bitir.

Bitir.

Buna göre aşağıdaki soruları yanıtlayınız.
a) Doğal dil, sözde kod ve akış şemasıyla verilen işlem adımlarının arasındaki benzerlik ve
farklılıkları açıklayınız.

b) Herhangi bir sayıyı 111 ile çarpma işlemine ait algoritmayı cebirsel ifadeler kullanarak sözde
kod şeklinde yazınız.

[s. 159]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

UYGULAYALIM 29
Bir şehirde taksi ücretlerinin açılış ücreti 80 TL’dir. Taksiye bindikten 1 kilometre sonra her kilometre için 15 TL ücret eklenmektedir. Esra, evinden havaalanına giderken taksiye binmiş ve
ödeyeceği toplam tutarı hesaplamak için bir algoritma oluşturmuştur. Bu algoritmanın akış
şeması aşağıda verilmiştir.
Buna göre aşağıda verilen soruları cevaplayınız.
a) Algoritmanın akış şemasına uygun sözde kodu yazınız. Sözde kod yazımında kullanılacak
dilin Türkçe olmasına dikkat ediniz.
Akış Şeması

Sözde Kod

Başla.

Açılış ücreti 80 TL.

Gidilen mesafe (x).

Gidilen mesafe
x<1?

Evet

Ücret = 80 TL.
Hayır
Ek ücret = 15 (x − 1)

Toplam ücret = 80 + 15 (x − 1)

Ücreti yazdır.

Bitir.

b) Taksiye bindikten sonraki ilk 1 kilometre için 100 TL alınsaydı algoritmanın hangi adımları
değişirdi?

[s. 160]

Algoritmayı Yapılandırma

UYGULAYALIM 30
Selen ve arkadaşları, okullarının bulunduğu mahallede sokak lambalarının gündüzleri de zaman zaman yandığını ve bunun enerji israfına yol açtığını fark ederler. Belediye ile iletişime
geçen öğrenciler, sensör tabanlı bir sistem kurulmasını, bu sistemle lambaların yalnızca hava
karanlıkken ve sokakta hareket varken yanmasını talep ederler. Ortamdaki ışık değerinin (x)
200 ve üzeri olması havanın karanlık olduğunu gösterir. Hareket sensörü ise sokakta hareket
algıladığında "var", algılamadığında "yok" bilgisini üretir.
Mahalleye kurulacak sensör sisteminin algoritmasının sözde kodu aşağıda verilmiştir.
1. Adım: Başla.
2. Adım: Işık sensöründen gelen x değerini oku.
3. Adım: Hareket sensöründen gelen y değerini oku.
4. Adım: Eğer x ≥ 200 ve hareket sensöründen gelen değer (y) var ise lambaları yak.
5. Adım: Eğer x < 200 ise lambaları söndür.
6. Adım: Sistem verilerini kaydet.
7. Adım: Bitir.
Buna göre verilen sözde kodu sınıf arkadaşlarınızla birlikte doğal dil ile ifade ediniz.

Günlük hayatta karşılaşılan akıllı ışık (LDR), ısı (termostat), ses (mikrofon) ve görüntü (kamera) sensörlerinin çevreden topladıkları verileri belirli bir algoritma çerçevesinde nasıl işlediklerini ve bu sistemlerin yaşamı kolaylaştırmak amacıyla hangi
alanlarda kullanıldıklarını araştırınız.

DÜŞÜN-TARTIŞ-AÇIKLA 31
Atatürk Ortaokulu öğrencileri müze ziyaretine gitmek için okul bahçesindeki iki otobüse rastgele binmiştir. Otobüslerin birinde 6, diğerinde 42 öğrenci vardır. Bu otobüslerdeki öğrenci
sayılarını eşitlemek isteyen Ekin Öğretmen aşağıdaki gibi bir algoritma oluşturmuştur.
1) Az öğrenci olan otobüsteki öğrenci sayısı diğer otobüsten öğrenci alınarak iki katına çıkartılır.
2) Aynı işlem tekrar edilerek öğrenci sayısı az olan otobüsteki öğrenci sayısı tekrar iki katına çıkarılır.
3) Otobüslerdeki öğrenci sayıları eşitlenene kadar 2. adım tekrar edilir.
Aşağıdaki tabloda Ekin Öğretmen’in oluşturduğu algoritmanın her adımından sonra otobüslerdeki öğrenci sayılarının değişimi verilmiştir.
Matematiksel İşlem Birinci Otobüsteki Öğrenci Sayısı

İkinci Otobüsteki Öğrenci Sayısı

1. İşlem

6

42

2. İşlem

12

36

3. İşlem

24

24

[s. 161]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

Buna göre aşağıdaki soruları cevaplayınız.
a) Otobüslerdeki öğrenci sayılarını x ve y kabul ediniz. Bu sayıların eşitlenmesini sağlayan
sözde koda göre akış şemasını yazınız.
Sözde Kod
1. Adım : Başla.
2. Adım : x değerini gir.
3. Adım : y değerini gir.
4. Adım : x ≠ y olduğu sürece tekrarla.
5. Adım : Eğer x < y ise “x’in yeni değerini
eski değerinin iki katı yap”.

Akış Şeması

“y ’nin yeni değerini, eski değerinden x sayısını çıkartarak hesapla”.
6. Adım : Eğer y < x ise “y’nin yeni değerini
eski değerinin iki katı yap.”
“x’in yeni değerini, eski değerinden
y sayısını çıkartarak hesapla.”
7. Adım : Bitir.

Evet

Evet

Hayır

Hayır

b) Oluşturduğunuz algoritmaya öğrenci sayıları x = 10 ve y = 20 ile x = 4 ve y = 28 yazıldığında
ortaya çıkan durumları açıklayınız.

c) Algoritmanın belirli bir adım sonra durmasını sağlayacak iki farklı başlangıç değeri (x ve y)
bulunuz.

[s. 162]

Algoritmayı Yapılandırma

UYGULAYALIM 31
Türkiye Cumhuriyeti vatandaşlarının 11 haneli T.C. kimlik numaraları rastgele sayılardan oluşmaz.
T.C. kimlik numaraları bir algoritma ile belirlendiği için her bireyin kimlik numarası benzersiz ve
doğrulanabilirdir. Sisteme girilen bir kimlik numarasının gerçek olup olmadığını anlamak için
çalıştırılan algoritmanın sözde kodu aşağıda verilmiştir.
Sözde Kod
1. Adım : Başla.
2. Adım : 11 haneli T.C. kimlik numarasını gir.
3. Adım : Eğer girilen numara 11 haneli değilse “Numara Hatalı” yazdır ve 16. adıma git.
4. Adım : Eğer T.C. kimlik numarasının 1. hanesi 0 ise “Numara Hatalı” yazdır ve 16. adıma git.
5. Adım : T.C. kimlik numarasının 1, 3, 5, 7 ve 9. hanelerine denk gelen rakamları topla.
6. Adım : Elde edilen sonucu "Toplam 1" olarak kaydet.
7. Adım : T.C. kimlik numarasının 2, 4, 6 ve 8. hanelerine denk gelen rakamları topla.
8. Adım : Elde edilen sonucu "Toplam 2" olarak kaydet.
9. Adım : "Toplam 1"i 7 ile çarp.
10. Adım: Çarpımdan Toplam 2'yi çıkar. Sonucu "Sonuç 1" olarak kaydet.
11. Adım: Sonuç 1’in 10’a bölümünden kalanı bul ve sonucu Kalan 1 olarak kaydet.
12. Adım: Eğer "Kalan 1", T.C. kimlik numarasının 10. hanesine eşit değilse “Numara Hatalı”
yazdır ve 16. Adıma git.
13. Adım: T.C. kimlik numarasının ilk 10 hanesindeki rakamları topla. Sonucu Genel Toplam
olarak kaydet.
14. Adım: Genel Toplamın 10’a bölümünden kalanı bul ve sonucu "Kalan 2" olarak kaydet.
15. Adım: Eğer "Kalan 2", 11. Haneye eşitse “Numara Geçerli” yazdır. Değilse, “Numara Hatalı”
yazdır.
16. Adım: Bitir.
Buna göre aşağıdaki soruları cevaplayınız.
a) T.C. kimlik numarası algoritmasının akış şemasını yazınız.

b) Bu algoritmayı kullanarak 14539827462 T.C. kimlik numarasının geçerli olup olmadığını
kontrol ediniz.

Kitapların kayıt ve tanımlanmasında kullanılan ISBN-10 sistemi ile barkod sisteminin algoritmalardan nasıl yararlandığını ve bu algoritmaların hangi amaçlarla
kullanıldığını araştırınız.

[s. 163]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

DÜŞÜN-TARTIŞ-AÇIKLA 32
Kumbarasında 245 TL’si olan Kemal, kumbaraya her gün harçlığının üçte birini atmış ve 15 gün
sonra kumbaradaki para 545 TL olmuştur. Kemal’in harçlığını bulmak için oluşturulan algoritmanın akış şeması aşağıda verilmiştir.
Akış Şeması
Başla.
Kemal'in harçlığı 3x.
İlk durumda kumbaradaki para miktarı.

Son durumda kumbaradaki para miktarı.
Kumbarada bulunan son para miktarından
ilk para miktarını çıkart.

Bulduğun sonucu 15’e böl.

Sonucu yazdır.

Bitir.

Algoritmanın akış şemasında hata yapıldığı fark edildiğine göre aşağıdaki soruları cevaplayınız.
a) Bu akış şemasının hangi adımında hata yapılmıştır?

b) Akış şemasındaki hatayı düzeltmek için yapılması gerekeni yazınız ve arkadaşlarınızla paylaşınız.
Etkileşimli İçerik
“Algoritma”

[s. 164]

Algoritmayı Yapılandırma

UYGULAYALIM 32
Matematikte bazı kurallar, sayılardan bağımsız olarak geçerliliğini korur. Ardışık üç tam sayının
toplamının her zaman 3’ün katı olması bu duruma örnek verilebilir. Bu genellemelerin doğruluğu,
algoritmalar yardımıyla adım adım test edilip kanıtlanabilir. Verilen örneğin ispatı için oluşturulan
algoritmanın sözde kodu aşağıda verilmiştir.
Sözde Kod
1. Adım: Başla.
2. Adım: Bir tam sayı gir (x).
3. Adım: Ardışık üç sayıyı gir.
Birinci tam sayı = x
İkinci tam sayı = x +1
Üçüncü tam sayı = x + 2
4. Adım: Belirlenen ardışık tam sayıları topla.
Toplam = x + (x + 1) + (x + 2)
5. Adım: Toplamı cebirsel olarak sadeleştir:
Toplam = 3x + 3
6. Adım: Toplamın 3’e bölünüp bölünmediğini kontrol et.
7. Adım: Eğer toplam 3’e tam bölünürse “Ardışık üç sayının toplamı 3’e tam bölünür.” yazdır.
8. Adım: Bitir.
Buna göre sözde kodu verilen algoritmanın akış şemasını yazınız.

DÜŞÜN-TARTIŞ-AÇIKLA 33
Yandaki şekil bir eşkenar üçgen ve bir kareden oluşmaktadır. Bu şeklin
çevre uzunluğunu veren cebirsel ifadeye ait algoritmanın sözde kodunu kısaca yazınız.

[s. 165]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

NELER ÖĞRENDİK?
Enerji üreten ve nehirdeki canlı yaşamını koruyan bir barajın güvenle çalışması ve enerji
tasarrufu sağlaması için sistemi sürekli çalıştıracak bir algoritmaya ihtiyaç vardır. Bu amaçla
hazırlanan algoritma, “Bitir” adımı olmadan oluşturulmuş ve algoritmanın sözde kodu aşağıda
verilmiştir.
Sözde Kod
1. Adım: Başla.
2. Adım: Barajın toplam su kapasitesini gir (V).
3. Adım: Mevcut su miktarını ölç (M).
4. Adım: Doluluk oranını hesapla.
Oran= M/V
5. Adım: Eğer oran > 0,45 ise tahliye kapakları aç.
6. Adım: Değilse eğer oran < 0,14 ise enerji üretimi durdur.
Tasarruf moduna geç.
7. Adım: Aksi halde normal çalışma modunda devam et.
8. Adım: 1 saat bekle.
9. Adım: 3. adıma geri dön.
Yukarıda sözde kodu verilen algoritmanın akış şemasını çiziniz.

[s. 166]

Algoritmayı Yapılandırma

8. TEMA ÖLÇME VE DEĞERLENDİRME SORULARI
1) Aşağıdaki ifadelerden doğru olanların başına “D”, yanlış olanların başına “Y” yazınız. Yanlış
olduğunu düşündüğünüz ifadelerin neden yanlış olduğunu açıklayınız.
(

) 2a − 3b + 1 cebirsel ifadesinde terimlerin katsayıları toplamı 6’dır.

(

) Bir cebirsel ifadede bir terimin negatif (−) veya pozitif (+) olmasını, o terimin katsayısı belirler.

(

) 11ab ifadesinde iki değişken vardır.

(

) 3m + 7n − 11 ifadesinde üç terim, iki değişken vardır.

(

) 5x ve 5y benzer terimlerdir.

(

) 3x ve − 7x benzer terimlerdir.

(

) Aynı değişkene sahip olan terimlerin katsayıları farklıysa bu terimler benzer terim sayılmaz.

(

) Bir cebirsel ifadede terim sayısı, değişken sayısına her zaman eşittir.

2) Aşağıdaki işlemlerin doğruluğunu kontrol ediniz. Hatalı olduğunu düşündüğünüz işlemlerde hatanın yapıldığı adımı belirleyerek doğru sonucu bulunuz.
a)

İşlem : x – 8 – 3(–5x – 2)

b)

İşlem : (–5x + 7) – (2x – 3)

I. Adım: x – 8 + 15x – 6

I. Adım: (–5x + 7)+ [–(2x – 3)]

II. Adım: x + 15x – 8 – 6

II. Adım: (–5x) + (7) + (–2x) + (3)

III. Adım: 16x –14

III. Adım: (–5x) + (–2x) + (7) + (3)
IV. Adım: –7x + 10

3) Aşağıdaki işlemleri en sade hâline getiriniz. Daha sonra a = 1, b = –1 ve c = 2 için bu
işlemlerin değerlerini bulunuz.
a) 6a + a + 11 =

d) 8(b + 3) – 6(b – 3) =

b) 4b – (–3b) + 4 =

e) 7c + 2 .5(10c + 3 � 5) =

c) 15 + (c – 5)3 – 6 =

f) __ (2a + 4) – __ (6a + 3) =

ç) (3a – 4) –(–8a + 1) =

g) 0,02a + 0,08(a + 50) =

3
2

5
3

[s. 167]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

4) 3x + 7 cebirsel ifadesine denk olacak şekilde aşağıdaki koşulları sağlayan cebirsel ifadeleri
oluşturunuz.
a) Yalnızca toplama işlemi kullanılan denk bir ifade yazınız:
b) Toplama ve çıkarma işlemleri kullanılan denk bir ifade yazınız:
c) Çarpma işlemi kullanılan denk bir ifade yazınız:
5) Bir bisiklet yolunda güvenli sürüş için hızın saatte 25 km'den fazla olmaması gerekmektedir.
Buna göre bisiklet hızının alabileceği değerleri gösteren eşitsizliği yazınız. Bisiklet hızının alabileceği ve alamayacağı üçer farklı hız değeri yazınız. (Genel ağdan alınmıştır.)

6) Aşağıda verilen kare şeklindeki bir çerçevenin içi, dikdörtgen şeklindeki özdeş
olmayan üç fotoğraf ile boşluk kalmayacak
şekilde doldurulmuştur. Fotoğrafların yerleşimi şekilde gösterildiği gibidir.
Şekilde verilen ölçülere göre:

17 cm

6x + 6

• Çerçevenin bir kenar uzunluğu (6x + 6) cm,
• Çerçevenin içindeki alt alta yerleştirilmiş
iki fotoğrafın yükseklikleri sırasıyla 17 cm
ve (4x − 3) cm’dir.

4x – 3

Buna göre çerçevenin çevresinin kaç santimetre olduğunu bulunuz.

7) “İki çift sayının çarpımı her zaman 4 ile kalansız bölünür.” önermesini cebirsel olarak ispatlayınız.

[s. 168]

Algoritmayı Yapılandırma

8) Bir tesisat ustası, mutfak gider hattını uzatmak için her birinin uzunluğu (4x+10) cm olan özdeş
borular kullanmaktadır. Borular uç uca eklenirken 3 cm'lik kısımları iç içe geçmiştir.
Usta, bu borulardan 6 tanesini görseldeki gibi birleştirdiğinde toplam uzunluk 285 cm
olduğuna göre bir borunun uzunluğu kaç santimetredir?

(4x + 10) cm

9) Bir otoparkta bırakılan araçlardan ilk iki saat için sabit 60 TL ücret, iki saati aşan her bir saat için
ise 25 TL ek ücret alınmaktadır.
Buna göre, otoparkta kalınan süreye bağlı olarak ödenecek toplam ücreti hesaplayan
akış şeması ile sözde kodu aşağıya yazınız.
Sözde Kod

Akış Şeması
Başla.

[s. 169]

8.

TEMA: İşlemlerle Cebirsel Düşünme ve Değişimler

10. Niyazi, yandaki tabloda verilen örneklerden hareketle
“Birinci sayı negatif ve ikinci sayı pozitif ise toplam her
zaman negatif bir sayıdır.” varsayımında bulunmuştur.
Bu varsayımın her zaman doğru olmadığını gösteren bir
karşıt örnek yazınız.

Birinci Sayı

İkinci Sayı

Toplam

−6

4

−2

−5

3

−2

−9

5

−4

−12

8

−4

11. İç içe geçebilen iki parçadan oluşan bir teleskobik süpürge
borusunda, hareketli parça sabit parçadan 15 cm daha kısadır. Boru tam açıldığında oluşan toplam uzunluk 125 cm’den
az olduğuna göre, sabit parçanın alabileceği en büyük tam
sayı değeri kaçtır?

Hareketli
parça

(x) cm

12. Yetişkinlere yönelik atölye çalışmaları düzenleyen bir
sanat atölyesi, kursiyerlerin katıldığı atölye sayısı arttıkça saatlik ücrette indirim uygulamaktadır. Aşağıdaki
tabloda, katılım sağlanan toplam atölye sayısına göre
belirlenen saatlik ücretler verilmiştir.
Katılım Sağlanan Toplam
Atölye Sayısı (x)

1 Saatlik Eğitim Ücreti (TL)

x≤5

1000

5 < x ≤ 10

800

10 < x

600

Nisan ayındaki atölye çalışmalarına Onur 4 saat, Emel 7 saat, Furkan 10 saat ve İlayda 12 saat
katılmıştır.
Buna göre toplamda en çok ücreti ödeyen kursiyer, en az ücreti ödeyen kursiyerden kaç
TL fazla ödemiştir?
A) 3200
Ek Ölçme ve
Değerlendirme
Soruları

B) 3600

C) 4000

D) 4200

[s. 170]

