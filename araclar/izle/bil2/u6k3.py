# Teknoloji ve Tasarım 2. dönem u6k3 — Doğadan Esinlenen Tasarımlar · İzle verisi (31 Aralık 2026)
# Kaynak: MEB Öğretmen Kılavuzu 2021 — pıtrak s. 287, hızlı tren s. 288, geko s. 289–290, köpek balığı derisi s. 292–293. Ayrıntı kaynaklar/bil2/unite6.md.
# Basitleştirme: "mikroskobik kıl (seta)" → "gözle görülemeyecek kadar küçük kıl"; büyütülmüş çizimler temsilî, ölçeksizdir. Mayo örneği ve sayısal başarımlar alınmadı. Nilüfer yaprağı yalnız kartta.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_doga.py")).items() if not k.startswith("__")})

buyuk = lambda x, y, r, ic, zemin="#cfe6ff": f"<circle cx='{x}' cy='{y}' r='{r}' fill='{zemin}' stroke='{SARI}' stroke-width='6'/>" + ic
tuy = lambda x, y, u=34: f"<path d='M{x},{y} q-6,{-u / 2:.0f} 2,{-u}' stroke='#a8703f' stroke-width='5' fill='none' stroke-linecap='round'/>"
halka = lambda x: f"<path d='M{x - 9},0 V-9 a9,11 0 0 1 18,0 V0' fill='none' stroke='#ff9fb2' stroke-width='4'/>"
kanca = lambda x: f"<path d='M{x},0 V20 q0,11 9,9 q7,-3 4,-10' fill='none' stroke='#9fd8ff' stroke-width='4' stroke-linecap='round'/>"

PIT = sahne("Pıtraktan cırt cırta", koy(agac(), 352, 226, 1.1) + g("bitki", koy(pitrakbitki(), 50, 262, 1.5), gizli=False) + koy(pitrakbitki(), 96, 254, 1.05)
    + g("mucit", kisi(182, 272, "#4f7cff", 2.1)) + g("kopek", koy(kopek(), 262, 272, 1.3))
    + g("takili", koy(pitrak(7), 236, 238) + koy(pitrak(6), 262, 244) + koy(pitrak(6.5), 252, 226) + koy(pitrak(6), 280, 234))
    + "<g id='yakin' class='iz-gizli'><rect y='24' width='400' height='276' fill='#24305a'/>" + koy(mikroskop(), 60, 270, 1.8) + buyuk(222, 158, 112, "")
    + g("tuyler", "".join(tuy(x, 262 - abs(x - 222) * .28, 62) for x in range(156, 292, 15)), gizli=False)
    + g("cengel", koy(kancalar(44, 13, 24, 5), 222, 142), gizli=False) + g("govde", koy(tohum(44), 222, 142), gizli=False) + "</g>"
    + "<g id='bantlar' class='iz-gizli'><rect y='24' width='400' height='276' fill='#24305a'/>" + koy(ayakkabi(), 62, 128, 1.35)
    + g("halkayuz", f"<rect x='124' y='214' width='176' height='20' rx='5' fill='#c2487f' stroke='{KOYU}' stroke-width='1.5'/>" + koy("".join(halka(x) for x in range(-72, 80, 24)), 212, 214), gizli=False)
    + "<path id='y-in' d='M212,112 L212,177' fill='none' stroke='none'/>"
    + nesne("kancayuz", 212, 112, f"<rect x='-88' y='-20' width='176' height='20' rx='5' fill='#2f6fb5' stroke='{KOYU}' stroke-width='1.5'/>" + "".join(kanca(x) for x in range(-78, 80, 24)), gizli=False)
    + lbl("y-kan", 212, 80, ["kancalı yüz"], 16, SARI) + lbl("y-hal", 212, 258, ["halkalı yüz"], 16, SARI) + "</g>" + bant("BİR YÜRÜYÜŞTEN DOĞAN FİKİR"), gok="#7fb8e6")

