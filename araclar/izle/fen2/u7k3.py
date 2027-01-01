# Fen u7k3 — Su Kaynakları ve Atık Su · İzle verisi (2. kitap s. 144–149; 1 Ocak 2027)
# Kaynak: yüzde 97,5 tuzlu, yüzde 2,5 tatlı; tatlı suyun yüzde 69'u buzullar ve buz dağları, 30'u yer altı, 1'i yüzey suyu s. 146; arıtma ve enerji s. 148; evsel, endüstriyel, tarımsal atık su ve kullanılmış yağ s. 148–149; tişört döngüsü s. 149.
# Kovadaki 2,5'lik ve şeritteki 1'lik parçalar görünsün diye biraz büyük çizildi. Tesisin içi temsilîdir; kitapta arıtma basamakları anlatılmaz, anlatımda da söylenmez.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_canli.py")).items() if not k.startswith("__")})
bas = lambda s: T(200, 30, s, 17, SARI)
TUZ, TAT, KIRLI = "#2f6fb4", "#8fe0ff", "#8a7a4a"
dalga = lambda x1, x2, y, r="#fff": f"<path d='M{x1},{y}" + "".join(f" q{(x2 - x1) / 12:.1f},-7 {(x2 - x1) / 6:.1f},0" for _ in range(6)) + f"' stroke='{r}' stroke-opacity='.5' stroke-width='2.5' fill='none'/>"
dml = lambda x, y, k=1, r=TAT: koy(f"<path d='M0 -16 Q13 2 10 9 Q5 17 0 17 Q-5 17 -10 9 Q-13 2 0 -16Z' fill='{r}' stroke='{KOYU}' stroke-width='1.3'/><path d='M-4 6 Q-3 11 1 12' stroke='#fff' stroke-width='2' fill='none'/>", x, y, k)

S1 = svg("Dünya'daki suyun tuzlu ve tatlı kısmı", bas("DÜNYA'DAKİ BÜTÜN SU")
    + g("dunya", f"<circle cx='200' cy='160' r='88' fill='{TUZ}' stroke='#7d9bff' stroke-width='3'/><path d='M140,110 Q168,84 196,100 Q200,126 178,134 Q176,160 156,166 Q132,150 140,110 Z M220,96 Q262,104 276,142 Q256,168 232,150 Q214,126 220,96 Z M196,186 Q232,178 238,206 Q222,236 200,232 Q184,210 196,186 Z' fill='#4fae6a'/>")
    + g("kova", f"<path d='M62,66 H238 L222,270 H78 Z' fill='#16203f' stroke='{SOLUK}' stroke-width='4'/>") + g("tuzlu", f"<path d='M65.5,92 H234.5 L220.5,268 H79.5 Z' fill='{TUZ}'/>" + dalga(66, 234, 94) + T(150, 196, "tuzlu su", 22)) + g("tatli", f"<path d='M64.6,80 H235.4 L234.5,92 H65.5 Z' fill='{TAT}'/>")
    + g("l-97", T(262, 176, "yüzde 97,5", 18, "#fff", "start") + T(262, 200, "okyanus, deniz", 15, SOLUK, "start")) + g("l-2", T(262, 84, "yüzde 2,5", 18, TAT, "start") + T(262, 106, "tatlı su", 15, SOLUK, "start") + ok(258, 84, 242, 86, TAT, 4)))

