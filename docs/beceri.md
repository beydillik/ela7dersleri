# Beceri Atölyesi — Matematik Faz 1 (6 Aralık 2026; 2. tur aynı gün)

Ela tam sayılarda toplama ve çıkarmayı bilmiyor, işlemi tahminle seçiyor (Kemal, 6 Aralık 2026). Amaç: mantığını tam anlamasa da kuralı
uygulayarak çözebilmesi. Matematik planının ilk fazı (sonra: İşlem Dedektifi, kesir kuralları, 1. tema İzle "Pisi çözüyor").

## Ela'nın gördüğü
- Başlıkta **🧮 Beceri Atölyesi** (`mat1/#beceri`; `ders.json` → `"beceri": {"botKonu": "u1k6"}`). Konu dosyası yok; sorular motordaki üreticiden, her turda yeni.
- **Pisi'nin kural kartı** (öğretmenin "işaretler aynıysa topla" kuralı ve u1k6 ile aynı söz): 1) Çıkarma varsa toplamaya çevir — ikinci sayının
  işaretini değiştir; 2) İşaretler aynıysa topla, işareti koru; 3) İşaretler farklıysa büyükten küçüğü çıkar — işaretsiz bak, büyüğün işaretini koy.
  Soru ekranında kart hep yanda (geniş ekranda yapışkan), ilgili satır yanar.
- **4 seviye:** 1 aynı işaret (çoğu eksi + eksi), 2 farklı işaret, 3 çıkarmayı çevir (hep çıkarma), 4 karışık. Sayılar 1–9, 4. seviyede 1–12.
  Son 24 soru tekrar gelmez.
- **Tur:** 8 soru. Seviye açma: o seviyede en az 2 tur ve son 2 turda doğru (ikinci denemede doğru dahil) ≥ %80 (Okuma Atölyesi ile aynı kural, `sonIki`).
- **Cevap tuş takımıyla** (şık yok: tahminle tutturulamaz; virgül tuşu yok, en çok 3 hane).
- **Kademeli adım (Kemal'in seçimi (a)):** soru önce adımlarla gelir — çıkarmada "Çıkarmayı toplamaya çevir. Hangisi doğru?" (yanlış seçenek:
  işareti çevirmeden toplamak), sonra "İşaretlere bak: … Aynı mı, farklı mı?" (Aynı → topla / Farklı → çıkar). Adımda yanlışta kartın satırı yanar,
  kısa ipucu sesli okunur. Seviyede art arda 6 sorunun adımları ilk seferde doğruysa adımlar o seviyede kapanır (robot notu); kapalıyken son 4
  sorunun 2'si ilk denemede yanlışsa geri açılır (robot notu). Durum seviye seviye.
- **Yanlış cevap:** hata adımı bulunur ve kartın satırı yanar: `cevir` (çıkarmada işareti çevirmeden topladı: a + b), `islem` (aynı işarette
  çıkardı / farklı işarette topladı), `isaret` (sayı doğru, işaret ters), `hesap` (kural doğru, hesap yanlış). İpucu cevabı söylemez, sesli okunur.
  İkinci yanlışta doğrusu.
- **Geri bildirim:** çıkarmada "Çevirdik: 5 − (−3) = 5 + (+3) = 8"; sayı doğrusunda başlangıç noktası ve yürüyen ok ("+3 → sağa"),
  `prefers-reduced-motion` ile durur. Doğruda çabaya övgü sesli.
- **Tur sonu:** ilk denemede / ipucuyla / birlikte öğrendik; en çok zorlandığı adım robot mesajında.
- Robot (Pisi'ye sor) atölyedeyken u1k6 bağlamıyla cevaplar.
- **⚡ Hızlı görünümde (25 Aralık 2026):** beceri ve Dedektif açık konunun menüsünde, başındaki öneride ve son ekranında isteğe bağlı durur; ayrıntı `docs/izle.md` → "Hızlı / Detaylı".

## Kayıt
- Cihazda `ela7:mat1:beceri` = `{sev: {no: {turlar: [{t, d, n, i, h}], gecti}}, adim: {no: {acik, son, nson}}, son: [son 24 soru]}` (buluta eşitlenir).
- Olaylar: `beceri-ac`, `beceri-basla`, `beceri-soru` (soru, cevap, sonuc 1/2/0, hata, adimli, sureSn), `beceri-adim-sec`, `beceri-adim`
  (kapandi/acildi), `beceri-tur` (dogru, ilk, toplam, sureDk, hatalar). `bolum` ve `konu` = `beceri`.
- Veli Paneli → Matematik: seviye seviye tur, son tur, adımlar kapandı mı; son 30 günde ilk yanlışın adımı dağılımı.
- Bakılacak: hangi hata adımı baskın (kart satırı işe yarıyor mu), adımlar kapandıktan sonra ilk deneme doğruluğu, soru başına süre,
  geri açılma sayısı, Kemal'in gözlemi (sıkılıyor mu, ödevde kartı kendisi kullanıyor mu). Eşikler (8 soru, %80, 6/4/2) kalibre değil.

## Test
`python3 araclar/beceri/test_beceri.py` (yerel sunucu 8765; 37 kontrol: düğme, kilitler, adımlar, teşhisler, sayı doğrusu, tur sonu, seviye açma,
adımların kapanması/açılması, olaylar, robot bağlamı, dar ekran, Veli Paneli).

## 2. tur (6 Aralık 2026, Kemal'in geri bildirimi)
- **Beceri konunun önünde:** Ara Durak geriye tekrar yaptırır, beceri konuya hazırlar. Menüde ilgili konunun hemen önünde 🧮 satırı
  (`ders.json` → `beceri.once`, `beceri.ad`), ✓ son seviye geçilince, "tekrar zamanı" 3 → 10 → 30 gün (başarısız tekrar → 2 gün; `ela7:mat1:beceri` → `tekrar`).
  Becerisi önünde olan konuda Öğren'de Hazır mısın? yok (beceri hazırlıyor); Konuya Bak'taki "Önce Hatırla" duruyor.
- **Eşik %75** (iki turda 16 soruda 12 doğru; %70 ile aynı sonuç). Bir seviyede 4 tur geçilemezse "Önce birlikte bakalım": Pisi iki örneği
  adım adım çözer (`runCozum`), sonra tur. 6 Aralık 2026'dan beri animasyonlu seviyede önce o seviyenin İzle bölümü (docs/izle.md → "Beceri Atölyesi ↔ İzle").
- **İşaret sayının parçası:** kartta ★ satırı (İşaretsiz sayı artıdır: 5 = +5; parantez sayıyı korur). Her soruda **sayı kapsülü** satırı
  (işaret sayıya yapışık, işaretsiz artıda soluk "+", işlem işareti gri ve dışarıda). Çıkarmada çevirince **↓ ikinci satır**: değişen işaretler
  fosforlu, Pisi yeni satıra iner. Adım 1 seçenekleri de kapsüllü.
- **0. seviye "Sayıyı tanı"** (hesap yok, 8 soru): işlemdeki iki sayıya dokun (işlem işaretine dokununca uyarı; dokunulan sayı kapsüle döner),
  "… sayının işareti ne?" (çoğu işaretsiz artı), "Sarı çerçeveli işaret sayının işareti mi, işlem işareti mi?" (−, + ve (+5) işaretleri).
  1. seviye 0. seviye geçilince açılır (ilerlemesi olan seviye hep açık).
- **Matematik Öğren sade** (`ders.json` → `"ogrenSade": true, "isinma": false, "eskiKonu": false`; bütün mat1 konuları): bilgi kartları aynen;
  Isınma yok, Test'te "Eski konudan" yok, "Sıra sende" olan kavramda ayrıca kavram sorusu yok (sende'nin ilk boş adımı kavramın sonucu sayılır),
  ara Hatırlayalım yok. 1. tema 25–31 → 20–24 adım, bütün mat1 776 → 666. Eski kayıtlı adım (`adim:<konu>`) bir kez aynı adıma taşınır
  (`ogrenPos`, `adim-v:<konu>`), kaldırılan adımdaysa sıradaki karşılığına.
- **Konuya Bak slayt (bütün dersler):** giriş (+ çalışma kâğıdı, Önce Hatırla) → kavramlar ikişer → gruplar + Biliyor musun → (Kelime Duvarı) →
  Akılda Kalsın + Merak Kutusu. Önceki/Sonraki, noktalar (dar ekranda yalnız sayı), "Hepsini tek sayfada göster" (`ela7:bak-hepsi`),
  sınıf modunda tek sayfa, baskıda hepsi. "Sıradaki" son slaytta görünür. Ara Durak'tan "Konuda bak" doğru slaytı açar. Olay `bak-slayt`.

## 3. tur (6 Aralık 2026, Kemal'in geri bildirimi)
- **Seviye tek turda açılır** (bir turda %75; `BC_MIN_TUR = 1`). Eski kayıtta eşiği geçmiş turu olan seviye açılışta geçilmiş sayılır.
- **Pisi anlatıyor:** her seviyeye ilk girişte (sonra seviye kartındaki "🔊 Pisi anlatsın") 4–5 cümlelik anlatım (`BC_ANLAT`): örnek üzerinde kapsül,
  okla dönüşüm, sayı doğrusu; alt yazıda önemli sözler fosforlu, kartın satırı yanar; ses yoksa süreyle ilerler; "Baştan dinle", "Atla". Kayıt `k.anlat`,
  olay `beceri-anlat`. Soru sırasında adım soruları ve 0. seviye soruları da sesli (Veli Paneli → kartları robot okusun kapalıysa okunmaz).
  Ses şimdilik tarayıcı sesi; cümleler sabit olduğu için ileride Pisi'nin ücretli sesiyle üretilebilir.
- **🎬 Animasyon ve Beceri sayfası** (`#animasyon`; becerisi olan derste başlık "Animasyon ve Beceri", Fen'de "Animasyonlar"): ders sırasıyla beceri
  satırları (konunun önünde) ve animasyonlu konular. **▶ Sırayla tekrar et**: hepsi arka arkaya açılır (beceride en yüksek açık seviyeden bir tur,
  hepsi geçildiyse karışık; animasyonda Hızlı Tekrar), her parçanın sonunda "Sıradaki: … →" ve "x / n". Olaylar `tekrar-sira`, `tekrar-sira-bitti`.

## İşlem Dedektifi (Faz 2, 6 Aralık 2026; tam sayı bağlamları)
Ela problemde hangi işlemi yapacağını tahminle seçiyor. Dedektif hesaptan **önce** sorar. `mat1/#dedektif`; `ders.json` → `"dedektif": {"sonra": "u1k6", "ad", "botKonu": "u1k6"}`
(`sonra`: konunun arkasında; `once` da çalışır). **Yer (Kemal, 6 Aralık 2026 gece):** beceri konudan önce hazırlar → konu → Dedektif konudan sonra o konunun
problemleriyle çalıştırır. Tam sayı parçası u1k6'nın arkasında; sonraki parçalar kendi konularının arkasında ayrı satır (çarpma/bölme → u1k7, kesirli → u1k11,
karışık → u1k12). Animasyon ve Beceri sayfasında ve "Sırayla tekrar et"te konudan sonra bir parça, Beceri sayfasının altında "Konudan sonra" bağlantısı. Başlıkta ayrı düğme yok. Beceri 3. seviye (Çıkarmayı çevir) geçilmediyse seviye sayfasında öneri (kilit değil).
- **Kitabın kalıbı:** son durum = başlangıç + değişim ((−4) + (+2), s. 63; (−175) + 100, s. 67); fark = büyükten küçüğü çıkar ((+10) − (−6), s. 66);
  işaret kelimeleri s. 20 (altı, borç, gider, zarar → eksi; üstü, alacak, gelir, kâr → artı). Değişimi eksi olan problemde geri bildirimde
  "Bunu 3 − 5 diye de yazabilirsin; sonuç aynı." notu (öğretmen böyle yazarsa çelişmesin).
