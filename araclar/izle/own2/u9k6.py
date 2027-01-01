# Own It 2. dönem u9k6 — Relative pronouns · İzle verisi (SB s. 111 · WB s. 76, 104; 1 Ocak 2027). Birleşik cümleler konu kartlarındaki kitap cümlelerinden (bazıları kısaltıldı); ayrılmış iki cümle hâli bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yolculuk.py")).items() if not k.startswith("__")})
GRI, YS, TR, KR, MV, MO = "#5c6a8c", "#2f7a5a", "#b8661a", "#b8434e", "#3b6fc4", "#7a5ce0"
ODA = "<rect width='400' height='300' fill='#34466f'/><rect y='262' width='400' height='38' fill='#2a3560'/>"
el_cantasi = f"<path d='M-14,-34 Q-14,-54 0,-54 Q14,-54 14,-34' stroke='#8a5a2e' stroke-width='5' fill='none'/><path d='M-28,-36 H28 L34,0 H-34 Z' fill='#c86bd6' {ST}/><circle cy='-18' r='7' fill='#ffd166'/>"
bina = f"<rect x='-40' y='-84' width='80' height='84' fill='#8fa4d8' {ST}/>" + "".join(f"<rect x='{x}' y='{y}' width='16' height='14' fill='#ffe9a8' {ST}/>" for y in (-76, -52) for x in (-32, -8, 16)) + f"<rect x='-10' y='-26' width='20' height='26' fill='#8a5a2e' {ST}/>"
SORUCU = lambda id_, x, s, r, gizli=False: kel(id_, x, 232, s, 84, r, gizli=gizli, boy=19)

KIM = sahne("Kişi için ve nesne için birleşen cümleler", ODA + g("r-kis", koy(kisi(0, 0, "#c86bd6", 2), 150, 250) + koy(el_cantasi, 236, 250, 1.1), tik=True) + g("r-kit", koy(kitap(), 200, 246, 1.7))
    + satir(62, ("a-1", "My aunt has a friend.", 196, GRI)) + satir(106, ("a-2", "She", 50, TR), ("a-3", "makes bags.", 120, YS), ara=12) + satir(106, ("b-1", "a friend", 82, GRI), ("b-w", "who", 56, MV), ("b-2", "makes bags", 116, YS), ara=10)
    + satir(62, ("c-1", "I don't like some books.", 222, GRI)) + satir(106, ("c-2", "They", 56, TR), ("c-3", "have sad endings.", 164, YS), ara=12) + satir(106, ("d-1", "books", 64, GRI), ("d-w", "which", 66, MV), ("d-2", "have sad endings", 160, YS), ara=10) + bant("İKİ CÜMLE BİRLEŞİYOR"), yer=300)

THAT = sahne("that hem kişi hem nesne için", ODA + g("r-sar", koy(notam(SARI, 2), 92, 232) + koy(notam("#ff7a9a", 1.5), 138, 220), gizli=False, tik=True) + g("r-kom", koy(kisi(0, 0, "#4f7cff", 2), 302, 250), gizli=False, tik=True)
    + satir(62, ("a-1", "the song", 88, GRI), ("a-w", "which", 66, MV), ("a-2", "I told you about", 144, YS), ara=10) + satir(62, ("b-1", "the song", 88, GRI), ("b-w", "that", 56, MO), ("b-2", "I told you about", 144, YS), ara=10)
    + satir(112, ("c-1", "the man", 80, GRI), ("c-w", "who", 54, MV), ("c-2", "lives next door", 136, YS), ara=10) + satir(112, ("d-1", "the man", 80, GRI), ("d-w", "that", 56, MO), ("d-2", "lives next door", 136, YS), ara=10) + bant("İKİSİNİN YERİNE"), yer=300)

YER = sahne("Yer ve zaman anlatan cümleler", ODA + g("r-ofi", koy(bina, 110, 256, 1.35), tik=True) + g("r-gun", koy(saat(9, 20, 34), 290, 196, 1.25), tik=True)
    + satir(62, ("a-1", "That's the office", 148, GRI), ("a-w", "where", 66, MV), ("a-2", "my uncle works.", 146, YS), ara=6) + satir(110, ("b-1", "the day", 74, GRI), ("b-w", "when", 62, MO), ("b-2", "we were late for school", 200, YS), ara=8) + bant("NEREDE, NE ZAMAN?"), yer=300)

