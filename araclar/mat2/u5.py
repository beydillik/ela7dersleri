"""Matematik 2. dönem 5. tema konu dosyaları (u5k1–u5k4; 27 Aralık 2026). Kart ve soru çizimleri hesaplandığı için konular bu betikten yazılır.
Kullanım: python3 -I araclar/mat2/u5.py  → public/mat2/konular/u5k*.json; ardından kendiliğinden izle/uret.py (u5k1, u5k3, u5k4) ve hizli/uret.py (u5k2) çalışır.
Konu JSON'unu elle düzenleme; burada düzelt. Kitap: s. 16–30. Sayılı örnekler bizimdir (kitabın cevap anahtarı PDF'te yok)."""
import json, os, runpy, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
globals().update({k: v for k, v in runpy.run_path(f"{K}/araclar/izle/mat2/_ucgen.py").items() if not k.startswith("__")})
RENK = ["#1d8f80", "#2364c7", "#d9661f", "#c2255c", "#2f9e44", "#7048c8"]

# ---------- kart çizimleri (120×120) ----------
a, b, c = (46, 22), (14, 94), (108, 94); f, e, d = orta(b, c), ayak(a, b, c), aciort(a, b, c)
sa = (28, 22); se, sd = ayak(sa, b, c), aciort(sa, b, c)   # çizgileri birbirinden uzak, çok çeşitkenar üçgen
U = lambda *t: ucgen(*(t or (a, b, c)), "#26315a", ACIK, 3)
ia, ib, ic = (60, 20), (26, 96), (94, 96); ih = orta(ib, ic)
ea, eb, ec = (60, 22), (17, 96.5), (103, 96.5)
yz = lambda x, y, t, r=SARI, s=12: yazi(None, x, y, t, r, s)
inc = lambda *t: kesis(t[0], aciort(t[0], t[1], t[2]), t[1], aciort(t[1], t[0], t[2]))
cen = lambda *t: ((t[0][0] + t[1][0] + t[2][0]) / 3, (t[0][1] + t[1][1] + t[2][1]) / 3)
uclu = lambda fn, t, r, w=2.4: "".join(cizgi(p, fn(p, q, s), r, w) for p, q, s in ((t[0], t[1], t[2]), (t[1], t[0], t[2]), (t[2], t[0], t[1])))
km = lambda p, q, r: orta(q, r)
ga, gb, gc = (48, 78), (12, 104), (100, 104); gh = kesis(ga, ayak(ga, gb, gc), gb, ayak(gb, ga, gc))
ra, rb, rc = (24, 24), (24, 98), (102, 98)
K1, B_, C_ = 34, (24, 72), (96, 72); m_ = (60, 72); hh = (46 ** 2 - 36 ** 2) ** .5
yaylar = "".join(yayciz(o, 46, p, q, ACO, 2.6).replace(" class='iz-ciz' pathLength='1'", "") for o, p, q in ((B_, -55, 55), (C_, 235, 125)))
KART = {
 "Temel ve Yardımcı Eleman": kart(U(sa, b, c), cizgi(sa, se, YUK, 2.6), cizgi(sa, sd, ACO, 2.6), cizgi(sa, f, KOR, 2.6)),
 "Açıortay": kart(U(), cizgi(a, d, ACO, 3), yay(a, b, d, 20), yay(a, d, c, 24)),
 "Yükseklik": kart(U(), cizgi(a, e, YUK, 3), dik(e, a, c, 11)),
 "Kenar Orta Dikme": kart(U(), cizgi((f[0], 38), (f[0], 108), ODK, 3), dik(f, a if False else (f[0], 0), c, 11), esit(b, f, 2, k=6, w=2), esit(f, c, 2, k=6, w=2)),
 "Kenarortay": kart(U(), cizgi(a, f, KOR, 3), esit(b, f, 2, k=6, w=2), esit(f, c, 2, k=6, w=2), nokta(f, KOR, 4)),
 "Kenarortay mı, Orta Dikme mi?": kart(U(), cizgi(a, f, KOR, 3), cizgi((f[0], 38), (f[0], 108), ODK, 3), nokta(f, SARI, 4)),
 "İkizkenarın Eşit Olmayan Kenarı": kart(U(ia, ib, ic), esit(ia, ib, 1, k=6, w=2), esit(ia, ic, 1, k=6, w=2), cizgi(ia, ih, KOR, 4), dik(ih, ia, ic, 11)),
 "Simetri Doğrusu": kart(poly([ia, ib, ih], "#6fb3ff", ACIK, 2), poly([ia, ih, ic], "#ffb3cd", ACIK, 2), cizgi((60, 10), (60, 110), SARI, 3, True)),
 "İkizkenarın Eşit Kenarları": kart(U(ia, ib, ic), esit(ia, ib, 1, k=6, w=2), esit(ia, ic, 1, k=6, w=2), cizgi(ib, orta(ia, ic), KOR, 3), cizgi(ib, ayak(ib, ia, ic), YUK, 3)),
 "Eşkenar Üçgen": kart(U(ea, eb, ec), uclu(km, (ea, eb, ec), KOR, 3), *[esit(p, orta(q, r), 1, k=5, w=2) for p, q, r in ((ea, ea, eb), (eb, ea, eb), (ea, ea, ec), (ec, ea, ec), (eb, eb, ec), (ec, eb, ec))]),
 "Çeşitkenar Üçgen": kart(U(sa, b, c), cizgi(sa, se, YUK, 3), cizgi(sa, sd, ACO, 3), cizgi(sa, f, KOR, 3), nokta(se, YUK, 4), nokta(sd, ACO, 4), nokta(f, KOR, 4)),
 "En Kısa Yol": kart(U(sa, b, c), cizgi(sa, f, SOLUK, 2.4, True), cizgi(sa, sd, SOLUK, 2.4, True), cizgi(sa, se, YUK, 4.5), dik(se, sa, c, 11)),
 "Açıortayların Kesişimi": kart(U(), uclu(aciort, (a, b, c), ACO), nokta(inc(a, b, c), SARI, 5)),
 "Ağırlık Merkezi": kart(U(), uclu(km, (a, b, c), KOR), nokta(cen(a, b, c), SARI, 5)),
 "Hep İçeride Olanlar": kart(U((30, 60), (14, 98), (108, 98)), nokta(inc((30, 60), (14, 98), (108, 98)), ACO, 5), nokta(cen((30, 60), (14, 98), (108, 98)), KOR, 5), yz(60, 34, "hep içeride")),
 "Dar Açılıda Yükseklikler": kart(U(), uclu(ayak, (a, b, c), YUK), nokta(kesis(a, e, b, ayak(b, a, c)), SARI, 5)),
 "Dik Açılıda Yükseklikler": kart(U(ra, rb, rc), cizgi(rb, ayak(rb, ra, rc), YUK, 3), cizgi(ra, rb, YUK, 4), cizgi(rb, rc, YUK, 4), dik(rb, ra, rc, 14), nokta(rb, SARI, 6)),
 "Geniş Açılıda Yükseklikler": kart(U(ga, gb, gc), cizgi(gb, gh, YUK, 2.4, True), cizgi(gc, gh, YUK, 2.4, True), cizgi(ayak(ga, gb, gc), gh, YUK, 2.4, True), nokta(gh, SARI, 5)),
 "Pergel ve Ölçüsüz Cetvel": kart(pergel((36, 78), (76, 78), 44), cetvel(18, 88, 84)),
 "Önce Orta Nokta": kart(U(), esit(b, f, 2, k=6, w=2), esit(f, c, 2, k=6, w=2), nokta(f, SARI, 6), nokta(a, ACIK, 4)),
 "İki Yay, Aynı Açıklık": kart(cizgi(B_, C_, ACIK, 3), yaylar, nokta((60, 72 - hh), SARI, 4.5), nokta((60, 72 + hh), SARI, 4.5), nokta(B_, ACIK, 4), nokta(C_, ACIK, 4)),
 "K ile L'yi Birleştir": kart(cizgi(B_, C_, ACIK, 3), yaylar, cizgi((60, 72 - hh), (60, 72 + hh), ODK, 3), nokta((60, 72 - hh), SARI, 4.5), nokta((60, 72 + hh), SARI, 4.5), yz(74, 72 - hh - 4, "K"), yz(74, 72 + hh + 12, "L"), nokta(m_, KOR, 4)),
 "Köşeyle Birleştir": kart(U(), cizgi(f, a, KOR, 4), nokta(f, KOR, 5), nokta(a, SARI, 5)),
 "Orta Dikme Yetince": kart(U(ia, ib, ic), esit(ia, ib, 1, k=6, w=2), esit(ia, ic, 1, k=6, w=2), cizgi((60, 8), (60, 112), ODK, 3.4), nokta(ia, SARI, 5)),
}

