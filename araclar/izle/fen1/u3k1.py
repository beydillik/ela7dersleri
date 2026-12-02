# Fen u3k1 — Sindirim Sistemi ve Organları · İzle verisi (kitap s. 92, 94, 95)
# Kaynak cümleler: s. 92 Bilgi Bankası (sindirim, fiziksel/kimyasal sindirim, enzim, karaciğer/safra, pankreas),
# s. 94 Bağlantı Noktası (elmanın yolculuğu, bulamaç), s. 95 Görsel 3.1.1 (organ görevleri, villus).

# ---------- Sahne 1: sindirim nedir (elma → parçalar → yapı taşları → kan) ----------
ELMA = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sindirim: elmanın küçük parçalara ayrılması'>"
    "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
    "<g id='t-sind' class='iz-gizli'><text x='200' y='34' text-anchor='middle' fill='#ffd166' font-size='22' font-weight='700'>SİNDİRİM</text>"
    "<text x='200' y='58' text-anchor='middle' fill='#fff' font-size='14'>Besini kana geçebilecek kadar küçük parçalara ayırmak</text></g>"
    "<g id='elma'><circle cx='62' cy='150' r='30' fill='#e63946'/><circle cx='52' cy='140' r='8' fill='#ff8a8a' opacity='.6'/>"
    "<path d='M62,121 C62,112 66,106 70,103' stroke='#7a4b2a' stroke-width='4' fill='none' stroke-linecap='round'/>"
    "<path d='M66,112 C76,100 90,104 92,110 C82,116 72,116 66,112 Z' fill='#6ab04c'/>"
    "<text x='62' y='200' text-anchor='middle' fill='#fff' font-size='13'>Elma</text></g>"
    "<g id='ok1' class='iz-gizli'><path d='M100,150 L142,150' stroke='#9fb0e0' stroke-width='4' stroke-linecap='round'/><path d='M136,142 L146,150 L136,158' stroke='#9fb0e0' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>"
    "<g id='parca' class='iz-gizli'><path d='M160,132 L176,128 L180,142 L166,148 Z' fill='#e63946'/><path d='M186,136 L200,132 L204,146 L190,150 Z' fill='#f1e3c8'/>"
    "<path d='M164,156 L178,152 L182,166 L168,170 Z' fill='#f1e3c8'/><path d='M190,156 L206,154 L206,168 L192,170 Z' fill='#e63946'/>"
    "<path d='M176,172 L188,170 L190,182 L178,184 Z' fill='#f1e3c8'/></g>"
    "<g id='t-fiz' class='iz-gizli'><text x='184' y='212' text-anchor='middle' fill='#7fd1ff' font-size='14' font-weight='700'>Fiziksel sindirim</text>"
    "<text x='184' y='230' text-anchor='middle' fill='#c9d3f2' font-size='12'>çiğneme, kas hareketleri</text></g>"
    "<g id='ok2' class='iz-gizli'><path d='M222,150 L262,150' stroke='#9fb0e0' stroke-width='4' stroke-linecap='round'/><path d='M256,142 L266,150 L256,158' stroke='#9fb0e0' stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>"
    "<g id='t-kim' class='iz-gizli'><text x='292' y='104' text-anchor='middle' fill='#c3a6ff' font-size='14' font-weight='700'>Kimyasal sindirim</text>"
    "<text x='292' y='122' text-anchor='middle' fill='#c9d3f2' font-size='12'>enzimler ve su</text></g>"
    "<g id='damar' class='iz-gizli'><rect x='358' y='86' width='24' height='170' rx='12' fill='#b23a48'/><rect x='363' y='92' width='14' height='158' rx='7' fill='#d64f5f'/>"
    "<text x='370' y='80' text-anchor='middle' fill='#fff' font-size='13'>Kan</text></g>"
    "<path id='y-kan' d='M295,150 C315,148 345,148 370,150' fill='none' stroke='none'/>"
    "<g id='nokta' class='iz-gizli' transform='translate(295 150)'><circle cx='-8' cy='-10' r='3' fill='#ffd166'/><circle cx='4' cy='-12' r='3' fill='#fff'/>"
    "<circle cx='-4' cy='0' r='3' fill='#ffd166'/><circle cx='8' cy='2' r='3' fill='#fff'/><circle cx='-8' cy='11' r='3' fill='#fff'/><circle cx='4' cy='12' r='3' fill='#ffd166'/></g>"
    "</svg>"
)

