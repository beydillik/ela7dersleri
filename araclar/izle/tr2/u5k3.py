# Türkçe 2. dönem u5k3 — Zarflar 2: Miktar, Yer-Yön ve Soru · İzle verisi (kitap s. 73)
# Tür adları ve cümlelerin çoğu kitaptan (çok iyi davrandı; aşağı indi; ne zaman / nasıl / neden soruları; çok etkiledi; rahatlıkla ulaşabiliyorsun). Kitap tanım yazmaz: sorular ve "ek alan yön kelimesi" kuralı kitap dışı dil bilgisidir.
# Kitaptaki "epey vakit geçirdim" cümlesi kullanılmadı: "epey" orada vakit adını anlatır, sıfat da sayılabilir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_okuma.py")).items() if not k.startswith("__")})

MIK = sahne("Can'ın kitapları", "<rect width='400' height='300' fill='#4a5f8f'/><rect y='246' width='400' height='54' fill='#8a6a4a'/>" + g("cocuk", koy(cocuk("#4f7cff"), 200, 252, 1.7), gizli=False)
    + g("az", koy(yigin(1), 92, 252, 1.4), tik=True) + g("cok", koy(yigin(7), 304, 246, 1.25), tik=True) + lbl("l-az", 92, 218, ["az okudu"], 16) + lbl("l-cok", 304, 122, ["çok okudu"], 16)
    + satir(76, ("k-bize", "bize", 70, MAVI), ("k-cok", "çok", 66, TURUNCU), ("k-iyi", "iyi", 60, MOR), ("k-dav", "davrandı", 104, YESIL)) + g("bag", "<path d='M160,98 Q194,124 222,100' stroke='#ffd166' stroke-width='4.5' fill='none'/><path d='M215,111 L225,97 L231,112 Z' fill='#ffd166'/>") + bant("CAN'IN KİTAPLARI"))

ev2 = "<rect x='120' y='96' width='190' height='166' fill='#f4ecd4' stroke='#1b2340' stroke-width='2'/><path d='M108,96 L215,52 L322,96 Z' fill='#c0563a' stroke='#1b2340' stroke-width='2'/><path d='M120,176 H226' stroke='#8a6a4a' stroke-width='7'/><path d='M226,176 h18 v21 h18 v21 h18 v22 h18 v22' fill='none' stroke='#8a6a4a' stroke-width='6'/><rect x='116' y='202' width='10' height='60' fill='#6b4a2b'/><rect x='140' y='114' width='42' height='36' fill='#9fd0f5' stroke='#6b4a2b' stroke-width='4'/>"
YON = sahne("Ev ve yön okları", ev2 + "<path id='y-yuk' d='M286,258 L270,214 L232,172 H190' fill='none' stroke='none'/><path id='y-as' d='M190,172 H232 L270,214 L286,258' fill='none' stroke='none'/><g id='can' transform='translate(286 258)'>" + koy(cocuk("#e0565b"), 0, 0, 1.15) + "</g>"
    + g("o-yuk", ok(344, 236, 344, 172, "#ffd166", 7) + T(344, 160, "yukarı", 16, "#ffd166")) + g("o-dis", ok(96, 236, 40, 236, "#8ff0c0", 7) + T(62, 220, "dışarı", 16, "#8ff0c0")) + g("o-ic", ok(40, 272, 104, 272, "#8fd0ff", 7) + T(62, 292, "içeri", 16, "#8fd0ff"))
    + satir(52, ("k-kapi", "kapıyı açmak için", 156, MAVI), ("k-as", "aşağı", 80, TURUNCU), ("k-indi", "indi", 66, YESIL)) + satir(52, ("e-yuk", "yukarı", 96, TURUNCU), ("e-yuka", "yukarıya", 112, "#5c6480")) + g("carpi", "<path d='M236,38 L278,66 M278,38 L236,66' stroke='#ff6b6b' stroke-width='6' stroke-linecap='round'/>") + bant("EVİN İÇİNDE"), yer=262)

