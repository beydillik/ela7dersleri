# İzle — anlatımlı animasyon (pilot: Fen u3k1, u3k2; 3 Aralık 2026)

Kemal'in isteği: Ela bilgi kısımlarını okumadan hızla geçiyor. Konunun temeli, ders robotunun sesli anlatımı ve SVG
animasyonla verilsin; ardından Öğren eskisi gibi kavram kartlarıyla devam etsin.

## Ela'nın gördüğü (2. tur, 3 Aralık 2026)
- Öğren'in ilk adımları **İzle** bölümleri: her bölüm **ayrı bir Öğren adımı** (u3k1'de 18 → 22 adım). Eski "Bu konuda neler var?" giriş adımının yerine.
  Kemal'in gerekçesi: bölüm sonunda "Sonraki bölüm" ile "Kavram kartlarına geç" yan yana duruyordu, Ela atlayabilirdi. Artık tek düğme Öğren'in **Devam**'ı.
- Bölüm sonunda tek soru: resimde dokunma (`hedef`) ya da iki seçenek. 2 hak; ilk yanlışta ipucu, ikincide doğrusu. Soru gelince parıltılar söner ve Kuark köşesine döner.
- İlk izleyişte Devam soru cevaplanınca açılır; Devam'a basınca sonraki bölüm **kendiliğinden başlar**. İlk bölümde (ve sayfa yenilenince) "▶ İzlemeye başla" düğmesi
  (tarayıcı sesi ancak dokunuştan sonra açar). Bitmiş bölüme geri gelince "Bölümü tekrar izle", Devam açık.
- Ses animasyonda hep açık. **💬 Alt yazı: açık/kapalı** (varsayılan kapalı, cihazda `ela7:izle-altyazi`). Ses çıkmazsa alt yazı kendiliğinden açılır.
- **Kuark işaret eder:** anlattığı yerin yanına süzülür, sarı ok hedefe bakar (sağ/sol, sığmazsa alt/üst). Hedef: adımın `isaret`'i, yoksa ilk şekil `vurgu`'su,
  yoksa hareket eden nesne. Veli Paneli → Ayarlar → "Animasyonda robot anlattığı yeri işaret etsin" (`kuarkIsaret`, varsayılan açık).
