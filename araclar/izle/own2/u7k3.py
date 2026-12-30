# Own It 2. dönem u7k3 — Past perfect · İzle verisi (SB s. 85, WB s. 58, 100). Havai fişek cümlesi SB s. 85'ten, pizza cümlesi WB s. 58'den; öteki cümleler bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_senlik.py")).items() if not k.startswith("__")})
ONCE, SONRA, GRI = "#b8661a", "#3b6fc4", "#5c6a8c"
grup = lambda id_, *ic: g(id_, "".join(ic), tik=True)
def sat(y, *k, ara=8, boy=17): return satir(y, *k, ara=ara, boy=boy, gizli=False)

PARK = sahne("Park ve havai fişekler", "".join(f"<circle cx='{x}' cy='{y}' r='1.6' fill='#fff'/>" for x, y in ((30, 150), (120, 138), (210, 156), (300, 140), (376, 160))) + koy(yaprakli(1.2), 44, 244) + koy(yaprakli(1), 352, 240)
    + g("fisek", koy(fisek(34), 130, 176) + koy(fisek(28, "#8fd0ff", "#57d68d"), 210, 160) + koy(fisek(30, "#ff9f5a", "#c86bd6"), 288, 182), gizli=False)
    + g("duman", koy(bulut("#7b8296"), 140, 176, .6) + koy(bulut("#7b8296"), 270, 172, .7)) + g("aile", koy(kisi(0, 0, "#7a5ce0", 1.5), 184, 286) + koy(kisi(0, 0, "#2f7a5a", 1.9), 224, 288))
    + g("got", kel("a-got", 200, 58, "When we got to the park,", 230, SONRA, gizli=False)) + g("had", kel("a-had", 200, 102, "the fireworks had finished", 246, ONCE, gizli=False))
    + numara("n1", 348, 102, 1, ONCE) + numara("n2", 348, 58, 2, SONRA) + bant("PARKTA GECE"), yer=244, gok="#1d2a55")

KEK = sahne("Kek nereye gitti?", "<rect width='400' height='300' fill='#4a5f8c'/><rect y='256' width='400' height='44' fill='#8a6a4a'/>" + koy(masa(130), 110, 278) + koy(tabak(), 110, 228, .9)
    + g("kek", koy(kek(), 110, 226, 1.1), gizli=False) + g("kirinti", "".join(f"<circle cx='{x}' cy='{y}' r='2.6' fill='#c98f4a'/>" for x, y in ((92, 224), (104, 227), (118, 223), (128, 227))))
    + g("kedi", koy(kedi(), 224, 280, 1.15), gizli=False) + g("uyku", koy(kedi(uyku=True), 230, 284, 1.25) + T(212, 236, "z", 18, SARI) + T(226, 222, "z", 24, SARI)) + g("anne", koy(kisi(0, 0, "#c0563a", 2.1), 334, 286))
    + satir(62, ("b-cat", "The cat", 80, GRI), ("b-had", "had", 56, ONCE), ("b-eat", "eaten", 72, YESIL), ("b-cake", "the cake", 88, GRI), ara=18)
    + g("uclu", kel("u1", 84, 118, "I had", 84, ONCE, gizli=False) + kel("u2", 200, 118, "she had", 100, ONCE, gizli=False) + kel("u3", 318, 118, "they had", 104, ONCE, gizli=False)) + bant("MUTFAK"), yer=256)

KAPI = sahne("Ali konser kapısında", "<rect y='250' width='400' height='50' fill='#5c6a8c'/>" + g("kapi", f"<rect x='262' y='136' width='120' height='116' fill='#7a5ce0' {ST}/><rect x='300' y='178' width='44' height='74' fill='{KOYU}'/>" + T(322, 162, "KONSER", 18) + koy(notam(), 282, 214) + koy(notam(), 366, 214), gizli=False)
    + g("ali", koy(kisi(0, 0, "#e08a3a", 1.9), 222, 284), gizli=False) + dusunce("dun", 22, 130, 148, 94, T(96, 152, "DÜN", 15, "#7a5ce0") + koy(bilet(), 96, 186, 1.35) + koy(carpi(22), 96, 186), ((180, 214, 8), (196, 226, 5)))
    + kel("c-son", 200, 56, "Ali couldn't go in", 170, SONRA) + kel("c-ned", 200, 100, "because he hadn't bought a ticket", 288, ONCE, boy=16) + bant("KONSER KAPISI"), yer=250)

