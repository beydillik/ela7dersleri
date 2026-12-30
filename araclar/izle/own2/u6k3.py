# Own It 2. dönem u6k3 — Present simple passive · İzle verisi (SB s. 73, WB s. 98). Cümleler bizim; kural WB s. 98'den.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_mutfak.py")).items() if not k.startswith("__")})
TUR2 = "#b8661a"; GRI = "#5c6a8c"
grup = lambda id_, *ic: g(id_, "".join(ic), tik=True)
def sat(y, *k, ara=8, boy=17): return satir(y, *k, ara=ara, boy=boy, gizli=False)

SOK = sahne("Sokak temizliği", "<rect y='208' width='400' height='92' fill='#7b8296'/><path d='M0,208 H400' stroke='#c9d3f2' stroke-width='6'/>" + koy(ev(), 62, 206, 1.5) + koy(ev("#cfe0f2", "#8a6bb8"), 338, 206, 1.5) + koy(yaprakli(1), 200, 208)
    + g("yaprak", koy(yaprakciklar(), 96, 262), gizli=False) + g("isci", koy(kisi(0, 0, "#ffb03a", 1.7), 170, 284) + koy(kisi(0, 0, "#ffb03a", 1.7), 262, 284) + koy(supurge(), 200, 282, 1.05) + koy(supurge(), 292, 282, 1.05))
    + g("pirilti", "".join(koy(f"<path d='M0,-10 L3,-3 L10,0 L3,3 L0,10 L-3,3 L-10,0 L-3,-3 Z' fill='#ffd166'/>", x, y, k) for x, y, k in ((120, 250, 1.2), (206, 270, 1.5), (290, 246, 1.2))))
    + grup("c-act", sat(60, ("a-w", "Workers", 92, GRI), ("a-c", "clean", 70, YESIL), ("a-s", "the street", 104, MAVI))) + grup("c-pas", sat(104, ("b-s", "The street", 108, MAVI), ("b-is", "is", 40, TUR2), ("b-c", "cleaned", 88, YESIL))) + bant("SOKAK"), yer=208)

BND = sahne("Geri dönüşüm bandı", "<rect width='400' height='300' fill='#2d3a66'/><rect x='14' y='246' width='372' height='22' rx='11' fill='#5c6a8c' stroke='#c9d3f2' stroke-width='2'/>" + "".join(f"<circle cx='{x}' cy='257' r='6' fill='#1b2340'/>" for x in range(36, 380, 46)) + koy(geridonus(), 342, 244, 1.05)
    + g("bir", koy(sise(), 64, 246, 1.2), gizli=False) + g("uc", koy(sise(), 156, 246, 1.2) + koy(sise("#ffb03a"), 200, 246, 1.2) + koy(sise("#c86bd6"), 244, 246, 1.2)) + g("su", koy(bardak(dolu=.75), 160, 246, 1.7))
    + grup("s-bir", sat(62, ("a-b", "The bottle", 108, MAVI), ("a-is", "is", 42, TUR2), ("a-re", "recycled", 92, YESIL))) + grup("s-uc", sat(112, ("b-b", "The bottles", 118, MAVI), ("b-are", "are", 52, TUR2), ("b-re", "recycled", 92, YESIL)))
    + grup("s-su", sat(62, ("c-w", "Water", 76, MAVI), ("c-is", "is", 42, TUR2), ("c-ad", "added", 74, YESIL))) + bant("GERİ DÖNÜŞÜM"), yer=300)

def cift(n, y, a, b, w1, w2, r=YESIL): return kel(f"g{n}", 66, y, a, w1, GRI) + kel(f"c{n}", 334, y, b, w2, r)
MAK = sahne("Fiil makinesi", "<rect width='400' height='300' fill='#34466f'/>" + g("makine", f"<rect x='132' y='66' width='136' height='196' rx='16' fill='#7a5ce0' stroke='#fff' stroke-width='3'/><rect x='146' y='84' width='108' height='58' rx='8' fill='{KOYU}'/>" + T(200, 108, "past", 18, SARI) + T(200, 130, "participle", 18, SARI)
      + "".join(f"<circle cx='{x}' cy='182' r='15' fill='#c9d3f2' stroke='#1b2340' stroke-width='3'/><circle cx='{x}' cy='182' r='5' fill='#1b2340'/>" for x in (172, 228)) + koy(okyon(), 200, 232, 1.5), gizli=False)
    + cift(1, 84, "clean", "cleaned", 82, 98) + cift(2, 134, "add", "added", 66, 80) + cift(3, 184, "make", "made", 78, 78) + cift(4, 234, "grow", "grown", 74, 84) + bant("FİİL MAKİNESİ"), yer=300)