- **Dedektifin kartı:** 1) Her sayıya işaretini ver 2) Son durum: başlangıç + değişim 3) Fark: büyükten küçüğü çıkar (fark hep artıdır)
  4) Önce tahmin et, sonra hesapla. Hesap adımında yan kart Pisi'nin kural kartına döner.
- **Seviyeler:** 0 İşaretini bul (8 soru: "deniz seviyesinin 8 metre altı" → tuşla −8), 1 Son durum, 2 Fark, 3 Karışık (3 + 3). Tur 6 problem;
  bir turda %75 ile sonraki seviye; son seviyeden sonra tekrar zamanı 3 → 10 → 30 gün. Her seviyeye ilk girişte "Pisi anlatıyor" (tarayıcı sesi).
- **Problem akışı:** problem metni (işaret kelimesi altı çizili, soru kısmı sarı; robot okur, 🔊 ile yeniden) → **1. Ne soruluyor?** (Son durum /
  Fark; iki şık, tek yanlışta doğrusu gösterilir) → **2. İşlemi seç** (üç kitap yazımı: doğru, değişimin ya da başlangıcın işareti ters / fark
  için küçükten büyüğü ya da toplama; iki yanlışta gösterilir) → **3. Tahmin** (daha sıcak/soğuk, yukarıda/aşağıda, çok/az para…; fark artı) →
  **4. Hesap** (tuş takımı; kapsül + farkta çevirme satırı; yanlışta Beceri'nin `bcHata`/`bcIpucu`'su) → anlam satırı ("−17 m → deniz seviyesinin
  17 metre altı"), tahminin tuttuğu, sayı doğrusu.
- **Bağlamlar:** sıcaklık, asansör/kat (zemin 0, otopark eksi), deniz seviyesi (dalgıç, martı/balık), okul kartı (yükledi/harcadı, borç), yarışma
  puanı. Sayılar küçük (para onluk). Turda aynı bağlam en çok 2 kez, son 30 problem tekrar gelmez.
- **Sonuç:** 1 = bütün adımlar ilk seferde, 2 = cevap bulundu, 0 = işlem ya da cevap gösterildi. Seviye açma 1 + 2 ile.
- **Kayıt:** `ela7:mat1:dedektif` = `{sev: {no: {turlar, gecti}}, son, tekrar, anlat}` (buluta eşitlenir). Olaylar `dedektif-ac`, `-anlat`, `-basla`,
  `-adim-sec` (adim: neden / ifade / tahmin), `-soru` (tip, baglam, islem, cevap, sonuc, hata: "neden,ifade,tahmin,hesap:<adım>" sırayla),
  `-tur`. `bolum` ve `konu` = `dedektif`. Veli Paneli → Matematik: seviye turları, son 30 günde ilk yanlışın adımı.
- **Bakılacak:** hangi adım baskın (ne soruluyor mu, işlem yazımı mı, hesap mı); fark sorularında `ifade` hatası "sira" mı (küçükten büyüğü);
  tahmin adımı gereksizleşirse kademeli kapatma (Beceri'deki gibi) düşünülebilir. Eşikler kalibre değil.
- **Sonra (aynı beceriye):** kesir bağlamları ve çarpma/bölme ("eşit gruplar, …'inin …'si → çarpma; paylaştırma, kaç tane sığar → bölme"),
  işaret çarpımı ve payda kapısı bitince; u1k12'den önce tamamlanır.
- **Test:** `python3 araclar/beceri/test_dedektif.py` (39 kontrol).

## Menüde seviyeler ve Matematik'te Tekrar yok (6 Aralık 2026 gece, Kemal)
- **Seviye satırları:** Beceri ya da Dedektif açıkken menüde satırının altında seviyeler (✓ geçti, ◐ başladı, kilitli); turda, anlatımda, animasyonda bulunulan
  seviye işaretli (`S.bcSev`, `S.dtSev`; `sevAltHTML`). Satıra dokununca o seviye açılır (ilk girişte anlatım/animasyon kuralı geçerli).
- **`ders.json` → `"tekrarYok": true` (mat1):** konuda Tekrar sekmesi (Hafıza Kartları, Eşleştir, Gruplayalım) ve Ara Durak'ta Oyunlar sekmesi yok
  (Kemal: matematiği ezbere çeviriyor, Ela zorlanıyor). Akış Öğren → Konuya Bak → Test; test sonucunda "Konuya Bak'a dön". Eski kayıtlı "tekrar" sekmesi Öğren'e döner.

## Uzman geri bildirimi sonrası (7 Aralık 2026; Kemal onayladı)
Brifing → bağımsız uzman (ortaokul matematik öğretmeni + DEHB öğrenme uzmanı) değerlendirmesi. Yapılanlar:
1. Dedektif'te fark kuralı "büyük sayıdan küçük sayıyı **işaretleriyle** çıkar" (Beceri kartındaki "işaretsiz bak, büyükten küçüğü çıkar" ile karışmasın; martıda 10 − 6 = 4 hatası).
2. Beceri 1. ve 2. seviyede 8 sorudan 2'si öbür türden (aynı/farklı işaret ayırt edilsin; "Aynı mı, farklı mı?" adımı ezbere dönmesin). Kartta iki satır da kullanılır.
3. Dedektif'te fark problemlerinde tahmin adımı yok (fark hep artı); son durumda kalır.
4. "Önce birlikte bakalım" 2 başarısız turda (`BC_TAKILDI = 2`).
5. Tur sonu: "En çok zorlandığın yer" yerine "Sıradaki hedefin".
6. Tuzak ifade: "borcunu ödedi" artı (kitap s. 67: borcu silmek → (−100) + 75); 0. seviyede ve okul kartı problemlerinde.
7. Kart başlıklarında işlemin adı ("Toplama ve çıkarmada"): u1k7'de çarpma kuralı ("aynıysa artı") gelince karışmasın.
Ertelenenler (kayda göre): sonucun işaretini soran ek adım, kayan pencere eşiği; "başlangıç neydi?" problem tipi ve "ikinci sayı" → "eksiden sonraki sayı" sözü (u1k12 ile). Reddedilen: oturum başı ısınma (Kasım kararı: konsantrasyonu düşürüyor). Okuma "eksi üç" kalır (öğretmen büyük olasılıkla böyle okuyor).
Plana eklenenler: denk kesir (genişletme/sadeleştirme) "Kesir parçaları"na; u1k7 becerisinde ilk adım "Bu toplama mı, çarpma mı?" ve karışık seviyede ikisi; çarpım tablosu akıcılığı (Ela katları sayarak buluyor) u1k7'den önce; payda kapısında paydaların ~%40'ı zaten eşit; u1k10 "üs = kaç kez çarpılır", u1k12'den önce "İşlem sırası"; animasyon u1k8 öncelikli, u1k7 animasyonsuz (statik örüntü kartı).
Ela'nın baştan çalışma sırası: önce tam sayı hattı u1k1 → u1k3 → u1k6 → u1k7 → Ara Durak 3, sonra rasyonel u1k2 → u1k4 → u1k5 → u1k8 → u1k9 → u1k10 → u1k11 → u1k12.

## Birden çok beceri ve u1k1 becerisi "Artı ve eksi gerçek hayatta" (7 Aralık 2026)
- **Motor:** `ders.json` → `"beceriler": [{id, once, ad, botKonu, izle?, hazirlikKalsin?}]` (eski tek `"beceri"` nesnesi de çalışır = id `toplama`). Adres: toplama `#beceri`
  (eski adres), öbürleri `#beceri-<id>`. Kayıt: `ela7:mat1:beceri` (toplama), `ela7:mat1:beceri-<id>`. Tanımlar motorda `BC_TANIM` (seviyeler, kart, anlatım, başlık,
  giriş/bitiş sözü); etkin beceri `S.bc`, `bcSec(id)`. Seviye düğmelerinin `data-bsev` / `data-banlat` / `data-bizle` / `data-bbirlikte` değeri artık seviye **no**'su (sıra değil).
  Olaylara `bc` alanı eklenir (alan yoksa toplama). Başlıktaki "🧮 Beceri Atölyesi" düğmesi ders sırasıyla bitmemiş ilk beceriyi açar. Menüde her beceri kendi konusunun önünde;
  Animasyon ve Beceri sayfasında ve "Sırayla tekrar et"te ayrı parça; beceri sayfasının altında öbür becerilere bağlantı; Veli Paneli'nde her beceri ayrı bölüm.
- **u1k1 becerisi** (`id: isaret`, u1k1'in önünde, robot u1k1 bağlamıyla): kart 1) Altı, borç, gider, zarar → eksi (azaldıysa da: düştü, kaybetti, harcadı, aşağı indi)
  2) Üstü, alacak, gelir, kâr → artı (arttıysa da: yükseldi, kazandı, yükledi, borcunu ödedi) 3) Deniz seviyesi, zemin kat, 0 °C başlangıç çizgisi: 0; sıfırın işareti yoktur;
  eksiler (negatif) solda, artılar (pozitif) sağda ★) İşaret sayının parçasıdır (toplamadaki sözle aynı). Kalın kısımlar u1k1 kartıyla birebir.
  - **1. seviye Kelimeden sayıya:** 8 ifade (4 eksi, 3 artı, 1 sıfır; üretici İşlem Dedektifi'nin 0. seviyesiyle ortak `dtTaniUret`). Kademeli adım "‹kelime› hangi işareti verir?"
    (sıfırda yok; 6 art arda → kapanır, kapalıyken 4'te 2 yanlış → açılır), sonra tuşla tam sayı. Hata: `kelime` (işaret ters), `sifir`, `sayi`. Doğruda kapsül;
    konum ifadesinde sayı doğrusunda nokta (|sayı| ≤ 12), değişim ifadesinde (`degisim: true`: düştü, kazandı…) nokta yok, "Bu bir değişim" notu (uzman kontrolü: değişimi konum gibi göstermesin).
  - **Sayıyı tanı burada değil** (7 Aralık sabah, Kemal uzman önerisini onayladı): işlem görülmeden çift eksi yük bindiriyordu; toplama becerisinin 0. seviyesi olarak kaldı.
    Orada ilk iki soru kolay (3 + (−5)); sarı çerçeve sorusunda ikinci artı sayı parantezli ((+3)), "5 − 3"teki iki doğru cevap olmasın. Kartta ★ satırı yok.
  - Tek seviye; beceri tamam = 1. seviye geçildi. Tekrar zamanı 3 → 10 → 30 gün. "Önce birlikte bakalım" yerine "Pisi bir daha anlatsın".
  - `hazirlikKalsin: true`: u1k1'in Hazır mısın?'ı (sayı doğrusu, karşılaştırma, fark) kalır; beceri başka şeyi hazırlıyor.
- **Düzeltilen eski hata:** `bcKayit.get()` `anlat` alanını döndürmüyordu; "Pisi anlatıyor" her girişte yeniden açılıyor ve tur sonunda kayıt siliniyordu. Artık yalnız ilk girişte.
- Ortak üreticide ifadeler netleşti ("X TL gider yazıldı", "X TL alacağı var", "X TL kâr etti", "0 °C (sıfır derece)"); "0 °C'un" → "0 °C'nin" (Dedektif dahil).
- **Test:** `python3 araclar/beceri/test_beceri_isaret.py`; `test_beceri.py` 1. ve 2. seviyede ilk soru türünü tura yeniden başlayarak seçiyor (8 sorunun 2'si öbür türden olduğu için eskiden ara sıra düşüyordu).
- **Uzman kontrolünden açık kalan:** dikey bağlamlarda (deniz, kat, termometre) dikey sayı doğrusu.

## u1k3 becerisi "Uzaklığı zıplayarak say" (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` içinde `{id: "uzaklik", once: "u1k3", botKonu: "u1k3", hazirlikKalsin: true}`; adres `#beceri-uzaklik`, kayıt `ela7:mat1:beceri-uzaklik`.
  `hazirlikKalsin`: u1k3'ün Hazır mısın?'ı kalır (kesir/ondalık yerleştirme maddesini beceri hazırlamıyor; Ela u1k1 → u1k3 sırasıyla çalışıyor, u1k2'yi sonra yapacak).
- **Kapsam (yalnız u1k3'ün hazırladığı):** başlangıç (referans) noktasına uzaklık, |a| = 0'a uzaklık, mutlak değeri verilen sayı (iki cevap). İki tam sayı arasındaki
  uzaklık (0'dan geçen) u1k3'te yok, u1k6'nın farkı; beceriye konmadı. Kitap s. 35–38 (kahve 200 g, çay 500 g, UME saati 14.00, AVM zemin katı, sondaj makinesi).
- **Kart** (u1k3 akılda kalsın sözleriyle birebir; başlık "Uzaklıkta ve mutlak değerde"): 1) Önce başlangıcı bul 2) Başlangıçtan sayıya birer birer zıpla,
  zıplamaları say — Uzaklık = zıplama sayısı 3) Az ya da çok, uzaklık aynı — İşareti sil, sayı kalır 4) Mutlak değer hiç eksi olmaz — iki cevap. "Büyükten küçüğü çıkar" yok (toplamadaki söz).
- **Yeni soru türü: zıplama (Kemal'in seçimi: Ela kendisi dokunur).** `uzSvg` (yaylar, Pisi, altın başlangıç halkası, `notr` etiketler 197 g gibi, `bz-ipucu` yanıp sönen nokta).
  Akış: 1) başlangıca dokun (yanlışta kartın 1. satırı) 2) sayıya kadar birer birer zıpla (atlama/ters yönde 2. satır; iki yanlışta doğru nokta yanıp söner) 3) uzaklığı tuşla yaz.
  **Kademeli:** art arda 6 soruda zıplama + cevap ilk seferde → adım kapanır (sayı doğrusunda yalnız işaret, tuş takımı hemen); kapalıyken 4'te 2 yanlış → açılır.