IKIS = sahne("Kerem'in iki işi", "<rect width='400' height='300' fill='#34466f'/>" + g("k-tel", f"<rect x='46' y='152' width='130' height='124' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + koy(telefon(), 111, 258, 1.6), tik=True) + g("k-piz", "<rect x='224' y='152' width='130' height='124' rx='14' fill='#46527e' stroke='#fff' stroke-width='2.5'/>" + koy(pizza(1.8), 289, 214), tik=True)
    + g("d-cum", kel("d-aft", 200, 58, "After he had phoned his mum,", 262, ONCE, gizli=False) + kel("d-ord", 200, 102, "he ordered a pizza", 180, SONRA, gizli=False)) + numara("n1", 58, 160, 1, ONCE) + numara("n2", 236, 160, 2, SONRA)
    + "<path id='y-had' d='M182,102 Q110,136 86,62' fill='none' stroke='none'/>" + kel("q-he", 146, 62, "he", 48, GRI) + kel("q-ph", 266, 62, "phoned his mum ?", 168, YESIL) + g("q-had", "<rect x='-28' y='-17' width='56' height='34' rx='10' fill='#b8661a' stroke='#fff' stroke-width='2'/>" + T(0, 6, "Had", 18)).replace("<g id='q-had'", "<g id='q-had' transform='translate(182 102)'")
    + grup("cevap", "<rect x='48' y='106' width='304' height='34' rx='10' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(200, 129, "Yes, he had.   /   No, he hadn't.", 17, SARI)) + bant("KEREM'İN AKŞAMI"), yer=300)

IZLE = {
    "baslik": "Önce ne olmuştu?",
    "hap": [{"i": 0, "c": "{{past perfect}}: geçmişte daha {önce|sonra} olan olay."}, {"i": 2, "c": "Olumsuzu {{hadn't}}: {yapmamıştı|yapmıştı}."}],
    "bolumler": [
        {"baslik": "Parka geç kaldık", "sahne": PARK, "adimlar": [
            {"s": "Parkta havai fişekler patlıyor. Gökyüzü rengârenk!", "vurgu": ["fisek"], "isaret": "fisek"},
            {"s": "Gösteri bitti. Gökyüzü yeniden karanlık.", "kapa": ["fisek"], "ac": ["duman"], "isaret": "duman"},
            {"s": "Selin ve babası parka şimdi vardı. Ama geç kaldılar.", "ac": ["aile"], "vurgu": ["aile"], "isaret": "aile"},
            {"s": "{{When we got to the park, the fireworks had finished.}} Parka vardığımızda havai fişekler bitmişti.", "ac": ["got", "had"], "isaret": "a-got"},
            {"s": "İkisi de geçmişte oldu. Daha önce olanı {{had}} ile söyledik: {{had finished}}.", "ac": ["n1", "n2"], "vurgu": ["a-had"], "isaret": "a-had"},
            {"s": "Bu biçimin adı {{past perfect}}. Türkçede “bitmişti, gitmişti” gibi.", "vurgu": ["a-had"], "isaret": "a-had"},
            {"s": "Akılda kalsın: Önce hangi olay oldu? Hep bunu sor.", "kapa": ["got", "had", "n1", "n2"], "isaret": "t-bas"}],
         "ozet": [2, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Hangi olay daha önce oldu? Dokun.", "hedef": "a-had", "dokun": ["a-got", "a-had"]},
         "sor": {"soru": "{{When Ece arrived, the film had started.}} Ece geldiğinde film ne durumdaydı?", "secenekler": ["Başlamıştı", "Daha başlamamıştı"], "dogru": 0, "ipucu": "{{had}} hangi olayın yanında? O olay daha önce oldu."}},
        {"baslik": "Kek nereye gitti?", "sahne": KEK, "adimlar": [
            {"s": "Masada güzel bir kek var. Kedi de ona bakıyor.", "vurgu": ["kek"], "isaret": "kek"},
            {"s": "Kedi keki yedi, sonra da uyudu.", "kapa": ["kek", "kedi"], "ac": ["kirinti", "uyku"], "isaret": "uyku"},
            {"s": "Anne eve geldi. Kek yok! {{The cat had eaten the cake.}} Kedi keki yemişti.", "ac": ["anne", "b-cat", "b-had", "b-eat", "b-cake"], "isaret": "anne"},
            {"s": "Kalıpta iki parça var. Önce {{had}}, sonra {{past participle}} gelir.", "isaret": "b-cat"},
            {"s": "{{had}} herkes için aynıdır: {{I had, she had, they had}}.", "ac": ["uclu"], "vurgu": ["b-had"], "isaret": "u2"},
            {"s": "Kısaca da söyleriz: {{I'd eaten, she'd eaten, they'd eaten}}.", "vurgu": ["uclu"], "isaret": "u1"},
            {"s": "Akılda kalsın: {{had}} varsa yanına fiilin üçüncü biçimi gerekir.", "kapa": ["b-cat", "b-had", "b-eat", "b-cake", "uclu"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Kalıbın ikinci parçası hangi kutuda? Dokun.", "hedef": "b-eat", "dokun": ["b-cat", "b-had", "b-eat"]},
         "sor": {"soru": "{{They had ____ a big castle on the beach.}} Boşluğa hangisi gelir?", "secenekler": ["{{build}}", "{{built}}"], "dogru": 1, "ipucu": "Kalıbın ikinci parçasını düşün. Fiil yalın mı kalıyordu?"}},
        {"baslik": "Ali neden giremedi?", "sahne": KAPI, "adimlar": [
            {"s": "Ali konser kapısında bekliyor. Ama içeri giremedi. Neden?", "vurgu": ["ali"], "isaret": "ali"},
            {"s": "Düne bakalım. Ali dün bilet almamış.", "ac": ["dun"], "vurgu": ["dun"], "isaret": "dun"},
            {"s": "{{Ali couldn't go in because he hadn't bought a ticket.}} Bilet almadığı için içeri giremedi.", "ac": ["c-son", "c-ned"], "isaret": "kapi"},
            {"s": "{{because}} bize nedeni verir. Neden dün oldu, yani daha önce.", "vurgu": ["c-ned"], "isaret": "c-ned"},
            {"s": "Olumsuz cümlede {{hadn't}} deriz: {{he hadn't bought}}, almamıştı.", "vurgu": ["c-ned"], "isaret": "c-ned"},
            {"s": "Akılda kalsın: Sonuç geçmişteyse nedeni ondan da önce olmuş olabilir.", "kapa": ["c-son", "c-ned", "dun"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Cümlenin hangi parçası sonucu anlatıyor? Dokun.", "hedef": "c-son", "dokun": ["c-son", "c-ned"]},
         "sor": {"soru": "{{Mert was very hungry because he ____ breakfast.}} Boşluğa hangisi gelir?", "secenekler": ["{{hadn't had}}", "{{had had}}"], "dogru": 0, "ipucu": "Mert sabah bir şey yemiş olsaydı aç olur muydu?"}},
        {"baslik": "Kerem'in iki işi", "sahne": IKIS, "adimlar": [
            {"s": "Kerem dün akşam iki iş yaptı: annesini aradı ve pizza söyledi.", "ac": ["k-tel", "k-piz"], "isaret": "k-tel"},
            {"s": "{{After he had phoned his mum, he ordered a pizza.}} Annesini aradıktan sonra pizza söyledi.", "ac": ["d-cum"], "isaret": "d-ord"},
            {"s": "{{After}} kelimesinin yanındaki iş daha önce oldu. {{had}} da onun yanında duruyor.", "ac": ["n1", "n2"], "vurgu": ["d-aft"], "isaret": "d-aft"},
            {"s": "Soru sormak için {{had}} öne atlar: {{Had he phoned his mum?}} Annesini aramış mıydı?", "kapa": ["d-cum"], "ac": ["q-he", "q-ph", "q-had"], "yol": {"n": "q-had", "p": ["y-had"]}, "vurgu": ["q-had"], "isaret": "q-had"},
            {"s": "Kısa cevap verelim: {{Yes, he had.}} Ya da: {{No, he hadn't.}}", "ac": ["cevap"], "vurgu": ["cevap"], "isaret": "cevap"},
            {"s": "Akılda kalsın: Cümledeki sıra ile olayların sırası farklı olabilir.", "kapa": ["q-he", "q-ph", "q-had", "cevap"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3],
         "ara": {"sonra": 1, "soru": "Kerem ilk önce hangisini yaptı? Dokun.", "hedef": "k-tel", "dokun": ["k-tel", "k-piz"]},
         "sor": {"soru": "“Tren kalkmış mıydı?” diye soracaksın. Hangisi doğru?", "secenekler": ["{{Did the train had left?}}", "{{Had the train left?}}"], "dogru": 1, "ipucu": "Düz cümleyi kur: Tren kalkmıştı. Sonra yardımcı kelimeyi başa al."}},
    ],
    "kartlar": {
        "past perfect": {"bolum": 0, "kadar": 5, "vurgu": ["a-had"], "klip": [2, 6]},
        "had + past participle": {"bolum": 1, "kadar": 5, "vurgu": ["b-had", "b-eat"], "klip": [2, 6]},
        "hadn't": {"bolum": 2, "kadar": 5, "vurgu": ["c-ned"], "klip": [2, 5]},
        "Had …?": {"bolum": 3, "kadar": 4, "vurgu": ["q-had"], "klip": [3, 5]},
        "because": {"bolum": 2, "kadar": 4, "vurgu": ["c-ned"], "klip": [0, 4]},
        "after / before": {"bolum": 3, "kadar": 3, "vurgu": ["d-aft"], "klip": [0, 3]},
    },
}
