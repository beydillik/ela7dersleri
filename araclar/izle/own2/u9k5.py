# Own It 2. dönem u9k5 — Travel phrasal verbs · İzle verisi (SB s. 110, 126, 136 · WB s. 75, 78; 1 Ocak 2027). Uçak saati (2 pm, 11 am) kitaptan; Ece'nin yolculuğu ve kısa cümleler bizim.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_yolculuk.py")).items() if not k.startswith("__")})
otomobil = f"<path d='M-38,-10 V-22 H-26 L-16,-38 H14 L26,-22 H38 V-10 Z' fill='#e0565b' {ST}/><path d='M-20,-23 L-13,-34 H-2 V-23 Z M3,-23 V-34 H12 L19,-23 Z' fill='#cfe9ff'/><circle cx='-20' cy='-8' r='8' fill='{KOYU}' stroke='#c9d3f2' stroke-width='2.5'/><circle cx='21' cy='-8' r='8' fill='{KOYU}' stroke='#c9d3f2' stroke-width='2.5'/>"
SOKAK = "<rect width='400' height='300' fill='#4f86bf'/><rect y='232' width='400' height='68' fill='#3f8a55'/><rect y='250' width='400' height='34' fill='#4a5068'/><path d='M0,267 H400' stroke='#fff' stroke-width='2.5' stroke-dasharray='16 12'/>"
nes = lambda id_, x, y, ic, gizli=False, tik=True: f"<g id='{id_}'{' class=' + chr(39) + 'iz-gizli' + chr(39) if gizli else ''}{' data-tik=' + chr(39) + '1' + chr(39) if tik else ''} transform='translate({x} {y})'>{ic}</g>"
yol_ = lambda id_, d: f"<path id='{id_}' d='{d}' fill='none' stroke='none'/>"
def git(s, n, *p, **k): return {"s": s, "yol": {"n": n, "p": list(p)}, **k}

CIK = sahne("Evden yola çıkan araba ve havalanan uçak", SOKAK + g("ev", koy(ev(), 72, 246, 1.35), gizli=False, tik=True) + yol_("y-ar", "M112,280 H300") + nes("ara", 112, 280, otomobil)
    + g("pist", "<rect width='400' height='300' fill='#6aa6dc'/>" + koy(bulut(), 90, 130, .8) + koy(bulut(), 300, 110, .6) + "<rect y='238' width='400' height='62' fill='#3f8a55'/><rect y='248' width='400' height='30' fill='#5a6078'/><path d='M0,263 H400' stroke='#fff' stroke-width='3' stroke-dasharray='20 14'/>")
    + yol_("y-uc", "M70,244 H190 Q260,240 326,138") + nes("uc", 70, 244, f"<g>{ucak(1.25)}</g>", True)
    + serit("t-1", 62, "set off = yola çıkmak", 20, w=250) + serit("t-2", 62, "We need to set off at around 11 am.", 18, w=350) + serit("t-3", 62, "take off = havalanmak", 20, w=260) + serit("t-4", 62, "The plane is taking off.", 20, w=270) + bant("YOLCULUK BAŞLIYOR"), yer=300)

VAR = sahne("İstasyona varan tren ve otel", "<rect width='400' height='300' fill='#34588f'/>" + g("gar", "<rect y='250' width='400' height='50' fill='#4a5068'/><path d='M0,262 H400' stroke='#c9d3f2' stroke-width='4'/><rect x='246' y='128' width='130' height='10' fill='#c0563a'/><path d='M262,138 V250 M360,138 V250' stroke='#c9d3f2' stroke-width='5'/>" + koy(saat(9, 15, 20), 312, 166, 1), gizli=False)
    + yol_("y-tr", "M-160,256 H130") + nes("tren", -160, 256, tren(.95))
    + g("lobi", "<rect width='400' height='300' fill='#46527e'/><rect y='256' width='400' height='44' fill='#7a5a44'/>" + koy(otel(), 76, 256, 2)) + g("gir", koy(kisi(0, 0, "#e0565b", 1.7), 200, 276) + koy(valiz(), 246, 276, 1) + koy(anahtar(), 206, 176, 1.1) + ok(262, 210, 156, 210), tik=True) + g("cik", koy(kisi(0, 0, "#e0565b", 1.7), 320, 276) + koy(valiz(), 366, 276, 1) + ok(256, 166, 362, 166, "#8fd0ff"), tik=True)
    + serit("t-1", 62, "get in = varmak", 20, w=210) + serit("t-2", 62, "Our train gets in at a quarter past nine.", 17, w=372) + serit("t-3", 62, "check in = giriş yapmak", 20, w=270) + serit("t-4", 62, "check out = çıkış yapmak", 20, w=280) + bant("VARDIK!"), yer=300)

