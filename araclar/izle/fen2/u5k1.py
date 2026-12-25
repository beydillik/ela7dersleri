# Fen 2. dönem u5k1 — Atomun Yapısı · İzle verisi (kitap s. 46–49)
# Kaynak: kum havuzu örneği s. 46–47; atom tanımı, parçacıklar ve yükleri s. 47; kütle, iki kısım, kimlik, katman, yarıçap s. 48; özellik tablosu s. 49.
# Kitap dışı basitleştirme: 3 proton, 4 nötron, 3 elektronlu atom modeli (adı söylenmez); boyutlar ölçekli değil; elektronlar görülsün diye yavaş döner.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_u5a.py")).items() if not k.startswith("__")})
import random

_r = random.Random(3)
_tane = "".join(f"<path transform='translate({x} {y}) rotate({_r.randint(0, 90)}) scale({_r.uniform(.8, 1.15):.2f})' d='M-8,-3 L-3,-8 L5,-7 L8,0 L4,7 L-5,6 Z' fill='{_r.choice(['#e8c27a', '#d9ab5c', '#f0d397'])}' stroke='#a87b35' stroke-width='1'/>"
                for x, y in [(-30, -24), (-12, -30), (8, -28), (27, -22), (-38, -5), (-18, -10), (2, -9), (22, -4), (39, -3), (-29, 13), (-9, 10), (11, 13), (31, 15), (-17, 30), (4, 32), (22, 31)])
_atomlar = "".join(top("X", x, y, .8) for x, y in [(-29, -20), (-10, -20), (9, -20), (28, -20), (-38, -3), (-19, -3), (0, -3), (19, -3), (38, -3), (-29, 14), (-10, 14), (9, 14), (28, 14), (-19, 31), (0, 31), (19, 31)])
_mercek = lambda ic, r=52: f"<circle r='{r}' fill='#2a3563' stroke='#ffd166' stroke-width='3'/>{ic}"
KUM = svg("Kum havuzu, kum taneleri ve atomlar",
    g("havuz", tasi(72, 128, "<path d='M-52,-8 Q-20,-34 0,-22 Q26,-36 52,-8 Z' fill='#e8c27a'/><rect x='-56' y='-10' width='112' height='32' rx='5' fill='#b5723c' stroke='#8a5327' stroke-width='2'/><path d='M-56,6 H56' stroke='#8a5327' stroke-width='1.5'/>"
      "<path d='M16,-50 L30,-50 L27,-27 L19,-27 Z' fill='#ff6b6b'/><path d='M16,-50 Q23,-62 30,-50' fill='none' stroke='#fff' stroke-width='2'/>"), acik=True)
    + g("ok1", ok(130, 120, 146, 120)) + g("b1", tasi(204, 118, _mercek(_tane))) + g("ok2", ok(262, 120, 278, 120)) + g("b2", tasi(336, 118, _mercek(_atomlar)))
    + etk("l-havuz", 72, 192, "Kum havuzu") + etk("l-tane", 204, 192, "Kum taneleri") + etk("l-atom", 336, 192, "Atomlar", renk="#ffd166")
    + g("parcalar", tasi(100, 244, parca(0, 0, 17, "p")) + tasi(200, 244, parca(0, 0, 17, "n")) + tasi(300, 244, parca(0, 0, 11, "e")))
    + etk("l-par", 200, 284, "proton &#160; · &#160; nötron &#160; · &#160; elektron", boy=14))

_p, _n = cekirdek(10)
YK = 2.2
ATOM = svg("Atom modeli: çekirdek ve katmanlar",
    f"<g id='kamera' class='iz-kamera' style='--yakin: scale({YK}) translate({200 / YK - 200:.1f}px, {150 / YK - 150:.1f}px)'><g transform='translate(200 150)'>"
    + g("kat", g("kat2", halka(112), acik=True, tik=True) + g("kat1", halka(66), acik=True, tik=True), acik=True)
    + g("cek", "<circle r='33' fill='#ffd166' fill-opacity='.14'/>" + g("not", _n, acik=True, tik=True) + g("pro", _p, acik=True, tik=True), acik=True, tik=True)
    + g("elk", donen(66, (30, 210), 16) + donen(112, (300,), 26), acik=True)
    + g("yari", f"<line x1='0' y1='0' x2='-79.2' y2='79.2' stroke='#ffd166' stroke-width='3'/><circle r='3.5' fill='#ffd166'/><circle cx='-79.2' cy='79.2' r='3.5' fill='#ffd166'/>")
    + "</g></g>"
    + etk("l-cek", 48, 60, "Çekirdek", (174, 134), (78, 66)) + etk("l-kat", 352, 60, "Katmanlar", (296, 94), (336, 66))
    + etk("l-pro", 334, 170, ["Proton", "artı (+) yüklü"], (262, 170), (296, 170), renk="#ffb08f") + etk("l-not", 70, 128, ["Nötron", "yüksüz"], (138, 128), (102, 128), renk="#d5dbe8")
    + etk("l-elk", 56, 42, ["Elektron", "eksi (−) yüklü"], renk="#9ccbff") + etk("l-son", 48, 246, ["Son katman", "yarıçap"], renk="#ffd166")
    + etk("l-kutle", 200, 30, "Kütlenin neredeyse tamamı burada", renk="#ffd166"))

