# Sitede çizilen film (25 Aralık 2026; ilk film Fen u3k3 "Kuark'ın Kan Yolculuğu")
MP4 değildir: her kare tarayıcıda canvas'a çizilir (≈ 60 KB kod; Netlify kredisi harcamaz), dersin robotunun sesiyle ilerler, duraklarda soru sorar.
- **Ne zaman film:** hikâyesi ya da yolculuğu olan, gözle görülmeyen olay. Basamaklı konu İzle animasyonu, gerisi sesli kart. Film Hızlı akışı uzatmaz: konudaki bir ya da birkaç İzle bölümünün **yerine** geçer (Detaylı'da bölümler kalır).
- **Dosyalar:** `public/ortak/film.js` (oynatıcı + ortak çizimler), `public/<kod>/film/<konu>.json` (`baslik`, `kaynak`, `adimlar`: `{id, en, s}` cümle ya da `{id, sor}` durak), `public/<kod>/film/<konu>.js` (`ELA_FILM.kaydet("<kod>/<konu>", A => ({ciz(c, f), kalpSesi, basla}))`), konu dosyasında `"film": {"yerine": [3, 4]}` (İzle bölümleri, 0'dan).
- **Zaman:** her cümle bir sahne parçasıdır; `f.p` (0–1) sesin süresine göre ilerler, `en` en az süre (sn), `f.T` hiç durmaz. Tuval 1600×900.
- **Durak:** `sor` = İzle bölüm sorusu gibi (`soru`, `secenekler`, `dogru`, `ipucu`); resimde dokunma için `dokun: [{ad, x, y, w, h}]` (yüzde). Bilgi önce gösterilir, sonra sorulur; tahmin sorusu "Sence …" diye başlar. Soru gelince etiket, gösterge ve küçük harita gizlenir (`f.soru`).
- **Ortak çizimler (`A`):** `kuark`, `alyuvar`, `tunel` + `tunelHucre` (damar içi), `yazi`, `rozet`, `yol` (Bezier üstünde yürüme), `tane`/`hucre`/`boruCiz`/`harita` (u3k3.js içinde; ikinci filmde gerekirse ortağa taşınır), `EF` (kalp atışı, geçiş, damla sesleri; dosya yok).
- **Ses:** onaydan önce tarayıcı sesi. Kemal onaylayınca konu dosyasına `"filmSes": true` → Action eksik cümleleri üretir (yalnız `bot.ses` olan ders: Fen).
- **Kayıt:** `film-soru`, `film-bitti`.
- **Kare görmek:** boş sayfada `ELA_FILM.kare(canvas, "<kod>/<konu>", {id, p, tl, T, soru})`. **Test:** `python3 araclar/film/test_film.py <kod> <konu> --resim /tmp/fl` (gerçek süre).
- **Yazım kuralı (içerik kontrolünden):** kan mavi olmaz, "mavi **gösteriyoruz**" denir; dolaşım anlatılırken kalp atlanmaz; sahne etiketi nereden nereye olduğunu söyler.
