# Türkçe 2. dönem u6k4 — Siyah İnci: Hikâye Unsurları ve Niyet · İzle verisi (kitap s. 130–134, 144)
# Kaynak: s. 130–131 (Anna Sewell, "Siyah İnci"), s. 133 (anlatıcı, unsurlar), s. 134 (niyet). Kısa parçalar alıntıdır. Unsurların yerleştirilmesi ve Sawyer'ın niyeti bizim çıkarımımız (kitap cevabı vermez).
# Midillinin acısı gösterilmez; yalnız başının çevrildiği yön okla anlatılır.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hak.py")).items() if not k.startswith("__")})
KIR = "<rect width='400' height='300' fill='#6fa3d0'/><path d='M0,206 Q110,176 220,200 T400,190 V300 H0 Z' fill='#5a9a5e'/>"
john = lambda k=1.75: kisi(0, 0, "#c0563a", k, sapka="kep")
gordon = lambda k=1.75: kisi(0, 0, "#2f7a5a", k, sapka="sapka")
sawyer = lambda k=1.75: kisi(0, 0, "#8a6bb8", k, sapka="sapka")

ATG = sahne("Yeni evde bir sabah", KIR + koy(ahir(), 76, 226, 1.15) + g("at", koy(at(), 208, 272, 1.45), gizli=False, tik=True) + g("john", koy(john(), 112, 280), gizli=False, tik=True) + g("gordon", koy(gordon(), 344, 280), gizli=False, tik=True)
    + serit("s-ben", 58, "“… beni avluya götürüp güzelce tımarladı.”") + serit("s-cey", 58, "“bir ceylan kadar hızlı”") + serit("s-mut", 58, "“gururlu ve mutlu”") + bant("YENİ EVDE BİR SABAH"))

kt = lambda id_, x, y, soru, renk: g(id_, f"<rect x='{x - 84}' y='{y}' width='168' height='104' rx='14' fill='{renk}' stroke='#fff' stroke-width='2.5'/>" + T(x, y + 24, soru, 18), gizli=False, tik=True)
DORT = sahne("Dört soru", "<rect width='400' height='300' fill='#2d3a66'/>" + kt("k-zaman", 100, 42, "Ne zaman?", MAVI) + kt("k-yer", 300, 42, "Nerede?", YESIL) + kt("k-kim", 100, 166, "Kimler?", MOR) + kt("k-olay", 300, 166, "Ne oldu?", TURUNCU)
    + g("n-zaman", koy(saat(8, 0), 58, 110, .85) + T(132, 118, "bir sabah", 17)) + g("n-yer", koy(korukapi(), 262, 134, .56) + T(342, 118, "yol, koru", 16)) + g("n-kim", koy(at(), 52, 262, .55) + koy(gordon(1), 98, 262) + koy(sawyer(1), 126, 262) + koy(midilli(), 158, 262, .5))
    + g("n-olay", "".join(f"<circle cx='{x}' cy='232' r='15' fill='#ffd166' stroke='#fff' stroke-width='2'/>" + T(x, 238, n, 16, KOYU) for x, n in ((246, "1"), (300, "2"), (354, "3"))) + ok(263, 232, 284, 232, "#fff", 4) + ok(317, 232, 338, 232, "#fff", 4))
    + g("orta", "<circle cx='200' cy='156' r='27' fill='#1b2340' stroke='#ffd166' stroke-width='3'/>" + koy(kitap("#e0565b"), 200, 166, 1), gizli=False) + bant("DÖRT SORU"))

OLY = sahne("Yolda karşılaşma", KIR + "<path d='M0,238 H400 V276 H0 Z' fill='#d8c08a'/><path d='M214,238 L286,170 H330 L272,238 Z' fill='#d8c08a'/>" + g("kapi", koy(korukapi(), 308, 178, 1.05), gizli=False, tik=True) + g("araba", koy(arabaci(), 74, 270, 1.1), gizli=False)
    + g("duz", "<rect x='330' y='222' width='60' height='28' rx='6' fill='#a9743f' stroke='#1b2340' stroke-width='1.5'/><path d='M360,250 V282' stroke='#6b4a2b' stroke-width='7'/>" + ok(338, 236, 382, 236, "#fff", 5), gizli=False, tik=True) + g("o-kapi", ok(206, 232, 262, 184, "#ffd166", 6)) + g("o-duz", ok(212, 258, 312, 258, "#e0565b", 6))
    + g("gordon", koy(binici(), 128, 206, .82), tik=True) + serit("s-1", 50, "1. Midilli kapıya yöneldi.", w=250) + serit("s-2", 50, "2. Sawyer midilliyi sertçe çevirdi.", w=320) + serit("s-3", 50, "3. Bay Gordon onu uyardı.", w=250) + bant("YOLDA KARŞILAŞMA"))