SEH = sahne("Şehri gezen Ece ve dönüş yolu", "<rect width='400' height='300' fill='#4f86bf'/><rect y='252' width='400' height='48' fill='#c9b48a'/>" + g("sehir", koy(kule(), 64, 254, 1.25) + koy(tezgah(), 190, 254, 1.15) + koy(cami(), 322, 254, 1.1), gizli=False) + yol_("y-ge", "M30,284 Q120,262 190,284 T366,284") + nes("ece", 30, 284, kisi(0, 0, "#e0565b", 1.25) + koy(makine(), 0, -16, .5), tik=False)
    + g("sokak", SOKAK + koy(ev(), 72, 246, 1.35)) + yol_("y-don", "M360,280 H126") + nes("ara", 360, 280, f"<g transform='scale(-1 1)'>{otomobil}</g>", True)
    + serit("t-1", 62, "look around = dolaşıp bakmak", 19, w=320) + serit("t-2", 62, "We looked around the old town.", 19, w=320) + serit("t-3", 62, "get back = geri dönmek", 20, w=270) + serit("t-4", 62, "I got back on Sunday.", 20, w=250) + bant("GEZİ VE DÖNÜŞ"), yer=300)

blok = lambda x, h, r: f"<rect x='{x}' y='{262 - h}' width='34' height='{h}' fill='{r}' {ST}/>" + "".join(f"<rect x='{x + 6 + 13 * (i % 2)}' y='{270 - h + 15 * (i // 2)}' width='8' height='8' fill='#ffd166'/>" for i in range(2 * int((h - 12) // 15)))
UZK = sahne("Şehirden deniz kıyısına", "<rect width='400' height='300' fill='#4f86bf'/><rect y='262' width='400' height='38' fill='#8a93ad'/>" + g("se", blok(8, 110, "#5c6aa0") + blok(46, 80, "#7b8296") + blok(84, 124, "#5c6aa0") + blok(122, 66, "#7b8296"), gizli=False, tik=True) + g("den", koy(deniz(190), 302, 276, 1.05) + koy(palmiye(1.5), 242, 270) + "<circle cx='360' cy='132' r='17' fill='#ffd166'/>", gizli=False, tik=True)
    + yol_("y-ec", "M110,290 Q200,210 316,270") + nes("ece", 110, 290, kisi(0, 0, "#e0565b", 1.2) + koy(valiz(), 22, 0, .6), tik=False)
    + serit("t-1", 62, "go away / get away = tatile gitmek", 18, w=350) + serit("t-2", 62, "It's nice to get away on holiday.", 19, w=330) + serit("t-3", 62, "get away from the city", 20, w=260) + bant("DİNLENME ZAMANI"), yer=300)

IZLE = {
    "baslik": "Ece yola çıkıyor",
    "hap": [{"i": 1, "c": "{{set off}} yola çıkmak · {{take off}} {havalanmak|varmak}."}, {"i": 2, "c": "{{get in}} varmak · {{get back}} {geri dönmek|yola çıkmak}."}],
    "bolumler": [
        {"baslik": "Yolculuk başlıyor", "sahne": CIK, "adimlar": [
            {"s": "Ece ve ailesi arabada. Evin önünden ayrılmak üzereler.", "vurgu": ["ara"], "isaret": "ara"},
            git("Araba hareket etti. {{set off}}, yola çıkmak.", "ara", "y-ar", ac=["t-1"], isaret="t-1"),
            {"s": "{{We need to set off at around 11 am.}} On bir gibi yola çıkmamız gerek.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "Havaalanına geldiler. Uçak pistte bekliyor.", "kapa": ["ev", "ara", "t-2"], "ac": ["pist", "uc"], "vurgu": ["uc"], "isaret": "uc"},
            git("Uçak hızlandı ve yerden kesildi. {{take off}}, havalanmak.", "uc", "y-uc", ac=["t-3"], isaret="t-3"),
            {"s": "{{The plane is taking off.}} Uçak havalanıyor. Geçmişi {{took off}}.", "kapa": ["t-3"], "ac": ["t-4"], "vurgu": ["uc"], "isaret": "t-4"},
            {"s": "Akılda kalsın: İkisinde de {{off}} var. İlk kelimeye dikkat et.", "kapa": ["t-4", "uc"], "isaret": "t-bas"}],
         "ozet": [1, 2, 4, 5],
         "ara": {"sonra": 2, "soru": "Yola çıkan hangisi? Dokun.", "hedef": "ara", "dokun": ["ev", "ara"], "gizle": ["t-2"]},
         "sor": {"soru": "{{The birds and the plane ____ at the same time.}} İkisi de yerden gökyüzüne yükseldi. Hangisi gelir?", "secenekler": ["{{set off}}", "{{took off}}"], "dogru": 1, "ipucu": "Arabayı değil, pistteki uçağı hatırla."}},
        {"baslik": "Vardık!", "sahne": VAR, "adimlar": [
            {"s": "Başka bir gün, Ece trenle yolculuk ediyor. İstasyonda saat dokuzu çeyrek geçiyor.", "vurgu": ["gar"], "isaret": "gar"},
            git("Tren istasyona geldi. {{get in}}, varmak.", "tren", "y-tr", ac=["t-1"], isaret="t-1"),
            {"s": "{{Our train gets in at a quarter past nine.}} Trenimiz dokuzu çeyrek geçe varıyor.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            {"s": "Ece otele geldi, anahtarını aldı. {{check in}}, giriş yapmak.", "kapa": ["t-2", "gar", "tren"], "ac": ["lobi", "gir", "t-3"], "vurgu": ["gir"], "isaret": "t-3"},
            {"s": "Tatil bitti, otelden ayrıldı. {{check out}}, çıkış yapmak.", "kapa": ["t-3", "gir"], "ac": ["cik", "t-4"], "vurgu": ["cik"], "isaret": "t-4"},
            {"s": "Akılda kalsın: İkinci kelime yönü söyler, içeri mi dışarı mı?", "kapa": ["t-4", "cik"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "Otelden ayrılıyorsun, anahtarı geri verdin. Ne yaptın?", "secenekler": ["{{I checked out.}}", "{{I checked in.}}"], "dogru": 0, "ipucu": "Ok otele doğru mu olurdu, otelden dışarı mı?"}},
        {"baslik": "Gezi ve dönüş", "sahne": SEH, "adimlar": [
            {"s": "Ece yeni bir şehirde. Kule, çarşı ve cami var.", "vurgu": ["sehir"], "isaret": "sehir"},
            git("Sokak sokak dolaşıp etrafa bakıyor. {{look around}}, dolaşıp bakmak.", "ece", "y-ge", ac=["t-1"], isaret="t-1"),
            {"s": "{{We looked around the old town.}} Eski şehri dolaştık.", "kapa": ["t-1"], "ac": ["t-2"], "isaret": "t-2"},
            git("Tatil bitti, araba evin önüne geldi. {{get back}}, geri dönmek.", "ara", "y-don", kapa=["sehir", "ece", "t-2"], ac=["sokak", "ara", "t-3"], isaret="t-3"),
            {"s": "Geçmişi {{got back}}. {{I got back on Sunday.}} Pazar günü döndüm.", "kapa": ["t-3"], "ac": ["t-4"], "isaret": "t-4"},
            {"s": "Akılda kalsın: Birinde merak var, ötekinde ev.", "kapa": ["t-4", "ara"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3, 4],
         "sor": {"soru": "{{We had two hours, so we ____ the museum.}} Müzeyi gezdiniz. Hangisi gelir?", "secenekler": ["{{got back}}", "{{looked around}}"], "dogru": 1, "ipucu": "Ece'nin çarşıdaki hâlini hatırla."}},
        {"baslik": "Dinlenme zamanı", "sahne": UZK, "adimlar": [
            {"s": "Şehir kalabalık ve gürültülü. Ece biraz dinlenmek istiyor.", "vurgu": ["se"], "isaret": "se"},
            git("Valizini aldı, deniz kıyısına gitti. {{go away}} ya da {{get away}}, tatile gitmek.", "ece", "y-ec", ac=["t-1"], isaret="t-1"),
            {"s": "{{It's nice to get away on holiday.}} Tatile gidip uzaklaşmak güzeldir.", "kapa": ["t-1"], "ac": ["t-2"], "vurgu": ["den"], "isaret": "t-2"},
            {"s": "{{get away from the city}}, şehirden uzaklaşmak. {{from}}, nereden kaçtığını söyler.", "kapa": ["t-2"], "ac": ["t-3"], "vurgu": ["se"], "isaret": "t-3"},
            {"s": "Akılda kalsın: {{away}}, uzağa demek. Bu kelime gidilen yeri değil, ayrılmayı anlatır.", "kapa": ["t-3"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2],
         "ara": {"sonra": 1, "soru": "Ece nereden uzaklaştı? Dokun.", "hedef": "se", "dokun": ["se", "den"], "gizle": ["t-1"]},
         "sor": {"soru": "{{Let's go away this weekend!}} Arkadaşın ne öneriyor?", "secenekler": ["Bir yere tatile gitmeyi", "Evde film izlemeyi"], "dogru": 0, "ipucu": "{{away}} kelimesini hatırla. Yakını mı anlatır, uzağı mı?"}},
    ],
    "kartlar": {
        "check in / check out": {"bolum": 1, "kadar": 4, "vurgu": ["gir"], "klip": [3, 5]},
        "set off": {"bolum": 0, "kadar": 2, "vurgu": ["ara"], "klip": [0, 3]},
        "take off": {"bolum": 0, "kadar": 5, "vurgu": ["uc"], "klip": [3, 6]},
        "get in": {"bolum": 1, "kadar": 2, "vurgu": ["tren"], "klip": [0, 3]},
        "get back": {"bolum": 2, "kadar": 4, "vurgu": ["ara"], "klip": [3, 5]},
        "go away / get away": {"bolum": 3, "kadar": 2, "vurgu": ["den"], "klip": [0, 4]},
        "look around": {"bolum": 2, "kadar": 2, "vurgu": ["sehir"], "klip": [0, 3]},
    },
}