- **Seviyeler (tur 8):** 1 "0'a uzaklık" (ilk soru −2…−4; 5 eksi + 3 karışık) · 2 "Mutlak değer" (ilk soru |a|; |a| ×4–5, |0| bazen, "mutlak değeri m olan sayılar" ×2 — iki noktaya
  dokun, birini bulunca "Bir tane daha var!", 1 öbür tür) · 3 "Başlangıç noktası" (kahve ile başlar; kahve/çay, saat, kat/sondaj uzaklığı ×6 + **konum** ×2: "hangi kat düğmesi",
  "makinenin konumu" → işaretli cevap, zıplama yok; yer mi uzaklık mı ayırt etme).
- **Hata teşhisi:** `baslangic`, `zipla` (adımda) · `eksi` (uzaklığı eksi yazdı → 4. satır) · `sayma` (bir fazla → "Başlangıç noktasını sayma", 2. satır) · `konum` (hedef 200 iken paketin
  kütlesini yazdı → 1. satır) · `yer` (konum sorusunda uzaklığı yazdı → 3. satır) · `iki`. Tur sonu "Sıradaki hedefin" bunlarla.
- "Önce birlikte bakalım" yerine "Pisi bir daha anlatsın" (animasyon yok: u1k3 aday listesinde değil). Olaylar `beceri-soru` (`tur`: sifir/sembol/iki/ref/konum, `bag`), `beceri-adim-sec` (`adim: zipla`).
- **Test:** `python3 araclar/beceri/test_beceri_uzaklik.py` (59 kontrol).
- **Bakılacak (kayıt gelince):** zıplama adımının kaç soruda kapandığı (çok erken kapanıyorsa eşik), `sayma` hatası (başlangıcı sayma alışkanlığı), 3. seviyede `yer`/`konum` oranı.

## u1k7 bloğu: Çarpım tablosu, Çarpma ve bölmede işaret, Dedektif çarpma/bölme parçası (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler`: `{id: "tablo", once: "u1k7"}` ve `{id: "carpma", once: "u1k7"}` (ikisi de u1k7'nin önünde, bu sırayla; `hazirlikKalsin` yok:
  u1k7'nin Hazır mısın?'ı — çarpım tablosu, bölme çarpmanın tersi, eksi sayıları toplama — becerilerle aynı şeyi hazırlıyordu, kalktı). Adresler `#beceri-tablo`, `#beceri-carpma`.
