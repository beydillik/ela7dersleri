# Teknoloji ve Tasarım 2. dönem u7k2 — Enerji Dönüşümü ve Korunumu · İzle verisi (31 Aralık 2026)
# Kaynak: MEB Öğretmen Kılavuzu 2021 s. 138 (baraj zinciri, korunum), 141 (pil, bitki), 153–154 (dönüşüm örnekleri). "Altı birim" sayma için temsilîdir, gerçek oran değildir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_enerji.py")).items() if not k.startswith("__")})
akis = lambda d, renk="#d9f0ff", kal=5: f"<path class='iz-akis' d='{d}' stroke='{renk}' stroke-width='{kal}' fill='none' stroke-linecap='round'/>"

BAR = sahne("Barajdan eve enerji", g("su", "<path d='M0,92 H104 V262 H0 Z' fill='#3f8fd6'/>" + dalga(0, 104, 94) + koy(simsek("#fff3b0"), 46, 150, .01), gizli=False)
    + g("baraj", f"<path d='M104,78 H126 L156,262 H104 Z' fill='#aeb6c8' stroke='{KOYU}' stroke-width='2'/><path d='M104,110 H131 M104,146 H137 M104,182 H143' stroke='#8790a6' stroke-width='2'/>", gizli=False)
    + g("bekle", "".join(ok(x, 128, x, 162, SARI, 4) for x in (30, 62)))
    + g("boru", f"<path d='M96,206 H150 Q176,206 186,224' stroke='#5c677d' stroke-width='26' fill='none'/><path d='M96,206 H150 Q176,206 186,224' stroke='#24305a' stroke-width='19' fill='none'/>", gizli=False)
    + g("akan", "<path d='M96,206 H150 Q176,206 188,228' stroke='#3f8fd6' stroke-width='17' fill='none'/>" + akis("M96,206 H150 Q176,206 186,224") + "<path d='M176,268 Q230,258 262,268' stroke='#3f8fd6' stroke-width='12' fill='none' stroke-linecap='round'/>")
    + g("turbin", koy("<circle r='31' fill='#24305a' stroke='#c9d3f2' stroke-width='3'/>" + cark(25, False), 204, 234), gizli=False) + g("donen", koy("<circle r='31' fill='#24305a' stroke='#c9d3f2' stroke-width='3'/>" + cark(25), 204, 234))
    + g("jen", "<path d='M204,204 V166' stroke='#c9d3f2' stroke-width='7'/>" + koy(jenerator(), 204, 146, 1.1), gizli=False)
    + g("tel", f"<path d='M204,124 V98 Q256,96 322,132' stroke='#1b2340' stroke-width='3' fill='none'/>" + "<path class='iz-akis' d='M204,124 V98 Q256,96 322,132' stroke='#ffd166' stroke-width='5' fill='none'/>") + g("ev", koy(evcik(84, True), 322, 236, 1.15))
    + lbl("e-tur", 254, 262, ["türbin"], 14, SARI) + lbl("e-jen", 258, 152, ["jeneratör"], 14, SARI, anc="start") + lbl("y-pot", 52, 122, ["potansiyel"], 13, "#fff") + bant("SUYUN UZUN YOLCULUĞU"), yer=262, gok="#7fb8e6")

