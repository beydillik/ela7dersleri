# Sosyal 2. dönem u6k1 — Bilim, Teknoloji ve Gelecek · İzle verisi (kitap s. 118–124)
# Kaynak: s. 118 (bilim ve teknoloji tanımları, birbirini tamamlama, uydular), s. 119 (nanobot: iltihaplı yarada deneme, ilaç taşıma; yapay zekâ tanımı ve kullanım alanları), s. 120 (nesnelerin interneti, akıllı kent, sokak lambası, trafik ışığı),
#   s. 123 (beyin sinyalini sese dönüştüren arayüz, yapay zekâ ve eğitim), s. 124 (alzaymır ilacı: erken evrede yavaşlatma; Madrid'de sürücüsüz elektrikli otobüs denemesi).
# Kitap dışı basitleştirme: "nanometre ölçeğinde" → "gözle görülemeyecek kadar küçük"; nanobot, doku ve beyin çizimleri temsilî, ölçeksizdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_bilim.py")).items() if not k.startswith("__")})

EL = sahne("Bilim ve teknoloji", g("merak", koy(kisi(0, 0, "#4f7cff"), 170, 270, 2) + koy(kadin("#c86bd6"), 232, 270, 2) + koy(balon("#fff", koy(soru("#1d6fa3", 24), 0, -21)), 200, 190, 1.5))
    + g("bilim", koy(bilimci(True), 34, 282, 1.6), alan=(10, 210, 48, 78)) + g("teleskop", koy(teleskop(), 92, 282, 1.5), alan=(52, 196, 86, 90)) + g("erlen", koy(erlen(), 160, 282, 1.35), alan=(134, 220, 52, 66))
    + g("bilgi", koy(kitap("#e0565b"), 96, 176, 1.7) + koy(ampul(), 96, 138, 1.25), alan=(62, 82, 70, 98))
    + g("okk", ok(140, 150, 236, 150, SARI, 6)) + g("tekno", koy(makine(), 276, 282, 1.35) + koy(telefon(), 358, 282, 1.5), alan=(226, 200, 160, 86))
    + lbl("y-bilim", 96, 58, ["Bilim"], 17, SARI) + lbl("y-tekno", 304, 58, ["Teknoloji"], 17, SARI)
    + "<g id='gok' class='iz-gizli'><rect width='400' height='300' fill='#1d2a55'/>" + yildizlar(((40, 60, 1.6), (90, 44, 2), (300, 50, 1.6), (360, 80, 2), (140, 90, 1.4), (260, 100, 1.5), (30, 130, 1.5))) + "<path d='M0,262 Q200,206 400,262 V300 H0 Z' fill='#3f7a55'/>"
    + koy(uydu(), 200, 78, 1.35) + kisi(60, 270, "#4f7cff", 1.7) + koy(telefon(), 92, 262, .8) + kisi(340, 270, "#e08a3a", 1.7) + koy(telefon(), 308, 262, .8) + "</g>"
    + "<path id='y-sin1' d='M92,226 L190,96' fill='none' stroke='none'/><path id='y-sin2' d='M190,96 L308,226' fill='none' stroke='none'/>" + nesne("sinyal", 92, 226, koy(balon(SARI, T(0, -17, "Selam!", 13, KOYU)), 0, 14, .85))
    + bant("MERAKTAN ARACA"), gok="#34588f")

DOKU = ("<rect width='400' height='300' fill='#f2b8a0'/><path d='M0,60 Q100,44 200,58 T400,54 M0,280 Q100,264 200,276 T400,272' stroke='#e39c82' stroke-width='5' fill='none'/>"
    + "".join(f"<circle cx='{x}' cy='{y}' r='13' fill='#f7cdb9' stroke='#e39c82' stroke-width='2'/>" for x, y in ((36, 104), (62, 160), (30, 214), (366, 98), (344, 160), (372, 220), (110, 262), (290, 262), (200, 284))))
