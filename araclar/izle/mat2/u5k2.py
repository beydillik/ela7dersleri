# Matematik 2. dönem u5k2 — Çeşitkenar, İkizkenar ve Eşkenar Üçgende · İzle verisi (kitap s. 20–21, 25, 27; 1 Ocak 2027)
# Kitaptan: çizgilerin hangi üçgende çakıştığı (s. 21), en kısa / en uzun yardımcı eleman (s. 25), katlama ve simetri (s. 20, 27).
# Kitap dışı görsel dil: köşenin kaydırılmasıyla çizgilerin üst üste gelmesi, kâğıt katlama; bütün ölçüler bizimdir.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_gez.py")).items() if not k.startswith("__")})
def cizg(id_, p, q, renk, cls="", tik=False, w=5): return grup(id_, (alan(p, q, 22) if tik else "") + cizgi(p, q, renk, w), cls, tik)

# 1. bölüm: çeşitkenar, üç ayrı çizgi
A, B, C = (80, 46), (40, 230), (330, 230)
H, D, M = ayak(A, B, C), aciort(A, B, C), orta(B, C)
Y1 = (yay(A, B, D, 40, ACO) + yay(A, D, C, 46, ACO)); E1 = esit(B, M, 1, KOR) + esit(M, C, 1, KOR)
mir = lambda p: (372 - p[0], p[1]); A2, B2_, C2, H2, D2, M2 = map(mir, (A, B, C, H, D, M))
ads = [ad("Bu üçgenin üç kenarı da farklı uzunlukta. A köşesinden üç çizgi çizelim.", vurgu=["t-uc"]),
       ad("Turuncu çizgi yükseklik. Alt kenara dik iner.", ac=["c-yuk"], vurgu=["c-yuk"]),
       ad("Mavi çizgi açıortay. A açısını iki eş açıya böler.", ac=["c-aco"], vurgu=["c-aco"]),
       ad("Yeşil çizgi kenarortay. Alt kenarın tam ortasına gider.", ac=["c-kor"], vurgu=["c-kor"]),
       ad("Üçü de ayrı yere indi. Dik inen yükseklik en kısası, ortaya giden kenarortay en uzunu.", vurgu=["c-yuk", "c-kor"]),
       ad("Akılda kalsın: Çeşitkenar üçgende çizgiler ayrı ayrı durur.", vurgu=["c-yuk", "c-aco", "c-kor"]),
       ad("Şimdi sıra sende. Bu üçgen bir bahçe olsun.", kapa=["t-uc", "c-yuk", "c-aco", "c-kor"], ac=["soruOrn"])]
B1 = bolum("Üç ayrı çizgi", "Çeşitkenar üçgende A köşesinden çıkan yükseklik, açıortay ve kenarortay",
     grup("t-uc", ucgen(A, B, C) + harf(None, A, "A", 0, -12) + harf(None, B, "B", -14, 8) + harf(None, C, "C", 14, 8)) + grup("c-kor", cizgi(A, M, KOR, 5) + E1, "iz-gizli") + grup("c-aco", cizgi(A, D, ACO, 5) + Y1, "iz-gizli") + grup("c-yuk", cizgi(A, H, YUK, 5) + dik(H, A, C, 13, YUK), "iz-gizli")
     + orn(ucgen(A2, B2_, C2, "#26315a"), nokta(A2), cizg("q-kor", A2, M2, SARI, "", True), cizg("q-aco", A2, D2, SARI, "", True), cizg("q-yuk", A2, H2, SARI, "", True)),
     ads, {1: (54, 262), 2: (150, 262), 3: (200, 262)}, [0, 3, 4],
     {"soru": "Tepe köşesinden alt kenara en kısa yol hangisi? Dokun.", "hedef": "q-yuk", "ad": "alt kenara dik inen çizgi", "ipucu": "Çizgilerin uzunluğundan söz eden cümleyi hatırla."},
     {"sonra": 3, "soru": "Açıyı iki eş parçaya bölen çizgi hangisi? Dokun.", "hedef": "c-aco", "dokun": ["c-yuk", "c-aco", "c-kor"]})

