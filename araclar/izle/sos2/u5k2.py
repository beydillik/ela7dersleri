# Sosyal 2. dönem u5k2 — Kalkınmanın Öncüleri · İzle verisi (kitap s. 75–82)
# Kaynak: s. 75 (Hürkuş, 1933, ulaşım ve sağlık gerekçesi), s. 77 (Şakir Zümre, 1925; yabancı uzman → Türk mühendis ve işçi; soba, ütü, kumbara, tarım aletleri), s. 78 (Killigil: İstanbul'da iki fabrika,
#   Sütlüce'de yerli makine), s. 79 (Kâğıtçı, İzmit 1934; "ekmek / kâğıt" sözü; savaş yılları), s. 80 (Demirağ: ≈1000 km demir yolu, ilk uçak fabrikası, Gök Okulu), s. 81 (Zihni Derin, Rize, 1924, 1940), s. 82 (Devrim; yavaşlama).
# Kitap dışı basitleştirme: yapılar, araçlar, harita temsilî; girişimcilerin yüzü çizilmez; silah çizilmez, yerine kapalı sandık. Devrim'in yılı (1961) görsel altı yazısından ve s. 88'deki tarih şeridinden.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ekonomi.py")).items() if not k.startswith("__")})
def tb(id_, x, y, s, w): return f"<g id='{id_}' class='iz-gizli'>" + tabela("t-" + id_, x, y, s, w) + "</g>"
DAG = "<path d='M70,232 L140,120 L186,180 L236,104 L330,232 Z' fill='#4a7a5e'/><path d='M124,146 L140,120 L158,144 L142,140 Z M218,132 L236,104 L256,132 L238,124 Z' fill='#f4f6fb'/>"
HAV = sahne("Gökyüzü ve raylar", DAG
    + g("iller", "".join(koy(ev(cat=c), x, y, 1.15) for x, y, c in ((34, 236, "#c0563a"), (76, 250, "#8a6bb8"), (330, 250, "#c0563a"), (370, 236, "#3f8fd6"))), gizli=False)
    + g("sorun", koy(saglikaraba(), 170, 288, 1.25) + koy(zarf(), 252, 262, 1.9) + T(252, 292, "posta", 13))
    + g("demir", ray(0, 400, 262)) + "<path id='y-uc' d='M58,92 Q200,30 330,84' fill='none' stroke='none'/><path id='y-tr' d='M90,262 L300,262' fill='none' stroke='none'/>"
    + g("fab", koy(fabrika(), 92, 226, 1.35)) + g("okul", koy(okul(), 316, 226, 1.25) + T(316, 252, "Gök Okulu", 14))
    + nesne("tren", 90, 262, koy(tren(), 0, 0, 1.3)) + nesne("ucak", 58, 92, koy(ucak(), 0, 0, 1.25))
    + tb("a1", 82, 48, "Vecihi Hürkuş · 1933", 148) + tb("a2", 66, 48, "Nuri Demirağ", 116) + bant("GÖKYÜZÜ VE RAYLAR"), gok="#5b9bd0")

EV_ = koy(soba(), 260, 284, 1.05) + koy(utu(), 310, 284, 1.1) + koy(kumbara(), 366, 284, .82)
SAV = sahne("Savunmada yerli üretim", g("asker", "".join(kisi(x, 268, "#6f7d4a", 1.5, "kep") for x in (130, 170, 210, 250, 290)), gizli=False)
    + g("fab", koy(fabrika("#dfe3c8", "#6f7d4a"), 120, 226, 1.6))
    + g("yabanci", kisi(262, 226, "#8a93ad", 1.35, "sapka") + kisi(304, 226, "#5c677d", 1.35, "sapka") + T(283, 246, "yabancı uzmanlar", 13))
    + g("usta", "".join(baret(x, 226, c, 1.35) for x, c in ((250, "#4f7cff"), (290, "#c86bd6"), (330, "#e08a3a"))) + T(290, 246, "mühendis ve işçiler", 13))
    + g("sandik", koy(cephane(), 74, 286, 1.25), alan=(32, 240, 84, 52)) + g("evesya", EV_, alan=(240, 208, 156, 84))
    + "<g id='kil' class='iz-gizli'><rect width='400' height='300' fill='#4a78a8'/><rect y='222' width='400' height='78' fill='#5c8a68'/>" + koy(fabrika("#e3dccb", "#7a5c8a"), 100, 226, 1.35) + koy(fabrika("#e9dcb5", "#c0563a"), 290, 226, 1.35) + "</g>"
    + g("makine", koy(makine(), 280, 290, 1.25) + tikli(340, 262, 12))
    + tb("a1", 82, 48, "Şakir Zümre · 1925", 144) + tb("a2", 106, 48, "Nuri Killigil · İstanbul", 176) + bant("SAVUNMADA YERLİ ÜRETİM"), yer=222, gok="#4a78a8", cim="#5c8a68")

