# Motor notları (Faz 1 eki, Faz 2–3)

Bu notlar 15 Ekim 2026'da ela-ders-defteri skill'inin 10. bölümüne taşındı (skill güncellemesi Kemal'in onayına sunuldu). Burada çalışma kopyası olarak duruyor.

## Veli Paneli (`public/veli/`)
- Ana sayfanın alt bilgisinde küçük "Veli" bağlantısı. Ders sayfalarındaki `#rapor` buraya yönlenir.
- Kod `ortak/defter.js` içinde (`bootVeli`, `veliGenel`, `veliDers`, `konuDurumu`, `raporIndir`). `veli/index.html` gövdesinde `data-sayfa="veli"`.
- Sekmeler: Genel (son 7 gün, 14 günlük grafik, günler, oturumlar, yanlış sorular, rapor indirme, ayarlar, tam yedek) + her ders.
- Rapor JSON: `konuDurumu` (konu konu Öğren, test ilk/son, zorlandığı kavramlar, Ara Durak tarama ve sınav provası), `oturumlar`, `olaylar`, `sozluk`.

## Tasarım
- **Konu menüsü (30 Ekim 2026):** eski üst menü (`.nav`, `#units`, `#topics`, `openUnit`) kaldırıldı. Ders sayfası iskeleti: `body.ders-sayfa` → ince `.masthead` (dar ekranda `#yanAc` ☰) + `.duzen` [`aside#yan.yan` (`.yan-tam` ağaç, `.yan-ray` dar şerit) | `.wrap > #content`] + `.yan-perde`.
  - Geniş ekran (≥ 900 px): solda yapışkan ağaç (`agacHTML`); yalnız açık ünite genişler (`S.agacUnit`; yeni konu açılınca onun ünitesi). Ünite başlığına dokunmak yalnız açar/kapar, konu açmaz; açık ünite başlığı liste içinde yapışkan.
  - Dar şerit `body.menu-dar` (`rayHTML`: ☰, ünite numaraları, açık konu numarası); ☰ ya da ünite numarası → `body.menu-goz` (menü üstte açılır, perde). Dar ekran (< 900 px): menü çekmece `body.cekmece-acik` (☰ bantta ve şeritte; Esc/perde kapatır).
  - Veli ayarı `menu`: `acik` (**varsayılan**, 11 Kasım 2026, Kemal'in kararı: menü kendiliğinden gizlenmez) / `otomatik` (Normal modda açık; Destekli, Odaklı, Özel modda konu açıkken dar) / `dar`. Eski sıra: / `acik` / `dar`; mod eşleşmesinin (`modBul`) dışında, değişince işaret (`tur: "menu"`). Ela'nın “« Daralt” / “Açık kalsın” seçimi `ela7:menu-el` = `{v, imza}` (cihaza özgü, `BULUT_HARIC`); imza = `menu|mod`, veli ayarı ya da mod değişince geçersiz. Olay `menu` (`secim`).
  - `.serit` korunur: kaydırınca konu adı + sekmeler; geniş ekranda menünün sağından başlar ve açık menüde ☰ gizlidir. Fareyle üzerine gelince açılmaz (bilerek).
  - Bant desenleri yazının arkasında silinir (`drawStars` sonunda `destination-out`); yeni desen eklerken ayrıca başlık boşluğu bırakmak gerekmez.
  - Playwright: tam sayfa görüntüde yapışkan menü sorun çıkarmaz; menü testinde `[data-dar]`, `[data-ac]`, `[data-ru]`, `[data-sabit]`, `[data-kapat]`, `.yan-unite`, `.yan-konular .topic` kullan.
- **Geniş ekran düzeni (11 Kasım 2026):** ≥ 900 px'de robot düğmesi (`.bot-fab`) dikey ve dar (76 px), içerik sağdan 104 px boşluk bırakır; düğme şıkların, Devam'ın ve Kısa Cevap düğmelerinin üstüne binmez. Koç balonu (`.koc`) üstte sağda (top 70 px). Konu başlığı küçüldü, "Yazılıda çıkacak/çıkabilir" rozeti meta satırında; 1366×768 ve 1280×720'de Öğren kartının düğmeleri ilk ekranda.
- Her sekmenin sonunda "Sıradaki" düğmesi: Öğren → Konuya Bak → Tekrar → Test → sıradaki konu. Ara Durak sekme sırası: Hatırla → Tarama Testi → Oyunlar → Sınav Provası (en sonda: bütün çalışmalardan sonra prova) → sıradaki konu.
- Dersin robotu anlatıcı (`robotDer(metin, "buyuk"|"kucuk")`): bütün giriş ve yönerge metinleri (konu girişi, Isınma, Hatırlayalım, Düşün ve Yaz, Konuya Bak girişi, oyun yönergeleri, test/tarama/sınav girişi ve sonuç mesajları, Hazır mısın?, Atölye) dersin maskotunun konuşma balonunda. Yeni ekranda yönerge yazarken `<p class="big">` yerine `robotDer` kullan.

## Serpiştirilmiş tekrar (`TEKRAR`)
- Ayrı "Günün Tekrarı" yok (İngilizce derslerindeki eski Günün Tekrarı kalıyor).
- Isınma: Öğren'in ilk adımı; aynı dersin önceki (en çok 12) konusundan 2–3 kavram sorusu (`kavramlar[].soru`). İlk konuda yok.
- Test: önceki konulardan 2 "Eski konudan" sorusu karışır.
- Seçim puanı: zayıf kavram (`ela7:<kod>:zayif`) > Öğren'de ilk denemede bulunamayan > uzun süredir sorulmayan (`ela7:<kod>:gor`).
- Zayıf kavram kaynakları: Isınma, Eski konudan, Tarama, Sınav Provası, Hatırla'da "Hatırlamadım".

## Ara Durak Hatırla — önce hatırla, sonra bak
- Kartlar kapalı; açınca "✓ Hatırladım / ✗ Hatırlamadım" (olay `hatirla`). Konu özeti kartların altında katlanmış.

## Sınav Provası
- Havuz: `public/<kod>/sinav/u<ünite no>.json` → `{"unite", "ders", "sorular": [...]}`. Durak sekmesi, kapsadığı konulardan en az 8 soru varsa görünür.
- Soru sayısı: durak `sinavSoru` alanı ya da 5+ konu kapsayan durakta 20, diğerlerinde 15.
- Her soruda `id` (ör. `f1-07`, benzersiz), `konu`, `kavram` (konunun `kavramlar[].ad` ile birebir), `tur`, `aciklama` (sayfa atıflı).
- Türler:
  - `secim`: `soru`, `secenekler` (4), `dogru`; isteğe bağlı `metin`/`tablo`/`metinBaslik`; öncüllü biçim için `onculler` (I–III) + `kok` ve `secenekler`: ["Yalnız I", "I ve II", "II ve III", "I, II ve III"]. Öncüllü sorularda şık sırası karışmaz, diğerlerinde karışır.
  - `dy`: `ifade`, `dogru` (true/false), isteğe bağlı `duzeltme`.
  - `dytablo`: `soru`, `ifadeler` [{`s`, `d`}].
  - `bosluk`: `cumleler` [{`c` (tek `___`), `cevap`}], `havuz` (yalnız çeldiriciler; cevaplar motorca eklenir).
  - `kisa`: `soru`, `yanit`, `kabul` []. Ek almış hâl (≤4 harf) ve 5+ harfli cevapta tek harf yazım hatası kabul.
  - `eslestir`: `soru`, `ciftler` [{`sol`, `sag`}] (3–5).
- İki biçim (veli ayarı `sinavAnlik`, varsayılan açık): **hemen göster** — tek tek, ipucu yok, tek hak; "Cevabı kontrol et" ya da "Bilmiyorum, geç" → renkli çözüm (`sinavKontrolHTML`), "Senin cevabın / Doğru cevap" ve robot balonunda "Neden?" (`sinavGeriHTML`), geri dönülmez. **sonda göster** — okuldaki gibi sorular arasında gezinme, sonuç sonda.
- Sonuç sayfası: puan + çaba övgüsü, "Yanlışların" kartı, konulara göre tablo, kapalı "Doğru yaptıkların". Sonda biçiminde önce "Yanlışlarını incele" (her ekranda bir yanlış), sonra "Yanlışlarını yeniden çöz" (şıklar karışık, tek hak; yine yanlışsa kavram zayıf listesine bir daha işlenir). Bekleyen yeniden çözme varken Sıradaki gizli. Son prova `ela7:<kod>:sinav-son:<durak>` (giriş ekranından dönülür).
- Açıklama (`aciklama`): Ela'nın anlayacağı 1–2 kısa cümle (en çok ~15 kelime) + sayfa. Çok parçalı türlerde doğrular zaten yeşil göründüğü için açıklama kısa bir ipucu olur.
- Olaylar: `sinav-basla`, `sinav-soru` (yeniden çözmede `yeniden: true`), `sinav-bitti` (`mod`), `sinav-inceleme`, `sinav-yeniden`. Kayıt: `ela7:<kod>:sinav:<durak>` (yarım), `sinavlar:<durak>` (geçmiş), `sinav-gor` (soru görülme sayısı; az görülen önce).
- Havuz yazarken: biçimler okul testlerinden (Banko, Arı) örnek alınır, sorular kitaba ve sitedeki konu anlatımına dayanarak yazılır; kopyalanmaz. Konu başına 5–7 soru, türler karışık, öncüllü sorularda doğru şık değişsin (çoktan seçmelide şıklar zaten karışır).
- Üretici: `araclar/sinav/<kod>_u<no>.py` (ortak modül `araclar/sinav/ortak.py`: `H = Havuz(kod, ünite, önek)`, `H.add(...)`, `H.yaz()`; yazmadan önce doğrular: kavram adı, şık sayısı, öncül/kök, `___` sayısı, havuzda cevap olmaması, açıklama ≤ 20 kelime). Konu içeriğini okumak için `python3 araclar/sinav/dok.py <kod> <ünite>`. JSON elle düzenlenmez; betik düzenlenip yeniden çalıştırılır.
- `kisa` + `sayi: true`: sayısal cevap; yalnız değeri aynı olan kabul (12 ≠ 125; 3/4 = 0,75; −8 = -8). Sözel kısa cevapta Türkçe harfsiz yazım (caldiran) yazım uyarısıyla kabul. İngilizce derslerde küçük harfe İngilizce kuralıyla çevrilir.
- Metinli soru: `metin` cümle listesi (dizi); çoktan seçmeli şıklarda `{{…}}` kullanma (şıklar düz yazılır), kesir `[[3/4]]` ve üs `[[u:2]]` şıklarda da çalışır. Boşluk doldurma kelime havuzunda biçimlendirme yok (düz kelime/sayı).
- Havuzlar (15 Ekim 2026): fen1 u1 40, u2 28, u3 50; tr1 u1 45; mat1 u1 60; sos1 u1 30, u2 25, u3 60; ing1 u1 18; own1 u1 18 (yalnız durağın kapsadığı u1k1, u1k2, u1k4). Toplam 374.

## Bulut (Faz 3, Firebase)
- Firebase projesi `ela7dersleri` (Spark, Firestore europe-west3). Giriş: veli e-posta/şifre, öğrenci cihazı anonim.
- Kaynak `araclar/bulut/bulut.mjs` → derlenmiş `public/ortak/bulut.js` (`cd araclar/bulut && npm install && npm run derle`). İki ayrı Firebase oturumu: "ogrenci" ve "veli"; veli Ela'nın bilgisayarında girip çıksa da cihaz bağlantısı kopmaz.
- Kurallar `araclar/bulut/firestore.rules` (konsolda Firestore → Rules'a yapıştırılıp Publish). Kurallar değişirse yeniden yayımlanmalı.
- Veri: `ogrenciler/{ogr}` {veli, takmaAd, cihazlar[], ayar}; `oturumlar/{oturum~parça}` {bit, olaylar[]}; `ilerleme/durum` {veri{anahtar:{v,t}}}; `eslestirme/{kod}` (24 saat).
- Motor (`BULUT` defter.js): yalnızca `ela7:bulut` kaydı olan (bağlanmış) cihazda bulut.js yüklenir. Bağlı olmayan cihaz (öğretmenler) hiçbir şey göndermez.
- Eşitleme: ders sayfası açılınca (3 sn sonra), test/sınav/Öğren/Atölye bitince, 2 dk'da bir (yeni olay varsa), sayfa gizlenince. Olaylar `son` zamanından sonrakiler; ilerleme: son eşitlemeden beri bu cihazda değişen anahtar gider, değişmeyen anahtar buluttakiyle güncellenir (silinen anahtar v:null). Hariç: `BULUT_HARIC` (cihaz, oturum, pin, sekme, oyun, ayar…). Ayar buluttan gelir (bağlı cihazda yerel ayar kutuları kilitli).
- Veli Paneli: giriş ekranı (Veli girişi / Öğrenci cihazı kodla bağlama / "Bu cihazın kaydını aç (PIN'le, bulutsuz)"). Veli hesabında: öğrenci ekle (takma ad), öğrenci seçimi, buluttaki son 90 gün, Cihazlar (bu cihazı bağla, kod üret, bağlantıları kaldır). Görünüm yerel modla aynı (`VELI.olaylar`, `VELI.oku`, `VELI.ayar/ayarYaz`).

## Yanlıştan sonra okuma beklemesi (`hataDurak`, veli ayarı `hataDur`, varsayılan açık)
- Cevabı gösterilen yanlışta (Test ve Tarama'da iki yanlıştan sonra, Sınav Provası'nda her yanlışta ve incelemede) ilerleme düğmeleri açıklamanın uzunluğuna göre 5–12 sn kilitli (sayı yok, dolan çubuk).
- Sonra "Neden yanlış yaptın?": Bilmiyordum / Soruyu yanlış okudum / İki şeyi karıştırdım / Acele ettim. Seçmeden geçilmez; robot seçime göre kısa yanıt verir. Erken dokunuşta robot uyarır (3 dk'da bir) ve kutu sallanır.
- Olaylar: `hata-neden` (neden, sureSn), `hata-acele`. Veli Paneli'nde "Yanlışların nedeni" dağılımı (Genel ve her ders, son 30 gün).

## Soru ve adım görseli (16 Ekim 2026, Matematik Tema 2 için, Kemal onayıyla)
- İsteğe bağlı `svg` alanı: soruda (`sorular`, kavram `soru`, `sende` adım sorusu), `cozum`/`sende` gövdesinde ve adımında, Sınav Provası `secim`/`kisa`/`dytablo`/`dy` sorusunda. Motor `gorselHTML()` ile `.q-gorsel` kutusunda gösterir (koyu `--svgbg` zemin, en çok 440×300 px).
- Görsel SVG'si 120×120 kavram çizimi değildir: geniş viewBox (ör. `0 0 320 160`), zemin dikdörtgeni yok (şeffaf), açık renkli çizim, attribute'larda tek tırnak.
- Resimli şık yok: A/B/C etiketli çizimler soru görselinde, şıklar metin "A", "B", "C" (şık karıştırma etiketleri bozmaz).

## Dikkat paketi (Kemal onayıyla, 5 Kasım 2026; Fen u1k1–u1k2 ve u3k1–u3k10)
Amaç: Ela soruyu anlayarak cevaplara baksın (asıl sorulan yerde durup düşünsün), ama sıkılmasın. Bütün davranış konu verisindeki `dikkat: true` ile açılır; diğer konular ve dersler değişmez. Ayrıntılı uygulama rehberi: `docs/dikkat-paketi.md`.
- **Sorunun kalbi:** soru vurgusuz gelir, şıklar gizli; Ela asıl sorulan kısma (`bolge`, yoksa `tetik`) dokunur → bölge kırmızı, şıklar açılır. Yanlış yer → yön ipucu (en yakın bölge kelimesine göre); 2. yanlışta bölge kendiliğinden gösterilir. Bekleme çubuğu yok. Yanlış cevapta "Sorunun kalbine tekrar bak", cevap gösterilince "Sorunun kalbi: …". Olumsuz sorular (DEĞİL, ARANMAZ, yanlıştır, önermedi, yapılmaz…; ayrıca `OLUMSUZ_RE` kökleri) seri ödülünde de bulmalı. Yalnız düz metinli sorularda (`<` ya da `[[` içermeyen). Bölge sorunun bütün kelimelerini kapsıyorsa (`kalpTum`, veride `"TUM"`) bulma adımı yok, şıklar doğrudan açılır. Bölgeler elle yazılır (`araclar/dikkat/<kod>/bolge.py`; ilkeler `docs/dikkat-paketi.md`).
- **Matematik (6 Kasım 2026):** tuş takımı ve sayı doğrusu sorularında da cevap alanı (`.kp`, `.sd-pick`) sorunun kalbi bulununca açılır; yanlış cevapta `kalpHatirlat` (`wireMathQuestion`). Uygulanan: mat1 u2k1–u4k4.
- **İngilizce (6 Kasım 2026):** soru metnindeki `{{…}}` sorunun kalbinde tek, dokunulmaz blok (renkli, dokununca okunur); `kalpTum` İngilizce kelimeleri saymaz. Kanıtlı metinde `{{…}}` cümleler dokununca okunmaz (kanıt seçimi), "Dinle" düğmesi okur. Uygulanan: ing1 u3k1–u5k2.
- **Seri ödülü:** 5 soruda üst üste ilk dokunuşta bulursa sonraki 3 soru bulmasız (konu başına, oturum içinde; Öğren'den Test'e taşınır). Olumsuz sorular hariç.
- **Metinli soru** (`metinli`, konu başına 2, Test'in sonunda, 2 kısa sorunun yerine; toplam soru sayısı aynı): önce yalnız soru (sorunun kalbi) → metin + sabit "Aradığın: …" şeridi (`serit`) → "Kanıtı bul" (mevcut kanıt mekanizması, `kanit`) → şıklar. `tuzak` şık (metindeki kelimeleri içeren yanlış) seçilince "Bu bir tuzak şık!". `karistir` tuzak indekslerini taşır.
- **Kısa Cevap:** önce sorunun kalbi, sonra "Soru senden ne istiyor?" — şıklar sorunun yeniden söylenmiş halleri (`okut[0]` doğru; "…-manı/-meni" biçiminde; yanlışlar Ela'nın tipik yanlış okumaları). Yanlış şık kapanır. Kalıpla yaz → kontrol; "Kalıpsız dene" düğmesi yok.
- **Hatırla ve Tekrarla** (`tekrar`): Öğren sonunda, Özet yerine; kart kilidi/çubuğu yok; görünmez "çok hızlı seçim" koruması kalır (max(1,5 sn; 0,4×okuma), yanlıştan sonra 1,5 sn).
- **Çıkarılanlar (dikkat konusunda):** ara "Hatırlayalım" adımları; "Neden yanlış yaptın?" (66 cevabın 65'i "Bilmiyordum"); bilgi kartı ve şık bekleme çubukları (bilgi kartında görünmez süre kalır, erken dokunuşta kısa not); önceki konudan Isınma ve "Eski konudan" soruları; Tekrar'da Hafıza Kartları ve Gruplayalım (yalnız Eşleştir).
- **Test sonu kartı:** sorunun kalbini ilk seferde bulduğu en az 4 sorunun en az %70'ini ilk denemede doğru yaptıysa "Soruyu anlayınca doğru cevap geliyor!" (veri göstermiyorsa çıkmaz).
- **Rozet:** `ders.json` → `yaziliRozet[konuId] = {kod, y1, y2}` (MEB konu-soru dağılım tablosu). Ela'ya yalnız "Yazılıda çıkacak" (y1) ya da "Yazılıda çıkabilir" (y2 dolu); senaryo ayrıntısı `title`'da. Fen tablosu 7.3.6'dan sonra kesikti: u3k8–u3k10'a rozet yok.
- **Çalışma kâğıdı:** Konuya Bak → "Çalışma kâğıdı (yazdır)"; bölge altı çizili, "Soru senden şunu istiyor: …".
- **Analiz alanları:** `soru` olayında (dikkat konusunda) `dikkat: true`, `kalp` (1 ilk dokunuşta, 2 ikinci, 0 gösterildi, -1 seri ödülüyle bulmasız, yok = kısa soru/bulma yok), `metinli`, `tuzak` (seçilen tuzak şık sayısı). Taslak önizlemede tutulan kayıtlar ayrı sitede durur; canlı Veli Paneli görmez.
- **Olaylar:** kalp-bul (sonuc 1/2/0, yanlis, sureSn), kalp-seri, ogren-ht, ogren-kisa, ogren-kisa-oku, hizli-tik, konu-kagit.
- **Veri:** `araclar/dikkat/uret.py <kod> [konu…]` + `araclar/dikkat/<kod>/*.py`. JSON elle düzenlenmez.
- **Test:** `araclar/dikkat/test_dikkat.py <kod> <konu>` (Playwright, sahte saat; Ela'nın ayarları: kartBekle, hataDur, sikBekle açık). Şık seçerken tam metin eşleştir (has_text kısmi ve harf duyarsızdır: "Doğrudur" ↔ "…doğrudur"). Açık Kuark balonları (.koc) tıklamayı engeller; testte kapat.
- Eşikler (5/3 seri, %70, 1,5 sn) kalibre edilmedi; Ela kullandıktan sonra `kalp-bul` ve `hizli-tik` olaylarıyla ayarlanmalı.

## Okuma yaklaşımı (11 Kasım 2026 Fen pilotu; 12 Kasım 2026'dan beri bütün derslerin dikkat paketli konularında varsayılan — kapatmak için `ders.json` → `"okuPilot": false`)
Gözden geçirmede görüldü: Fen'deki 194 bulmalı sorunun 194'ünde sorunun kalbi cümlenin sonundaydı; dokunma adımı "sona dokun" refleksine dönebiliyordu. Pilot derste (yalnız dikkat paketli konularda):
- **Öğren (kavram soruları):** bulma adımı yok. Soru kelimesi (`vurgu`, yoksa `tetik`: "nerede", "hangi organ", "ne denir") **sarı fosforlu** gelir, şıklar açıktır (`vurguCiz`, `.kk-run.vurgu`). Yanlış cevapta "Sarı kelimeye tekrar bak". Kayıt: `soru` olayında `kalp: -2`. Metinli sorular ve Kısa Cevap 17 Kasım 2026'dan beri aynı yaklaşımla (aşağıda).
- **Test:** `ne: [doğru, yanlış]` olan soruda dokunma yerine iki seçenekli **"Bu soru senden ne istiyor?"** (`neAdim`). Doğru seçilince "Soruyu çok iyi okudun" (yalnız ilk seçimde), soru kelimesi sarı olur, şıklar açılır. Kayıt: `ne` (1/2), olay `ne-bul`. `ne` yoksa eski sorunun kalbi adımı (yön ipucundan "asıl soru çoğu zaman sondadır" çıkarıldı — bütün derslerde).
- **İkiz sorular:** `ikiz` değeri aynı iki soru (aynı kök, tek kelime farkı) testte art arda gelir (`ikizYanyana`); tekrar gelen soru çiftin arasına girmez. `testSoru` → testte sorulan sayı; `testSec` havuzdan en çok ⌊n/3⌋ çift + tek sorular seçer (havuz büyük olduğu için her çözüşte sorular değişir; seçilmeyen çiftin bir üyesi tek soru olarak gelebilir).
- **Veri:** `araclar/dikkat/<kod>/pilot.py` → `VURGU`, `NE`, `EKSORU`, `IKIZ`, `TESTSORU` (açıklamalar `uret.py` başlığında). Uygulanan: fen1'in bütün paketli konularında Öğren vurgusu; u3k1 (4 çift, havuz 15, testte 11) ve u3k2 (3 çift, havuz 12, testte 9) testlerinde `ne` + ikiz.
- **Analiz:** `ne === 1` olan sorularda ilk deneme doğruluğu ile `ne === 2` karşılaştırması; ikizlerde ikinci sorunun doğruluğu; Öğren'de `kalp: -2` sorularında ilk deneme doğruluğu ve `hizli` oranı (dokunma kalkınca düştü mü).

### Soru öncesi adım ayarı, metinli sorular ve Kısa Cevap (17 Kasım 2026; Kemal'in kararı)
Kemal taslakta Fen u3k1 testini denedi: son 2 soru (metinli) hâlâ "sorunun kalbine dokun" istiyordu ve "Metne göre…" yazıp metni dokunmadan önce göstermiyordu; "ne istiyor" adımının Ela'ya aynı soruyu iki kez çözdürdüğünü, oturumu uzatıp yorduğunu düşünüyor (tahmin, ölçülmedi).
- **Metinli/kanıtlı sorular** (okuPilot açık derslerin paketli konularında; Türkçe'nin kanıtlı soruları dahil): dokunma yok. Soru kelimesi sarı (`vurgu` > `tetik` > yoksa `bolge`), metin + "Aradığın" şeridi + "Kanıtı bul" hemen açık; şıklar kanıttan sonra. Kayıt `kalp: -2`.
- **Kısa Cevap:** sorunun kalbine dokunma yok; soru kelimesi sarı, üç şıklı "Soru senden ne istiyor?" hemen açık. Kalıp ekranında da sarı vurgu. Kayıt `kalp: -2` (ogren-kisa-oku değişmedi).
- **Soru öncesi adım (Test)** — Veli Paneli → Kullanım modu, ders ders (`ayar().onAdim[kod]`): `kademeli` (varsayılan) / `acik` / `kapali`. Adım = `ne` varsa "ne istiyor", yoksa sorunun kalbine dokunma. **Matematik tuş takımı / sayı doğrusu sorularında dokunma her zaman kalır** (Kemal'in kararı, 17 Kasım 2026; ayardan etkilenmez, sayaca yazılmaz). Kapalıyken soru Öğren'deki gibi gelir (soru kelimesi sarı, şıklar açık), kayıt `kalp: -3`. İkiz sorular her durumda kalır.
- **Kademeli** (`ON_ADIM = {pencere: 10, kapan: 0.75, acil: 0.60}`, `onAdimKaydet`, durum `ela7:<kod>:onadim` — buluta eşitlenir, Ela'nın bütün bağlı cihazlarında aynı): adım açıkken her adımın sonucu (ilk seferde = 1) son 10'luk pencereye yazılır; pencere dolu ve oran ≥ %75 → o derste kapanır (Ela'ya övgü notu: "Bu adım artık dinlenecek"). Kapalıyken her Test sorusunun ilk deneme sonucu (`sonuc === 1`) pencereye yazılır; oran < %60 → yeniden açılır (ilk "ne istiyor"da "Bir süre bu adımı yeniden yapalım"). Değişim olayı `onadim` (durum, oran); Veli Paneli bunları silinemez işaret olarak gösterir, önce/sonra karşılaştırması yapılabilir. Veli seçimi değişince işaret `tur: "onadim"`.
- Yalnız Test'te (`soruAkisi` → `opts.test`). Öğren, Hazır mısın?, Sıra sende, Konuya Bak, Atölye, Yazılıya Hazırlık değişmedi (matematik tuş takımı / sayı doğrusu sorularında dokunma Öğren'de ve Test'te kalır — Kemal'in kararı).
- Eşikler kalibre değil: pencere kısa (bir testte kapanabilir). Kayıt gelince bak: kapanmadan önce/sonra ilk deneme doğruluğu, soru başına süre, kaç kez geri açıldı.
- Test: `ONADIM=kademeli|acik|kapali|kapanis|acilis python3 araclar/dikkat/test_dikkat.py <kod> <konu>`.

### İlk dönem kapsamı diğer derslerde (17 Kasım 2026; Kemal'in onayı)
- **"Ne istiyor" verisi olmayan Test sorusunda dokunma yok:** soru kelimesi sarı, şıklar açık (`kalp: -2`). Ön adım yalnız `ne` yazılmış sorularda (ikizler) çıkar. Matematik tuş takımı / sayı doğrusu soruları ayrı (dokunma kalır).
- Diğer derslerde yalnız Ela'nın henüz çalışmadığı ünitelere, konu başına 3 ikiz çift; `ne` yalnız ikizlere. Paketsiz konular (tr1 u2, din1, bil1) kapsam dışı: dikkat paketi olmadan motor bunlara dokunmaz, zaten dokunma adımı da yok.
- **Metinli bölümü olmayan konuda `testSoru`** (Türkçe): `testSec(d.sorular, d.testSoru, kanitli)` — kanıtlı sorular her zaman sorulur, kalan yer ikiz çiftleri ve tek sorularla dolar. Üretici artık `TESTSORU`'yu metinlisiz konuda da kabul eder.
- Üretici: `NE` yalnız Test sorularına yazılır; aynı metinli kart sorusuna yapışmaz (Türkçe u3k2'de "Hangisi nesnel bir ifadedir?" kart sorusuyla çakıştı).
- Veri dosyasında `_eski(konu, soru başı, {eski çeldirici: yeni})` yardımcısı: eski sorunun bir çeldiricisini ikiz eşinin cevabıyla değiştirir (örnek `araclar/dikkat/tr1/pilot_u3.py`). Soru başları benzersiz olmalı (ikiz eklenince "Hangisi bir hikâye unsuru" iki soruya uyar).
- Durum: tr1 3. tema tamam (u3k1–u3k8: 24 ikiz, 25 yeni soru, 48 `ne`). Sırada mat1 u2–u4, sos1 u3 (+ `kavram`), ing1 u3–u5, own1 u3–u4.

## Kaldığın yer (11 Kasım 2026; bütün dersler)
- Ders adreste konu olmadan açılınca (`/fen1/`): son çalışılan konu (`son`); o konu tamam (yeşil tik) ise sıradaki tamamlanmamış hazır konu/durak; hiç kayıt yoksa ilk tamamlanmamış konu (eskiden son hazır konu açılıyordu). Sekme: yarım test → Test; Öğren bitmediyse Öğren (kaldığı adım); Öğren bitti ve son sekme Öğren ise Test (`kaldiginYer`).
- Başlıkta robotlu tek satır not (`kalYerNot`, `.kal-yer`, × ile kapanır); olay `kal-yer`. Adreste konu varsa (ana sayfadaki ünite bağlantısı, menü) not çıkmaz.
- Oturum başı `KOC.plan` önerisi ("önce şuna bakalım mı?") **çağrılmıyor**: tek öneri budur. Tekrar zamanı gelen Ara Durak başlıktaki şeritte ve menü rozetinde görünmeye devam eder.

## Kalıplı yazma ipucu: doğru cümleyi seç (11 Kasım 2026; bütün dersler)
- Kısa Cevap'ın "Kalıpla yaz" ekranındaki İpucu ve Yazılıya Hazırlık'taki 2. ipucu basamağı, her parçanın doğru cümlesini (`ornek`) iki çeldiriciyle (`havuz`) işaretsiz bir liste olarak "Sadece oku" diye gösteriyordu; Ela yanlış cümleleri de bilgi gibi okuyordu (Kemal fark etti: Fen u3k1 "Fiziksel sindirim" altında kimyasal sindirimin tanımı da vardı). Veri doğruydu, gösterim yanlıştı.
- Artık `ipSecHTML`: her parça için "Hangisi doğru? Dokun."; yanlış dokunuş üstü çizili kapanır, 2. yanlışta doğru gösterilir, sonra yalnız doğru cümle kalır. Bütün parçalar bitince "Anladım, şimdi yazacağım" açılır. Olay `ipucu-sec` (parca, dogru 1/0). Tıklama belge düzeyinde dinlenir (yeniden çizimde bağlamaya gerek yok).
- `havuz` alanının anlamı değişmedi: çeldirici cümleler (uret.py kontrolü aynı).

### Öğren vurgusu — bütün dersler (12 Kasım 2026)
- Vurgu kaynağı sırası: `VURGU` (elle) > `tetik` (GEN kalıbı) > `VGEN` yedek kalıbı ("ne demek", "ne yaparız", "kime sorulur", "Ne yaptı"). Üretici (`uret.py`) ayrıca anlamı değiştiren sözcükleri ekler (`vurgu_ek`, `VMOD`): en az/en çok/en son/en doğru, ilk, son olarak, önce (yalnız soru kelimesinin hemen önünde), doğru/doğrudur, yanlış, hatalı, değildir, yoktur — soru kelimesine en çok bir kelime arayla ya da son cümlenin son 3 kelimesinde; cümle sınırını geçmez; geometrideki "doğru parçası" hariç.
- Uygulandığı yer: fen1, tr1, mat1, sos1, ing1, own1'in dikkat paketli 72 konusu. Paketsiz konular (bil1, din1 ve diğer derslerin eski konuları) Kemal'in kararıyla kapsam dışı: onlarda soru eskisi gibi düz.
- İçinde `<b>` ya da `[[ ]]` olan sorularda vurgu yok (düz görünür). `{{İngilizce}}` parçaları tek blok kalır, vurgu Türkçe soru kısmına düşer.
- Test'te `ne` verisi olmayan sorularda sorunun kalbine dokunma adımı sürüyor; `ne` + ikiz verisi ünite ünite yazılıyor (fen1 u3k1–u3k2 `pilot.py`; fen1 u3k3–u3k10 `pilot_u3.py`, 12 Kasım 2026: 105 soruda `ne`, 29 ikiz çift, 30 yeni soru; üretici klasördeki bütün `.py` dosyalarını birleştirir). İkiz eşinin cevabı çeldiricilerden birinde bulunsun (yoksa ayırt etme ölçülmez); ipucu eşin cevabını söylemesin (ikizler karışık sırayla gelir).

## Yazılıya Hazırlık · Matematik 2. yazılı (30 Aralık 2026; skill'e taşınacak)
- (ESKİ, aşağıdaki sadeleştirmeyle değişti) `mat1` d1y2 (`#yazili2`, Senaryo 3, 7 soru): MEB örnek sorusu yok → `soruBaslik: "Örnek Sorular"`, `soruEtiket: "Soru"`; sorular kitaptaki soru kalıplarından yeni sayılarla. Senaryo: MAT.7.4.2 (2), 7.4.4 (1), 7.4.5 (1), 7.4.6 (1), 7.6.1 (2).
- Kemal'in amacı: Ela önce denesin, bir şey yazsın, çözemezse de puan alsın → her Hatırla kartının son maddesi **"Takılırsan bunu yaz"**; anahtarların ilki çoğunlukla formül ya da ilk işlem.
- Kazanımda isteğe bağlı `izle: [{konu, ad}]` → Hatırla kartının başında "🎬 Önce izle: …" (yeni sekmede `#<konu>/hizli`). Yeni animasyon üretmeden var olan İzle kullanılır.
- `soruBaslik` varsa Konu Tekrarı ve prova köprüsü metinleri "MEB" demez (`yzSoruKucuk`).
- Çizimler `cizim_mat.py`: `kutu_svg`, `acinim_svg`, `iki_kup_svg`, `cizgi_grafik`, `dereceli_svg`, `h_*`.

### d1y2 sadeleştirme: "az ama öz" (30 Aralık 2026, Kemal; skill'e taşınacak)
- MEBİ "Yazılıya Hazırlanıyorum" (19 soru) geldi: 13'ü Senaryo 3'ün kazanımlarında. Sitede 9 MEB sorusu (★★★ 6, 9, 11, 16, 18 · ★★ 8, 13, 17 · ★ 5), 5 benzer (yalnız ★★★), 5 konu, 1 prova, 11 animasyon bölümü. Önce geçer not, sonra ek; uzun ve zor olanlar kenarda.
- **`mebAyrilan`** [{no, kazanim, neden}]: senaryoya giren ama bilerek konmayan MEB soruları. Kapsam notunda ve "Bu yazılıda olmayanlar"da numarası ve nedeniyle görünür; doğrulayıcı dahil + ayrılan + hariç = 1…mebToplam ister.
- İkiz yalnız `oncelik: 3` (ya da önceliksiz) soruda zorunlu.
- **`cevapSvg`** (madde): çizim isteyen soruda örnek çizim; kontrol ekranında ve çalışma kâğıdının cevap anahtarında.
- **Anahtar kökünde `#`** = sayı sınırı: `"#20"` 200'de, `"#2"` 2,5'te bulunmaz (`yzKok` = `kok_bul`). Eşleştirme artık kıvrık kesmeyi (’) ve ondalık noktayı (0.5) da tanır. Karar kökleri yalın ad olmasın ("2. oda" değil "2. odaya", "2. oda, ç"): öğrenci satırları etiketlerken kendiliğinden puan alıyordu.
- **Ek soru:** `mebSorular` içinde `ek: True` + `etiket: "Ek Soru 1"` (`no` yok) = MEB'de olmayan, bizim yazdığımız soru; MEB kapsamı sayısına girmez, notta "biz yazdık" denir (`yzAdi`). d1y2: Ek Soru 1 kaplama problemi (MAT.7.4.6), Ek Soru 2 evren ve örneklem (MAT.7.6.1; küçük kart + 18 sn'lik animasyon).

### Prova çalışma kâğıdı (30 Aralık 2026, Kemal; skill'e taşınacak)
- Provalar listesindeki "Kâğıda yazdır" → **"Çalışma kâğıdı"**; açık provanın başlığında da aynı düğme (`data-ck="prova:<id>"`; sınav modunda yok). Bütün derslerde ortak, veri gerekmez. Cevaplar kâğıtta yok; ayrı "Cevap anahtarı" düğmesi.
- `yzYazdir`: `@page` A4; yazma alanı sayısal derste 5 mm kareli (`yzKareli()`; SVG çizgi, arka plan değil), diğerlerinde 10 mm aralıklı satır; yükseklik cevabın adım sayısı ve uzunluğundan. Soru sayfa sonunda bölünmez. Görsel metnin yanında 96 mm; viewBox genişliği > 380 ise altında 150 mm.
- `yzSvgKagit(svg)`: koyu zemin için çizilmiş SVG'yi yazdırma sekmesinde beyaz kâğıda çevirir (yazı/çizgi koyu, geniş dolgu açık, küçük dolgu koyu; açık kutu üstündeki parçaya dokunmaz). Yalnız prova kâğıdı ve anahtarında; öbür çalışma kâğıtları (Hatırla, MEB, Konu Tekrarı, Kuark) koyu zeminli kaldı.
- Bilinen: bil1 Hatırla'da `tekrar` yok, o bölümün çalışma kâğıdı "basılacak soru yok" der.

## Yazılıya Hazırlık · Türkçe 2. yazılı, ülke geneli ortak (31 Aralık 2026; skill'e taşınacak)
- `tr1` d1y2 (`#yazili2`, 5 Ocak 2027 10.30, 40 dk): kapsam MEB "Ülke Geneli 1. Dönem 2. Ortak Yazılı Sınavlar Kılavuzu" (25 Aralık 2026) Ek-1: T.O.7.4, 7.8, 7.15, 7.18, 7.19, 7.20, T.Y.7.1, her birinden 1 soru; puanlar 1×10, 2×12, 3×14, 1×24 (hangi soru kaç puan, yazmıyor). Senaryo yok; `senaryo: "Ülke geneli ortak sınav"`, kapsam cümlesi **`kapsamNot`** ile (doluysa "MEB örneğindeki …" notunun yerine geçer).
- Sorular: MEB "Yazılıya Hazırlanıyorum" (7 soru = 7 konu, hepsi var), 7 benzer, 7 Hece'nin cevabı, 1 prova. 5. soruda şiirin tamamı yok (telif): dört mısra alıntı, tamamı MEB dosyasında s. 4.
- **`alt: ["silüeti", …]`** (soru): metinde altı çizili kelime (ekran, prova, kâğıtlar). **`metinDinle: true`** (yazılı verisi): soru metninin altında Dinle (provada yok). `tts.say` uzun metni cümle cümle okur.
- **Anahtar kökünde `^`** = kelime başı: `"^arı"` "onların" içinde bulunmaz (`yzKok` = `kok_bul`). "İstek" anahtarında sorunun kelimesi (kütüphane, park yeri) tek başına kök olmasın; "açık olmas-", "yapılmas-" gibi istek kökü yaz.
- Hazır kalıp: "Birbirini tamamlar. Biri …, öbürü … . Böylece anlatım daha etkili olur." (ikna sorusunda sonu "Böylece okur … ister."): 1b, 5b, 6b.
- Animasyon `araclar/izle/tr1/d1y2.py`: 12 bölüm, sahne içi robot **Hece** (ders.json `bot.svg`'den; `id='hece'`). Türkçede Pisi kullanma. Yazı tipi değişince kayan vurgu yerine metin içi `<tspan>` (`im()`). `uret.py` yalnız yazılı animasyonu olan derse "Animasyonlar" düğmesi eklemez.
- İkinci yazılı eklenince ders.json `yazili` öğelerine `hash` ve `dugme` yaz (`#yazili`, `#yazili2`).

## Yazılıya Hazırlık · Din Kültürü 2. yazılı, Senaryo 5 (31 Aralık 2026; skill'e taşınacak)
- `din1` d1y2 (`#yazili2`, 6 Ocak 2027): 7.1.3 ×2, 7.2.1, 7.2.2, 7.2.3 ×2. MEB'in 13 sorusundan 4–10 (7 soru) + Ek Soru 1 (kitap s. 35 "İnanıyorum Çünkü"; 7.1.3'ten sınavda 2 soru, MEB'de 1), 5 benzer, 7 Lekle'nin cevabı, 1 prova. ★★★ 4, 5, 7, 8, 10 · ★★ 6, 9, Ek 1.
- Hazır cümleler: 7.1.3 için d1y1'deki 5 Hazır Cümle; 7.2.3 için 4 Hazır Cümle (paylaşma, akraba ve komşu, ikram, birlik).
- **"Kaç tane" isteyen soruda anahtar:** sıra anahtarına ayırıcı grubu koy (`SIRA("2. çıkarım", CK, SEP, CK)`; SEP = nokta, satır, virgül). Yoksa "akraba ve komşu" tek çıkarımken iki sayılır. Soru yazdıran maddede ayırıcı "?" ya da nokta.
- "et için" kökü "ibadet için" içinde bulunur: `^et için`. "göster" kökü kıssadaki "teslimiyet gösterdi"yi de sayar: "gösterir", "gösteriyor".
- Animasyon `araclar/izle/din1/d1y2.py`: 10 bölüm, sahne içi robot **Lekle**. Peygamber ve melek çizilmez; kıssa sözle ve kurbanlıkla. Kâbe, tepe, çadır, zemzem ve hurma çizimleri orada.

## Yazılıya Hazırlık · Ek Sorular bölümü (1 Ocak 2027, Kemal; skill'e taşınacak)
- Neden: Türkçe öğretmeni ayrı bir çalışma belgesi verdi; eski soruların çıktısı alınmıştı. Yeni sorular mevcutlara karışmasın diye ayrı adım: menü, liste, çözüm, "Çalışma kâğıdı" hepsi kendi içinde. MEB listesi, kartlar, Konu Tekrarı, prova ve eski kâğıtlar değişmez.
- Veri: `Y.ek(id="ek1", etiket="Ek Soru 1", kisa="listede görünen ad", kazanim, oncelik, bilgi="soru üstünde robot cümlesi (bu biçimde yeni olan ne)", metin, svg?, alt?, maddeler, ikizler?)` → `ekSorular`; üstte `ekGiris`. `ekSorular` yoksa hiçbir derste bir şey değişmez. Madde kuralları MEB sorusuyla aynı (doğrulayıcı denetler); benzer isteğe bağlı.
- Kayıt aynı yerde (`k.meb[id]`), Yanlış Defteri ve kazanım halkası çalışır. "Bu soru senden ne istiyor?" şıklarında aynı kazanımın MEB notu kullanılmaz (aynı işi anlatır, iki doğru şık olurdu).
- Matematikteki iki ek soru (`ek: True`, MEB listesinin içinde) ayrı bir şeydir; ona dokunulmadı.
- tr1 d1y2: 6 ek + 3 benzer. Biçim öğretmenin belgesinden, metinler bizim (kopya yok). Kitaptaki "sevgi (hoşlanma)" = sevilen kişinin isteği (s. 99); övgü değil. "Karşılaştırma" da sayılabilecek sayı cümlesi kurma.

## Yazılıya Hazırlık · Sosyal Bilgiler 2. yazılı, Senaryo 1 (1 Ocak 2027; skill'e taşınacak)
- `sos1` d1y2 (`#yazili2`, 12 Ocak 2027): 7.2.1 ×1, 7.2.2 ×2, 7.3.1 ×2, 7.3.2 ×1. MEB'in 10 sorusundan 4–10 (7 soru) + 2 ek soru (Ek 1 İstanbul'un Fethi s. 97, 101; Ek 2 yenilik ve nedeni s. 126–128), 6 benzer, 7 Pusula'nın cevabı, 1 prova. ★★★ 4, 5, 7, 9, 10 · ★★ 6, 8, Ek 1, Ek 2.
- "Devşirme" ders kitabında geçmiyor (yalnız Enderun, s. 142); bilgi MEB çözümünden. İskânın amacı "kalıcı olmak" diye öğretilmez: sorunun kendisi bunu söylüyor; "Türk nüfusunu artırmak, güvenlik".
- Kuruluş + iş sorusunda sıra anahtarı kuruluş adlarıyla ayrılır (`SIRA("2. çalışma", IS, KUR, IS)`): tek kuruluşun iki işi iki kuruluş sayılmaz.
- Animasyon `araclar/izle/sos1/d1y2.py`: 10 bölüm, sahne içi robot **Pusula**. Gemi, saray, sur, matbaa, fabrika, tezgâh çizimleri orada.

## Yazılıya Hazırlık · Oturumlar: önce Ela tek başına, sonra birlikte (1 Ocak 2027, Kemal; skill'e taşınacak)
- Neden: Kemal başında durmadan kendi işini yapabilsin, "şuraya kadar tek başına, buradan sonrası birlikte" diyebilsin; birlikte yapılan soruyu Ela 2. ve 3. tekrarda yalnız yapsın. Konular oturumlara bölünür (önce bütün konular, sonra bütün sorular değil): erken konular unutulmasın.
- Veri: `Y.oturum(ad, [yalnız adımlar], [birlikte adımlar])` ve `Y.d["vakit"] = [soru id]` (vakit kalırsa; ★★★ olamaz). Adım "tür" ya da "tür:id": `ht` (animasyon + boşluklar), `soru`, `tekrar` (birlikte çözüleni yalnız yeniden yaz), `ikiz`, `kuark[:konular]`, `kart`, `okuma:id,id` (yazdıklarını birlikte oku), `prova`, `eksik`. Doğrulayıcı: her konu bir kez, her soru tam bir kez, tekrar ve okuma önceden çözülmüş soruya.
- Kim ne yapar: animasyon, boşluk, robotun cevabını düzeltme, kart = yalnız. Türkçe/Din/Sosyal soruları = önce Ela yazar, sonra `okuma`. Matematik soruları, en zor sorular, kâğıt provası = birlikte. Sonraki oturum `tekrar` ile başlar.
- `okuma`: site yalnız anahtar köke baktığı için yarım cevabı tam sayabilir; baba parçaları düzeltir, `meb` puanı ve Yanlış Defteri güncellenir. Bunun için yazılan cevaplar saklanır: `yazdi["<soru>|<harf>"] = {m, i, t}`.
- `oturumlar` yoksa eski başlangıç ve menü aynen kalır. Varsa eski bölümler "Bütün bölümler" altında durur, eski kayıtlar oturumda bitmiş sayılır. Süreler tahmindir (`yzOtDk`). Olay: `yazili-oturum`.
- **Alt adımlar görünür (1 Ocak 2027, Kemal):** başlangıçta her oturum açılır kart: numaralı adımlar (`yzOtNo` = oturum.adım, iki bölümde kesintisiz), arada kırmızı DUR çizgisi, sonra Birlikte. Sıradaki oturum açık, öbürleri dokununca açılır; soldaki menüde de açık/sıradaki oturumun adımları ve DUR görünür (`data-git="adim:i:bölüm:j"`). Henüz birlikte çözülmemiş `tekrar` 🔒 ile durur, böylece numara kaymaz.

## Yazılıya Hazırlık · Birlikte çöz, Hızlı Tekrar, Matematikte baba desteği (2 Ocak 2027, Kemal; skill'e taşınacak)
- **Birlikte çöz (`yzBirlikte`):** "birlikte" bölümdeki `soru`, `tekrar`, `okuma`, `eksik` adımları bu ekranla çalışır. Madde başına: Önce hatırlayın (hap + kısa animasyon, baba için de) → sorunun tamamı ve ne istediği → Ela'nın yazdığı, doğru yaptıkları, takıldığı yer → adımlar. Ela'nın doğru yaptığı adım yeşil gelir, takıldığı adımdan devam edilir; seçenek ve "Doğrusunu göster" var. Sözel derste sonda Ela cevabın tamamını kendisi yazabilir.
- Adım kaynağı: prova maddesinde `adim` (üreticide `Y.adim("p1", s1a=[P(…)])`), öbürlerinde `basamak.parcalar`, yoksa eşleştirme çiftleri. Sayı cevabında kök `#24` (sıfır fazlası kabul edilmesin).
- Yeni kayıtlar: `bir` (yarım kalan birlikte çözme), `zor` (basamak 2'deki hata sayıları), `yazdi["prova|p1|0|a"]`, `hizli`. Prova puanlanınca işaretler saklanır, `eksik` adımı oradan "şunu doğru yaptı" der.
- **Hızlı Tekrar (`yzHizli`):** kâğıtta provadan hemen önce; konu başına kısa animasyon → hap → 2–5 mini oyun (`BOS`, `DY`, `SINAV`, `SIRALA`); yanlış bilinen sonda bir kez daha gelir. Veri `Y.hizli(kod, anim bölümü, [hap], *oyun)`; sayılar prova ve MEB sorularından farklı, doğru/yanlışların hepsi aynı cevap olmasın. Oturum adımı `hizli`; menüde ve provada da var.
- **Matematik:** tek başına yalnız `izle` (animasyon); `doldur` (boşluklar), bütün sorular ve tekrarlar birlikte. `izle` ve `doldur` aynı konular için birlikte yazılır.
- **Türkçe, Din, Sosyal (2 Ocak 2027):** Prova oturumunda tek başına son adım `kart` yerine `hizli`; her prova maddesinde `adim` var. Kontrolden çıkan kurallar: adımda "1. tekniğin bölümü" yerine adı söyle ("Otorite bölümü:"), yoksa karışmış eşleşme kabul edilir; mini oyun örneği MEB, benzer, ek ve prova bağlamlarından farklı olsun; provadaki cevabın aynısını provadan hemen önce sorma; `k` köklerine çocuğun olası sözlerini ekle (ör. vezir, bağlı, mutsuz).