KIN = sahne("Kimin olduğu ve neden", ODA + g("r-coc", koy(kisi(0, 0, "#2f9e6e", 1.9), 96, 250) + koy(kedi(), 158, 252, 1.1), tik=True) + g("r-pas", koy(f"<rect x='-22' y='-58' width='44' height='58' rx='4' fill='#8a2f3a' {ST}/><circle cy='-34' r='10' fill='none' stroke='#ffd166' stroke-width='3'/><path d='M-10,-12 H10' stroke='#ffd166' stroke-width='3'/>" + koy(carpi(17), 0, -30), 262, 246, 1.1) + koy(kisi(0, 0, "#e0565b", 1.9), 330, 250), tik=True)
    + satir(62, ("a-1", "That's the boy.", 142, GRI), ("a-2", "His", 48, TR), ("a-3", "cat is orange.", 128, YS), ara=10) + satir(62, ("b-1", "the boy", 74, GRI), ("b-w", "whose", 70, MV), ("b-2", "cat is orange", 124, YS), ara=10)
    + satir(112, ("c-1", "I lost my passport.", 166, GRI), ("c-w", "That's why", 104, MO), ("c-2", "I'm sad.", 78, YS), ara=8) + bant("KİMİN, NEDEN?"), yer=300)

IZLE = {
    "baslik": "Cümleleri birleştiren kelimeler",
    "hap": [{"i": 0, "c": "{{who}} kişi için · {{which}} {nesne|zaman} için."}, {"i": 2, "c": "{{where}} yer için · {{when}} {zaman|kişi} için."}],
    "bolumler": [
        {"baslik": "İki cümle birleşiyor", "sahne": KIM, "adimlar": [
            {"s": "İki kısa cümlemiz var: {{My aunt has a friend. She makes bags.}} Halamın bir arkadaşı var. Çanta yapıyor.", "ac": ["r-kis", "a-1", "a-2", "a-3"], "isaret": "r-kis"},
            {"s": "{{She}} gitti, yerine {{who}} geldi: {{a friend who makes bags}}, çanta yapan bir arkadaş.", "kapa": ["a-2", "a-3"], "ac": ["b-1", "b-w", "b-2"], "vurgu": ["b-w"], "isaret": "b-w"},
            {"s": "Arkadaş bir kişi. {{who}} kişiden hemen sonra gelir.", "vurgu": ["b-1", "b-w"], "isaret": "r-kis"},
            {"s": "Şimdi kitaplar: {{I don't like some books. They have sad endings.}} Bazı kitapları sevmiyorum. Sonları üzücü.", "kapa": ["r-kis", "a-1", "b-1", "b-w", "b-2"], "ac": ["r-kit", "c-1", "c-2", "c-3"], "isaret": "r-kit"},
            {"s": "Kitap bir nesne. Bu kez {{which}} deriz: {{books which have sad endings}}, üzücü biten kitaplar.", "kapa": ["c-2", "c-3"], "ac": ["d-1", "d-w", "d-2"], "vurgu": ["d-w"], "isaret": "d-w"},
            {"s": "Akılda kalsın: Boşluktan önceki kelimeye bak. Canlı bir insan mı, değil mi?", "kapa": ["c-1", "d-1", "d-w", "d-2"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "ara": {"sonra": 2, "soru": "İki parçayı bağlayan kutu hangisi? Dokun.", "hedef": "b-w", "dokun": ["b-1", "b-w", "b-2"]},
         "sor": {"soru": "{{I know a girl ____ speaks five languages.}} Hangisi gelir?", "secenekler": ["{{which}}", "{{who}}"], "dogru": 1, "ipucu": "Boşluktan hemen önce kimden ya da neden söz ediliyor?"}},
        {"baslik": "İkisinin yerine", "sahne": THAT, "adimlar": [
            {"s": "Solda bir şarkı var, nesne. Sağda bir adam var, kişi.", "vurgu": ["r-sar", "r-kom"], "isaret": "r-sar"},
            {"s": "{{the song which I told you about}}: sana sözünü ettiğim şarkı.", "ac": ["a-1", "a-w", "a-2"], "vurgu": ["r-sar"], "isaret": "r-sar"},
            {"s": "{{which}} yerine {{that}} de olur: {{the song that I told you about}}. Anlam aynı.", "kapa": ["a-1", "a-w", "a-2"], "ac": ["b-1", "b-w", "b-2"], "vurgu": ["b-w"], "isaret": "b-w"},
            {"s": "{{the man who lives next door}}: yan evde oturan adam.", "ac": ["c-1", "c-w", "c-2"], "vurgu": ["r-kom"], "isaret": "r-kom"},
            {"s": "Burada da {{that}} olur: {{the man that lives next door}}.", "kapa": ["c-1", "c-w", "c-2"], "ac": ["d-1", "d-w", "d-2"], "vurgu": ["d-w"], "isaret": "d-w"},
            {"s": "Akılda kalsın: {{that}} iki işi birden yapar. Ama {{where}} yerine geçmez.", "kapa": ["b-1", "b-w", "b-2", "d-1", "d-w", "d-2"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "{{The teacher that helped me was kind.}} Buradaki {{that}} yerine hangisi gelebilir?", "secenekler": ["{{who}}", "{{which}}"], "dogru": 0, "ipucu": "{{that}} kelimesinden önce ne yazıyor? Şarkı gibi mi, yan evdeki adam gibi mi?"}},
        {"baslik": "Nerede, ne zaman?", "sahne": YER, "adimlar": [
            {"s": "Bu bina bir ofis. Amcam burada çalışıyor.", "ac": ["r-ofi"], "vurgu": ["r-ofi"], "isaret": "r-ofi"},
            {"s": "{{That's the office where my uncle works.}} Orası amcamın çalıştığı ofis.", "ac": ["a-1", "a-w", "a-2"], "isaret": "r-ofi"},
            {"s": "Ofis bir yer. Bir yerde ne olduğunu {{where}} ile anlatırız.", "vurgu": ["a-1", "a-w"], "isaret": "a-w"},
            {"s": "Şimdi zaman: {{the day when we were late for school}}, okula geç kaldığımız gün.", "ac": ["r-gun", "b-1", "b-w", "b-2"], "vurgu": ["r-gun"], "isaret": "r-gun"},
            {"s": "Gün, ay, yıl, mevsim… Zamandan sonra {{when}} gelir.", "vurgu": ["b-1", "b-w"], "isaret": "b-w"},
            {"s": "Akılda kalsın: Kendine sor: Haritada mı gösteririm, takvimde mi?", "kapa": ["a-1", "a-w", "a-2", "b-1", "b-w", "b-2"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Amcanın çalıştığı yerin adı nerede? Dokun.", "hedef": "a-1", "dokun": ["a-1", "a-w", "a-2"]},
         "sor": {"soru": "{{Sunday is the day ____ I visit my grandma.}} Hangisi gelir?", "secenekler": ["{{where}}", "{{when}}"], "dogru": 1, "ipucu": "{{Sunday}}, pazar günü. Haritada mı bulursun, takvimde mi?"}},
        {"baslik": "Kimin, neden?", "sahne": KIN, "adimlar": [
            {"s": "{{That's the boy. His cat is orange.}} Şu çocuk. Onun kedisi turuncu.", "ac": ["r-coc", "a-1", "a-2", "a-3"], "vurgu": ["r-coc"], "isaret": "r-coc"},
            {"s": "{{His}} gitti, yerine {{whose}} geldi: {{the boy whose cat is orange}}, kedisi turuncu olan çocuk.", "kapa": ["a-1", "a-2", "a-3"], "ac": ["b-1", "b-w", "b-2"], "vurgu": ["b-w"], "isaret": "b-w"},
            {"s": "{{whose}} kelimesinden hemen sonra ona ait olan şey gelir.", "vurgu": ["b-w", "b-2"], "isaret": "b-2"},
            {"s": "{{I lost my passport. That's why I'm sad.}} Pasaportumu kaybettim. Bu yüzden üzgünüm.", "ac": ["r-pas", "c-1", "c-w", "c-2"], "vurgu": ["r-pas"], "isaret": "r-pas"},
            {"s": "{{That's why}}, nedenle sonucu bağlar. Önce neden, sonra sonuç gelir.", "vurgu": ["c-w"], "isaret": "c-w"},
            {"s": "Akılda kalsın: Biri sahibini, öteki nedeni gösterir.", "kapa": ["b-1", "b-w", "b-2", "c-1", "c-w", "c-2"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "sor": {"soru": "“Babası pilot olan çocuk” nasıl denir?", "secenekler": ["{{the boy whose dad is a pilot}}", "{{the boy who is a pilot}}"], "dogru": 0, "ipucu": "Pilot olan kim? Cümlede o kişiyi ara."}},
    ],
    "kartlar": {
        "who": {"bolum": 0, "kadar": 2, "vurgu": ["b-w"], "klip": [0, 3]},
        "which": {"bolum": 0, "kadar": 5, "vurgu": ["d-w"], "klip": [3, 5]},
        "that": {"bolum": 1, "kadar": 5, "vurgu": ["b-w", "d-w"], "klip": [1, 5]},
        "where": {"bolum": 2, "kadar": 2, "vurgu": ["a-w"], "klip": [0, 3]},
        "when": {"bolum": 2, "kadar": 4, "vurgu": ["b-w"], "klip": [3, 5]},
        "whose": {"bolum": 3, "kadar": 2, "vurgu": ["b-w"], "klip": [0, 3]},
        "why": {"bolum": 3, "kadar": 4, "vurgu": ["c-w"], "klip": [3, 5]},
    },
}