seg = lambda id_, x, w, r, ic: g(id_, f"<rect x='{x}' y='92' width='{w}' height='66' fill='{r}' stroke='{KOYU}' stroke-width='2'/>" + ic, True, True)
S2 = svg("Tatlı suyun parçaları", bas("TATLI SU NEREDE?")
    + g("serit", f"<rect x='24' y='92' width='352' height='66' fill='{TAT}' stroke='{KOYU}' stroke-width='2'/>" + T(200, 132, "bütün tatlı su", 20, KOYU))
    + seg("buz", 24, 226, "#dff4ff", f"<path d='M44,156 L66,112 L82,134 L104,104 L132,156 Z' fill='#fff' stroke='#8cc4ff' stroke-width='2'/>" + T(188, 122, "buzullar", 17, KOYU) + T(188, 143, "yüzde 69", 15, KOYU)) + seg("yer", 250, 102, "#a9825a", T(301, 122, "yer altı", 17) + T(301, 143, "yüzde 30", 15)) + seg("yuz", 352, 24, "#3fa0e8", "")
    + g("l-yuz", ok(364, 190, 364, 164, MAVI, 4) + T(376, 210, "yüzey suyu: yüzde 1", 16, MAVI, "end"))
    + g("kilit", f"<rect x='96' y='190' width='34' height='28' rx='5' fill='{KIR}'/><path d='M102,190 V180 a11,11 0 0 1 22,0 V190' stroke='{KIR}' stroke-width='5' fill='none'/>" + T(113, 240, "donmuş", 16, KIR))
    + g("kul", f"<path d='M180,288 Q230,236 290,258 T386,246 V288 Z' fill='#3f8a55'/><path d='M236,288 Q250,262 282,268 T384,262' stroke='#3fa0e8' stroke-width='11' fill='none' stroke-linecap='round'/>" + T(266, 232, "nehir ve göller", 16, YES)))

kutu = lambda id_, x, ic, s: g(id_, f"<rect x='{x}' y='52' width='112' height='100' rx='14' fill='#2a3a70' stroke='#7d9bff' stroke-width='2'/>" + ic + T(x + 56, 144, s, 15, "#fff"), False, True)
EV = f"<path d='M-26,24 V-4 L0,-26 L26,-4 V24 Z' fill='#f4ecd4' stroke='{KOYU}' stroke-width='1.6'/><path d='M-32,-2 L0,-30 L32,-2' stroke='#c0563a' stroke-width='6' fill='none'/><rect x='-7' y='4' width='14' height='20' fill='#8a5a2e'/>"
FAB = f"<path d='M-34,24 V-6 L-16,-18 V-6 L2,-18 V-6 H34 V24 Z' fill='#9aa4b8' stroke='{KOYU}' stroke-width='1.6'/><rect x='18' y='-32' width='10' height='27' fill='#b8434e' stroke='{KOYU}'/><rect x='-24' y='6' width='10' height='9' fill='#ffd166'/><rect x='-4' y='6' width='10' height='9' fill='#ffd166'/>"
TAR = "<path d='M-40,24 L-26,-10 H26 L40,24 Z' fill='#8a6238'/>" + "".join(f"<path d='M{x},24 L{x * .62:.0f},-8' stroke='#5d4022' stroke-width='3'/>" for x in (-24, 0, 24)) + "".join(f"<path d='M{x},{y} v-12 m0,5 q-7,-1 -8,-8 m8,8 q7,-1 8,-8' stroke='#7be07a' stroke-width='3' fill='none'/>" for x, y in ((-18, 6), (0, 6), (18, 6), (-9, 20), (9, 20)))
bor = lambda id_, x: g(id_, f"<path class='iz-akis' d='M{x},156 V214' stroke='{KIRLI}' stroke-width='9' fill='none'/>")
S3 = svg("Ev, fabrika ve tarladan çıkan atık su", bas("SU NEREDE KİRLENİYOR?")
    + g("nehir", "<path d='M0,222 Q100,206 200,222 T400,218 V268 Q300,284 200,268 T0,270 Z' fill='#3fa0e8'/>", False) + g("kirnehir", f"<path d='M0,222 Q100,206 200,222 T400,218 V268 Q300,284 200,268 T0,270 Z' fill='{KIRLI}'/>")
    + bor("b-ev", 72) + bor("b-fab", 200) + bor("b-tar", 328) + kutu("k-ev", 16, koy(EV, 72, 100), "ev") + kutu("k-fab", 144, koy(FAB, 200, 102), "fabrika") + kutu("k-tar", 272, koy(TAR, 328, 100), "tarla")
    + g("l-ev", T(40, 194, "evsel", 16, SARI)) + g("l-fab", T(146, 194, "endüstriyel", 16, SARI)) + g("l-tar", T(284, 194, "tarımsal", 16, SARI))
    + g("yag", f"<rect y='40' width='400' height='260' fill='{KOYU}'/><path d='M40,130 H168 V146 Q168,196 104,196 Q40,196 40,146 Z' fill='#dfe6f5'/><path d='M104,196 V238' stroke='{SOLUK}' stroke-width='12'/><path d='M150,130 V96 Q150,82 132,82 H118 V96' stroke='{SOLUK}' stroke-width='9' fill='none'/>" + f"<path d='M52,92 L156,184 M156,92 L52,184' stroke='{KIR}' stroke-width='9' stroke-linecap='round'/>" + T(104, 268, "lavaboya değil", 17, KIR)
        + f"<path d='M262,110 H330 V212 Q330,222 320,222 H272 Q262,222 262,212 Z' fill='#fff' fill-opacity='.18' stroke='{SOLUK}' stroke-width='3'/><path d='M264,150 H328 V212 Q328,220 320,220 H272 Q264,220 264,212 Z' fill='#e0a93a'/><rect x='270' y='94' width='52' height='16' rx='4' fill='#57c46a'/>" + T(296, 246, "biriktir,", 17, YES) + T(296, 268, "toplama merkezine ver", 17, YES)))