# 2. bölüm: A köşesi kayar, üç çizgi tek çizgi olur (kayma alt kenarı yerinde bırakır)
k = (M[0] - A[0]) / (A[1] - B[1]); T = (M[0], A[1])
def kes(f):   # alt ucu f'de olan çizgiyi A köşesi T'ye gelirken M'ye taşıyan dönüşüm
    c = ((A[0] - T[0]) - (f[0] - M[0])) / (f[1] - A[1]); return (1, 0, c, 1, M[0] - f[0] - c * f[1], 0)
R = math.radians(62); don = lambda p: (190 + p[0] * math.cos(R) - p[1] * math.sin(R), 150 + p[0] * math.sin(R) + p[1] * math.cos(R))
P1, P2, P3 = don((-112, 42)), don((112, 42)), don((0, -42))
def kenar(id_, p, q, t, dx, dy): m = orta(p, q); return grup(id_, alan(p, q, 26) + cizgi(p, q, ACIK, 7) + yazi(None, m[0] + dx, m[1] + dy, t, ACIK, 19), "", True)
ads = [ad("Aynı üçgen ve aynı üç çizgi. Şimdi A köşesini sağa doğru kaydıralım.", vurgu=["c-uc"]),
       ad("Köşe tam ortaya geldi. İki yan kenar eşitlendi. Üçgen artık ikizkenar.", sinif={"c-uc": "+b", "c-yuk": "+b", "c-aco": "+b", "c-kor": "+b"}, ac=["s-esit"]),
       ad("Çizgilere ne oldu? Yükseklik, açıortay ve kenarortay üst üste bindi!", ac=["c-tek"], vurgu=["c-tek"]),
       ad("Kenar orta dikme de burada. Çünkü bu çizgi alt kenara dik ve onu tam ortadan kesiyor.", ac=["c-odk"], vurgu=["c-odk"]),
       ad("Akılda kalsın: Yan kenarlar eşitlenince dört çizgi tek çizgi olur.", vurgu=["c-tek", "c-odk"]),
       ad("Şimdi sıra sende. Bu ikizkenar üçgen yan yatmış. Kenar uzunluklarına bak.", kapa=["c-uc", "s-esit", "c-yuk", "c-aco", "c-kor", "c-tek", "c-odk"], ac=["soruOrn"])]
B2 = bolum("Köşe kayıyor", "A köşesi kayınca çeşitkenar üçgen ikizkenar olur, üç çizgi üst üste gelir",
     kayan("c-uc", ucgen(A, B, C), b=(1, 0, k, 1, -k * B[1], 0)) + grup("s-esit", esit(T, B, 2) + esit(T, C, 2), "iz-gizli") + kayan("c-kor", cizgi(A, M, KOR, 5), b=kes(M)) + kayan("c-aco", cizgi(A, D, ACO, 5), b=kes(D)) + kayan("c-yuk", cizgi(A, H, YUK, 5), b=kes(H))
     + grup("c-tek", cizgi(T, M, SARI, 7), "iz-gizli") + grup("c-odk", cizgi((M[0], 22), (M[0], 262), ODK, 3.4, True) + dik(M, T, C, 14, ODK) + esit(B, M, 1, ODK) + esit(M, C, 1, ODK), "iz-gizli")
     + orn(ucgen(P1, P2, P3, "#26315a"), kenar("q-uzun", P1, P2, "8 cm", -34, 8), kenar("q-a", P2, P3, "5 cm", 36, 10), kenar("q-b", P1, P3, "5 cm", 26, -12)),
     ads, {1: (160, 30), 3: (222, 262)}, [1, 2, 3],
     {"soru": "Dört çizgi bu üçgenin hangi kenarında üst üste gelir? Dokun.", "hedef": "q-uzun", "ad": "8 cm'lik kenar", "ipucu": "Kaydırdığımız üçgende çizgilerin indiği kenar, yan kenarlarla aynı uzunlukta mıydı?"})

