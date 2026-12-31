# Teknoloji ve Tasarım 2. dönem u9k5 — Akıllı Ürünler ve Tasarım · İzle verisi (31 Aralık 2026)
# Kaynak: MEB Öğretmen Kılavuzu 2021 s. 203–205 (akıllı ürün örnekleri, sensör); mahremiyet: MEB programı ünite 1445. Akıllı saksı ve kaşık örneği bizim; çizimler temsilî.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_zeka.py")).items() if not k.startswith("__")})
bosluk = lambda x, y, w, h: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='#fff' fill-opacity='0'/>"

SUP = sahne("Süpürgeler", "<path d='M0,232 H400' stroke='#7a5a34' stroke-width='3'/>"
    + g("eski", koy(kisi(0, 0, "#8a63e0"), 58, 262, 2.1) + koy(elsupurge(), 132, 262, 1.05))
    + g("engel", koy(sandalye(), 330, 262, 1.15))
    + g("yakin", koy(supurge(), 150, 262, 2) + g("cip", koy(cip(), 144, 234, .72) + bosluk(124, 214, 40, 38), gizli=False, tik=True) + g("teker", "".join(f"<circle cx='{x}' cy='260' r='8' fill='#24304a' stroke='#c9d3f2' stroke-width='3'/>" for x in (108, 182)) + bosluk(96, 249, 34, 24), gizli=False, tik=True) + g("goz", "<circle cx='206' cy='238' r='9' fill='#5aa9ff' stroke='#fff' stroke-width='3.5'/>" + bosluk(192, 224, 28, 28), gizli=False, tik=True))
    + g("isin", "<path d='M222,226 q8,12 0,24 M236,218 q13,20 0,40 M250,210 q18,28 0,56' stroke='#8fd3ff' stroke-width='5' fill='none' stroke-linecap='round'/>")
    + g("karar", konus(T(152, 141, "Çarpmadan", 15, KOYU) + T(152, 159, "dön!", 15, KOYU), 152, 184, 2.1))
    + g("donus", "<path d='M236,272 Q262,292 300,288 T342,284' stroke='#8fe0b0' stroke-width='6' fill='none' stroke-dasharray='12 9' stroke-linecap='round'/><path d='M340,274 L358,282 L342,294 Z' fill='#8fe0b0'/>")
    + bant("KENDİ GİDEN SÜPÜRGE"), yer=232, cim="#c9a26a")

def kapi(acik): return f"<rect x='-38' y='-100' width='76' height='100' fill='#24305a' stroke='#c9d3f2' stroke-width='4'/>" + (f"<rect x='-36' y='-96' width='14' height='94' fill='#9fd8ff'/><rect x='22' y='-96' width='14' height='94' fill='#9fd8ff'/>" if acik else "<rect x='-35' y='-96' width='34' height='94' fill='#9fd8ff'/><rect x='1' y='-96' width='34' height='94' fill='#9fd8ff'/>") + "<circle cy='-108' r='7' fill='#5aa9ff' stroke='#fff' stroke-width='3'/>"
def petekk(sicak): return "".join(f"<rect x='{-36 + 15 * i}' y='-46' width='12' height='46' rx='5' fill='{'#e0565b' if sicak else '#aeb6c8'}' stroke='{KOYU}' stroke-width='1.6'/>" for i in range(5)) + (koy(isicizgi(), 0, -58, .8) if sicak else "")
DUY = sahne("Üç algılayıcı", "<path d='M134,40 V300 M266,40 V300' stroke='#5c78ad' stroke-width='3'/>"
    + g("gece", "<rect x='0' y='26' width='132' height='206' fill='#141a33'/><circle cx='30' cy='62' r='10' fill='#f4ecd4'/><circle cx='100' cy='54' r='2' fill='#fff'/><circle cx='112' cy='92' r='2' fill='#fff'/>")
    + g("lamba", koy(lamba(), 50, 250, 1.9) + "<circle cx='50' cy='76' r='7' fill='#5aa9ff' stroke='#fff' stroke-width='3'/>" + bosluk(6, 60, 122, 200), tik=True)
    + g("yandi", "<path d='M74,98 H110 L130,232 H56 Z' fill='#ffe58a' fill-opacity='.55'/><ellipse cx='92' cy='98' rx='15' ry='6' fill='#fff3b0'/>")
    + g("kapi", bosluk(140, 90, 120, 170) + koy(kapi(False), 208, 250, 1.15), tik=True) + g("kapia", koy(kapi(True), 208, 250, 1.15) + koy(kisi(0, 0, "#e0609a"), 208, 262, 1.5))
    + g("isitma", koy(petekk(False), 334, 250, 1.2) + "<rect x='322' y='88' width='24' height='74' rx='12' fill='#fff' stroke='#1b2340' stroke-width='2'/><path d='M334,140 V152' stroke='#4f7cff' stroke-width='9' stroke-linecap='round'/><circle cx='334' cy='152' r='9' fill='#4f7cff'/>" + bosluk(272, 80, 122, 180), tik=True)
    + g("sicak", koy(petekk(True), 334, 250, 1.2))
    + g("sinyal", "".join(koy(simsek(), x, y, 1.1) for x, y in ((24, 92), (164, 82), (372, 124))))
    + bant("ÜRÜNLERİN DUYULARI"), yer=250, cim="#5c677d")