- **Kavram kartı (İzle'li konuda):** Kuark kartı cümle cümle okur, okunan cümle sarı. İlk okumada Devam okuma bitince açılır (bekleme çubuğunun yerine; Öğren bir kez
  bittiyse beklemez; erken dokunuşta kısa not). Sayfa yenilenince kendiliğinden okumaz, "Kuark okusun" düğmesi yanıp söner.
  Resim yerine animasyonun o kavramı anlatan **karesi** (organ parlar, Kuark gösterir) ve **▶ Animasyonda izle** (o kavramın 10–30 sn'lik parçası, soru yok; "Kareye dön").
  Animasyonun tamamı kart kart tekrarlanmaz (Öğren'i uzatır).

## Veri
`araclar/izle/<kod>/<konu>.py` → `IZLE = {baslik, bolumler:[…]}`; `python3 -I araclar/izle/uret.py <kod> <konu…>` doğrular,
`public/<kod>/izle/<konu>.json` yazar ve konu dosyasına `"izle": <bölüm sayısı>` ekler (hata varsa yazmaz).
- Bölüm: `baslik`, `sahne` (SVG, `viewBox='0 0 400 300'`, tek tırnak), isteğe bağlı `bas` (bölüm açılırken anında uygulanan eylemler:
  önceki bölümün etiketleri, nesnenin yeri), `adimlar`, `sor`.
- Adım: `s` (anlatım, ≤32 kelime) + eylemler: `ac`/`kapa` [id], `vurgu` [id] (şekil parlar, yazı sarı olur), `sinif` {id: "+a -b"},
  `yol` {n: nesne id, p: [yol id | {p, a, b}]} (nesne yol(lar) boyunca anlatım süresince hareket eder), `sure` (ms, isteğe bağlı),
  `isaret` (Kuark'ın göstereceği öge; `null` = yerinde kal).
- `kartlar` {kavram adı: {bolum, kadar, vurgu, klip: [ilk, son]}}: kartın karesi = `bolum`'ün ilk `kadar` adımı uygulanmış sahne, `vurgu` parlar;
  "Animasyonda izle" = `adimlar[ilk:son]`. Her kavramın karesi olmalı (üretici denetler). Konu dosyasına `"izle": <bölüm sayısı>` yazılır.
- **Kamera (yakın çekim):** sahnenin içeriği `<g id='kamera' class='iz-kamera' style='--yakin: scale(3) translate(-137.3px, -106px)'>` içinde;
  `sinif {kamera: "+yakin"}` yakınlaşır, `-yakin` uzaklaşır (1,6 sn). Yakında ekran = 3 × (gövde − öteleme). Ekran etiketleri kameranın dışında çizilir;
  gövde etiketleri yakınlaşırken kapatılır (3 kat büyürler). Örnek: u3k1 3. bölüm (`MIDE`): katmanlı mide (degrade, kas lifleri, kıvrımlar), kenar karartması
  (`vinyet`), yemek borusunda dalga (`iz-dalga`), çalkalama (`iz-calkala`, `iz-dondur`), öz suyu damlaları (`iz-damla` + `.dm` `--dx/--dy`), kopan protein
  zinciri (`.pz` `--dx/--dy`, `.pz-bag`, sınıf `kirik`), mide çıkışı (`pilor`, `.pilor-ic`, sınıf `acik`).
- Sahne sınıfları: `iz-gizli` (başta görünmez), `iz-sik` (kasılıp gevşeme), `iz-kipir` / `iz-yavas` (hızlı/yavaş kıpırdama),
  `iz-iyi` / `iz-kotu` (yeşil/kırmızı parıltı), lokmada `kucuk`, `bulamac`. Hareket eden nesne `<g id='…' transform='translate(x y)'>`
  içinde, kendi merkezi 0,0'da çizilir; yol `<path>`'leri dönüşümsüz (mutlak koordinat).
- Kalp yakın çekimi (Fen u3k3, 3 Aralık 2026): `iz-atis` (kalp atışı: kasılıp gevşeme), `iz-akis` (kesikli çizgi, yolun yönünde akar: damarda kanın akış yönü; yol kalpten
  dışarı çizilirse kan dışarı akar). Hareket eden nesnenin içinde iki renk grubu (`…-k` kırmızı, `…-m` mavi) `ac`/`kapa` ile değişir (kan oksijen alınca/bırakınca).
  `yol` yalnız `<path>` alır: görünür damar bir `<g>` ise ayrıca görünmez bir yol (`y-…`) çiz.
- Dokunulabilir ögeler `data-tik='1'`; `sor.hedef` bunlardan biri, `sor.ad` görünen adı.
- Anlatım kitaptan (sayfa kuralı: `[s. N]` sayfanın sonu); kitap dışı basitleştirme varsa veri dosyasında yorumla belirt.
- İpucu cevabı söylemez (renk, "…dan sonraki durak", organın tanımı gibi ele veren ifadeler yok).

## Ses (OpenRouter; 2. tur)
- Robot sesi bir kez üretilir, siteye dosya olarak eklenir; her tarayıcıda aynı ses. Sırası: ses dosyası → tarayıcı sesi (bilinmeyen cümle) → okuma süresi + alt yazı (`SES`, defter.js).
- Ayar: `ders.json` → `bot.ses` = {model, ses, talimat}. Pilot: Kuark = `google/gemini-3.8-flash-tts`, ses `Puck` (Kemal Veli Paneli → Ses'te dinleyip değiştirebilir).
- Üretim: `.github/workflows/ses.yml` (taslak dalına İzle/konu/ders.json değişikliği gelince) → `araclar/ses/uret.py`: yalnız eksik/değişmiş cümleler, en çok 400 cümle/çalışma;
  OpenRouter `POST /api/v1/audio/speech` (mp3, olmazsa wav/pcm → ffmpeg ile tek kanal 64 kbps mp3). Dosyalar `public/<kod>/ses/<h>.mp3`, liste `ses/liste.json`.
  h = sha1(model|ses|talimat + "\n" + metin) ilk 16 hex; ses değişince hepsi yeniden üretilir, kullanılmayan dosyalar silinir. Anahtar: GitHub secret `OPENROUTER_API_KEY`.
- Metinler: İzle anlatım adımları + bölüm soruları + İzle'li konuların kart cümleleri. Cümle bölme kuralı JS (`sesMetin`, `sesCumleler`, `kartCumleler`) ve
  Python'da (`ses_metin`, `ses_cumleler`, `kart_cumleler`) birebir; test_izle.py sitenin istediği her cümlenin listede olduğunu denetler.
- `python3 araclar/ses/uret.py --say`: kaç cümle gerekli/eksik (anahtar gerekmez).
- Veli Paneli → **🔊 Ses**: OpenRouter anahtarı yalnız o cihazda (`or-anahtar:ela7`; buluta, yedeğe, analiz paketine girmez), ses modellerini listele, ses seç,
  örnek cümleyle dinle, "Seçimi kopyala" → Claude `bot.ses`'e işler.
  Ses listesi açılır menüdür: OpenRouter `/models?output_modalities=speech` → `supported_voices` (anahtar gerekmez); gelmezse Gemini'nin 30 hazır sesi
  Türkçe etiketle (parlak, neşeli…), liste hiç yoksa elle yazma kutusu. Model fiyatı altta (Gemini: dakika başı; ElevenLabs: milyon karakter başı).
  Aynı model+ses+talimat+cümle sayfa açıkken yeniden dinlenirse istek gitmez (harcamaz).
- **Maliyet (3 Aralık 2026 ölçümü):** fen1 u3k1+u3k2 = 118 cümle, 876 sn ses, $0,198 (Gemini 3.8 Flash TTS; ses saniyesi 25 jeton, $9/M).
  Gemini'de fiyat ses süresine bağlı: talimattaki "yavaş oku" süreyi ve fiyatı artırır. Üretilen mp3 depoda kalır; yeniden üretim yalnız metin ya da
  model/ses/talimat değişince (anahtar değişirse dersin bütün cümleleri yeniden üretilir). Google'ın listesine göre 3.8 TTS fiyatları 1 Ocak 2027'de ikiye katlanıyor.

## Ara Durak → Hatırla ve İzle (3 Aralık 2026)
- Kapsanan konulardan en az biri İzle'liyse Ara Durak'ta **🎬 Hatırla ve İzle** sekmesi çıkar ve varsayılan açılış odur (zorunlu değil; Hatırla'ya geçilebilir).
- **4 Aralık 2026'dan beri önce özet, sonra soru** (Kemal'in onayı; her yerde tek kural: önce izle, sonra soru — hemen soruyla başlayınca birkaç bilemeyen Ela'nın morali bozuluyor). Her bölümde önce **özet** oynar (`ozet: [adım sıraları]`; yoksa "Akılda kalsın" adımları + son adım; oynanmayan adımlar sahneye anında uygulanır), sonda bölümün **sorusu** gelir (Hızlı Tekrar'daki gibi bölüm sonu sahnesinde; parıltı kapanır, dokunma sorusunda `e-`/`l-` yazıları gizlenir). İlk seferde doğru değilse (ipucuyla doğru dahil) bölümün tamamı oynar, soru yeniden sorulur.
  - Eski akış (3–4 Aralık): soru animasyonsuz, başlangıç sahnesinde (`tekrarSahne`) sorulurdu. `tekrarSahne` artık Ara Durak'ta kullanılmıyor; verideki alan zararsız, motorda `soruOnce` seçeneği duruyor.
- Hız: Veli hızının 1,15 katı (1,1 × 1,15 ≈ 1,25), animasyon süreleri ve adım araları da. Yeni ses gerekmez (konunun kendi cümleleri).
- Kayıt `izle-tekrar` (kaynakKonu, izBolum, sonuc = özetten sonraki ilk cevap, sonra, tam, sureSn; 3–4 Aralık kayıtlarında sonuc animasyonsuz sorulan sorunundur). Konunun İzle ilerlemesine (`izle:<konu>`) yazmaz.
- Yeni İzle'li konu yazarken: her bölüme 2–3 adımlık `ozet` (bilgiyi taşıyan adımlar, "Akılda kalsın" dahil). Özet sorunun cevabını tek başına söylemek zorunda değil: bilemezse bölümün tamamı oynar. Bölüm sonu sahnesi cevabı ele vermemeli (zaten Öğren'deki İzle kuralı).
- Test: `python3 araclar/izle/test_izle_tekrar.py <kod> <durak>`.

## Ses kuralları (3 Aralık 2026)
- **Ses yalnız onaylı konuda üretilir:** konu dosyasında `"sesHazir": true` (Kemal animasyonu onaylayınca eklenir). İşaretsiz İzle'li konu tarayıcı sesiyle çalışır; taslak metne para ödenmez.
- Ses seçimi (model, ses, talimat) değişirse dersin bütün sesi yeniden üretilir; **hız** (`bot.ses.hiz`, varsayılan 1,1; Veli Paneli → Ayarlar → Robot okuma hızı cihaz bazında) ücretsizdir.
- Her dosyanın başında en az 250 ms sessizlik (`uret.py` kendiliğinden; var olanlar için `uret.py --bas`): ses çıkışı uyanırken ilk hece yutulmasın.
- Dokunma sorusunda yalnız `data-tik` organlar dokunuş alır (CSS); üstteki lokma, damla, etiket dokunuşu yutmaz.

## Kontrol
- `python3 araclar/izle/test_izle.py <kod> <konu> [--resim /tmp/iz]` (Playwright; sahte ses ve saat): bölümler ayrı adım, kendiliğinden başlama, Devam kilidi,
  yanlış→ipucu, alt yazı, Kuark işareti, kart okuma ve kilidi, kare ve klip, ses listesi uyumu, kayıt, yeniden açılış. `--resim` ile her bölüm sonunun ekran görüntüsüne bak (yazı çakışması, taşma).
  Sahte saatte CSS geçişleri ilerlemez: görüntüde yeni açılan yazı soluk görünebilir, hata değildir.
- Anlatımın kitapla uyumunu, cevapları ve ipuçlarını **ayrı bir alt ajan** kontrol eder.
- `araclar/dikkat/test_dikkat.py` İzle adımını izlendi sayıp geçer.

## Kayıt
`izle` (izBolum, toplam, sonuc 1/2/0, sureSn, sesli, altyazi, tekrar), `izle-bitti`, `izle-klip` (kartta "Animasyonda izle"), `kart-bekle` (izle: true). Kemal'le bakılacak: animasyonlu konularda Öğren kavram sorularının
ve Test'in ilk deneme doğruluğu, `hizli-gecis` oranı (animasyonsuz komşu konularla; kontrol grubu yok, eğilim olarak).

## Konu → 🎬 Hızlı Tekrar ve 🎬 Animasyonlar (4 Aralık 2026, Kemal'in kararı)
Amaç: Ela ödevden önce yalnız ödevin konusunu hızlıca tekrar etsin (bütün üniteye bakınca ödeve zaman kalmıyor ve yoruluyor).
- **Akış: önce animasyon, sonra soru** (Kemal: "hemen soruyla başlarsak birkaç bilemeyince morali bozulur"; Matematik gibi zor derslerde daha da önemli).
  Bölüm 1,15 × veli hızıyla (≈1,25) oynar, sonra bölümün sorusu (2 hak, ilk yanlışta ipucu, ikincide doğrusu). Yanlışta bölüm zorla baştan oynamaz.
- Başlangıç ekranı: "Hepsini izle" ya da bölüm seç (ödev bir bölümle ilgiliyse). İlk dokunuştan önce hiçbir şey oynamaz. Bitişte "x sorunun y tanesini ilk seferde bildin", "Baştan izle".
- **Konu sekmesi** `hizli` (yalnız `izle` alanı olan konularda). Sekme hatırlanmaz: konu normal açılınca eski sekmesiyle gelir.
- **Adres:** `#<konu>/hizli` (ör. `fen1/#u3k10/hizli`; veli WhatsApp'tan gönderebilir).
- **Animasyonlar listesi** `#animasyon`: ders.json `"animasyon": true` → başlıkta "🎬 Animasyonlar" düğmesi. Ünite ünite İzle'li konular, bölüm sayısı, "Öğren'de izlendi ✓"; satır → konunun Hızlı Tekrar'ı.
  `araclar/izle/uret.py` bir derse ilk İzle'yi yazınca `"animasyon": true`'yu ders.json'a kendiliğinden ekler (`"donem"` satırından sonra). Listede robot konu sorularını cevaplamaz ("önce konu seç").
- Öğren ilerlemesine (`izle:<konu>`, `ogren-bitti`) ve tamamlanma işaretine yazmaz. Yeni ses/animasyon gerekmez.
- Kayıt: `izle-tekrar` (`hizli: true`, `bolum: "hizli"`), `hizli-basla` (izBolum), `hizli-bitti` (toplam, ilk, sureSn); Veli Paneli olay listesinde görünür.
- Test: `python3 araclar/izle/test_hizli.py <kod> <konu> [<izlesiz konu>] [<animasyonsuz ders>]` (ör. `fen1 u3k10 u1k1 tr1`).

## Sesli kart — bütün dersler (5 Aralık 2026)
- Kemal'in onayı: Öğren'de her kavram kartını dersin robotu okur, okunan cümle sarı; ilk okumada Devam okuma bitince açılır (Öğren bir kez bittiyse ve sınıf modunda beklemez). İzle'li konuda her zaman; ötekilerde Veli Paneli → Ayarlar → "Kavram kartlarını robot okusun" (`kartOku`, varsayılan açık). Kapalıysa eski düzen (Dinle düğmesi, `kartBekle`).
- İzle'siz konuda kartın kendi çizimi kalır; ses tarayıcıdan (ücretsiz). Düğme yazısı robotun adıyla ("Lekle okusun").
- İngilizce derslerde kavram adı ve `{{…}}` parçaları en-US sesiyle (SES.konus → karma). `sesCumleler` `{{…}}` ve `[[…]]` içinde cümle bölmez (Fen'in ses dosyalarıyla uyum korunur: `uret.py --say` eksik 0).
- Test: `python3 araclar/izle/test_kart_oku.py <kod> <konu>` (açık + kapalı ayar).

## Ses kararı ve ders ders ses ayarı (5 Aralık 2026)
- Ses denemesi (Kemal + Ela): Gemini 5/5, Edge Ahmet (hız 1,1) 4/5, Piper (fahrettin, dfki, fettah; düz ve rötuşlu) 1–3/5 → **Piper elendi** (deneme Action'ı ve dosyaları silindi; `public/deneme/ses.html` Gemini + tarayıcı karşılaştırması olarak kaldı). Gemini dışındaki bütün sesler "I. Murad"ı yanlış okudu.
- Edge'in doğal sesleri **perde (pitch) ayarını yok sayıyor** (Kemal denedi); ücretsiz tarafta robotları ayıran yalnız ses (Ahmet / Emel) ve hız.
- **Ücretli ses (Gemini) yalnız animasyonda** (İzle, Hızlı Tekrar, Ara Durak tekrarı) ve yalnız **Fen, Matematik, Sosyal** derslerinde (`bot.ses` yalnız bu üçünde; tr1 ve bil1'den kaldırıldı). **Kavram kartları her konuda tarayıcı sesiyle** (İzle'li konularda da). `uret.py` kart cümlesi üretmez; fen1'de `bot.ses.kartlar: "koru"` → önceden üretilmiş kart sesleri silinmez ve çalınır. Fen 3. ünitede 676 cümlenin 292'si kart cümlesiydi (yeni konularda ses maliyeti ≈ %43 daha az).
- **Veli Paneli → Ayarlar → Robot sesleri (ders ders):** hız (0,9–1,4; ücretli sese ve tarayıcı sesine birlikte) ve tarayıcı sesi (Ahmet / Emel; varsayılan Ahmet, hız 1,1), "▶ Dinle". Ayar `dersSes[kod] = {hiz, ses}`, bağlı cihazlara buluttan gider. Eski tek `sesHiz` ayarı geriye uyum için okunur.
- **Roma rakamı:** tarayıcı sesine giden metinde "I. Murad" → "Birinci Murad" (`mathSay`, I–XII). Cümle bölücü (JS `sesCumleler` ve Python `ses_cumleler`, birebir) Roma rakamından sonra bölmez. Gemini dosyalarının anahtarı değişmedi.

## Kart sesi anahtarı ve düzeltmeler (5 Aralık 2026, Kemal'in geri bildirimi)
- "<Robot> okusun" düğmesi kalktı (anlamsızdı: dokununca baştan okuyordu, dokunmasan da okuyordu). Yerine **🔊 Ses açık / 🔇 Ses kapalı** anahtarı: okurken dokununca ses kapanır, okuma durur; kapalıyken dokununca açılır ve kart baştan okunur. Seçim cihazda (`ela7:kartSes`), sonraki kartlarda da geçerli. Kapalıyken ilk okumada Devam, kart okunacak kadar (4–15 sn) bekler. Sayfa yenilenince (dokunuşsuz gelişte) "Dinlemek için dokun". Kayıt `kart-ses` (durum açık/kapalı).
- Veli Paneli → Robot sesleri → "▶ Dinle" artık Veli'nin gördüğü seçimi çalıyor (bulut görünümünde yerel ayarı okuyordu; Emel seçilse de Ahmet çalıyordu). Ders ders ses ve hız **Ela'nın bağlı cihazında** eşitlemeden sonra geçerli; bağlı olmayan cihaz (ör. Kemal'in bilgisayarı) kendi yerel ayarını kullanır.
- Sesli okumada sayfa notları ("(s. 51)", "(SB s. 12)") okunmaz; cümle bölücü "s.", "vb.", "örn." gibi kısaltmalardan ve Roma rakamından sonra bölmez, sayfa notunu önceki cümleye bağlar (JS ve Python birebir; Fen'in ses dosyalarıyla uyum korunur: `uret.py --say` eksik 0).

## Sesli geri bildirim (5 Aralık 2026, Kemal'in isteği)
- Bölüm sorusunda robot cevabı sesle de karşılar (Öğren, Hızlı Tekrar, Ara Durak tekrarı; ortak `soruGoster`): doğru → "Evet, doğru bildin! Dikkatle izledin." (ipucuyla: "Evet, doğru! İpucunu iyi kullandın."); 1. yanlış → "Hayır, bu değil. <ipucu>"; 2. yanlış → "Hayır. Doğrusu: <cevap>." Ekranda aynı yazı. Ayrı "neden" cümlesi yok (Kemal: doğrusunu söylemek yeterli).
- Metinler JS `izGeri` ve Python `izle_geri` (araclar/ses/uret.py) ile birebir; `sesHazir` konularda Gemini sesi üretilir (fen1: 98 yeni cümle, ≈5.800 karakter).

## Sosyal İzle notları (u3k3–u3k4, 5 Aralık 2026)
- İstanbul planı (`istanbul()` u3k3.py): sadeleştirilmiş, ekran koordinatlı (Haliç, Boğaz, Galata, hisarlar, surlar); kızakla karadan yürütme `yol` ile.
- Anlatımda "Hz." yazılmaz, "Hazreti" yazılır: cümle bölücü "Hz."dan sonra bölüyor (ekrandaki SVG yazısında serbest).
- Yaka/bölge adı gibi `y-` kimlikli etiket dokunma sorusunun cevabını ele veriyorsa son adımda `kapa` ile kapatılır (yalnız `e-`/`l-` kendiliğinden gizlenir).
- Test betikleri (test_izle, test_izle_tekrar, test_hizli, test_kart_oku) sesli metni `sesad()` ile karşılaştırır: "II. Mehmed" → "İkinci Mehmed" (motorun `mathSay`'i ile aynı).

## Sosyal İzle notları (u3k5–u3k7, 5 Aralık 2026)
- `_harita.py`'ye dünya eklendi: `dunya(P, kl, tik=())` (okyanus zemini + çok kaba kıtalar + iç denizler; `tik` ile kıtalar dokunulabilir `r-kam/gam/afr/avr/avu`), `kisi()` (sapka: migfer, kavuk, fes, sapka, kep), `kutu()`, `bant()`, `gemi_g()` (yol boyunca giden gemi), `yolok()` (görünmez yol `y-<id>` + kesikli iz `<id>`). Avrasya tek parça: Avrupa'yı dokunma hedefi yapma (Asya da savunulabilir olur).
- Dünya turu gibi kenardan taşan yol: `yol` birden çok parça alır (`["y-mac1", "y-mac2"]`); gemi sağ kenardan sol kenara atlar.
- Kontrolün bulduğu genel hata: İzle seçmeli sorularında şıklar karışmıyor ve u3k1–u3k4'te doğru şık hep ilkti. u3k5–u3k7'de doğru şık yer değiştiriyor (`dogru: 1`); yeni konularda da dağıt.
- İpucu kalıbı: "… söz eden cümleyi hatırla." (yer göstermez, şıkkı elemez). "Pusula" robot adı; pusula konusu geçen yerde ipucunda robot adını kullanma.
- Kitap hangi ürünün/ham maddenin nereden geldiğini söylemiyorsa haritaya ad yazma; nokta + "kabaca gösteriyoruz".

## Sosyal İzle notları (u3k8–u3k9, 5 Aralık 2026)
- u3k1–u3k4'ün seçmeli sorularında doğru şık dağıtıldı (15 sorunun 8'inde `dogru: 1`); sos1 3. ünitede artık bütün İzle soruları karışık sırada. Ses henüz üretilmediği için yeniden ses gerekmedi.
- Avrupa ülkesine dokunma (u3k8 2. bölüm): `dunya()` üstüne aynı renkte, etiketsiz `ulke()` elipsleri (`data-tik`); elçinin oku ve ülke adı son adımda kapanır, renk cevabı ele vermez.
- Kıyafetle dokunma (u3k9 3. bölüm): `kisi(..., id_=, tik=True)` ile üç görevli (kavuk / fes / Avrupa şapkası); soruyu bilen yalnız anlatımda vurgulanan figürü tanır. Bu yüzden aynı konunun başka bölümlerinde fesi yalnız Tanzimat figürlerinde kullan, yeni orduya `kep` ver.
- Bir bölümde tam ekran örtü grubu (`imar`, `belv`) varsa: `bant()` ve sonra açılacak `kutu()`lar örtüden SONRA yazılır, yoksa örtünün altında kalır.

## Sosyal İzle notları (u3k10–u3k12, 6 Aralık 2026)
- **Sosyal ücretli ses kullanmaz** (Kemal'in kararı): Ela Sosyal'e Edge Emel sesiyle başladı; `sos1/ders.json` → `bot.ses` kaldırıldı, yerine `bot.tarayiciSes: "Emel"` (dersin varsayılan tarayıcı sesi; Veli Paneli → Robot sesleri seçimi önce gelir). `sesHazir` Sosyal'de anlamsız: `araclar/ses/uret.py` `bot.ses`'i olmayan dersi atlar.
- Divan üyeleri gibi sıralı figür satırında dokunma sorusu: ipucu sıraya ("…dan hemen sonra") değil göreve dayansın; hedef tek başına farklı biçimde (ör. tek grup figür) çizilmesin.
- Seçmeli soruda sahnede açık kalan basamak/kart bir şıkkın adını taşıyorsa (Darülfünun) çeldiriciyi ekranda olmayan bir adla değiştir ya da ögeyi kapat.

## Matematik İzle: u1k6 "Pisi çözüyor" (6 Aralık 2026)
- 5 bölüm (≈3 dk): işaret sayının parçası (−4 − 5), gizli artı ((−4) − (+5)), aynı işaret ((−3) + (−4)), farklı işaret ((−7) + 3; ters işaretliler → 0), çıkarmayı çevir ((−4) + (−5)). Sözler Beceri Atölyesi'ndeki Pisi'nin kural kartıyla (`BC_KART`) birebir; örnek sayılar kitap dışı, kurallar u1k6 (s. 65, 66, 69).
- **Pisi sahnenin içinde:** kök svg'de `data-robot='ic'` → köşedeki robot gizli (CSS `:has`; iki Pisi olmasın). Pisi `pisi` nesnesi: kapsülün yanına süzülür (`kay`), okla aşağı iner, sayı doğrusunda birim birim zıplar (`zipla`: her birim bir yay). Sayı doğrusu −9…9, `X(v) = 200 + 18v`.
- Kapsül, gizli artı (soluk +) ve fosforlu değişen işaretler Beceri Atölyesi'ndeki gösterimle aynı (`sayi()`, `kapsul()`); renkler mavi eksi / turuncu artı / altın sıfır.
- Dokunma sorusu yeni bir örnekte (bölüm sonunda "Şimdi sıra sende" adımıyla açılır): bölüm 1 "8 − (−3)"te sayının işareti olan eksi, bölüm 2 "−6 + 3"te gizli artılı sayı.
- Anlatımda sayılar sözle ("eksi dört"); soru ve şıklarda semboller. Tarayıcı sesi `mathSay` ile okur; ücretli sese giden metin `araclar/ses/uret.py` → `okunus()` ile aynı işaret kurallarından geçer ("8 − (−3)" → "8 eksi (eksi 3)"; dosya anahtarı ilk metinden, var olan sesler etkilenmez).
- `sesHazir` üretilen konularda veri dosyasına yazılır (`IZLE["sesHazir"] = True`); `uret.py` konu JSON'una taşır (gen_mat1.py yeniden yazınca kaybolmasın). u1k6: 6 Aralık 2026'da Kemal onayladı.
- `gen_mat1.py` konu dosyalarını yeniden yazınca `izle` alanı silinir: betik sonunda `araclar/izle/uret.py mat1 <İzle'li konular>` kendiliğinden yeniden çalışır.

## Beceri Atölyesi ↔ İzle (6 Aralık 2026)
- `ders.json` → `beceri.izle = {"konu": "u1k6", "seviye": {"0": [0, 1], "1": [2], "2": [3], "3": [4], "4": [3, 4]}}` (bölüm sıraları 0'dan).
- Seviye kartında **▶ Önce izle**; seviyeye **ilk girişte** "Pisi anlatıyor" yerine seviyenin bölümleri (önce izle, sonra soru); **Önce birlikte bakalım** (4 turda geçilemeyince) bölümleri oynatır, sonra "Şimdi sen dene: tur başlat" ve "Bir örneği adım adım çöz" (eski iki örnekli çözüm). "🔊 Pisi anlatsın" duruyor. Animasyonu olmayan seviyede eski akış.
- Oynatma Hızlı Tekrar gibi (`izleOynat` `tekrar: true`): Öğren ilerlemesine yazmaz. Kayıt `beceri-izle` (seviye, neden: once / ilk / birlikte, izBolum, sonuc, sureSn).
- Test: `python3 araclar/beceri/test_beceri.py` (ilk giriş animasyonu, iki bölüm sorusu, "Pisi anlatsın", birlikte bakalım → animasyon + örnek çözüm).

## Matematik ses kararı (6 Aralık 2026, akşam)
- Kemal: Pisi'nin Gemini sesi (Flash Lite, Leda) yabancı aksanlı; Edge Ahmet/Emel çok daha iyi. **mat1'de ücretli ses yok**: `bot.ses` kaldırıldı, `public/mat1/ses/` silindi, u1k6 `sesHazir` geri alındı. Varsayılan tarayıcı sesi Ahmet (hız 1,1); Veli Paneli → Robot sesleri'nden Emel seçilebilir. Ücretli ses artık yalnız Fen'de.

## Matematik 2. tema İzle: u2k1 ve u2k2 "Pisi gösteriyor" (10 Aralık 2026)
- **u2k1** (5 bölüm ≈ 3,3 dk): altı yön (yön kâğıdı) · önden görünüm · saklanan küpler (öndeki sıra öne çekilir) · üstten ve sağdan · ayna (arka, sol, alt). **u2k2** (5 bölüm ≈ 2,8 dk): yüz-ayrıt-köşe · karşılıklı yüzler eş (yüz karşısına kayar) · kes, düz aç (haç açınım) · başka açınım (1-4-1) · açınım kapanır mı (6 yüz, eşler karşılıklı, binme yok). Tarayıcı sesi (Ahmet).
- **Afin geçiş (yeni, motor CSS):** `.iz-afin` öge `--a` dönüşümünden `--b`'ye 1,6 sn'de kayar (öge ya da ebeveyni `b` sınıfını alınca: `sinif {id: "+b"}`; `-b` geri). Birim kare `<rect width=1 height=1>` + `matrix(...)`: küp yüzü → görünüm karesi, kutu yüzü → açınım. Yardımcılar `araclar/izle/mat1/_t2.py` (`afin`, `m_on/m_ust/m_yan/m_hucre`, `yapi`, `gor`, `izgara`, `ok`). **Vurgu (`iz-vurgu`) tek bir afin rect'e verilmez** (süzgeç ölçeklenip sahneyi kaplar); grubuna ya da ayrı bir çerçeveye verilir.
- Seçmeli bölüm sorularında doğru şık konumu dağıtıldı (motor karıştırmaz). `test_izle.py` artık önünde beceri olmayan konuda (Hazır mısın? ile başlayan Öğren, ör. u2k2) hazırlıksız konu dosyasıyla sınar.

## Matematik 2. tema İzle: u2k4 ve u2k5 (17 Aralık 2026)
- **u2k4 "Pisi dolduruyor"** (5 bölüm ≈ 2,9 dk): hacim kapladığı yer · kapla mı, doldur mu · aynı nesneyle ölç (12 bilye / 8 blok → 12 / 16 küp) · birim küp · katman katman say. **u2k5 "Pisi sayıyor"** (5 bölüm ≈ 3,1 dk): katman (Ahmet, 10 · 3 = 30, s. 139) · ayrıtları çarp · küp ve birimküp · aynı hacim, farklı prizma (12 küp) · ayrıt iki katına çıkınca (2 → 4 → 8 → 16). Tarayıcı sesi (Ahmet).
- Yardımcılar `araclar/izle/mat1/_hacim.py`: `kupler`, `grup`, `dusen` (yukarıdan inen katman), `tel`, `olcu`. Kayan grup: `.iz-afin` + `matrix(1,0,0,1,dx,dy)`.

## Matematik 2. tema İzle: u2k6 ve u2k7 (17 Aralık 2026)
- Kısa. **u2k6 "Pisi basamaklarda"** (4 bölüm ≈ 2,5 dk): koliye kaç kutu sığar (s. 145) · birim basamakları · virgül üç kez kayar · önce aynı birim. **u2k7 "Pisi su dolduruyor"** (3 bölüm ≈ 1,7 dk): bir küp, bir litre · sıvı basamakları · su neden yükseldi. Tarayıcı sesi (Ahmet).
- Yardımcılar `araclar/izle/mat1/_birim.py`: `basamaklar`, `gecis`, `hop` (Pisi basamaktan basamağa sıçrar), `blok` (ızgara çizgili; 1000 küpü tek tek çizmez). Su seviyesi: `.iz-afin` + `matrix(1,0,0,oran,x,taban)`.

## ⚡ Hızlı / 📖 Detaylı görünüm (24 Aralık 2026, Kemal'in kararı)
Gerekçe: Ela animasyonları ilgiyle izliyor ama bütün konu uzayınca sıkılıyor, ödeve zaman kalmıyor; animasyondan animasyona geçmek zordu (konunun sekmelerine düşüyordu, bitince "sıradaki" yoktu).
- **Detaylı** = konunun sekmeli hâli (değişmedi). **Hızlı** = tek akış (`renderHizliKonu`): İzle bölümleri + soruları (İzle'siz konuda sesli kavram kartı + kavram sorusu, `bilgiKartHTML`) → Hap bilgi (`akildaKalsin`, robot okur) → kısa oyun (`hkOyun`: tek gruplama / 5'lik eşleştirme / İngilizce'de Dinle ve Bul; İzle'li Matematik'te 3 kavram sorusu; kartlı Matematik'te yok) → "Ödeve hazırsın" (beceri turu, Testi çöz, Sonraki konu). Yeni içerik gerekmez; 2. dönem konuları da kendiliğinden gelir.
- **Yerleşim (Kemal'in geri bildirimi, aynı gün):** düğme sol menünün en üstünde. Hızlı'da menüde yalnız konular ve açık konunun bölümleri (`hizliAgac`, `S.hk`); Ara Durak Detaylı menüde (beceri ve Dedektif: aşağıda). Üstte yalnız konu adı ve "2 / 8". Menü kapalıyken (dar ekran, dar şerit) düğme ve bölüm şeridi (`.hk-serit`) konu başlığında. Geniş ekranda soru animasyonun yanında.
- **Matematik'te beceri ve İşlem Dedektifi Hızlı'da isteğe bağlı (25 Aralık 2026, Kemal'in isteği):** açık konunun menüsünde beceri bölümlerden önce, Dedektif sonra (`hizliAgac`); konunun başında tek satır öneri "🧮 İstersen önce hazırlan: …" (`#hkHazir`; bugün bir tur yapıldıysa ya da beceri tamamsa çıkmaz, animasyon başlayınca kalkar); son ekranda "Ödevden önce bir tur ister misin?" düğmeleri (Dedektif önce). **Zorunlu adım değil:** "Ödeve hazırsın" ve `hizli-bitti` bunları beklemez. Beceri / Dedektif sayfasında menü Hızlı kalır; başlıkta ve tur sonunda "⚡ Konuya geç". Kayıt: `beceri-ac` / `dedektif-ac` → `hizliYer` (menu / basta / sonda). Test: `araclar/beceri/test_hizli_beceri.py`.
- Menü hangi görünümdeyse konu onunla açılır (`menuGor`, `S.gorMenu`). Ara Durak'tan "Konuda bak" ve Hızlı'dan "Testi çöz" Detaylı açar (`S.detayAc`). `#<konu>/hizli`, Animasyonlar listesi ve "Sırayla tekrar et" Hızlı görünümü açar.
- **Varsayılan:** veli ayarı `gorunum` (Veli Paneli → Kullanım modu); seçilmediyse bağlı cihazda (Ela) Hızlı, bağlı olmayan cihazda Detaylı. Ela'nın seçimi cihazda (`ela7:gorunum-el`), veli ayarı değişince sıfırlanır. Sınıf modu hep Detaylı.
- **Bitti sayılması:** bütün bölümler görülünce `hizli-bitti:<konu>` {t, kez, ilk, toplam}; menüde ⚡, Test kilidi açılır (`testAcik`). Yeşil tik yalnız Test'ten. Hızlı'da izlenen bölüm Öğren'in İzle'sinde de izlenmiş sayılır; `ogren-bitti` yazılmaz. Yarım kalan yer `hk:<konu>`.
- **Kayıt:** `gorunum`, `hizli-konu-basla`, `hizli-konu-bitti`, `hap`, `izle-tekrar` (hizli: true); `bolum: "hizli-konu"`. Bakılacak: yalnız Hızlı yapılan konularda Test'in ilk deneme doğruluğu ile Öğren'i de bitirilen konular (2. dönem kararı buna göre; kontrol grubu yok, eğilim).

- **Dersin açılış görünümü (25 Aralık 2026):** ders.json `"gorunum": "hizli"` → veli seçim yapmadıysa ders her cihazda Hızlı açılır (`gorunumVars`). İlk kullanım fen2: 2. dönem dersleri önce yalnız Hızlı için hazırlanır (Kemal). Detaylı düğmesi durur; paketsiz konunun sade Öğren / Test hâlini açar. Test betikleri Detaylı'yı açıkça ister (`gorunum:'detayli'`).
- **2. dönem Hızlı konusunun içeriği (fen2):** 5–7 kavram (kart + soru; kartlı konuda bölümün kendisi, İzle'li konuda Eşleştir ve robot için), 5–6 `akildaKalsin`, 8 Test sorusu, 4 İzle bölümü (≈2–2,5 dk), 2–4 ara soru, 2 boşluklu hap. Paket verisi (NE, ikiz, Kısa Cevap, metinli) yok. Kartlı konu verisi parça parça dosyada olabilir: `araclar/hizli/<kod>_*.py`.
- **fen2 u4 içerik kontrolünden (25 Aralık 2026; yeni bloklarda baştan uy):** şıklı bölüm sorusunda `l-` etiketleri **gizlenmez** (yalnız dokunmalı soruda) → cevabı gösteren yazı ve çizim son adımda `kapa`; son "Akılda kalsın" o sorunun cevabını söylemesin. Test sorusu kavram sorusunun aynısı olmasın (yeni durum, sayı ya da ayırt etme sorsun). İpucu kuralı söylemesin, düşündürsün. Aynı şeyin iki adı (kalın kenarlı / ıraksak) iki ayrı şık yapılmaz.
- **Sosyal 2. dönem (sos2, 26 Aralık 2026):** 3 öğrenme alanı, 18 konu (ü4 8, ü5 6, ü6 4); Emel sesi, ücretli ses yok. Ortak çizimler `araclar/izle/sos2/_yonetim.py` (sandık, meclis, konak, adliye, terazi, cami / kilise / sinagog, okul, araçlar, figürler; `koy(ic, x, y, k)`; kart SVG'leri de `kartsvg(...)` ile bunlardan). Bayrak, arma, fors, parti adı ve gerçek kişi çizilmez; siyasi sistemler ve dinler yorumsuz anlatılır, üç ibadethane aynı boyda ve devlet binasına gerçekten eşit uzaklıkta çizilir. "Eşit mesafe" gibi soyut söz sahnede ölçülebilir olsun. Bütün adımları tek görüntüde görmek için sahnenin `ac` / `kapa` / `yol` eylemlerini uygulayıp yan yana basmak (yaklaşık 10 sn) hatayı Playwright akışından önce gösterir. u4k5–u4k8'de eklenen parçalar: tapınak, levha, taç, kral, kadın, dünya küresi, kalkan, ferman, takvim yaprağı, tabela, büyüteç. İçerik kontrolünden: bant ve bölüm başlığı bölüm sorusunun cevabını yazmasın (ikisi de soru anında ekranda kalır); "1946'dan önce" gibi ucu açık zamanda çeldirici tarihen doğru olabilir; tek parti dönemine benzeyen kurgu soruda "hayalî bir ülke" de; kurum ve parti adına gelen ek kesmeyle ayrılmaz (Fırkasıdır, Birleşmiş Milletlerden). Kitap s. 50 ile s. 51 kadınların milletvekili hakkında çelişir: 1934 esas, 1924 Anayasası ile birleştirilmez. u5k1–u5k6 (ekonomi) çizimleri `araclar/izle/sos2/_ekonomi.py`'de (fabrika, uçak, tren, makine, kamyon, market, kumbara, para, İHA, uydu…); silah yerine kapalı sandık çizilir, girişimcilerin yüzü çizilmez. İçerik kontrolünden: Test sorusu bölüm sorusunu ve ara soruyu da tekrarlamasın (yalnız kart sorusunu değil); ülke kartında "düşük gelir" gibi etiket "akılda" sözü olmaz, ülke halkı için "cümlede göster" yazılmaz; "tek başına yetmez" kalıbında çeldirici de eksik kalabilir. Kitapta Misak-ı İktisadi'nin 4. maddesi s. 76 ile s. 111'de farklı: s. 76 esas, madde numarası sorulmaz. u6 (Blok 4): ortak çizimler `_bilim.py` (nanobot, trafik ışığı, matbaa, usturlap, vazo, çöp kutusu…); bilim insanının kartında dönemine ait alet çizilir (15. yüzyılda teleskop olmaz). Bölüm başlığı ve bandı soru anında ekranda kalır: sorulan adımın adını taşımaz ("Planla, araştır, incele" → "Serap işe koyuluyor"). Animasyon bölüm sorusu, kart sorusu ve hap aynı bilgiyi sormaz; tarihî kişide çeldiricinin de o alanda çalışmadığına bak (Harezmi astronomi ve coğrafyada da çalıştı).
- **Türkçe 2. dönem (tr2, 26 Aralık 2026):** 3 tema, 25 konu (ü4 7, ü5 10, ü6 8), 9'u İzle'li; Hece, tarayıcı sesi. Ortak çizimler `araclar/izle/tr2/_sanat.py` (kilim, çini, hat, halk oyunu, meddah, perde, orta oyunu; temel parçalar sos2'den). Kemal'in kararı: 8 Test sorusunun 2'si kısa metinli ve kanıtlı (`metin` 3–5 cümle, `kanit`, `kanitIpucu`, 4 adımlı `yardim`, `serit`; NE ve ikiz yok); metinler bizim yazdığımız metinlerdir, açıklamada `(s. N; metin bizim)` diye belirtilir. s. 44 gibi cevabı kitapta olmayan etkinliklerde kural TDK'dandır ve `kural TDK` yazılır. Yan yana iki dokunma hedefi arasında en az 8 birim boşluk bırak (yakın dokunuş toleransı ikisini birden bulursa dokunuş sayılmaz). Blok 2 dersi: menüde görünen bölüm adı ve bant da ara sorunun cevabını yazmamalı ("Bulutlar ne yapıyor?", "Öpen bulutlar" böyle değişti); cami, desen, şema çizimleri `_sanat.py`'nin sonunda. 5. tema çizimleri `araclar/izle/tr2/_okuma.py` (kelime kutucukları `kel`/`satir`, okuma araçları, konuşan kitap). Zarflarda kitabın "epey vakit geçirdim" cümlesi kullanılmaz (orada "epey" sıfat da sayılabilir). 6. tema çizimleri `araclar/izle/tr2/_hak.py` (üç ayaklı taht, şeker, ilaç, güneş, meşale, at, midilli, hafif araba, koru kapısı). `kartlar` → `kadar`, uygulanan adım SAYISIDIR (sıra numarası + 1): son gösterilecek adımın sırası 3 ise `kadar: 4`; bir eksik yazılınca kart karesinde vurgulanan öge gizli kalıyor (tr2'nin önceki 6 İzle konusunda 27 Aralık'ta düzeltildi).
- **Matematik 2. dönem (mat2, 27 Aralık 2026):** 5 tema, 34 konu, 9 blok, 18'i İzle'li; Pisi, tarayıcı sesi. Kemal'in kararı: yalnız 4 yeni beceri (Kaç katı? u6k1, Harfli terimler u8k2, Sözden ifadeye u8k5, Terazi u8k6), konunun bloğunda yazılır, menüde konudan önce durur. Çizimi hesaplanan konular betikten yazılır: `python3 -I araclar/mat2/u5.py` (konu JSON'u + izle ve hizli üreticileri); JSON elle düzenlenmez. 5. tema çizimleri `araclar/izle/mat2/_ucgen.py`: noktalar hesaplanır (`ayak`, `aciort`, `orta`, `kesis`), kâğıt katlama `kat(id, noktalar, u, v)` (`sinif {kat: "+b"}` + `ac: ["kat-arka"]`), `dik`, `esit`, `yay`, `pergel`. Yardımcı eleman renkleri sabit (açıortay mavi, yükseklik turuncu, orta dikme pembe, kenarortay yeşil); dokunma sorusunda bütün çizgiler tek renk, her birinin kendi işareti var. İçerik kontrolünden: "yardımcı eleman üçgenin içindedir" denmez (geniş açılıda yükseklik dışarıda); eşlik çiziği üç kenarda da görünmeli; açı çizimi yazılan ölçüye uysun; son adım "dik açı işaretini bul" gibi cevabı göstermez.
  - 6. tema (u6k1–u6k4, 27 Aralık 2026): `araclar/mat2/u6.py`, ortak çizim `araclar/izle/mat2/_oran.py` (şerit, kalem, tablo, çift sayı doğrusu, eğri ok); birinci nicelik mavi, ikinci turuncu. Yatay ilişki = sıra boyunca, dikey = yukarıdan aşağı (kitap s. 49). "Aynı kata çıkmak" deme (bina katı sanılıyor): "aynı sayıyla çarp". Çözümlü örnek `cozum` alanı.
  - u6k5–u6k7 (27 Aralık 2026) aynı betikte ("Blok 3" bölümü). Sesli: `oranSay` "%75"i "yüzde 75", "24 000"i tek sayı okur (`BIN` bölünmez boşluk koyar). Yazım: "8, 2'nin katı" ondalık gibi okunuyor → "8 sayısı 2'nin katı". Ters orantı yalnız "biri artar öteki azalır" diye anlatılmaz; sabit çarpım ya da "2 katına çıkınca yarıya iner" de söylenir. SVG `aria-label` tek tırnaklıdır: içine kesme işareti yazma.
  - 7. tema (u7k1–u7k4, 27 Aralık 2026): `araclar/mat2/u7.py`, ortak çizim `araclar/izle/mat2/_olasilik.py` (sayı küpü `zar`, madenî para, daire dilimi / çark, torba, top, harf kartı, `halka`). Yazı turuncu, tura mavi (kitapla aynı); birinci olay mavi, ikinci turuncu, ortak sarı. Kontrolden: her olasılık sorusunda "rastgele / bakmadan" ve "eş" yazılmalı; yaklaşan yazı ve tura sayıları değil yüzdeleridir; "ortak çıktısı kaçtır" yerine "hangi sayı hem … hem …"; "on iki olay" 12 diye duyulur → "on, her iki olay"; cümle çıplak sayıyla bitip yeni cümle başlamaz (sıra sayısı okunur: "14'tür. Tek…").
  - 8. tema 1. yarı (u8k1–u8k4, 27 Aralık 2026): `araclar/mat2/u8.py`, ortak çizim `araclar/izle/mat2/_cebir.py` (`karo`, `karolar`, `capraz`, `parca`). Birinci harf mavi, ikinci terim turuncu, çıkan kırmızı. Harfli ifade anlatımda da işaretle yazılır ("4x + 3x = 7x"): motor `cebirSay` okur (3a → "3 a", a² → "a kare", − → "eksi", 2(x + 3) → "2 çarpı parantez içinde x artı 3"); `test_ara.py` Matematik'te bu yüzden motorun `mathSay`'ini kullanır. Değişken olarak "m" kullanma (metre okunur). Kontrolden: harf nesne değil sayıdır (elma-armut benzetmesi yok, "x kilogram" var); "iki eksi yan yana artı" denmez; tek sayı denemek denkliği göstermez; animasyon sorusu kartın örneğiyle aynı olmasın.
- **Işık sahneleri (fen2 u4, `araclar/izle/fen2/_isik.py`):** ışın yolu gerçek kırılma oranıyla hesaplanır (`kir`); `isin()` kendini çizen ışın: `iz-gizli` grup içinde `<path class='iz-ciz' pathLength='1'>`, ok ucu `iz-uc` sonda görünür. Gökkuşağı ile güneş aynı karede çizilmez (güneş karşı yandadır). Sahne zemini köşeli çizilir (çerçeve zaten yuvarlak).

### Ara sorular: "dur, göster" ve boşluklu hap (25 Aralık 2026, Kemal'in onayı; pilot Fen u3k3, aynı gün Fen ve Sosyal 3. ünitenin hepsi, Matematik'in İzle'li 7 konusu)
Gerekçe: bölüm sorusu yalnız sonda geliyordu, hap bilgide hiç soru yoktu; Ela uzun süre yalnız izleyince dalabiliyor. Soru artarken test havası oluşmasın diye biçim farklı: 3–5 sn'lik dokunuş, **tek hak, puana ve ilerlemeye yazılmaz**.
- **Yalnız ⚡ Hızlı'da** (`izleOynat` `o.ara`, `araSor`). Detaylı, Ara Durak, beceri ve "Sırayla tekrar et"te yok. Ayar `araSoru` (Veli Paneli → Ayarlar, varsayılan açık).
- **Veri:** bölümde `"ara": {"sonra": 4, "soru": "… Dokun.", "hedef": "kilcal", "dokun": ["atar", "kilcal", "toplar"]}` (`sonra`: 0'dan adım sırası; o adım bitince durur). Ögelere `data-tik` gerekmez, `id` yeter; ince çizgide parmağın 26 px çevresindeki en yakın öge sayılır, iki ögeye eşit yakınsa sayılmaz (kutu sallanır). İsteğe bağlı: `es` {öge: hedef} (ayrı çizilmiş ama aynı şey sayılan öge), `gizle` [ögeler] (soru anında gizlenir), `yanlis` (yanlışta "Burası değil."den sonraki söz; karışan yerde nedenini söyle). `uret.py` denetler ve iki parçanın tahmini süresini yazar.
- **Yazım:** az önce anlatılanı sorar, bilmediğini değil; en çok 9 kelime; bölüm sorusunu, kavram / Test ve film sorularını tekrarlamaz; soru gelince `e-` / `l-` yazıları kendiliğinden gizlenir (`t-` başlıkları kalır: cevabı söylemesin). Yeri bölümden bölüme değişsin, mümkünse bölümün ortasında. Bölüm başına en çok bir tane; filmde zaten durak var, eklenmez.
- **Yayarken öğrenilenler (Fen u3k1–u3k10):** önce taslağı yaz, sonra her durağın **ekran görüntüsüne bak** (`test_ara.py --resim`), soruyu ondan sonra kesinleştir. Elenenler: cevabı kartta / yanında yazan soru; `iz-kotu` / `iz-iyi` parıltısı doğru ögede kalan soru (başka ögeyi sor); o anda ekran kenarına kaymış ya da üstü örtülü öge (`gizle` ya da başka hedef); dokunulmayan ama savunulabilir figür (ör. "yavaş dolaşan çocuk"ta ayakta duran çocuk → damarı sor). `e-` ile başlayan her öge soru anında gizlenir (öge adını başka harfle başlat). Kısa bölüme (≈25 sn altı ya da 5 adımdan az) ara soru konmaz.
- **Sosyal'de öğrenilenler (u3k1–u3k12, 25 Aralık 2026):** kartlarda ve binalarda yazı çok; soru yazıyı tekrar etmez, **anlamını** sorar ("memur yetiştirdi" yazan kart → "Devlet dairesinde çalışacaklar hangi okulda yetişti?"). Yalnız çerçeve olan öge (`fill='none'`) ortasından dokunulamaz → `fill='#fff' fill-opacity='0'`; ince çizgi / küçük daire hedefe aynı grupta görünmez geniş şekil eklenir. Tam ekran örtü (`gece`, `mehter`, `esasi`) altındaki öge hedef olamaz: örtü açılmadan önceki adımda dur. Kimliksiz figürler (halk) hedef olacaksa `<g id=…>` ile sarılır. `e-yol` gibi `e-` gruplu izler soru anında gizlenir (u3k5 2. bölümde bu yüzden ara soru yok; bölüm sorusu o izin gizli kalmasına dayanıyor). Aynı toprağın iki konuda aynı döneme boyandığına bak (Mora / Yunanistan: Fatih).
- **Matematik'te öğrenilenler (u1k6, u2k1, u2k2, u2k4–u2k7, 25 Aralık 2026):** sonucu yazan eşitlik ekranda dururken "kaç eder?" sorulmaz; işlemin **anlamı** sorulur ("Sonucun işaretini hangi sayı belirledi?", "Birimi hiç değişmeyen ayrıt hangisi?"). Son adımda vurgulanan öge parlak kalır (kapsül, sarı kutu) → hedef o olmasın. Açınımda renk eş yüzü ele verir (u2k2'nin 2.–4. bölümünde soru yok). Etiket hedefin kendi grubundaysa gizlenemez → yazıyı değil anlatılan özelliği sor. Yalnız yazıdan oluşan öge (sayı, eşitlik) hedef olabilir. Boşluklu hapta ölçü birimlerinin bölünmez boşluğu (`\u00a0`) korunur.
- **Animasyonsuz konu: kartta "cümlede göster" (25 Aralık 2026, ilk Türkçe 3. tema u3k1–u3k8):** robot kartı okurken durur ("a": açıklamadan sonra, "e": kart bitince), Ela az önce anlatılanı bizim yazdığımız kısa bir cümlede dokunarak gösterir; sonra kart kaldığı yerden sürer, kavram sorusu gelir. Konu başına 3 (her kartta değil: kartın arkasında zaten kavram sorusu var) + 2 boşluklu hap. Ses kapalıysa cümle Devam'a basınca gelir. Motor `kartAra` (`renderHizliKonu`), konu dosyasında `hizli: {kart: {<kavram>: {ek?, ara?: {yer, soru, cumle: "… {+doğru} … {öbür} …", yanlis?}}}, hap: [{i, c}]}`.
  - **Kısaltılmış kart:** `hizli.kart[..].ek` varsa Hızlı'da `ek` yerine o okunur: kaynak notları ("Kitap … sorar (s. N)", "Tanım kitap dışıdır") Ela'ya okunmaz, Detaylı'da durur.
  - **Yazım:** veri `araclar/hizli/<kod>.py`, yaz `python3 -I araclar/hizli/uret.py <kod>` (doğrular; `hizli` alanını elle düzenleme), test `python3 araclar/hizli/test_kart_ara.py <kod> <konu> --resim /tmp/ka`. Soru cevabın kelimesini içermez; cümle kitaptan ya da konunun Test sorularından alınmaz; konu dosyasının `ek` ya da `akildaKalsin` metni değişirse üreticiyi yeniden çalıştır.
  - **İngilizce (ing1 u3k1–u5k2 ve own1 u3k1–u4k6, 25 Aralık 2026; `araclar/hizli/ing1.py`, `own1.py`):** soru Türkçe, göster cümlesi İngilizce (`{{ }}` olmadan); geri bildirimden sonra cümle İngilizce sesle okunur (`·` ile ayrılmış parçalar okunmaz). Hap boşluğu `{{…}}` içinde olabilir: `{{study}} → {{{studied|studyed}}} okudu`, `{{We {shouldn't|should} destroy …}}`. "(s. N)" notlarını üretici `aciklama`, `ek` ve `ornekTr`'den siler; "Kitaptaki tanım:" → "Tanımı:" gibi kısaltmalar `kisa: {kavram: [(alan, eski, yeni)]}` ile yazılır. Üretici kartta "Kitapta…" kalırsa ve cümle konuda ya da kitapta geçiyorsa hata verir.
  - **İngilizce'de öğrenilenler:** kart soluk da olsa okunuyor → kelimeyi eşleştirmek yerine **anlamı** soran cümle daha iyi ("Şehrinden ayrılmayan kim?"); hemen ardından gelen kavram sorusuyla aynı şıklar kullanılmaz; Kısa Cevap'ın örnek cevabına benzeyen cümle yazılmaz; adlarda "Can" yok (İngilizce *can* ile karışır); haptaki boşluk, maddenin kuralı zaten söylediği yere konmaz ("-ing alanlar: How about {going|go}" değil, "{How about|Why don't you} going …"); soru işaretli tek parça doğru cevap olmasın (okumadan bulunur); not silinince bağlamı kalmayan kişi ve olaylar da kısaltılır (Robby, "Liste …").
  - **Din Kültürü (din1 u3k1–u3k6, 25 Aralık 2026; `araclar/hizli/din1.py`):** cümleler dinî bilgi değil gündelik örnek; kavramı küçülten benzetme, "doğru / yanlış yorum" yargısı ve kişisel inanç / ibadet sorusu yok; örnekteki çocuklara konudaki büyüklerin adı (Ali, Veli…) verilmez; soru kökü hemen ardından gelen kavram sorusunun cevabını söylemez; haptaki çeldirici o kişiyle gerçekten ilgili bir yer ya da ad olmasın (Mevlana – Bağdat).
  - **"Hz." okunuşu:** cümle artık "Hz."dan sonra bölünmez (`sesCumleler` ve iki `uret.py`); tarayıcı sesine "Hazreti" gider (`mathSay`).
  - **Teknoloji ve Tasarım (bil1 u2k1–u5k6, 25 Aralık 2026; `araclar/hizli/bil1.py`):** kaynak notu çok olan ders: veri dosyasının başında `NOT_SIL` (silinecek not kalıpları) ve `NOT_YASAK` (kalırsa hata), konu içinde `"yeni": {kavram: ek}` (not metinle iç içeyse Hızlı'daki ek baştan yazılır; `""` = ek yok). Not silerken Test'in dayandığı bilgi düşmesin. Göster cümlesinde kartın kendi örneği ve tanımının kelimeleri kullanılmaz, yeni bir durum yazılır.
  - **"·" okunuşu:** robot "·" işaretini yalnız Matematik'te "çarpı" diye okur, öteki derslerde kısa duraktır (`noktaSay`, 25 Aralık 2026; önceden her derste "çarpı" diyordu).
- **10 sn dokunmazsa** (hap boşluğunda da) robot bir kez "Seni bekliyorum. …" der. Yanlışta doğrusunu gösterip devam eder.
- **Boşluklu hap:** izle verisinin en üstünde `"hap": [{"i": 2, "c": "… {doğru|çeldirici} …"}]` (konu başına 2); açılmış hâli `akildaKalsin[i]` ile birebir. Robot boşluğa kadar okur, Ela kelimeyi seçer, sonra cümle baştan okunur. Çeldiriciler çoğu konuda `tekrar` verisinden alınabilir.
- **Ses:** önce tarayıcı sesi; Kemal onaylayınca konu dosyasına `"araSes": true` → Action eksik cümleleri üretir (yalnız `bot.ses` olan ders).
- **Kayıt:** `ara-soru` (sonuc, sureSn, cagri), `hap-bosluk`, `hap-atla`. Bakılacak: `sureSn` hangi bölümde uzuyor, `cagri` oranı (dalma işareti), ara soru gelince bölüm sorusunun ilk deneme doğruluğu.
- **Test:** `python3 araclar/izle/test_ara.py <kod> <konu> --resim /tmp/ara`.
- Test: `python3 araclar/izle/test_hizli_konu.py <kod> <konu> [--resim /tmp/hk]`.
- **Film:** konuda `film: {yerine: [...]}` varsa o İzle bölümlerinin yerine sitede çizilen film gelir (ilk örnek fen1 u3k3); ayrıntı `docs/film.md`.
