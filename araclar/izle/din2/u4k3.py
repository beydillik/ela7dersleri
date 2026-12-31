# Din Kültürü 2. dönem u4k3 — Mekke'de Zor Yıllar · İzle verisi (kitap s. 128–129)
# Kaynak: s. 128 (Habeşistan'a hicret 615, Necaşi Ashame, Hz. Osman'ın haberi, ikinci grup, müşriklerin heyeti; Hz. Hamza ve Hz. Ömer), s. 129 (boykot, Kâbe duvarına asılan karar, üç yıl; Hüzün Yılı 620).
# Harita kabaca çizildi; kitap yolun nasıl geçildiğini anlatmıyor, bu yüzden gemi çizilmedi. "İşkence" → "çok kötü davranılıyordu" (yaş için yumuşatıldı). Kral ve sahabe çizilmez. Hüzün Yılı'nda iki kandil simgedir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_mekke.py")).items() if not k.startswith("__")})
P = _H["gorunum"](30, 53.5, 27, 9.4, 0, 400, 0, 300); yd = _H["yol_d"]
ADEN = [(43.3, 12.7), (43.1, 11.6), (45, 10.6), (48, 11.1), (51.2, 11.9), (54, 11.6), (54, 17.2), (52.2, 15.8), (48.5, 14.1), (45, 12.9)]
HAB = [(36.6, 14.6), (38.2, 15.2), (39.6, 14.9), (40.8, 13.6), (41.4, 11.8), (39.8, 10.4), (37.4, 10.5), (36.1, 12.2)]
mk, hb = P(39.83, 21.42), P(38.6, 12.9)
YOL = f"M{mk[0]:.0f},{mk[1] + 8:.0f} Q{mk[0] - 26:.0f},{mk[1] + 50:.0f} {mk[0] - 10:.0f},{mk[1] + 82:.0f} T{hb[0] + 6:.0f},{hb[1] - 16:.0f}"
HRT = (f"<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Mekke ve Habeşistan haritası'><rect width='400' height='300' fill='#d8c99c'/><path d='{yd(P, _H['KIZILDENIZ'])}' fill='#2b5d8e' stroke='#7e6f48' stroke-width='1.4'/><path d='{yd(P, _H['BASRA_K'])}' fill='#2b5d8e' stroke='#7e6f48' stroke-width='1.4'/><path d='{yd(P, ADEN)}' fill='#2b5d8e' stroke='#7e6f48' stroke-width='1.4'/>"
       + f"<g id='habes' data-tik='1'><path d='{yd(P, HAB)}' fill='#b98f4a' stroke='#7c5c38' stroke-width='2' stroke-linejoin='round'/>" + koy(saray(), hb[0], hb[1] + 26, .52) + "</g>"
       + f"<g id='mekke' data-tik='1'><circle cx='{mk[0] + 16:.0f}' cy='{mk[1]:.0f}' r='26' fill='#fff' fill-opacity='0'/>" + koy(kabe(), mk[0] + 18, mk[1] + 14, .5) + "</g>" + f"<g id='yemen' data-tik='1'><circle cx='252' cy='204' r='26' fill='#fff' fill-opacity='0'/>" + koy(tasev(), 252, 220, .8) + "</g>"
       + e("mekke", mk[0] + 64, mk[1] + 4, "Mekke", 15) + e("habes", hb[0] - 4, hb[1] + 46, "Habeşistan", 15) + lbl("y-kd", 70, 142, ["Kızıldeniz"], 13, "#9fd8ff", gizli=False)
       + g("baski", koy(bulut("#7d4a4a"), mk[0] + 6, mk[1] - 22, 1.25)) + g("izin", f"<rect x='246' y='116' width='146' height='56' rx='10' fill='{KOYU}' fill-opacity='.92' stroke='{SARI}' stroke-width='1.6'/>" + T(319, 139, "Hicret:", 15, SARI) + T(319, 159, "başka yere göçmek", 13))
       + g("adil", koy(f"<circle r='24' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + terazi("#ffd166", .85), 48, 250) + T(48, 291, "adil kral", 14, KOYU)) + ize("rota", YOL) + g("yil", koy(yaprak("615", "yılı"), 330, 180, 1.35)) + g("ilk", plaka(336, 214, "ilk hicret", 112, SARI, 16))
       + bant("HABEŞİSTAN YOLU") + "</svg>")

SRY = sahne("Habeşistan kralının sarayı", g("saray", koy(saray(), 318, 246, 1.25), gizli=False, tik=True, alan=(238, 122, 158, 126)) + e("saray", 318, 268, "Necaşi Ashame", 15) + g("musluman", koy(cadir("#f4f7ff"), 58, 200, .95) + koy(cadir("#e4efda"), 110, 194, .85), tik=True, alan=(28, 156, 110, 48)) + e("musluman", 96, 220, "Müslümanlar", 14)
    + g("haber", koy(balon("#fff", T(0, -16, "İyi karşılandılar", 12.5, KOYU)), 0, 0, 1).replace("M-20,-34 H20 Q26,-34 26,-28 V-14 Q26,-8 20,-8", "M-58,-34 H58 Q64,-34 64,-28 V-14 Q64,-8 58,-8").replace("H-20 Q-26,-8 -26,-14 V-28 Q-26,-34 -20,-34", "H-58 Q-64,-8 -64,-14 V-28 Q-64,-34 -58,-34").replace("translate(0 0) scale(1)", "translate(112 138) scale(1.35)"))
    + g("ikinci", koy(cadir("#fbe9c8"), 164, 200, .95) + koy(tikli(0, 0, 10), 164, 154)) + nesne("heyet", 44, 288, koy(deve("#5c677d"), 0, 0, 1.1).replace("scale(1.1)", "scale(-1.1 1.1)") + "<rect x='-42' y='-54' width='84' height='56' fill='#fff' fill-opacity='0'/>") + nesne("donen", 176, 288, koy(deve("#5c677d"), 0, 0, 1.1)) + e("heyet", 306, 290, "Mekkelilerin heyeti", 14)
    + "<path id='y-git' d='M44,288 L176,288' fill='none' stroke='none'/><path id='y-don' d='M176,288 L44,288' fill='none' stroke='none'/>"
    + g("istek", koy(ferman(), 234, 288, 1.1)) + g("hayir", f"<circle cx='308' cy='80' r='26' fill='{KOYU}' stroke='#ff8a8a' stroke-width='3'/><path d='M297,69 L319,91 M319,69 L297,91' stroke='#ff8a8a' stroke-width='6' stroke-linecap='round'/>")
    + bant("NECAŞİ ASHAME'NİN ÜLKESİNDE"), yer=236, gok="#7fb0d6", cim="#8fae6a")

BOY = sahne("Boykot yılları", g("mahalle", koy(tasev(), 56, 262, 1.15) + koy(tasev("#d9bd8c"), 112, 250, 1) + koy(tasev("#e8b98a"), 44, 206, .85) + koy(tasev("#cfd9b0"), 100, 200, .85), gizli=False, tik=True, alan=(14, 158, 134, 106))
    + e("mahalle", 82, 286, "Haşimoğulları", 14) + g("kabe", koy(kabe(), 226, 262, 1.7), gizli=False, tik=True, alan=(168, 150, 118, 114)) + g("pazar", koy(pazar(), 346, 262, 1.3), gizli=False, tik=True, alan=(304, 200, 84, 64))
    + g("guc", plaka(110, 66, "Hz. Hamza", 130) + plaka(264, 66, "Hz. Ömer", 130) + koy(tikli(0, 0, 11), 187, 62)) + g("ofke", koy(bulut("#7d4a4a"), 340, 124, 1.3)) + g("duvar", "<path d='M156,150 V270' stroke='#e0565b' stroke-width='7' stroke-linecap='round' stroke-dasharray='14 11'/>" + koy(f"<circle r='17' fill='{KOYU}' stroke='#ff8a8a' stroke-width='3'/><path d='M-7,-7 L7,7 M7,-7 L-7,7' stroke='#ff8a8a' stroke-width='5' stroke-linecap='round'/>", 156, 136))
    + g("boykot", plaka(200, 66, "Boykot: ilişkileri kesmek", 220, SARI, 16)) + g("karar", koy(ferman(), 196, 232, 1.35)) + g("uc", "".join(koy(yaprak(str(i + 1), "yıl"), 138 + 62 * i, 104, .85) for i in range(3)))
    + bant("BOYKOT YILLARI"), yer=252, gok="#6d86b5", cim="#c9a56b")

HUZ = sahne("Hüzün Yılı", yildiz(((40, 66, 1.6), (110, 48, 2), (280, 52, 1.6), (364, 84, 1.8))) + f"<rect x='34' y='226' width='332' height='12' rx='4' fill='#8a5a2e' stroke='{KOYU}'/><path d='M58,238 V286 M342,238 V286' stroke='#6b4a2b' stroke-width='9'/>"
    + g("bitti", koy(ferman(), 200, 176, 1.5) + "<path d='M168,190 L232,118' stroke='#57d68d' stroke-width='7' stroke-linecap='round'/>" + plaka(200, 98, "boykot bitti", 126, "#8fe0b0", 15))
    + g("k1", koy(kandil(), 96, 226, 1.7), gizli=False, alan=(52, 146, 90, 80)) + g("k2", koy(kandil(), 304, 226, 1.7), gizli=False, alan=(260, 146, 90, 80)) + g("s1", f"<rect x='54' y='140' width='92' height='86' fill='{GECE}'/>" + koy(kandil(False), 96, 226, 1.7)) + g("s2", f"<rect x='262' y='140' width='92' height='86' fill='{GECE}'/>" + koy(kandil(False), 304, 226, 1.7))
    + e("k1", 96, 262, ["Ebu Talib", "amcası"], 15) + e("k2", 304, 262, ["Hz. Hatice", "eşi"], 15) + g("yil", koy(yaprak("620", "yılı"), 200, 224, 1.5), alan=(152, 128, 96, 98)) + g("ad", plaka(200, 104, "Hüzün Yılı", 140, SARI, 18)) + bant("İKİ BÜYÜK KAYIP"), yer=262, gok=GECE, cim="#2a2140")

IZLE = {
    "baslik": "Müslümanlar Mekke'de neler yaşadı?",
    "hap": [{"i": 0, "c": "İslam tarihindeki ilk hicret {Habeşistan'a|Taif'e} yapıldı."}, {"i": 3, "c": "Boykot {üç|on} yıl sürdü."}],
    "bolumler": [
        {"baslik": "Habeşistan yolu", "sahne": HRT, "adimlar": [
            {"s": "İslam yayıldıkça Mekke'deki baskı da arttı. Müslümanlara çok kötü davranılıyordu.", "ac": ["e-mekke", "baski"], "vurgu": ["mekke"], "isaret": "mekke"},
            {"s": "Hazreti Muhammed buna çok üzüldü. Bazı Müslümanların Habeşistan'a hicret etmesine izin verdi.", "ac": ["izin", "e-habes"], "vurgu": ["izin"], "isaret": "habes"},
            {"s": "Çünkü Habeşistan'ı Necaşi Ashame adında adil bir kral yönetiyordu.", "ac": ["adil"], "vurgu": ["habes", "adil"], "isaret": "habes"},
            {"s": "İlk grup, 615 yılında Habeşistan'a gitti.", "kapa": ["izin", "baski"], "ac": ["rota", "yil"], "vurgu": ["yil"], "isaret": "yil"},
            {"s": "Bu, İslam tarihindeki ilk hicret olarak kabul edilir.", "ac": ["ilk"], "vurgu": ["ilk"], "isaret": "ilk"},
            {"s": "Akılda kalsın: Adaletli bir ülke, zor durumdaki insanlara kapısını açtı.", "kapa": ["yil", "ilk", "adil"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4],
         "ara": {"sonra": 2, "soru": "Adil kralın ülkesi hangisi? Dokun.", "hedef": "habes", "dokun": ["habes", "mekke", "yemen"], "gizle": ["adil", "izin", "baski"]},
         "sor": {"soru": "Müslümanlar Habeşistan'a niçin gitti?", "secenekler": ["Ticaret yapmak için", "Baskıdan kurtulmak için"], "dogru": 1, "ipucu": "Mekke'deki baskıdan söz eden cümleyi hatırla."}},
        {"baslik": "Necaşi'nin kararı", "sahne": SRY, "adimlar": [
            {"s": "Hazreti Osman bir süre sonra Mekke'ye döndü. Müslümanların orada iyi karşılandığını anlattı.", "ac": ["musluman", "e-musluman", "haber"], "vurgu": ["haber"], "isaret": "haber"},
            {"s": "Bunun üzerine ikinci bir grup daha Habeşistan'a hicret etti.", "kapa": ["haber"], "ac": ["ikinci"], "vurgu": ["ikinci"], "isaret": "ikinci"},
            {"s": "Mekkeli müşrikler, Müslümanları geri getirmek için bir heyet gönderdi. Müşrik, Allah'a ortak koşan kişidir.", "ac": ["heyet", "e-heyet"], "yol": {"n": "heyet", "p": ["y-git"]}, "isaret": None},
            {"s": "Heyet, Müslümanları Necaşi'den istedi.", "kapa": ["e-heyet"], "ac": ["istek", "e-saray"], "vurgu": ["istek"], "isaret": "saray"},
            {"s": "Necaşi ise onları teslim etmedi. Heyet eli boş döndü.", "kapa": ["istek", "heyet"], "ac": ["hayir", "donen"], "vurgu": ["saray"], "yol": {"n": "donen", "p": ["y-don"]}, "isaret": None},
            {"s": "Akılda kalsın: Necaşi, güçlülerin isteğine göre değil, adalete göre davrandı.", "kapa": ["hayir", "donen"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4],
         "ara": {"sonra": 2, "soru": "Müslümanları kimler geri istedi? Dokun.", "hedef": "heyet", "dokun": ["heyet", "saray", "musluman"], "gizle": ["ikinci"]},
         "sor": {"soru": "Habeşistan'daki Müslümanlara ne oldu?", "secenekler": ["Güven içinde orada kaldılar", "Heyetle birlikte Mekke'ye döndüler"], "dogru": 0, "ipucu": "Necaşi'nin kararından söz eden cümleyi hatırla."}},
        {"baslik": "Boykot yılları", "sahne": BOY, "adimlar": [
            {"s": "Hazreti Hamza ve Hazreti Ömer de Müslüman oldu. Bu, Müslümanlara büyük güç kattı.", "ac": ["guc"], "vurgu": ["guc"], "isaret": "guc"},
            {"s": "Müşrikler bundan rahatsız oldu. Müslümanları ve Haşimoğulları'nı cezalandırmak istediler.", "kapa": ["guc"], "ac": ["ofke", "e-mahalle"], "vurgu": ["mahalle"], "isaret": "mahalle"},
            {"s": "Haşimoğulları, Hazreti Muhammed'in akrabalarıydı.", "vurgu": ["mahalle"], "isaret": "mahalle"},
            {"s": "Müşrikler onlarla bütün ilişkileri kesti. Buna boykot denir.", "ac": ["duvar", "boykot"], "vurgu": ["boykot"], "isaret": "duvar"},
            {"s": "Aldıkları kararları Kâbe'nin duvarına astılar.", "ac": ["karar"], "vurgu": ["karar"], "isaret": "karar"},
            {"s": "Boykot üç yıl sürdü. Bu, çok zor bir dönemdi.", "kapa": ["boykot", "ofke"], "ac": ["uc"], "vurgu": ["uc"], "isaret": "uc"},
            {"s": "Akılda kalsın: Bu yıllarda Müslümanlar maddi ve manevi sıkıntı çekti.", "kapa": ["uc", "karar", "duvar"], "isaret": "t-bas"}],
         "ozet": [1, 3, 5],
         "ara": {"sonra": 3, "soru": "İlişkilerin kesildiği aile nerede oturuyor? Dokun.", "hedef": "mahalle", "dokun": ["mahalle", "kabe", "pazar"], "gizle": ["duvar"]},
         "sor": {"soru": "Boykot kararları nereye asıldı? Dokun.", "hedef": "kabe", "ad": "Kâbe'nin duvarı", "ipucu": "Kararların asıldığını anlatan cümleyi hatırla."}},
        {"baslik": "Hüzün Yılı", "sahne": HUZ, "adimlar": [
            {"s": "Sonunda boykot bitti. Müslümanlar sevindi.", "ac": ["bitti"], "vurgu": ["bitti"], "isaret": "bitti"},
            {"s": "Sekiz ay kadar sonra, 620 yılında, iki büyük kayıp yaşandı.", "kapa": ["bitti"], "ac": ["yil"], "vurgu": ["yil"], "isaret": "yil"},
            {"s": "Ebu Talib ve Hazreti Hatice kısa süre arayla vefat etti. Amcası Ebu Talib, her zaman Hazreti Muhammed'in yanında olmuş, ona destek vermişti.", "ac": ["s1", "e-k1"], "isaret": "k1"},
            {"s": "Eşi Hazreti Hatice ise dert ortağı ve şefkatli bir hayat arkadaşıydı.", "ac": ["s2", "e-k2"], "isaret": "k2"},
            {"s": "Hazreti Muhammed çok üzüldü. Bu yıla, Hüzün Yılı adı verildi.", "ac": ["ad"], "vurgu": ["ad"], "isaret": "ad"},
            {"s": "Akılda kalsın: Sevdiklerini kaybetmek herkesi üzer. Hazreti Muhammed de üzüldü.", "kapa": ["ad"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Hüzün Yılı'ndan kısa süre önce hangi zor dönem bitmişti?", "secenekler": ["Cahiliye Dönemi", "Boykot"], "dogru": 1, "ipucu": "Müslümanların sevindiği cümleyi hatırla."}},
    ],
    "kartlar": {
        "Habeşistan'a Hicret": {"bolum": 0, "kadar": 5, "vurgu": ["ilk"], "klip": [1, 5]},
        "Necaşi Ashame": {"bolum": 1, "kadar": 5, "vurgu": ["saray"], "klip": [2, 5]},
        "Hz. Hamza ve Hz. Ömer": {"bolum": 2, "kadar": 1, "vurgu": ["guc"], "klip": [0, 2]},
        "Boykot Yılları": {"bolum": 2, "kadar": 5, "vurgu": ["karar"], "klip": [3, 6]},
        "Hüzün Yılı": {"bolum": 3, "kadar": 5, "vurgu": ["ad"], "klip": [1, 5]},
    },
}