SAK = sahne("Akıllı saksı", "<rect y='244' width='400' height='56' fill='#a9743f'/>"
    + g("soluk", koy(cicek(True), 150, 160, 1.3)) + g("canli", koy(cicek(), 150, 160, 1.15))
    + koy(saksi(), 150, 250, 1.7)
    + g("nem", "<path d='M112,120 V196' stroke='#8fd3ff' stroke-width='8' stroke-linecap='round'/><circle cx='112' cy='116' r='13' fill='#5aa9ff' stroke='#fff' stroke-width='3.5'/>" + bosluk(94, 98, 36, 62), tik=True)
    + g("beyni", koy(cip(), 150, 204, 1.1) + bosluk(126, 180, 48, 48), tik=True)
    + g("pompa", "<rect x='268' y='176' width='70' height='70' rx='8' fill='#cfe9ff' stroke='#e8f3ff' stroke-width='3'/><rect x='270' y='198' width='66' height='46' fill='#5ab4f0'/><path d='M303,176 V132 H212 V146' stroke='#c9d3f2' stroke-width='9' fill='none' stroke-linejoin='round'/>" + koy(disli(13, "#ff9f43"), 303, 164, 1) + bosluk(262, 126, 82, 122), tik=True)
    + g("su", "<path d='M212,150 Q206,158 196,162' stroke='#5ab4f0' stroke-width='6' fill='none' stroke-linecap='round'/>")
    + g("kuru", f"<rect x='214' y='64' width='130' height='34' rx='10' fill='#fff' stroke='{KOYU}' stroke-width='1.8'/>" + T(279, 87, "Kuru. Su ver!", 16, KOYU))
    + bant("BİR FİKİR DOĞUYOR"), yer=244, gok="#34588f", cim="#a9743f")

KAM = sahne("Bebek odası kamerası", "<rect y='232' width='400' height='68' fill='#8a6bb8'/>"
    + g("bebek", koy(besik(), 78, 256, 1.15)) + g("kamera", koy(kamera_(), 60, 92, 1.4) + "<path d='M88,108 L38,176 M94,108 L130,176' stroke='#ffd166' stroke-width='3' stroke-dasharray='7 6'/>")
    + g("aile", koy(kadin("#e0609a"), 222, 262, 1.7) + koy(telefon(), 256, 238, .9) + bosluk(192, 184, 80, 84), tik=True)
    + g("haber", ok(112, 84, 206, 172, "#8fe0b0", 5))
    + g("yabanci", koy(kisi(0, 0, "#5b5b70"), 336, 262, 1.7) + "<path d='M318,206 H354 M325,206 Q324,186 336,186 Q348,186 347,206' stroke='#24243a' stroke-width='7' fill='#24243a' stroke-linecap='round'/>" + bosluk(300, 178, 74, 90), tik=True)
    + g("sizan", ok(116, 74, 312, 172, "#ff7b54", 5))
    + g("kilitg", koy(kilit(), 178, 74, 1.5))
    + "<g id='kasikg' class='iz-gizli'><rect y='24' width='400' height='276' fill='#34588f'/>" + koy(kasik(), 200, 176, 2.6) + koy(dalgalar(), 200, 92, 1.3) + koy(soru(SARI, 60), 296, 150) + "</g>"
    + bant("İYİ TASARIMIN SORULARI"), yer=232, gok="#6a4f9a", cim="#8a6bb8")