# ---------- soru çizimleri (300×180) ----------
A, B, C = (120, 28), (50, 144), (262, 144); D, E, F = aciort(A, B, C), ayak(A, B, C), orta(B, C)
H3 = lambda p=A, q=B, r=C, n="ABC": harf(None, p, n[0], -14, 2) + harf(None, q, n[1], -14, 10) + harf(None, r, n[2], 14, 10)
B7, C7 = (75, 144), (253, 144); D7 = aciort(A, B7, C7)   # A açısı gerçekten 70°
taban = lambda p, q, t, y=166: yazi(None, (p[0] + q[0]) / 2, y, t, SARI, 15)
IA, IB, IC = (150, 24), (90, 144), (210, 144); IH = orta(IB, IC)
G = cen(A, B, C)
GA, GB, GC = (120, 90), (60, 150), (240, 150); GH = kesis(GA, ayak(GA, GB, GC), GB, ayak(GB, GA, GC))
SV = {
 "aci": gorsel("ABC üçgeninde AD çizgisi, iki yanındaki 35 derecelik açılar", ucgen(A, B7, C7, "#26315a"), cizgi(A, D7, ACIK, 3.5), yay(A, B7, D7, 26), yay(A, D7, C7, 30), *[yazi(None, *(lambda p: (p[0], p[1] + 5))(yayyeri(A, p, q, 58)), "35°", SARI, 13) for p, q in ((B7, D7), (D7, C7))], H3(A, B7, C7), harf(None, D7, "D", 0, 20)),
 "bf": gorsel("ABC üçgeninde AF kenarortayı, BF 7 santimetre", ucgen(A, B, C, "#26315a"), cizgi(A, F, KOR, 3.5), nokta(F, KOR, 5), H3(), harf(None, F, "F", 0, 22), taban(B, F, "7 cm")),
 "ikiz": gorsel("İkizkenar ABC üçgeninde AH yüksekliği, BC 10 santimetre", ucgen(IA, IB, IC, "#26315a"), esit(IA, IB), esit(IA, IC), cizgi(IA, IH, YUK, 3.5), dik(IH, IA, IC, 13), H3(IA, IB, IC), harf(None, IH, "H", 0, 18), yazi(None, 248, 60, "BC = 10 cm", SARI, 14)),
 "g": gorsel("ABC üçgeninde iki kenarın orta noktası karşı köşelere bağlanmış, çizgiler G noktasında kesişiyor", ucgen(A, B, C, "#26315a"), cizgi(A, F, "#cfe0ff", 3), cizgi(C, orta(A, B), "#cfe0ff", 3), esit(B, F, 1), esit(F, C, 1), esit(A, orta(A, B), 2), esit(orta(A, B), B, 2), nokta(G, SARI, 6), harf(None, G, "G", 14, -8, SARI), H3()),
 "h": gorsel("Bir üçgen ve üçgenin üstünde, dışarıda duran H noktası", ucgen(GA, GB, GC, "#26315a"), cizgi(GB, GH, YUK, 2.6, True), cizgi(GC, GH, YUK, 2.6, True), cizgi(ayak(GA, GB, GC), GH, YUK, 2.6, True), nokta(GH, SARI, 6), harf(None, GH, "H", 16, 4, SARI)),
}
S = lambda soru, sec, dogru, ipucu, acik, kav=None, **k: {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k}
N = lambda soru, cevap, ipucu, acik, adim, kav=None, **k: {"soru": soru, "cevap": str(cevap), "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k, "yardim": {"adimlar": adim}}
def KV(ad, aciklama, ek, akilda, soru): return {"ad": ad, "aciklama": aciklama, "ek": ek, "akilda": akilda, "soru": soru}

KONU = {}
KONU["u5k1"] = {"giris": "Üçgenin kenarları ve açıları var. Peki üzerine başka hangi çizgiler çizilir? Kâğıttan bir üçgeni katlayarak dört özel çizgi bulacağız: açıortay, yükseklik, kenar orta dikme ve kenarortay.",
 "kavramlar": [
  KV("Temel ve Yardımcı Eleman", "Üçgenin kenarları ve açıları temel elemandır. Açıortay, yükseklik, kenar orta dikme ve kenarortay ise yardımcı elemandır.", "Yardımcı elemanları üçgene sonradan biz çizeriz.", "Temel: kenar ve açı",
     S("Yükseklik ve kenarortay üçgenin nasıl elemanlarıdır?", ["Temel eleman", "Yardımcı eleman", "Dış eleman"], 1, "Bilgi kartının ilk iki cümlesini karşılaştır.", "Kenar ve açı temel; açıortay, yükseklik, kenar orta dikme ve kenarortay yardımcı elemandır. (s. 21)")),
  KV("Açıortay", "Üçgenin bir iç açısını iki eş açıya bölen ve karşı kenarı kesen çizgiye açıortay denir.", "İki yan kenar üst üste gelecek biçimde katlarsan kat izi açıortay olur.", "Açıyı ikiye böler",
     S("Açıortay neyi iki eş parçaya böler?", ["Bir açıyı", "Bir kenarı", "Üçgenin çevresini"], 0, "Bu çizginin adındaki ilk kelimeye bak.", "Açıortay bir iç açıyı iki eş açıya böler. (s. 16)")),
  KV("Yükseklik", "Bir köşeden karşı kenara ya da kenarın uzantısına çizilen dikmeye yükseklik denir.", "Alt kenarı kendi üstüne, tepe köşesinin hizasından katlarsan kat izi yükseklik olur.", "Köşeden dik iner",
     N("Yükseklik, indiği kenarla kaç derecelik açı yapar?", 90, "Karttaki köşeli işaretin anlamını düşün.", "Yükseklik kenara dik iner; dik açı 90°'dir. (s. 17)", ["Yükseklik kenara nasıl iner?", "Dik açının ölçüsünü düşün."], birim="°")),
  KV("Kenar Orta Dikme", "Bir kenarı dik kesen ve iki eşit parçaya ayıran çizgiye kenar orta dikme denir.", "İki köşe üst üste gelecek biçimde katlarsan kat izi kenar orta dikme olur.", "Hem ortada hem dik",
     S("Kenar orta dikmenin iki özelliği hangisinde birlikte verilmiştir?", ["Açıyı böler ve köşeden çıkar.", "Köşeden çıkar ve kenara diktir.", "Kenarı ortalar ve kenara diktir."], 2, "Çizginin adındaki üç kelimeyi tek tek düşün.", "Kenar orta dikme kenarı iki eşit parçaya ayırır ve kenara diktir. (s. 18)")),
  KV("Kenarortay", "Bir kenarın orta noktasını karşısındaki köşeyle birleştiren doğru parçasına kenarortay denir.", "Önce katlayarak kenarın ortasını buluruz, sonra bu noktayı köşeye bağlarız.", "Köşeden kenarın ortasına",
     S("Kenarortay hangi iki noktayı birleştirir?", ["İki köşeyi", "Bir köşe ile karşı kenarın ortasını", "İki kenarın ortasını"], 1, "Bilgi kartında birleştirilen iki noktayı bul.", "Kenarortay, kenarın orta noktası ile karşı köşeyi birleştirir. (s. 18)")),
  KV("Kenarortay mı, Orta Dikme mi?", "İkisi de kenarın ortasından geçer. Kenarortay her zaman köşeden çıkar; kenar orta dikme her zaman kenara diktir.", "Şüphede kalırsan iki şeye bak: Çizgi köşeden çıkıyor mu? Kenarla dik açı yapıyor mu?", "Köşe mi, dik açı mı?",
     S("Hangisi her üçgende kenara diktir?", ["Kenarortay", "Açıortay", "Kenar orta dikme"], 2, "Çizgilerin adlarını yavaşça oku.", "Kenar orta dikme her zaman kenara diktir; kenarortayın dik olması gerekmez. (s. 18)")),
 ],
 "akildaKalsin": ["Kenar ve açı, üçgenin temel elemanlarıdır.", "Açıortay, bir açıyı iki eş parçaya böler.", "Yükseklik, köşeden karşı kenara dik iner.", "Kenar orta dikme, kenarı ortasından dik keser.", "Kenarortay, köşeyi karşı kenarın ortasına bağlar.", "Katlayınca kalan iz, bize bu çizgileri gösterir."],
 "sorular": [
  S("Görseldeki AD hangi yardımcı elemandır?", ["Kenarortay", "Yükseklik", "Açıortay"], 2, "AD çizgisinin iki yanındaki sayıları karşılaştır.", "AD, A açısını 35° ve 35° olmak üzere iki eş açıya bölüyor; bu bir açıortaydır. (s. 16)", "Açıortay", svg=SV["aci"]),
  N("Açıortay bir açıyı 27° ve 27° olarak ikiye böldü. Bölünmeden önce açı kaç dereceydi?", 54, "Bütün açı, iki parçadan oluşur.", "27 + 27 = 54°. (s. 16)", ["Verilenler açının iki parçasıdır.", "Bütünü bulmak için iki parçayı topla."], "Açıortay", birim="°"),
  S("Kâğıt üçgenin iki köşesini üst üste getirip katladın. Kat izi hangi yardımcı elemandır?", ["Kenar orta dikme", "Açıortay", "Yükseklik"], 0, "Üçüncü katlamayı gözünde canlandır.", "İki köşe üst üste gelince kat izi, aradaki kenarı ortasından dik keser. Bu, kenar orta dikmedir. (s. 17–18)", "Kenar Orta Dikme"),
  N("AF kenarortay ve BF = 7 cm. BC kenarı kaç santimetredir?", 14, "F noktası BC kenarının neresinde?", "F orta nokta olduğu için FC de 7 cm'dir. 7 + 7 = 14 cm. (s. 18)", ["Kenarortay, karşı kenarın hangi noktasına gider?", "FC'nin uzunluğunu da yaz.", "İki parçayı topla."], "Kenarortay", birim="cm", svg=SV["bf"]),
  S("Hangisi üçgenin temel elemanıdır?", ["Kenar orta dikme", "Kenar", "Açıortay"], 1, "Üçgeni ilk çizdiğinde kendiliğinden oluşanı düşün.", "Kenarlar ve açılar temel elemandır. (s. 21)", "Temel ve Yardımcı Eleman"),
  S("Zeynep, gönyeyle bir köşeden karşı kenara 90° yapan bir çizgi çizdi. Ne çizdi?", ["Kenarortay", "Yükseklik", "Açıortay"], 1, "Çizginin nereden başladığına ve kenarla yaptığı açıya bak.", "Köşeden karşı kenara çizilen dikme yüksekliktir. (s. 17)", "Yükseklik"),
  S("Bir çizgi köşeden çıkıyor, kenarı ortalıyor ama kenara dik değil. Bu çizgi hangisidir?", ["Kenarortay", "Yükseklik", "Kenar orta dikme"], 0, "Önce “dik değil” sözüne uymayanları ele.", "Yükseklik ve kenar orta dikme diktir. Köşeyi kenarın ortasına bağlayan çizgi kenarortaydır. (s. 17–18)", "Kenarortay"),
  S("Kenarortay ile kenar orta dikmenin ortak yanı hangisidir?", ["İkisi de her zaman bir köşeden çıkar.", "İkisi de her zaman kenara diktir.", "İkisi de kenarın orta noktasından geçer."], 2, "Her şıkkı iki çizgi için ayrı ayrı kontrol et.", "Kenar orta dikme köşeden çıkmak, kenarortay dik olmak zorunda değildir. İkisi de orta noktadan geçer. (s. 18)", "Kenarortay mı, Orta Dikme mi?"),
 ]}
KONU["u5k2"] = {"giris": "Açıortay, yükseklik, kenarortay ve kenar orta dikme bazen aynı çizgi olur, bazen ayrı ayrı durur. Hangi üçgende ne olduğunu göreceğiz.",
 "kavramlar": [
  KV("Çeşitkenar Üçgen", "Çeşitkenar üçgende aynı köşeden çıkan yükseklik, açıortay ve kenarortay üç ayrı çizgidir.", "Üç kenarı farklı uzunluktadır. Bu yüzden açıortay karşı kenarı iki eşit parçaya bölmez.", "Her çizgi ayrı yerde",
     S("Çeşitkenar üçgende bir köşeden çizilen açıortay, yükseklik ve kenarortay nasıl durur?", ["Hepsi üst üste gelir.", "Üçü de ayrı çizgidir.", "Hiçbiri köşeden çıkmaz."], 1, "Karttaki üç renkli çizgiye bak.", "Çeşitkenar üçgende bu üç çizgi birbirinden ayrıdır. (s. 20, 25)")),
  KV("İkizkenarın Eşit Olmayan Kenarı", "İkizkenar üçgende, eşit olmayan kenara çizilen dört yardımcı eleman üst üste gelir.", "Tepe köşesinden inen tek çizgi hem açıortay hem yükseklik hem de kenarortaydır. Kenar orta dikme de bu çizginin üstündedir.", "Dört çizgi bir arada",
     S("İkizkenar üçgende dört yardımcı eleman hangi kenarda üst üste gelir?", ["Eşit kenarların ikisinde", "Kenarların hepsinde", "Eşit olmayan kenarda"], 2, "Bilgi kartının ilk cümlesine bak.", "Dördü yalnız eşit uzunlukta olmayan kenarda çakışır. (s. 21)")),
  KV("Simetri Doğrusu", "İkizkenar üçgende üst üste gelen bu çizgiler, üçgenin simetri doğrusunun üzerindedir.", "Üçgeni bu doğrudan katlarsan iki yarısı tam üst üste gelir.", "Katla, yarılar tam otursun",
     S("İkizkenar üçgeni simetri doğrusundan katlarsan ne olur?", ["İki yarı tam üst üste gelir.", "Bir yarı ötekinden taşar.", "Üçgenin açıları büyür."], 0, "Karttaki iki renkli yarıyı üst üste düşün.", "Simetri doğrusu şekli iki eş yarıya ayırır. (s. 20–21)")),
  KV("İkizkenarın Eşit Kenarları", "Tabanı farklı uzunlukta olan ikizkenar üçgende, eşit kenarlara çizilen kenarortay o kenara dik değildir.", "Bu kenarlarda kenarortay ile yükseklik iki ayrı çizgidir.", "Eşit kenarda çizgiler ayrı",
     S("Tabanı farklı uzunlukta olan ikizkenar üçgende, eşit kenarlardan birine çizilen kenarortay için hangisi doğrudur?", ["Aynı zamanda yüksekliktir.", "Kenara dik değildir.", "Simetri doğrusudur."], 1, "Bilgi kartında “dik” sözünün geçtiği yeri bul.", "Eşit kenarlara ait kenarortay ile yükseklik ayrı çizgilerdir. (s. 21)")),
  KV("Eşkenar Üçgen", "Eşkenar üçgende dört yardımcı eleman, üç kenarın her birinde üst üste gelir.", "Bu bir tesadüf değil, bütün kenarların eşit olmasının sonucudur.", "Üç kenarda da çakışır",
     S("Eşkenar üçgende dört çizginin çakıştığı kaç kenar vardır?", ["Yalnız bir kenar", "İki kenar", "Üç kenar"], 2, "Eşkenar üçgende hangi kenar ötekilerden farklı?", "Eşkenar üçgenin bütün kenarlarında dört yardımcı eleman çakışır. (s. 21)")),
  KV("En Kısa Yol", "Çeşitkenar üçgende aynı köşeden çıkan üç çizginin en kısası yükseklik, en uzunu kenarortaydır.", "Açıortayın uzunluğu ikisinin arasında kalır.", "Dik giden en kısa",
     S("Çeşitkenar üçgende aynı köşeden çıkan yükseklik, açıortay ve kenarortaydan uzunluğu ortada kalan hangisidir?", ["Yükseklik", "Açıortay", "Kenarortay"], 1, "En kısayı ve en uzunu ayır, geriye kalana bak.", "Sıra kısadan uzuna: yükseklik, açıortay, kenarortay. (s. 25)")),
 ],
 "akildaKalsin": ["Çeşitkenar üçgende aynı köşeden çıkan üç çizgi ayrıdır.", "İkizkenar üçgende dört çizgi, eşit olmayan kenarda üst üste gelir.", "Üst üste gelen çizgiler simetri doğrusunun üzerindedir.", "Eşkenar üçgende dört çizgi her kenarda üst üste gelir.", "Aynı köşeden çıkan üç çizginin en kısası yüksekliktir.", "Çeşitkenar üçgende en uzun olan kenarortaydır."],
 "sorular": [
  N("Görselde AB = AC, AH yükseklik ve BC = 10 cm. BH kaç santimetredir?", 5, "Bu üçgende yükseklik aynı zamanda başka hangi çizgidir?", "İkizkenar üçgende bu yükseklik aynı zamanda kenarortaydır. 10 ÷ 2 = 5 cm. (s. 21)", ["AB = AC olduğuna göre üçgen hangi türden?", "H noktası BC'nin neresinde olur?", "BC'yi ikiye böl."], "İkizkenarın Eşit Olmayan Kenarı", birim="cm", svg=SV["ikiz"]),
  N("Eşkenar üçgenin kaç simetri doğrusu vardır?", 3, "Kâğıt bir eşkenar üçgeni kaç farklı biçimde ortadan katlarsın?", "Her kenarda dört çizgi çakışır ve bir simetri doğrusu oluşturur. Üç kenar için 3 doğru. (s. 21)", ["Bir köşeden katlayınca yarılar üst üste gelir.", "Bunu öteki köşelerden de dene ve say."], "Simetri Doğrusu"),
  N("Çeşitkenar üçgende A köşesinden çıkan yükseklik, açıortay ve kenarortayın uzunlukları 8 cm, 9 cm ve 11 cm. Kenarortay kaç santimetredir?", 11, "Üç çizginin uzunluk sırasını düşün.", "En kısa yükseklik, en uzun kenarortaydır. Kenarortay 11 cm'dir. (s. 25)", ["En kısa olan hangi çizgi?", "En uzun olan hangi çizgi?", "Sayıları bu sırayla eşleştir."], "En Kısa Yol", birim="cm"),
  S("Bir üçgende dört yardımcı eleman yalnız 9 cm'lik kenarda çakışıyor. Öteki iki kenar hangisi olabilir?", ["9 cm ve 9 cm", "6 cm ve 6 cm", "6 cm ve 9 cm"], 1, "“Yalnız” sözüne dikkat et, sonra her şıktaki üçgenin türünü bul.", "Çakışma yalnız bir kenarda ise üçgen ikizkenardır ve 9 cm eşit olmayan kenardır. Öteki ikisi eşit: 6 cm ve 6 cm. (s. 21)", "İkizkenarın Eşit Olmayan Kenarı"),
  S("Çeşitkenar bir üçgende açıortay çizildi. Hangisi kesinlikle doğrudur?", ["Bir açıyı iki eş açıya böler.", "Karşı kenarı iki eşit parçaya böler.", "Karşı kenara diktir."], 0, "Açıortayın tanımını düşün, sonra üçgenin türüne bak.", "Açıortay açıyı böler. Çeşitkenar üçgende karşı kenarı ortalamaz ve ona dik olmaz. (s. 20)", "Çeşitkenar Üçgen"),
  S("Bir üçgenin üç kenarında da kenarortay aynı zamanda yükseklik. Bu üçgen hangi türdendir?", ["Çeşitkenar", "Eşit kenarları 5 cm, tabanı 8 cm olan ikizkenar", "Eşkenar"], 2, "“Üç kenarında da” sözüne dikkat et.", "Bütün kenarlarda çakışma yalnız eşkenar üçgende olur. (s. 21, 27)", "Eşkenar Üçgen"),
  N("Eşkenar üçgenin bir açısı 60°'dir. Bu köşeden çizilen yükseklik açıyı iki parçaya ayırır. Parçalardan biri kaç derecedir?", 30, "Eşkenar üçgende yükseklik hangi görevi de yapar?", "Eşkenar üçgende yükseklik aynı zamanda açıortaydır. 60 ÷ 2 = 30°. (s. 21)", ["Eşkenar üçgende yükseklik başka hangi çizgiyle çakışır?", "O çizgi açıya ne yapar? 60'a uygula."], "Eşkenar Üçgen", birim="°"),
  S("Kenarları 7 cm, 7 cm ve 4 cm olan üçgen için Berk, “Her kenarortay kenarına diktir.” dedi. Berk haklı mı?", ["Haklı, üç kenarortay da diktir.", "Haksız, hiçbir kenarortay dik değildir.", "Haksız, yalnız 4 cm'lik kenara çizilen diktir."], 2, "Eşit kenarları ve eşit olmayan kenarı ayrı ayrı düşün.", "İkizkenar üçgende kenarortay yalnız eşit olmayan kenara diktir. (s. 21)", "İkizkenarın Eşit Kenarları"),
 ]}
KONU["u5k3"] = {"giris": "Bir üçgende üç açıortay, üç kenarortay ve üç yükseklik çizebiliriz. Aynı türden üç çizgi hep tek noktada buluşur. Peki bu nokta içeride mi, dışarıda mı?",
 "kavramlar": [
  KV("Açıortayların Kesişimi", "Bir üçgenin üç açıortayı tek bir noktada kesişir.", "Bu nokta her üçgende iç bölgededir.", "Üç açıortay, tek nokta",
     S("Bir üçgenin üç açıortayı kaç farklı noktada kesişir?", ["Üç", "İki", "Bir"], 2, "Karttaki sarı noktayı say.", "Üç açıortay tek bir noktada kesişir. (s. 22–23)")),
  KV("Ağırlık Merkezi", "Bir üçgende kenarortayların kesiştiği noktaya ağırlık merkezi denir.", "Karton bir üçgeni bu noktadan kalem ucuna koyarsan dengede durur.", "Kenarortayların buluşma yeri",
     S("Ağırlık merkezi hangi çizgilerin kesiştiği noktadır?", ["Kenarortayların", "Yüksekliklerin", "Açıortayların"], 0, "Bilgi kartının ilk cümlesinde bir çizgi adı var.", "Kenarortayların kesiştiği noktaya ağırlık merkezi denir. (s. 23)")),
  KV("Hep İçeride Olanlar", "Açıortaylar ve kenarortaylar, üçgenin türü ne olursa olsun iç bölgede kesişir.", "Dar, dik ya da geniş açılı olması bunu değiştirmez.", "Açıortay, kenarortay: hep iç",
     S("Hangi ikisinin kesişim noktası her üçgende içeridedir?", ["Yükseklikler ve açıortaylar", "Açıortaylar ve kenarortaylar", "Yükseklikler ve kenarortaylar"], 1, "Üçgenin türüne göre yeri değişen çizgiyi ele.", "Açıortayların ve kenarortayların kesişim noktası her zaman iç bölgededir. (s. 23)")),
  KV("Dar Açılıda Yükseklikler", "Dar açılı üçgende yükseklikler iç bölgede kesişir.", "Dar açılı üçgenin bütün açıları 90°'den küçüktür.", "Dar açılı: içeride",
     S("Dar açılı üçgende yüksekliklerin kesiştiği nokta nerededir?", ["Bir köşede", "İç bölgede", "Dış bölgede"], 1, "Karttaki sarı noktanın yerine bak.", "Dar açılı üçgende yükseklikler iç bölgede kesişir. (s. 25)")),
  KV("Dik Açılıda Yükseklikler", "Dik açılı üçgende yükseklikler dik açının köşesinde kesişir.", "Birbirine dik iki kenar zaten birer yüksekliktir. Üçüncü yükseklik de aynı köşeden çıkar.", "Dik açılı: dik köşede",
     S("Dik açılı üçgende yüksekliklerin ikisi zaten çizilidir. Bunlar nedir?", ["Birbirine dik iki kenar", "En uzun kenar ve bir açı", "İki kenarortay"], 0, "Bilgi kartının ikinci cümlesine bak.", "Dik kenarlar birbirine dik indiği için birer yüksekliktir. (s. 24–25)")),
  KV("Geniş Açılıda Yükseklikler", "Geniş açılı üçgende yüksekliklerin uzantıları dış bölgede kesişir.", "İki yükseklik, kenarın kendisine değil uzantısına iner. Bu yüzden kenarları uzatarak çizeriz.", "Geniş açılı: dışarıda",
     S("Geniş açılı üçgende yükseklik çizerken neden bazı kenarları uzatırız?", ["Üçgeni büyütmek için", "Kenarı ortalamak için", "Dikme kenarın uzantısına indiği için"], 2, "Yüksekliğin nereye indiğini söyleyen cümleyi oku.", "Geniş açılı üçgende iki yükseklik kenarların uzantısına iner. (s. 24–25)")),
 ],
 "akildaKalsin": ["Üç açıortay tek noktada, iç bölgede kesişir.", "Kenarortayların kesiştiği noktaya ağırlık merkezi denir.", "Dar açılı üçgende yükseklikler iç bölgede kesişir.", "Dik açılı üçgende yükseklikler dik açının köşesinde kesişir.", "Geniş açılı üçgende yükseklikler dış bölgede kesişir.", "Ağırlık merkezi her üçgende iç bölgededir."],
 "sorular": [
  S("Görselde iki kenarın orta noktası karşı köşelere bağlanmış. G noktasına ne ad verilir?", ["Ağırlık merkezi", "Dik köşe", "Kenar orta dikme"], 0, "Orta noktayı köşeye bağlayan çizginin adını bul.", "Bu çizgiler kenarortaydır; kesiştikleri nokta ağırlık merkezidir. (s. 23)", "Ağırlık Merkezi", svg=SV["g"]),
  N("Bir üçgenin yükseklikleri tam bir köşesinde kesişti. Bu üçgenin en büyük açısı kaç derecedir?", 90, "Hangi tür üçgende böyle olur?", "Yükseklikler yalnız dik açılı üçgende bir köşede kesişir; en büyük açı 90°'dir. (s. 25)", ["Kesişim içeride değil, dışarıda da değil.", "Bu üçgenin türünü söyle.", "O türün adını veren açıyı yaz."], "Dik Açılıda Yükseklikler", birim="°"),
  S("Bir üçgenin yükseklikleri iç bölgede kesişiyor. Açıları hangisi olabilir?", ["100°, 50°, 30°", "90°, 45°, 45°", "70°, 60°, 50°"], 2, "Her şıkta en büyük açıya bak.", "Kesişim içerideyse üçgen dar açılıdır; bütün açıları 90°'den küçüktür. (s. 25)", "Dar Açılıda Yükseklikler"),
  S("Hangisi her üçgen için doğrudur?", ["Yükseklikler iç bölgede kesişir.", "Kenarortaylar iç bölgede kesişir.", "Açıortaylar bir köşede kesişir."], 1, "Her cümleyi geniş açılı bir üçgende dene.", "Kenarortayların kesişim noktası her zaman iç bölgededir. (s. 23)", "Hep İçeride Olanlar"),
  N("Bir üçgende en çok kaç kenarortay çizilebilir?", 3, "Her kenarın bir orta noktası var.", "Üç kenarın her birine bir kenarortay çizilir: 3. (s. 23)", ["Üçgenin kaç kenarı var?", "Her kenar için bir kenarortay say."], "Ağırlık Merkezi"),
  S("Ece, “Geniş açılı üçgende ağırlık merkezi dışarıda olur.” dedi. Bu söz için ne dersin?", ["Yanlış, bir köşede olur.", "Doğru, çünkü yükseklikler dışarıda kesişir.", "Yanlış, içeride olur."], 2, "Ece hangi iki çizgiyi karıştırmış olabilir?", "Dışarıda kesişen yüksekliklerdir. Ağırlık merkezi her üçgende iç bölgededir. (s. 23, 25)", "Hep İçeride Olanlar"),
  S("Görselde yüksekliklerin uzantıları H noktasında kesişiyor. Bu üçgen hangi türdendir?", ["Geniş açılı", "Dar açılı", "Dik açılı"], 0, "H noktası üçgenin neresinde?", "Kesişim noktası dış bölgede olduğuna göre üçgen geniş açılıdır. (s. 25)", "Geniş Açılıda Yükseklikler", svg=SV["h"]),
  S("Efe aynı üçgende açıortayların ve yüksekliklerin kesişim noktalarını işaretledi. Biri içeride, biri dışarıda çıktı. İçerideki hangi çizgilerin noktasıdır?", ["Yüksekliklerin", "Açıortayların", "İkisi de olabilir"], 1, "Hangi çizginin noktası üçgenin türüne göre yer değiştirir?", "Açıortaylar her üçgende iç bölgede kesişir. Dışarıdaki nokta yüksekliklerindir. (s. 23, 25)", "Açıortayların Kesişimi"),
 ]}
KONU["u5k4"] = {"giris": "Kenarortayı cetvelle ölçmeden çizebilir miyiz? Evet! Pergel ve ölçüsüz cetvelle önce kenarın ortasını bulacak, sonra bu noktayı köşeyle birleştireceğiz. Buna inşa etmek denir.",
 "kavramlar": [
  KV("Pergel ve Ölçüsüz Cetvel", "Kenarortay inşasında yalnız iki araç kullanılır: pergel ve ölçüsüz cetvel.", "Ölçüsüz cetvelde sayı yoktur. Onunla ölçmeyiz, yalnız düz çizgi çizeriz.", "Ölçmek yok, çizmek var",
     S("Ölçüsüz cetvel ne işe yarar?", ["Uzunluk ölçmeye", "Düz çizgi çizmeye", "Açı ölçmeye"], 1, "Bu cetvelde sayı olmadığını düşün.", "Ölçüsüz cetvelle yalnız düz çizgi çizilir. (s. 28)")),
  KV("Önce Orta Nokta", "Kenarortay iki noktayı birleştirir: köşe ve karşı kenarın orta noktası.", "Köşe zaten hazırdır. Bu yüzden inşa, orta noktayı bulmakla başlar.", "İlk iş: orta nokta",
     S("Kenarortay inşasında önce hangi nokta bulunur?", ["Kenarın orta noktası", "Ağırlık merkezi", "Yüksekliğin indiği nokta"], 0, "Hazır olmayan noktayı düşün.", "Önce kenarın orta noktası belirlenir. (s. 28)")),
  KV("İki Yay, Aynı Açıklık", "Pergelin ucu önce kenarın bir ucuna, sonra öteki ucuna konur. Aynı açıklıkla iki yay çizilir.", "Açıklık kenarın yarısından büyük olmalıdır. Yoksa yaylar iki noktada kesişmez.", "Pergelin ayarını bozma",
     S("İkinci yayı çizmeden önce pergelin açıklığı ne olmalı?", ["Biraz büyütülmeli", "Yarıya indirilmeli", "Hiç değişmemeli"], 2, "Kartın akılda kalsın sözüne bak.", "İki yay da aynı açıklıkla çizilir. (s. 28)")),
  KV("K ile L'yi Birleştir", "Yayların kesiştiği K ve L noktaları cetvelle birleştirilir. Bu çizgi, kenarın orta dikmesidir.", "Orta dikmenin kenarı kestiği yer, aradığımız orta noktadır.", "Orta dikme ortayı gösterir",
     S("K ile L'yi birleştiren çizgi, alt kenarın neyidir?", ["Açıortayı", "Orta dikmesi", "Yüksekliği"], 1, "Kartın ikinci cümlesini oku.", "K ve L'yi birleştiren çizgi kenarın orta dikmesidir. (s. 28)")),
  KV("Köşeyle Birleştir", "Son adımda orta nokta, karşısındaki köşeyle birleştirilir. Oluşan doğru parçası kenarortaydır.", "Yaylar ve orta dikme yalnız orta noktayı bulmak içindir.", "Son çizgi kenarortay",
     S("Orta noktayı buldun. Kenarortay için onu nereyle birleştirirsin?", ["K noktasıyla", "Kenarın bir ucuyla", "Karşısındaki köşeyle"], 2, "Kenarortayın nereden nereye gittiğini düşün.", "Orta nokta, kenarın karşısındaki köşeyle birleştirilir. (s. 28–29)")),
  KV("Orta Dikme Yetince", "İkizkenar üçgenin eşit olmayan kenarında orta dikme, karşıdaki köşeden de geçer. Eşkenar üçgende bu, her kenarda olur.", "O zaman kenarortay, orta dikmenin üzerindedir. Ayrıca birleştirmeye gerek kalmaz.", "İkizkenarda bir, eşkenarda üç kenar",
     S("Hangi üçgende orta dikme, üç kenarda da karşı köşeden geçer?", ["Eşkenar üçgende", "Çeşitkenar üçgende", "Hiçbir üçgende"], 0, "Bilgi kartında “her kenarda” sözünü bul.", "Eşkenar üçgende her kenarın orta dikmesi karşı köşeden geçer. (s. 29)")),
 ],
 "akildaKalsin": ["Kenarortay inşasında önce kenarın orta noktası bulunur.", "İki yay da aynı pergel açıklığıyla çizilir.", "Pergel açıklığı, kenarın yarısından büyük olmalıdır.", "Orta dikme, kenarın orta noktasını gösterir.", "Son adımda orta nokta, karşısındaki köşeyle birleştirilir.", "Eşkenar üçgende orta dikme her kenarda köşeden de geçer."],
 "sorular": [
  S("BC kenarı 10 cm. Yayların iki noktada kesişmesi için pergel açıklığı hangisi olabilir?", ["3 cm", "4 cm", "7 cm"], 2, "Yaylar birbirine yetişmezse kesişebilir mi?", "Açıklık 10 ÷ 2 = 5 cm'den büyük olmalı. 7 cm uygundur. (s. 28)", "İki Yay, Aynı Açıklık"),
  S("Kenarortay inşasının adımları hangisinde doğru sıradadır?", ["Köşeyle birleştir, iki yay çiz, orta noktayı bul", "İki yay çiz, orta noktayı bul, köşeyle birleştir", "Orta noktayı bul, köşeyle birleştir, iki yay çiz"], 1, "Yayların ne işe yaradığını düşün.", "Yaylar orta noktayı buldurur; en son köşeyle birleştirilir. (s. 28–29)", "Köşeyle Birleştir"),
  N("BC kenarı 18 cm. İnşada orta dikme BC'yi F noktasında kesti. FC kaç santimetredir?", 9, "Orta dikme kenarı nasıl böler?", "F, BC'nin orta noktasıdır. 18 ÷ 2 = 9 cm. (s. 28)", ["F noktası BC'nin neresindedir?", "18'i iki eşit parçaya ayır."], "K ile L'yi Birleştir", birim="cm"),
  S("Ali çeşitkenar üçgende K ile L'yi birleştirdi ve “Kenarortay bitti.” dedi. Hangi adımı unuttu?", ["Orta noktayı köşeyle birleştirmeyi", "Pergelin açıklığını değiştirmeyi", "Kenarı cetvelle ölçmeyi"], 0, "Ali'nin çizdiği çizginin adını düşün.", "Ali orta dikmeyi çizdi. Orta noktayı karşı köşeyle birleştirmeliydi. (s. 28–29)", "Köşeyle Birleştir"),
  N("B ve C merkezli yaylar 8 cm açıklıkla çizildi ve K noktasında kesişti. KC kaç santimetredir?", 8, "K noktası C merkezli yayın üzerinde.", "Yayın her noktası merkeze pergel açıklığı kadar uzaktır. KC = 8 cm. (s. 28)", ["C merkezli yay hangi açıklıkla çizildi?", "K bu yayın üzerinde. C'ye uzaklığını yaz."], "İki Yay, Aynı Açıklık", birim="cm"),
  N("ABC üçgeninde BC kenarının orta dikmesi A köşesinden geçti. AB = 7 cm ise AC kaç santimetredir?", 7, "Orta dikme hangi tür üçgende karşı köşeden geçiyordu?", "Orta dikme karşı köşeden geçiyorsa AB ile AC eşittir. AC = 7 cm. (s. 29)", ["Üçgeni çiz, BC altta olsun.", "Bu üçgenin yan kenarlarını karşılaştır."], "Orta Dikme Yetince", birim="cm"),
  S("Selin inşa yaparken kenarın ortasını cetvelin sayılarına bakarak buldu. Neden kurala uymadı?", ["Pergel hiç kullanılmamalıydı.", "Üçgen çeşitkenar olmamalıydı.", "İnşada ölçüm yapılmaz."], 2, "İnşada hangi cetvelin kullanıldığını düşün.", "İnşada yalnız pergel ve ölçüsüz cetvel kullanılır; uzunluk ölçülmez. (s. 28)", "Pergel ve Ölçüsüz Cetvel"),
  S("A köşesinden çıkan kenarortayı inşa edeceksin. Yayların merkezleri hangi noktalar olmalı?", ["A ve B", "B ve C", "A ve C"], 1, "A köşesinin karşısındaki kenarın uçlarını bul.", "A'nın karşısındaki kenar BC'dir; yaylar B ve C merkezli çizilir. (s. 28)", "Önce Orta Nokta"),
 ]}

D = json.load(open(f"{K}/public/mat2/ders.json", encoding="utf-8")); KB = {k["id"]: (u["ad"], k) for u in D["uniteler"] for k in u["konular"]}
for k, v in KONU.items():
    u, m = KB[k]
    for i, x in enumerate(v["kavramlar"]): x["renk"] = RENK[i]; x["svg"] = KART[x["ad"]]
    kv = [{a_: x[a_] for a_ in ("ad", "renk", "svg", "aciklama", "ek", "akilda", "soru")} for x in v["kavramlar"]]
    ad = {x["ad"] for x in kv}; assert all(q["kavram"] in ad for q in v["sorular"]) and len(v["sorular"]) == 8 and len({q["soru"] for q in v["sorular"]}) == 8, k
    assert ad == {q["kavram"] for q in v["sorular"]}, (k, ad - {q["kavram"] for q in v["sorular"]})
    d_ = {"id": k, "unite": u, "baslik": m["baslik"], "sayfalar": m["sayfalar"], "giris": v["giris"], "kavramlar": kv, "akildaKalsin": v["akildaKalsin"], "sorular": v["sorular"], "isinma": False, "eskiKonu": False}
    open(f"{K}/public/mat2/konular/{k}.json", "w", encoding="utf-8").write(json.dumps(d_, ensure_ascii=False, indent=1) + "\n")
    s = [q["dogru"] for q in [x["soru"] for x in kv] + v["sorular"] if "dogru" in q]; print(k, "kavram", len(kv), "| Test", len(v["sorular"]), "| tuş takımı", sum("cevap" in q for q in v["sorular"]), "| doğru şık yeri", [s.count(i) for i in range(3)])
for y, ks in (("izle", ["u5k1", "u5k3", "u5k4"]), ("hizli", ["u5k2"])):
    if subprocess.run([sys.executable, "-I", f"{K}/araclar/{y}/uret.py", "mat2", *ks]).returncode: sys.exit(1)