P = _H["gorunum"](25.5, 45.2, 44.2, 33.6, 0, 400, 24, 300)
def nokta(id_, lon, lat, ad, dx=0):
    x, y = P(lon, lat); return g(id_, f"<circle cx='{x:.0f}' cy='{y:.0f}' r='7' fill='#fff' stroke='{KOYU}' stroke-width='2.5'/><text x='{x + dx:.0f}' y='{y + 23:.0f}' text-anchor='middle' fill='#fff' font-size='15' font-weight='700' stroke='{KOYU}' stroke-width='3' paint-order='stroke'>{ad}</text>", gizli=False, tik=True, alan=(round(x + dx) - 29, round(y) - 14, 58, 44))
rx, ry = P(40.52, 41.02); ax, ay = P(32.85, 39.93)
KCA = (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kâğıt ve çay'>" + _H["harita"](P, "klk").replace(" rx='22'", "") + _H["denizler"](P) + "</g>"
    + nokta("s-izm", 29.92, 40.76, "İzmit", -6) + nokta("s-ank", 32.85, 39.93, "Ankara") + nokta("s-riz", 40.52, 41.02, "Rize", 6)
    + g("fidan", koy(cayfidan(), round(rx) - 4, round(ry) - 10, 1.5)) + g("meclis", koy(meclis(), round(ax), round(ay) - 12, .72) + koy(kagit("#f3dfb0"), round(ax) + 66, round(ay) - 40, 1.4))
    + g("yayil", "".join(koy(cayocak(), x, y, .8) for x, y in ((262, 126), (318, 116), (346, 110))) + koy(caybardak(), 300, 100, 1.5))
    + "<g id='kag'><rect width='400' height='300' fill='#5a6f9e'/><rect y='222' width='400' height='78' fill='#4f7f6a'/>" + g("kfab", koy(fabrika("#efe6d2", "#7a5c8a"), 104, 228, 1.5), gizli=False)
    + g("ekmek", koy(ekmek(), 260, 142, 1.35), alan=(212, 96, 90, 76)) + g("rulo", koy(rulo(), 344, 142, 1.15), alan=(308, 92, 86, 78))
    + g("basim", koy(gazete(), 236, 286, 1.25) + koy(kitap("#4f7cff"), 294, 284, 1.5) + koy(kitap("#e0565b"), 352, 284, 1.5)) + "</g>"
    + "<g id='a1'>" + tabela("t-a1", 104, 48, "Mehmet Ali Kâğıtçı · 1934", 192) + "</g>" + tb("a2", 60, 48, "Zihni Derin", 104) + bant("KÂĞIT VE ÇAY") + "</svg>")