- **Genel soru akışı** (`genelCiz`, `sv.genel`): soru → kademeli seçmeli adımlar → tuş takımı → teşhisli ipucu. Soru nesnesi `{k, tur, html, ses, cevap, adimlar, adimOlabilir, hata(v), son(res), satirSon, zor?, hizliSn?}`.
  Kademeli kural öbür becerilerle aynı (6 art arda → kapanır; kapalıyken adım olabilecek son 4 sorunun 2'si yanlış → açılır). "Önce birlikte bakalım" yerine "Pisi bir daha anlatsın".
- **Çarpım tablosu** (kart: 1 tekrarlı toplama "Kaç kere? Neyi? Topla" — u1k7 1. kavramıyla aynı söz; 2 sıra fark etmez; 3 bilmediğini bildiğinden bul: 5'liden başla — 7 · 8 = 5 · 8 + 8 + 8, küçük çarpan kaç tane, büyük çarpan taban; 9'luda 10'ludan bir grup eksik; 4 bölme ters çarpmadır).
  Seviyeler: 1 Kolay çarpımlar (1, 2, 3, 4, 5, 10'lular) · 2 Zor çarpımlar (6–9'lular; adım yalnız iki çarpan da 6+ iken: "Bildiğin çarpımdan başla: 5 · 8 kaç?" — şıklarda sorunun cevabı yok; 10'lu ve küçük çarpanı 5'ten az olanlarda adım yok; 2 kolay karışır) ·
  3 Bölme = ters çarpma (adım "Bölmeyi çarpmaya çevir: 7 · ? = 56"; 2 çarpma karışır). Teşhis: `topla` (a + b yazdı), `grup` (bir grup eksik/fazla), `tablo`, `bolme` ("Kontrol et: 7 · 9 = 63, daha küçük dene").
  Yanlış yapılan çarpım `ela7:mat1:beceri-tablo` → `zor` listesine girer (en çok 12), sonraki turlarda en çok 3'ü yeniden gelir, ilk denemede doğru yapılınca çıkar. Adımsız ilk denemede ≤ 6 sn (bölmede 7) doğru → "Hızlı ve doğru" övgüsü, tur sonunda sayısı.
- **Çarpma ve bölmede işaret** (kart: 1 önce işleme bak; 2 çarpma ve bölmede aynı işaret → artı, farklı → eksi; 3 toplamada başka kural — toplama kartıyla aynı söz; 4 bölme ÷, : ya da kesir çizgisi, bölen 0 olamaz).
  Her soruda 1. adım "Bu hangi işlem?" (Toplama / Çarpma ya da bölme; şık yeri karışık), 2. adım çarpmada "Aynı → sonuç artı / Farklı → sonuç eksi", toplamada "Aynı → topla, işareti koru / Farklı → büyükten küçüğü çıkar".
  Seviyeler: 1 Çarpmada işaret (6 çarpma + 2 toplama) · 2 Bölmede de aynı kural (6 bölme: ÷, :, bazen kesir çizgisi + 2 çarpma) · 3 Karışık (aynı iki sayı hem toplama hem çarpma ×2 çift + 2 bölme + 1 çarpma + 1 toplama; çiftler art arda gelmez).
  Teşhis: `islem` (çarpmada toplama yaptı ya da tersi), `isaret` (iki eksiyi çarpınca eksi yazdıysa: "Toplamada işaret korunur, çarpmada korunmaz"), `tablo`, `toplama` (Beceri'nin toplama ipucu).
  Çok çarpanda eksileri sayma beceriye konmadı (konu öğretiyor).
- **İşlem Dedektifi çoklu parça:** `ders.json` → `"dedektifler": [{id, sonra|once, ad, botKonu}]` (eski tek `"dedektif"` nesnesi de çalışır = id `tamsayi`). Adres: tamsayi `#dedektif`,
  öbürleri `#dedektif-<id>`; kayıt `ela7:mat1:dedektif` / `ela7:mat1:dedektif-<id>`; tanımlar `DT_TANIM` (sev, kart, anlat, kartAlt, baslik, giris, bitis, oneri); etkin parça `S.dt`, `dtSec(id)`.
  Olaylara `dt` alanı eklenir (alan yoksa tamsayi). Menüde her parça kendi konusunun arkasında; Animasyon ve Beceri sayfasında ve "Sırayla tekrar et"te ayrı satır; parça sayfasının altında öbür parçaya bağlantı;
  becerinin sayfasında aynı konunun arkasındaki parçaya "Konudan sonra" bağlantısı; Veli Paneli'nde her parça ayrı bölüm. Adlar: "İşlem Dedektifi (toplama, çıkarma)", "İşlem Dedektifi (çarpma, bölme)".
  Düzeltilen eski hata: tam sayı Dedektifinin hesap adımı `bcKartHTML(BC_SEV[4])` ile etkin becerinin kartını gösteriyordu (önce başka beceri açıldıysa yanlış kart); artık hep toplama kartı.
- **Dedektif çarpma/bölme parçası** (u1k7'nin arkasında; kart: 1 her sayıya işaretini ver — "kaç kez" sayısı artıdır; 2 aynı değişim tekrar ediyorsa çarp, değişimler farklıysa topla; 3 eşit parçalara ayırıyorsan ya da "kaç kere?" diyorsan böl;
  4 önce sonucun işaretini tahmin et). Seviyeler (tur 6): 1 Tekrar → çarp (4 çarp + 2 böl) · 2 Paylaştır → böl (4 böl + 2 çarp) · 3 Karışık (2 çarp + 2 böl + 2 topla). 0. seviye yok (tam sayı parçasında var).
  Akış: 1. Ne oluyor? (çarp / böl; karışıkta toplama da) → 2. İşlemi seç (doğru; değişimin işareti ters; çarpmada toplama, bölmede çarpma, toplamada çarpma) → 3. Sonucun işareti (artı/eksi) → 4. Hesap (yanda Pisi'nin çarpma kartı; toplamada toplama kartı).
  Bağlamlar: klima (s. 73), metro kartı (s. 74), maden asansörü (s. 76); dalgıç, sıcaklık, balon, oyun puanı. "Kaç kere?" problemlerinde iki eksi bölünür, cevap artı (kaç kez bindi). Cevap değişimdir; sayı doğrusunda konum gösterilmez
  (çarpmada tekrarlı toplama satırı, toplamada sayı doğrusu). Tahmin tutunca "Tahminin tuttu ✓".
- **Test:** `python3 araclar/beceri/test_beceri_carpma.py`; `test_beceri.py` ve `test_dedektif.py` sayıları güncellendi (sırayla tekrar 8 parça, iki Dedektif satırı).
- **Bakılacak (kayıt gelince):** tablo `zor` listesinin uzunluğu ve hangi çarpımlar (6–9'lular mı), hızlı doğru oranının gidişi; işaret becerisinde `islem` hatası (1. adım ezbere döndü mü) ve iki eksi çarpımında `isaret` hatası;
  Dedektif çarpmada `neden` hatasının "kaç kere?" (bölme) problemlerinde yoğunlaşıp yoğunlaşmadığı.
- **İçerik kontrolü (ayrı alt ajan, 7 Aralık 2026) sonrası düzeltmeler:** adım "sonra"ları ve işaret ipuçları cevabı söylemez ("3. adımdaki tahminine bak", "İşaretler aynı mı, farklı mı? Kartın 2. satırına bak");
  10'lu çarpımda 5'liden türetme yok; adım şıklarında sorunun cevabı yok; Dedektif'te "kaç kere" iki anlamda kullanılmaz (çarpmada "tekrar sayısı · bir seferki değişim", bölmede "soru “kaç kez?” diye soruyorsa");
  tam sayı Dedektifinin "ne kadar değiştiği → fark hep artı" sözüyle çakışmasın diye çarpma parçasının soruları "toplam değişim kaç …? İşaretiyle yaz." biçiminde, birim "derece/metre" ve cevapta "Değişim:" etiketi;
  "topla" sözü tekrarlı toplamada "art arda ekle", farklı değişimlerde "toplama (+)". Açık kalan (kayda göre): a = b gibi çiftlerde toplama/işaret teşhisinin ayrılmaması; 0 ve çok çarpanlı işlemler yok.

## u1k2 becerisi "Kesir parçaları ve denk kesir" (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` sonunda `{id: "kesir", once: "u1k2", botKonu: "u1k2"}` (listede çarpma becerilerinden sonra: başlıktaki düğme Ela'nın çalışma sırasına göre tam sayı hattından sonra açar; menüde ve Animasyon ve Beceri sayfasında ders sırasıyla u1k2'nin önünde). Adres `#beceri-kesir`, kayıt `ela7:mat1:beceri-kesir`.
  `hazirlikKalsin` yok: u1k2'nin Hazır mısın?'ı (pay–payda, denk kesir/sadeleştirme, bileşik ↔ tam sayılı, eksi sayılar sayı doğrusunda) kalktı; ilk üçünü beceri hazırlıyor, dördüncüsü u1k1 ve "Artı ve eksi" becerisinde. u1k4'ün Hazır mısın?'ı (ondalık basamaklar, 2'ye/5'e bölünebilme) kalır; genişletme/sadeleştirme maddelerini beceri de çalıştırır.
- **Kart** (başlık "Kesirlerde"; u1k2/u1k4 akılda sözleriyle): 1) Payda: bütün kaç eş parça? Pay: kaç parça aldık? (boyalı mı, boyanmayan mı?) 2) Pay paydadan büyükse bileşik kesir — böl: bölüm tam, kalan pay, payda aynı; geri: tam · payda + pay
  3) Genişlet: üstü ve altı aynı sayıyla çarp (önce paydaya bak: kaç katına çıktı? ekleme yok, çarpma var) 4) Sadeleştir: üstü ve altı aynı sayıya böl (önce 2, 3, 5; birlikte bölünemiyorsa en sade hâl).
- **Kesir kutuları (motor, genel soru akışı):** soru nesnesinde `kesir: "pd"` (pay, payda) ya da `"tpd"` (tam, pay, payda); `cevap` nesne `{t?, p, d}`, `dogru(v)`, `cevapHTML`, `cevapYaz` (olayda "3/4", "1 2/3"). Eksi tuşunun yerinde "↓ Paydaya geç" (tam sayılı kesirde "→ Paya geç"); kutuya dokunarak da seçilir; klavyede ok/Tab/"/". Boş kutu ve payda 0 uyarısı deneme sayılmaz. `q.son(res, v)` Ela'nın cevabını da alır. Tam sayı cevaplı sorular (`[[2/3]] = [[?/12]]`) eski tuş takımıyla. Sonraki kesir becerilerinde (payda kapısı, hangi kural) aynı kutular kullanılır.
- **Seviyeler (tur 8, tek turda %75):** 1 Parçayı kesirle yaz (şerit ya da pizza, payda 2–10; 6 boyalı + 2 "boyanmayan" — soruyu okuma; denk kesir de kabul) · 2 Bütünden fazla (2–3 şerit: tam sayılı ×2, bileşik ×1; `[[11/3]]` → tam sayılı ×2, `[[2 1/4]]` → bileşik ×2; 1 parça sorusu) ·
  3 Genişlet (`[[a/b]] = [[?/D]]` ×4 — bazen eksik payda —, paydayı 10/100 yap ×2 (u1k4 hazırlığı), bileşik/tam sayılı ×2) · 4 Sadeleştir (en sade hâl kutulara ×4, `[[P/D]] = [[?/b]]` ×2, genişletme ×2: çarp mı, böl mü). İlk soru seviyenin asıl türünden.
- **Kademeli adım** (öbür becerilerle aynı kural): 1 "Bütün kaç eş parça? Bu sayı payda" · 2 "Kaç şerit tamamen boyalı?" / "Payı paydaya böl: bölüm kaç, kalan kaç?" / "Önce tam ile paydayı çarp" · 3 "Paydaya bak: b → D. Kaç katına çıktı?" (çeldirici D − b) · 4 "P ve D birlikte hangi sayıya tam bölünür?" (çeldiriciler ortak bölen değil) / "Paydaya bak: kaça bölündü?". Adım sonrası metinler cevabı söylemez (içerik kontrolü).
- **Teşhis:** `ters` (pay–payda yeri), `payda` (yalnız bir rengi ya da bütün şeritleri saydı), `oku` (boyalı ↔ boyanmayan), `pay`, `tam`, `kalan`, `yer` (bölüm ↔ kalan), `bolme`, `unut` (kalanı eklemedi), `carp`, `topla` (genişletmede ekledi), `carpan`, `ayni` (yalnız birini değiştirdi), `genhesap`, `yarim` (denk ama en sade değil), `cikar`, `genis` (sadeleştirmede genişletti), `bol` (kesri aynen yazdı dahil).
- Şekil `ksSvg({n, k, m, tip})`; genişletme/sadeleştirme geri bildiriminde iki şerit (payda ≤ 24): "Parçalar küçüldü, sayısı arttı; boyalı kısım aynı." "Önce birlikte bakalım" yerine "Pisi bir daha anlatsın" (animasyon yok).
- **Test:** `python3 araclar/beceri/test_beceri_kesir.py` (42 kontrol); `test_beceri.py` sırayla tekrar 9 parça.
- **Bakılacak (kayıt gelince):** 1. seviyede `oku` ve `ters` oranı, 3. seviyede `topla` (ekleme alışkanlığı), 4. seviyede `yarim` (bir kez bölüp durma); 3. seviyede karışan bileşik soruları yükü artırıyorsa (uzman notu) çıkarılabilir.

## u1k5 becerisi "Sağdaki büyüktür" (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` sonunda `{id: "karsi", once: "u1k5", botKonu: "u1k5", hazirlikKalsin: true}` (listede kesir becerisinden sonra = Ela'nın rasyonel hattı sırası). Adres `#beceri-karsi`, kayıt `ela7:mat1:beceri-karsi`.
  `hazirlikKalsin`: u1k5'in Hazır mısın?'ı kalır (payda eşitleme ve kesirden ondalığa maddelerini beceri hazırlamıyor; o iki iş konunun ve u1k8 Payda kapısının).
- **Kapsam (yalnız u1k5'in hazırladığı):** sayı doğrusunda yer (Bilgi Kutusu s. 50), negatif < 0 < pozitif, eksiler ters sıralanır (0'a uzak olan küçük; mor karton s. 51), <, >, = sembolleri (Uygulayalım 20: boşluğa sembol),
  dikey sayı doğrusu (s. 54; uzman açık maddesi "dikey bağlamlarda dikey sayı doğrusu" burada karşılandı), sıralama. Pay/payda eşitleme ve kısa yollar (1'e, ½'ye yakınlık) yok.
- **Kart** (başlık "Karşılaştırmada"; u1k5 akılda kalsın sözleri): 1) Sağdaki büyük — dikeyde yukarıdaki büyük: daha derin, daha aşağıda, daha soğuk olan küçük 2) Negatif < 0 < pozitif — işaretler farklıysa hesap yok
  3) Eksiler ters sıralanır — iki negatiften 0'a daha uzak olan küçük: 5 < 8 ama −8 < −5 4) < küçüktür, > büyüktür, = eşittir — önce büyüğü bul; küçük sayı solda ise <, büyük sayı solda ise >.
  İçerik kontrolü: "sembolün açık tarafı büyüğe bakar / timsah ağzı" sözü kitapta yok, kullanılmadı.
- **Cevap tuşla değil (genel soru akışına eklendi):** `q.secim` = `[[etiket, değer, alt yazı?]]` (sembolde `<` küçüktür, `>` büyüktür, `=` eşittir; "Hangisi daha büyük/küçük?"te iki sayı + "İkisi eşit") — iki hak;
  `q.sira = {ogeler, hedef}` — sayılara sırayla dokun, "↶ Geri al", yanlış sırada kutu kırmızı, 0,9 sn sonra boşalır. Tahmin şansı tuş takımından yüksek; bunu kademeli adımlar ve 3 şık (= de bazen doğru) dengeliyor.
- **Yeni adım türü: sayı doğrusunda yerleştirme** (`a.nokta = {sayilar, min, max}`, motor `noktaAdim`): "Önce −2 sayısına dokun", sonra öbürü; yanlışta "Burası değil" + eksi/artı ipucu, aynı sayıda iki yanlışta yer yanıp söner (adım "gösterildi" sayılır).
- **Seviyeler (tur 8, tek turda %75):** 1 Sağdaki büyük (iki tam sayı, adım = yerleştirme; farklı işaret ×3–4, bazen eşit −4 □ −4, 0'lı ×1, "büyük" ×1, öbür tür iki eksi ×2 — biri "küçük") ·
  2 Eksiler ters sıralanır (adım "İşaretlere bak" → iki eksiyse "Hangisi 0'a daha uzak?"; iki eksi ×5 — biri −100 □ −99 gibi yakın büyük sayılar —, farklı işaret ×2, iki artı ×1) ·
  3 Kesirde ve ondalıkta da (aynı adımlar; eksi aynı paydalı kesir ×4, eksi ondalık ×1, farklı işaretli kesir/ondalık/0 ×2, %60 denk eksi kesir (=)) · 4 Sırala ve dikey (4 tam sayı ×5: küçükten büyüğe ×3, büyükten küçüğe ×2 — adım "En küçük/büyük sayı hangisi?";
  dikey ×3: deniz (balık/dalgıç yüzüyor-dalıyor, martı uçuyor), asansör ("−2. kata indi"), sabah sıcaklığı — adım "“daha soğuk” olan dikey sayı doğrusunda nerede?"). Kesirlerde tam sayıya eşit yazım (−7/7, 6/3) üretilmez.
- **Teşhis:** `isaret` (farklı işarette ters; 0'lı çiftte "Eksi sayılar 0'ın solunda"), `eksi` (iki eksi sayıda ters), `esit` (eşit değilken = ya da eşitken < >), `sembol` (iki artıda sembol ters), `oku` (büyük/küçük sorusunda ters — mesaj tek cümle: "Küçük olan soruluyor: …"),
  `sira`, `dikey`; adımlarda `yer`, `isaret`, `uzak`, `uc`, `yon`. "Önce birlikte bakalım" yerine "Pisi bir daha anlatsın" (animasyon yok).
- **Test:** `python3 araclar/beceri/test_beceri_karsi.py` (39 kontrol); `test_beceri.py` sırayla tekrar 10 parça (Sağdaki büyüktür uzaklıktan sonra, toplamadan önce).
- **Bakılacak (kayıt gelince):** 1. seviyede yerleştirme adımının kaç soruda kapandığı; 2.–3. seviyede `eksi` hatasının oranı (asıl hedef); `esit` hatası (= şıkkını rastgele seçiyor mu); sıralamada `eksi`/`isaret`; dikeyde `dikey` (soğuk = küçük eşlemesi).

## u1k8 becerisi "Payda kapısı" (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` sonunda `{id: "payda", once: "u1k8", botKonu: "u1k8"}` (listede Sağdaki büyüktür'den sonra = rasyonel hat sırası). Adres `#beceri-payda`, kayıt `ela7:mat1:beceri-payda`.
  `hazirlikKalsin` yok: u1k8'in Hazır mısın?'ı (genişletme, kesirlerde toplama, tam sayılarda toplama) kalktı; ilkini kesir becerisi, ikincisini bu beceri, üçüncüsünü toplama becerisi hazırlıyor.
- **Kapsam (yalnız u1k8'in hazırladığı):** payda aynıysa payları topla/çıkar, farklıysa önce paydaları eşitle (genişlet), sonra payları topla; eksi işareti paya aittir (payları tam sayı kuralıyla topla).
  Çıkarmayı toplamaya çevirme (işaretli çıkarma) ve tam sayılı kesirler konunun işi: 1.–3. seviyede çıkarma yalnız artı kesirlerle ve sonucu artı, 4. seviyede yalnız toplama.
- **Kart** (başlık "Kesirlerde toplama ve çıkarmada"; u1k8 akılda kalsın sözleri): 1) Kapıya bak: paydalar aynı mı? Aynıysa payda sabit, paylar toplanır (paydalar hiç toplanmaz)
  2) Paydalar farklıysa kapı kapalı: önce payda, sonra pay — ortak payda: büyük paydanın katlarını say, küçük payda da tam bölüyorsa o (u1k8 çözüm adımıyla aynı yol) 3) Genişlet: üstü ve altı aynı sayıyla çarp (kesir kartıyla aynı söz)
  4) Eksi işareti paya aittir: payları tam sayı kuralıyla topla (toplama kartıyla aynı söz).
