# Fen 2. dönem u6k2 — Elektrik Yükleri · İzle verisi (2. kitap s. 110–116)
# Kaynak: s. 107 ve 111 (proton +, elektron −, nötron yüksüz), s. 112 (elektriklenme: elektron kazanma / kaybetme), s. 114 (şimşek, yıldırım), s. 116 (pozitif, negatif, nötr cisim).
# Kitap dışı: "protonlar çekirdekte kalır" (s. 107, 112 ve s. 123 D/Y 4'ten türetildi); çıtırtının şimşeğin küçüğü olması (s. 105'teki sorunun cevabı). Yük sayıları ve bulutlardaki + / − yerleri gösterimdir.
import os, runpy
_b = os.path.dirname(os.path.abspath(__file__))
globals().update({k: v for k, v in runpy.run_path(os.path.join(_b, "_u6.py")).items() if not k.startswith("__")})
A = runpy.run_path(os.path.join(_b, "_u5a.py")); parca, cekirdek, halka, nokta = A["parca"], A["cekirdek"], A["halka"], A["nokta"]

# ---------- 1. atomun içindeki yükler ----------
AX, AY, R = 215, 148, 104
_pr, _ne = cekirdek(15); _t = lambda ic: f"<g transform='translate({AX} {AY})'>{ic}</g>"
_el = [nokta(R, a) for a in (-48, 78, 200)]
def cizgi(x1, y1, x2, y2): return f"<path d='M{x1},{y1} L{x2},{y2}' stroke='#9fb0e0' stroke-width='1.5'/>"
S1 = svg("Atomun içindeki yükler",
    g("balon", balon(62, 78, .95), True) + g("buyut", "<path d='M84,92 L150,62 M80,104 L132,214' stroke='#c9d3f2' stroke-width='2' stroke-dasharray='5 5'/><circle cx='74' cy='98' r='9' fill='none' stroke='#fff' stroke-width='2.5'/>")
    + g("atom", _t("<circle r='122' fill='#26315c'/>" + halka(R, genis=False)))
    + g("notron", _t(_ne), tik=True) + g("proton", _t(_pr), tik=True)
    + g("elektron", _t("<g id='elk0'>" + parca(*_el[0], 12, "e") + "</g>" + "".join(parca(x, y, 12, "e") for x, y in _el[1:])), tik=True)
    + g("gezgin", parca(0, 0, 12, "e")).replace("id='gezgin'", f"id='gezgin' transform='translate({AX + _el[0][0]} {AY + _el[0][1]})'")
    + f"<path id='y-git' d='M{AX + _el[0][0]},{AY + _el[0][1]} Q340,40 384,96' fill='none' stroke='none'/>"
    + g("l-p", cizgi(215, 90, 215, 108) + T(215, 84, "proton (+)", 15, "#ffb096"))
    + g("l-n", cizgi(215, 188, 215, 200) + T(215, 216, "nötron (yüksüz)", 14, "#d9deea"))
    + g("l-e", cizgi(AX + _el[1][0] + 10, AY + _el[1][1] + 4, 280, 268) + T(284, 274, "elektron (−)", 15, "#a5cfff", "start")))

# ---------- 2. yükleri say ----------
def cisim(id_, x, y, ar, ek, tik=False, ad="", acik=False):
    """Küre içinde ar artı, ek eksi: karışık dizilir (sayılabilsin diye satırlar hâlinde)."""
    n = ar + ek; yer = {6: [2, 2, 2], 8: [2, 4, 2]}[n]; L = []
    for i, k in enumerate(yer): L += [(x + (j - (k - 1) / 2) * 24, y + (i - 1) * 26) for j in range(k)]
    tur, a, e = [], ar, ek
    for i in range(n):
        art_ = (a >= e) if a and e and i % 2 == 0 else (a < e if a and e else a > 0)
        tur.append(art_); a, e = (a - 1, e) if art_ else (a, e - 1)
    return g(id_, kure(x, y, 58) + "".join(yuk(round(p[0], 1), p[1], t, 10) for p, t in zip(L, tur)) + (T(x, y + 82, ad, 20) if ad else ""), acik, tik)
