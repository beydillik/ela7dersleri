# Türkçe 2. dönem u5k5 — Kitap ile E-Kitap: Anlatıcı ve Bakış Açısı · İzle verisi (kitap s. 79–85, 88)
# Kaynak: s. 79–81 (John Agard, "Kitap"), s. 83 (birinci kişi ağzı, nesnel dil), s. 85 (üç bakış açısı; tarafsız masa lambası kitabın önerisi). Metinden yalnız kısa parçalar alıntılanır.
# "Kitap eskiden rulo hâlindeydi" cümlesi ile kitabın ve lambanın sözleri bizim sadeleştirmemizdir; tartışmanın konusunu kitap öğrenciye bırakır.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_okuma.py")).items() if not k.startswith("__")})
RAF = "<rect width='400' height='300' fill='#5b4a78'/><rect y='256' width='400' height='44' fill='#8a6a4a'/>"
MASA = "<rect width='400' height='300' fill='#4a5f8f'/><rect y='232' width='400' height='16' fill='#c98f4a' stroke='#1b2340'/><rect y='248' width='400' height='52' fill='#8a5a2e'/>"

ANL = sahne("Konuşan kitap", RAF + g("kitap", koy(kitapkisi(), 200, 250, 1.6), gizli=False, tik=True) + g("kurt", koy(cocuk("#4f7cff"), 68, 262, 1.7), gizli=False, tik=True) + g("kuyazar", koy(kisi(0, 0, "#5c8a5a", 1.9), 326, 244), gizli=False, tik=True)
    + serit("s-ben", 58, "“Benim Adım Kitap…”") + satir(104, ("w-ben", "ben", 66, TURUNCU), ("w-beni", "beni", 70, TURUNCU), ("w-hik", "hikâyem", 100, TURUNCU)) + serit("s-o", 58, "Kitap eskiden rulo hâlindeydi.") + bant("ANLATAN KİM?"))

OKU = sahne("Üç okuma aracı", RAF + g("rulo", koy(rulo(), 76, 236, 1.35), tik=True) + g("sayfali", koy(acikkitap(), 206, 244, 1.2), tik=True) + g("ekran", koy(ekitap(False), 326, 226, 1.25), tik=True)
    + g("el", ok(28, 150, 124, 150, "#ffd166", 6)) + g("kay", ok(376, 210, 376, 150, "#ffd166", 5) + ok(276, 150, 276, 210, "#ffd166", 5)) + lbl("l-rulo", 76, 254, ["rulo"], 16) + lbl("l-say", 206, 254, ["sayfalı kitap"], 16) + lbl("l-ek", 318, 254, ["ekran"], 16)
    + g("benzer", "<path d='M76,112 Q200,30 326,112' stroke='#8ff0c0' stroke-width='5' fill='none' stroke-dasharray='10 7'/>" + T(200, 60, "benziyor", 17, "#8ff0c0")) + bant("ÜÇ OKUMA ARACI"))

knt = lambda id_, x, ic, s, renk: g(id_, f"<rect x='{x - 58}' y='46' width='116' height='86' rx='12' fill='{renk}' stroke='#fff' stroke-width='2'/>" + ic + T(x, 122, s, 14))
TAR = sahne("Masadaki tartışma", MASA + g("basili", koy(kitapkisi(), 122, 224, 1.15), gizli=False, tik=True) + g("ekitap", koy(ekitap(), 282, 232, 1.15), gizli=False, tik=True) + g("lamba", koy(lamba(), 204, 232, 1), gizli=False, tik=True)
    + knt("n-orman", 250, koy(agac(), 234, 104, .8) + koy(agac(), 268, 104, .8), "ağaçları korur", YESIL) + g("n-kolay", "<rect x='314' y='46' width='80' height='86' rx='12' fill='#2f7a5a' stroke='#fff' stroke-width='2'/>" + ok(354, 100, 354, 58, "#ffd166", 5) + T(354, 122, "kolay", 14))
    + knt("n-pil", 66, koy(pil(), 66, 82, 1.4), "pilin biter", KIRMIZI) + g("n-koku", "<rect x='130' y='46' width='56' height='86' rx='12' fill='#b8661a' stroke='#fff' stroke-width='2'/>" + koy(koku(), 154, 102) + T(158, 122, "koku", 14)) + bant("MASADAKİ TARTIŞMA"))

