# Own It 2. dönem u6k1 — Making things 1 · İzle verisi (SB s. 71, 123 · WB s. 48, 54; 1 Ocak 2027). Cümleler konu kartlarındaki kitap cümlelerinden; kısa emir cümleleri bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_mutfak.py")).items() if not k.startswith("__")})
MUT = "<rect width='400' height='300' fill='#3b4a78'/><rect y='252' width='400' height='48' fill='#8a5a2e'/><rect y='246' width='400' height='10' fill='#a9743f'/>"
fincan2 = lambda sivi: f"<path d='M-34,-52 H34 L28,0 H-28 Z' fill='#fff' {ST}/><path d='M34,-44 q26,4 -3,30' stroke='#fff' stroke-width='7' fill='none'/><ellipse cy='-52' rx='34' ry='8' fill='{sivi}' {ST}/>"
buzdolabi = f"<rect x='-52' y='-156' width='104' height='156' rx='10' fill='#dfe8f7' {ST}/><rect x='-44' y='-148' width='88' height='140' rx='6' fill='#5a7bb0'/><path d='M-44,-82 H44 M-44,-40 H44' stroke='#dfe8f7' stroke-width='4'/>"

KAY = sahne("Kaynayan su ve fincan", MUT + g("ocak", koy(alev(), 92, 250, 1.3), gizli=False) + g("soguk", koy(tencere(), 92, 228, 1.3), gizli=False) + g("tenc", koy(tencere(kabarcik=True), 92, 228, 1.3) + koy(buhar(), 88, 176, 1.1), tik=True)
    + g("fin", koy(fincan2("#e8eefc"), 302, 248), gizli=False, tik=True) + g("dolu", koy(fincan2("#7cc7ff"), 302, 248)) + g("sur", f"<g transform='translate(238 176) rotate(52)'>{surahi()}</g><path d='M282,160 Q300,164 302,194' stroke='#7cc7ff' stroke-width='7' fill='none' stroke-linecap='round'/>", tik=True)
    + serit("t-1", 62, "boil = kaynamak, kaynatmak", 19, w=310) + serit("t-2", 62, "Water boils at 100 °C.", 20, w=260) + serit("t-3", 62, "pour = dökmek, boşaltmak", 19, w=290) + serit("t-4", 62, "Pour the hot water into the cup.", 18, w=320) + bant("KAYNAT VE DÖK"), yer=300)

seker = koy("<rect x='-8' y='-8' width='16' height='16' rx='2' fill='#fff' stroke='#9fb0d8' stroke-width='2'/><rect x='12' y='-2' width='16' height='16' rx='2' fill='#fff' stroke='#9fb0d8' stroke-width='2' transform='rotate(18 20 6)'/>", 0, 0)
KAT = sahne("Çay fincanına şeker eklemek ve karıştırmak", MUT + g("fin", koy(fincan2("#c0703a"), 200, 248, 1.5), gizli=False, tik=True) + "<path id='y-sek' d='M192,104 V172' fill='none' stroke='none'/>" + f"<g id='seker' data-tik='1' transform='translate(192 104)'>{seker}</g>" + g("ort", koy(f"<path d='M-34,-52 H34 L28,0 H-28 Z' fill='#fff'/><ellipse cy='-52' rx='34' ry='8' fill='#c0703a' {ST}/>", 200, 248, 1.5))
    + g("kas", f"<g class='iz-sik'><g transform='rotate(24 214 168)'>{koy(kasik(), 214, 176, 1.5)}</g></g><path d='M172,166 Q200,180 226,168' stroke='#ffd9b0' stroke-width='4' fill='none' stroke-linecap='round'/>", tik=True)
    + serit("t-1", 62, "add = eklemek", 20, w=200) + serit("t-2", 62, "Add sugar.", 20, w=170) + serit("t-3", 62, "stir = karıştırmak", 20, w=230) + serit("t-4", 62, "Take a spoon and stir it.", 19, w=270) + bant("EKLE VE KARIŞTIR"), yer=300)

ORT = sahne("Bardağın üstünü kâğıtla örtmek", MUT + g("bar", koy(bardak("#ffb35a", .75), 130, 248, 2.2), gizli=False, tik=True) + "<path id='y-kag' d='M130,112 V160' fill='none' stroke='none'/>" + f"<g id='kag' data-tik='1' transform='translate(130 112)'><path d='M-42,0 H42 L36,16 H-36 Z' fill='#fff' {ST}/><path d='M-30,8 H30' stroke='#c9d3f2' stroke-width='2'/></g>"
    + g("dol", koy(buzdolabi, 312, 250) + koy(kar(8), 344, 118), tik=True) + g("ici", koy(bardak("#ffb35a", .75), 312, 209, .85) + koy("<path d='M-42,0 H42 L36,16 H-36 Z' fill='#fff'/>", 312, 175, .36))
    + serit("t-1", 62, "cover = üstünü örtmek", 20, w=260) + serit("t-2", 62, "Cover the glass with paper.", 19, w=300) + serit("t-3", 62, "Put it in the fridge overnight.", 19, w=320) + bant("BARDAK VE KÂĞIT"), yer=300)