KREM = "#f3e6c4"
DEV = sahne("Devrim otomobili", "<rect y='118' width='400' height='182' fill='#59627c'/><path d='M0,206 H400' stroke='#fff' stroke-width='3' stroke-dasharray='22 16'/>"
    + g("siyah", koy(otomobil("#2f3447"), 104, 190, 1.75), gizli=False, alan=(26, 122, 156, 72)) + g("krem", "".join(koy(otomobil(KREM), x, y, 1.75) for x, y in ((296, 190), (104, 284), (296, 284))), alan=(216, 122, 160, 166))
    + g("usta", "".join(baret(x, 116, c, 1.05) for x, c in zip(range(150, 390, 32), RENKLER + RENKLER)))
    + g("muze", f"<rect x='212' y='214' width='168' height='78' rx='10' fill='none' stroke='{SARI}' stroke-width='4' stroke-dasharray='9 6'/><rect x='214' y='202' width='110' height='22' rx='7' fill='{KOYU}' stroke='{SARI}'/>" + T(269, 218, "müze, Eskişehir", 12.5, SARI))
    + g("yarim", f"<g transform='rotate(-7 200 206)'><rect x='30' y='184' width='340' height='44' rx='8' fill='#a3343c' stroke='#fff' stroke-width='2.5'/>" + T(200, 214, "SERİ ÜRETİM YOK", 23) + "</g>")
    + "<g id='savas' class='iz-gizli'><rect width='400' height='300' fill='#4b5570'/><rect y='226' width='400' height='74' fill='#5f6a63'/>" + g("solukfab", koy(fabrika("#aab3c5", "#7d879c"), 106, 232, 1.5), gizli=False) + "</g>"
    + g("azal", "".join(f"<rect x='{230 + 42 * i}' y='{216 - h}' width='28' height='{h}' fill='{c}' stroke='{KOYU}'/>" for i, (h, c) in enumerate(((104, "#8fe0b0"), (70, "#ffd166"), (38, "#ff9f9f")))) + ok(236, 92, 346, 152, "#ff8f8f", 5) + T(284, 238, "üretim", 14))
    + g("ithal", koy(duzgemi("#c0563a"), 292, 276, 1.45) + "".join(f"<rect x='{x}' y='222' width='28' height='26' fill='{c}' stroke='{KOYU}'/>" for x, c in ((214, "#ffd166"), (246, "#8fe0b0"), (344, "#9fd8ff"))) + dalga(200, 390, 284) + T(292, 206, "ucuz yabancı ürün", 14, SARI))
    + tb("a1", 44, 48, "1961", 70) + bant("DEVRİM OTOMOBİLİ"), yer=118, gok="#5b86c0", cim="#59627c")