def _say(id_, x, a, e, ad, renk): return g(id_, T(x, 212, f"{a} artı, {e} eksi", 14.5) + T(x, 234, ad, 16, renk))
S2 = svg("Yükleri say",
    g("t-bas", T(200, 40, "Artı mı fazla, eksi mi?", 18, SARI), True)
    + cisim("c1", 70, 130, 3, 3) + cisim("c2", 200, 130, 4, 2) + cisim("c3", 330, 130, 2, 4)
    + _say("l-1", 70, 3, 3, "nötr", "#fff") + _say("l-2", 200, 4, 2, "pozitif yüklü", "#ffb096") + _say("l-3", 330, 2, 4, "negatif yüklü", "#a5cfff")
    + cisim("kk", 70, 130, 5, 3, True, "K") + cisim("kl", 200, 130, 3, 5, True, "L") + cisim("km", 330, 130, 4, 4, True, "M"))

# ---------- 3. elektronlar yer değiştirir ----------
def kutu(x, ad): return f"<rect x='{x}' y='72' width='140' height='150' rx='18' fill='#46548c' stroke='#8fa0d8' stroke-width='2.5'/>" + T(x + 70, 60, ad, 18)
_gx = lambda x: [(x + 26, 100), (x + 26, 130), (x + 26, 160), (x + 26, 190)]
_ex = lambda x: [(x + 62, 100), (x + 62, 130), (x + 62, 160), (x + 62, 190)]
S3 = svg("Elektronlar yer değiştiriyor",
    g("ka", kutu(28, "A cismi") + eks(_ex(28)[2:], 11), True) + g("kb", kutu(232, "B cismi") + eks(_ex(232), 11), True)
    + g("arti", art(_gx(28) + _gx(232), 11), True)
    + g("e-ok", ok(150, 146, 236, 146, "#5aa9ff", 5))
    + goc("goc", [(_ex(28)[0], (232 + 100, 115)), (_ex(28)[1], (232 + 100, 146))], 11)
    + yazi("l-a", 98, 246, ["elektron kaybetti", "pozitif yüklü (+)"], 14.5, "#ffb096") + yazi("l-b", 302, 246, ["elektron kazandı", "negatif yüklü (−)"], 14.5, "#a5cfff")
    + yazi("t-elk", 200, 32, "elektriklenme", 19, SARI))

# ---------- 4. şimşek ve yıldırım ----------
_ev = "<rect x='62' y='214' width='54' height='40' fill='#d9a679'/><path d='M54,216 L89,188 L124,216 Z' fill='#b5503c'/><rect x='82' y='232' width='15' height='22' fill='#5a3a28'/>"
_agac = "<rect x='283' y='216' width='11' height='38' fill='#7a5236'/><circle cx='288' cy='198' r='26' fill='#3f8f52'/><circle cx='272' cy='212' r='15' fill='#3f8f52'/><circle cx='305' cy='212' r='15' fill='#3f8f52'/>"
S4 = svg("Şimşek ve yıldırım",
    "<path d='M0,250 Q110,236 210,250 T400,246 V278 A22,22 0 0 1 378,300 H22 A22,22 0 0 1 0,278 Z' fill='#2f5a3c'/>" + "".join(f"<path d='M{x},{y} l-4,12' stroke='#7fa6d8' stroke-width='2' stroke-linecap='round' opacity='.6'/>" for x, y in ((40, 150), (76, 170), (120, 150), (166, 176), (214, 196), (236, 160), (366, 196), (150, 212), (232, 222)))
    + g("ev", _ev, True) + g("agac", _agac, True)
    + g("ruzgar", "".join(f"<path d='M{x},{y} h34 q9,0 9,-8 q0,-7 -7,-7' fill='none' stroke='#dfe6ff' stroke-width='3' stroke-linecap='round'/>" for x, y in ((14, 40), (178, 34), (180, 106))))
    + g("simsek", simsek([(152, 82), (174, 94), (190, 76), (208, 100), (226, 80), (248, 92)]))
    + g("yildirim", simsek([(288, 112), (274, 134), (294, 142), (280, 164), (290, 174)], k=7))
    + g("bulut1", kay(bulut(100, 78, 1.05), 0, 0, -34), True) + g("bulut2", kay(bulut(292, 82, 1.05, "#76829f"), 0, 0, 30), True)
    + g("yukler", art([(62, 80), (84, 66), (108, 62), (130, 76)]) + eks([(84, 94), (112, 94)]) + art([(282, 66), (306, 68)]) + eks([(252, 94), (276, 98), (300, 98), (324, 94)]))
    + yazi("l-s", 200, 132, "şimşek", 18, "#ffe14d") + yazi("l-y", 316, 166, "yıldırım", 18, "#ffe14d", "start"))