# ---------- Sahne 2–5: sindirim sistemi (gövde) ----------
def etiket(id_, x1, y1, x2, y2, tx, ty, yazi, sag=True):
    anc = "start" if sag else "end"
    return (f"<g id='{id_}' class='iz-gizli'><line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#9fb0e0' stroke-width='1.3'/>"
            f"<text x='{tx}' y='{ty}' text-anchor='{anc}' fill='#fff' font-size='14'>{yazi}</text></g>")

GOVDE = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sindirim sistemi organları'>"
    "<rect width='400' height='300' rx='22' fill='#1b2340'/>"
    # gövde
    "<circle cx='170' cy='46' r='31' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<rect x='158' y='74' width='24' height='20' fill='#2c3866'/>"
    "<path d='M112,102 Q112,90 126,90 L214,90 Q228,90 228,102 L232,280 Q232,293 219,293 L124,293 Q109,293 110,280 Z' fill='#2c3866' stroke='#3e4c85' stroke-width='2'/>"
    "<circle cx='159' cy='40' r='3' fill='#c9d3f2'/><circle cx='181' cy='40' r='3' fill='#c9d3f2'/>"
    # organlar (çizim sırası: arkadakiler önce)
    "<path id='karaciger' data-tik='1' d='M116,128 C130,110 168,112 176,124 C180,138 168,152 150,160 C132,166 114,152 116,128 Z' fill='#9c4a3c'/>"
    "<ellipse id='safra' data-tik='1' cx='152' cy='164' rx='7' ry='5' fill='#6ab04c'/>"
    "<path id='kalin' data-tik='1' d='M138,262 L135,204 Q135,196 143,196 L212,196 Q221,196 221,205 L219,250 Q218,264 200,267 L184,269 Q177,271 177,281' stroke='#c08497' stroke-width='12' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
    "<path id='pankreas' data-tik='1' d='M180,182 C196,176 214,176 226,181 C228,187 214,190 198,189 C188,189 180,188 180,182 Z' fill='#e9c46a'/>"
    "<path id='ince' data-tik='1' d='M188,184 C158,194 150,208 176,210 C204,212 206,224 178,226 C150,228 150,240 176,242 C196,244 196,252 172,254 C158,255 148,256 140,258' stroke='#f7a8b8' stroke-width='7' fill='none' stroke-linecap='round'/>"
    "<path id='mide' data-tik='1' d='M178,134 C204,122 232,136 228,162 C224,186 196,190 184,176 C176,166 186,156 194,152 C186,148 178,142 178,134 Z' fill='#e76f51'/>"
    "<path id='yutak' data-tik='1' d='M170,63 L170,94' stroke='#f4a261' stroke-width='9' fill='none' stroke-linecap='round'/>"
    "<path id='boru' data-tik='1' d='M170,94 C171,110 176,124 178,138' stroke='#f6bd60' stroke-width='8' fill='none' stroke-linecap='round'/>"
    "<ellipse id='agiz' data-tik='1' cx='170' cy='58' rx='11' ry='5' fill='#ef6f7a'/>"
    "<circle id='anus' data-tik='1' cx='177' cy='286' r='5' fill='#b5838d'/>"
    # hareket yolları (görünmez)
    "<path id='y-mide1' d='M178,138 C190,140 200,148 205,158' fill='none' stroke='none'/>"
    "<path id='y-mide2' d='M205,158 C202,170 194,178 188,184' fill='none' stroke='none'/>"
    "<path id='y-safra' d='M152,164 C165,172 176,180 188,185' fill='none' stroke='none'/>"
    "<path id='y-pank' d='M206,184 C200,185 194,185 189,185' fill='none' stroke='none'/>"
    # su emilimi
    "<g id='sular' class='iz-gizli'><path d='M124,212 C120,218 120,222 124,222 C128,222 128,218 124,212 Z' fill='#5ab0ff'/>"
    "<path d='M122,232 C118,238 118,242 122,242 C126,242 126,238 122,232 Z' fill='#5ab0ff'/><path d='M125,250 C121,256 121,260 125,260 C129,260 129,256 125,250 Z' fill='#5ab0ff'/></g>"
    # salgı damlaları
    "<g id='damla1' class='iz-gizli' transform='translate(152 164)'><circle r='4.5' fill='#8bd16a' stroke='#fff' stroke-width='1'/></g>"
    "<g id='damla2' class='iz-gizli' transform='translate(206 184)'><circle r='4.5' fill='#ffe08a' stroke='#fff' stroke-width='1'/></g>"
    # lokma
    "<g id='lokma' class='iz-gizli' transform='translate(170 58)'><circle class='lok-ic' r='6' fill='#a7c957' stroke='#fff' stroke-width='1.5'/></g>"
    # villus yakın çekim
    "<g id='villus' class='iz-gizli'><rect x='10' y='12' width='104' height='92' rx='12' fill='#26305a' stroke='#f7a8b8' stroke-width='2'/>"
    "<text x='62' y='30' text-anchor='middle' fill='#fff' font-size='12' font-weight='700'>Villuslar</text>"
    "<path d='M18,92 L18,74 Q24,58 30,74 L30,92 L36,92 L36,70 Q42,54 48,70 L48,92 L54,92 L54,72 Q60,56 66,72 L66,92 L72,92 L72,70 Q78,54 84,70 L84,92 L90,92 L90,74 Q96,58 102,74 L102,92 Z' fill='#f7a8b8'/>"
    "<rect x='16' y='92' width='92' height='6' rx='3' fill='#d64f5f'/>"
    "<circle cx='42' cy='46' r='2.5' fill='#ffd166'/><circle cx='60' cy='42' r='2.5' fill='#ffd166'/><circle cx='78' cy='48' r='2.5' fill='#ffd166'/></g>"
    # etiketler
    + etiket("e-agiz", 183, 58, 244, 58, 248, 63, "Ağız")
    + etiket("e-yutak", 176, 80, 244, 84, 248, 89, "Yutak")
    + etiket("e-boru", 178, 118, 244, 114, 248, 119, "Yemek borusu")
    + etiket("e-mide", 229, 150, 244, 150, 248, 155, "Mide")
    + etiket("e-pankreas", 227, 184, 244, 184, 248, 189, "Pankreas")
    + etiket("e-ince", 206, 226, 244, 226, 248, 231, "İnce bağırsak")
    + etiket("e-anus", 183, 286, 244, 286, 248, 291, "Anüs")
    + etiket("e-karaciger", 118, 126, 104, 122, 100, 127, "Karaciğer", sag=False)
    + etiket("e-safra", 145, 166, 104, 166, 100, 171, "Safra kesesi", sag=False)
    + etiket("e-kalin", 132, 228, 104, 228, 100, 233, "Kalın bağırsak", sag=False)
    + "</svg>"
)

