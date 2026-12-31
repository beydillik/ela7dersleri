# Teknoloji ve Tasarım 2. dönem u7k4 — Yenilenemez Kaynaklar ve Küresel Isınma · İzle verisi (31 Aralık 2026)
# Kaynak: MEB Öğretmen Kılavuzu 2021 s. 137, 151; sera etkisi https://science.nasa.gov/kids/earth/what-is-the-greenhouse-effect/ ; sonuçlar https://science.nasa.gov/kids/earth/a-guide-to-climate-change/
# "Battaniye" bizim benzetmemiz. Atmosfer, yer altı ve harita çizimleri temsilî, ölçeksizdir. Nükleer enerji yalnız kartta.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_enerji.py")).items() if not k.startswith("__")})

def yatak(x, renk, h, id_): return g(id_, f"<path d='M{x},{276 - h} H{x + 92} V276 Q{x + 46},286 {x},276 Z' fill='{renk}'/>")
FOS = sahne("Yerin altındaki yakıtlar", "<rect y='150' width='400' height='150' fill='#8a5a3c'/><path d='M0,174 Q100,164 200,176 T400,172' stroke='#6e4329' stroke-width='4' fill='none'/>"
    + "".join(f"<rect x='{x}' y='196' width='92' height='82' rx='10' fill='#5a3a26' stroke='#3f2818' stroke-width='3'/>" for x in (22, 144, 266))
    + yatak(22, "#2d2d3a", 70, "b1") + yatak(144, "#1b1510", 70, "b2") + yatak(266, "#9fc4e8", 70, "b3") + yatak(22, "#2d2d3a", 22, "a1") + yatak(144, "#1b1510", 22, "a2") + yatak(266, "#9fc4e8", 22, "a3")
    + lbl("y-k", 68, 192, ["kömür"], 15, SARI) + lbl("y-p", 190, 192, ["petrol"], 15, SARI) + lbl("y-g", 312, 192, ["doğal gaz"], 15, SARI)
    + g("zaman", koy(saat(30), 200, 90) + T(200, 141, "milyonlarca yıl", 18, KOYU))
    + g("kullan", koy(fabrika(), 70, 150, .95) + koy(araba("#e0565b"), 194, 150, 1.15) + koy(evcik(74, True), 314, 150, .82))
    + g("duman", "".join(f"<circle class='iz-yavas' cx='{x}' cy='{y}' r='{r}' fill='#6b7280' fill-opacity='.85'/>" for x, y, r in ((104, 58, 15), (128, 46, 19), (158, 54, 14), (150, 128, 8), (138, 118, 11), (322, 56, 13), (344, 46, 16))))
    + bant("YERİN ALTINDAKİ YAKITLAR"), yer=150, gok="#7fb8e6", cim="#8a5a3c")

BAT = sahne("Dünya'nın battaniyesi", yildizlar(((180, 44, 1.6), (380, 60, 2), (30, 200, 1.6), (120, 280, 2), (366, 150, 1.4))) + g("gunes", koy(gunes(30), 48, 78), gizli=False)
    + g("kat", "<circle cx='232' cy='176' r='86' fill='none' stroke='#ffb27a' stroke-width='13' stroke-opacity='.55'/>") + g("kalin", "<circle cx='232' cy='176' r='92' fill='none' stroke='#ff8a4c' stroke-width='34' stroke-opacity='.7'/>")
    + g("dunya", koy(dunya(58), 232, 176), gizli=False) + g("kizgin", "<circle cx='232' cy='176' r='58' fill='#ff5a3c' fill-opacity='.42'/>")
    + g("gelen", "".join(ok(88 + 6 * i, 92 + 20 * i, 160 + 6 * i, 128 + 20 * i, "#fff3b0", 6) for i in range(3))) + g("giden", ok(274, 122, 330, 62, "#ff9f7a", 6) + ok(296, 156, 366, 126, "#ff9f7a", 6))
    + g("donen", "<path d='M291,184 Q322,178 316,198 Q312,206 300,207' stroke='#ff9f7a' stroke-width='6' fill='none' stroke-linecap='round'/><path d='M302,198 L286,207 L302,216 Z' fill='#ff9f7a'/><path d='M272,220 Q294,238 278,248 Q268,252 258,244' stroke='#ff9f7a' stroke-width='6' fill='none' stroke-linecap='round'/><path d='M264,236 L247,235 L254,251 Z' fill='#ff9f7a'/>")
    + g("yakan", koy(fabrika(), 62, 288, .9) + "<path d='M82,212 Q100,178 134,170' stroke='#8d99a8' stroke-width='11' stroke-dasharray='2 14' stroke-linecap='round' fill='none'/>") + bant("DÜNYA'NIN BATTANİYESİ"), yer=300, gok="#141c3f")

