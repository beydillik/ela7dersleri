# Beceri Atölyesi — Matematik Faz 1 (6 Aralık 2026)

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