GEK = sahne("Duvarda yürüyen geko", "<path d='M0,64 H400 M0,104 H400 M0,144 H400 M0,184 H400 M0,224 H400 M50,24 V64 M150,24 V64 M250,24 V64 M350,24 V64 M100,64 V104 M200,64 V104 M300,64 V104 M50,104 V144 M150,104 V144 M250,104 V144 M350,104 V144 M100,144 V184 M200,144 V184 M300,144 V184 M50,184 V224 M150,184 V224 M250,184 V224 M350,184 V224' stroke='#b9a27c' stroke-width='2'/>"
    + "<path id='y-tir' d='M110,214 L110,96' fill='none' stroke='none'/>" + nesne("gez", 110, 214, koy(geko(), 0, 0, .8), gizli=False)
    + g("buyukg", koy(g("ayak", "".join(gekoayak(a, b) for a in (1, -1) for b in (1, -1)), gizli=False, tik=True) + g("kuyruk", gekokuyruk() + "<rect x='-14' y='34' width='48' height='38' fill='#fff' fill-opacity='0'/>", gizli=False, tik=True) + gekogovde() + g("bas", gekobas(), gizli=False, tik=True), 116, 158, 1.75))
    + g("mercek", "<path d='M170,84 L236,74 M168,98 L236,196' stroke='#ffd166' stroke-width='3' stroke-dasharray='6 5'/>" + buyuk(292, 136, 80, "<path d='M226,96 Q292,64 358,96 L364,110 Q292,84 220,110 Z' fill='#a9dc8c'/>"))
    + g("killar", "".join(f"<path d='M{x},{98 - abs(x - 292) * .04 + 8:.0f} v44 m0,0 l-6,12 m6,-12 v14 m0,-14 l6,12' stroke='#3f8a4a' stroke-width='3.4' fill='none' stroke-linecap='round'/>" for x in range(240, 350, 17)))
    + g("yuzey", "<path d='M219,166 H365 Q356,206 316,212 H268 Q228,206 219,166 Z' fill='#d9b98a'/><path d='M219,166 H365' stroke='#8a5a2e' stroke-width='4'/>")
    + "<g id='bantlar' class='iz-gizli'><rect y='24' width='400' height='276' fill='#24305a'/>" + koy(bilimci(True), 60, 272, 2.3)
    + g("rulo_", f"<circle cx='190' cy='150' r='44' fill='#8fe0b0' stroke='{KOYU}' stroke-width='2'/><circle cx='190' cy='150' r='20' fill='#24305a' stroke='{KOYU}' stroke-width='2'/><path d='M190,194 H316 V182 H214' fill='#8fe0b0' stroke='{KOYU}' stroke-width='1.6'/>" + "".join(f"<path d='M{x},194 v9' stroke='#3f8a4a' stroke-width='2.6'/>" for x in range(198, 316, 9)), gizli=False) + lbl("y-bant", 250, 88, ["yapıştırıcı bant"], 17, SARI) + "</g>"
    + bant("DUVARDA YÜRÜYEN GEKO"), yer=300, gok="#ead7b0")

KOP = sahne("Köpek balığının derisi", dalga(0, 400, 52) + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#9fd8ff' fill-opacity='.7'/>" for x, y, r in ((40, 90, 4), (58, 74, 3), (366, 96, 4), (350, 78, 3), (24, 220, 4)))
    + "<path d='M20,300 Q26,262 18,236 M44,300 Q38,272 48,250' stroke='#3f9a6a' stroke-width='7' fill='none' stroke-linecap='round'/>"
    + g("balik", koy(kbalik() + g("kuyruk", f"<path d='M84,0 L116,-30 L106,2 L118,28 Z' fill='#7f93ad' stroke='{KOYU}' stroke-width='1.4'/>", gizli=False) + g("yuzgec", f"<path d='M-10,-27 L14,-56 L26,-25 Z' fill='#7f93ad' stroke='{KOYU}' stroke-width='1.4'/>", gizli=False) + f"<path d='M-20,14 L-2,42 L10,18 Z' fill='#7f93ad' stroke='{KOYU}' stroke-width='1.4'/>", 102, 142, .82))
    + g("mercek", "<path d='M112,134 L214,118 M112,142 L216,196' stroke='#ffd166' stroke-width='3' stroke-dasharray='6 5'/>" + buyuk(292, 150, 80, koy(deri(4, 5), 294, 150, 1.12), "#6f86a5"))
    + g("akis", "".join(f"<path d='M{x},{y} q14,-8 28,0 t28,0 t28,0' stroke='#bfe6ff' stroke-width='4.5' fill='none' stroke-linecap='round'/>" for x, y in ((250, 122), (240, 152), (252, 182))))
    + "<g id='hasta' class='iz-gizli'><rect y='24' width='400' height='276' fill='#34588f'/><rect y='244' width='400' height='56' fill='#8d99b8'/>"
    + g("kaplama", f"<rect x='128' y='62' width='176' height='76' rx='8' fill='#6f86a5' stroke='{SARI}' stroke-width='4'/>" + koy(deri(6, 3), 218, 101, 1), gizli=False)
    + g("hastane", koy(hastane(), 82, 252, 1.7) + f"<rect x='196' y='196' width='78' height='48' rx='6' fill='#e8eefc' stroke='{KOYU}' stroke-width='2'/><rect x='204' y='203' width='40' height='24' rx='3' fill='#24305a'/><path d='M207,216 h8 l4,-8 l5,14 l4,-6 h12' stroke='#57d68d' stroke-width='2.4' fill='none'/><circle cx='260' cy='210' r='5' fill='#e0565b'/><circle cx='260' cy='226' r='5' fill='#ffd166'/>") + g("okh", ok(216, 142, 232, 188, SARI, 5)) + "</g>" + bant("DERİNİN SIRRI"), yer=252, gok="#1f5f9a", cim="#c9b27c")