SOR = sahne("Torba geri dönüşür mü?", koy(geridonus(), 336, 262, 1.25) + g("temiz", koy(torba(), 86, 262, 1.4), gizli=False) + g("kirli", koy(torba("#a9b0a0"), 186, 262, 1.4) + "<circle cx='176' cy='240' r='7' fill='#6b4a2b'/><circle cx='196' cy='228' r='5' fill='#6b4a2b'/><circle cx='194' cy='250' r='6' fill='#6b4a2b'/>") + g("cok", koy(torba("#a9b0a0"), 234, 262, 1.2) + "<circle cx='228' cy='244' r='6' fill='#6b4a2b'/><circle cx='242' cy='234' r='5' fill='#6b4a2b'/>")
    + grup("s-ol", sat(60, ("a-b", "This bag", 96, MAVI), ("a-is", "is", 42, TUR2), ("a-re", "recycled", 92, YESIL)))
    + kel("n-bag", 94, 108, "This bag", 96, MAVI) + kel("n-isnt", 192, 108, "isn't", 64, "#b8434e") + kel("n-re", 288, 108, "recycled", 92, YESIL)
    + grup("s-cok", sat(60, ("m-b", "These bags", 116, MAVI), ("m-n", "aren't", 74, "#b8434e"), ("m-re", "recycled", 92, YESIL)))
    + "<path id='y-is' d='M212,118 Q140,150 84,62' fill='none' stroke='none'/>" + kel("q-bag", 168, 62, "this bag", 94, MAVI) + kel("q-re", 278, 62, "recycled ?", 108, YESIL) + g("q-is", "<rect x='-24' y='-17' width='48' height='34' rx='10' fill='#b8661a' stroke='#fff' stroke-width='2'/>" + T(0, 6, "Is", 18)).replace("<g id='q-is'", "<g id='q-is' transform='translate(212 118)'")
    + grup("cevap", "<rect x='62' y='126' width='276' height='34' rx='10' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(200, 149, "Yes, it is.   /   No, it isn't.", 17, SARI)) + bant("TORBALAR"))

IZLE = {
    "baslik": "Kim yaptı? Önemli değil!",
    "hap": [{"i": 1, "c": "Bir şey için {{is}}, birden çok şey için {{{are|does}}}."}, {"i": 3, "c": "Kuralsız fiilin özel biçimi var: {{make}}, {{{made|maked}}}."}],
    "bolumler": [
        {"baslik": "Sokağa ne oldu?", "sahne": SOK, "adimlar": [
            {"s": "Sabah erken. Sokak kuru yapraklarla dolu.", "vurgu": ["yaprak"], "isaret": "yaprak"},
            {"s": "{{Workers clean the street.}} İşçiler sokağı temizler. Burada işi yapan belli.", "ac": ["isci", "c-act"], "vurgu": ["a-w"], "isaret": "a-w"},
            {"s": "İş bitti, işçiler gitti. Sokak pırıl pırıl! Şimdi sokağı cümlenin başına alalım.", "kapa": ["isci", "yaprak"], "ac": ["pirilti"], "isaret": "a-s"},
            {"s": "{{The street is cleaned.}} Sokak temizlenir.", "ac": ["c-pas"], "vurgu": ["b-s"], "isaret": "b-s"},
            {"s": "Böyle cümlelere {{passive}} denir. Bizim için yapılan iş önemlidir.", "vurgu": ["b-is", "b-c"], "isaret": "b-c"},
            {"s": "Akılda kalsın: Bu cümle, Türkçedeki “temizlenir, yapılır” gibidir.", "kapa": ["c-act", "c-pas"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4],
         "ara": {"sonra": 3, "soru": "İşi yapanı söylemeyen cümle hangisi? Dokun.", "hedef": "c-pas", "dokun": ["c-act", "c-pas"]},
         "sor": {"soru": "{{The windows are washed on Fridays.}} Bu cümleden neyi öğrenemeyiz?", "secenekler": ["Camların ne zaman yıkandığını", "Camları kimin yıkadığını"], "dogru": 1, "ipucu": "Cümledeki her bilgiyi sırayla söyle."}},
        {"baslik": "Bir şişe, üç şişe", "sahne": BND, "adimlar": [
            {"s": "Şişeler geri dönüşüm bandında ilerliyor.", "vurgu": ["bir"], "isaret": "bir"},
            {"s": "Bir şişe var: {{The bottle is recycled.}} Tek şey için {{is}} dedik.", "ac": ["s-bir"], "vurgu": ["a-is"], "isaret": "a-is"},
            {"s": "Şimdi üç şişe daha geldi: {{The bottles are recycled.}} Birden çok şey için {{are}} dedik.", "ac": ["uc", "s-uc"], "vurgu": ["b-are"], "isaret": "b-are"},
            {"s": "Son kelime iki cümlede de aynı: {{recycled}}. Yani, geri dönüştürülür.", "vurgu": ["a-re", "b-re"], "isaret": "b-re"},
            {"s": "Su sayılmaz, o da tek şey gibi davranır: {{Water is added.}} Su eklenir.", "kapa": ["s-bir", "s-uc", "bir", "uc"], "ac": ["su", "s-su"], "vurgu": ["c-is"], "isaret": "c-is"},
            {"s": "Akılda kalsın: Önce cümlenin başındaki kelimeye bak.", "kapa": ["s-su"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3],
         "ara": {"sonra": 2, "soru": "Tek şişe için hangi kelimeyi kullandık? Dokun.", "hedef": "a-is", "dokun": ["a-is", "b-are"]},
         "sor": {"soru": "{{These toys ____ made of wood.}} Boşluğa hangisi gelir?", "secenekler": ["{{is}}", "{{are}}"], "dogru": 1, "ipucu": "Oyuncak kaç tane?"}},
        {"baslik": "Fiil makinesi", "sahne": MAK, "adimlar": [
            {"s": "Bu makineye fiil giriyor. Öbür taraftan {{past participle}} çıkıyor.", "vurgu": ["makine"], "isaret": "makine"},
            {"s": "{{clean}} girdi, {{cleaned}} çıktı. Kurallı fiiller {{-ed}} alır.", "ac": ["g1", "c1"], "vurgu": ["c1"], "isaret": "c1"},
            {"s": "{{add}} girdi, {{added}} çıktı. Bu da kurallı.", "ac": ["g2", "c2"], "vurgu": ["c2"], "isaret": "c2"},
            {"s": "Sıra {{make}} fiilinde. A, {{made}} çıktı! Bu fiil {{-ed}} almadı.", "ac": ["g3", "c3"], "isaret": "g3"},
            {"s": "{{grow}} da öyle: {{grown}}. {{Rice is grown here.}} Pirinç burada yetiştirilir.", "ac": ["g4", "c4"], "vurgu": ["c4"], "isaret": "c4"},
            {"s": "Akılda kalsın: Kuralsız fiilleri kelime gibi tek tek öğreniriz.", "kapa": ["g1", "c1", "g2", "c2", "g3", "c3", "g4", "c4"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4],
         "ara": {"sonra": 3, "soru": "Kuralsız fiil hangisi? Dokun.", "hedef": "c3", "dokun": ["c1", "c2", "c3"]},
         "sor": {"soru": "{{The plates are ____ after dinner.}} Boşluğa hangisi gelir?", "secenekler": ["{{washed}}", "{{wash}}"], "dogru": 0, "ipucu": "Fiil makineden geçti mi, ona bak."}},
        {"baslik": "Torba nereye gider?", "sahne": SOR, "adimlar": [
            {"s": "{{This bag is recycled.}} Bu temiz torba geri dönüştürülür.", "ac": ["s-ol"], "vurgu": ["temiz"], "isaret": "temiz"},
            {"s": "Bu torba ise kirli: {{This bag isn't recycled.}} Yani, geri dönüştürülmez.", "ac": ["kirli", "n-bag", "n-isnt", "n-re"], "isaret": "kirli"},
            {"s": "Kirli torbalar çoksa {{aren't}} deriz: {{These bags aren't recycled.}}", "kapa": ["s-ol", "n-bag", "n-isnt", "n-re"], "ac": ["cok", "s-cok"], "vurgu": ["m-n"], "isaret": "m-n"},
            {"s": "Soru sormak için {{is}} öne atlıyor: {{Is this bag recycled?}}", "kapa": ["s-cok", "cok", "kirli"], "ac": ["q-bag", "q-re", "q-is"], "yol": {"n": "q-is", "p": ["y-is"]}, "vurgu": ["q-is"], "isaret": "q-is"},
            {"s": "Kısa cevap verelim: {{Yes, it is.}} Ya da: {{No, it isn't.}}", "ac": ["cevap"], "vurgu": ["cevap"], "isaret": "cevap"},
            {"s": "Akılda kalsın: Fiilin biçimi bu cümlelerin hepsinde aynı kaldı.", "kapa": ["q-bag", "q-re", "q-is", "cevap"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3],
         "ara": {"sonra": 1, "soru": "“-mez” anlamını hangi parça veriyor? Dokun.", "hedef": "n-isnt", "dokun": ["n-bag", "n-isnt", "n-re"]},
         "sor": {"soru": "“Şişeler yıkanır mı?” diye soracaksın. Hangisi doğru?", "secenekler": ["{{Are the bottles washed?}}", "{{Do the bottles washed?}}"], "dogru": 0, "ipucu": "Düz cümleyi kur: Şişeler yıkanır. Oradaki yardımcı kelimeyi düşün."}},
    ],
    "kartlar": {
        "passive": {"bolum": 0, "kadar": 4, "vurgu": ["c-pas"], "klip": [1, 5]},
        "is / are": {"bolum": 1, "kadar": 3, "vurgu": ["a-is", "b-are"], "klip": [1, 3]},
        "past participle": {"bolum": 2, "kadar": 3, "vurgu": ["c1"], "klip": [0, 3]},
        "irregular": {"bolum": 2, "kadar": 5, "vurgu": ["c3"], "klip": [3, 5]},
        "isn't / aren't": {"bolum": 3, "kadar": 2, "vurgu": ["n-isnt"], "klip": [1, 3]},
        "questions": {"bolum": 3, "kadar": 4, "vurgu": ["q-is"], "klip": [3, 5]},
    },
}
