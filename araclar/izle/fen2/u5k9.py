# Fen u5k9 — Çözünme Hızı · İzle verisi (2. kitap s. 84–88)
# Kaynak: Arda'nın çayı s. 84; çözünme hızı tanımı, bağımlı değişken s. 85; üç aşamalı deney, bağımsız / kontrol edilen değişken s. 86–87.
# Kitap karıştırma ve sıcaklık deneylerinin sonucunu öğrenciye bırakıyor (s. 86–87); sonuçlar genel bilgiden yazıldı.
# Kitap dışı açıklamalar: temas yüzeyi büyüyünce / karıştırınca / ısınınca neden hızlandığı (şekerin çevresine yeni su gelir; sıcak suda tanecikler hızlı hareket eder).
import os, random, runpy

Y = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_b3.py"))
svg, T, g, yazi, afin, beher, kup, kasik, kart, saat, termo, SARI, SOLUK, CAM, SU = (Y[k] for k in "svg T g yazi afin beher kup kasik kart saat termo SARI SOLUK CAM SU".split())
LX, RX, W = 34, 224, 142          # iki bardağın sol kenarı ve genişliği
CAY = "#c4672d"


def _dagit(n, tohum, ara, x1, x2, y1, y2):
    """Sabit tohumla, birbirine yapışmayan rastgele noktalar (her üretimde aynı)."""
    r, L = random.Random(tohum), []
    while len(L) < n:
        x, y = round(r.uniform(x1, x2), 1), round(r.uniform(y1, y2), 1)
        if all((x - a) ** 2 + (y - b) ** 2 > ara ** 2 for a, b in L): L.append((x, y))
    return L


_nokta, _TAN = _dagit(24, 3, 14, 12, 130, 106, 206), _dagit(12, 8, 22, 14, 128, 108, 172)


def dagilan(id_, X, kaynak, r=2.6):
    """Şeker tanecikleri: kaynaktan sıvının her yerine dağılır (b sınıfı)."""
    return g(id_, "".join(afin(f"<circle cx='{kaynak[i % len(kaynak)][0]}' cy='{kaynak[i % len(kaynak)][1]}' r='{r}' fill='#fff'/>", X + x - kaynak[i % len(kaynak)][0], y - kaynak[i % len(kaynak)][1]) for i, (x, y) in enumerate(_nokta)))


def kuculen(id_, x, y, s, oran, dy0=-110, n=2):
    """n küp şeker: yukarıdan düşer (b), sonra küçülür (dıştaki grup 'k' = ikinci afin)."""
    ic = "".join(f"<g class='iz-afin' style='--a:translate(0px,{dy0}px);--b:translate(0px,0px)'>{kup(x + i * (s + 6), y - s, s)}</g>" for i in range(n))
    return g(id_, ic)