tunel = f"<path d='M300,24 H400 V262 H384 V150 Q384,104 342,104 Q300,104 300,150 V262 H284 V60 Q284,24 300,24 Z' fill='#7a8296' stroke='{KOYU}' stroke-width='2'/><path d='M300,262 V150 Q300,104 342,104 Q384,104 384,150 V262 Z' fill='#1b2340'/>"
yray = "<rect y='258' width='400' height='8' fill='#5c677d'/>" + "".join(f"<rect x='{x}' y='266' width='14' height='6' fill='#8a5a2e'/>" for x in range(6, 400, 28))
TRE = sahne("Yalıçapkını ve hızlı tren", yray + g("tunel", tunel, gizli=False)
    + g("eski", koy(vagon(-108) + pencere(-100, 3) + koy(burunkut(), 0, 0) + tekerler((-92, -50, -18)), 262, 258, 1.75))
    + g("gurultu", "".join(f"<path d='M{x},{y} l12,-20 l10,12 l14,-22' stroke='#ff7b54' stroke-width='6' fill='none' stroke-linejoin='round' stroke-linecap='round'/>" for x, y in ((214, 150), (246, 100), (168, 118))) + T(118, 98, "GÜÜM!", 26, "#ff7b54"))
    + g("hava", "".join(ok(x, y, x + 30, y, "#bfe6ff", 5) for x, y in ((302, 140), (310, 168), (302, 196))))
    + "<g id='gol' class='iz-gizli'><rect y='24' width='400' height='276' fill='#9fd3f0'/><rect y='206' width='400' height='94' fill='#2f7fb8'/>" + dalga(0, 400, 208) + "<path d='M0,96 Q70,84 132,100' stroke='#8a5a2e' stroke-width='9' fill='none' stroke-linecap='round'/>"
    + "<path id='y-dal' d='M150,92 L262,190' fill='none' stroke='none'/>" + nesne("dalan", 150, 92, koy(f"<g transform='rotate(41)'>{yalicapkini()}</g>", 0, 0, .8)) + "</g>"
    + g("muh", kisi(66, 270, "#2f9e6e", 2.3) + koy(f"<rect x='-11' y='-5' width='10' height='14' rx='3' fill='{KOYU}' stroke='#c9d3f2'/><rect x='1' y='-5' width='10' height='14' rx='3' fill='{KOYU}' stroke='#c9d3f2'/>", 66, 196, 1.3) + koy(balon("#fff", T(0, -15, "?", 20, "#1d6fa3")), 116, 186, 1.35))
    + "<g id='kusb' class='iz-gizli'><rect y='24' width='400' height='276' fill='#9fd3f0'/>" + koy(g("kuyrukk", ykkuyruk(), gizli=False) + ykgovde() + g("kanat", ykkanat(), gizli=False) + g("gaga", ykgaga() + "<rect x='26' y='-12' width='48' height='30' fill='#fff' fill-opacity='0'/>", gizli=False), 178, 158, 2.1) + "</g>"
    + "<g id='yeni' class='iz-gizli'><rect y='24' width='400' height='276' fill='#34588f'/><rect y='232' width='400' height='68' fill='#3f7a55'/>" + yray + koy(yalicapkini(), 200, 92, 1.15) + g("bagla", "<path d='M282,100 L316,196' stroke='#ffd166' stroke-width='3' stroke-dasharray='6 5'/>")
    + koy(g("vagonlar", vagon(-128, 96) + pencere(-122, 4), gizli=False, tik=True) + g("burun", burunsivri(), gizli=False, tik=True) + g("teker", tekerler((-114, -92, -70, -48, -14, 8)) + "<rect x='-124' y='-9' width='144' height='14' fill='#fff' fill-opacity='0'/>", gizli=False, tik=True), 212, 258, 1.6) + "</g>"
    + g("iyi", koy(ampul(), 62, 98, 1.2) + tikli(82, 92, 10) + T(62, 124, "az elektrik", 14) + koy(ses(), 334, 82, 1.1) + "<path d='M316,102 L354,64' stroke='#ff7b54' stroke-width='5' stroke-linecap='round'/>" + T(334, 124, "daha sessiz", 14))
    + bant("GÜRÜLTÜYÜ ÇÖZEN KUŞ"), yer=262, gok="#7fb8e6")

