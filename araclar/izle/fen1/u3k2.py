# Fen u3k2 — Sindirim Sisteminin Sağlığı · İzle verisi (kitap s. 96, 99)
# Kaynak: s. 96 Etkinlik Noktası-3 (Ruhi örnek olayı), s. 99 (dengeli beslenme, paketli gıda, su ve öğün, egzersiz, stres, ekran).

def ikon_etiket(id_, x, y, yazi):
    return f"<text id='{id_}' class='iz-gizli' x='{x}' y='{y}' text-anchor='middle' fill='#fff' font-size='14' font-weight='700'>{yazi}</text>"

SAHNE = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sindirim sistemi ve alışkanlıklar'>"
    "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
    # sindirim karakteri: mide + bağırsak
    "<g id='sindi'>"
    "<path d='M201,180 C196,188 186,192 180,198' stroke='#f4a261' stroke-width='8' fill='none' stroke-linecap='round'/>"
    "<g id='bagirsak'><path d='M180,198 C152,206 158,226 186,223 C216,220 238,230 216,243 C196,254 162,248 172,234' stroke='#f7a8b8' stroke-width='10' fill='none' stroke-linecap='round'/></g>"
    "<path id='mide' d='M160,110 C175,80 240,85 245,125 C250,165 220,185 195,180 C170,176 150,150 160,110 Z' fill='#e76f51'/>"
    "<circle cx='188' cy='126' r='7' fill='#fff'/><circle cx='214' cy='126' r='7' fill='#fff'/>"
    "<circle cx='189' cy='127' r='3.2' fill='#1b2340'/><circle cx='215' cy='127' r='3.2' fill='#1b2340'/>"
    "<path id='yuz-orta' d='M190,152 L214,152' stroke='#3b1f1a' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
    "<path id='yuz-iyi' class='iz-gizli' d='M189,147 Q202,161 215,147' stroke='#3b1f1a' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
    "<path id='yuz-kotu' class='iz-gizli' d='M189,157 Q202,144 215,157' stroke='#3b1f1a' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
    "</g>"
    "<text x='252' y='110' fill='#c9d3f2' font-size='12'>mide</text><text x='240' y='252' fill='#c9d3f2' font-size='12'>bağırsaklar</text>"
    # sol üst: dengeli tabak / su / egzersiz
    "<g id='i-tabak' class='iz-gizli'><circle cx='70' cy='86' r='32' fill='#f1f3f9'/><circle cx='70' cy='86' r='24' fill='#ffffff' stroke='#d6dbea' stroke-width='2'/>"
    "<circle cx='60' cy='78' r='7' fill='#6ab04c'/><circle cx='80' cy='78' r='7' fill='#e9c46a'/><circle cx='60' cy='96' r='7' fill='#b5651d'/><circle cx='80' cy='96' r='7' fill='#e63946'/></g>"
    + ikon_etiket("t-tabak", 70, 140, "Dengeli tabak") +
    "<g id='i-su' class='iz-gizli'><path d='M52,58 L88,58 L82,116 L58,116 Z' fill='none' stroke='#c9e6ff' stroke-width='3'/><path d='M55,78 L85,78 L82,113 L58,113 Z' fill='#5ab0ff'/></g>"
    + ikon_etiket("t-su", 70, 140, "Yeterli su") +
    "<g id='i-kos' class='iz-gizli'><circle cx='76' cy='60' r='9' fill='#57d68d'/><path d='M74,70 L66,96 M70,82 L86,88 M70,82 L56,76 M66,96 L80,114 M66,96 L52,110' stroke='#57d68d' stroke-width='6' fill='none' stroke-linecap='round'/></g>"
    + ikon_etiket("t-kos", 70, 140, "Düzenli egzersiz") +
    # sol alt: düzenli öğün (saat)
    "<g id='i-saat' class='iz-gizli'><circle cx='70' cy='212' r='28' fill='#f1f3f9' stroke='#9fb0e0' stroke-width='3'/><path d='M70,212 L70,194 M70,212 L84,220' stroke='#1b2340' stroke-width='4' stroke-linecap='round'/></g>"
    + ikon_etiket("t-saat", 70, 262, "Düzenli öğün") +
    # sağ üst: paketli gıda / öğün atlama / stres / ekran
    "<g id='i-paket' class='iz-gizli'><path d='M308,62 L314,56 L320,62 L326,56 L332,62 L338,56 L344,62 L350,56 L352,118 L306,118 Z' fill='#f4a261'/>"
    "<text x='329' y='94' text-anchor='middle' fill='#7a2e0e' font-size='12' font-weight='700'>paketli</text></g>"
    + ikon_etiket("t-paket", 330, 140, "Paketli, hazır yemek") +
    "<g id='i-atla' class='iz-gizli'><circle cx='330' cy='86' r='30' fill='#f1f3f9'/><circle cx='330' cy='86' r='22' fill='#fff' stroke='#d6dbea' stroke-width='2'/>"
    "<path d='M306,62 L354,110 M354,62 L306,110' stroke='#ff6b6b' stroke-width='6' stroke-linecap='round'/></g>"
    + ikon_etiket("t-atla", 330, 140, "Öğün atlamak") +
    "<g id='i-stres' class='iz-gizli'><path d='M302,96 C290,96 290,76 304,76 C304,60 330,56 336,70 C350,64 362,78 354,90 C362,96 356,106 346,104 L310,104 C304,104 302,100 302,96 Z' fill='#6b7394'/>"
    "<path d='M330,104 L322,120 L332,118 L326,134' stroke='#ffd166' stroke-width='4' fill='none' stroke-linejoin='round'/></g>"
    + ikon_etiket("t-stres", 330, 150, "Stres") +
    "<g id='i-ekran' class='iz-gizli'><rect x='296' y='58' width='68' height='46' rx='5' fill='#2f3a66' stroke='#c9d3f2' stroke-width='3'/>"
    "<rect x='302' y='64' width='56' height='34' rx='2' fill='#5ab0ff' opacity='.6'/><path d='M322,104 L318,116 L342,116 L338,104' fill='#c9d3f2'/></g>"
    + ikon_etiket("t-ekran", 330, 140, "Uzun süre ekran") +
    "</svg>"
)

