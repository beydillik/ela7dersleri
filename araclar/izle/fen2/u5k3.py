# Fen 2. dönem u5k3 — Molekül · İzle verisi (kitap s. 56)
# Kaynak: atomların tek başına ya da gruplar hâlinde bulunması, molekül tanımı, atom sayısı ve çeşidi, model kuralı (aynı cins = aynı renk ve büyüklük) s. 56.
# Örnek moleküller kitabın ilerideki sayfalarından: su ve karbon dioksit formülleri s. 75, O₂ ve H₂ s. 76, "tek cins / farklı cins" s. 61.
# Kitap dışı basitleştirme: moleküllerin biçimi ve atom renkleri gösterimdir; su molekülünün atomların yan yana gelmesiyle kurulması canlandırmadır.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_u5a.py")).items() if not k.startswith("__")})

_tk = lambda x, y, sn: f"<g>{top('X', x, y, 1.3)}<animateTransform attributeName='transform' type='translate' values='0 0; 6 -5; -3 5; 0 0' dur='{sn}s' repeatCount='indefinite'/></g>"
TEK = svg("Tek başına atomlar ve moleküller",
    g("t-panel1", tasi(105, 136, kutu(170, 190))) + g("t-panel2", tasi(295, 136, kutu(170, 190)))
    + g("tek", tasi(105, 136, "<rect x='-83' y='-93' width='166' height='186' fill='#fff' fill-opacity='0'/>" + _tk(-45, -50, 7) + _tk(36, -36, 8) + _tk(-30, 24, 6.5) + _tk(46, 56, 7.5)))
    + kayan("ax", top("X", 0, 0, 1.3), (238, 70), (274, 98)) + kayan("bx", top("X", 0, 0, 1.3), (352, 70), (304.6, 98))
    + g("mol", tasi(295, 136, "<rect x='-83' y='-93' width='166' height='186' fill='#fff' fill-opacity='0'/>" + tasi(-5.7, -38, top("X", -15.3, 0, 1.3) + top("X", 15.3, 0, 1.3)) + tasi(-32, 44, SU(1.3)) + tasi(44, 34, X2(1.3).replace(RENK["X"], RENK["Cl"]))))
    + etk("l-tek", 105, 256, "tek başına atomlar") + etk("l-mol", 295, 256, "molekül", renk="#ffd166", boy=16))

AYNI = svg("Aynı cins atomlardan oluşan moleküller",
    g("oks", tasi(110, 130, O2(2.4))) + g("hid", tasi(300, 130, H2(2.4)))
    + etk("l-oks", 110, 200, ["Oksijen molekülü", "2 oksijen atomu"]) + etk("l-hid", 300, 200, ["Hidrojen molekülü", "2 hidrojen atomu"])
    + g("e-ayni", yaz(200, 52, "aynı renk + aynı büyüklük = aynı cins", 15, "#ffd166", True)))

FARK = svg("Su, karbon dioksit ve oksijen molekülleri",
    g("su", tasi(106, 122, "<ellipse cx='0' cy='8' rx='62' ry='52' fill='#fff' fill-opacity='0'/>") + g("s-h", tasi(106, 122, su_h(1.9))) + g("s-o", tasi(106, 122, su_o(1.9)), acik=True), tik=True)
    + kayan("h1", top("H", 0, 0, 1.9), (36, 62), (77.5, 141)) + kayan("h2", top("H", 0, 0, 1.9), (176, 62), (134.5, 141))
    + g("co2", tasi(296, 118, "<rect x='-82' y='-40' width='164' height='80' fill='#fff' fill-opacity='0'/>" + g("c-o", co_o(1.9), acik=True) + g("c-c", co_c(1.9), acik=True)), tik=True)
    + etk("l-su", 106, 188, ["Su molekülü", "2 hidrojen + 1 oksijen"]) + etk("l-co2", 296, 180, ["Karbon dioksit molekülü", "1 karbon + 2 oksijen"])
    + g("o2", tasi(200, 250, "<rect x='-60' y='-36' width='120' height='72' fill='#fff' fill-opacity='0'/>" + O2(1.9)), tik=True))