# 3. bölüm: katlama
a, b, c = (185, 50), (75, 220), (295, 220); m = orta(b, c)
a3, b3, c3 = (196, 50), (126, 220), (346, 220); h3 = (196, 220)
g = math.radians(25); dn = lambda p: (185 + p[0] * math.cos(g) - p[1] * math.sin(g), 138 + p[0] * math.sin(g) + p[1] * math.cos(g))
U, V, W = dn((0, -96)), dn((-74, 76)), dn((74, 76))
def uzat(p, q, f=.14): return ara(p, q, -f), ara(p, q, 1 + f)
def kesikli(id_, p, q): u, v = uzat(p, q); return grup(id_, alan(u, v, 20) + cizgi(u, v, SARI, 4.5, True), "", True)
ads = [ad("İkizkenar üçgen biçiminde bir kâğıdımız var. Ortadaki çizgiyi kat yeri yapalım.", vurgu=["t-iz"]),
       ad("Sağ yarıyı sola katlıyorum. İki yarı tam üst üste geldi!", sinif={"k-bir": "+b"}, ac=["k-bir-arka"]),
       ad("Böyle bir kat çizgisine simetri doğrusu denir. Üst üste gelen dört çizgi de bu doğrunun üzerinde.", vurgu=["t-iz"]),
       ad("Bu da çeşitkenar bir kâğıt. Bunu da yüksekliğinden katlayalım.", kapa=["t-bir", "k-bir", "t-iz"], ac=["t-iki", "k-sar", "t-iz2"], vurgu=["t-iz2"]),
       ad("Olmadı. Sağ parça soldan dışarı taştı. Yarılar eş değil.", sinif={"k-iki": "+b"}, ac=["k-iki-arka", "t-sol"], vurgu=["t-sol"]),
       ad("Akılda kalsın: Simetri doğrusundan katlarsan yarılar tam oturur.", vurgu=["t-iz2"]),
       ad("Şimdi sıra sende. İki işaretli kenar eşit. Üç kesikli çizgi var.", kapa=["t-iki", "k-sar", "t-iz2", "t-sol"], ac=["soruOrn"])]
B3 = bolum("Katla bakalım", "İkizkenar ve çeşitkenar kâğıt üçgenlerin katlanması",
     grup("t-bir", poly([a, b, m], KAGIT, KAGIT, 1.5)) + kat("k-bir", [a, c, m], a, m) + grup("t-iz", cizgi((a[0], 30), (a[0], 240), SARI, 4, True))
     + grup("t-iki", poly([a3, b3, h3], KAGIT, KAGIT, 1.5), "iz-gizli") + grup("k-sar", kat("k-iki", [a3, c3, h3], a3, h3), "iz-gizli") + grup("t-iz2", cizgi((a3[0], 30), (a3[0], 240), SARI, 4, True), "iz-gizli")
     + grup("t-sol", poly([a3, b3, h3], KAGIT, "#8a6d3b", 2), "iz-gizli")
     + orn(ucgen(U, V, W, "#26315a"), esit(U, ara(U, V, .64), 2, SARI), esit(U, ara(U, W, .64), 2, SARI), kesikli("q-sim", U, orta(V, W)), kesikli("q-v", V, orta(U, W)), kesikli("q-w", W, orta(U, V))),
     ads, {0: (185, 262), 3: (196, 262)}, [0, 1, 2],
     {"soru": "Kâğıdı hangi çizgiden katlarsan yarılar tam oturur? Dokun.", "hedef": "q-sim", "ad": "iki eşit kenarın arasından geçen çizgi", "ipucu": "İlk kâğıtta kat yeri hangi iki kenarın arasından geçiyordu?"})

# 4. bölüm: eşkenar üçgen; ikizkenarda eşit kenar
e1, e2, e3 = (104, 74), (26, 74 + 78 * 3 ** .5), (182, 74 + 78 * 3 ** .5)
i1, i2, i3 = (282, 52), (230, 209), (334, 209); ih, im = ayak(i2, i1, i3), orta(i1, i3)
def uc(id_, x, kn): 
    X = [(x + p, q) for p, q in kn]; s = [round(uz(X[i], X[(i + 1) % 3]), 0) for i in range(3)]; ck = {}
    for v in s: ck.setdefault(v, len(ck) + 1)
    return tikla(id_, x - 4, 70, 112, 130, ucgen(*X, "#3a4a86") + "".join(esit(X[i], X[(i + 1) % 3], ck[s[i]], k=7) for i in range(3)))