IZLE = {
    "baslik": "Doğa, tasarımcılara nasıl fikir verdi?",
    "hap": [{"i": 0, "c": "Pıtrağın {çengeli|yaprağı}, cırt cırtın kancasına fikir verdi."}, {"i": 3, "c": "Hızlı trenin burnu yalıçapkınının {gagasına|kanadına} benzer."}],
    "bolumler": [
        {"baslik": "Bir yürüyüşten doğan fikir", "sahne": PIT, "adimlar": [
            {"s": "Bir mucit, köpeğiyle yürüyüşten eve dönüyordu.", "ac": ["mucit", "kopek"], "vurgu": ["mucit"], "isaret": "mucit"},
            {"s": "Köpeğin tüylerine pıtrak tohumları takılmıştı. Tohumlar kolay kolay çıkmıyordu.", "ac": ["takili"], "vurgu": ["takili"], "isaret": "takili"},
            {"s": "Mucit merak etti ve tohuma mikroskopla baktı.", "ac": ["yakin"], "vurgu": ["govde"], "isaret": "govde"},
            {"s": "Tohumun her yanı minicik çengellerle doluydu. Çengeller tüylere tutunuyordu.", "vurgu": ["cengel"], "isaret": "cengel"},
            {"s": "Mucit bunu taklit etti. Bandın bir yüzüne kancalar, öbür yüzüne halkalar yaptı.", "kapa": ["yakin"], "ac": ["bantlar", "y-kan", "y-hal"], "vurgu": ["kancayuz"], "isaret": "kancayuz"},
            {"s": "İki yüz birleşince kancalar halkalara takılır. Çekince ayrılır. İşte cırt cırt!", "yol": {"n": "kancayuz", "p": ["y-in"]}, "isaret": None},
            {"s": "Akılda kalsın: Merak edip incelemek, yeni bir fikir doğurabilir.", "kapa": ["y-kan", "y-hal"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Tohumu tüye tutturan neresi? Dokun.", "hedef": "cengel", "dokun": ["cengel", "govde"]},
         "sor": {"soru": "Hangisi cırt cırt gibi tutunur?", "secenekler": ["Duvara yapışan sakız", "Kazağın ilmeğine takılan olta iğnesi"], "dogru": 1, "ipucu": "Kancalardan ve halkalardan söz eden cümleyi hatırla."}},
        {"baslik": "Duvarda yürüyen geko", "sahne": GEK, "adimlar": [
            {"s": "Geko, küçük bir kertenkeledir. Düz duvara tırmanır, tavanda bile yürür.", "yol": {"n": "gez", "p": ["y-tir"]}, "isaret": None},
            {"s": "Peki neden düşmez? Ayağının altına çok yakından bakalım.", "kapa": ["gez"], "ac": ["buyukg", "mercek"], "vurgu": ["mercek"], "isaret": "mercek"},
            {"s": "Orada, gözle görülemeyecek kadar küçük, sayısız kıl vardır.", "ac": ["killar"], "vurgu": ["killar"], "isaret": "killar"},
            {"s": "Bu kıllar yüzeye sıkıca tutunur.", "ac": ["yuzey"], "vurgu": ["killar"], "isaret": "yuzey"},
            {"s": "Araştırmacılar bu kılları örnek aldı. Güçlü bir yapıştırıcı bant geliştirdi.", "ac": ["bantlar", "y-bant"], "vurgu": ["rulo_"], "isaret": "rulo_"},
            {"s": "Akılda kalsın: Küçücük bir ayrıntı, büyük bir güç sağlayabilir.", "kapa": ["bantlar", "y-bant", "mercek", "killar", "yuzey"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "sor": {"soru": "Yapıştırıcı banda gekonun neresi fikir verdi? Dokun.", "hedef": "ayak", "ad": "Gekonun ayağı", "ipucu": "Gekonun neden düşmediğini anlatan cümleleri hatırla."}},
        {"baslik": "Derinin sırrı", "sahne": KOP, "adimlar": [
            {"s": "Köpek balığı suda hızla yüzer. Derisine çok yakından bakalım.", "ac": ["balik", "mercek"], "vurgu": ["mercek"], "isaret": "mercek"},
            {"s": "Derisi, diş gibi minik çıkıntılarla kaplıdır. Çıkıntılar düzgün sıralanmıştır.", "vurgu": ["mercek"], "isaret": "mercek"},
            {"s": "Bu düzen sayesinde su kolayca akıp gider. Bakteriler de burada kolay barınamaz.", "ac": ["akis"], "vurgu": ["akis"], "isaret": "akis"},
            {"s": "Araştırmacılar bu deriyi taklit eden bir yüzey kaplaması tasarladı.", "kapa": ["akis"], "ac": ["hasta"], "vurgu": ["kaplama"], "isaret": "kaplama"},
            {"s": "Kaplama, hastanelerde ve tıbbi cihazlarda kullanılır.", "ac": ["hastane", "okh"], "vurgu": ["hastane"], "isaret": "hastane"},
            {"s": "Akılda kalsın: Bir canlının derisi bile tasarımcıya fikir verir.", "kapa": ["hasta", "hastane", "okh"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Suyu kolayca akıtan düzen nerede? Dokun.", "hedef": "mercek", "dokun": ["mercek", "kuyruk", "yuzgec"], "gizle": ["akis"], "yanlis": "Derinin yakından görünüşüne bak."},
         "sor": {"soru": "Bu kaplama en çok hangi işe yarar?", "secenekler": ["Yüzeyi temiz tutmaya", "Yüzeyi ısıtmaya"], "dogru": 0, "ipucu": "Bakteriden söz eden cümleyi hatırla."}},
        {"baslik": "Gürültüyü çözen kuş", "sahne": TRE, "adimlar": [
            {"s": "Hızlı bir tren, tünelden geçerken çok büyük bir gürültü çıkarıyordu.", "ac": ["eski", "gurultu"], "vurgu": ["gurultu"], "isaret": "gurultu"},
            {"s": "Çünkü tünelde hava basıncı birden değişiyordu.", "ac": ["hava"], "vurgu": ["hava"], "isaret": "hava"},
            {"s": "Trenin mühendisi kuşları gözlemlemeyi severdi. “Doğa bunu nasıl çözer?” diye düşündü.", "kapa": ["gurultu", "hava", "eski"], "ac": ["muh"], "vurgu": ["muh"], "isaret": "muh"},
            {"s": "Aklına yalıçapkını geldi. Bu kuş suya dalarken neredeyse hiç su sıçratmaz.", "kapa": ["muh"], "ac": ["gol", "dalan"], "yol": {"n": "dalan", "p": ["y-dal"]}, "isaret": None},
            {"s": "Gagasının ucu incedir, başına doğru kalınlaşır. Suya yumuşakça girer.", "kapa": ["gol", "dalan"], "ac": ["kusb"], "vurgu": ["gaga"], "isaret": "gaga"},
            {"s": "Mühendis, trenin burnunu bu gagaya benzetip yeniden tasarladı.", "kapa": ["kusb"], "ac": ["yeni", "bagla"], "vurgu": ["yeni"], "isaret": "burun"},
            {"s": "Tren artık daha sessiz. Üstelik daha az elektrik harcıyor.", "ac": ["iyi"], "vurgu": ["iyi"], "isaret": "iyi"},
            {"s": "Akılda kalsın: Bir sorunun çözümü doğada olabilir.", "kapa": ["bagla"], "isaret": "t-bas"}],
         "ozet": [0, 3, 4, 6],
         "ara": {"sonra": 4, "soru": "Kuşun suya ilk giren yeri hangisi? Dokun.", "hedef": "gaga", "dokun": ["gaga", "kanat", "kuyrukk"]},
         "sor": {"soru": "Trenin hangi parçası kuşa benzetildi? Dokun.", "hedef": "burun", "ad": "Trenin burnu", "ipucu": "Kuşun suya yumuşakça giren yerini hatırla."}},
    ],
    "kartlar": {
        "Pıtrak ve Cırt Cırt": {"bolum": 0, "kadar": 5, "vurgu": ["kancayuz"], "klip": [3, 6]},
        "Geko ve Güçlü Bant": {"bolum": 1, "kadar": 4, "vurgu": ["killar"], "klip": [2, 5]},
        "Köpek Balığı ve Temiz Yüzey": {"bolum": 2, "kadar": 2, "vurgu": ["mercek"], "klip": [1, 5]},
        "Yalıçapkını ve Hızlı Tren": {"bolum": 3, "kadar": 6, "vurgu": ["burun"], "klip": [3, 7]},
    },
    "karesiz": ["Nilüfer ve Kendini Temizleyen Yüzey"],
}