MIN = sahne("Minik robotlar, akıllı makineler", "<g id='deri'>" + DOKU + "</g>" + g("yara", "<path d='M112,128 Q150,84 212,98 Q284,92 300,146 Q310,206 246,226 Q176,244 126,208 Q88,170 112,128 Z' fill='#c94a4a' stroke='#8f2f35' stroke-width='4'/><path d='M140,142 Q176,112 222,124 Q268,124 274,154 Q276,190 232,200 Q176,212 146,184 Q124,162 140,142 Z' fill='#e27a6a'/>")
    + g("buyuk", "<circle cx='200' cy='160' r='66' fill='#cfe6ff' stroke='#1b2340' stroke-width='5'/>" + koy(nanobot(False), 200, 160, 2.9), alan=(134, 94, 132, 132))
    + "<path id='y-gez' d='M130,150 L180,112 L166,190 L222,212 L214,130 L278,136 L262,200 L200,164' fill='none' stroke='none'/>" + nesne("bot", 130, 150, koy(nanobot(False), 0, 0, 1.15)) + nesne("bot2", 252, 178, koy(nanobot(False), 0, 0, 1.15))
    + g("ilac", koy(kapsul_(), 200, 150, 1.5) + koy(nanobot(False), 200, 192, 1.6) + "<path d='M187,176 L182,162 M213,176 L218,162' stroke='#3d4660' stroke-width='4' stroke-linecap='round'/>")
    + "<g id='yz' class='iz-gizli'><rect width='400' height='300' fill='#34588f'/><rect y='232' width='400' height='68' fill='#3f7a55'/>" + g("robot", koy(robotcuk(), 200, 274, 1.9), gizli=False, alan=(150, 168, 100, 108)) + "</g>"
    + g("veri", "".join(koy(kagit(), x, y, 1.15) for x, y in ((60, 250), (92, 262), (76, 220), (308, 262), (340, 250), (324, 220))))
    + g("yol_", f"<rect x='22' y='44' width='100' height='92' rx='12' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + koy(harita_(), 72, 104, 1.25) + T(72, 127, "yol bulma", 14)) + g("dil", f"<rect x='150' y='44' width='100' height='92' rx='12' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + koy(balon("#9fd8ff", T(0, -16, "Hello", 13, KOYU)), 184, 88, .95) + koy(balon("#8fe0b0", T(0, -16, "Merhaba", 11.5, KOYU), True), 216, 112, .95) + T(200, 127, "çeviri", 14)) + g("asist", f"<rect x='278' y='44' width='100' height='92' rx='12' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + koy(ses(), 326, 82, 1.25) + T(328, 127, "sesli asistan", 14))
    + bant("MİNİK ROBOTLAR, AKILLI MAKİNELER"))

def cih(x, ic): return f"<circle cx='{x}' cy='224' r='36' fill='#24305a' stroke='{SARI}' stroke-width='2.5'/>" + ic
KENT = sahne("Akıllı kent", "<rect y='244' width='400' height='56' fill='#59627c'/><path d='M0,274 H400' stroke='#fff' stroke-width='3' stroke-dasharray='20 14'/>"
    + g("ev", koy(konut(), 34, 246, 1.35), gizli=False) + g("hastane", koy(hastane(), 118, 246, 1.35), gizli=False, tik=True, alan=(74, 160, 88, 88)) + g("otopark", koy(otopark(), 200, 246, 1.25), gizli=False, tik=True, alan=(174, 154, 52, 94))
    + "<g id='gece' class='iz-gizli'><rect width='400' height='300' fill='#0b1230' fill-opacity='.62'/>" + yildizlar(((40, 50, 1.6), (110, 70, 2), (230, 48, 1.8), (350, 60, 2), (180, 90, 1.4))) + "<path d='M320,46 a18,18 0 1 0 12,28 a15,15 0 0 1 -12,-28 Z' fill='#ffe58a'/></g>"
    + g("isik", koy(isik_(), 252, 250, 1.35)) + g("lamba", koy(lamba(), 252, 250, 1.35), gizli=False, tik=True, alan=(240, 126, 60, 126)) + g("trafik", koy(trafik(), 354, 250, 1.4), gizli=False, tik=True, alan=(332, 126, 46, 126))
    + g("araclar", koy(araba("#e0565b"), 40, 294, 1.05) + koy(araba("#4f7cff"), 120, 294, 1.05) + koy(araba("#ffd166"), 200, 294, 1.05) + koy(araba("#2f9e6e"), 280, 294, 1.05))
    + g("saat", koy(saat(21), 162, 78) + tikli(180, 94, 9) + T(162, 122, "zaman", 14)) + g("enerji", koy(ampul(), 232, 100, 1.15) + tikli(248, 94, 9) + T(232, 122, "enerji", 14))
    + "<g id='ag' class='iz-gizli'><rect width='400' height='300' fill='#34588f'/>" + g("bag", "<path d='M180,112 L58,190 M192,114 L152,190 M208,114 L248,190 M220,112 L342,190' stroke='#8fe0b0' stroke-width='4' stroke-dasharray='8 6'/>") + koy(bulut_(), 200, 92, 1.9) + T(200, 98, "genel ağ", 16, KOYU)
    + g("c1", cih(52, koy(telefon(), 52, 246, 1)), gizli=False) + g("c2", cih(150, koy(kolsaat(), 150, 247, 1)), gizli=False) + g("c3", cih(250, koy(araba("#e0565b"), 250, 238, .85)), gizli=False) + g("c4", cih(348, koy(kahvemakine(), 348, 247, .95)), gizli=False) + "</g>"
    + bant("BİRBİRİYLE KONUŞAN CİHAZLAR"), yer=244, gok="#7fb8e6", cim="#5c8a68")

def alan4(id_, i, renk, ic, ad):
    x, y = 8 + 196 * (i % 2), 30 + 134 * (i // 2)
    return g(id_, f"<rect x='{x}' y='{y}' width='188' height='128' rx='12' fill='{renk}' stroke='{KOYU}' stroke-width='2'/>" + ic) + lbl("y-" + id_, x + 94, y + 120, [ad], 15, SARI)
HAB = sahne("Geleceğin haberleri", "".join(f"<rect x='{8 + 196 * i}' y='{30 + 134 * j}' width='188' height='128' rx='12' fill='#24305a' stroke='#5c6aa0' stroke-width='2' stroke-dasharray='8 6'/>" + koy(soru("#7d8bb8", 40), 102 + 196 * i, 94 + 134 * j) for i in (0, 1) for j in (0, 1)) +
    alan4("sinyal", 0, "#4a6bb0", koy(beyin(), 48, 92, 1.1) + ok(86, 78, 114, 78) + koy(ses(), 134, 78, 1) + "<path d='M22,40 l5,8 l5,-8 l5,8 l5,-8 l5,8 l5,-8 l5,8' stroke='#ffd166' stroke-width='2.5' fill='none'/>" + kisi(176, 116, "#c86bd6", 1.05), "iletişim")
    + alan4("sinif", 1, "#3f8a72", koy(ekran(T(0, -25, "A B C", 13, SARI)), 260, 128, 1.25) + koy(robotcuk(), 312, 130, .95) + koy(cocuk(), 358, 132, 1.25), "eğitim")
    + alan4("ilac", 2, "#8a5a9c", koy(asi(), 60, 260, 1.45) + koy(yasli(), 118, 262, 1.3) + koy(kalkan(), 166, 224, .85), "sağlık")
    + alan4("otobus", 3, "#b0703a", "<rect x='206' y='252' width='184' height='10' fill='#59627c'/>" + koy(otobus(), 298, 258, 1.2), "ulaşım")
    + bant("GELECEKTEN HABERLER"), yer=300, gok="#1d2a55")

IZLE = {
    "baslik": "Bilim ve teknoloji hayatımızı nasıl değiştiriyor?",
    "hap": [{"i": 0, "c": "Bilim, yeni {bilgiler|söylentiler} üretir."}, {"i": 5, "c": "Akıllı kent, enerjiyi {verimli|gereksiz} kullanır."}],
    "bolumler": [
        {"baslik": "Meraktan araca", "sahne": EL, "adimlar": [
            {"s": "İnsanlar her dönemde merak etti. Karşılaştıkları zorluklara çözüm aradı.", "ac": ["merak"], "vurgu": ["merak"], "isaret": "merak"},
            {"s": "Bilim; evreni, doğayı ve olayları deney, gözlem ve araştırmayla inceler.", "kapa": ["merak"], "ac": ["bilim", "teleskop", "erlen", "y-bilim"], "vurgu": ["teleskop"], "isaret": "teleskop"},
            {"s": "Böylece yeni bilgiler ortaya çıkar.", "ac": ["bilgi"], "vurgu": ["bilgi"], "isaret": "bilgi"},
            {"s": "Teknoloji bu bilgileri günlük hayata uygular. Araç, makine ve yöntem geliştirir.", "ac": ["okk", "tekno", "y-tekno"], "vurgu": ["tekno"], "isaret": "tekno"},
            {"s": "Örneğin uydular sayesinde, dünyanın öbür ucundaki biriyle hızla haberleşiriz.", "ac": ["gok", "sinyal"], "yol": {"n": "sinyal", "p": ["y-sin1", "y-sin2"]}, "isaret": None},
            {"s": "Akılda kalsın: Bilim ile teknoloji birbirini tamamlar.", "kapa": ["gok", "sinyal", "y-bilim", "y-tekno"], "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 2, "soru": "Hangisi gözlem yapmaya yarar? Dokun.", "hedef": "teleskop", "dokun": ["teleskop", "bilgi", "bilim"], "gizle": ["erlen"]},
         "sor": {"soru": "Bir mühendis, bilinenlerden yararlanıp yeni bir makine yaptı. Bu hangisine örnektir?", "secenekler": ["Teknoloji", "Bilim"], "dogru": 0, "ipucu": "Günlük hayattan söz eden cümleyi hatırla."}},
        {"baslik": "Minik robotlar, akıllı makineler", "sahne": MIN, "adimlar": [
            {"s": "Nanobotlar, gözle görülemeyecek kadar küçük robotlardır.", "ac": ["buyuk"], "vurgu": ["buyuk"], "isaret": "buyuk"},
            {"s": "Araştırmacılar onları iltihaplı yaralarda denedi. Robotlar dolaşa dolaşa bütün yarayı gezdi.", "kapa": ["buyuk"], "ac": ["yara", "bot", "bot2"], "yol": {"n": "bot", "p": ["y-gez"]}, "isaret": None},
            {"s": "Amaç, vücutta zor ulaşılan yerlere ilaç taşımalarıdır.", "kapa": ["bot", "bot2"], "ac": ["ilac"], "vurgu": ["ilac"], "isaret": "ilac"},
            {"s": "Yapay zekâ ise makinelerin, akıllı varlıkların yapabildiği görevleri yapmasıdır.", "kapa": ["ilac"], "ac": ["yz"], "vurgu": ["robot"], "isaret": "robot"},
            {"s": "Çok sayıda veriyi hızla kullanır. Yol bulur, dil çevirir, sesli asistan olur.", "ac": ["veri", "yol_", "dil", "asist"], "vurgu": ["veri"], "isaret": "veri"},
            {"s": "Akılda kalsın: Bu teknolojiler işlerimizi kolaylaştırır.", "kapa": ["yol_", "dil", "asist"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 1, "soru": "Nanobotlar nereyi dolaştı? Dokun.", "hedef": "yara", "dokun": ["yara", "deri"], "gizle": ["bot", "bot2"]},
         "sor": {"soru": "Sürücüye en kısa yolu bulan hangisidir?", "secenekler": ["Nanobot", "Yapay zekâ"], "dogru": 1, "ipucu": "Veriden söz eden cümleleri hatırla."}},
        {"baslik": "Birbiriyle konuşan cihazlar", "sahne": KENT, "bas": {"ac": ["ag"]}, "adimlar": [
            {"s": "Telefon, saat, araba, hatta kahve makinesi bile genel ağa bağlanabilir.", "vurgu": ["c4"], "isaret": "c4"},
            {"s": "Cihazlar birbiriyle bilgi alışverişi yapar. Bu sisteme nesnelerin interneti denir.", "ac": ["bag"], "vurgu": ["bag"], "isaret": "bag"},
            {"s": "Akıllı kentte ev, yol, otopark ve hastane de teknolojiden yararlanır.", "kapa": ["ag"], "vurgu": ["hastane", "otopark"], "isaret": "hastane"},
            {"s": "Hava kararınca sokak lambaları kendiliğinden yanar, sabah olunca söner.", "ac": ["gece", "isik"], "vurgu": ["lamba"], "isaret": "lamba"},
            {"s": "Akıllı trafik ışıkları, yoldaki araç sayısına göre süresini ayarlar.", "kapa": ["gece", "isik"], "ac": ["araclar"], "vurgu": ["trafik"], "isaret": "trafik"},
            {"s": "Böylece zamandan ve enerjiden tasarruf edilir.", "ac": ["saat", "enerji"], "vurgu": ["saat", "enerji"], "isaret": "enerji"},
            {"s": "Akılda kalsın: Akıllı kentte yaşam kolaylaşır.", "kapa": ["araclar", "saat", "enerji"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Karanlığı fark edip çalışan hangisi? Dokun.", "hedef": "lamba", "dokun": ["lamba", "trafik", "otopark"], "gizle": ["isik", "gece"]},
         "sor": {"soru": "Kavşakta bekleme süresini ayarlayan hangisi? Dokun.", "hedef": "trafik", "ad": "Akıllı trafik ışığı", "ipucu": "Araç sayısından söz eden cümleyi hatırla."}},
        {"baslik": "Gelecekten haberler", "sahne": HAB, "adimlar": [
            {"s": "Bilim ve teknoloji gelecekte dört alanı çok değiştirebilir. Haberlere bakalım.", "isaret": "t-bas"},
            {"s": "Bir cihaz, konuşma yeteneğini kaybeden hastanın beyin sinyallerini sese dönüştürüyor. Bu haber iletişim alanından.", "ac": ["sinyal", "y-sinyal"], "vurgu": ["sinyal"], "isaret": "sinyal"},
            {"s": "Yapay zekâ, her öğrenciye uygun öğrenme ortamı hazırlanmasına yardım edebilir. Bu haber eğitim alanından.", "ac": ["sinif", "y-sinif"], "vurgu": ["sinif"], "isaret": "sinif"},
            {"s": "Yeni bir ilaç, erken başlanırsa alzaymır hastalığını yavaşlatabiliyor. Bu haber sağlık alanından.", "ac": ["ilac", "y-ilac"], "vurgu": ["ilac"], "isaret": "ilac"},
            {"s": "Madrid'de sürücüsüz elektrikli otobüs denendi. Bu haber de ulaşım alanından.", "ac": ["otobus", "y-otobus"], "vurgu": ["otobus"], "isaret": "otobus"},
            {"s": "Akılda kalsın: Bugünün buluşları, yarının hayatını değiştirebilir.", "kapa": ["y-sinyal", "y-sinif", "y-ilac", "y-otobus"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Konuşamayan hastaya hangi buluş yardım eder? Dokun.", "hedef": "sinyal", "dokun": ["sinyal", "sinif", "ilac"]},
         "sor": {"soru": "Sürücüsüz otobüs hangi alandaki bir yeniliktir?", "secenekler": ["Ulaşım", "Eğitim"], "dogru": 0, "ipucu": "Madrid'den söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Bilim": {"bolum": 0, "kadar": 3, "vurgu": ["teleskop"], "klip": [1, 3]},
        "Teknoloji": {"bolum": 0, "kadar": 4, "vurgu": ["tekno"], "klip": [2, 4]},
        "İletişim ve Ulaşım": {"bolum": 0, "kadar": 5, "vurgu": ["sinyal"], "klip": [4, 5]},
        "Nanobot": {"bolum": 1, "kadar": 3, "vurgu": ["ilac"], "klip": [0, 3]},
        "Yapay Zekâ": {"bolum": 1, "kadar": 5, "vurgu": ["robot"], "klip": [3, 5]},
        "Nesnelerin İnterneti": {"bolum": 2, "kadar": 2, "vurgu": ["bag"], "klip": [0, 2]},
        "Akıllı Kent": {"bolum": 2, "kadar": 5, "vurgu": ["trafik"], "klip": [2, 6]},
    },
}