ads = [ad("Bu üçgenin üç kenarı da eşit. Adı eşkenar üçgen.", vurgu=["t-es"]),
       ad("Üst köşeden inen çizgiye bak. Yükseklik, açıortay ve kenarortay yine bir arada.", ac=["c-1"], vurgu=["c-1"]),
       ad("Öteki iki köşeden de aynısı oluyor. Kenarların hepsi eşit, bu bir tesadüf değil.", ac=["c-2", "c-3"], vurgu=["c-2", "c-3"]),
       ad("Bir de ikizkenar üçgenin eşit kenarına bakalım. Buraya iki ayrı çizgi indi.", ac=["t-ik", "i-yuk", "i-kor"], vurgu=["i-yuk", "i-kor"]),
       ad("Turuncu çizgi dik indi: yükseklik. Yeşil çizgi ortaya gitti: kenarortay. Burada birleşmediler.", vurgu=["i-yuk", "i-kor"]),
       ad("Akılda kalsın: Çizgilerin birleşmesi, kenarların eşit olmasına bağlıdır.", vurgu=["c-1", "c-2", "c-3"]),
       ad("Şimdi sıra sende. Üç kâğıt üçgen var. Aynı işaretli kenarlar eşit.", kapa=["t-es", "c-1", "c-2", "c-3", "t-ik", "i-yuk", "i-kor"], ac=["soruOrn"])]
B4 = bolum("Üç kenar da eşit", "Eşkenar üçgende üç köşeden inen çizgiler ve ikizkenar üçgenin eşit kenarına inen iki ayrı çizgi",
     grup("t-es", ucgen(e1, e2, e3) + esit(e1, e2) + esit(e1, e3) + esit(e2, e3)) + "".join(grup(f"c-{n}", cizgi(p, orta(q, r), SARI, 5) + dik(orta(q, r), p, r, 10), "iz-gizli") for n, p, q, r in ((1, e1, e2, e3), (2, e2, e1, e3), (3, e3, e1, e2)))
     + grup("t-ik", ucgen(i1, i2, i3) + esit(i1, i2, 2) + esit(i1, i3, 2), "iz-gizli") + grup("i-kor", cizgi(i2, im, KOR, 5), "iz-gizli") + grup("i-yuk", cizgi(i2, ih, YUK, 5) + dik(ih, i2, i1, 11, YUK), "iz-gizli")
     + orn(uc("q-ce", 14, [(34, 78), (0, 186), (104, 186)]), uc("q-es", 142, [(52, 96), (0, 186), (104, 186)]), uc("q-ik", 270, [(52, 76), (12, 186), (92, 186)])),
     ads, {1: (104, 250), 3: (282, 250)}, [1, 2, 4],
     {"soru": "Hangi köşesinden katlarsan katla tam oturan kâğıda dokun.", "hedef": "q-es", "ad": "bütün kenarları eşit olan üçgen", "ipucu": "Çizgilerin birleşmesi neye bağlıydı?"},
     {"sonra": 3, "soru": "İkizkenarda kenara dik inen çizgi hangisi? Dokun.", "hedef": "i-yuk", "dokun": ["i-yuk", "i-kor"]})
IZLE = {"baslik": "Pisi çizgileri buluşturuyor",
        "hap": [{"i": 2, "c": "Üst üste gelen çizgiler {simetri doğrusunun|eşit kenarın} üzerindedir."}, {"i": 5, "c": "Çeşitkenar üçgende en uzun olan {kenarortaydır|yüksekliktir}."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Çeşitkenar Üçgen": {"bolum": 0, "kadar": 4, "vurgu": ["c-yuk", "c-aco", "c-kor"], "klip": [0, 4]},
                    "İkizkenarın Eşit Olmayan Kenarı": {"bolum": 1, "kadar": 4, "vurgu": ["c-tek", "c-odk"], "klip": [0, 4]},
                    "Simetri Doğrusu": {"bolum": 2, "kadar": 1, "vurgu": ["t-iz"], "klip": [0, 3]},
                    "İkizkenarın Eşit Kenarları": {"bolum": 3, "kadar": 5, "vurgu": ["i-yuk", "i-kor"], "klip": [3, 5]},
                    "Eşkenar Üçgen": {"bolum": 3, "kadar": 3, "vurgu": ["c-1", "c-2", "c-3"], "klip": [0, 3]},
                    "En Kısa Yol": {"bolum": 0, "kadar": 5, "vurgu": ["c-yuk"], "klip": [1, 5]}}}