_terazi = lambda sol, sag: "<path d='M0,46 V-4 M-62,-4 H62 M-22,48 H22' stroke='#c9d3f2' stroke-width='4' stroke-linecap='round'/><path d='M-62,-4 L-84,22 H-40 Z M62,-4 L40,22 H84 Z' fill='none' stroke='#9fb0e0' stroke-width='1.6'/><path d='M-88,22 H-36 Q-62,40 -88,22 Z M36,22 H88 Q62,40 36,22 Z' fill='#7d9bff'/>" + tasi(-62, 10, sol) + tasi(62, 10, sag)
_yigin = "".join(f"<circle cx='{x}' cy='{y}' r='2.2' fill='{ELK}'/>" for x, y in [(-14, 9), (-9, 9), (-4, 9), (1, 9), (6, 9), (11, 9), (-11, 5), (-6, 5), (-1, 5), (4, 5), (9, 5), (-8, 1), (-3, 1), (2, 1), (7, 1), (-5, -3), (0, -3), (5, -3), (-2, -7), (3, -7)])
GOREV = svg("Proton, nötron ve elektronun görevleri",
    g("k-pro", tasi(75, 62, "<circle r='34' fill='#2a3563'/>" + parca(0, 0, 22, "p"))) + g("k-not", tasi(200, 62, "<circle r='34' fill='#2a3563'/>" + parca(0, 0, 22, "n"))) + g("k-elk", tasi(325, 62, "<circle r='34' fill='#2a3563'/>" + parca(0, 0, 13, "e")))
    + etk("l-pro", 75, 116, "Proton") + etk("l-not", 200, 116, "Nötron") + etk("l-elk", 325, 116, "Elektron")
    + g("g-kimlik", ok(75, 126, 75, 154) + tasi(75, 188, "<rect x='-40' y='-27' width='80' height='54' rx='7' fill='#f5f6fa'/><circle cx='-22' cy='-8' r='9' fill='#ff7a4d'/><path d='M-36,16 Q-22,-2 -8,16 Z' fill='#ff7a4d'/><path d='M2,-12 H32 M2,-1 H32 M2,10 H22' stroke='#5c677d' stroke-width='4' stroke-linecap='round'/>") + yaz(75, 238, "Atomun kimliği", 14, "#ffd166", True))
    + g("ter1", tasi(232, 190, _terazi(parca(0, 0, 12, "p"), parca(0, 0, 12, "n"))) + yaz(232, 262, "hemen hemen eşit", 13, "#c9d3f2"))
    + g("ter2", tasi(232, 190, _terazi(_yigin, parca(0, 0, 12, "p"))) + yaz(232, 262, "yaklaşık 2000 elektron = 1 proton", 13, "#c9d3f2"))
    + g("g-kutle", "<path d='M108,132 V145 H200 V126' fill='none' stroke='#ffd166' stroke-width='3'/>" + ok(196, 146, 196, 164) + tasi(196, 194, "<path d='M-24,24 L-17,-10 H17 L24,24 Z' fill='#9fb0e0'/><circle cy='-16' r='7' fill='none' stroke='#9fb0e0' stroke-width='4'/>") + yaz(196, 194 + 14, "kg", 14, "#1b2340", True) + yaz(196, 238, "Atomun kütlesi", 14, "#ffd166", True))
    + g("g-yari", ok(325, 126, 325, 142) + tasi(325, 184, "<circle r='34' fill='none' stroke='#7d9bff' stroke-width='2' stroke-dasharray='5 4'/><circle r='4' fill='#ff7a4d'/><path d='M0,0 H34' stroke='#ffd166' stroke-width='3'/>") + yaz(318, 238, "Atomun yarıçapı", 14, "#ffd166", True)))