SOZ = sahne("Sözlerin arkası", KIR + g("sawyer", koy(sawyer(2), 84, 276), gizli=False, tik=True) + g("midilli", koy(midilli(), 200, 276, 1.4), gizli=False, tik=True) + g("gordon", koy(gordon(2), 330, 276), gizli=False, tik=True)
    + serit("s-duz", 58, "“… dümdüz yola devam etmeliydi!”") + g("n-uc", "".join(f"<rect x='{x - 52}' y='92' width='104' height='34' rx='10' fill='{c}' stroke='#fff' stroke-width='2'/>" + T(x, 115, s, 17) for x, s, c in ((82, "söz", MAVI), (200, "ses tonu", MOR), (318, "davranış", TURUNCU))))
    + serit("s-akil", 58, "Midilli yolu hatırladı, akıllı!") + serit("s-mesaj", 58, "“… herkes davranışlarıyla yargılanır.”") + bant("SÖZLERİN ARKASI"))

IZLE = {
    "baslik": "Siyah İnci anlatıyor",
    "hap": [{"i": 2, "c": "Hayvanlar da şahıs ve varlık {kadrosuna|zamanına} girer."}, {"i": 5, "c": "Herkes {davranışlarıyla|kıyafetleriyle} yargılanır."}],
    "bolumler": [
        {"baslik": "Yeni evde bir sabah", "sahne": ATG, "adimlar": [
            {"s": "Siyah İnci yeni evine geldi. Seyis John onu sabah güzelce tımarladı.", "vurgu": ["at", "john"], "isaret": "john"},
            {"s": "Bu hikâyeyi bize atın kendisi anlatıyor. Bak, beni avluya götürdü, diyor.", "ac": ["s-ben"], "vurgu": ["at"], "isaret": "at"},
            {"s": "John atı denedi, çok beğendi. Bir ceylan kadar hızlı, dedi. İyi huylu olduğunu da söyledi.", "kapa": ["s-ben"], "ac": ["s-cey"], "vurgu": ["john"], "isaret": "john"},
            {"s": "Olayları atın gözünden görünce onun duygularını da öğreniriz. Siyah İnci bu evde gururlu ve mutlu.", "kapa": ["s-cey"], "ac": ["s-mut"], "vurgu": ["at"], "isaret": "at"},
            {"s": "Akılda kalsın: Anlatan değişirse öğrendiğimiz duygular da değişir.", "kapa": ["s-mut"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 1, "soru": "Bu hikâyeyi kim anlatıyor? Dokun.", "hedef": "at", "dokun": ["at", "john", "gordon"], "gizle": ["s-ben"]},
         "sor": {"soru": "Atı ceylana benzeten kim?", "secenekler": ["Seyis John", "Bay Gordon"], "dogru": 0, "ipucu": "Atı ilk deneyen kişiyi hatırla."}},
        {"baslik": "Dört soru", "sahne": DORT, "adimlar": [
            {"s": "Bir hikâyeyi dört soruyla çözeriz: Ne zaman, nerede, kimler, ne oldu?", "isaret": "orta"},
            {"s": "Ne zaman sorusu zamanı bulur. Midilli olayı bir sabah geçiyor.", "ac": ["n-zaman"], "vurgu": ["k-zaman"], "isaret": "n-zaman"},
            {"s": "Nerede sorusu mekânı bulur. Olay yolda, koru kapısının önünde geçiyor.", "ac": ["n-yer"], "vurgu": ["k-yer"], "isaret": "n-yer"},
            {"s": "Kimler sorusu şahıs ve varlık kadrosunu bulur. Siyah İnci ile midilli de bu kadrodadır.", "ac": ["n-kim"], "vurgu": ["k-kim"], "isaret": "n-kim"},
            {"s": "Ne oldu sorusu olay örgüsünü bulur. Olaylar birbirine bağlanarak ilerler.", "ac": ["n-olay"], "vurgu": ["k-olay"], "isaret": "n-olay"},
            {"s": "Akılda kalsın: Dört parça birbirini etkiler.", "kapa": ["n-zaman", "n-yer", "n-kim", "n-olay"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "“Su değirmeni” hangi soruya cevap verir? Dokun.", "hedef": "k-yer", "dokun": ["k-zaman", "k-yer", "k-kim", "k-olay"], "gizle": ["n-zaman", "n-yer"]},
         "sor": {"soru": "Midilli hangi hikâye unsurunun içindedir?", "secenekler": ["Mekânın", "Şahıs ve varlık kadrosunun"], "dogru": 1, "ipucu": "Kimler sorusunu anlatan cümleyi hatırla."}},
        {"baslik": "Yolda karşılaşma", "sahne": OLY, "adimlar": [
            {"s": "Bir sabah Sawyer adlı bir adam, arabasıyla yoldan geliyordu. Arabayı küçük bir midilli çekiyordu.", "vurgu": ["araba"], "isaret": "araba"},
            {"s": "Midilli koru kapısını görünce oraya yöneldi. Çünkü oradaki eve çok kez gelmişti, yolu hatırlıyordu.", "ac": ["o-kapi", "s-1"], "vurgu": ["kapi"], "isaret": "kapi"},
            {"s": "Sawyer düz gitmek istiyordu. Tek kelime etmeden midillinin başını sertçe çevirdi.", "kapa": ["o-kapi", "s-1"], "ac": ["o-duz", "s-2"], "vurgu": ["duz"], "isaret": "duz"},
            {"s": "Bay Gordon bunu gördü. Siyah İnci'yle hemen yanlarına gitti ve Sawyer'ı uyardı.", "kapa": ["o-duz", "s-2"], "ac": ["gordon", "s-3"], "vurgu": ["gordon"], "isaret": "gordon"},
            {"s": "Akılda kalsın: Bir olay öbürüne yol açar. Önce ne oldu, sonra ne oldu diye sor.", "kapa": ["s-3"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 1, "soru": "Midilli nereye dönmek istedi? Dokun.", "hedef": "kapi", "dokun": ["kapi", "duz"], "gizle": ["o-kapi", "s-1"]},
         "sor": {"soru": "Bay Gordon neden yanlarına gitti?", "secenekler": ["Midilliye sert davranıldığı için", "Sawyer yolu sorduğu için"], "dogru": 0, "ipucu": "Bay Gordon'ın gördüğü olayı hatırla."}},
        {"baslik": "Sözlerin arkası", "sahne": SOZ, "adimlar": [
            {"s": "Sawyer kaba bir tavırla şöyle dedi: Dümdüz yola devam etmeliydi!", "ac": ["s-duz"], "vurgu": ["sawyer"], "isaret": "sawyer"},
            {"s": "Bir insanın niyetini sözünden, ses tonundan ve davranışından anlarız.", "ac": ["n-uc"], "vurgu": ["n-uc"], "isaret": "n-uc"},
            {"s": "Sawyer'ın sözü öfkeli, davranışı sert. Demek ki niyeti, midilliye istediğini zorla yaptırmak.", "vurgu": ["sawyer"], "isaret": "sawyer"},
            {"s": "Bay Gordon karşı çıktı: Midilli yolu hatırladı. Bu, onun akıllı olduğunu gösterir.", "kapa": ["s-duz", "n-uc"], "ac": ["s-akil"], "vurgu": ["gordon"], "isaret": "gordon"},
            {"s": "Sonra mesajını verdi: Herkes davranışlarıyla yargılanır.", "kapa": ["s-akil"], "ac": ["s-mesaj"], "vurgu": ["gordon"], "isaret": "gordon"},
            {"s": "Akılda kalsın: Niyeti bulmak için kanıt topla.", "kapa": ["s-mesaj"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 4],
         "ara": {"sonra": 2, "soru": "İstediğini zorla yaptırmak isteyen kim? Dokun.", "hedef": "sawyer", "dokun": ["sawyer", "midilli", "gordon"], "gizle": ["s-duz"]},
         "sor": {"soru": "Bay Gordon, midillinin kapıya dönmesini nasıl açıklıyor?", "secenekler": ["Huysuz olmasıyla", "Yolu hatırlamasıyla"], "dogru": 1, "ipucu": "Bay Gordon'ın karşı çıktığı cümleyi hatırla."}},
    ],
    "kartlar": {
        "Anlatan At": {"bolum": 0, "kadar": 2, "vurgu": ["at"], "klip": [1, 3]},
        "John'un İzlenimi": {"bolum": 0, "kadar": 3, "vurgu": ["john"], "klip": [0, 2]},
        "Hikâyenin Zamanı ve Yeri": {"bolum": 1, "kadar": 3, "vurgu": ["n-zaman", "n-yer"], "klip": [0, 2]},
        "Şahıs ve Varlık Kadrosu": {"bolum": 1, "kadar": 4, "vurgu": ["n-kim"], "klip": [3, 4]},
        "Olayların Zinciri": {"bolum": 2, "kadar": 4, "vurgu": ["gordon"], "klip": [0, 3]},
        "Niyeti Gösteren Kanıtlar": {"bolum": 3, "kadar": 3, "vurgu": ["n-uc", "sawyer"], "klip": [0, 2]},
        "Bay Gordon'ın Mesajı": {"bolum": 3, "kadar": 5, "vurgu": ["gordon"], "klip": [3, 4]},
    },
}