IZLE = {
    "baslik": "Kalkınmanın öncüleri kimlerdi?",
    "hap": [{"i": 1, "c": "Nuri Demirağ, ilk {uçak|otomobil} fabrikasını kurdu."},
            {"i": 4, "c": "Zihni Derin, Rize'de {çay|pamuk} tarımına öncülük etti."}],
    "bolumler": [
        {"baslik": "Gökyüzü ve raylar", "sahne": HAV, "adimlar": [
            {"s": "Cumhuriyet'in ilk yıllarında bazı girişimciler, ülkenin ihtiyaçlarına yerli çözümler aradı.", "isaret": None},
            {"s": "Vecihi Hürkuş, 1933'te sivil havacılığı bütün yurda yaymak istedi.", "ac": ["ucak", "a1"], "yol": {"n": "ucak", "p": ["y-uc"]}, "isaret": None},
            {"s": "Çünkü iller arasında ulaşım çok zordu. Hastaya yetişmek ve posta taşımak aksıyordu.", "ac": ["sorun"], "vurgu": ["sorun"], "isaret": "sorun"},
            {"s": "Nuri Bey ise yaklaşık bin kilometre demir yolu yaptı. Atatürk ona Demirağ soyadını verdi.", "kapa": ["iller", "sorun", "a1"], "ac": ["demir", "tren", "a2"], "yol": {"n": "tren", "p": ["y-tr"]}, "isaret": None},
            {"s": "Nuri Demirağ, Türkiye'nin ilk uçak fabrikasını da kurdu.", "kapa": ["tren", "demir"], "ac": ["fab"], "vurgu": ["fab"], "isaret": "fab"},
            {"s": "Gök Okulu'nda gençlere pilotluk ve uçak mühendisliği eğitimi verdi.", "ac": ["okul"], "vurgu": ["okul"], "isaret": "okul"},
            {"s": "Akılda kalsın: Biri gökyüzünü herkese açmak istedi, öbürü ülkeyi raylarla ördü.", "isaret": "t-bas"}],
         "ozet": [1, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Nuri Bey'e soyadını hangisi kazandırdı? Dokun.", "hedef": "tren", "dokun": ["tren", "ucak"], "es": {"demir": "tren"}},
         "sor": {"soru": "Vecihi Hürkuş, sivil havacılığı neden yaymak istedi?", "secenekler": ["İller arasında ulaşım zor olduğu için", "Uçak yarışı düzenlemek için"], "dogru": 0, "ipucu": "\"Çünkü\" diye başlayan cümleyi hatırla."}},
        {"baslik": "Savunmada yerli üretim", "sahne": SAV, "adimlar": [
            {"s": "Yeni kurulan devletin ordusu, silah ve cephaneye ihtiyaç duyuyordu.", "vurgu": ["asker"], "isaret": "asker"},
            {"s": "Şakir Zümre, 1925'te ilk sivil silah fabrikasını kurdu.", "kapa": ["asker"], "ac": ["fab", "a1"], "vurgu": ["fab"], "isaret": "fab"},
            {"s": "Fabrikada başta yabancı uzmanlardan yararlanıldı.", "ac": ["yabanci"], "vurgu": ["yabanci"], "isaret": "yabanci"},
            {"s": "Kısa sürede üretimi Türk mühendis ve işçiler devraldı.", "kapa": ["yabanci"], "ac": ["usta"], "vurgu": ["usta"], "isaret": "usta"},
            {"s": "Burada yalnız cephane yapılmadı. Soba, ütü, kumbara ve tarım aletleri de üretildi.", "kapa": ["usta"], "ac": ["sandik", "evesya"], "isaret": "evesya"},
            {"s": "Nuri Killigil ise bir askerdi. İstanbul'da iki silah ve cephane fabrikası kurdu.", "kapa": ["sandik", "evesya", "a1"], "ac": ["kil", "a2"], "isaret": "kil"},
            {"s": "Sütlüce'deki fabrikasında yabancı makineler yerine yerli makineler kullandı.", "ac": ["makine"], "vurgu": ["makine"], "isaret": "makine"},
            {"s": "Akılda kalsın: İki girişimci de ordunun ihtiyacı için çalıştı.", "kapa": ["makine"], "isaret": "t-bas"}],
         "ozet": [1, 3, 5, 7],
         "ara": {"sonra": 4, "soru": "Evde kullanılan ürünler hangileri? Dokun.", "hedef": "evesya", "dokun": ["evesya", "sandik"]},
         "sor": {"soru": "Şakir Zümre'nin fabrikasında üretimi kimler devraldı?", "secenekler": ["Yabancı uzmanlar", "Türk mühendis ve işçiler"], "dogru": 1, "ipucu": "Fabrikada çalışanların değişmesinden söz eden cümleyi hatırla."}},
        {"baslik": "Kâğıt ve çay", "sahne": KCA, "adimlar": [
            {"s": "Mehmet Ali Kâğıtçı, 1934'te İzmit'te kâğıt fabrikasını kurdu.", "vurgu": ["kfab"], "isaret": "kfab"},
            {"s": "Ona göre yaşamak için ekmek ne ise, düşünmek için kâğıt oydu.", "ac": ["ekmek", "rulo"], "isaret": "rulo"},
            {"s": "İkinci Dünya Savaşı'nda ham madde azaldı. Gazete, dergi ve kitapların kâğıdını bu fabrika karşıladı.", "kapa": ["ekmek"], "ac": ["basim"], "vurgu": ["basim"], "isaret": "basim"},
            {"s": "Şimdi Karadeniz kıyısındayız. Ziraat Mühendisi Zihni Derin, Rize'nin çay tarımına elverişli olduğunu kanıtladı.", "kapa": ["kag", "a1"], "ac": ["fidan", "a2"], "vurgu": ["fidan"], "isaret": "s-riz"},
            {"s": "1924'te Meclis, Rize'de çay yetiştirilmesini kabul etti. 1940'ta devlet, çayı satın alma garantisi verdi.", "ac": ["meclis"], "vurgu": ["meclis"], "isaret": "meclis"},
            {"s": "Bunun üzerine halk çay tarımına yöneldi. Çay, Doğu Karadeniz'de yaygınlaştı.", "kapa": ["meclis", "fidan"], "ac": ["yayil"], "vurgu": ["yayil"], "isaret": "yayil"},
            {"s": "Akılda kalsın: Kâğıdı da çayı da kendi toprağımızda ürettik.", "kapa": ["yayil"], "isaret": "t-bas"}],
         "ozet": [0, 3, 5, 6],
         "ara": {"sonra": 1, "soru": "Kâğıtçı'ya göre düşünmek için hangisi gerekir? Dokun.", "hedef": "rulo", "dokun": ["ekmek", "rulo"]},
         "sor": {"soru": "Zihni Derin hangi şehirde çay tarımını başlattı? Dokun.", "hedef": "s-riz", "ad": "Rize", "ipucu": "Çay tarımına elverişli olan yerden söz eden cümleyi hatırla."}},
        {"baslik": "Devrim otomobili", "sahne": DEV, "adimlar": [
            {"s": "Devrim, Türkiye'de tasarlanan ve üretilen ilk yerli otomobildir.", "vurgu": ["siyah"], "isaret": "siyah"},
            {"s": "1961'de iki yüze yakın mühendis ve işçi, dört otomobil yaptı. Biri siyah, üçü krem rengiydi.", "ac": ["krem", "usta", "a1"], "vurgu": ["krem"], "isaret": "krem"},
            {"s": "Krem renkli olanlardan biri bugün Eskişehir'de, müzede. Hâlâ çalışıyor.", "kapa": ["usta"], "ac": ["muze"], "vurgu": ["muze"], "isaret": "muze"},
            {"s": "Ama seri üretime geçilemedi. Hükûmet değişti, kurumlar anlaşamadı. Proje yarım kaldı.", "kapa": ["muze"], "ac": ["yarim"], "vurgu": ["yarim"], "isaret": "yarim"},
            {"s": "Kalkınma daha önce de yavaşlamıştı. İkinci Dünya Savaşı yıllarında üretim azalmıştı.", "kapa": ["yarim", "a1"], "ac": ["savas", "azal"], "vurgu": ["azal"], "isaret": "azal"},
            {"s": "Savaştan sonra ucuz yabancı ürünler geldi. Bazı yerli girişimler kapandı.", "kapa": ["azal"], "ac": ["ithal"], "vurgu": ["ithal"], "isaret": "ithal"},
            {"s": "Akılda kalsın: Devrim, ilk yerli otomobilimizdir.", "kapa": ["savas", "ithal"], "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 6],
         "ara": {"sonra": 2, "soru": "Müzedeki otomobil hangi renkte? Dokun.", "hedef": "krem", "dokun": ["siyah", "krem"], "gizle": ["muze"]},
         "sor": {"soru": "Devrim otomobili projesi neden yarım kaldı?", "secenekler": ["Otomobiller hiç çalışmadığı için", "Hükûmet değiştiği ve kurumlar anlaşamadığı için"], "dogru": 1, "ipucu": "Seri üretimden söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Vecihi Hürkuş": {"bolum": 0, "kadar": 2, "vurgu": ["ucak"], "klip": [0, 3]},
        "Nuri Demirağ": {"bolum": 0, "kadar": 4, "vurgu": ["tren"], "klip": [3, 6]},
        "Şakir Zümre": {"bolum": 1, "kadar": 2, "vurgu": ["fab"], "klip": [0, 5]},
        "Nuri Killigil": {"bolum": 1, "kadar": 7, "vurgu": ["makine"], "klip": [5, 7]},
        "Mehmet Ali Kâğıtçı": {"bolum": 2, "kadar": 3, "vurgu": ["kfab"], "klip": [0, 3]},
        "Zihni Derin": {"bolum": 2, "kadar": 4, "vurgu": ["fidan"], "klip": [3, 6]},
        "Devrim Otomobili": {"bolum": 3, "kadar": 2, "vurgu": ["krem"], "klip": [0, 4]},
    },
}