TES = f"<rect x='134' y='112' width='132' height='96' rx='12' fill='#5a7bb0' stroke='#c9d3f2' stroke-width='3'/><path d='M134,112 L200,78 L266,112 Z' fill='#7d9bff' stroke='#c9d3f2' stroke-width='3'/>" + T(200, 148, "su arıtma", 16) + T(200, 168, "tesisi", 16)
S4 = svg("Kirli su arıtma tesisine girip temiz çıkıyor", bas("SU YENİDEN TEMİZ")
    + g("fab", koy(FAB, 56, 92, 1.15) + T(56, 142, "fabrika", 15, SOLUK), False) + g("tis", koy(f"<path d='M-14,-16 L-30,-6 L-22,8 L-15,4 V24 H15 V4 L22,8 L30,-6 L14,-16 Q0,-6 -14,-16 Z' fill='#ff8f7d' stroke='{KOYU}' stroke-width='1.5'/>", 118, 66, .8))
    + g("tes", TES, False) + g("nehir", "<path d='M290,232 Q330,216 400,228 V276 Q340,284 290,270 Q270,252 290,232 Z' fill='#3fa0e8'/>" + T(362, 258, "nehir", 15), False)
    + "<path id='y-gir' d='M56,178 H176' fill='none' stroke='none'/><path id='y-cik' d='M226,186 H320 V240' fill='none' stroke='none'/>"
    + f"<g id='kirli' class='iz-gizli' transform='translate(56 178)'>{dml(0, 0, 1.25, KIRLI)}</g><g id='temiz' class='iz-gizli' transform='translate(226 186)'>{dml(0, 0, 1.25)}</g>"
    + g("cop", "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{KIRLI}'/>" for x, y, r in ((180, 240, 6), (198, 246, 8), (216, 239, 5))) + ok(198, 212, 198, 230, KIRLI, 4) + T(198, 274, "ayrılan kirleticiler", 15, SOLUK))
    + g("ener", koy("<path d='M6,-26 L-14,4 H-2 L-7,26 L15,-7 H3 Z' fill='#ffd166' stroke='#1b2340' stroke-width='1.5'/>", 306, 84, 1.1) + ok(288, 96, 268, 112, SARI, 4) + T(332, 90, "enerji", 16, SARI, "start")))