def kare(id_, i, zemin, ic):
    x, y = 8 + 196 * (i % 2), 30 + 134 * (i // 2)
    return g(id_, f"<svg x='{x}' y='{y}' width='188' height='128' viewBox='0 0 188 128'><rect width='188' height='128' rx='12' fill='{zemin}' stroke='{KOYU}' stroke-width='2'/>{ic}</svg>", tik=True)
ETK = sahne("Isınan Dünya", "".join(f"<rect x='{8 + 196 * (i % 2)}' y='{30 + 134 * (i // 2)}' width='188' height='128' rx='12' fill='#24305a' stroke='#5c6aa0' stroke-width='2' stroke-dasharray='8 6'/>" for i in range(4))
    + kare("buz", 0, "#9fd3f0", "<path d='M4,86 H184 V112 Q184,124 172,124 H16 Q4,124 4,112 Z' fill='#2f7fb8'/><path d='M48,92 L62,62 L92,54 L122,64 L136,92 Z' fill='#f4fbff' stroke='#8fc4e6' stroke-width='2'/>" + koy(ayi(), 92, 60, .85) + "".join(koy(damla_("#5aa9ff"), x, y, .45) for x, y in ((62, 78), (92, 82), (124, 78))))
    + kare("deniz", 1, "#bfe3f5", koy(evcik(60), 136, 96, .82) + "<path d='M4,78 q14,-9 28,0 t28,0 t28,0 t28,0 t28,0 t28,0 l12,-2 V112 Q184,124 172,124 H16 Q4,124 4,112 Z' fill='#2f7fb8' fill-opacity='.88'/>" + ok(40, 66, 40, 34, "#e0565b", 6))
    + kare("sicak", 2, "#ffb27a", koy(gunes(22), 54, 52) + f"<rect x='122' y='18' width='18' height='72' rx='9' fill='#fff' stroke='{KOYU}' stroke-width='2'/><circle cx='131' cy='98' r='15' fill='#e0565b' stroke='{KOYU}' stroke-width='2'/><path d='M131,96 V32' stroke='#e0565b' stroke-width='9' stroke-linecap='round'/>")
    + kare("kurak", 3, "#d9b98a", "<path d='M94,4 H176 Q184,4 184,12 V116 Q184,124 176,124 H94 Z' fill='#6f8fb0'/><path d='M12,84 L40,72 L62,92 L92,80 M40,72 L34,46 M62,92 L56,120 M20,110 L40,102 L56,120' stroke='#8a5a2e' stroke-width='3.4' fill='none'/>" + koy(bulut_(), 138, 38, .85) + "".join(f"<path d='M{x},58 l-5,16' stroke='#fff' stroke-width='3.4' stroke-linecap='round'/>" for x in (118, 134, 150, 166)) + "<path d='M95,96 q11,-8 22,0 t22,0 t22,0 t22,0 V116 Q184,124 176,124 H95 Z' fill='#2f7fb8'/>")
    + bant("DÜNYA ISININCA"), yer=300, gok="#1d2a55")

COZ = sahne("Biz ne yapabiliriz?", g("temiz", koy(gunes(17), 52, 78) + koy(panel(), 66, 246, 1.35) + koy(direk(126) + kanatlar(52), 146, 122, 1)) 
    + g("oda", f"<rect x='206' y='46' width='150' height='92' rx='8' fill='#24305a' stroke='{SARI}' stroke-width='3'/>" + koy(ampul(), 246, 112, 1.2) + "<path d='M228,62 L266,106' stroke='#e0565b' stroke-width='6' stroke-linecap='round'/>" + f"<rect x='300' y='74' width='30' height='38' rx='4' fill='#fff' stroke='{KOYU}' stroke-width='2'/><rect x='308' y='92' width='14' height='15' rx='2' fill='#8d99b8'/>")
    + g("yol", koy(bisiklet(), 226, 262, 1.3) + koy(cocuk("#2f9e6e"), 320, 266, 1.6)) + bant("BİZ NE YAPABİLİRİZ?"), gok="#7fb8e6")

IZLE = {
    "baslik": "Dünya neden ısınıyor?",
    "hap": [{"i": 1, "c": "Fosil yakıtlar: kömür, {petrol|rüzgâr}, doğal gaz."}, {"i": 4, "c": "Tasarruf ve {temiz|kirli} enerji Dünya'yı korur."}],
    "bolumler": [
        {"baslik": "Yerin altındaki yakıtlar", "sahne": FOS, "adimlar": [
            {"s": "Kömür, petrol ve doğal gaz yerin altından çıkar. Bunlara fosil yakıt denir.", "ac": ["b1", "b2", "b3", "y-k", "y-p", "y-g"], "vurgu": ["b1"], "isaret": "b2"},
            {"s": "Bu yakıtların oluşması milyonlarca yıl sürer.", "ac": ["zaman"], "vurgu": ["zaman"], "isaret": "zaman"},
            {"s": "Biz ise fabrikada, arabada ve evde onları çok hızlı kullanırız.", "kapa": ["zaman"], "ac": ["kullan"], "vurgu": ["kullan"], "isaret": "kullan"},
            {"s": "Yerine yenisi oluşmadan azalırlar. Bu yüzden bunlara yenilenemez kaynak denir.", "kapa": ["b1", "b2", "b3"], "ac": ["a1", "a2", "a3"], "vurgu": ["a1", "a2", "a3"], "isaret": "a2"},
            {"s": "Yanınca havaya duman ve karbondioksit karışır.", "ac": ["duman"], "vurgu": ["duman"], "isaret": "duman"},
            {"s": "Akılda kalsın: Bu kaynakları dikkatli kullanmalıyız.", "isaret": "t-bas"}],
         "ozet": [0, 1, 3, 4],
         "sor": {"soru": "Hangisinin yenisi çok uzun sürede oluşur?", "secenekler": ["Rüzgâr", "Petrol"], "dogru": 1, "ipucu": "Milyonlarca yıldan söz eden cümleyi hatırla."}},
        {"baslik": "Dünya'nın battaniyesi", "sahne": BAT, "adimlar": [
            {"s": "Güneş ışığı Dünya'ya gelir ve onu ısıtır.", "ac": ["gelen"], "vurgu": ["gelen"], "isaret": "gelen"},
            {"s": "Dünya, bu ısının bir bölümünü uzaya geri verir.", "ac": ["giden"], "vurgu": ["giden"], "isaret": "giden"},
            {"s": "Havadaki sera gazları, ısının bir bölümünü tutar. Tıpkı ince bir battaniye gibi!", "ac": ["kat", "donen"], "vurgu": ["kat"], "isaret": "kat"},
            {"s": "Bu iyi bir şeydir. Dünya, yaşanacak kadar sıcak kalır. Buna sera etkisi denir.", "vurgu": ["dunya"], "isaret": "dunya"},
            {"s": "Ama fosil yakıtlar yanınca sera gazları çoğalır. Battaniye kalınlaşır.", "ac": ["yakan", "kalin"], "vurgu": ["kalin"], "isaret": "yakan"},
            {"s": "Isı dışarı zor çıkar, Dünya gereğinden çok ısınır. Buna küresel ısınma denir.", "kapa": ["giden"], "ac": ["kizgin"], "vurgu": ["kizgin"], "isaret": "dunya"},
            {"s": "Akılda kalsın: İnce battaniye korur, kalını bunaltır.", "kapa": ["yakan"], "isaret": "t-bas"}],
         "ozet": [0, 2, 4, 5],
         "ara": {"sonra": 3, "soru": "Isıyı tutan battaniye nerede? Dokun.", "hedef": "kat", "dokun": ["kat", "dunya", "gunes"], "gizle": ["donen"]},
         "sor": {"soru": "Battaniyeyi kalınlaştıran nedir?", "secenekler": ["Fosil yakıtların yanması", "Ağaçların büyümesi"], "dogru": 0, "ipucu": "Sera gazlarının neden çoğaldığını hatırla."}},
        {"baslik": "Dünya ısınınca", "sahne": ETK, "adimlar": [
            {"s": "Dünya ısındıkça neler olur? Dört yere bakalım.", "isaret": "t-bas"},
            {"s": "Kutuplarda ve dağlarda buzullar erir.", "ac": ["buz"], "vurgu": ["buz"], "isaret": "buz"},
            {"s": "Eriyen buzulların suyu denize karışır. Deniz yükselir, kıyılara yaklaşır.", "ac": ["deniz"], "vurgu": ["deniz"], "isaret": "deniz"},
            {"s": "Sıcak hava dalgaları daha sık görülür.", "ac": ["sicak"], "vurgu": ["sicak"], "isaret": "sicak"},
            {"s": "Bazı yerlerde kuraklık, bazı yerlerde sel daha şiddetli olur.", "ac": ["kurak"], "vurgu": ["kurak"], "isaret": "kurak"},
            {"s": "Akılda kalsın: Isınma, dünyanın her yerini etkiler.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 3, "soru": "Kıyıdaki ev için tehlike hangisi? Dokun.", "hedef": "deniz", "dokun": ["buz", "deniz", "sicak"]},
         "sor": {"soru": "Denizi yükselten su nereden gelir? Dokun.", "hedef": "buz", "ad": "Eriyen buzullar", "ipucu": "Denize karışan sudan söz eden cümleyi hatırla."}},
        {"baslik": "Biz ne yapabiliriz?", "sahne": COZ, "adimlar": [
            {"s": "Isınmayı yavaşlatmak için yapabileceğimiz çok şey var.", "isaret": "t-bas"},
            {"s": "Fosil yakıt yerine güneş ve rüzgâr kullanılabilir.", "ac": ["temiz"], "vurgu": ["temiz"], "isaret": "temiz"},
            {"s": "Boş odanın ışığını kapatırız. Buna enerji tasarrufu denir.", "ac": ["oda"], "vurgu": ["oda"], "isaret": "oda"},
            {"s": "Kısa yolda arabaya binmez, yürür ya da bisiklete bineriz.", "ac": ["yol"], "vurgu": ["yol"], "isaret": "yol"},
            {"s": "Akılda kalsın: Küçük adımlar birleşince işe yarar.", "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Okul yakın. Hangisi havaya karbondioksit vermez?", "secenekler": ["Benzinli arabayla gitmek", "Bisikletle gitmek"], "dogru": 1, "ipucu": "Kısa yoldan söz eden cümleyi hatırla."}},
    ],
    "kartlar": {
        "Yenilenemez Kaynak": {"bolum": 0, "kadar": 4, "vurgu": ["a2"], "klip": [1, 4]},
        "Fosil Yakıtlar": {"bolum": 0, "kadar": 1, "vurgu": ["b1", "b2", "b3"], "klip": [0, 2]},
        "Sera Etkisi": {"bolum": 1, "kadar": 3, "vurgu": ["kat"], "klip": [0, 4]},
        "Küresel Isınma": {"bolum": 2, "kadar": 5, "vurgu": ["buz"], "klip": [1, 5]},
        "Enerji Tasarrufu": {"bolum": 3, "kadar": 3, "vurgu": ["oda"], "klip": [1, 4]},
    },
    "karesiz": ["Nükleer Enerji"],
}