YOL = ["e-agiz", "e-yutak", "e-boru", "e-mide", "e-ince", "e-kalin", "e-anus"]
YARDIMCI = ["e-karaciger", "e-safra", "e-pankreas"]

IZLE = {
    "baslik": "Bir elmanın vücuttaki yolculuğu",
    "bolumler": [
        {
            "baslik": "Sindirim nedir?",
            "sahne": ELMA,
            "adimlar": [
                {"s": "Bir elmayı ısırıp yuttuğunu düşün. Bu elma vücudunda uzun bir yolculuğa çıkacak.", "vurgu": ["elma"]},
                {"s": "Önce elma; çiğneme, kas hareketleri ve özel sıvılarla küçük parçalara ayrılır. Buna fiziksel sindirim denir.",
                 "ac": ["ok1", "parca", "t-fiz"], "vurgu": ["parca"]},
                {"s": "Sonra enzimler ve su, bu parçaları kana geçebilecek kadar küçük yapı taşlarına ayırır. Buna kimyasal sindirim denir.",
                 "ac": ["ok2", "nokta", "t-kim"], "vurgu": ["nokta"]},
                {"s": "Enzimler, besinlerin parçalanmasını hızlandıran yapılardır.", "vurgu": ["t-kim"]},
                {"s": "Bu küçücük yapı taşları kana geçer.", "ac": ["damar"], "yol": {"n": "nokta", "p": ["y-kan"]}},
                {"s": "Besinlerin kana geçebilecek kadar küçük parçalara ayrılmasına sindirim denir.", "ac": ["t-sind"], "vurgu": ["t-sind"]},
                {"s": "Akılda kalsın: Fiziksel sindirim böler, kimyasal sindirim ayrıştırır.", "vurgu": ["t-fiz", "t-kim"]},
            ],
            "sor": {"soru": "Besinleri enzimler ve su yardımıyla yapı taşlarına ayıran sindirim hangisidir?",
                    "secenekler": ["Fiziksel sindirim", "Kimyasal sindirim"], "dogru": 1,
                    "ipucu": "Enzimler ve su hangi sindirimde görev yapıyordu? Anlatımı hatırla."},
        },
        {
            "baslik": "Ağız, yutak ve yemek borusu",
            "sahne": GOVDE,
            "adimlar": [
                {"s": "Şimdi elmanın vücuttaki yolunu izleyelim. Bu yolda uyum içinde çalışan organlar sindirim sistemini oluşturur.", "ac": ["lokma"]},
                {"s": "Yolculuk ağızda başlar. Dişler elmayı çiğneyip parçalar. Bu, fiziksel sindirimdir.", "ac": ["e-agiz"], "vurgu": ["agiz"]},
                {"s": "Tükürükteki enzimler de karbohidratları parçalamaya başlar. Bu, kimyasal sindirimdir.", "vurgu": ["agiz"], "sinif": {"lokma": "+kucuk"}},
                {"s": "Yani hem fiziksel hem kimyasal sindirim ağızda başlar.", "vurgu": ["agiz", "e-agiz"]},
                {"s": "Yutak, lokmayı ağızdan yemek borusuna iletir.", "ac": ["e-yutak"], "vurgu": ["yutak"], "yol": {"n": "lokma", "p": ["yutak"]}},
                {"s": "Yemek borusu da kas hareketleriyle lokmayı mideye taşır.", "ac": ["e-boru"], "vurgu": ["boru"], "yol": {"n": "lokma", "p": ["boru"]}},
                {"s": "Dikkat! Yutakta ve yemek borusunda sindirim olmaz. Bu ikisi sadece taşır.", "vurgu": ["yutak", "boru"]},
            ],
            "sor": {"soru": "Sindirimin başladığı organa dokun.", "hedef": "agiz", "ad": "Ağız",
                    "ipucu": "Yolculuğun ilk durağını düşün."},
        },
        {
            "baslik": "Mide",
            "sahne": GOVDE,
            "bas": {"ac": ["e-agiz", "e-yutak", "e-boru", "lokma"], "sinif": {"lokma": "+kucuk"}, "yol": {"n": "lokma", "p": ["boru"]}},
            "adimlar": [
                {"s": "Lokma mideye ulaştı.", "ac": ["e-mide"], "vurgu": ["mide"], "yol": {"n": "lokma", "p": ["y-mide1"]}},
                {"s": "Midenin kasları kasılıp gevşer ve besini ezer. Bu, fiziksel sindirimdir.", "sinif": {"mide": "+iz-sik"}},
                {"s": "Mide öz suyundaki enzimler de proteinlerin kimyasal sindirimini başlatır.", "sinif": {"mide": "-iz-sik"}, "vurgu": ["mide"]},
                {"s": "Akılda kalsın: Proteinlerin kimyasal sindirimi midede başlar.", "vurgu": ["mide", "e-mide"]},
                {"s": "Besin burada bulamaç, yani yumuşak bir karışım hâline gelir ve ince bağırsağa gönderilir.", "sinif": {"lokma": "+bulamac"}, "yol": {"n": "lokma", "p": ["y-mide2"]}},
            ],
            "sor": {"soru": "Proteinlerin kimyasal sindirimi hangi organda başlar? Dokun.", "hedef": "mide", "ad": "Mide",
                    "ipucu": "Lokma yemek borusundan sonra hangi organa geldi?"},
        },
        {
            "baslik": "İnce bağırsak ve yardımcı organlar",
            "sahne": GOVDE,
            "bas": {"ac": ["e-mide", "e-boru", "lokma"], "sinif": {"lokma": "+kucuk +bulamac"}, "yol": {"n": "lokma", "p": ["y-mide2"]}},
            "adimlar": [
                {"s": "İnce bağırsağa iki yardımcı organ salgı gönderir: karaciğer ve pankreas.", "vurgu": ["karaciger", "pankreas"]},
                {"s": "Karaciğer safra sıvısı üretir. Safra, safra kesesinde toplanır ve ince bağırsağa gönderilir.",
                 "ac": ["e-karaciger", "e-safra", "damla1"], "vurgu": ["karaciger", "safra"], "yol": {"n": "damla1", "p": ["y-safra"]}},
                {"s": "Safra, yağların fiziksel sindirimine yardım eder.", "kapa": ["damla1"]},
                {"s": "Pankreas da pankreas öz suyunu ince bağırsağa gönderir. Bu sıvı kimyasal sindirime yardım eder.",
                 "ac": ["e-pankreas", "damla2"], "vurgu": ["pankreas"], "yol": {"n": "damla2", "p": ["y-pank"]}},
                {"s": "İnce bağırsakta besinlerin fiziksel ve kimyasal sindirimi tamamlanır.",
                 "kapa": ["damla2"], "ac": ["e-ince"], "vurgu": ["ince"], "yol": {"n": "lokma", "p": ["ince"]}},
                {"s": "İç yüzeyindeki parmak gibi çıkıntılara villus denir. Villuslar yüzeyi genişletir; sindirilen besinleri hızla emip kana geçirir.", "ac": ["villus"], "vurgu": ["villus"]},
                {"s": "Akılda kalsın: Sindirim ağızda başlar, ince bağırsakta tamamlanır.", "ac": ["e-agiz"], "vurgu": ["agiz", "ince"]},
            ],
            "sor": {"soru": "Sindirimin tamamlandığı organa dokun.", "hedef": "ince", "ad": "İnce bağırsak",
                    "ipucu": "Soru başladığı yeri değil, bittiği yeri soruyor."},
        },
        {
            "baslik": "Kalın bağırsak, anüs ve bütün yol",
            "sahne": GOVDE,
            "bas": {"ac": ["e-ince", "lokma"], "sinif": {"lokma": "+kucuk +bulamac"}, "yol": {"n": "lokma", "p": ["ince"]}},
            "adimlar": [
                {"s": "Sindirilmeyen besinler kalın bağırsağa geçer ve bir süre burada depolanır.",
                 "ac": ["e-kalin"], "vurgu": ["kalin"], "yol": {"n": "lokma", "p": [{"p": "kalin", "a": 0, "b": 0.8}]}},
                {"s": "Burada geriye kalan su, bazı mineraller ve vitaminler emilir.", "ac": ["sular"], "vurgu": ["kalin", "sular"]},
                {"s": "Geriye kalan atıklar anüs yoluyla vücuttan uzaklaştırılır.",
                 "ac": ["e-anus"], "kapa": ["sular"], "vurgu": ["anus"], "yol": {"n": "lokma", "p": [{"p": "kalin", "a": 0.8, "b": 1}]}},
                {"s": "Şimdi bütün yolu bir kez daha izle: ağız, yutak, yemek borusu, mide, ince bağırsak, kalın bağırsak ve anüs.",
                 "ac": YOL, "sinif": {"lokma": "-bulamac"},
                 "yol": {"n": "lokma", "p": ["yutak", "boru", "y-mide1", "y-mide2", "ince", "kalin"]}},
                {"s": "Karaciğer ve pankreas ise sindirime yardımcı olan organlardır.", "ac": YARDIMCI, "vurgu": ["karaciger", "pankreas"]},
            ],
            "sor": {"soru": "Suyun, bazı mineral ve vitaminlerin emildiği organa dokun.", "hedef": "kalin", "ad": "Kalın bağırsak",
                    "ipucu": "Mavi su damlalarını nerede gördün?"},
        },
    ],
}
