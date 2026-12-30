# Own It 2. dönem u7k5 — Reported statements · İzle verisi (SB s. 87, WB s. 60, 100). Blue Wings cümlesi SB s. 87'den; öteki cümleler bizim, kural WB s. 100'den.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_senlik.py")).items() if not k.startswith("__")})
SOY, GRI, PEM = "#7a5ce0", "#5c6a8c", "#b8434e"
grup = lambda id_, *ic: g(id_, "".join(ic), tik=True)

YOR = sahne("Ece ve Mert", g("ece", koy(kisi(0, 0, "#e0565b", 1.9), 70, 284), gizli=False) + g("mert", koy(kisi(0, 0, "#4f7cff", 1.9), 236, 284)) + g("anne", koy(kisi(0, 0, "#2f7a5a", 2.1), 336, 284))
    + soz("s-ece", 92, 168, 128, 44, "I'm tired.", (72, 210), 19) + soz("s-mert", 246, 112, 250, 44, "Ece said she was tired.", (238, 208), 18, SOY, "#fff")
    + g("fark", kel("f-i", 60, 60, "I", 40, GRI, gizli=False) + ok(86, 60, 110, 60) + kel("f-she", 142, 60, "she", 56, PEM, gizli=False) + kel("f-am", 236, 60, "am", 50, GRI, gizli=False) + ok(267, 60, 291, 60) + kel("f-was", 326, 60, "was", 60, YESIL, gizli=False)) + bant("KİM NE DEDİ?"))

def cift(n, y, a, b, w1, w2): return kel(f"g{n}", 66, y, a, w1, GRI) + kel(f"c{n}", 334, y, b, w2, YESIL)
MAK = sahne("Zaman makinesi", "<rect width='400' height='300' fill='#34466f'/>" + g("makine", f"<rect x='132' y='66' width='136' height='150' rx='16' fill='{SOY}' stroke='#fff' stroke-width='3'/>" + koy(saat(10, 10, 36), 200, 118) + "<path d='M232,182 H176' stroke='#ffd166' stroke-width='7' stroke-linecap='round'/><path d='M162,182 L180,170 V194 Z' fill='#ffd166'/>", gizli=False)
    + cift(1, 90, "want", "wanted", 74, 88) + cift(2, 140, "will", "would", 60, 78) + cift(3, 190, "can", "could", 60, 78)
    + serit("t1", 252, "He said he wanted a new bike.", 18) + serit("t2", 252, "He said he would call me.", 18) + serit("t3", 252, "He said he could wait.", 18) + bant("ZAMAN MAKİNESİ"), yer=300)

