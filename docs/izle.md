# İzle — anlatımlı animasyon (pilot: Fen u3k1, u3k2; 3 Aralık 2026)

Kemal'in isteği: Ela bilgi kısımlarını okumadan hızla geçiyor. Konunun temeli, ders robotunun sesli anlatımı ve SVG
animasyonla verilsin; ardından Öğren eskisi gibi kavram kartlarıyla devam etsin.

## Ela'nın gördüğü
- Öğren'in ilk adımı **İzle** (eski "Bu konuda neler var?" giriş adımının yerine; konu `izle: true` ise).
- 4–5 kısa bölüm (her biri ≈20–40 sn). Robot (Kuark) her cümleyi okur; sahnede organ/ikonlar belirir, parlar, hareket eder.
- Her bölüm sonunda tek soru: resimde dokunma (`hedef`) ya da iki seçenek. 2 hak; ilk yanlışta ipucu, ikincide doğrusu gösterilir.
  Soru gelince bütün parıltılar söner (cevabı ele vermesin).
- İlk izleyişte bölümler sırayla, atlanmadan; "Kavram kartlarına geç" sonda açılır. İzledikten sonra bölümler serbest (noktalar), Devam hemen açık.
- Duraklat / Bölümü baştan / Yazıyla izle (ses kapalı, alt yazı). Ses hiç başlamazsa 2,5 sn sonra kendiliğinden alt yazıya geçer.
- Konuya ilk kez başlarken "▶ İzlemeye başla" düğmesi (tarayıcılar sesi ancak dokunuştan sonra açar).

## Veri
`araclar/izle/<kod>/<konu>.py` → `IZLE = {baslik, bolumler:[…]}`; `python3 -I araclar/izle/uret.py <kod> <konu…>` doğrular,
`public/<kod>/izle/<konu>.json` yazar ve konu dosyasına `"izle": true` ekler (hata varsa yazmaz).
- Bölüm: `baslik`, `sahne` (SVG, `viewBox='0 0 400 300'`, tek tırnak), isteğe bağlı `bas` (bölüm açılırken anında uygulanan eylemler:
  önceki bölümün etiketleri, nesnenin yeri), `adimlar`, `sor`.
- Adım: `s` (anlatım, ≤32 kelime) + eylemler: `ac`/`kapa` [id], `vurgu` [id] (şekil parlar, yazı sarı olur), `sinif` {id: "+a -b"},
  `yol` {n: nesne id, p: [yol id | {p, a, b}]} (nesne yol(lar) boyunca anlatım süresince hareket eder), `sure` (ms, isteğe bağlı).
- Sahne sınıfları: `iz-gizli` (başta görünmez), `iz-sik` (kasılıp gevşeme), `iz-kipir` / `iz-yavas` (hızlı/yavaş kıpırdama),
  `iz-iyi` / `iz-kotu` (yeşil/kırmızı parıltı), lokmada `kucuk`, `bulamac`. Hareket eden nesne `<g id='…' transform='translate(x y)'>`
  içinde, kendi merkezi 0,0'da çizilir; yol `<path>`'leri dönüşümsüz (mutlak koordinat).
- Dokunulabilir ögeler `data-tik='1'`; `sor.hedef` bunlardan biri, `sor.ad` görünen adı.
- Anlatım kitaptan (sayfa kuralı: `[s. N]` sayfanın sonu); kitap dışı basitleştirme varsa veri dosyasında yorumla belirt.
- İpucu cevabı söylemez (renk, "…dan sonraki durak", organın tanımı gibi ele veren ifadeler yok).

## Kontrol
- `python3 araclar/izle/test_izle.py <kod> <konu> [--resim /tmp/iz] [--yazi]` (Playwright; sahte ses ve saat): her bölüm, yanlış→ipucu,
  doğru, Devam kilidi, kayıt, yeniden açılış. `--resim` ile her bölüm sonunun ekran görüntüsüne bak (yazı çakışması, taşma).
  Sahte saatte CSS geçişleri ilerlemez: görüntüde yeni açılan yazı soluk görünebilir, hata değildir.
- Anlatımın kitapla uyumunu, cevapları ve ipuçlarını **ayrı bir alt ajan** kontrol eder.
- `araclar/dikkat/test_dikkat.py` İzle adımını izlendi sayıp geçer.

## Kayıt
`izle` (izBolum, toplam, sonuc 1/2/0, sureSn, sesli) ve `izle-bitti`. Kemal'le bakılacak: animasyonlu konularda Öğren kavram sorularının
ve Test'in ilk deneme doğruluğu, `hizli-gecis` oranı (animasyonsuz komşu konularla; kontrol grubu yok, eğilim olarak).