def yuz(hal):
    """Yüz ifadesi: iyi / kotu / orta (karakterin parıltısı da değişir)."""
    ac = {"iyi": ["yuz-iyi"], "kotu": ["yuz-kotu"], "orta": ["yuz-orta"]}[hal]
    kapa = [y for y in ("yuz-iyi", "yuz-kotu", "yuz-orta") if y not in ac]
    sinif = {"sindi": {"iyi": "+iz-iyi -iz-kotu", "kotu": "+iz-kotu -iz-iyi", "orta": "-iz-iyi -iz-kotu"}[hal]}
    return {"ac": ac, "kapa": kapa, "sinif": sinif}

def ad(s, hal=None, ac=(), kapa=(), vurgu=(), sinif=None):
    a = {"s": s}
    if hal:
        y = yuz(hal); a["ac"], a["kapa"], a["sinif"] = list(y["ac"]), list(y["kapa"]), dict(y["sinif"])
    if ac: a["ac"] = a.get("ac", []) + list(ac)
    if kapa: a["kapa"] = a.get("kapa", []) + list(kapa)
    if vurgu: a["vurgu"] = list(vurgu)
    if sinif: a.setdefault("sinif", {}).update(sinif)
    return a

IZLE = {
    "baslik": "Sindirim sistemimizi koruyalım",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 3, "c": "Yeterli su ve {düzenli|düzensiz}, dengeli öğünler sindirim organlarının sağlıklı çalışmasına yardım eder."},
            {"i": 5, "c": "Uzun süre ekran başında hareketsiz kalmak sindirimi {yavaşlatır|hızlandırır}."}],
    "bolumler": [
        {
            "baslik": "Ne yediğin önemli",
            "sahne": SAHNE,
            "adimlar": [
                ad("Sindirim sistemi rahatsızlıkları genellikle yaşam tarzımızdan kaynaklanır. Ne yediğimiz de bunun bir parçasıdır.", vurgu=["sindi"]),
                ad("Yeterli miktarda protein, karbohidrat, yağ ve vitamin almak, sindirimin dengeli ve düzenli çalışmasını sağlar.", "iyi", ac=["i-tabak", "t-tabak"], vurgu=["i-tabak"]),
                ad("Bu besinler bağışıklık sistemini de güçlendirir."),
                ad("Aşırı yağlı, çok baharatlı, paketli gıdalar ve ayaküstü yemekler ise mide rahatsızlıklarına ve aşırı kilo almaya neden olabilir.",
                   "kotu", ac=["i-paket", "t-paket"], vurgu=["i-paket"]),
                ad("Akılda kalsın: Her besinden yeterince ye, paketli gıdayı azalt.", "iyi", vurgu=["i-tabak"]),
            ],
            "ozet": [3, 4],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "sor": {"soru": "Hangisi mide rahatsızlıklarına neden olabilir?",
                    "secenekler": ["Paketli ve ayaküstü yemekler", "Yeterli protein ve vitamin"], "dogru": 0,
                    "ipucu": "Karakterin yüzü hangisinde asıldı?"},
        },
        {
            "baslik": "Su ve düzenli öğünler",
            "sahne": SAHNE,
            "adimlar": [
                ad("Ruhi masa başında çalışıyor, spor yapmıyor. Sabah kahvaltı yapmıyor, öğlen atıştırmalık yiyor, akşam yemeğini hep geç yiyor.",
                   "kotu", ac=["i-atla", "t-atla"], vurgu=["i-atla"]),
                ad("Su içmeyi de unutuyor. Düzensiz öğünler ve hareketsiz yaşam yüzünden midesinde şişkinlik ve karın ağrıları başlıyor.", sinif={"mide": "+iz-sik"}),
                ad("Yeterli su içmek ve düzenli, dengeli, yeterli öğünlerle beslenmek, sindirim organlarının sağlıklı çalışmasına yardım eder.",
                   "iyi", ac=["i-su", "t-su", "i-saat", "t-saat"], kapa=["i-atla", "t-atla"], vurgu=["i-su", "i-saat"], sinif={"mide": "-iz-sik"}),
                ad("Akılda kalsın: Su iç, öğün atlama.", vurgu=["i-su", "i-saat"]),
            ],
            "ozet": [2, 3],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "sor": {"soru": "Sindirim organlarının sağlıklı çalışmasına hangisi yardım eder?",
                    "secenekler": ["Kahvaltıyı atlayıp atıştırmak", "Düzenli öğünler ve yeterli su"], "dogru": 1,
                    "ipucu": "Ruhi'nin yaptığı mı, yapması gereken mi? Soru “yardım eder” diyor."},
        },
        {
            "baslik": "Hareket ve stres",
            "sahne": SAHNE,
            "adimlar": [
                ad("Düzenli fiziksel aktivite, bağırsakların kasılma ve gevşeme hareketlerini uyarır. Bağırsaklar daha hareketli çalışır.",
                   "iyi", ac=["i-kos", "t-kos"], vurgu=["i-kos"], sinif={"bagirsak": "+iz-kipir"}),
                ad("Hareket edince kan dolaşımı da artar. Böylece besinler daha kolay sindirilir.", vurgu=["bagirsak"]),
                ad("Stres ise sindirim sistemi organlarını etkiler ve vücutta birçok rahatsızlığa neden olur.",
                   "kotu", ac=["i-stres", "t-stres"], vurgu=["i-stres"], sinif={"bagirsak": "-iz-kipir"}),
                ad("Düzenli spor yapmak ruh hâlini iyileştirir ve insanı stresten uzaklaştırabilir.", "iyi", kapa=["i-stres", "t-stres"], vurgu=["i-kos"]),
                ad("Akılda kalsın: Hareket et, bağırsak çalışsın.", sinif={"bagirsak": "+iz-kipir"}, vurgu=["bagirsak"]),
            ],
            "ozet": [0, 2, 4],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "ara": {"sonra": 2, "soru": "Sindirim organlarını olumsuz etkileyen hangisi? Dokun.", "hedef": "i-stres", "dokun": ["i-kos", "i-stres"]},
            "sor": {"soru": "Düzenli egzersiz bağırsak hareketlerini nasıl etkiler?",
                    "secenekler": ["Artırır", "Yavaşlatır"], "dogru": 0,
                    "ipucu": "Koşan çocuk gelince bağırsak nasıl kıpırdadı?"},
        },
        {
            "baslik": "Ekran başında hareketsizlik",
            "sahne": SAHNE,
            "adimlar": [
                ad("Uzun süre ekran başında hareketsiz kalmak bağırsak hareketlerini yavaşlatır. Sindirim bundan olumsuz etkilenir.",
                   "kotu", ac=["i-ekran", "t-ekran"], vurgu=["i-ekran"], sinif={"bagirsak": "+iz-yavas"}),
                ad("Ekrana dalınca yemeği farkında olmadan hızlı ve fazla yeriz. Öğünler de atlanabilir.", vurgu=["i-ekran"]),
                ad("Ekran karşısında uzun süre öne eğilerek oturmak da sindirim sistemine baskı yapar.", vurgu=["mide"]),
                ad("Ne yapalım? Ekranı azalt, kalk ve hareket et.", "iyi", ac=["i-kos", "t-kos"],
                   vurgu=["i-kos"], sinif={"bagirsak": "-iz-yavas +iz-kipir"}),
            ],
            "ozet": [0, 3],   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adımlar
            "sor": {"soru": "Uzun süre ekran başında hareketsiz kalmak bağırsak hareketlerini nasıl etkiler?",
                    "secenekler": ["Artırır", "Yavaşlatır"], "dogru": 1,
                    "ipucu": "Bu soru ekranı soruyor, egzersizi değil. Bağırsak hızlı mı kıpırdadı, yavaş mı?"},
        },
    ],
    "kartlar": {
        "Dengeli Beslenme": {"bolum": 0, "kadar": 3, "vurgu": ["i-tabak"], "klip": [1, 3]},
        "Hazır ve Paketli Gıdalar": {"bolum": 0, "kadar": 4, "vurgu": ["i-paket"], "klip": [3, 5]},
        "Su ve Düzenli Öğünler": {"bolum": 1, "kadar": 3, "vurgu": ["i-su", "i-saat"], "klip": [0, 4]},
        "Düzenli Egzersiz": {"bolum": 2, "kadar": 2, "vurgu": ["i-kos"], "klip": [0, 2]},
        "Stres": {"bolum": 2, "kadar": 3, "vurgu": ["i-stres"], "klip": [2, 4]},
        "Ekran Başında Hareketsizlik": {"bolum": 3, "kadar": 1, "vurgu": ["i-ekran"], "klip": [0, 3]},
    },
}