sorb = lambda id_, x, y, s, w, renk: g(id_, f"<path d='M{x - w / 2 + 14},{y - 26} H{x + w / 2 - 14} Q{x + w / 2},{y - 26} {x + w / 2},{y - 12} V{y + 6} Q{x + w / 2},{y + 20} {x + w / 2 - 14},{y + 20} H{x + 8} L{x - 4},{y + 36} L{x - 8},{y + 20} H{x - w / 2 + 14} Q{x - w / 2},{y + 20} {x - w / 2},{y + 6} V{y - 12} Q{x - w / 2},{y - 26} {x - w / 2 + 14},{y - 26} Z' fill='{renk}' stroke='#fff' stroke-width='2'/>" + T(x, y + 4, s, 18), tik=True)
SOR = sahne("Soru soran üç kişi", koy(kisi(0, 0, "#4f7cff", 1.7), 74, 262) + koy(kisi(0, 0, "#e08a3a", 1.7), 200, 262) + koy(kisi(0, 0, "#2f9e6e", 1.7), 326, 252)
    + sorb("s-zaman", 74, 158, "ne zaman?", 116, MAVI) + sorb("s-nasil", 200, 158, "nasıl?", 104, TURUNCU) + sorb("s-neden", 326, 148, "neden?", 104, YESIL)
    + serit("c-1", 68, "Film ne zaman gösterime girecek?") + serit("c-2", 68, "Bu projeyi nasıl tamamladın?") + serit("c-3", 68, "Neden yardım istemedin?") + satir(68, ("x-kim", "kim?", 90, "#5c6480"), ("x-ne", "ne?", 90, "#5c6480")) + bant("ÜÇ SORU"))

def kt(id_, x, y, w, renk, ad, soru): return g(id_, f"<rect x='{x - w / 2}' y='{y - 28}' width='{w}' height='56' rx='11' fill='{renk}' stroke='#fff' stroke-width='2'/>" + T(x, y + 6 if not soru else y - 5, ad, 17), tik=True) + (lbl("q-" + id_, x, y + 17, [soru], 14, renk="#ffe9a8") if soru else "")
TAB = sahne("Beş zarf türü", "<rect width='400' height='300' fill='#2c3a63'/>" + kt("t-durum", 104, 74, 176, TURUNCU, "durum", "nasıl?") + kt("t-zaman", 296, 74, 176, MAVI, "zaman", "ne zaman?") + kt("t-miktar", 104, 142, 176, KIRMIZI, "miktar", "ne kadar?") + kt("t-yer", 296, 142, 176, YESIL, "yer-yön", "nereye doğru?") + kt("t-soru", 200, 210, 176, MOR, "soru", "soruyu o sorar")
    + serit("d-1", 268, "Hikâye beni çok etkiledi.", w=250) + bant("BEŞ KUTU"))