FEN_ = (g("govde", f"<rect x='56' y='118' width='190' height='84' rx='14' fill='#5c6f94' stroke='{KOYU}' stroke-width='2.5'/><path d='M246,112 L292,92 V228 L246,208 Z' fill='#7d8bb0' stroke='{KOYU}' stroke-width='2.5'/><rect x='72' y='132' width='160' height='56' rx='8' fill='#24305a'/>", gizli=False))
PIL = sahne("Fenerin içinde ne var?", g("isikk", "<path d='M292,92 L400,44 V276 L292,228 Z' fill='#ffe58a' fill-opacity='.55'/>") + FEN_
    + g("pil", koy(pil(), 126, 160, 1.55) + "<rect x='74' y='130' width='106' height='60' fill='#fff' fill-opacity='0'/>", gizli=False, tik=True)
    + g("akim", "<path d='M178,160 H262' stroke='#ffd166' stroke-width='6' stroke-dasharray='3 6' class='iz-akis' fill='none'/>")
    + g("ampul", f"<circle cx='276' cy='160' r='19' fill='#9aa4b8' stroke='{KOYU}' stroke-width='2'/><path d='M268,164 l5,-8 l5,8 l5,-8' stroke='#e39a1b' stroke-width='2.4' fill='none'/><rect x='250' y='130' width='44' height='60' fill='#fff' fill-opacity='0'/>", gizli=False, tik=True)
    + g("dugme", f"<rect x='140' y='100' width='44' height='19' rx='8' fill='#e0565b' stroke='{KOYU}' stroke-width='2'/><rect x='130' y='84' width='64' height='34' fill='#fff' fill-opacity='0'/>", gizli=False, tik=True)
    + g("yanik", f"<circle cx='276' cy='160' r='19' fill='#fff3b0' stroke='{KOYU}' stroke-width='2' pointer-events='none'/><path d='M268,164 l5,-8 l5,8 l5,-8' stroke='#e39a1b' stroke-width='2.4' fill='none' pointer-events='none'/>")
    + g("isi", koy(isicizgi(), 276, 74, 1.1)) + lbl("e-kim", 126, 228, ["kimyasal enerji"], 15, SARI) + lbl("e-elk", 214, 72, ["elektrik"], 15, SARI)
    + "<g id='tel' class='iz-gizli'><rect y='24' width='400' height='276' fill='#34588f'/>" + koy(telefon(f"<rect x='-7' y='-32' width='14' height='18' rx='2' fill='#fff' stroke='{KOYU}'/><rect x='-5.5' y='-27' width='11' height='12' fill='#2f9e6e'/>"), 156, 236, 3.4) + koy(simsek(), 262, 152, 2) + ok(238, 152, 208, 152, SARI, 6) + "</g>"
    + bant("FENERİN İÇİNDE NE VAR?"), yer=300, gok="#22335f")

BES = sahne("Kahvaltıdan harekete", g("masa", "<rect x='16' y='214' width='136' height='12' rx='3' fill='#a9743f'/><path d='M30,226 V276 M138,226 V276' stroke='#8a5a2e' stroke-width='8'/>", gizli=False) + g("tabak", koy(tabak(), 84, 204, 1.15), gizli=False)
    + g("parca", "".join(koy(simsek(), x, y, .75) for x, y in ((56, 142), (84, 126), (112, 142))) + ok(140, 150, 186, 150, SARI, 5)) + g("kosan", koy(kosan(), 252, 272, 1.7))
    + g("hiz", "<path d='M160,196 H196 M152,218 H190 M160,240 H198' stroke='#fff' stroke-width='5' stroke-linecap='round'/>") + g("top", f"<circle cx='330' cy='262' r='13' fill='#fff' stroke='{KOYU}' stroke-width='2'/><path d='M330,254 l7,5 l-3,8 h-8 l-3,-8 Z' fill='{KOYU}'/>", gizli=False) + g("isi", koy(isicizgi(), 246, 112, 1.1) + koy(isicizgi(), 304, 118, 1.1))
    + "<g id='tarla' class='iz-gizli'><rect y='24' width='400' height='276' fill='#7fb8e6'/><rect y='232' width='400' height='68' fill='#b98a4a'/>" + koy(gunes(24), 66, 84) + "".join(ok(100 + 26 * i, 104 - 8 * i, 146 + 46 * i, 150 - 18 * i, "#fff3b0", 5) for i in range(3)) + "".join(koy(musir(), x, 246, 1.5) for x in (170, 236, 302)) + "</g>"
    + bant("KOŞMA GÜCÜMÜZ"), gok="#7fb8e6")

