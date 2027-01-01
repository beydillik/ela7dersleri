# İngilizce MEB 2. dönem u7k2 — Geleceği tahmin etme (s. 121, 122, 125) · İzle verisi (1 Ocak 2027).
# Kitaptan: çöllerin yağmur ormanı olması ve kuraklık (s. 122), Maria ile annesi (s. 121), "Will you adopt a pet?" (s. 120), internet sorusu ve I hope so / I hope not (s. 125).
# Göstergedeki doluluk kelimelerin gücünü kabaca gösterir, ölçülmüş bir oran değildir. Kısa cevaplar (Yes, I will. / No, I won't.) kitap dışı.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sehir.py")).items() if not k.startswith("__")})
GRI, YS, TR, KR, MV, MO = "#5c6a8c", "#2f7a5a", "#b8661a", "#b8434e", "#3b6fc4", "#7a5ce0"
kaktus = lambda k=1: koy(f"<path d='M0,0 V-44 M0,-16 H-14 V-30 M0,-22 H14 V-36' stroke='#4f9a5c' stroke-width='9' stroke-linecap='round' stroke-linejoin='round' fill='none'/>", 0, 0, k)

COL = sahne("Çöl ve yağmur ormanı", "<rect width='400' height='300' fill='#4a7fb8'/>" + g("gunes", koy(gunes(18), 350, 130), gizli=False) + "<path d='M0,300 V234 Q100,206 200,232 T400,228 V300 Z' fill='#e3bd74'/>" + g("col", koy(kaktus(), 70, 262) + koy(kaktus(.8), 322, 266) + "<path d='M130,262 l16,-6 l10,10 M214,272 l18,-8 l12,8' stroke='#b98f4a' stroke-width='3' fill='none'/>", gizli=False)
    + g("orman", "<path d='M0,300 V234 Q100,206 200,232 T400,228 V300 Z' fill='#3f8a55'/>" + "".join(koy(yaprakli(k), x, y) for x, y, k in ((40, 262, 1.15), (98, 252, 1), (152, 270, 1.25), (214, 256, 1.05), (270, 272, 1.25), (326, 254, 1), (372, 270, 1.2)))) + g("yagmur", koy(yagmurbulut(1), 120, 156) + koy(yagmurbulut(1), 262, 152))
    + satir(62, ("a-col", "Deserts", 76, GRI), ("a-will", "will", 56, MV), ("a-bec", "become", 76, YS), ("a-orm", "rainforests.", 104, GRI), ara=14)
    + satir(62, ("b-the", "There", 60, GRI), ("b-won", "won't", 66, KR), ("b-be", "be", 42, YS), ("b-any", "any droughts.", 122, GRI), ara=14) + g("kis", kel("w1", 138, 104, "will not", 88, GRI, gizli=False) + ok(186, 104, 216, 104) + kel("w2", 262, 104, "won't", 74, KR, gizli=False)) + bant("GAZETEDEKİ TAHMİNLER"), yer=300)