_say = lambda x, y, n: tasi(x, y, f"<circle r='12' fill='#ffd166'/>" + yaz(0, 5, n, 14, "#1b2340", True))
SAY = svg("Atom sayısı ve atom çeşidi",
    g("co2", tasi(200, 120, CO2(2.4))) + g("say", _say(147, 66, 1) + _say(200, 66, 2) + _say(253, 66, 3)) + g("hid", tasi(200, 120, H2(2.4))) + g("su", tasi(200, 112, SU(2.4)))
    + g("e-say1", yaz(110, 228, "Kaç atom?", 16, "#c9d3f2", True)) + g("e-say2", yaz(290, 228, "Kaç cins atom?", 16, "#c9d3f2", True))
    + g("e-c3", yaz(110, 262, "3", 26, "#ffd166", True)) + g("e-c2", yaz(290, 262, "2", 26, "#ffd166", True)) + g("e-h2", yaz(110, 262, "2", 26, "#ffd166", True)) + g("e-h1", yaz(290, 262, "1", 26, "#ffd166", True))
    + etk("l-co2", 200, 188, "Karbon dioksit") + etk("l-hid", 200, 188, "Hidrojen molekülü") + etk("l-su", 200, 196, "Su molekülü"))

IZLE = {
    "baslik": "Atomlar bir araya gelince",
    "hap": [{"i": 1, "c": "Atomların belirli oranlarda bir araya gelerek oluşturduğu gruba {molekül|çekirdek} denir."}, {"i": 4, "c": "Molekülün atom sayısı ve {çeşidi|yaşı} maddeye göre değişir."}],
    "bolumler": [
        {"baslik": "Tek başına ya da birlikte", "sahne": TEK, "adimlar": [
            {"s": "Atomlar doğada nasıl bulunur? İki yol var.", "ac": ["t-panel1", "t-panel2"], "isaret": "t-panel1"},
            {"s": "Atomlar tek başlarına bulunabilir. Bak, bunların hiçbiri ötekine bağlı değil.", "ac": ["tek", "l-tek"], "vurgu": ["tek"], "isaret": "l-tek"},
            {"s": "Bazen de atomlar bir araya gelir ve grup oluşturur.", "ac": ["ax", "bx"], "sinif": {"ax": "+b", "bx": "+b"}, "sure": 3400, "isaret": None},
            {"s": "Atomların belirli oranlarda bir araya gelerek oluşturduğu bu gruplara molekül denir.", "kapa": ["ax", "bx"], "ac": ["mol", "l-mol"], "vurgu": ["mol", "l-mol"], "isaret": "l-mol"},
            {"s": "Bir moleküldeki atomlar aynı cins de olabilir, farklı cins de.", "vurgu": ["mol"], "isaret": "l-mol"},
            {"s": "Akılda kalsın: Atomlar tek başına da bulunabilir, molekül hâlinde de.", "vurgu": ["tek", "mol"], "isaret": "t-panel2"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Moleküller hangi kutuda? Dokun.", "hedef": "mol", "dokun": ["tek", "mol"]},
         "sor": {"soru": "Molekül oluşması için ne gerekir?", "secenekler": ["Atomların tek tek durması", "Atomların bir araya gelmesi"], "dogru": 1, "ipucu": "“Grup” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Aynı cins atomlar", "sahne": AYNI, "adimlar": [
            {"s": "Önce aynı cins atomlardan oluşan moleküllere bakalım.", "ac": ["oks"], "isaret": None},
            {"s": "Bu, oksijen molekülü. İki oksijen atomu bir araya gelmiş.", "ac": ["oks", "l-oks"], "vurgu": ["oks"], "isaret": "oks"},
            {"s": "Bu da hidrojen molekülü. İki hidrojen atomu bir araya gelmiş.", "ac": ["hid", "l-hid"], "vurgu": ["hid"], "isaret": "hid"},
            {"s": "Molekül modelinde aynı cins atomlar aynı renk ve aynı büyüklükte yapılır.", "ac": ["e-ayni"], "vurgu": ["oks", "e-ayni"], "isaret": "e-ayni"},
            {"s": "İki moleküldeki topların rengi ve büyüklüğü farklı. Çünkü oksijen atomu ile hidrojen atomu aynı cins değildir.", "vurgu": ["oks", "hid"], "isaret": "hid"},
            {"s": "Akılda kalsın: Aynı cins atomlar da molekül oluşturabilir.", "kapa": ["e-ayni"], "vurgu": ["hid"], "isaret": "hid"}],
         "ozet": [1, 2, 3, 5],
         "sor": {"soru": "Oksijen molekülünde kaç cins atom vardır?", "secenekler": ["Bir cins", "İki cins"], "dogru": 0, "ipucu": "Atomların sayısını değil, rengini düşün."}},
        {"baslik": "Farklı cins atomlar", "sahne": FARK, "bas": {"ac": ["su"]}, "adimlar": [
            {"s": "Şimdi farklı cins atomlar buluşsun. Kırmızı top, bir oksijen atomu.", "vurgu": ["s-o"], "isaret": "s-o"},
            {"s": "İki hidrojen atomu geliyor ve oksijen atomuyla birleşiyor.", "ac": ["h1", "h2"], "sinif": {"h1": "+b", "h2": "+b"}, "sure": 3600, "isaret": "s-o"},
            {"s": "İşte su molekülü: iki hidrojen, bir oksijen atomu.", "kapa": ["h1", "h2"], "ac": ["s-h", "l-su"], "vurgu": ["su", "l-su"], "isaret": "l-su"},
            {"s": "Karbon dioksit molekülünde ise bir karbon ve iki oksijen atomu vardır.", "ac": ["co2", "l-co2"], "vurgu": ["co2", "l-co2"], "isaret": "l-co2"},
            {"s": "Molekülün yapısındaki atomların sayısı ve çeşidi maddeye göre değişir.", "vurgu": ["su", "co2"], "isaret": "l-co2"},
            {"s": "Akılda kalsın: Farklı cins atomlar da bir araya gelip molekül oluşturabilir.", "vurgu": ["su", "co2"], "isaret": "l-su"},
            {"s": "Şimdi bir molekül daha geldi. Üçünü de dikkatle incele.", "kapa": ["l-su", "l-co2"], "ac": ["o2"], "isaret": None}],
         "ozet": [2, 3, 5, 6],
         "ara": {"sonra": 3, "soru": "Karbon atomu hangisi? Dokun.", "hedef": "c-c", "dokun": ["c-c", "c-o", "s-h", "s-o"]},
         "sor": {"soru": "Yalnız aynı cins atomlardan oluşan moleküle dokun.", "hedef": "o2", "ad": "Oksijen molekülü", "ipucu": "Modelde aynı cins atomların nasıl gösterildiğini hatırla."}},
        {"baslik": "Say ve karşılaştır", "sahne": SAY, "adimlar": [
            {"s": "Molekül modeline bakınca iki soru sor: Kaç atom var? Kaç cins atom var?", "ac": ["co2", "l-co2", "e-say1", "e-say2"], "vurgu": ["e-say1", "e-say2"], "isaret": "e-say1"},
            {"s": "Karbon dioksit molekülünde atomları sayalım: bir, iki, üç. Üç atom var.", "ac": ["say", "e-c3"], "vurgu": ["say", "e-c3"], "isaret": "say"},
            {"s": "Ama yalnız iki cins atom var: karbon ve oksijen.", "kapa": ["say"], "ac": ["e-c2"], "vurgu": ["e-c2"], "isaret": "e-c2"},
            {"s": "Hidrojen molekülünde iki atom var. İkisi de hidrojen, yani bir cins atom var.", "kapa": ["co2", "l-co2", "e-c3", "e-c2"], "ac": ["hid", "l-hid", "e-h2", "e-h1"], "vurgu": ["hid", "e-h1"], "isaret": "l-hid"},
            {"s": "Modelde farklı cins atomlar farklı renk ve büyüklüktedir. Renkleri sayarsan çeşidi bulursun.", "vurgu": ["e-say2"], "isaret": "e-say2"},
            {"s": "Akılda kalsın: Atom sayısı ile atom çeşidi aynı şey değildir.", "vurgu": ["e-say1", "e-say2"], "isaret": "e-say2"},
            {"s": "Şimdi su molekülüne bak.", "kapa": ["hid", "l-hid", "e-h2", "e-h1"], "ac": ["su", "l-su"], "isaret": None}],
         "ozet": [1, 2, 4, 6],
         "sor": {"soru": "Su molekülünde kaç cins atom vardır?", "secenekler": ["Üç cins", "İki cins"], "dogru": 1, "ipucu": "“Renkleri sayarsan” sözünün geçtiği cümleyi hatırla."}},
    ],
    "kartlar": {
        "Tek Başına Atomlar": {"bolum": 0, "kadar": 2, "vurgu": ["tek", "l-tek"], "klip": [0, 2]},
        "Molekül": {"bolum": 0, "kadar": 4, "vurgu": ["mol", "l-mol"], "klip": [2, 5]},
        "Aynı Cins Atomlu Molekül": {"bolum": 1, "kadar": 3, "vurgu": ["oks", "hid"], "klip": [1, 4]},
        "Farklı Cins Atomlu Molekül": {"bolum": 2, "kadar": 4, "vurgu": ["su", "co2"], "klip": [1, 4]},
        "Atom Sayısı ve Çeşidi": {"bolum": 3, "kadar": 3, "vurgu": ["e-c3", "e-c2"], "klip": [0, 3]},
        "Molekül Modeli": {"bolum": 1, "kadar": 4, "vurgu": ["e-ayni"], "klip": [3, 5]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