top_ = lambda x, y, renk: f"<circle cx='{x}' cy='{y}' r='13' fill='{renk}' stroke='{KOYU}' stroke-width='2'/>"
KOR = sahne("Enerji kaybolur mu?", g("giren", "".join(top_(42 + 32 * (i % 3), 146 + 32 * (i // 3), SARI) for i in range(6)) + "<rect x='26' y='128' width='96' height='66' fill='#fff' fill-opacity='0'/>") + ok(130, 162, 160, 162, "#fff", 5)
    + koy(ampul(), 202, 214, 2.4) + g("yanan", "<g fill='none' stroke='#fff3b0' stroke-width='5' stroke-linecap='round'><path d='M202,102 V86 M162,118 L150,106 M242,118 L254,106'/></g>")
    + g("isik", ok(248, 136, 272, 116, "#fff", 4) + "".join(top_(294 + 32 * i, 100, "#fffbe0") for i in range(2)) + "<rect x='278' y='82' width='66' height='36' fill='#fff' fill-opacity='0'/>")
    + g("isi", ok(248, 178, 272, 196, "#fff", 4) + "".join(top_(294 + 32 * (i % 2) , 190 + 32 * (i // 2), "#ff7b54") for i in range(4)) + "<rect x='278' y='172' width='66' height='68' fill='#fff' fill-opacity='0'/>")
    + lbl("e-gir", 74, 222, ["6 elektrik"], 16, SARI) + lbl("e-isik", 310, 74, ["2 ışık"], 16, SARI) + lbl("e-isi", 310, 260, ["4 ısı"], 16, SARI) + lbl("y-top", 200, 278, ["2 + 4 = 6"], 24, SARI)
    + bant("ENERJİ KAYBOLUR MU?"), yer=300, gok="#34588f")

IZLE = {
    "baslik": "Enerji nasıl tür değiştirir?",
    "hap": [{"i": 1, "c": "Barajda su türbini döndürür, jeneratör {elektrik|kömür} üretir."}, {"i": 4, "c": "Enerji {yok olmaz|yok olur}, toplam miktarı aynı kalır."}],
    "bolumler": [
        {"baslik": "Suyun uzun yolculuğu", "sahne": BAR, "adimlar": [
            {"s": "Barajın arkasında su, yüksekte bekler. Bu suda potansiyel enerji birikir.", "ac": ["bekle", "y-pot"], "vurgu": ["bekle"], "isaret": "su"},
            {"s": "Kapak açılınca su hızla aşağı akar. Artık hareket enerjisi vardır.", "kapa": ["bekle", "y-pot"], "ac": ["akan"], "vurgu": ["akan"], "isaret": "akan"},
            {"s": "Akan su türbini döndürür. Türbin de jeneratörü çalıştırır.", "ac": ["donen", "e-tur"], "vurgu": ["donen"], "isaret": "turbin"},
            {"s": "Jeneratör, hareketi elektrik enerjisine çevirir.", "ac": ["e-jen"], "vurgu": ["jen"], "isaret": "jen"},
            {"s": "Elektrik tellerle evimize gelir. Lambada ışığa, fırında ısıya dönüşür.", "kapa": ["e-jen", "e-tur"], "ac": ["tel", "ev"], "vurgu": ["ev"], "isaret": "ev"},
            {"s": "Saç kurutma makinesinde ise hem ısıya hem harekete dönüşür.", "vurgu": ["ev"], "isaret": "ev"},
            {"s": "Akılda kalsın: Enerji, yol boyunca tür değiştirir.", "isaret": "t-bas"}],
         "ozet": [0, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Suyun döndürdüğü parça hangisi? Dokun.", "hedef": "turbin", "dokun": ["turbin", "jen", "baraj"], "es": {"donen": "turbin"}, "gizle": ["donen"]},
         "sor": {"soru": "Saç kurutma makinesi elektriği nelere çevirir?", "secenekler": ["Kimyasal enerjiye", "Isıya ve harekete"], "dogru": 1, "ipucu": "Makineden çıkan hava nasıldır?"}},
        {"baslik": "Fenerin içinde ne var?", "sahne": PIL, "adimlar": [
            {"s": "El fenerinin içine bakalım. Pilde kimyasal enerji saklanır.", "ac": ["e-kim"], "vurgu": ["pil"], "isaret": "pil"},
            {"s": "Düğmeye basınca kimyasal enerji, elektrik enerjisine dönüşür.", "ac": ["akim", "e-elk"], "vurgu": ["akim"], "isaret": "dugme"},
            {"s": "Ampul de elektriği ışığa çevirir. Bir bölümü ısı olur.", "ac": ["isikk", "yanik", "isi"], "vurgu": ["ampul"], "isaret": "ampul"},
            {"s": "Telefonun bataryası da böyledir. Şarj edince enerji yeniden depolanır.", "ac": ["tel"], "vurgu": ["tel"], "isaret": "tel"},
            {"s": "Akılda kalsın: Enerji saklanabilir, gerektiğinde kullanılır.", "kapa": ["tel", "e-kim", "e-elk", "akim", "isikk", "yanik", "isi"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "sor": {"soru": "Fener kapalıyken enerji nerede bekler? Dokun.", "hedef": "pil", "ad": "Pil", "ipucu": "Kimyasal enerjiden söz eden cümleyi hatırla."}},
        {"baslik": "Koşma gücümüz", "sahne": BES, "adimlar": [
            {"s": "Kahvaltıda yediğimiz besinlerde kimyasal enerji vardır.", "vurgu": ["tabak"], "isaret": "tabak"},
            {"s": "Vücudumuz besinleri parçalar, içlerindeki enerjiyi alır.", "ac": ["parca"], "vurgu": ["parca"], "isaret": "parca"},
            {"s": "Kaslarımız bu enerjiyle çalışır. Koşarken enerji harekete dönüşür.", "ac": ["kosan", "hiz"], "vurgu": ["kosan"], "isaret": "kosan"},
            {"s": "Bir bölümü de ısıya dönüşür. Koşunca bu yüzden ısınırız.", "ac": ["isi"], "vurgu": ["isi"], "isaret": "isi"},
            {"s": "Peki besindeki enerji nereden gelir? Bitkiler, güneş ışığını kimyasal enerjiye çevirir.", "ac": ["tarla"], "vurgu": ["tarla"], "isaret": "tarla"},
            {"s": "Akılda kalsın: Her hareketimizin arkasında bir enerji dönüşümü vardır.", "kapa": ["tarla"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Koşan çocuk enerjisini nereden aldı? Dokun.", "hedef": "tabak", "dokun": ["tabak", "top", "kosan"], "gizle": ["parca"]},
         "sor": {"soru": "Ekmekteki enerji en başta nereden gelir?", "secenekler": ["Güneşten", "Fırından"], "dogru": 0, "ipucu": "Bitkilerden söz eden cümleyi hatırla."}},
        {"baslik": "Enerji kaybolur mu?", "sahne": KOR, "adimlar": [
            {"s": "Bir ampul düşünelim. İçine altı birim elektrik enerjisi girsin.", "ac": ["giren", "e-gir"], "vurgu": ["giren"], "isaret": "giren"},
            {"s": "Ampul yanar. Enerjinin iki birimi ışık olur.", "ac": ["yanan", "isik", "e-isik"], "vurgu": ["isik"], "isaret": "isik"},
            {"s": "Kalan dört birim ısı olur. Ampul bu yüzden ısınır.", "ac": ["isi", "e-isi"], "vurgu": ["isi"], "isaret": "isi"},
            {"s": "Hepsini toplayalım. İki, dört daha, yine altı!", "ac": ["y-top"], "vurgu": ["y-top"], "isaret": "y-top"},
            {"s": "Enerji yoktan var olmaz, var olan da yok olmaz. Buna enerjinin korunumu denir.", "vurgu": ["giren"], "isaret": "giren"},
            {"s": "Akılda kalsın: Toplam enerji hep aynı kalır.", "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Ampulü ısıtan bölüm hangisi? Dokun.", "hedef": "isi", "dokun": ["isi", "isik", "giren"]},
         "sor": {"soru": "Radyo çaldı. Harcadığı elektrik enerjisi ne oldu?", "secenekler": ["Yok olup gitti", "Sese ve ısıya dönüştü"], "dogru": 1, "ipucu": "Enerjinin korunumundan söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Enerji Dönüşümü": {"bolum": 0, "kadar": 6, "vurgu": ["ev"], "klip": [3, 6]},
        "Barajdan Eve": {"bolum": 0, "kadar": 4, "vurgu": ["donen"], "klip": [1, 4]},
        "Pildeki Enerji": {"bolum": 1, "kadar": 2, "vurgu": ["pil"], "klip": [0, 2]},
        "Besinden Harekete": {"bolum": 2, "kadar": 4, "vurgu": ["kosan"], "klip": [1, 4]},
        "Enerjinin Korunumu": {"bolum": 3, "kadar": 4, "vurgu": ["y-top"], "klip": [2, 5]},
    },
}