def kartk(id_, x, ic, kel_, s, oran, renk): return g(id_, f"<rect x='{x}' y='112' width='122' height='156' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + ic + koy(gosterge(oran, renk), x + 61, 222, 1.15) + T(x + 61, 255, kel_, 18, SARI), tik=True)
EMIN = sahne("Ne kadar emin göstergeleri", "<rect width='400' height='300' fill='#34466f'/>" + g("anne", koy(kisi(0, 0, "#c86bd6", 2), 150, 280) + koy(kisi(0, 0, "#e0565b", 1.7), 250, 280))
    + kartk("k-def", 10, koy(diploma(), 71, 190, 1.35), "definitely", "", 1, "#57d68d") + kartk("k-pro", 139, koy(kisi(0, 0, "#4f7cff", 1.15), 176, 196) + koy(kisi(0, 0, "#e0565b", 1.15), 202, 198) + koy(kisi(0, 0, "#2f9e6e", 1.15), 228, 196), "probably", "", .78, "#ffd166") + kartk("k-may", 268, koy(avm(), 329, 198, .95), "may", "", .45, "#ff9f5a")
    + serit("t-1", 72, "I'll definitely go to a university.", 18, w=330) + serit("t-2", 72, "You'll probably make good friends.", 18, w=340) + serit("t-3", 72, "I may move to a big city.", 18, w=270) + bant("NE KADAR EMİNİZ?"), yer=300)

SORU = sahne("Maria'ya sorular", "<rect width='400' height='300' fill='#34466f'/><rect y='262' width='400' height='38' fill='#7a5a44'/>" + g("mar", koy(kisi(0, 0, "#e0565b", 2), 326, 288), gizli=False) + g("sor", koy(kisi(0, 0, "#4f7cff", 2), 74, 288), gizli=False) + g("kedi", koy(kedi(), 200, 284, 1.2), gizli=False)
    + satir(62, ("b-you", "You", 56, GRI), ("b-will", "will", 56, MV), ("b-ado", "adopt a pet.", 116, YS), ara=18) + satir(112, ("q-will", "Will", 56, MV), ("q-you", "you", 56, GRI), ("q-ado", "adopt a pet?", 118, YS), ara=18)
    + soz("s-evet", 268, 176, 130, 36, "Yes, I will.", (312, 214), 17) + soz("s-hay", 268, 176, 140, 36, "No, I won't.", (312, 214), 17) + bant("MARIA'YA SORALIM"), yer=300)

kutu2 = lambda id_, x, ic: g(id_, f"<rect x='{x}' y='100' width='178' height='112' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + ic, tik=True)
UMUT = sahne("İstediğimiz ve istemediğimiz tahminler", "<rect width='400' height='300' fill='#34466f'/>" + kutu2("k-iyi", 14, koy(kisi(0, 0, "#e0565b", 1.5), 66, 204) + koy(baloncuk(koy(yildiz(13), 130, 140) + koy(yildiz(9), 156, 150) + koy(yildiz(9), 106, 150), 130, 144, 96, 56), 0, 0)) + kutu2("k-kot", 208, koy(telefon(), 262, 200, 1.5) + koy(carpi(22), 334, 156))
    + serit("t-1", 62, "Do you think you will be famous?", 18, w=320) + serit("t-2", 62, "Do you think the internet will disappear?", 17, w=366)
    + g("h-so", kel("h1", 103, 240, "I hope so.", 130, YS, gizli=False, boy=19)) + g("h-not", kel("h2", 297, 240, "I hope not.", 136, KR, gizli=False, boy=19)) + bant("UMARIM…"), yer=300)

IZLE = {
    "baslik": "Yüz yıl sonra ne olacak?",
    "hap": [{"i": 1, "c": "{{won't}}: {olmayacak, yapmayacak|olacak, yapacak}."}, {"i": 2, "c": "{{may}}: {belki|kesinlikle}."}],
    "bolumler": [
        {"baslik": "Gazetedeki tahminler", "sahne": COL, "adimlar": [
            {"s": "Bir gazete okurlarına sormuş: 100 yıl sonra hayat nasıl olacak?", "vurgu": ["col"], "isaret": "gunes"},
            {"s": "{{Deserts will become rainforests.}} Çöller yağmur ormanı olacak.", "kapa": ["col"], "ac": ["orman", "a-col", "a-will", "a-bec", "a-orm"], "vurgu": ["orman"], "isaret": "orman"},
            {"s": "Geleceği {{will}} söylüyor. Ondan sonra fiil yalın gelir: {{become}}.", "vurgu": ["a-will", "a-bec"], "isaret": "a-bec"},
            {"s": "{{There won't be any droughts.}} Hiç kuraklık olmayacak.", "kapa": ["a-col", "a-will", "a-bec", "a-orm", "gunes"], "ac": ["yagmur", "b-the", "b-won", "b-be", "b-any"], "vurgu": ["yagmur"], "isaret": "yagmur"},
            {"s": "{{won't}}, {{will not}} sözünün kısasıdır. Anlamı tersine çevirir.", "ac": ["kis"], "vurgu": ["kis"], "isaret": "w2"},
            {"s": "Akılda kalsın: Cümlede kısaltma var mı, önce ona bak.", "kapa": ["b-the", "b-won", "b-be", "b-any", "kis", "yagmur"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Cümleyi geleceğe taşıyan kutu hangisi? Dokun.", "hedef": "a-will", "dokun": ["a-col", "a-will", "a-bec", "a-orm"]},
         "sor": {"soru": "{{It won't rain tomorrow.}} Yarın şemsiyeye ihtiyacın olacak mı?", "secenekler": ["Evet, olacak.", "Hayır, olmayacak."], "dogru": 1, "ipucu": "Kuraklıktan söz eden cümleyi hatırla. Yardımcı kelimesi buradakiyle aynı."}},
        {"baslik": "Ne kadar eminiz?", "sahne": EMIN, "adimlar": [
            {"s": "Maria ve annesi gelecekten konuşuyor. Her tahminden aynı derecede emin değiller.", "ac": ["anne"], "vurgu": ["anne"], "isaret": "anne"},
            {"s": "{{I'll definitely go to a university.}} Kesinlikle üniversiteye gideceğim. Gösterge tam dolu.", "kapa": ["anne"], "ac": ["k-def", "t-1"], "vurgu": ["k-def"], "isaret": "k-def"},
            {"s": "{{You'll probably make good friends.}} Muhtemelen iyi arkadaşların olacak. Çok olası ama kesin değil.", "kapa": ["t-1"], "ac": ["k-pro", "t-2"], "vurgu": ["k-pro"], "isaret": "k-pro"},
            {"s": "{{I may move to a big city.}} Büyük bir şehre taşınabilirim. Belki evet, belki hayır.", "kapa": ["t-2"], "ac": ["k-may", "t-3"], "vurgu": ["k-may"], "isaret": "k-may"},
            {"s": "Resimde soldan sağa gittikçe gösterge boşalıyor. Emin olma azalıyor.", "kapa": ["t-3"], "vurgu": ["k-def", "k-pro", "k-may"], "isaret": "k-pro"},
            {"s": "Akılda kalsın: Konuşan kişi ne kadar emin? Kelimesi bunu söyler.", "kapa": ["k-def", "k-pro", "k-may"], "ac": ["anne"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Maria hangisinden hiç şüphe etmiyor? Dokun.", "hedef": "k-def", "dokun": ["k-def", "k-pro", "k-may"]},
         "sor": {"soru": "İki arkadaş maçtan söz ediyor. Hangisi daha emin?", "secenekler": ["{{I may play tomorrow.}}", "{{I will probably play tomorrow.}}"], "dogru": 1, "ipucu": "Cümledeki kelimenin göstergesini gözünde canlandır. Ne kadar doluydu?"}},
        {"baslik": "Maria'ya soralım", "sahne": SORU, "adimlar": [
            {"s": "Maria'nın bir hayali de evcil hayvan. Bunu ona soralım.", "vurgu": ["kedi"], "isaret": "kedi"},
            {"s": "Önce düz cümle: {{You will adopt a pet.}} Bir evcil hayvan sahipleneceksin.", "ac": ["b-you", "b-will", "b-ado"], "isaret": "sor"},
            {"s": "Soruda iki kelime yer değiştirir: {{Will you adopt a pet?}} Sahiplenecek misin?", "ac": ["q-will", "q-you", "q-ado"], "vurgu": ["q-will", "q-you"], "isaret": "sor"},
            {"s": "Cevap evetse kısaca {{Yes, I will}} deriz.", "ac": ["s-evet"], "vurgu": ["s-evet"], "isaret": "mar"},
            {"s": "Cevap hayırsa {{No, I won't}} deriz.", "kapa": ["s-evet"], "ac": ["s-hay"], "vurgu": ["s-hay"], "isaret": "mar"},
            {"s": "Akılda kalsın: Sorunun ilk kelimesine kulak ver.", "kapa": ["b-you", "b-will", "b-ado", "q-will", "q-you", "q-ado", "s-hay"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "{{Will you go camping this summer?}} Bu yaz kampa gitmeyi hiç düşünmüyorsun. Ne dersin?", "secenekler": ["{{No, I won't.}}", "{{Yes, I will.}}"], "dogru": 0, "ipucu": "Önce Türkçe düşün: Evet mi diyeceksin, hayır mı?"}},
        {"baslik": "Umarım…", "sahne": UMUT, "adimlar": [
            {"s": "Bazen tahmin edemeyiz ama bir şeyi isteriz ya da istemeyiz.", "ac": ["k-iyi", "k-kot"], "isaret": "t-bas"},
            {"s": "{{Do you think you will be famous?}} Sence ünlü olacak mısın? Bunu çok istiyorsun.", "ac": ["t-1"], "vurgu": ["k-iyi"], "isaret": "k-iyi"},
            {"s": "O zaman {{I hope so}} dersin. Umarım öyle olur.", "ac": ["h-so"], "vurgu": ["h-so"], "isaret": "h1"},
            {"s": "{{Do you think the internet will disappear?}} Sence internet yok olacak mı? Bunu hiç istemiyorsun.", "kapa": ["t-1"], "ac": ["t-2"], "vurgu": ["k-kot"], "isaret": "k-kot"},
            {"s": "O zaman {{I hope not}} dersin. Umarım olmaz.", "ac": ["h-not"], "vurgu": ["h-not"], "isaret": "h2"},
            {"s": "Akılda kalsın: Soruyu duyunca kendine sor: Bunu istiyor muyum?", "kapa": ["t-2", "k-iyi", "k-kot"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "{{I hope so}} hangi soruya daha çok yakışır?", "secenekler": ["Yarın okul gezisi olacak mı?", "Yarın dişim ağrıyacak mı?"], "dogru": 0, "ipucu": "Ünlü olmaktan söz eden soruyu hatırla. Orada ne istiyorduk?"}},
    ],
    "kartlar": {
        "will": {"bolum": 0, "kadar": 3, "vurgu": ["a-will"], "klip": [0, 3]},
        "won't": {"bolum": 0, "kadar": 5, "vurgu": ["kis"], "klip": [3, 5]},
        "Will you …?": {"bolum": 2, "kadar": 3, "vurgu": ["q-will", "q-you"], "klip": [1, 5]},
        "may": {"bolum": 1, "kadar": 4, "vurgu": ["k-may"], "klip": [3, 5]},
        "probably": {"bolum": 1, "kadar": 3, "vurgu": ["k-pro"], "klip": [2, 3]},
        "definitely": {"bolum": 1, "kadar": 2, "vurgu": ["k-def"], "klip": [0, 2]},
        "I hope so.": {"bolum": 3, "kadar": 3, "vurgu": ["h-so"], "klip": [1, 5]},
    },
}