IZLE = {
    "baslik": "Artı, eksi ve elektronların göçü",
    "hap": [{"i": 2, "c": "Pozitif ve negatif yük miktarı {eşitse|farklıysa} cisim nötrdür."},
            {"i": 5, "c": "Şimşek bulutlar arasında, yıldırım bulut ile {yeryüzü|başka bir bulut} arasında oluşur."}],
    "bolumler": [
        {"baslik": "Atomun içindeki yükler", "sahne": S1, "adimlar": [
            {"s": "Bu balon gibi bütün cisimler, çok sayıda atomdan oluşur. Bir atomun içine bakalım.", "vurgu": ["balon"], "isaret": "balon"},
            {"s": "Ortadaki çekirdekte protonlar var. Proton pozitif, yani artı yüklüdür.", "ac": ["buyut", "atom", "notron", "proton", "elektron", "l-p"], "vurgu": ["proton", "l-p"], "isaret": "l-p"},
            {"s": "Çekirdekte nötronlar da var. Nötron, elektrik yükü taşımaz.", "ac": ["l-n"], "vurgu": ["notron", "l-n"], "isaret": "l-n"},
            {"s": "Çekirdeğin çevresinde elektronlar var. Elektron negatif, yani eksi yüklüdür.", "ac": ["l-e"], "vurgu": ["elektron", "l-e"], "isaret": "l-e"},
            {"s": "Elektronlar, bir cisimden başka bir cisme geçebilir.", "kapa": ["l-p", "l-n", "elk0"], "ac": ["gezgin"], "yol": {"n": "gezgin", "p": ["y-git"]}},
            {"s": "Protonlar ise çekirdekte kalır, başka cisme geçmez.", "kapa": ["gezgin"], "vurgu": ["proton"], "isaret": "proton"},
            {"s": "Akılda kalsın: Proton artı, elektron eksi yüklüdür.", "isaret": "atom"}],
         "ozet": [1, 3, 4, 6],
         "ara": {"sonra": 3, "soru": "Elektrik yükü olmayan parçacık hangisi? Dokun.", "hedef": "notron", "dokun": ["proton", "notron", "elektron"]},
         "sor": {"soru": "Başka bir cisme geçebilen parçacık hangisi? Dokun.", "hedef": "elektron", "ad": "Elektron", "ipucu": "Parçacıkların yolculuğundan söz eden cümleyi hatırla."}},
        {"baslik": "Yükleri say", "sahne": S2, "adimlar": [
            {"s": "Bir cismin yükünü bulmak için artıları ve eksileri karşılaştırırız.", "ac": ["c1"], "isaret": "c1"},
            {"s": "Burada üç artı, üç eksi var. İkisi eşit. Bu cisim nötrdür.", "ac": ["l-1"], "vurgu": ["c1", "l-1"], "isaret": "l-1"},
            {"s": "Burada dört artı, iki eksi var. Artılar fazla. Bu cisim pozitif yüklüdür.", "ac": ["c2", "l-2"], "vurgu": ["c2", "l-2"], "isaret": "l-2"},
            {"s": "Burada iki artı, dört eksi var. Eksiler fazla. Bu cisim negatif yüklüdür.", "ac": ["c3", "l-3"], "vurgu": ["c3", "l-3"], "isaret": "l-3"},
            {"s": "Dikkat et: Nötr cisimde de yük vardır. Ama artılar ile eksiler eşittir.", "vurgu": ["c1"], "isaret": "c1"},
            {"s": "Akılda kalsın: Hangi yük fazlaysa, cisim o yükle yüklüdür.", "isaret": "t-bas"},
            {"s": "Şimdi sıra sende. Üç yeni küre geldi: K, L ve M.", "kapa": ["c1", "c2", "c3", "l-1", "l-2", "l-3"], "ac": ["kk", "kl", "km"], "isaret": None}],
         "ozet": [1, 2, 3, 5, 6],
         "ara": {"sonra": 2, "soru": "Nötr olan cisim hangisi? Dokun.", "hedef": "c1", "dokun": ["c1", "c2"]},
         "sor": {"soru": "Negatif yüklü küre hangisi? Dokun.", "hedef": "kl", "ad": "L küresi (3 artı, 5 eksi)", "ipucu": "Her küredeki artıları ve eksileri ayrı ayrı say."}},
        {"baslik": "Elektronlar yer değiştirir", "sahne": S3, "adimlar": [
            {"s": "A ve B cisimleri nötr. İkisinde de dört artı, dört eksi var.", "isaret": "ka"},
            {"s": "A cismindeki iki elektron, B cismine geçti.", "ac": ["e-ok"], "sinif": {"goc": "+b"}, "vurgu": ["goc"], "isaret": "goc"},
            {"s": "B cismi elektron kazandı. Eksileri artılarından fazla oldu. Artık negatif yüklü.", "kapa": ["e-ok"], "ac": ["l-b"], "vurgu": ["l-b"], "isaret": "l-b"},
            {"s": "A cismi elektron kaybetti. Artıları eksilerinden fazla kaldı. Artık pozitif yüklü.", "ac": ["l-a"], "vurgu": ["l-a"], "isaret": "l-a"},
            {"s": "Artılara bak: Protonlar yerinden hiç kıpırdamadı.", "vurgu": ["arti"], "isaret": "ka"},
            {"s": "Elektronların böyle yer değiştirmesine elektriklenme denir.", "ac": ["t-elk"], "vurgu": ["t-elk"], "isaret": "t-elk"},
            {"s": "Akılda kalsın: Elektriklenmede protonlar değil, elektronlar yer değiştirir.", "kapa": ["l-a", "l-b"], "isaret": "t-elk"}],
         "ozet": [1, 2, 3, 6],
         "ara": {"sonra": 3, "soru": "Elektron kazanan cisim hangisi? Dokun.", "hedef": "kb", "dokun": ["ka", "kb"]},
         "sor": {"soru": "Elektron veren cisim nasıl yüklenir?", "secenekler": ["Negatif", "Pozitif"], "dogru": 1, "ipucu": "A cisminden söz eden cümleleri hatırla."}},
        {"baslik": "Şimşek ve yıldırım", "sahne": S4, "adimlar": [
            {"s": "Fırtınalı bir gün. Hava akımı bulutları hareket ettiriyor.", "ac": ["ruzgar"], "sinif": {"bulut1": "+b", "bulut2": "+b"}, "isaret": "bulut1"},
            {"s": "Hareket eden bulutlarda sürtünme olur. Bulutlar böylece elektriklenir.", "kapa": ["ruzgar"], "ac": ["yukler"], "vurgu": ["yukler"], "isaret": "bulut2"},
            {"s": "Bulutlardaki elektrik yükleri birbirine aktarılınca şimşek oluşur.", "ac": ["simsek", "l-s"], "vurgu": ["simsek", "l-s"], "isaret": "l-s"},
            {"s": "Bazen de yük, bulut ile yeryüzü arasında aktarılır. Buna yıldırım denir.", "kapa": ["simsek", "l-s"], "ac": ["yildirim", "l-y"], "vurgu": ["yildirim", "l-y"], "isaret": "l-y"},
            {"s": "Kazağını giyerken duyduğun çıtırtı da elektriklenmedir. Ama çok daha küçüktür.", "kapa": ["yildirim", "l-y"], "isaret": None},
            {"s": "Akılda kalsın: Şimşek ve yıldırım, bulutların elektriklenmesiyle oluşur.", "isaret": "bulut1"}],
         "ozet": [1, 2, 3, 5],
         "ara": {"sonra": 2, "soru": "Hava akımının hareket ettirdiği hangisi? Dokun.", "hedef": "bulut1", "dokun": ["bulut1", "ev", "agac"], "es": {"bulut2": "bulut1", "yukler": "bulut1"}},
         "sor": {"soru": "Elektrik yükü, buluttan bir ağaca aktarıldı. Bu olay hangisidir?", "secenekler": ["Yıldırım", "Şimşek"], "dogru": 0, "ipucu": "Yükün nereden nereye gittiğini anlatan iki cümleyi hatırla."}},
    ],
    "kartlar": {
        "Elektrik Yükleri": {"bolum": 0, "kadar": 4, "vurgu": ["proton", "elektron"], "klip": [1, 4]},
        "Elektron Alışverişi": {"bolum": 2, "kadar": 2, "vurgu": ["goc"], "klip": [0, 5]},
        "Nötr Cisim": {"bolum": 1, "kadar": 2, "vurgu": ["c1"], "klip": [0, 2]},
        "Pozitif Yüklü Cisim": {"bolum": 1, "kadar": 3, "vurgu": ["c2"], "klip": [2, 4]},
        "Negatif Yüklü Cisim": {"bolum": 1, "kadar": 4, "vurgu": ["c3"], "klip": [2, 5]},
        "Şimşek ve Yıldırım": {"bolum": 3, "kadar": 4, "vurgu": ["yildirim"], "klip": [1, 4]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