kalip = lambda ic: f"<path d='M-46,-70 H46 V-6 Q46,0 40,0 H-40 Q-46,0 -46,-6 Z' fill='#cfe9ff' fill-opacity='.3' stroke='#e8eefc' stroke-width='3'/>{ic}"
DON = sahne("Meyve suyu donuyor", MUT + g("derin", "<rect x='104' y='104' width='192' height='148' rx='12' fill='#2a4f8a' stroke='#dfe8f7' stroke-width='6'/>") + g("kalip", koy(kalip("<path d='M-42,-54 q21,-8 42,0 t42,0 V-5 H-42 Z' fill='#ff7a9a'/>"), 200, 244, 1.25), gizli=False)
    + g("karlar", "".join(koy(kar(r), x, y) for x, y, r in ((130, 130, 10), (270, 126, 11), (128, 190, 8), (276, 186, 9)))) + g("buz", koy(kalip("<rect x='-42' y='-62' width='84' height='57' rx='4' fill='#ffb3c7'/><path d='M-30,-50 l12,14 M4,-52 l10,16 M24,-30 l-10,12' stroke='#fff' stroke-width='3' stroke-linecap='round'/>"), 200, 244, 1.25))
    + g("lol", koy(lolly(), 158, 236, 1.7) + koy(lolly("#ffb35a"), 242, 236, 1.7)) + serit("t-1", 62, "freeze = donmak, dondurmak", 19, w=320) + serit("t-2", 62, "We waited for the liquid to freeze.", 18, w=340) + bant("KALIPTAKİ MEYVE SUYU"), yer=300)

