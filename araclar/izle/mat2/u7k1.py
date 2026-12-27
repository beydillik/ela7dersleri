# Matematik 2. dönem u7k1 — Örnek Uzay ve Teorik Olasılık · İzle verisi (kitap s. 75–78)
# Kitaptan: sayı küpü, deney / çıktı / olay (s. 75), örnek uzay (s. 76), 30, 500, 1000 ve 10 000 atışın yüzdeleri (s. 77–78), BİLGE harf kartları (s. 78). Soru örnekleri bizimdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_olasilik.py")).items() if not k.startswith("__")})

# 1. bölüm: deney, çıktı, örnek uzay, olay
zx = lambda i: 46 + (i - 1) * 56
S1 = svg("Sayı küpü atma deneyinin altı çıktısı", tikla("deney", 150, 14, 100, 78, f"<path d='M160,74 q40,-74 80,0' stroke='{SOLUK}' stroke-width='3' stroke-dasharray='5 7' fill='none'/>" + yazi(None, 200, 74, "?", SARI, 40))
         + tikla("uzay", 18, 108, 336, 72, f"<rect x='18' y='108' width='336' height='72' rx='14' fill='none' stroke='{SARI}' stroke-width='3'/>", "iz-gizli") + grup("cikti", "".join(zar(zx(i), 144, i) for i in range(1, 7)), "iz-gizli")
         + yazi("e-uzay", 186, 206, "örnek uzay: 6 çıktı", SARI, 20, "iz-gizli") + grup("tek", "".join(f"<circle cx='{zx(i)}' cy='144' r='31' fill='none' stroke='{MAV}' stroke-width='4'/>" for i in (1, 3, 5)), "iz-gizli") + yazi("e-olay", 170, 246, "olay: tek sayı gelmesi", MAV, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(tikla(i, 60, y - 30, 240, 60, f"<rect x='60' y='{y - 28}' width='240' height='56' rx='12' fill='#3a4a86'/>" + "".join(zar(110 + j * 70, y, n) for j, n in enumerate(L))) for i, y, L in (("q-a", 50, (4, 5, 6)), ("q-b", 122, (1, 3, 5)), ("q-c", 194, (2, 4, 6)))) + "</g>"
         + kay("y-p1", *PB, 300, 54, 390, 120) + kay("y-p2", 300, 54, *PB, 390, 120) + pisi(*PB))
B1 = {"baslik": "Küp havada!", "sahne": S1, "adimlar": [
    ad("Bir sayı küpünü havaya atıyoruz. Üst yüze ne geleceğini gözlemlemek, bir deneydir.", vurgu=["deney"], yol=["y-p1"]),
    ad("Bir, iki, üç, dört, beş ya da altı gelebilir. Bunların her biri bir çıktıdır.", ac=["cikti"], vurgu=["cikti"]),
    ad("Bütün çıktıların tamamına örnek uzay denir. Burada örnek uzayda altı çıktı var.", ac=["uzay", "e-uzay"], vurgu=["uzay"]),
    ad("Tek sayı gelmesi ise bir olaydır. Bu olayın çıktıları bir, üç ve beştir.", ac=["tek", "e-olay"], vurgu=["tek"]),
    ad("Akılda kalsın: Örnek uzay bütün çıktılardır. Olay, bunların içinden istediklerimizdir.", vurgu=["e-uzay", "e-olay"]),
    ad("Şimdi sıra sende. Küpü yine atıyoruz. Üç olayın çıktıları burada.", kapa=["deney", "uzay", "cikti", "tek", "e-uzay", "e-olay"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 3], "ara": {"sonra": 2, "soru": "Örnek uzayı göster, dokun.", "hedef": "uzay", "dokun": ["deney", "uzay"]},
  "sor": {"soru": "Çift sayı gelmesi olayının çıktılarına dokun.", "hedef": "q-c", "ad": "2, 4 ve 6", "ipucu": "Tek sayı gelmesi olayında hangi yüzleri seçtiğimizi hatırla."}}

# 2. bölüm: deneme arttıkça (yüzdeler kitaptan)
PX = [56, 152, 248, 344]
pas = lambda i, k, yz_, cls="iz-gizli": grup(f"p-{i}", dilim(PX[i], 124, 42, [(100 - yz_, MAV), (yz_, TUR)]) + yazi(None, PX[i], 186, k, ACIK, 15), cls) + yazi(f"e-{i}", PX[i], 212, f"yazı %{yz_}", TUR, 16, cls)
S2 = svg("Para atma deneyinin 30, 500, 1000 ve 10 000 atıştaki sonuçları", tikla("t-yazi", 70, 12, 110, 48, para(94, 36, "Y") + yazi(None, 122, 42, "yazı", TUR, 18, "", "start")) + tikla("t-tura", 210, 12, 110, 48, para(234, 36, "T") + yazi(None, 262, 42, "tura", MAV, 18, "", "start"))
         + pas(0, "30 atış", 77) + pas(1, "500 atış", 56) + pas(2, "1000 atış", 52) + pas(3, "10 000 atış", 50) + yazi("e-son", 176, 254, "deneme arttı, yarıya yaklaştı", SARI, 19, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(tikla(i, x, 100, 104, 90, f"<rect x='{x}' y='100' width='104' height='90' rx='14' fill='#3a4a86'/>" + para(x + 52, 128, "Y", 16) + yazi(None, x + 52, 172, t, ACIK, 19)) for i, x, t in (("q-a", 20, "5000 atış"), ("q-b", 148, "10 atış"), ("q-c", 276, "50 atış"))) + "</g>" + pisi(*PB))
B2 = {"baslik": "Parayı kaç kez atsak?", "sahne": S2, "adimlar": [
    ad("Madenî para atma deneyinde iki çıktı var: yazı ve tura.", vurgu=["t-yazi", "t-tura"]),
    ad("Otuz kez attık. Yazı yüzde yetmiş yedi geldi! Yazı ile tura arasında büyük fark var.", ac=["p-0", "e-0"], vurgu=["p-0"]),
    ad("Beş yüz kez atınca yazı yüzde elli altıya indi. Fark küçüldü.", ac=["p-1", "e-1"], vurgu=["p-1"]),
    ad("Bin atışta yüzde elli iki, on bin atışta tam yüzde elli oldu.", ac=["p-2", "e-2", "p-3", "e-3"], vurgu=["p-2", "p-3"]),
    ad("Akılda kalsın: Az denemede sonuç şaşırtabilir. Deneme arttıkça yazı ve tura yüzdeleri birbirine yaklaşır.", ac=["e-son"], vurgu=["e-son"]),
    ad("Şimdi sıra sende. Üç arkadaş farklı sayıda para atacak.", kapa=["p-0", "p-1", "p-2", "p-3", "e-0", "e-1", "e-2", "e-3", "e-son", "t-yazi", "t-tura"], ac=["soruOrn"]),
  ], "ozet": [1, 3, 4], "ara": {"sonra": 1, "soru": "Bu atışlarda hangisi daha çok geldi? Dokun.", "hedef": "t-yazi", "dokun": ["t-yazi", "t-tura"]},
  "sor": {"soru": "Yazı yüzdesinin 50'ye en yakın çıkması hangisinde beklenir? Dokun.", "hedef": "q-a", "ad": "5000 atış", "ipucu": "Otuz atıştan on bin atışa giderken farka ne olduğunu hatırla."}}

# 3. bölüm: teorik olasılık (BİLGE kartları)
KRT = [("B", 96, 96), ("İ", 146, 82), ("L", 196, 96), ("G", 122, 142), ("E", 172, 142)]
S3 = svg("BİLGE harflerinin kartları torbada", grup("torba", torba(52, 40, 190, 146)) + "".join(grup("h-" + a, harfk(x, y, t)) for (t, x, y), a in zip(KRT, "bilge"))
         + grup("sec-e", "<rect x='149' y='119' width='46' height='46' rx='9' fill='none' stroke='#ff8f8f' stroke-width='4'/>", "iz-gizli") + grup("sec-s", "".join(f"<rect x='{x - 23}' y='{y - 23}' width='46' height='46' rx='9' fill='none' stroke='{MAV}' stroke-width='4'/>" for t, x, y in KRT if t in "BLG"), "iz-gizli")
         + grup("e-k1", yazi(None, 316, 84, "1", KIR, 30) + f"<path d='M294,96 h44' stroke='{ACIK}' stroke-width='4'/>" + yazi(None, 316, 126, "5", ACIK, 30), "iz-gizli") + grup("e-k2", yazi(None, 316, 84, "3", MAV, 30) + f"<path d='M294,96 h44' stroke='{ACIK}' stroke-width='4'/>" + yazi(None, 316, 126, "5", ACIK, 30), "iz-gizli")
         + grup("e-kural", yazi(None, 176, 222, "istenen çıktı sayısı", SARI, 18) + f"<path d='M80,232 h192' stroke='{ACIK}' stroke-width='3'/>" + yazi(None, 176, 254, "bütün çıktı sayısı", ACIK, 18), "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + torba(100, 50, 200, 160) + "".join(top(x, y, c, 15) for x, y, c in ((150, 100, KIR), (200, 92, MAV), (250, 104, MAV), (138, 146, MAV), (180, 138, KIR), (224, 146, MAV), (262, 150, KIR), (200, 182, MAV))) + yazi(None, 200, 250, "3 kırmızı, 5 mavi top", ACIK, 18) + "</g>" + pisi(*PB))
B3 = {"baslik": "Torbadan bir harf", "sahne": S3, "adimlar": [
    ad("Torbada bilge sözcüğünün harfleri var. Kartlar eş. Bakmadan bir kart çekeceğiz.", vurgu=["torba"]),
    ad("E harfi çıksın istiyoruz. İstediğimiz bir çıktı var, bütün çıktılar beş. Olasılık beşte bir.", ac=["sec-e", "e-k1"], vurgu=["sec-e"]),
    ad("Hiç kart çekmeden, yalnız sayarak bulduk. Buna teorik olasılık denir.", ac=["e-kural"], vurgu=["e-kural"]),
    ad("Şimdi sessiz harf istiyoruz: be, le ve ge. İstenen üç, bütün beş. Olasılık beşte üç.", kapa=["sec-e", "e-k1"], ac=["sec-s", "e-k2"], vurgu=["sec-s"]),
    ad("Akılda kalsın: İstenen çıktı sayısını bütün çıktı sayısına böl.", vurgu=["e-kural"]),
    ad("Şimdi sıra sende. Bu torbada kırmızı ve mavi toplar var.", kapa=["torba", "h-b", "h-i", "h-l", "h-g", "h-e", "sec-s", "e-k2", "e-kural"], ac=["soruOrn"]),
  ], "ozet": [1, 3, 4], "ara": {"sonra": 1, "soru": "Torbadaki öteki sesli harfe dokun.", "hedef": "h-i", "dokun": ["h-b", "h-i", "h-l", "h-g"], "gizle": ["sec-e"]},
  "sor": {"soru": "Kırmızı top çekme olasılığı kaçtır?", "secenekler": ["3/5", "3/8"], "dogru": 1, "ipucu": "“Akılda kalsın” sözündeki bütün, hangi topları sayar?"}}

# 4. bölüm: üç gösterim
ser = lambda id_, y, n, k, t, cls="iz-gizli": grup(id_, serit(30, y, 200, 34, "#3a4a86", n, 2) + serit(30, y, 200 * k // n, 34, MAV, k, 2) + yazi(None, 246, y + 25, t, ACIK, 21, "", "start"), cls)
S4 = svg("Aynı olasılığın kesir, ondalık ve yüzde gösterimi", ser("s-5", 34, 5, 3, "3/5", "") + ser("s-10", 88, 10, 6, "6/10 = 0,6") + grup("s-100", serit(30, 142, 200, 34, "#3a4a86", 1, 2) + serit(30, 142, 120, 34, MAV, 1, 2) + yazi(None, 246, 167, "60/100 = %60", ACIK, 19, "", "start"), "iz-gizli")
         + grup("e-cizgi", f"<path d='M50,232 H300' stroke='{ACIK}' stroke-width='4' stroke-linecap='round'/>" + "".join(cizik(x, 232, 8) for x in (50, 175, 300)) + f"<circle cx='200' cy='232' r='8' fill='{MAV}'/>" + yazi(None, 50, 262, "0", ACIK, 17) + yazi(None, 300, 262, "1", ACIK, 17) + yazi(None, 200, 216, "0,6", MAV, 17), "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + serit(60, 110, 280, 50, "#3a4a86", 4, 4) + serit(60, 110, 70, 50, SARI, 1, 4) + yazi(None, 200, 206, "1/4", ACIK, 38) + "</g>" + pisi(*PB))
B4 = {"baslik": "Aynı olasılık, üç yazılış", "sahne": S4, "adimlar": [
    ad("Sessiz harf çıkma olasılığı beşte üçtü. Bunu başka biçimlerde de yazabiliriz.", vurgu=["s-5"]),
    ad("Paydayı on yapalım. Onda altı, yani sıfır virgül altı. Bu ondalık gösterim.", ac=["s-10"], vurgu=["s-10"]),
    ad("Paydayı yüz yapalım. Yüzde altmış. Bu da yüzde gösterimi. Boyalı kısım hiç değişmedi.", ac=["s-100"], vurgu=["s-100"]),
    ad("Olasılık sıfırdan küçük, birden büyük olamaz. Bizimki bire biraz daha yakın.", ac=["e-cizgi"], vurgu=["e-cizgi"]),
    ad("Akılda kalsın: Kesir, ondalık ve yüzde aynı olasılığı anlatabilir.", vurgu=["s-5", "s-10", "s-100"]),
    ad("Şimdi sıra sende. Bu kez olasılık dörtte bir.", kapa=["s-5", "s-10", "s-100", "e-cizgi"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 4], "sor": {"soru": "Dörtte bir olasılık yüzde kaçtır?", "secenekler": ["%25", "%40"], "dogru": 0, "ipucu": "Paydayı yüz yaptığımız cümleyi hatırla."}}
IZLE = {"baslik": "Pisi şansını sayıyor",
        "hap": [{"i": 1, "c": "Bütün çıktıların tamamına {örnek uzay|olay} denir."}, {"i": 4, "c": "Olasılık, {istenen|kalan} çıktı sayısının bütün çıktı sayısına oranıdır."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Deney ve Çıktı": {"bolum": 0, "kadar": 2, "vurgu": ["cikti"], "klip": [0, 2]},
                    "Örnek Uzay": {"bolum": 0, "kadar": 3, "vurgu": ["uzay"], "klip": [1, 3]},
                    "Olay": {"bolum": 0, "kadar": 4, "vurgu": ["tek"], "klip": [2, 5]},
                    "Deneme Arttıkça": {"bolum": 1, "kadar": 4, "vurgu": ["p-3"], "klip": [1, 5]},
                    "Teorik Olasılık": {"bolum": 2, "kadar": 3, "vurgu": ["sec-e"], "klip": [0, 5]},
                    "Üç Gösterim": {"bolum": 3, "kadar": 3, "vurgu": ["s-100"], "klip": [0, 3]}}}