# ---------- 1. bölüm: Arda'nın çayı ----------
_toz = [(RX + 46 + (i % 8) * 6.6, 196 + (i // 8) * 6) for i in range(24)]
S1 = svg("Küp şeker ve toz şeker",
    g("b-kup", beher(LX, 74, W, 140, 116, CAY, ".6"), False) + g("b-toz", beher(RX, 74, W, 140, 116, CAY, ".6"), False)
    + g("kupb", f"<g class='iz-afin' style='--a:translate(0px,-150px);--b:translate(0px,0px)'>{kup(LX + 54, 174, 34)}</g>")
    + g("kupk", kup(LX + 57, 180, 28) + "".join(f"<circle cx='{LX + x}' cy='{y}' r='2.6' fill='#fff'/>" for x, y in ((40, 176), (48, 160), (100, 178), (94, 158), (70, 152), (110, 194), (34, 196))))
    + g("tozb", "".join(f"<g class='iz-afin' style='--a:translate(0px,-150px);--b:translate(0px,0px)'><rect x='{x}' y='{y}' width='5' height='5' rx='1' fill='#fff'/></g>" for x, y in _toz))
    + dagilan("tozd", RX, [(x + 2, y + 2) for x, y in _toz])
    + g("kasl", kasik(LX + 118, 26, 116)) + g("kasr", kasik(RX + 118, 26, 116))
    + g("t-ad", T(LX + W / 2, 238, "Arda: küp şeker", 14.5) + T(RX + W / 2, 238, "Babası: toz şeker", 14.5), False)
    + g("t-saat", saat(200, 44, 20))
    + yazi("l-hiz", 200, 268, "çözünme hızı: birim zamanda çözünen miktar", 14, SARI)
    + g("yakin", "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
        + f"<rect x='14' y='70' width='178' height='150' rx='16' fill='{CAY}' fill-opacity='.45'/><rect x='208' y='70' width='178' height='150' rx='16' fill='{CAY}' fill-opacity='.45'/>"
        + "<rect x='58' y='100' width='90' height='90' rx='5' fill='#fff' stroke='#ffd166' stroke-width='6'/>"
        + "".join(f"<rect x='{226 + i * 36}' y='{84 + j * 32}' width='20' height='20' rx='3' fill='#fff' stroke='#ffd166' stroke-width='5'/>" for i in range(4) for j in range(4))
        + T(103, 248, "küp şeker", 15) + T(297, 248, "toz şeker", 15) + T(200, 44, "sarı çizgi: temas yüzeyi", 17, SARI))
    + g("yk", "<path d='M103 210 V196' stroke='none' fill='none'/>" + T(103, 272, "küçük temas yüzeyi", 14, SARI)) + g("yt", T(297, 272, "büyük temas yüzeyi", 14, SARI)))


def ikili(ad, etl, etr, ek, soltemiz=True):
    """İki su bardağı, ikişer küp şeker: solda hızlı, sağda yavaş."""
    return svg(ad,
        g("b-sol", beher(LX, 74, W, 140, 116), False) + g("b-sag", beher(RX, 74, W, 140, 116), False)
        + kuculen("kl", LX + 42, 210, 24, 1) + g("kl2", kup(LX + 50, 196, 13) + kup(LX + 78, 196, 13)) + dagilan("dl", LX, [(LX + 56, 200), (LX + 84, 200)])
        + kuculen("kr", RX + 42, 210, 24, 1) + g("kr2", kup(RX + 44, 189, 20) + kup(RX + 74, 189, 20) + "".join(f"<circle cx='{RX + x}' cy='{y}' r='2.6' fill='#fff'/>" for x, y in ((34, 200), (40, 184), (104, 198), (100, 180), (68, 180))))
        + g("t-ad", T(LX + W / 2, 238, etl, 14.5) + T(RX + W / 2, 238, etr, 14.5), False) + ek)


S2 = ikili("Karıştırmanın etkisi", "karıştırılan", "karıştırılmayan",
    g("kas", kasik(LX + 112, 26, 116))
    + g("don", f"<path d='M{LX + 24} 128 Q{LX + 70} 104 {LX + 116} 128' stroke='{SARI}' stroke-width='3.5' fill='none' stroke-linecap='round'/><path d='M{LX + 108} 114 L{LX + 119} 130 L{LX + 101} 131Z' fill='{SARI}'/>")
    + g("t-saat", saat(200, 44, 20)) + yazi("l-esit", 200, 270, "su eşit · şeker eşit · sıcaklık eşit", 14, SARI)
    + yazi("l-once", LX + W / 2, 262, "önce bitti", 15, "#7be0a8") + yazi("l-sonra", RX + W / 2, 262, "hâlâ çözünüyor", 15, "#ff9f7d"))


def _tan(X, id_, n, cls):
    return g(id_, "".join(f"<circle cx='{X + x}' cy='{y}' r='5' fill='#bfe3ff' stroke='#4aa8e8' stroke-width='1'/>" for x, y in _TAN[:n]), ek="")


S3 = ikili("Sıcaklığın etkisi", "sıcak su", "musluk suyu",
    g("t-sic", termo(LX + 122, 20, 48, "#ff5d5d"), False) + g("t-sog", termo(RX + 122, 20, 18, "#5aa9ff"), False)
    + g("buh", "".join(f"<path d='M{LX + x} 66 q-6 -8 0 -16 q6 -8 0 -16' stroke='#fff' stroke-width='3' fill='none' opacity='.7' stroke-linecap='round'/>" for x in (30, 56, 82)), False)
    + "<g id='hizt'>" + _tan(LX, "tl", 11, "") + "</g><g id='yavt'>" + _tan(RX, "tr", 11, "") + "</g>"
    + g("kas3", kasik(LX + 102, 34, 104) + kasik(RX + 102, 34, 104))
    + yazi("l-hizli", LX + W / 2, 262, "hızlı tanecikler", 15, "#ff9f7d") + yazi("l-yavas", RX + W / 2, 262, "yavaş tanecikler", 15, "#8cc4ff")
    + yazi("l-once", LX + W / 2, 262, "önce bitti", 15, "#7be0a8") + yazi("l-sonra", RX + W / 2, 262, "hâlâ çözünüyor", 15, "#ff9f7d"))

# ---------- 4. bölüm: adil deney ----------
_sat = lambda id_, y, ad, a, b, renk: g(id_, kart(18, y, 364, 40, renk, "#7d9bff", 10) + T(34, y + 26, ad, 14.5, "#fff", True, "start") + T(206, y + 26, a, 15) + T(318, y + 26, b, 15), ek="")
S4 = svg("Kontrollü deney",
    g("bard", f"<g transform='translate(170 14) scale(.52)'>{beher(0, 0, W, 140, 100)}</g><g transform='translate(282 14) scale(.52)'>{beher(0, 0, W, 140, 100)}</g>"
      + "".join(g(ad, "".join(f"<circle cx='{X + (i * 17) % 58}' cy='{68 + (i * 7) % 14}' r='1.8' fill='#fff'/>" for i in range(12)), False) for ad, X in (("dip1", 178), ("dip2", 290)))
      + g("dag2", "".join(f"<circle cx='{round(282 + x * .52, 1)}' cy='{round(14 + (y - 74) * .52, 1)}' r='1.8' fill='#fff'/>" for x, y in _nokta)) + T(82, 46, "2 bardak,", 15, SOLUK) + T(82, 66, "1 deney", 15, SOLUK), False)
    + _sat("r-sic", 98, "Sıcaklık", "20 °C", "40 °C", "#2a3a70") + _sat("r-su", 144, "Su miktarı", "60 ml", "60 ml", "#2a3a70") + _sat("r-sek", 190, "Toz şeker", "20 g", "20 g", "#2a3a70")
    + g("r-sonuc", kart(18, 240, 296, 40, "#1f5a46", "#7be0a8", 10) + saat(42, 262, 11) + T(66, 266, "Çözünme hızı", 14.5, "#fff", True, "start") + T(240, 266, "ölçülür", 15))
    + g("l-bsz", "<rect x='92' y='90' width='92' height='17' rx='8' fill='#ffd166'/>" + T(138, 103, "BAĞIMSIZ", 11.5, "#1b2340"))
    + g("l-bli", "<rect x='182' y='232' width='84' height='17' rx='8' fill='#ffd166'/>" + T(224, 245, "BAĞIMLI", 11.5, "#1b2340"))
    + g("l-kon", "<rect x='116' y='180' width='158' height='17' rx='8' fill='#ffd166'/>" + T(195, 193, "KONTROL EDİLEN: aynı", 11.5, "#1b2340")))

IZLE = {
    "baslik": "Şeker neden bazen hızlı çözünür?",
    "hap": [{"i": 1, "c": "Toz şeker, küp şekerden {hızlı|yavaş} çözünür: temas yüzeyi daha büyüktür."},
            {"i": 3, "c": "Sıcaklık arttıkça çözünme hızı {artar|azalır}."}],
    "bolumler": [
        {"baslik": "Arda'nın çayı", "sahne": S1,
         "adimlar": [
             {"s": "Arda'nın babası iki bardağa eşit çay koydu. Arda'nınkine küp şeker, kendisininkine aynı miktarda toz şeker attı.", "ac": ["kupb", "tozb"], "sinif": {"kupb": "+b", "tozb": "+b"}, "vurgu": ["t-ad"], "isaret": None},
             {"s": "İkisi aynı anda karıştırmaya başladı.", "ac": ["kasl", "kasr", "t-saat"], "vurgu": ["t-saat"], "isaret": "t-saat"},
             {"s": "Bak! Toz şeker çözündü, küp şeker hâlâ duruyor.", "kapa": ["tozb", "kupb"], "ac": ["tozd", "kupk"], "sinif": {"tozd": "+b"}, "vurgu": ["kupk"], "isaret": "kupk"},
             {"s": "Bir maddenin birim zamanda, yani belirli bir sürede ne kadarının çözündüğünü çözünme hızı anlatır.", "ac": ["l-hiz"], "vurgu": ["l-hiz", "t-saat"], "isaret": "l-hiz"},
             {"s": "Peki neden? Sarı çizgilere bak. Şekerin çaya değen yüzeyine temas yüzeyi denir.", "kapa": ["l-hiz"], "ac": ["yakin"], "isaret": None},
             {"s": "Toz şekerin temas yüzeyi büyüktür, hızlı çözünür. Küp şekerinki küçüktür, yavaş çözünür.", "ac": ["yk", "yt"], "vurgu": ["yk", "yt"], "isaret": "yt"},
             {"s": "Akılda kalsın: Temas yüzeyi büyüdükçe çözünme hızı artar.", "vurgu": ["yt"], "isaret": "yt"}],
         "ozet": [2, 4, 5, 6],
         "ara": {"sonra": 3, "soru": "Şekeri daha hızlı çözünen bardağa dokun.", "hedef": "b-toz", "dokun": ["b-kup", "b-toz"], "es": {"tozd": "b-toz", "kupk": "b-kup"}},
         "sor": {"soru": "Arda küp şekeri önce kaşıkla ezseydi ne olurdu?", "secenekler": ["Daha hızlı çözünürdü", "Daha yavaş çözünürdü"], "dogru": 0, "ipucu": "Temas yüzeyinden söz eden cümleyi hatırla."}},
        {"baslik": "Karıştırmak işe yarar mı?", "sahne": S2,
         "adimlar": [
             {"s": "İki bardakta eşit miktarda musluk suyu var. İkisine de ikişer küp şeker attık.", "ac": ["kl", "kr", "l-esit"], "sinif": {"kl": "+b", "kr": "+b"}, "vurgu": ["l-esit"], "isaret": "l-esit"},
             {"s": "Süreölçeri başlattık. Birini karıştırıyoruz, ötekine hiç dokunmuyoruz.", "kapa": ["l-esit"], "ac": ["t-saat", "kas", "don"], "sinif": {"kas": "+iz-kipir"}, "vurgu": ["kas", "don"], "isaret": "kas"},
             {"s": "Karıştırınca şekerin çevresine hep yeni su gelir. Tanecikler hızla her yere dağılır.", "kapa": ["kl", "kr"], "ac": ["kl2", "kr2", "dl"], "sinif": {"dl": "+b"}, "vurgu": ["kl2"], "isaret": "b-sol"},
             {"s": "Karıştırılan şeker bitti. Karıştırılmayan şeker hâlâ çözünüyor.", "kapa": ["kl2", "don"], "ac": ["l-once", "l-sonra"], "sinif": {"kas": "-iz-kipir"}, "vurgu": ["l-once", "l-sonra"], "isaret": "l-sonra"},
             {"s": "Dikkat! O da çözünür, yalnız daha uzun sürer.", "vurgu": ["kr2"], "isaret": "b-sag"},
             {"s": "Demek ki Arda da küp şekerini daha hızlı karıştırırsa, şeker daha çabuk çözünür.", "kapa": ["l-once", "l-sonra"], "vurgu": ["b-sol"], "isaret": "b-sol"},
             {"s": "Akılda kalsın: Karıştırmak çözünmeyi hızlandırır.", "vurgu": ["kas"], "isaret": "kas"}],
         "ozet": [2, 3, 6],
         "ara": {"sonra": 2, "soru": "Çevresine hep yeni su gelen şeker nerede? Dokun.", "hedef": "b-sol", "dokun": ["b-sol", "b-sag"], "es": {"kl2": "b-sol", "dl": "b-sol", "kr2": "b-sag"}},
         "sor": {"soru": "Limonatadaki şekerin çabuk çözünmesini istiyorsun. Ne yaparsın?", "secenekler": ["Beklerim, hiç dokunmam", "Kaşıkla karıştırırım"], "dogru": 1, "ipucu": "Hangi bardaktaki şekerin önce bittiğini hatırla."}},
        {"baslik": "Sıcak su, musluk suyu", "sahne": S3,
         "adimlar": [
             {"s": "Şimdi bir bardakta sıcak su, ötekinde eşit miktarda musluk suyu var.", "vurgu": ["t-sic", "t-sog"], "isaret": "t-sic"},
             {"s": "İkisine de ikişer küp şeker attık ve eşit hızda karıştırıyoruz.", "ac": ["kl", "kr", "kas3"], "sinif": {"kl": "+b", "kr": "+b"}, "vurgu": ["kas3"], "isaret": None},
             {"s": "Sıcak suyun tanecikleri daha hızlı hareket eder. Şekere daha sık çarpar.", "ac": ["tl", "tr", "l-hizli", "l-yavas"], "sinif": {"tl": "+iz-kipir", "tr": "+iz-yavas"}, "vurgu": ["l-hizli"], "isaret": "l-hizli"},
             {"s": "Sıcak sudaki şeker önce bitti. Musluk suyundaki hâlâ çözünüyor.", "kapa": ["kl", "kr", "tl", "tr", "kas3", "l-hizli", "l-yavas"], "ac": ["dl", "kr2", "l-once", "l-sonra"], "sinif": {"dl": "+b"}, "vurgu": ["l-once"], "isaret": "l-once"},
             {"s": "Çayını düşün: Çay ne kadar sıcaksa, attığın şeker o kadar çabuk çözünür.", "kapa": ["l-once", "l-sonra"], "vurgu": ["b-sol"], "isaret": "b-sol"},
             {"s": "Akılda kalsın: Sıcaklık arttıkça çözünme hızı da artar.", "vurgu": ["t-sic"], "isaret": "t-sic"}],
         "ozet": [2, 3, 5],
         "sor": {"soru": "Toz içecek hangi suda daha uzun sürede çözünür?", "secenekler": ["Buzdolabından çıkan suda", "Isıtılmış suda"], "dogru": 0, "ipucu": "Suyun taneciklerinden söz eden cümleyi hatırla."}},
        {"baslik": "Adil deney", "sahne": S4,
         "adimlar": [
             {"s": "Sıcaklığın çözünme hızına etkisini araştıralım. Bunun için iki bardak hazırlıyoruz.", "vurgu": ["bard"], "isaret": "bard"},
             {"s": "Bizim değiştirdiğimiz şeye bağımsız değişken denir. Burada sıcaklığı değiştiriyoruz: 20 derece ve 40 derece.", "ac": ["r-sic", "l-bsz"], "vurgu": ["r-sic"], "isaret": "l-bsz"},
             {"s": "Su miktarı ve şeker aynı kalıyor. Aynı tuttuklarımıza kontrol edilen değişken denir.", "ac": ["r-su", "r-sek", "l-kon"], "vurgu": ["r-su", "r-sek"], "isaret": "l-kon"},
             {"s": "Ölçtüğümüz sonuca bağımlı değişken denir. Burada bağımlı değişken, çözünme hızıdır.", "ac": ["r-sonuc", "l-bli"], "vurgu": ["r-sonuc"], "isaret": "l-bli"},
             {"s": "Her şeyi birden değiştirseydik, sonucu hangisinin değiştirdiğini bilemezdik.", "vurgu": ["r-su", "r-sek"], "isaret": "r-su"},
             {"s": "Ama yalnız sıcaklık farklıydı. Öyleyse çözünme hızındaki farkın sebebi sıcaklıktır.", "kapa": ["dip2"], "ac": ["dag2"], "vurgu": ["r-sic", "r-sonuc"], "isaret": "r-sic"},
             {"s": "Akılda kalsın: Kontrollü deneyde yalnız bir şeyi değiştiririz, ötekiler aynı kalır.", "vurgu": ["r-sic"], "isaret": "r-sic"}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 2, "soru": "Bağımsız değişken hangi satırda? Dokun.", "hedef": "r-sic", "dokun": ["r-sic", "r-su", "r-sek"]},
         "sor": {"soru": "Karıştırmanın etkisini araştırıyorsun. İki bardakta ne farklı olmalı?", "secenekler": ["Karıştırma ve su sıcaklığı", "Yalnız karıştırma"], "dogru": 1, "ipucu": "Her şeyi birden değiştirmekten söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Çözünme Hızı": {"bolum": 0, "kadar": 4, "vurgu": ["l-hiz"], "klip": [2, 4]},
        "Temas Yüzeyi": {"bolum": 0, "kadar": 6, "vurgu": ["yk", "yt"], "klip": [4, 7]},
        "Karıştırma": {"bolum": 1, "kadar": 4, "vurgu": ["b-sol"], "klip": [1, 5]},
        "Sıcaklık": {"bolum": 2, "kadar": 4, "vurgu": ["t-sic"], "klip": [2, 6]},
        "Bağımsız ve Bağımlı Değişken": {"bolum": 3, "kadar": 4, "vurgu": ["r-sic", "r-sonuc"], "klip": [1, 4]},
        "Kontrol Edilen Değişken": {"bolum": 3, "kadar": 3, "vurgu": ["r-su", "r-sek"], "klip": [2, 5]},
    },
}

IZLE["sesHazir"] = True   # Kemal onayladı (25 Aralık 2026)