IZLE = {
    "baslik": "Mutfakta altı hareket",
    "hap": [{"i": 0, "c": "{{add}} eklemek · {{stir}} {karıştırmak|örtmek}."}, {"i": 3, "c": "{{cover}}: {üstünü örtmek|karıştırmak}."}],
    "bolumler": [
        {"baslik": "Kaynat ve dök", "sahne": KAY, "adimlar": [
            {"s": "Ocakta bir tencere su var. Altı açık, su ısınıyor.", "vurgu": ["ocak"], "isaret": "ocak"},
            {"s": "Su fokurdamaya başladı. {{boil}}, kaynamak.", "kapa": ["soguk"], "ac": ["tenc", "t-1"], "vurgu": ["tenc"], "isaret": "tenc"},
            {"s": "{{Water boils at 100 °C.}} Su 100 derecede kaynar.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "Sıcak sudan bir sürahi aldık, fincana boşaltıyoruz. {{pour}}, dökmek.", "kapa": ["t-2"], "ac": ["sur", "dolu", "t-3"], "vurgu": ["sur"], "isaret": "sur"},
            {"s": "{{Pour the hot water into the cup.}} Sıcak suyu fincana dök.", "kapa": ["t-3"], "ac": ["t-4"], "vurgu": ["dolu"], "isaret": "t-4"},
            {"s": "Akılda kalsın: Su önce ısınır, sonra yer değiştirir.", "kapa": ["t-4", "sur"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Kaynayan su nerede? Dokun.", "hedef": "tenc", "dokun": ["tenc", "fin"], "gizle": ["t-2"]},
         "sor": {"soru": "“Sütü bardağa boşalt” diyeceksin. Hangisi doğru?", "secenekler": ["{{Boil the milk.}}", "{{Pour the milk into the glass.}}"], "dogru": 1, "ipucu": "Süt ısınıyor mu, bir kaptan ötekine mi geçiyor?"}},
        {"baslik": "Ekle ve karıştır", "sahne": KAT, "adimlar": [
            {"s": "Çayımız hazır ama şekersiz. Yukarıda iki şeker bekliyor.", "vurgu": ["seker"], "isaret": "seker"},
            {"s": "Şekeri çaya attık. {{add}}, eklemek.", "yol": {"n": "seker", "p": ["y-sek"]}, "ac": ["t-1"], "isaret": "t-1"},
            {"s": "{{Add sugar.}} Şeker ekle. Şeker artık çayın içinde.", "kapa": ["t-1", "seker"], "ac": ["ort", "t-2"], "vurgu": ["fin"], "isaret": "t-2"},
            {"s": "Kaşığı aldık, çayı döndürüyoruz. {{stir}}, karıştırmak.", "kapa": ["t-2"], "ac": ["kas", "t-3"], "vurgu": ["kas"], "isaret": "t-3"},
            {"s": "{{Take a spoon and stir it.}} Bir kaşık al ve çayı karıştır.", "kapa": ["t-3"], "ac": ["t-4"], "isaret": "t-4"},
            {"s": "Akılda kalsın: Birinde içine bir şey girer, ötekinde kaşık döner.", "kapa": ["t-4", "kas"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "ara": {"sonra": 3, "soru": "Karıştırma işini yapan hangisi? Dokun.", "hedef": "kas", "dokun": ["fin", "kas"], "gizle": ["t-3"]},
         "sor": {"soru": "{{The salad needs olive oil. ____ some.}} {{olive oil}}, zeytinyağı. Hangisi gelir?", "secenekler": ["{{Add}}", "{{Stir}}"], "dogru": 0, "ipucu": "Salatada eksik bir şey var. Onunla ne yaparız?"}},
        {"baslik": "Bardak ve kâğıt", "sahne": ORT, "adimlar": [
            {"s": "Bardakta meyve suyu var. Üstü açık kalmasın.", "vurgu": ["bar"], "isaret": "bar"},
            {"s": "Kâğıdı bardağın üstüne koyduk. {{cover}}, üstünü örtmek.", "yol": {"n": "kag", "p": ["y-kag"]}, "ac": ["t-1"], "isaret": "t-1"},
            {"s": "{{Cover the glass with paper.}} Bardağın üstünü kâğıtla ört.", "kapa": ["t-1"], "ac": ["t-2"], "vurgu": ["bar", "kag"], "isaret": "t-2"},
            {"s": "{{Put it in the fridge overnight.}} Bir gece buzdolabında beklet.", "kapa": ["t-2", "bar", "kag"], "ac": ["dol", "ici", "t-3"], "vurgu": ["dol"], "isaret": "dol"},
            {"s": "Akılda kalsın: Üstü açık şeye toz girer. Bu kelimeyi o zaman hatırla.", "kapa": ["t-3"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2],
         "sor": {"soru": "{{Cover the table with a newspaper.}} {{newspaper}}, gazete demek. Ne yapacaksın?", "secenekler": ["Gazeteyi masanın altına koyacaksın.", "Gazeteyi masanın üstüne sereceksin."], "dogru": 1, "ipucu": "Bardağın üstündeki kâğıdı hatırla."}},
        {"baslik": "Kalıptaki meyve suyu", "sahne": DON, "adimlar": [
            {"s": "Kalıpta pembe bir meyve suyu var. Şimdi sıvı, sallanıyor.", "vurgu": ["kalip"], "isaret": "kalip"},
            {"s": "Kalıbı dondurucuya koyduk. İçerisi çok soğuk.", "ac": ["derin", "karlar"], "vurgu": ["karlar"], "isaret": "kalip"},
            {"s": "Meyve suyu sertleşti. {{freeze}}, donmak ya da dondurmak.", "kapa": ["kalip"], "ac": ["buz", "t-1"], "vurgu": ["buz"], "isaret": "buz"},
            {"s": "{{We waited for the liquid to freeze.}} Sıvının donmasını bekledik.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "Akılda kalsın: Kaynamada ısı gerekir, burada tam tersi.", "kapa": ["t-2", "buz", "derin", "karlar"], "ac": ["lol"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2],
         "sor": {"soru": "{{Lakes freeze in winter.}} Göl kışın nasıl olur?", "secenekler": ["Üstü buz olur.", "Suyu fokurdar."], "dogru": 0, "ipucu": "Kalıptaki meyve suyunu hatırla. Dolaptan nasıl çıktı?"}},
    ],
    "kartlar": {
        "boil": {"bolum": 0, "kadar": 2, "vurgu": ["tenc"], "klip": [0, 3]},
        "pour": {"bolum": 0, "kadar": 4, "vurgu": ["sur"], "klip": [3, 5]},
        "add": {"bolum": 1, "kadar": 1, "vurgu": ["seker"], "klip": [0, 3]},
        "stir": {"bolum": 1, "kadar": 4, "vurgu": ["kas"], "klip": [3, 5]},
        "cover": {"bolum": 2, "kadar": 2, "vurgu": ["kag"], "klip": [0, 4]},
        "freeze": {"bolum": 3, "kadar": 3, "vurgu": ["buz"], "klip": [1, 4]},
    },
}