IZLE = {
    "baslik": "Atomun içine yolculuk",
    "hap": [{"i": 2, "c": "Proton ve nötron {çekirdekte|katmanlarda} bulunur."}, {"i": 4, "c": "Atomun kimliğini {proton|nötron} belirler."}],
    "bolumler": [
        {"baslik": "Kum tanesinden atoma", "sahne": KUM, "adimlar": [
            {"s": "Bir kum havuzu düşün. Uzaktan bakınca tek parça gibi görünür.", "ac": ["l-havuz"], "vurgu": ["havuz"], "isaret": "havuz"},
            {"s": "Yakından bakınca görürsün: Havuz, bir araya gelmiş kum tanelerinden oluşur.", "ac": ["ok1", "b1", "l-tane"], "vurgu": ["b1"], "isaret": "b1"},
            {"s": "Maddeler de böyledir. Çok küçük taneciklerin bir araya gelmesiyle oluşurlar.", "ac": ["ok2", "b2"], "vurgu": ["b2"], "isaret": "b2"},
            {"s": "Maddeleri oluşturan bu taneciklere atom denir. Atomlar mikroskopla bile göremeyeceğin kadar küçüktür.", "ac": ["l-atom"], "vurgu": ["b2", "l-atom"], "isaret": "b2"},
            {"s": "Atom da kendinden küçük parçacıklardan oluşur: proton, nötron ve elektron.", "ac": ["parcalar", "l-par"], "vurgu": ["parcalar"], "isaret": "l-par"},
            {"s": "Akılda kalsın: Kum taneleri havuzu, atomlar da maddeleri oluşturur.", "kapa": ["parcalar", "l-par"], "vurgu": ["b1", "b2"], "isaret": "b2"}],
         "ozet": [2, 3, 4, 5],
         "sor": {"soru": "Atomun içinde daha küçük parçacıklar var mı?", "secenekler": ["Evet, vardır", "Hayır, atom en küçük parçadır"], "dogru": 0, "ipucu": "“Parçacık” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Atomun merkezi: çekirdek", "sahne": ATOM, "adimlar": [
            {"s": "Bu bir atom modeli. Atom iki kısımdan oluşur: ortada çekirdek, çevresinde katmanlar.", "ac": ["l-cek", "l-kat"], "vurgu": ["l-cek", "l-kat"], "isaret": "cek"},
            {"s": "Önce merkeze yaklaşalım. Çekirdeğin içinde iki çeşit parçacık var: proton ve nötron.", "kapa": ["l-cek", "l-kat", "kat", "elk"], "sinif": {"kamera": "+yakin"}, "isaret": None, "sure": 4200},
            {"s": "Protonlar pozitif, yani artı yüklüdür.", "ac": ["l-pro"], "vurgu": ["pro", "l-pro"], "isaret": "l-pro"},
            {"s": "Nötronlar ise yüksüzdür. Yüksüz parçacıklara nötr de denir.", "ac": ["l-not"], "vurgu": ["not", "l-not"], "isaret": "l-not"},
            {"s": "Atomun kütlesinin neredeyse tamamını çekirdek oluşturur.", "ac": ["l-kutle"], "vurgu": ["cek", "l-kutle"], "isaret": "l-kutle"},
            {"s": "Akılda kalsın: Proton artı yüklü, nötron yüksüzdür. İkisi de çekirdektedir.", "kapa": ["l-kutle"], "vurgu": ["pro", "not"], "isaret": "l-pro"}],
         "ozet": [0, 1, 4, 5],
         "ara": {"sonra": 3, "soru": "Yükü olmayan parçacık hangisi? Dokun.", "hedef": "not", "dokun": ["pro", "not"]},
         "sor": {"soru": "Atomun kütlesinin neredeyse tamamı nerededir?", "secenekler": ["Katmanlarda", "Çekirdekte"], "dogru": 1, "ipucu": "“Kütlesinin neredeyse tamamı” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Elektronlar ve katmanlar", "sahne": ATOM, "adimlar": [
            {"s": "Şimdi çekirdeğin çevresine bakalım. Burada elektronlar var.", "ac": ["l-elk"], "vurgu": ["elk"], "isaret": "l-elk"},
            {"s": "Elektronlar negatif, yani eksi yüklüdür.", "vurgu": ["elk", "l-elk"], "isaret": "l-elk"},
            {"s": "Çekirdeğin etrafında çok hızlı hareket ederler. Bu yüzden yerleri tam olarak tespit edilemez.", "vurgu": ["elk"], "isaret": "l-elk"},
            {"s": "Ama bulunma ihtimallerinin fazla olduğu yerler vardır. Bu alanlara katman denir.", "kapa": ["l-elk"], "ac": ["l-kat"], "vurgu": ["kat", "l-kat"], "isaret": "l-kat"},
            {"s": "Elektronların bulunabildiği son katman, atomun yarıçapını belirler.", "ac": ["yari", "l-son"], "vurgu": ["kat2", "l-son"], "isaret": "l-son"},
            {"s": "Akılda kalsın: Elektronlar eksi yüklüdür ve katmanlarda bulunur.", "kapa": ["yari", "l-son"], "ac": ["l-elk"], "vurgu": ["elk"], "isaret": "l-elk"}],
         "ozet": [1, 3, 4, 5],
         "ara": {"sonra": 3, "soru": "Elektronların bulunduğu yer hangisi? Dokun.", "hedef": "kat", "dokun": ["cek", "kat"], "es": {"elk": "kat"}},
         "sor": {"soru": "Atomun yarıçapını belirleyen yere dokun.", "hedef": "kat2", "ad": "Son katman", "ipucu": "“Yarıçap” sözünün geçtiği cümleyi hatırla."}},
        {"baslik": "Hangi parçacık neyi belirler?", "sahne": GOREV, "bas": {"ac": ["k-pro", "k-not", "k-elk", "l-pro", "l-not", "l-elk"]}, "adimlar": [
            {"s": "Bu üç parçacığın atomda farklı görevleri var. Protonla başlayalım.", "vurgu": ["k-pro"], "isaret": "k-pro"},
            {"s": "Atomun kimliğini proton belirler. Farklı maddelerin atomlarında proton sayıları da farklıdır.", "ac": ["g-kimlik"], "vurgu": ["k-pro", "g-kimlik"], "isaret": "g-kimlik"},
            {"s": "Şimdi tartalım. Proton ile nötronun kütlesi hemen hemen eşittir.", "ac": ["ter1"], "vurgu": ["ter1"], "isaret": "ter1"},
            {"s": "Elektron ise çok hafiftir. Yaklaşık iki bin elektron, bir proton kadar gelir.", "kapa": ["ter1"], "ac": ["ter2"], "vurgu": ["ter2"], "isaret": "ter2"},
            {"s": "Bu nedenle atomun kütlesini proton ve nötron belirler.", "kapa": ["ter2"], "ac": ["g-kutle"], "vurgu": ["k-pro", "k-not", "g-kutle"], "isaret": "g-kutle"},
            {"s": "Atomun yarıçapını ise katmanlardaki elektronlar belirler.", "ac": ["g-yari"], "vurgu": ["k-elk", "g-yari"], "isaret": "g-yari"},
            {"s": "Akılda kalsın: Kimlik protondan, kütle proton ve nötrondan, yarıçap elektronlardan gelir.", "vurgu": ["g-kimlik", "g-kutle", "g-yari"], "isaret": "g-kutle"}],
         "ozet": [1, 3, 4, 6],
         "ara": {"sonra": 4, "soru": "Atomun kimliğini hangisi belirliyordu? Dokun.", "hedef": "k-pro", "dokun": ["k-pro", "k-not", "k-elk"], "gizle": ["g-kimlik", "g-kutle"]},
         "sor": {"soru": "Bir proton mu daha ağırdır, bir elektron mu?", "secenekler": ["Elektron", "Proton"], "dogru": 1, "ipucu": "Tartıdan söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Atom": {"bolum": 0, "kadar": 4, "vurgu": ["b2", "l-atom"], "klip": [1, 5]},
        "Çekirdek": {"bolum": 1, "kadar": 1, "vurgu": ["cek", "l-cek"], "klip": [0, 2]},
        "Proton": {"bolum": 1, "kadar": 3, "vurgu": ["pro", "l-pro"], "klip": [1, 3]},
        "Nötron": {"bolum": 1, "kadar": 4, "vurgu": ["not", "l-not"], "klip": [1, 4]},
        "Elektron": {"bolum": 2, "kadar": 3, "vurgu": ["elk", "l-elk"], "klip": [0, 3]},
        "Katman": {"bolum": 2, "kadar": 4, "vurgu": ["kat", "l-kat"], "klip": [2, 5]},
    },
}
IZLE["sesHazir"] = True   # Kemal animasyonu onayladı (25 Aralık 2026)