GOZ = sahne("Üç bakış", MASA + g("basili", koy(kitapkisi(), 74, 224, 1.2), gizli=False, tik=True) + g("isik", koy("<path d='M-12,-46 L-52,0 H34 L10,-42 Z' fill='#ffe58a' fill-opacity='.45'/>", 204, 232, 1.2)) + g("lamba", koy(lamba(), 204, 232, 1.2), gizli=False, tik=True) + g("ekitap", koy(ekitap(), 330, 232, 1.2), gizli=False, tik=True)
    + serit("s-e", 70, "“Değişim kaçınılmaz. Sıra bende.”") + serit("s-b", 70, "“Soyum tükenmeyecek.”") + serit("s-l", 70, "“İkinizi de dinliyorum.”") + bant("AYNI KONU, ÜÇ GÖZ"))

IZLE = {
    "baslik": "Kitabın gözünden",
    "hap": [{"i": 0, "c": "Kitap, hikâyesini {birinci|üçüncü} kişi ağzından anlatır."}, {"i": 5, "c": "Bakış açısı değişince varılan {sonuç|konu} da değişebilir."}],
    "bolumler": [
        {"baslik": "Anlatan kim?", "sahne": ANL, "adimlar": [
            {"s": "Metin şöyle başlıyor: Benim Adım Kitap ve size hayatımın hikâyesini anlatacağım.", "ac": ["s-ben"], "vurgu": ["s-ben"], "isaret": "s-ben"},
            {"s": "Demek ki konuşan bir insan değil. Yazar, kitabı bir karaktere dönüştürmüş.", "vurgu": ["kitap"], "isaret": "kitap"},
            {"s": "Ben, beni, hikâyem. Bu sözler anlatanın kendisini gösterir.", "ac": ["w-ben", "w-beni", "w-hik"], "vurgu": ["w-ben", "w-beni", "w-hik"], "isaret": "w-beni"},
            {"s": "Buna birinci kişi ağzından anlatım denir.", "isaret": "w-beni"},
            {"s": "Dışarıdan biri anlatsaydı şöyle derdi: Kitap eskiden rulo hâlindeydi.", "kapa": ["s-ben", "w-ben", "w-beni", "w-hik"], "ac": ["s-o"], "vurgu": ["s-o"], "isaret": "s-o"},
            {"s": "Akılda kalsın: Metni okurken kim konuşuyor diye sor.", "kapa": ["s-o"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 1, "soru": "Hikâyeyi kim anlatıyor? Dokun.", "hedef": "kitap", "dokun": ["kurt", "kitap", "kuyazar"], "gizle": ["s-ben"]},
         "sor": {"soru": "Hangi cümle birinci kişi ağzından anlatılmıştır?", "secenekler": ["Kitabı yere sererlerdi.", "Beni yere sererlerdi."], "dogru": 1, "ipucu": "Anlatanın kendisini gösteren sözü ara."}},
        {"baslik": "Okumanın yolculuğu", "sahne": OKU, "adimlar": [
            {"s": "Kitap eskiden bir ruloydu. Papirüs, perde gibi sarılırdı.", "ac": ["rulo", "l-rulo"], "vurgu": ["rulo"], "isaret": "rulo"},
            {"s": "Bir elinle tutar, öbür elinle açardın. Tek bir sayfa vardı.", "ac": ["el"], "isaret": "rulo"},
            {"s": "Sonra sayfalı kitaplar geldi. Artık yaprakları çeviriyoruz.", "kapa": ["el"], "ac": ["sayfali", "l-say"], "vurgu": ["sayfali"], "isaret": "sayfali"},
            {"s": "Bugün ekrandan da okuyoruz. Yazıyı aşağı yukarı kaydırıyoruz.", "ac": ["ekran", "l-ek", "kay"], "vurgu": ["ekran"], "isaret": "ekran"},
            {"s": "Kitap burada bir benzerlik kuruyor: Ruloyu açmak gibi, ekranda da yazıyı kaydırarak ilerleriz.", "ac": ["benzer"], "vurgu": ["rulo", "ekran"], "isaret": "rulo"},
            {"s": "Akılda kalsın: Araç değişir, okuma sürer.", "kapa": ["benzer", "kay"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Hangisinin yaprakları çevrilir? Dokun.", "hedef": "sayfali", "dokun": ["rulo", "sayfali", "ekran"], "gizle": ["kay", "l-say", "l-rulo", "l-ek"]},
         "sor": {"soru": "Kitaba göre ekrandan okumak hangisine benziyor?", "secenekler": ["Rulo açarak okumaya", "Kitabın sayfasını çevirmeye"], "dogru": 0, "ipucu": "Kitabın benzerlik kurduğu cümleyi hatırla."}},
        {"baslik": "Masadaki tartışma", "sahne": TAR, "adimlar": [
            {"s": "Basılı kitap ile genç bir e-kitap masada karşılaştı. İkisi de kendini savunuyor.", "vurgu": ["basili", "ekitap"], "isaret": "basili"},
            {"s": "E-kitaplar şöyle diyor: Kâğıt harcamıyoruz, ormanları koruyoruz.", "ac": ["n-orman"], "vurgu": ["ekitap"], "isaret": "ekitap"},
            {"s": "Bir kanıtları daha var. Bazı engelli okurlar için ekranı kaydırmak daha kolay.", "ac": ["n-kolay"], "vurgu": ["n-kolay"], "isaret": "ekitap"},
            {"s": "Basılı kitap da boş durmuyor: Pilin bitince kararıp gideceksin, diyor.", "ac": ["n-pil"], "vurgu": ["n-pil"], "isaret": "basili"},
            {"s": "Sonra ekliyor: Hem senden daha güzel kokuyorum!", "ac": ["n-koku"], "vurgu": ["n-koku"], "isaret": "basili"},
            {"s": "Akılda kalsın: Tartışan, görüşünü kanıtla savunur.", "kapa": ["n-orman", "n-kolay", "n-pil", "n-koku"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "ara": {"sonra": 3, "soru": "Pili bitince okunamayan hangisi? Dokun.", "hedef": "ekitap", "dokun": ["basili", "lamba", "ekitap"], "gizle": ["n-pil", "n-orman", "n-kolay"]},
         "sor": {"soru": "Ormanları koruma kanıtı kime ait?", "secenekler": ["Basılı kitaba", "E-kitaplara"], "dogru": 1, "ipucu": "Kâğıt harcamaktan söz eden cümleyi hatırla."}},
        {"baslik": "Aynı konu, üç göz", "sahne": GOZ, "adimlar": [
            {"s": "Konumuz, basılı kitapların geleceği. Aynı konuya üç ayrı gözle bakalım.", "isaret": "t-bas"},
            {"s": "E-kitap şöyle düşünüyor: Değişim kaçınılmaz. Basılı kitabın yerini ben alacağım.", "ac": ["s-e"], "vurgu": ["ekitap"], "isaret": "ekitap"},
            {"s": "Basılı kitap aynı fikirde değil: Soyumun tükenmesine izin vermem!", "kapa": ["s-e"], "ac": ["s-b"], "vurgu": ["basili"], "isaret": "basili"},
            {"s": "Masa lambası ise iki tarafın kanıtlarını da dinliyor. Kimseyi tutmuyor.", "kapa": ["s-b"], "ac": ["s-l", "isik"], "vurgu": ["lamba"], "isaret": "lamba"},
            {"s": "Lambanın bakışına tarafsız bakış açısı denir.", "vurgu": ["lamba"], "isaret": "lamba"},
            {"s": "Akılda kalsın: Sonucu okurken kimin gözünden söylendiğini bul.", "kapa": ["s-l", "isik"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "“Yerini ben alacağım.” Bunu kim düşünüyor? Dokun.", "hedef": "ekitap", "dokun": ["basili", "lamba", "ekitap"], "gizle": ["s-b"]},
         "sor": {"soru": "Hangi söz tarafsızdır?", "secenekler": ["İkisinin de iyi yanları var.", "Basılı kitaptan iyisi yoktur."], "dogru": 0, "ipucu": "Masa lambasının nasıl davrandığını hatırla."}},
    ],
    "kartlar": {
        "Konuşan Kitap": {"bolum": 0, "kadar": 1, "vurgu": ["kitap"], "klip": [0, 1]},
        "Birinci Kişi Ağzı": {"bolum": 0, "kadar": 3, "vurgu": ["w-ben", "w-beni", "w-hik"], "klip": [2, 4]},
        "Rulodan Ekrana": {"bolum": 1, "kadar": 4, "vurgu": ["rulo", "ekran"], "klip": [0, 4]},
        "E-Kitabın Kanıtları": {"bolum": 2, "kadar": 2, "vurgu": ["n-orman", "n-kolay"], "klip": [1, 2]},
        "Basılı Kitabın Kanıtları": {"bolum": 2, "kadar": 4, "vurgu": ["n-pil", "n-koku"], "klip": [3, 4]},
        "Tarafsız Bakış": {"bolum": 3, "kadar": 4, "vurgu": ["lamba"], "klip": [3, 4]},
        "Göz Değişince": {"bolum": 3, "kadar": 2, "vurgu": ["basili"], "klip": [0, 3]},
    },
}