- **Cevap kesir kutularına** (kesir becerisinin kutuları). **Yeni: işaretli kesir** (`q.isaretli`, 4. seviye): kutuların önünde işaret (işaretsizken soluk "+"), virgül tuşunun yerinde "−" — dokununca eksi olur, yeniden dokununca kalkar;
  işarete dokunmak da değiştirir; klavyede "-". Cevap `{p, d, s}`, olayda "-3/6". Denk kesir kabul (en sade hâli çözüm notunda).
- **Seviyeler (tur 8, tek turda %75):** 1 Kapı açık: payda aynı (5 toplama + 3 çıkarma; adım "Sonucun paydası kaç olur?") · 2 Kapıyı aç: büyük payda (paydası küçük olan kesir genişler ×5, paydalar ≤ 12; paydası aynı ×3) ·
  3 İki kesri de genişlet (aralarında asal paydalar ×3, 4 ve 6 gibi ortak payda çarpımdan küçük ×1, büyük payda ×1, paydası aynı ×3) · 4 Eksi kesirler (yalnız toplama; paydası aynı ×3 — ilk soru bunlardan: önce yalnız işaret kuralı —, büyük payda ×3, iki kesri de genişlet ×2; en az bir eksi kesir, sonuç 0 değil).
  Paydası aynı sorular her seviyede 3/8 (uzman: paydaların ~%40'ı zaten eşit; "Paydalar aynı mı?" adımı ezbere dönmesin). İlk soru seviyenin asıl türünden.
- **Kademeli adımlar** (öbür becerilerle aynı kural): "Kapıya bak: paydalar aynı mı?" (Aynı: payları topla / Farklı: önce paydaları eşitle) → farklıysa "Ortak payda kaç? 12'nin katlarını say." (çeldiriciler: paydaların toplamı, öbür payda; çarpım şık olarak konmaz: geçerli ama EKOK değil)
  → 2.–3. seviyede "… kesrini genişlet: 3 · 2 = 6. Pay kaç olur?" ya da "İki kesri de 6 paydalı yap. Paylar kaç olur?" (çeldiriciler: ekleyerek genişletme, genişletmeden) / paydası aynıysa "Sonucun paydası kaç olur?" →
  4. seviyede "Genişletince paylar: (−9) ve (−11). İşaretleri aynı mı, farklı mı?" (toplama kartının iki kuralı). Adım sonrası metinler cevabı söylemez.
- **Teşhis:** `payda` (paydaları topladı: 2/7 + 3/7 = 5/14, 1/2 + 1/3 = 2/5 — asıl hedef), `esitle` (eşitlemeden payları topladı, paydalardan birini yazdı), `genis` (ortak payda doğru, payı genişletmedi), `carp` (paylar ve paydalar çarpıldı),
  `isaret` (4. seviye: sonuç işareti ters), `islem` (toplama ↔ çıkarma), `ortak`, `kal` (payda aynıyken başka payda), `hesap`. Adım adları `kal`, `kapi`, `ortak`, `genis`, `isaret`. Tur sonu "Sıradaki hedefin" bunlarla (`hataAd`).
- **İçerik kontrolü (ayrı alt ajan, 7 Aralık 2026) sonrası:** 4. seviyede işaret kuralını karıştırma "İşleme bak" değil `isaret` teşhisi alıyor ve mesaj işaretlere göre ("İşaretler farklı: işaretsiz bak…" / "İşaretler aynı: topla, işareti koru"); işaretleri tamamen yok sayma da `isaret`;
  payı genişletmeme `islem`/`carp`tan önce yakalanıyor; `carp` ve `payda` mesajları paydası aynı ve çıkarma sorularına göre; "Farklı" şıkkında "işaretsiz bak" (kartla aynı söz; u1k5'in "sağdaki büyük"üyle karışmasın);
  "küçük kesir" yerine "paydası küçük olan kesir"; 4. seviyede kapı şıkkı "Aynı: payda kalır, paylara geç" (ardından gelen işaret adımında "çıkar" çıkabildiği için); ortak payda ipucu cevabı listenin başına koymuyor;
  iki kesri genişletme adımında çarpanları karıştırma çeldiricisi (1/2 + 1/3 → "2 ve 3"); 4. seviye anlatımına farklı işaretli örnek ((−3/4) + 5/8, u1k8'deki örnek). Kesirli adım metni ayrı `a.ses` ile okunuyor (genel akış: `a.ses || balonOku(a.s)`), "dörtte bir kesrini genişlet".
  4. seviyede genişletme adımı bilinçli olarak yok (işaret adımı genişletilmiş payları verir; genişletmeyi unutma son cevapta `genis` ile yakalanır).
- Çözüm notu: genişletme satırı (1/2 = 2/4), işlem satırı, "Önce payda: ortak payda 4. Sonra pay: 2 + 1 = 3.", sadeleşiyorsa en sade hâli; artı ve paydası ≤ 12 sonuçta şerit.
- "Önce birlikte bakalım" yerine "Pisi bir daha anlatsın". **Animasyon şimdilik yok** (u1k8 animasyon adayı; Ela becerinin kaydı gelince değerlendirilecek: hangi hata baskın, adımlar kapanıyor mu).
  Animasyon yapılırsa `ders.json` → beceri `izle` ile seviyelerin "▶ Önce izle"si olur.
- **Test:** `python3 araclar/beceri/test_beceri_payda.py` (36 kontrol); `test_beceri.py` sırayla tekrar 11 parça, sayfada 8 beceri satırı. Üretici `node` ile 96.000 soruda denetlendi (cevap, sıfır/eksi sonuç, adım şıkları tek doğru ve farklı, denk kabul, işaretsiz eksi cevap reddi, teşhisler).
- **Bakılacak (kayıt gelince):** `payda` hatasının seviye seviye oranı (asıl hedef: sıfıra inmeli), 2. seviyede `genis` (küçük kesri genişletmeyi unutma), 3. seviyede `ortak`, 4. seviyede `isaret`; "Paydalar aynı mı?" adımının kaç soruda kapandığı.

## u1k9/u1k11 becerileri "Hangi kural?" ve İşlem Dedektifi kesirli parçası (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` sonunda `{id: "kural", once: "u1k9", botKonu: "u1k9", ad: "Hangi kural? (çarpma)"}` ve `{id: "kuralb", once: "u1k11", botKonu: "u1k11", ad: "Hangi kural? (bölme)"}`;
  `dedektifler` sonunda `{id: "kesir", sonra: "u1k11", ad: "İşlem Dedektifi (kesirli)", botKonu: "u1k11"}`. Adresler `#beceri-kural`, `#beceri-kuralb`, `#dedektif-kesir`; kayıtlar `ela7:mat1:beceri-kural`, `-kuralb`, `ela7:mat1:dedektif-kesir`.
  Plan "Hangi kural? → u1k9/u1k11" iki parçaya bölündü (beceri yalnız o konunun hazırladığını içerir: bölme u1k10'dan sonra geliyor). `hazirlikKalsin` yok: u1k9 ve u1k11'in Hazır mısın?'ı kalktı
  (kesirlerde çarpma/çapraz sadeleştirme ve işaret bu becerilerde, tam sayılı → bileşik kesir Kesir parçaları becerisinde, bölmede işaret Çarpma ve bölmede işaret becerisinde).
- **Kartlar** (başlık "Kesirlerde: hangi işlem, hangi kural?"; u1k8/u1k9/u1k11 akılda sözleri): çarpma 4 satır — 1 önce işleme bak · 2 toplama/çıkarmada payda kapısı (payda sabit, paylar toplanır) · 3 çarpmada pay paya, payda paydaya (eşitleme yok, önce çapraz sadeleştir) ·
  4 çarpmada önce işaret, sonra kesir. Toplamadaki işaret (eksi işareti paya aittir; aynıysa topla, işareti koru) 2. satırda: çarpmanın "aynı işaret → artı"sıyla aynı satırda durmasın. Bölme 5 satır — aynı 1–3 + 4 "Bölme: içinde kaç tane sığar? Koru, çevir, ters çevir" (birinci sayıyı koru, ÷ yerine · yaz, ikinciyi ters çevir; işaret aynı kalır) + 5 çarpma ve bölmede işaret. Satır numaraları motorda `KR_M`.
- **Her soruda 1. adım "İşleme bak. Hangi kural?"**, 3 şık (Payda kapısı / Pay paya, payda paydaya / çarpmada "Paydaları eşitle, sonra payları çarp" — Ela'nın gerçek hatası —, bölmede "Koru, çevir, ters çevir"). Eksi çarpmada 2. adım işaret ("Önce işaret, sonra kesir"); bölmede önce "Bölmeyi çarpma yap" (doğru / ikisini de çevirdi / hiç çevirmedi), sonra işaret. Toplama/çıkarma soruları Payda kapısının üreticisinden (`pdSoru`; `krPd` başına kural adımını ekler, satırları bu karta çevirir).
- **Seviyeler (tur 8, tek turda %75):** çarpma 1 Pay paya, payda paydaya (5 çarpma — adım "Sonucun paydası kaç olur?" — + 3 paydası aynı toplama/çıkarma: aynı soru "payda aynı kalır" cevabıyla) · 2 Önce çapraz sadeleştir (4 çapraz — adım "Hangi iki sayı birlikte sadeleşir?", tek çapraz çift, yanlış şıklar sadeleşmeyen çiftler — + 1 düz + 3 toplama, biri büyük payda) ·
  3 Önce işaret, sonra kesir (işaretli kutu; 4 eksi çarpma — adım "Sonuç artı mı, eksi mi?" —, 1 tam sayı · kesir (u1k9: 4 · (−3/25)), 3 eksi kesir toplama). Bölme 1 Ters çevir (5 ters: kesir, bileşik, tam sayı, eksi; işaretli kutu — + 3 "kaç tane sığar?" 6 ÷ 1/2, tuş takımı, adım "Bir bütünün içinde kaç tane …?") ·
  2 Koru, çevir, ters çevir (5 bölme — adım "Bölmeyi çarpmaya çevir" (doğru / ikisini de çevirdi / birinciyi çevirdi), biri tam sayı ÷ kesir (tam sayı sonuç, tuş), biri kesir ÷ tam sayı — + 2 çarpma: ters çevirme yok + 1 paydası aynı toplama) · 3 Karışık ve işaret (4 bölme, 2 çarpma, 2 eksi kesir toplama).
  Sonuç tam sayıysa tuş takımı, değilse kesir kutuları; denk kesir kabul (çözüm notunda en sade hâli ve "Senin cevabın da doğru: denk kesir").
- **Teşhis:** çarpma `islem` (topladı), `paydacarp` (paydaları topladı / payda aynıyken paydayı çarpmadı), `esitleme` (paydaları eşitledi), `bol` (ters çevirdi), `isaret`, `hesap`; bölme `cevir` (ters çevirmeden çarptı), `birinci` (birinciyi çevirdi), `ikisi`, `ters`, `tersisaret`, `sigar`;
  toplama soruları Payda kapısının teşhisleri (`payda`, `carp`, `esitle`, `genis`…). Tur sonu "Sıradaki hedefin" `hataAd` ile. Toplamadaki işaret hatası `topisaret` (2. satır).
- **Dedektif kesirli** (kart: 1 bir çokluğun kesri kadarı soruluyorsa çarp — sayının kesri = sayı · kesir, kesirden sonra …'i/…'si/…'ü eki; aynı miktar tekrar ediyorsa da 2 "içinde kaç tane sığar?" ya da eşit paylaştırma → böl, önce toplam yazılır 3 toplam soruluyorsa topla, kalan soruluyorsa çıkar 4 hesapta Pisi'nin kuralı). "Parça" sözü kurala konmadı (çarpmada, bölmede ve toplamada üç anlama geliyordu).
  Seviyeler (tur 6; ilk problem seviyenin asıl türünden): 1 Kesri kadarı → çarp (4 + 2 böl) · 2 Kaç tane sığar → böl (4 + 2 çarp) · 3 Karışık (2 çarp, 2 böl, 2 topla/çıkar). Akış: 1. Ne oluyor? → 2. İşlemi seç (doğru / ters işlem / sıra ya da toplama) → hesap (yanda "Hangi kural? (bölme)" kartı, teşhis `krSoru`/`pdSoru`'dan; kesir kutuları ya da tuş). Tahmin adımı yok. Miktar soruluyken eksi cevap: "Burada değişim değil, miktar soruluyor: cevap artı."
  Bağlamlar kitaptan ve benzerleri: harçlığın [[1/5]]'i (s. 91), halı/robot süpürge, köstebek (s. 89), süt, kumaş; sirke şişeleri (s. 102), kablo, kurdele (u1k11 testi), pizza ve su paylaştırma; ödev saati, kumaş, şişede kalan su. Miktarlar artı.
- **Ses:** kesirli metinler kelimeyle okunur (`krSay` = `mathSay(balonOku(…))`; "4'te 1'ini"); adım metninde kesir varsa `a.ses`.
- **Test:** `python3 araclar/beceri/test_beceri_kural.py` (55 kontrol; içinde üretici denetimi: 2 parça × 3 seviye × 300 tur, Dedektif 900 tur). `test_beceri.py` sırayla tekrar 14 parça, sayfada 10 beceri satırı; `test_dedektif.py` 3 Dedektif satırı.
- **Bakılacak (kayıt gelince):** çarpmada `paydacarp`/`esitleme` (toplama kuralını çarpmaya taşıma) ve bölmede `cevir`/`birinci` oranı; 1. adım ("Hangi kural?") kaç soruda kapandı; Dedektif'te `neden` hatasının çarp ↔ böl arasında yoğunlaşması; 3. seviyelerde yük.
- **İçerik kontrolü (ayrı alt ajan, 7 Aralık 2026) sonrası:** "Ne oluyor?" şıklarında "biri ayrılıyor" sözü "sütün 3/4'ünü içti" gibi çarpma problemlerinde de doğru okunuyordu → şıklar "kesri kadarı soruluyor / toplam soruluyor → topla · kalan soruluyor → çıkar"; kurdelede "Her … için" vurgusu kalktı (köstebeğin "her dakika" → çarp ipucuyla çakışıyordu);
  ipuçları köstebek (tekrar) ve çıkarma problemine göre ayrıldı; sade olmayan kesir ve gerçek dışı küçük miktar (3 cm kumaş, 50 ml su) üretilmiyor; "ters çevir" ile u1k8'deki "çıkarmayı çevir" karşıtlığı anlatımda ve `tersisaret` mesajında açıkça söyleniyor;
  kart örneğinde ayraç "·" yerine "|" (çarpma gibi okunuyordu; Çarpım tablosu kartında da düzeltildi); "Sadeleşen varsa önce çapraz sadeleştir"; "Tam sayının paydası 1'dir" kartta ve 3. seviye anlatımında; "m²" metinde "metrekare".
  **Açık (Kemal'e):** u1k8 konu dosyasında "İşaretini ters çevir, toplamaya geç" sözü bölmenin "ters çevir"iyle karışabilir; Matematik projesinde "İşaretini değiştir" yapılması önerildi.

## u1k10 becerisi "Üs = kaç kere çarpılır" (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` içinde `{id: "us", once: "u1k10", botKonu: "u1k10", ad: "Üs = kaç kere çarpılır"}` (listede "Hangi kural? (çarpma)" ile "(bölme)" arasında: Ela'nın sırası u1k9 → u1k10 → u1k11). Adres `#beceri-us`, kayıt `ela7:mat1:beceri-us`.
  `hazirlikKalsin` yok: u1k10'un Hazır mısın?'ı (art arda çarpma, çok çarpanda eksileri say, kesirlerde çarpma) kalktı; üçünü beceri çalıştırıyor.
- **Kart** (başlık "Üslü ifadelerde"; u1k10 akılda sözleri): 1 Kaç kere çarpıldı? Üste yaz (taban altta, üs üstte; çarpı işaretlerini değil sayıları say) · 2 5⁴, 5 · 4 değildir! Uzun yaz, ikişer ikişer çarp (üs 1 → sayı kendisi; 1 hep 1, 0 hep 0) ·
  3 Eksi tabanda eksileri say: çift üs artı, tek üs eksi (parantez yoksa eksi dışarıda: −3² = −9) · 4 Kesrin kuvvetinde pay da payda da kuvvetlenir.
- **Seviyeler (tur 8, tek turda %75; değerler ≤ 999, 6–9 tabanı yalnız kare):** 1 Kaç kere çarpıldı? (4 değer — adım "Uzun yaz" (doğru / taban · üs / toplama) —, 1 uzun yazılıştan üs, 1 taban mı üs mü, 1 özel (1ⁿ, 0ⁿ, a¹), 1 düz çarpma — adım "Burada üs var mı?") ·
  2 Eksi taban: eksileri say (5 eksi taban — "Uzun yaz" + "Taban eksi, üs n. Sonuç artı mı, eksi mi?"; (−1)ⁿ büyük üsle —, 2 parantezsiz −a² — adım "Parantez var mı? Üs kime ait?" —, 1 artı taban) ·
  3 Kesrin kuvveti (5 kesir + 2 eksi kesir, işaretli kutu, adım "Uzun yaz" (doğru / kesri üsle çarpmak / yalnız payı kuvvetlendirmek); kesirlerin ~%75'i kare, küp yalnız payı 1 ya da paydası ≤ 4 olanlarda; + 1 eksi taban).
- **Teşhis:** `carp` (taban · üs: 5³ = 15), `ters` (taban ile üs yer değişti), `eksik` (bir tane eksik/fazla çarptı), `nokta` (üssü sorarken çarpı işaretlerini saydı), `taban`, `deger`, `ad`, `ozel`, `duz` (düz çarpmada üs aldı), `isaret`, `parantez` (−3² için +9), `payda` / `pay` (yalnız birini kuvvetlendirdi), `hesap`.
- **İçerik kontrolü (ayrı alt ajan; 9000 tur, cevapların hepsi doğru) sonrası:** "bir eksi artar" → "bir eksi tek kalır" ("artı" ile karışmasın); eksi tabanda teşhis mesajı tabanı parantezli söyler; eksi kesirde yanlış şıklar da parantezli (doğru şık parantezden tanınmasın);
  **"kaç kere" çakışması** (Çarpım tablosu: "Kaç kere? Neyi? Topla"): beceride çıplak "n kere çarp" yok — "n tane … çarpılır", "n kere yaz"; 1. seviye anlatımında karşıtlık ("5 · 4 dört tane beşi toplar, 5⁴ dört tane beşi çarpar"); tek söz "ikişer ikişer çarp" (konunun sözü);
  özel taban teşhisi sonucu söylemiyor; seslendirmede "parantez içinde eksi 2, üssü 3"; kesirde paydayı üsle çarpma `carp`; 3. seviye yükü azaltıldı; "üsse kuvvet de denir" 3. seviye anlatımında.
- **Test:** `python3 araclar/beceri/test_beceri_us.py` (28 kontrol; içinde üretici denetimi 3 seviye × 400 tur). `test_beceri.py` sırayla tekrar 15 parça, sayfada 11 beceri satırı.
- **Bakılacak (kayıt gelince):** 1. seviyede `carp` (5⁴ = 20) oranı ve "Uzun yaz" adımının kaç soruda kapandığı; 2. seviyede `isaret` ve `parantez`; 3. seviyede `payda`. Ertelenen: eksi taban üs 1 ((−1923)¹), −(4)⁴ biçimi; 3. seviyede ayırt etme yalnız 1 tam sayı soru.

## u1k12 becerisi "İşlem sırası" ve İşlem Dedektifi karışık parçası (7 Aralık 2026)
- **Yer:** `ders.json` → `beceriler` sonunda `{id: "sira", once: "u1k12", botKonu: "u1k12", ad: "İşlem sırası"}`; `dedektifler` sonunda `{id: "karisik", sonra: "u1k12", ad: "İşlem Dedektifi (karışık)", botKonu: "u1k12"}`.
  Adresler `#beceri-sira`, `#dedektif-karisik`; kayıtlar `ela7:mat1:beceri-sira`, `ela7:mat1:dedektif-karisik`. `hazirlikKalsin` yok: u1k12'nin Hazır mısın?'ı (işaret kuralları, payda eşitleme, üs ve eksi) kalktı; üçü de önceki becerilerde.
- **Kart** (başlık "Çok adımlı işlemlerde"; u1k12 kavram kartlarıyla birebir, kitap s. 109, 111): 1 Merdiveni yukarıdan in: üs, parantez, çarp-böl, topla-çıkar (her adımda tek işlem, ifadeyi yeniden yaz) · 2 Önce parantezin içi (parantezin üssü varsa önce içi; (−3) yalnız işaret) ·
  3 Kardeşler: soldan sağa · 4 Kesir çizgisi: önce üst, sonra alt, en son böl.
- **İfade motoru** (`esTok`, `esAgac`, `esSiradaki`, `esYerine`, `esAdaylar`; Dedektif de kullanır): dizge yazımı `"2 + 3 * 4"`, `"(2 + 1)^2"`, `"(-3)"` (işaret parantezi), kesir çizgisi `{ust, alt}`. Sıradaki işlem: çocukları sayı olan düğümlerden parantez derinliği · 10 + öncelik (üs 3, çarp-böl 2, topla-çıkar 1) en büyük, eşitse soldaki.
  Kalıplar üs ile parantez içi işlemi aynı düzeyde birlikte üretmez (kitabın "üs, parantez" sırası ile "parantezin kuvveti → önce içi" kuralı çakışmasın).
  Teşhis için yanlış sıralar da hesaplanır: `sira` (öncelik yok, soldan sağa; üs o ana kadarki sonuca: 2 + 3² → 25), `kardes` (aynı öncelikte sağdan), `parantez` (parantezsiz), `us` (üssü çarpmak), `cizgi` (kesir çizgisi yokmuş gibi), ayrıca `isaret`, `hesap`.
- **Adım** (kademeli, öbür becerilerle aynı kural): "Önce hangi işlem?" / "Sıradaki işlem hangisi?" — şıklar parantezler çıkarılmış düz dizide yan yana iki sayı + işlem (ya da üslü sayı): doğrusu sıradaki işlem, öbürleri Ela'nın tipik seçimleri (soldaki toplama, parantezi aşan çift, üssü unutan çift, kardeşte sağdaki).
  Ağaçta ayrı ve şimdi yapılabilir bir işlem (13 − 8 + 5 · 4'te 13 − 8; 7² − 2 · 3'te 2 · 3) yanlış şık yapılmaz: önce yapılsa da sonuç değişmez, Ela haksız yere yanlış sayılmasın. Parantezin üssünde yanlış şık "b²" (üssü parantezden önce almak).
  En çok 2 adım; son işlemi Ela hesaplar. Doğru seçince seçilen işlemin sonucu ve yeniden yazılmış ifade (sonuç fosforlu); 3. seviyeden sonra ikinci adımda sonuç gösterilmez ("Hesabı sen yap"). Kesir çizgisinde tek adım "Önce ne yapılır?" (üst ve alt, en son bölme / önce bölme: 7 ÷ 3 / önce üst, sonra bölme; alt tek sayıysa iki şık), üst ve altı Ela hesaplar.
- **Seviyeler (tur 8, tek turda %75; ilk soru asıl türden):** 1 Önce çarp-böl (6: a + b · c, a − b · c, a + b ÷ c, a − b ÷ c, a + b · c − d; + a · b − c ve a − b + c) · 2 Kardeşler: soldan sağa (6: a ÷ b · c, a − b + c, a − b − c, a ÷ b ÷ c, a ÷ b · c + d, a − b + c · d; + 2 birinci seviye) ·
  3 Parantez ve üs (6: (a + b) · c, a · (b − c), (a + b)², a + b², a · b², (−a) · b + c, (a − b) ÷ c; + 2) · 4 Karışık (6 üç işlemli: a + b · (c − d), (a + b)² − c · d, a² − b · c, (a − b) · c + d; + 2 eksi sayılı) ·
  5 Kesir çizgisi (6 + 2 karışık). Kesir çizgisi içerik kontrolü önerisiyle ayrı seviye oldu (4. seviyede üç işlem + eksi + yeni kavram fazla yüktü). Asıl kalıplarda seviyenin yanlış sırası farklı sonuç verecek sayılar seçilir.
  1.–2. seviyede ara sonuç ve cevap eksi değil; değerler ≤ 999 (tuş takımı 3 hane).
- **Dedektif karışık** (kart 5 satır: 1–2 tam sayı parçasının ilk iki satırı · 3 Başlangıç soruluyorsa geriye git: son durum − değişim (hesapta eksiden sonraki sayının işaretini değiştir) · 4 Birden çok adım varsa önce gereken bilgiyi bul, sonra işlem sırasıyla · 5 Önce tahmin et).
  Seviyeler (tur 6): 1 Başlangıç neydi? (4 başlangıç + 2 son durum) · 2 Adım adım (4 + 2 başlangıç) · 3 Karışık (2 + 2 + 2). Başlangıç/son durum akışı: Ne soruluyor? (2 şık) → İşlemi seç (doğru / değişimi geri almadan toplama `geri` / değişim − son durum `sira`) → tahmin → hesap (yanda toplama kartı, teşhis `bcHata`).
  Adım adım akışı: Önce ne bulunur? (ara bilgi / sonuca hemen atlamak) → Tek işlemde yaz (doğru / `sira` / `parantez` / `karis`) → hesap (yanda İşlem sırası kartı, teşhis ifade motorundan). Bağlamlar: valiz (s. 108), Tuğba'nın alışverişi, su deposu (s. 109); asansör, gece sıcaklığı, okul kartı benzerleri.
- **"Çıkarmadan sonraki sayı" sözü** (uzman önerisi, u1k12 ile; 8 Aralık 2026 Kemal: içerik kontrolünün önerisiyle "eksiden" yerine "çıkarmadan" — "eksi" sitede işaret anlamında da geçiyor, −8 − (−6)'da belirsizdi; kartın "Çıkarma varsa…" başlığıyla aynı söz): toplama kartının 1. satırı, ipuçları, anlatım, Dedektif karışık kartı ve u1k6 İzle 5. bölümün cümlesi ile ipucu (tarayıcı sesi, yeniden üretim yok). Bölmedeki "ikinci sayıyı ters çevir" aynı kaldı.
- **Test:** `python3 araclar/beceri/test_beceri_sira.py` (51 kontrol; içinde üretici denetimi: 5 seviye × 400 tur — cevap bağımsız JS hesabıyla, adım şıkları, ayırt etme ve teşhis — ve Dedektif karışık 900 tur). `test_beceri.py` sırayla tekrar 17 parça, 12 beceri satırı; `test_dedektif.py` 4 Dedektif satırı.
- **İçerik kontrolü (ayrı alt ajan, 7 Aralık 2026) sonrası:** "soldan sağa" hem kural (kardeşler) hem hata adıydı → hata mesajı "Merdiveni atladın … Soldan sağa yalnız kardeşlerde gidilir", anlatımda "Merdiveni atlayıp önce iki artı üçü yapsaydık"; bağımsız işlemler yanlış şık değil; "3'şer/2'er" → `erSer` (2'şer, 3'er, 6'şar); 1. seviye anlatımına kardeş cümlesi; "üs yalnız hemen önündeki sayıya aittir" (üs becerisinin sözü); başlangıç sıcaklığında düşüş öğleden akşama; gece sıcaklığı artışı saatte 2–3 derece; "Boş bir valiz"; kartta "kartın durumu kaç TL idi".
  "Merdiven" sözü u2k6'da birim dönüşümünde de geçiyor (ileride çakışabilir).
- **Bakılacak (kayıt gelince):** hata dağılımı (`sira` mı `kardes` mi baskın), adım (`secim`) kaç soruda kapanıyor, 4.–5. seviyelerin yükü, Dedektif'te `neden` hatası başlangıç ↔ son durum arasında mı.

## 2. tema Blok A (10 Aralık 2026): "Önden bak, kareleri say" (u2k1) ve "Üç çift yüz" (u2k3)
- **Plan (Kemal onayı, 10 Aralık):** 2. temada beceri konudan önce, Dedektif sonra, animasyon yalnız bariz faydalı konuda. Bloklar: A (bu) u2k1 beceri + İzle, u2k2 İzle, u2k3 beceri · B u2k4–u2k5 "Katman katman" + İzle, Dedektif parça 1 "Kapla mı, doldur mu?" · C u2k6–u2k7 "Birim basamakları", kısa İzle, u2k6'da "merdiven" → "basamak" · D u2k8 Dedektif parça 2.
- **`gorunum`** (`#beceri-gorunum`, u2k1 önünde; kart 5 satır, kavram kartlarıyla birebir söz): 1 Önden bak (kaç kare / hangi çizim) · 2 Üstten ve sağdan (ön taraf aşağıda / çizimin solunda) · 3 Saklanan küpler (en az kaç küp, kaç küp görünmez) · 4 Ayna (arka←ön, sol←sağ dikey; alt←üst yatay). Yapılar kodla (`kpUret`: 2–4 sütun × 1–2 sıra, bağlı, her kulenin üst yüzünün ≥ %30'u görünür), eğik izdüşüm `t2_cizim.py` diliyle; görünüm `kpGor` (Python karşılığı `araclar/izle/mat1/_t2.py` `gor`). Seçenekli görünüm sorularında çizim şıkları (`secim` HTML), çeldiriciler başka yönün görünümü / ayna / bir karesi eksik görünüm.
- **`yuzey`** (`#beceri-yuzey`, u2k3 önünde; kart 4 satır): 1 Üç farklı yüz (sarı yüzün alanı, eş yüz) · 2 Üçünü topla, 2 ile çarp (3 adım) · 3 Küp (6 · a²) ve kare prizma (2 kare + 4 eş dikdörtgen) · 4 Kaç yüz kaplanacak? (kapaksız kutu 5, tabanı hariç blok 5, yalnız yan yüzler 4, hepsi 6). Kenarlar 2–9, cevap ≤ 999. **Söz:** tek yüz "ön / üst / sağ yüz"; "yan yüzler" yalnız dört yanal yüz (ön, arka, sağ, sol).
- **Önce izle:** `gorunum` → u2k1 İzle (1→bölüm 2, 2→bölüm 4, 3→bölüm 3, 4→bölüm 5); `yuzey` → u2k2 İzle (1→bölüm 2 "karşılıklı yüzler eş", 2→bölüm 3 "kes, düz aç"). Ayrı animasyon yok.
- **İçerik kontrolü (ayrı alt ajan, 10 Aralık) sonrası:** ayna adımı şıkları çizime göre ("çizimin sağı ile solu"); sağdan görünümde "sağdaki küp solundakini saklar", "sıra" (yapı) / "sütun" (çizim) ayrımı; "en az kaç küp"; "yan yüz" tek anlam; fiil uyumu (kaplanır / boyanır / süslenir); hata adları ayrıldı (`kuleboy`, `sagkule`, `topla3`, `kupbir`, `bireksik`, `yuzsay`).
- **Test:** `python3 araclar/beceri/test_beceri_t2.py` (25 kontrol; üretici: 2 beceri × 4 seviye × 300 tur, cevaplar koordinat/kenardan yeniden hesaplanır). `test_beceri.py` Animasyon ve Beceri sayfası artık 21 parça (14 beceri, u1k6, u2k1, u2k2, 4 Dedektif).
- **Bakılacak (kayıt gelince):** arka kulenin kat sayısı çizimden okunamıyorsa (görünürlük eşiği yalnız üst yüze bakıyor) `kpGorunur`'a yan yüz şartı; Ela ayna seviyesinde zorlanırsa 4. seviye ikiye bölünebilir.

## 2. tema Blok B (17 Aralık 2026): "Katman katman" (u2k4) ve Dedektif "Kapla mı, doldur mu?" (u2k5)
- **`hacim`** (`#beceri-hacim`, u2k4 önünde, u2k4–u2k5'i hazırlar; kart 4 satır; u2k4'ün Hazır mısın?'ı kalktı, u2k5'inki duruyor): 1 Bir katman (5 tam, 2 "kesik çizgili yerler de dolunca", 1 prizma) · 2 Katman katman (4 dolu prizma, 3 tabanı dizili kutu, 1 tek katman) · 3 Ayrıtlardan hacim (5 prizma, 2 küp, 1 dolu prizma) · 4 Eksik yükseklik (3 ayrıtla, 2 küple, 3 hacim).
  **Söz:** küp dizilişi hep "katman"; "kat" yalnız "2 katına çıkmak". Tabandaki katman sarı. Küp ayrıtı 2–5 (6'da hacim = yüzey alanı); a + b + c = a · b olan ölçüler üretilmez (teşhis karışıyor).
- **Teşhis:** `katman` (bir katmanda kaldı), `topla`, `bosyer`, `birsira`, `kare` (kareleri saydı), `sakli`, `yuzey` (yüzey alanı buldu), `ekle`, `tabani`, `cikar`, `birayrit`, `hesap`.
- **Önce izle:** 1 → u2k4 bölüm 5, 2 → u2k5 bölüm 1, 3 → u2k5 bölüm 2, 4 → Pisi anlatıyor. **Yeni:** `izle.seviye` ögesi başka konunun bölümü olabilir: `"u2k4:4"` (konu:bölüm sırası).
- **Dedektif `kapla`** (`#dedektif-kapla`, u2k5 arkasında; kart 4 satır): 1 Yüzleri mi, içi mi? (`kisa: true`: hesapsız, 8 soru; tür + birim br / br² / br³; 4 kapla, 2 doldur, 2 tuzak söz) · 2 İşlemi seç, hesapla (3 + 3) · 3 Aynı kutu, iki soru (2 kapalı + 1 kapaksız kutu × kapla/doldur).
  **Tuzak söz:** "kaplamak" yüzey alanı, "uzayda kapladığı yer" hacim (s. 136). Kapla hesabında yüz alanları hazır verilir (2 · (15 + 20 + 12)): hedef işlemi seçmek. Birim br: cm³ u2k6'nın konusu. Hata adımları: `neden`, `birim`, `ifade`, `hesap:<hacim|yuzey|iki|hepsi|…>`. Kısa seviyede ana soruda yanılınca sonuç 0.
- Motor: `#dedektif-…` adresi yenilenince/doğrudan açılınca artık çalışıyor (eski hata, bütün parçalar); yan kural kartı sol menünün `.yan` yüksekliğini almıyor; br, br², br³ sesli "birim, birimkare, birimküp".
- **Test:** `test_beceri_t2.py` (37), `test_dedektif_kapla.py` (14). Animasyon ve Beceri sayfası 25 parça.
- **Bakılacak (kayıt gelince):** 1. seviyede tuzak söz (`tip: yer`) doğruluğu; 3. seviyede ikinci soruda birincinin işlemini tekrarlıyor mu; hacim 4. seviyede bölme yorarsa yalnız "ekleye ekleye say".

## 2. tema Blok C (17 Aralık 2026): "Birim basamakları" (u2k6)
- **`basamak`** (`#beceri-basamak`, u2k6 önünde, u2k6–u2k7'yi hazırlar; kart 4 satır; u2k6'nın Hazır mısın?'ı kalktı, u2k7'ninki duruyor): 1 Aşağı mı, yukarı mı? (hacim, bir basamak, tam sayı; 4 aşağı + 4 yukarı) · 2 Virgüllü sayılar (3 + 3, 2 tam) · 3 Sıvı basamakları (6 sıvı, 1–3 basamak; 2 hacim) · 4 Hacim mi, sıvı mı? (2 sıvı, 2 hacim, 2 köprü, 1 uzak köprü m³ → L / dm³ → mL, 1 iki basamaklı hacim şıklı).
  **Söz:** "merdiven" yalnız işlem sırasında (u1k12); birimde "basamak". "Basamak" yalnız birim basamağı: virgül "3 kez kayar". "Köprü": 1 dm³ = 1 L, 1 cm³ = 1 mL, sayı değişmez.
- **Teşhis:** `ters`, `ayni`, `onla` (hacimde 10), `binle` (sıvıda 1000), `eksikbas`, `kopru`, `koprubasi`, `sifir`, `hesap`. Adımlar: `yon`, `islem`, `virgul`, `kac`, `ikibas`, `cins`, `hangisi`, `koprubasi`.
- **Motor (genelCiz tuş takımı):** `q.hane` (en çok hane, varsayılan 3), `q.virgul` (virgül tuşu ve ondalık cevap), `q.birim` (ekranda birim; eksi tuşu gizli). Sesli okuma: m³/dm³/cm³/mm³, dL/cL/mL, sayıdan sonra L ve dm.
- **Önce izle:** 1 → u2k6 bölüm 1–2, 2 → u2k6 bölüm 3, 3 → u2k7 bölüm 2, 4 → u2k7 bölüm 1.
- **Test:** `test_beceri_t2.py` (4 beceri; birim cevapları bağımsız tablodan). Animasyon ve Beceri sayfası 28 parça (16 beceri, 7 animasyon, 5 Dedektif).
- **Bakılacak (kayıt gelince):** 3. seviyede `binle` mi `eksikbas` mı baskın; 2. seviyede 1'den küçük sayılar (0,4 · 500 → 0,5) yoruyorsa ayrılabilir; 4. seviye dört tür taşıyor.

## 2. tema Blok D (17 Aralık 2026): Dedektif "Kutu, kumaş, akvaryum" (u2k8)
- **`problem`** (`#dedektif-problem`, u2k8 arkasında; kart 5 satır, u2k8 kavram kartlarının sözü): 1 Kaç kutu, kaç TL? (3 kutu + 3 kaplama, hepsi dm) · 2 Akvaryum (3 suyun yüksekliği, 2 eklenen cisim, 1 su kaç litre; akvaryumun yüksekliği fazladan bilgi) · 3 Karışık: birimler aynı mı? (1 kutu, 2 kaplama — biri cm —, 1 yükseklik, 1 eklenen cisim, 1 L → m³; 6 sorunun 2–4'ünde birim farklı).
- **Akış (`prCiz`):** 1.–2. seviye Ne isteniyor? → Planını seç (sözle: "Suyun hacmi ÷ taban alanı") → iki hesap; 3. seviye Planını seç → Birimler aynı mı? → iki hesap. 1. hesap hep ara bilgi (büyük hacim, yüzey alanı, taban alanı, toplam litre), yazılı kalır; iki yanlışta gösterilir ve 2. hesaba geçilir. Plan ya da bir hesap gösterildiyse sonuç 0.
  Yan kart: hacim hesabında Katman katman, yüzey alanında Üç çift yüz kartı; öbürlerinde Dedektifin kartı. Çevirme hesabı yapılmaz, notla verilir (konusu u2k6–u2k7); yalnız L → m³ hesaplanır.
- **Teşhis:** adım `neden`, `ifade` (= plan), `birim`; hesap `yarim` (ara bilgide kaldı), `akv` (akvaryumun yüksekliğini kullandı), `cikar`, `topla`, `hacim`, `biryuz`, `sifir`, `birim`, `hesap`. Parçaya özel hata adları `DT_TANIM.problem.hataAd`.
- **Motor:** `tusBagla(kontrol, bitmis, hane = 3)`; `akSVG` (üstü açık kutu + su); `pzSVG` uzun etikette ("35 cm") kenar payı açar; dm², cm² sesli okuma; beceri/Dedektif açılınca menüde kendi teması genişler (2. tema parçaları 1. temayı açıyordu).
- **İçerik kontrolü (ayrı alt ajan) sonrası:** birim ipucu "dm, dm² ve dm³ birbirine uyar"; m³ ipuçları cevabı söylemez; "akvaryum ağzına kadar dolu değil"; "konan taşlar tamamen suya batınca".
- **Test:** `test_dedektif_problem.py` (19–20; cevaplar problemin metninden yeniden hesaplanır). Animasyon ve Beceri sayfası 29 parça (16 beceri, 7 animasyon, 6 Dedektif).
- **Bakılacak (kayıt gelince):** 3. seviye beş tür taşıyor, yorarsa bölünebilir; `akv` hatası 2. seviyede sürüyor mu; 1. hesapta mı 2. hesapta mı takılıyor.

## Matematik 2. dönem: "Kaç katı?" (u6k1'in önünde; 27 Aralık 2026)
- **Yer:** `mat2/ders.json` → `beceriler`: `{id: "kat", once: "u6k1"}`; adres `mat2/#beceri-kat`, kayıt `ela7:mat2:beceri-kat`. u6k1–u6k4'ü (oran) hazırlar. Plan: 2. dönemde yalnız 4 yeni beceri (öbürleri u8k2, u8k5, u8k6).
- **Kart** (u6k1 ve u6k3 sözleriyle): 1) Kaç fazla? Çıkar 2) Kaç katı? Böl 3) Katı biliyorsan çarp 4) İki sıra, aynı kat.
- **Seviyeler:** 1 Kaç fazla mı, kaç katı mı? (4 fark + 4 kat; iki çift aynı sayılara iki soru) · 2 Kaçla çarpılır? (5 "3 · ? = 12" + 3 "3 sayısının 4 katı") · 3 İki sıra, aynı kat (6 tablo + 1 kat + 1 katını bul). Üretici `ktTurUret`; fark ile kat hiçbir soruda aynı sayı değil; şeritler ölçekli.
- **Teşhis:** `fark` (kat yerine farkı yazdı), `kat`, `fazlasi` (4 katı yerine 4 fazlası), `ekle` (tabloda alta da aynı sayıyı ekledi: oranın en yaygın hatası), `yarim`, `topla`, `carp`, `hesap`. Kayıt gelince önce `fark` ve `ekle` sayısına bak.
- **Yeniden önerilen beceri:** ilk dönemin `kesir` becerisi mat2'de u6k3'ün önünde (`giris` ve `bitis` sözü artık ders.json'daki beceri satırından değiştirilebilir; kaydı mat2'ye ayrı).
- **Sesli okuma:** mat2'de "3 : 2" ve "3/2" → "3 bölü 2", "km/sa." → "kilometre bölü saat" (`oranSay`). Kesir belirten yerde `[[3/2]]` yaz.
- **Test:** `python3 araclar/beceri/test_beceri_kat.py [--resim klasör]`.

## Matematik 2. dönem: "Harfli terimler" (u8k2'nin önünde; 27 Aralık 2026)
- **Yer:** `mat2/ders.json` → `{id: "harf", once: "u8k2"}`; adres `mat2/#beceri-harf`, kayıt `ela7:mat2:beceri-harf`. Yeniden önerilen ilk dönem becerileri: `toplama` (u8k2, Harfli terimler'den önce) ve `carpma` (u8k3), kendi giriş / bitiş sözleriyle.
- **Kart** (u8k1, u8k2 sözleriyle): 1) Harfin önündeki sayı katsayıdır 2) Sayı yoksa gizli 1 3) Benzerlerde katsayılarla işlem 4) Farklı harf birleşmez.
- **Seviyeler:** 1 Harfin önündeki sayı (3 tek + 3 gizli 1 / −1 + 2 ifade içinde) · 2 Benzerleri birleştir (4 iki terim + 3 gizli 1'li + 1 üç terim) · 3 Karışık harfler (3 iki harfli + 2 sabit terimli + 2 "birleşir mi?" + 1 üç terim). Üretici `hfTurUret`; sonuç katsayısı 0, 1, −1 olmaz.
- **Teşhis:** `gizli` (gizli 1'i saymadı), `isaret`, `hepsi` (farklı harfi de kattı), `islem`, `carp`, `yarim`, `birles`, `hesap`. Kayıt gelince önce `gizli` ve `hepsi` sayısına bak.
- **Motor:** `q.eksi` → birimli tuş takımında eksi tuşu açık kalır.
- **Test:** `python3 araclar/beceri/test_beceri_harf.py [--resim klasör]`.

## Matematik 2. dönem: "Sözden ifadeye" (u8k5) ve "Terazi" (u8k6) (27 Aralık 2026)
- **Yer:** `mat2/ders.json` → `{id: "soz", once: "u8k5"}`, `{id: "terazi", once: "u8k6"}`; adres `mat2/#beceri-soz`, `mat2/#beceri-terazi`. Yeniden önerilen ilk dönem becerisi: `payda` (u8k7).
- **Sözden ifadeye, seviyeler:** 1 Tek sözü çevir · 2 İki söz arka arkaya · 3 Hangisi önce? ve denklem (parantezli + denklem + iki söz). Üretici `szTurUret`. Teşhis: `ters` (5 − n yerine n − 5), `yon` (fazlası ile eksiği karıştı), `kat`, `islem`, `sira` (parantez).
- **Terazi, seviyeler:** 1 Ters işlemi seç · 2 Tek adımda çöz · 3 İki adımda çöz (yarım çözüm, sonuç negatif olabilir). Üretici `trTurUret`. Teşhis: `ayni` (ters işlem yerine aynı işlem), `tek` (tek tarafa uyguladı), `islem`, `yarim`, `isaret`, `hesap`.
- **Kayıt gelince** önce `sira` (Sözden ifadeye) ile `ayni` ve `tek` (Terazi) sayısına bak.
- **Test:** `python3 araclar/beceri/test_beceri_denklem.py [--resim klasör]`.
- **Yeniden değerlendirme (Blok 6 sonu):** 7–9. bloklar için yeni beceri önerilmedi; ilk dönemin `carpma` becerisi u8k10, `us` becerisi u9k1 önünde yeniden önerilir. Ela'nın 2. dönem kaydı henüz yok; kayıt gelince tekrar bakılır.