IZLE = {
    "baslik": "Beş zarf bir arada",
    "hap": [{"i": 0, "c": "Miktar zarfı, {ne kadar|nereye} sorusuna cevap verir."}, {"i": 3, "c": "Soru zarfı, {işi|kişiyi} sorar: ne zaman, nasıl, neden."}],
    "bolumler": [
        {"baslik": "Can'ın kitapları", "sahne": MIK, "adimlar": [
            {"s": "Can geçen ay az okudu. Yanında tek bir kitap var.", "ac": ["az", "l-az"], "vurgu": ["az"], "isaret": "az"},
            {"s": "Bu ay çok okudu. Kitaplar boyunu geçti!", "ac": ["cok", "l-cok"], "vurgu": ["cok"], "isaret": "cok"},
            {"s": "Az ve çok, işin ne kadar yapıldığını söyler. Bunlara miktar zarfı denir.", "vurgu": ["l-az", "l-cok"], "isaret": "l-cok"},
            {"s": "Kitaptan bir cümle okuyalım: Bize çok iyi davrandı.", "kapa": ["l-az", "l-cok"], "ac": ["k-bize", "k-cok", "k-iyi", "k-dav"], "isaret": "k-dav"},
            {"s": "Ne kadar iyi? Çok iyi. Burada çok, yanındaki zarfı güçlendirdi.", "ac": ["bag"], "vurgu": ["k-cok", "k-iyi"], "isaret": "k-cok"},
            {"s": "Akılda kalsın: Miktar zarfını bulmak için ne kadar diye sor.", "kapa": ["bag", "k-bize", "k-cok", "k-iyi", "k-dav"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 5],
         "ara": {"sonra": 3, "soru": "Miktar zarfı hangisi? Dokun.", "hedef": "k-cok", "dokun": ["k-bize", "k-cok", "k-iyi", "k-dav"]},
         "sor": {"soru": "Turnuvada bize az yardım etti. Miktar zarfı hangisi?", "secenekler": ["Az", "Turnuvada"], "dogru": 0, "ipucu": "Ne kadar yardım etti, diye sor."}},
        {"baslik": "Nereye doğru?", "sahne": YON, "adimlar": [
            {"s": "Arabayı park edip yukarı gelmelisin. Gelme işi hangi yöne? Yukarı.", "ac": ["o-yuk"], "yol": {"n": "can", "p": ["y-yuk"]}, "vurgu": ["o-yuk"], "isaret": "o-yuk"},
            {"s": "Havuzdan dışarı çıktı. Kapıdan içeri girdi. Bunlar da işin yönünü gösteriyor.", "ac": ["o-dis", "o-ic"], "vurgu": ["o-dis", "o-ic"], "isaret": "o-dis"},
            {"s": "Yönü gösteren bu kelimelere yer-yön zarfı denir.", "vurgu": ["o-yuk", "o-dis", "o-ic"], "isaret": "o-yuk"},
            {"s": "Bir cümle okuyalım: Kapıyı açmak için aşağı indi.", "kapa": ["o-yuk", "o-dis", "o-ic"], "ac": ["k-kapi", "k-as", "k-indi"], "yol": {"n": "can", "p": ["y-as"]}, "isaret": "k-indi"},
            {"s": "Dikkat! Yukarı zarftır. Ama yukarıya dersek kelime ek alır, artık yer-yön zarfı sayılmaz.", "kapa": ["k-kapi", "k-as", "k-indi"], "ac": ["e-yuk", "e-yuka", "carpi"], "vurgu": ["e-yuk"], "isaret": "e-yuka"},
            {"s": "Akılda kalsın: Yer-yön zarfı, işin yönünü gösterir.", "kapa": ["e-yuk", "e-yuka", "carpi"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 4],
         "ara": {"sonra": 3, "soru": "Yer-yön zarfı hangisi? Dokun.", "hedef": "k-as", "dokun": ["k-kapi", "k-as", "k-indi"]},
         "sor": {"soru": "Hangisinde yer-yön zarfı var?", "secenekler": ["Dışarıya çıktı.", "Dışarı çıktı."], "dogru": 1, "ipucu": "Yukarı ile yukarıya arasındaki farkı hatırla."}},
        {"baslik": "Soru soran zarflar", "sahne": SOR, "adimlar": [
            {"s": "Bazı zarflar soru sorar. İlk soru: Yeni film ne zaman gösterime girecek?", "ac": ["c-1", "s-zaman"], "vurgu": ["s-zaman"], "isaret": "s-zaman"},
            {"s": "İkinci soru: Bu projeyi nasıl tamamladın?", "kapa": ["c-1"], "ac": ["c-2", "s-nasil"], "vurgu": ["s-nasil"], "isaret": "s-nasil"},
            {"s": "Üçüncü soru: Arkadaşlarından neden yardım istemedin?", "kapa": ["c-2"], "ac": ["c-3", "s-neden"], "vurgu": ["s-neden"], "isaret": "s-neden"},
            {"s": "Üç kelime de yapılan işi soruyor. Bunlara soru zarfı denir.", "kapa": ["c-3"], "vurgu": ["s-zaman", "s-nasil", "s-neden"], "isaret": "s-nasil"},
            {"s": "Kim geldi, ne aldın? Kim ve ne ise kişiyi ya da eşyayı sorar. Bu cümlelerde zarf değildir.", "ac": ["x-kim", "x-ne"], "vurgu": ["x-kim", "x-ne"], "isaret": "x-kim"},
            {"s": "Akılda kalsın: Sorunun neyi sorduğuna bak.", "kapa": ["x-kim", "x-ne", "s-zaman", "s-nasil", "s-neden"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "İşin sebebini soran hangisi? Dokun.", "hedef": "s-neden", "dokun": ["s-zaman", "s-nasil", "s-neden"]},
         "sor": {"soru": "Hangi cümlede soru zarfı var?", "secenekler": ["Nasıl geldin?", "Masada ne var?"], "dogru": 0, "ipucu": "Hangi soru işi soruyor, hangisi eşyayı, düşün."}},
        {"baslik": "Beş kutu", "sahne": TAB, "adimlar": [
            {"s": "Beş zarf türünü kutulara koyalım. Durum zarfı nasıl, zaman zarfı ne zaman sorusunu cevaplar.", "ac": ["t-durum", "q-t-durum", "t-zaman", "q-t-zaman"], "vurgu": ["t-durum", "t-zaman"], "isaret": "t-durum"},
            {"s": "Miktar zarfı ne kadar, yer-yön zarfı nereye doğru sorusunu cevaplar.", "ac": ["t-miktar", "q-t-miktar", "t-yer", "q-t-yer"], "vurgu": ["t-miktar", "t-yer"], "isaret": "t-miktar"},
            {"s": "Soru zarfı cevap vermez, soruyu kendisi sorar.", "ac": ["t-soru", "q-t-soru"], "vurgu": ["t-soru"], "isaret": "t-soru"},
            {"s": "Deneyelim: Okuduğum hikâye beni çok etkiledi. Fiilimiz, etkiledi.", "ac": ["d-1"], "vurgu": ["d-1"], "isaret": "d-1"},
            {"s": "Ne kadar etkiledi? Çok. Demek ki çok, miktar kutusuna girer.", "vurgu": ["t-miktar"], "isaret": "t-miktar"},
            {"s": "Akılda kalsın: Önce fiili bul, sonra soruları tek tek sor.", "kapa": ["d-1"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 5],
         "ara": {"sonra": 2, "soru": "“Dün geldi.” Dün hangi kutuya girer? Dokun.", "hedef": "t-zaman", "dokun": ["t-durum", "t-zaman", "t-miktar", "t-yer"], "gizle": ["q-t-durum", "q-t-zaman", "q-t-miktar", "q-t-yer", "q-t-soru"]},
         "sor": {"soru": "“Tramvayla rahatlıkla ulaşırsın.” Rahatlıkla kelimesi hangi zarftır?", "secenekler": ["Miktar zarfı", "Durum zarfı"], "dogru": 1, "ipucu": "Kutulardaki soruları fiile tek tek sor."}},
    ],
    "kartlar": {
        "Miktar Zarfı": {"bolum": 0, "kadar": 3, "vurgu": ["l-az", "l-cok"], "klip": [0, 2]},
        "Zarfı Güçlendiren Zarf": {"bolum": 0, "kadar": 5, "vurgu": ["k-cok"], "klip": [3, 5]},
        "Yer-Yön Zarfı": {"bolum": 1, "kadar": 2, "vurgu": [], "klip": [0, 2]},
        "Ek Alan Yön Kelimesi": {"bolum": 1, "kadar": 5, "vurgu": ["e-yuk"], "klip": [4, 5]},
        "Soru Zarfı": {"bolum": 2, "kadar": 4, "vurgu": ["s-zaman", "s-nasil", "s-neden"], "klip": [0, 3]},
        "Türü Bulma Yolu": {"bolum": 3, "kadar": 5, "vurgu": ["t-miktar"], "klip": [0, 4]},
    },
}