FES = sahne("Selin festivalden döndü", koy(cadir(), 62, 234, 1.1) + koy(cadir("#4fb8a8"), 338, 234, 1.2) + g("selin", koy(kisi(0, 0, "#c86bd6", 1.9), 122, 288), gizli=False) + g("can", koy(kisi(0, 0, "#e08a3a", 1.9), 268, 288))
    + soz("s-sel", 122, 172, 196, 42, "I saw Blue Wings.", (122, 212), 19, gizli=False)
    + satir(62, ("d-said", "Selin said", 96, GRI), ("d-she", "she", 46, PEM), ("d-had", "had seen", 84, "#b8661a"), ("d-bw", "Blue Wings", 98, GRI), ara=18, boy=16) + g("pp", "<rect x='206' y='88' width='150' height='30' rx='9' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(281, 109, "past perfect", 17, SARI))
    + grup("yeni", kel("y1", 104, 112, "I have worked", 140, GRI, gizli=False) + ok(180, 112, 208, 112) + kel("y2", 294, 112, "she had worked", 156, "#b8661a", gizli=False)) + bant("FESTİVALDEN SONRA"), yer=240)

SIR = sahne("said mi, told mu?", g("can", koy(kisi(0, 0, "#4f7cff", 1.9), 84, 288), gizli=False) + g("selin", koy(kisi(0, 0, "#c86bd6", 1.9), 316, 288), gizli=False) + soz("s-can", 112, 192, 180, 40, "I have a ticket.", (88, 224), 19) + g("bil", koy(bilet(), 200, 262, .9))
    + g("s-said", satir(60, ("e-c", "Kerem", 70, GRI), ("e-sa", "said", 60, MAVI), ("e-he", "he had a ticket", 148, GRI), gizli=False, ara=7).replace("id='e-", "id='k-"))
    + g("s-told", satir(108, ("f-can", "Kerem", 68, GRI), ("f-told", "told", 60, YESIL), ("f-sel", "Selin", 66, PEM), ("f-he", "he had a ticket", 128, GRI), gizli=False, ara=18, boy=16))
    + g("s-me", "<rect x='54' y='43' width='292' height='34' rx='10' fill='#1b2340' stroke='#ffd166' stroke-width='2'/>" + T(200, 66, "told me · told him · told Selin", 18, SARI)) + g("yanlis", kel("x1", 200, 108, "said me", 96, PEM, gizli=False) + koy(carpi(13), 274, 108)) + bant("KEREM'İN BİLETİ"))

IZLE = {
    "baslik": "Bana ne dedi biliyor musun?",
    "hap": [{"i": 3, "c": "{{will}} yerine {{would}}, {{can}} yerine {{{could|had}}}."}, {"i": 4, "c": "Arkasında kişi varsa {{{told|said}}} deriz."}],
    "bolumler": [
        {"baslik": "Söz taşıyan Mert", "sahne": YOR, "adimlar": [
            {"s": "Ece çok yorgun. {{I'm tired}}, diyor.", "ac": ["s-ece"], "vurgu": ["ece"], "isaret": "ece"},
            {"s": "Mert bunu duydu. Şimdi Ece'nin annesine anlatacak.", "ac": ["mert", "anne"], "vurgu": ["mert"], "isaret": "mert"},
            {"s": "{{Ece said she was tired.}} Ece yorgun olduğunu söyledi.", "ac": ["s-mert"], "isaret": "mert"},
            {"s": "Birinin sözünü böyle aktarmaya {{reported speech}} denir.", "vurgu": ["s-mert"], "isaret": "s-mert"},
            {"s": "İki kelime değişti. {{I}} yerine {{she}} geldi. {{am}} yerine {{was}} geldi.", "ac": ["fark"], "vurgu": ["f-she", "f-was"], "isaret": "f-she"},
            {"s": "Akılda kalsın: Sözü taşırken kişiye ve fiile bak.", "kapa": ["fark", "s-mert", "s-ece"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Ece'nin kendi sözü hangi balonda? Dokun.", "hedef": "s-ece", "dokun": ["s-ece", "s-mert"]},
         "sor": {"soru": "Ali: {{“I'm hungry.”}} Ali'nin sözünü nasıl aktarırız?", "secenekler": ["{{Ali said he was hungry.}}", "{{Ali said I am hungry.}}"], "dogru": 0, "ipucu": "Aç olan sen misin, Ali mi? Fiile de bak."}},
        {"baslik": "Zaman makinesi", "sahne": MAK, "adimlar": [
            {"s": "Bu makine kelimeleri bir adım geçmişe götürüyor. Söz aktarırken ona ihtiyacımız var.", "vurgu": ["makine"], "isaret": "makine"},
            {"s": "{{want}} girdi, {{wanted}} çıktı. {{He said he wanted a new bike.}}", "ac": ["g1", "c1", "t1"], "isaret": "g1"},
            {"s": "{{will}} girdi, {{would}} çıktı. {{He said he would call me.}} Beni arayacağını söyledi.", "kapa": ["t1"], "ac": ["g2", "c2", "t2"], "isaret": "g2"},
            {"s": "{{can}} girdi, {{could}} çıktı. {{He said he could wait.}} Bekleyebileceğini söyledi.", "kapa": ["t2"], "ac": ["g3", "c3", "t3"], "isaret": "g3"},
            {"s": "{{would}} ve {{could}} kelimelerinden sonra fiil yalın kalır: {{call}}, {{wait}}.", "vurgu": ["c2", "c3"], "isaret": "t3"},
            {"s": "Akılda kalsın: Aktarılan söz makineden geçer.", "kapa": ["g1", "c1", "g2", "c2", "g3", "c3", "t3"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "Gelecekten söz eden kelimeden ne çıktı? Dokun.", "hedef": "c2", "dokun": ["c1", "c2", "c3"], "gizle": ["t3"]},
         "sor": {"soru": "Ece: {{“I need a pen.”}} Kurala göre: {{Ece said she ____ a pen.}}", "secenekler": ["{{will need}}", "{{needed}}"], "dogru": 1, "ipucu": "Ece'nin fiilini makineye at. Makine hangi yöne götürüyor?"}},
        {"baslik": "Söz zaten geçmişteyse", "sahne": FES, "adimlar": [
            {"s": "Selin festivalden döndü. {{I saw Blue Wings}}, diyor. Blue Wings grubunu görmüş.", "vurgu": ["s-sel"], "isaret": "s-sel"},
            {"s": "{{saw}} zaten geçmiş zaman. Aktarırken bir adım daha geri gideceğiz.", "isaret": "s-sel"},
            {"s": "{{Selin said she had seen Blue Wings.}} Selin, Blue Wings'i gördüğünü söyledi.", "ac": ["can", "d-said", "d-she", "d-had", "d-bw"], "isaret": "can"},
            {"s": "{{had seen}} sözünü tanıyorsun: Bu {{past perfect}}.", "ac": ["pp"], "vurgu": ["d-had"], "isaret": "d-had"},
            {"s": "{{I have worked}} sözü de aynı yere gelir: {{she had worked}}.", "kapa": ["pp"], "ac": ["yeni"], "vurgu": ["yeni"], "isaret": "y2"},
            {"s": "Akılda kalsın: Geçmişten daha geriye de gidebiliriz.", "kapa": ["d-said", "d-she", "d-had", "d-bw", "yeni"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "{{saw}} yerine hangi parça geldi? Dokun.", "hedef": "d-had", "dokun": ["d-said", "d-she", "d-had"]},
         "sor": {"soru": "Kerem: {{“I lost my key.”}} Kerem'in sözünü nasıl aktarırız?", "secenekler": ["{{Kerem said he had lost his key.}}", "{{Kerem said he will lose his key.}}"], "dogru": 0, "ipucu": "{{lost}} geçmiş zaman. Buradan ileri mi gidiyorduk, geri mi?"}},
        {"baslik": "Kime söyledi?", "sahne": SIR, "adimlar": [
            {"s": "Kerem'in bir bileti var. Selin'e bakıp {{I have a ticket}} diyor.", "ac": ["s-can", "bil"], "vurgu": ["can"], "isaret": "can"},
            {"s": "{{Kerem said he had a ticket.}} Kerem bileti olduğunu söyledi.", "ac": ["s-said"], "isaret": "s-said"},
            {"s": "{{Kerem told Selin he had a ticket.}} Kerem, Selin'e bileti olduğunu söyledi.", "ac": ["s-told"], "isaret": "s-told"},
            {"s": "{{told}} kelimesinden hemen sonra kişi gelir: {{told me, told him, told Selin}}.", "kapa": ["s-said"], "ac": ["s-me"], "vurgu": ["f-sel"], "isaret": "f-sel"},
            {"s": "{{said}} öyle değildir. {{said me}} demeyiz.", "kapa": ["s-told", "s-me"], "ac": ["yanlis"], "isaret": "yanlis"},
            {"s": "Akılda kalsın: Boşluktan hemen sonrasına bak.", "kapa": ["yanlis"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Sözün kime söylendiğini hangi kutu gösteriyor? Dokun.", "hedef": "f-sel", "dokun": ["f-can", "f-told", "f-sel"]},
         "sor": {"soru": "{{Ece ____ us she was ill.}} Boşluğa hangisi gelir?", "secenekler": ["{{said}}", "{{told}}"], "dogru": 1, "ipucu": "{{us}} bize demek. Boşluğun yanında bir kişi var mı?"}},
    ],
    "kartlar": {
        "reported speech": {"bolum": 0, "kadar": 4, "vurgu": ["s-mert"], "klip": [0, 4]},
        "am / is / are": {"bolum": 0, "kadar": 5, "vurgu": ["f-was"], "klip": [2, 5]},
        "want / wanted": {"bolum": 1, "kadar": 2, "vurgu": ["c1"], "klip": [0, 2]},
        "saw / had seen": {"bolum": 2, "kadar": 4, "vurgu": ["d-had"], "klip": [0, 4]},
        "will / would": {"bolum": 1, "kadar": 4, "vurgu": ["c2", "c3"], "klip": [2, 5]},
        "say / tell": {"bolum": 3, "kadar": 4, "vurgu": ["f-sel"], "klip": [1, 5]},
        "I / he / she": {"bolum": 0, "kadar": 5, "vurgu": ["f-she"], "klip": [2, 5]},
    },
}