IZLE = {
    "baslik": "Bir damla suyun yolculuğu",
    "hap": [{"i": 1, "c": "Tatlı suyun en büyük kısmı {buzullardadır|göllerdedir}."}, {"i": 4, "c": "Kullanılmış yağ lavaboya dökülmez, {toplama merkezine|çöp kamyonuna} verilir."}],
    "bolumler": [
        {"baslik": "Dünya'daki bütün su", "sahne": S1, "bas": {"ac": ["dunya"]}, "adimlar": [
            {"s": "Dünya'ya uzaktan bakınca büyük kısmı mavi görünür. Su çok gibi durur.", "vurgu": ["dunya"], "isaret": "dunya"},
            {"s": "Bütün bu suyu bir kovaya doldurduğumuzu düşünelim.", "kapa": ["dunya"], "ac": ["kova", "tuzlu", "tatli"], "vurgu": ["kova"], "isaret": "kova"},
            {"s": "Kovanın neredeyse tamamı tuzlu su: yüzde 97,5. Bu su okyanuslarda ve denizlerde.", "ac": ["l-97"], "vurgu": ["tuzlu"], "isaret": "l-97"},
            {"s": "Tatlı su ise en üstteki ince şerit kadar: yalnız yüzde 2,5.", "ac": ["l-2"], "vurgu": ["tatli"], "isaret": "l-2"},
            {"s": "Akılda kalsın: Çok su var ama çok tatlı su yok.", "isaret": None}],
         "ozet": [1, 2, 3],
         "sor": {"soru": "Akdeniz'in suyu kovanın hangi kısmındadır?", "secenekler": ["Üstteki ince kısımda", "Alttaki büyük kısımda"], "dogru": 1, "ipucu": "Denizlerden söz eden cümleyi hatırla."}},
        {"baslik": "Tatlı su nerede?", "sahne": S2, "bas": {"ac": ["serit"]}, "adimlar": [
            {"s": "Kovadaki ince şeridi büyüttük. Şimdi yalnız tatlı suya bakıyoruz.", "vurgu": ["serit"], "isaret": "serit"},
            {"s": "En büyük parça buzullar ve buz dağları: yüzde 69.", "kapa": ["serit"], "ac": ["buz"], "vurgu": ["buz"], "isaret": "buz"},
            {"s": "Yüzde 30'u yer altında. Göl ve nehir gibi yüzey suları ise yalnız yüzde 1.", "ac": ["yer", "yuz", "l-yuz"], "vurgu": ["yer", "yuz"], "isaret": "l-yuz"},
            {"s": "Buzullardaki su kilitli gibidir. Onu kolayca kullanamayız.", "kapa": ["l-yuz"], "ac": ["kilit"], "vurgu": ["kilit"], "isaret": "kilit"},
            {"s": "Kullandığımız suyun çoğu nehir ve göllerden gelir. Daha azı yer altından.", "ac": ["kul"], "vurgu": ["kul"], "isaret": "kul"},
            {"s": "Akılda kalsın: En büyük parça, en çok kullandığımız parça değildir.", "kapa": ["kilit", "kul"], "isaret": None}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Derin bir kuyu kazınca hangi parçaya ulaşırız? Dokun.", "hedef": "yer", "dokun": ["buz", "yer"], "gizle": ["l-yuz"]},
         "sor": {"soru": "Buzullardaki suyu neden kolayca kullanamayız?", "secenekler": ["Donmuş olduğu için", "Tuzlu olduğu için"], "dogru": 0, "ipucu": "Kilit resmini hatırla. Buzullar kovanın hangi kısmındaydı?"}},
        {"baslik": "Su nerede kirleniyor?", "sahne": S3, "adimlar": [
            {"s": "Evde bulaşık, çamaşır ve banyo suyu kirlenir. Buna evsel atık su denir.", "ac": ["b-ev", "l-ev"], "vurgu": ["k-ev"], "isaret": "k-ev"},
            {"s": "Fabrikalarda suya kimyasal maddeler karışır. Bu, endüstriyel atık su.", "ac": ["b-fab", "l-fab"], "vurgu": ["k-fab"], "isaret": "k-fab"},
            {"s": "Tarlalardan suya ilaç ve suni gübre karışır. Bu da tarımsal atık su.", "ac": ["b-tar", "l-tar"], "vurgu": ["k-tar"], "isaret": "k-tar"},
            {"s": "Temizlenmezse nehirler kirlenir, canlılar zarar görür. Atık suyun çoğu evlerden gelir.", "ac": ["kirnehir"], "vurgu": ["kirnehir"], "isaret": "kirnehir"},
            {"s": "Kızartma yağını lavaboya dökme. Biriktir ve atık yağ toplama merkezine ver.", "ac": ["yag"], "isaret": None},
            {"s": "Akılda kalsın: Kullandığımız su yok olmaz, kirlenip bir yere akar.", "kapa": ["yag", "l-ev", "l-fab", "l-tar"], "isaret": None}],
         "ozet": [0, 1, 2, 4],
         "ara": {"sonra": 3, "soru": "En çok atık su nereden geliyor? Dokun.", "hedef": "k-ev", "dokun": ["k-ev", "k-fab", "k-tar"]},
         "sor": {"soru": "Bitkilere atılan gübre hangisinden suya karışır? Dokun.", "hedef": "k-tar", "ad": "Tarla", "ipucu": "Gübre ne işe yarar? Nerede kullanıldığını düşün."}},
        {"baslik": "Su yeniden temiz", "sahne": S4, "adimlar": [
            {"s": "Bu fabrikada tişört yapılıyor. Bu sırada su kirleniyor.", "ac": ["tis", "kirli"], "vurgu": ["kirli"], "isaret": "fab"},
            {"s": "Kirli su önce su arıtma tesisine gider.", "yol": {"n": "kirli", "p": ["y-gir"]}, "vurgu": ["tes"], "isaret": None},
            {"s": "Tesiste kirleticiler sudan ayrılır.", "kapa": ["kirli"], "ac": ["cop"], "vurgu": ["cop"], "isaret": "cop"},
            {"s": "Temizlenen su yeniden doğaya döner, su kaynaklarını besler.", "ac": ["temiz"], "yol": {"n": "temiz", "p": ["y-cik"]}, "vurgu": ["nehir"], "isaret": None},
            {"s": "Ama tesis çalışırken enerji harcar. Az su kirletirsek enerjiden de tasarruf ederiz.", "ac": ["ener"], "vurgu": ["ener"], "isaret": "ener"},
            {"s": "Akılda kalsın: Su bir döngü içinde dolaşır. Ne kadar az kirletirsek o kadar iyi.", "kapa": ["ener", "cop"], "isaret": None}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Hangisi arıtma tesisinin işini azaltır?", "secenekler": ["Balkonu her gün hortumla yıkamak", "Kısa süre duş almak"], "dogru": 1, "ipucu": "Hangisinde daha az su kirlenir?"}},
    ],
    "kartlar": {
        "Tuzlu ve Tatlı Su": {"bolum": 0, "kadar": 4, "vurgu": ["tatli"], "klip": [1, 4]},
        "Buzullar": {"bolum": 1, "kadar": 2, "vurgu": ["buz"], "klip": [0, 4]},
        "Kullanılabilir Su": {"bolum": 1, "kadar": 5, "vurgu": ["kul"], "klip": [2, 5]},
        "Atık Su": {"bolum": 2, "kadar": 1, "vurgu": ["k-ev"], "klip": [0, 4]},
        "Fabrika ve Tarla Suyu": {"bolum": 2, "kadar": 3, "vurgu": ["k-fab", "k-tar"], "klip": [1, 4]},
        "Kullanılmış Yağ": {"bolum": 2, "kadar": 5, "vurgu": ["yag"], "klip": [3, 5]},
        "Su Arıtma Tesisi": {"bolum": 3, "kadar": 4, "vurgu": ["tes"], "klip": [0, 5]},
    },
}