IZLE = {
    "baslik": "Akıllı ürün nasıl çalışır?",
    "hap": [{"i": 2, "c": "Akıllı ürün algılar, {karar verir|uyur} ve yapar."}, {"i": 3, "c": "Tasarım, gerçek bir {problemle|reklamla} başlar."}],
    "bolumler": [
        {"baslik": "Kendi giden süpürge", "sahne": SUP, "adimlar": [
            {"s": "Eski süpürgeyi biz iteriz. Nereye gideceğine biz karar veririz.", "ac": ["eski"], "vurgu": ["eski"], "isaret": "eski"},
            {"s": "Bu süpürge ise kendi gidiyor. Dikkat, önünde bir sandalye var!", "kapa": ["eski"], "ac": ["yakin", "engel"], "vurgu": ["engel"], "isaret": "engel"},
            {"s": "Önündeki algılayıcı, sandalyeyi fark etti.", "ac": ["isin"], "vurgu": ["goz"], "isaret": "goz"},
            {"s": "İçindeki küçük bilgisayar hemen karar verdi.", "kapa": ["isin"], "ac": ["karar"], "vurgu": ["cip"], "isaret": "cip"},
            {"s": "Tekerlekler döndü. Süpürge sandalyenin yanından geçti.", "kapa": ["karar"], "ac": ["donus"], "vurgu": ["teker"], "isaret": "teker"},
            {"s": "Akılda kalsın: Akıllı ürün, çevresini fark eder ve ona göre davranır.", "kapa": ["donus"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Sandalyeyi fark eden parça hangisi? Dokun.", "hedef": "goz", "dokun": ["goz", "cip", "teker"], "gizle": ["karar"]},
         "sor": {"soru": "Hangi şemsiye akıllı ürüne benziyor?", "secenekler": ["Yağmuru fark edip açılan", "Düğmesine basınca açılan"], "dogru": 0, "ipucu": "Süpürgeye yolunu biz mi söyledik?"}},
        {"baslik": "Ürünlerin duyuları", "sahne": DUY, "adimlar": [
            {"s": "Biz çevremizi göz, kulak ve deriyle fark ederiz. Ürünler ise algılayıcıyla.", "ac": ["lamba", "kapi", "isitma"], "isaret": "lamba"},
            {"s": "Işık algılayıcısı, havanın karardığını fark eder. Lamba yanar.", "ac": ["gece", "yandi"], "vurgu": ["yandi"], "isaret": "lamba"},
            {"s": "Hareket algılayıcısı, yaklaşan kişiyi fark eder. Kapı açılır.", "ac": ["kapia"], "vurgu": ["kapia"], "isaret": "kapi"},
            {"s": "Sıcaklık algılayıcısı, odanın soğuduğunu fark eder. Kalorifer ısıtmaya başlar.", "ac": ["sicak"], "vurgu": ["sicak"], "isaret": "isitma"},
            {"s": "Hepsi, fark ettiğini elektrik sinyaline çevirir. Ürün bu sinyali okur.", "ac": ["sinyal"], "vurgu": ["sinyal"], "isaret": "sinyal"},
            {"s": "Akılda kalsın: Algılayıcının öbür adı sensördür.", "kapa": ["sinyal", "kapia", "sicak", "yandi", "gece"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Elini uzatınca su akıtan musluk hangisine benziyor? Dokun.", "hedef": "kapi", "ad": "Kendi açılan kapı", "ipucu": "Musluk neyi fark ediyor: ışığı mı, hareketi mi, sıcaklığı mı?"}},
        {"baslik": "Bir fikir doğuyor", "sahne": SAK, "adimlar": [
            {"s": "Tatilden döndük. Çiçeğimiz susuz kalmış ve solmuş. İşte gerçek bir problem!", "ac": ["soluk"], "vurgu": ["soluk"], "isaret": "soluk"},
            {"s": "Ona akıllı bir saksı tasarlayalım. Önce toprağın ıslaklığını ölçen bir algılayıcı koyalım.", "ac": ["nem"], "vurgu": ["nem"], "isaret": "nem"},
            {"s": "Sonra küçük bir bilgisayar ekleyelim. Toprak kuruysa karar versin.", "ac": ["beyni", "kuru"], "vurgu": ["beyni"], "isaret": "beyni"},
            {"s": "Son olarak bir pompa koyalım. Karar gelince suyu versin.", "kapa": ["kuru"], "ac": ["pompa"], "vurgu": ["pompa"], "isaret": "pompa"},
            {"s": "Algıla, karar ver, yap! Çiçek yeniden canlandı.", "kapa": ["soluk"], "ac": ["su", "canli"], "vurgu": ["canli"], "isaret": "canli"},
            {"s": "Akılda kalsın: Üç parça sırayla çalışır.", "kapa": ["su"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "Kararı veren parça hangisi? Dokun.", "hedef": "beyni", "dokun": ["nem", "beyni", "pompa"]},
         "sor": {"soru": "Pompa bozulursa ne olur?", "secenekler": ["Toprağın kuruduğu fark edilmez", "Kuruluk fark edilir ama su gelmez"], "dogru": 1, "ipucu": "Pompanın işinden söz eden cümleyi hatırla."}},
        {"baslik": "İyi tasarımın soruları", "sahne": KAM, "adimlar": [
            {"s": "Bebek odası için akıllı bir kamera. Bebek uyanınca telefona haber veriyor.", "ac": ["bebek", "kamera", "aile", "haber"], "vurgu": ["kamera"], "isaret": "kamera"},
            {"s": "Çok yararlı! Ama bir sorun var. Şifresi olmayan kamerayı bir yabancı da izleyebilir.", "ac": ["yabanci", "sizan"], "vurgu": ["sizan"], "isaret": "yabanci"},
            {"s": "Tasarımcı güçlü bir şifre ekledi. Artık görüntüyü yalnız aile görüyor.", "kapa": ["sizan"], "ac": ["kilitg"], "vurgu": ["kilitg"], "isaret": "kilitg"},
            {"s": "Bir soru daha: Her şey akıllı olmalı mı? İnternete bağlı kaşık gerçekten gerekli mi?", "ac": ["kasikg"], "vurgu": ["kasikg"], "isaret": "kasikg"},
            {"s": "Akılda kalsın: İyi tasarımcı, yararı ve riski birlikte düşünür.", "kapa": ["kasikg", "haber"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Görüntüyü artık kim göremiyor? Dokun.", "hedef": "yabanci", "dokun": ["aile", "yabanci"], "gizle": ["haber"]},
         "sor": {"soru": "Akıllı oyuncak, çocuğun sesini kaydediyor. Tasarımcı önce neyi sormalı?", "secenekler": ["Kaydı kim dinleyebilir?", "Oyuncak hangi renk olsun?"], "dogru": 0, "ipucu": "Kameradaki sorunu hatırla."}},
    ],
    "kartlar": {
        "Akıllı Ürün": {"bolum": 0, "kadar": 5, "vurgu": ["yakin"], "klip": [1, 5]},
        "Algılayıcı": {"bolum": 1, "kadar": 3, "vurgu": ["kapia"], "klip": [1, 5]},
        "Üç Adımda Çalışmak": {"bolum": 2, "kadar": 5, "vurgu": ["beyni"], "klip": [1, 5]},
        "Problemle Başlamak": {"bolum": 2, "kadar": 1, "vurgu": ["soluk"], "klip": [0, 2]},
        "Güvenli Tasarım": {"bolum": 3, "kadar": 3, "vurgu": ["kilitg"], "klip": [0, 3]},
        "Akıllı Olmalı mı?": {"bolum": 3, "kadar": 4, "vurgu": ["kasikg"], "klip": [3, 5]},
    },
}
