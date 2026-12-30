# Matematik 1. Dönem 2. Yazılı (Senaryo 3) — "Hatırla ve Tekrarla" animasyonları (30 Aralık 2026, Kemal'in isteği: Ela okuma kartını
# okumadan geçiyor; son derslerdeki yöntemle sesli, animasyonlu, Pisi sahnenin içinde). Konu (kazanım) başına 2–3 kısa bölüm.
# 30 Aralık (ikinci tur, "az ama öz"): MEB örnek sorularına göre sadeleşti. Çıkan bölümler (kesince ne olur, yüzler verilirse, ayrıt 2 katı, batan taş, evren/örneklem, veri türü) git 9f516e5'te.
# Yazılı verisi (araclar/yazili/mat1_d1y2.py) kazanımda "anim": [bölüm sıraları] ile bağlar; oynatan: defter.js yzHatirla.
# Örnek sayılar bizim; yazılı bölümündeki soruların sayıları kullanılmaz (cevabı önceden göstermesin). Kurallar: kitap s. 128–185.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_birim.py")).items() if not k.startswith("__")})
SU_K, KIRMIZI, YESIL, MAVI = "#2f86c9", "#ff7b7b", "#7be0b0", "#8fc1ff"


class Sahne:
    """Bölümü kurar. Pisi her adımda anlattığı yere gider: git=(x, y) sıçrar, zip=[(x, y)…] art arda sıçrar."""
    def __init__(s, baslik, etiket, ic, bas=PB):
        s.b, s.et, s.ic, s.yer, s.yol, s.ad = baslik, etiket, ic, bas, "", []; s.bas = bas

    def de(s, soz, git=None, zip=None, **k):
        a = ad(soz, **k); P = zip or ([git] if git else [])
        if P:
            y = []
            for (x, yy) in P:
                i = f"y-p{s.yol.count('<path')}"; x0, y0 = s.yer
                s.yol += kay(i, x0, y0, x, yy, (x0 + x) / 2, max(18, min(y0, yy) - 34)); y.append(i); s.yer = (x, yy)
            a["yol"] = {"n": "pisi", "p": y}
        s.ad.append(a); return s

    def bitir(s, soru, sec, dogru, ipucu, ara=None, ozet=None, **k):
        q = {"soru": soru, "ipucu": ipucu}
        if sec: q.update(secenekler=sec, dogru=dogru)
        q.update(k)
        r = {"baslik": s.b, "sahne": svg(s.et, s.ic + s.yol + pisi(*s.bas)), "adimlar": s.ad, "ozet": ozet or [1, len(s.ad) - 2], "sor": q}
        if ara: r["ara"] = ara
        return r


def kutucuk(id_, x, y, w, h, t, renk=SARI, size=16, cls="iz-gizli", zemin="#26305a"):
    """Yazılı kutu (ortalı); t satır listesi olabilir."""
    T = [t] if isinstance(t, str) else t
    return grup(id_, f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{zemin}' stroke='{renk}' stroke-width='2'/>"
                + "".join(yazi(None, x + w / 2, y + h / 2 + size * .36 + (i - (len(T) - 1) / 2) * (size + 5), a, renk, size) for i, a in enumerate(T)), cls=cls)


# ================= A. Yüzey alanı =================
K, AX, AY = 25, 32, 226          # 5 · 4 · 2 cm
a, b, c = 5 * K, 4 * K, 2 * K
d = b / 2
yz = lambda n: {"ust": mat(a, 0, d, -d, AX, AY - c), "on": mat(a, 0, 0, -c, AX, AY), "sag": mat(d, -d, 0, -c, AX + a, AY)}[n]
k2 = 14
A1 = Sahne("Kutunun yüzey alanı", "Yüzey alanı: üç farklı yüz, toplam, iki katı",
           kutu_dolu(a, b, c, AX, AY, (YUZ[1], YUZ[0], YUZ[2])).join(["<g id='kutu'>", "</g>"])
           + olcu("o-", a, b, c, AX, AY, ("5 cm", "4 cm", ""), size=14) + yazi("o-c", AX - 5, AY - c / 2 + 5, "2", YUK, 14, "iz-gizli", "end")
           + afin("kUst", yz("ust"), mat(5 * k2, 0, 0, -4 * k2, 246, 88), YUZ[0], "iz-gizli") + afin("kOn", yz("on"), mat(5 * k2, 0, 0, -2 * k2, 246, 128), YUZ[1], "iz-gizli")
           + afin("kSag", yz("sag"), mat(4 * k2, 0, 0, -2 * k2, 246, 168), YUZ[2], "iz-gizli")
           + yazi("y-ust", 322, 66, "5 · 4 = 20", YUZ[0], 14, "iz-gizli", "start") + yazi("y-on", 322, 119, "5 · 2 = 10", YUZ[1], 14, "iz-gizli", "start") + yazi("y-sag", 322, 159, "4 · 2 = 8", YUZ[2], 14, "iz-gizli", "start")
           + yazi("y-top", 246, 200, "20 + 10 + 8 = 38", ACIK, 16, "iz-gizli", "start") + yazi("y-iki", 246, 230, "2 · 38 = 76 cm²", SARI, 18, "iz-gizli", "start")
           + kutucuk("y-kural", 40, 256, 320, 34, "3 farklı yüz · topla · 2 ile çarp", SARI, 17)
           + grup("soruOrn", kutu_dolu(110, 80, 60, 120, 200, (YUZ[1], YUZ[0], YUZ[2])), cls="iz-gizli"))
A1.de("Bu kutunun her yerini kâğıtla kaplayacağız. Bütün yüzlerin alanlarının toplamına yüzey alanı denir.", git=(110, 100), vurgu=["kutu"])
A1.de("Kutunun altı tane yüzü var. Ama yalnız üç çeşit: üst, ön ve yan.", zip=[(118, 128), (90, 200), (184, 176)], ac=["o-en", "o-boy", "o-yuk", "o-c"])
A1.de("Üst yüz: beş çarpı dört, yirmi.", ac=["kUst", "y-ust"], sinif={"kUst": "+b"}, git=(222, 60), vurgu=["y-ust"])
A1.de("Ön yüz: beş çarpı iki, on. Yan yüz: dört çarpı iki, sekiz.", ac=["kOn", "y-on", "kSag", "y-sag"], sinif={"kOn": "+b", "kSag": "+b"}, zip=[(222, 114), (222, 154)], vurgu=["y-on", "y-sag"])
A1.de("Bu alanları toplayalım: yirmi, on ve sekiz. Otuz sekiz etti.", ac=["y-top"], git=(300, 228), vurgu=["y-top"])
A1.de("Her yüzün karşısında bir eşi var. O yüzden iki ile çarp: yetmiş altı santimetrekare.", ac=["y-iki"], git=(300, 258), vurgu=["y-iki"])
A1.de("Akılda kalsın: Üç farklı yüzün alanını bul, topla, iki ile çarp.", ac=["y-kural"], git=(190, 84), vurgu=["y-kural"])
A1.de("Şimdi sıra sende. Yeni bir kutu geldi.", kapa=["kutu", "o-en", "o-boy", "o-yuk", "o-c", "kUst", "y-ust", "kOn", "kSag", "y-on", "y-sag", "y-top", "y-iki", "y-kural"], ac=["soruOrn"], git=PB)
A1 = A1.bitir("Bu kutunun üç farklı yüzünün alanları toplamı 30 cm². Yüzey alanı kaç cm²?", ["60 cm²", "30 cm²"], 0, "Her yüzün karşısında ne olduğunu söyleyen cümleyi hatırla.",
              ara={"sonra": 3, "soru": "Beş çarpı iki hangi yüzün alanı? Dokun.", "hedef": "kOn", "dokun": ["kUst", "kOn", "kSag"], "gizle": ["y-ust", "y-on", "y-sag"], "yanlis": "Beş çarpı iki, öndeki mavi yüz."})

P = 22
p_f = yuzler(2 * P, 2 * P, 5 * P, 236, 232)
A2 = Sahne("Küp ve kare prizma", "Küpün ve kare prizmanın yüzey alanı",
           grup("kup", kutu_dolu(4 * P, 4 * P, 4 * P, 30, 220, (YUZ[0],) * 3)) + yazi("o-3", 74, 239, "4 cm", ALTIN[0], 14)
           + yazi("y-kare", 96, 74, "bir kare: 4 · 4 = 16", ACIK, 14, "iz-gizli") + yazi("y-kup", 92, 264, "6 · 16 = 96 cm²", SARI, 17, "iz-gizli")
           + grup("prizma", grup("p-on", poly(p_f["on"], YUZ[1], ACIK, 2)) + grup("p-ust", poly(p_f["ust"], YUZ[0], ACIK, 2)) + grup("p-sag", poly(p_f["sag"], YUZ[1], ACIK, 2))
                  + yazi(None, 258, 250, "2 cm", YUZ[0], 13) + yazi(None, 230, 172, "5 cm", YUZ[1], 13, hiza="end"), cls="iz-gizli")
           + grup("y-iki", yazi(None, 322, 102, "2 taban:", YUZ[0], 12, hiza="start") + yazi(None, 322, 119, "2 · 4 = 8", YUZ[0], 12, hiza="start"), cls="iz-gizli")
           + grup("y-dort", yazi(None, 322, 146, "4 yan yüz:", YUZ[1], 12, hiza="start") + yazi(None, 322, 163, "4 · 10 = 40", YUZ[1], 12, hiza="start"), cls="iz-gizli")
           + yazi("y-pt", 322, 192, "48 cm²", SARI, 17, "iz-gizli", "start")
           + kutucuk("y-for", 40, 18, 320, 34, "A = 2 · (a · b + a · c + b · c)", SARI, 17)
           + grup("soruOrn", kutu_dolu(84, 84, 84, 140, 214, (YUZ[0],) * 3) + yazi(None, 182, 236, "2 cm", ALTIN[0], 15), cls="iz-gizli"))
A2.de("Bu bir küp. Altı yüzünün hepsi birbirine eş kare.", git=(94, 116), vurgu=["kup"])
A2.de("Ayrıtı dört santimetre. Bir karenin alanı: dört çarpı dört, on altı.", ac=["y-kare"], git=(76, 180), vurgu=["y-kare"])
A2.de("Altı tane kare var: altı çarpı on altı, doksan altı santimetrekare.", ac=["y-kup"], git=(184, 260), vurgu=["y-kup"])
A2.de("Bu da kare prizma. İki tabanı da kare. Yanlarında dört eş dikdörtgen var.", ac=["prizma"], zip=[(270, 92), (258, 180)], vurgu=["prizma"])
A2.de("Tabanlar sekiz, yan yüzler kırk. Toplam kırk sekiz santimetrekare.", ac=["y-iki", "y-dort", "y-pt"], git=(344, 218), vurgu=["y-pt"])
A2.de("Sınavda takılırsan boş bırakma. Önce formülü yaz, sonra sayıları yerine koy.", kapa=["y-kare"], ac=["y-for"], git=(200, 74), vurgu=["y-for"])
A2.de("Şimdi sıra sende. Bu küpün ayrıtı iki santimetre.", kapa=["kup", "o-3", "y-kup", "prizma", "y-iki", "y-dort", "y-pt", "y-for"], ac=["soruOrn"], git=PB)
A2 = A2.bitir("Ayrıtı 2 cm olan küpün yüzey alanı kaç cm²?", ["8 cm²", "24 cm²"], 1, "Önce bir karenin alanını bul. Sonra küpte kaç kare olduğunu hatırla.",
              ara={"sonra": 3, "soru": "Kare prizmanın kare olan yüzü hangisi? Dokun.", "hedef": "p-ust", "dokun": ["p-ust", "p-on", "p-sag"]})

# ================= C. Hacim =================
S, X, Y = 36, 48, 240
C1 = Sahne("Katman katman doldur", "Hacim: bir katman 8 küp, 3 katman 24 küp",
           tel("kutu", 4 * S, 2 * S, 3 * S, X, Y) + dusen("k1", 4, 2, 0, X, Y, S, ALTIN, 60) + dusen("k2", 4, 2, 1, X, Y, S, KUP, 60) + dusen("k3", 4, 2, 2, X, Y, S, ("#b9d7ff", "#7fb0f5", "#4f7fc4"), 50)
           + olcu("o-", 4 * S, 2 * S, 3 * S, X, Y, ("4 br", "2 br", "3 br"), size=14)
           + yazi("y-kat", 308, 206, "bir katman: 8 küp", SARI, 15, "iz-gizli") + yazi("y-uc", 308, 178, "3 katman", KUP[0], 15, "iz-gizli") + yazi("y-top", 308, 148, "8 · 3 = 24 küp", ACIK, 17, "iz-gizli")
           + kutucuk("y-for", 44, 20, 312, 36, "Hacim = taban alanı · yükseklik", SARI, 17)
           + yazi("y-uc3", 308, 116, "4 · 2 · 3 = 24 br³", SARI, 17, "iz-gizli")
           + grup("soruOrn", kutu_dolu(110, 80, 80, 130, 220) + yazi(None, 185, 243, "taban alanı 10 br²", EN, 14) + yazi(None, 122, 184, "4 br", YUK, 14, hiza="end"), cls="iz-gizli"))
C1.de("Kutunun içini birim küplerle dolduralım. Tabana bir katman: dört çarpı iki, sekiz küp.", ac=["k1", "y-kat"], sinif={"k1": "+b"}, git=(120, 200), vurgu=["y-kat"])
C1.de("Üstüne bir katman daha.", ac=["k2"], sinif={"k2": "+b"}, git=(120, 164))
C1.de("Bir katman daha. Üç katmanla kutu doldu.", ac=["k3", "y-uc"], sinif={"k3": "+b"}, git=(120, 98), vurgu=["y-uc"])
C1.de("Sekiz çarpı üç, yirmi dört küp. İşte hacim bu: kutuyu dolduran küplerin sayısı.", ac=["y-top"], git=(238, 118), vurgu=["y-top"])
C1.de("Her seferinde küp dizmeyiz. Taban alanını yükseklikle çarparız.", ac=["y-for", "o-en", "o-boy", "o-yuk"], git=(200, 76), vurgu=["y-for"])
C1.de("Yani üç ayrıtı çarp: dört, iki, üç. Üç ayrıt çarpıldığı için birimküp yazarız.", ac=["y-uc3"], git=(308, 82), vurgu=["y-uc3"])
C1.de("Akılda kalsın: Hacim, taban alanı çarpı yükseklik. Takılırsan önce bunu yaz.", git=(200, 76), vurgu=["y-for"])
C1.de("Şimdi sıra sende.", kapa=["kutu", "k1", "k2", "k3", "o-en", "o-boy", "o-yuk", "y-kat", "y-uc", "y-top", "y-for", "y-uc3"], ac=["soruOrn"], git=PB)
C1 = C1.bitir("Taban alanı 10 br², yüksekliği 4 br olan kutunun hacmi kaçtır?", ["14 br³", "40 br³"], 1, "Taban alanı ile yüksekliği ne yaptığımızı söyleyen cümleyi hatırla.",
              ara={"sonra": 4, "soru": "Kaç katman olduğunu hangi ayrıt söyler? Dokun.", "hedef": "o-yuk", "dokun": ["o-yuk", "o-en", "o-boy"], "gizle": ["y-uc", "y-top"]})

# ================= D. Birimler =================
hopP = lambda n: (b_ust(n)[0], b_ust(n)[1] - 17)
D1 = Sahne("Hacim basamakları", "Metreküp, desimetreküp, santimetreküp, milimetreküp basamakları",
           grup("bas", basamaklar(["m³", "dm³", "cm³", "mm³"])) + gecis("c", "· 1000", CARP, -4) + gecis("d", ": 1000", BOL, -4)
           + yazi("y-iki", 262, 44, "2 m³ = 2000 dm³", SARI, 18, "iz-gizli")
           + grup("kopru", kutu_dolu(74, 74, 74, 60, 200, ("#4f9fd8", "#8ccdf5", "#3a7fb3")) + yazi(None, 96, 168, "1 dm³", "#fff", 15) + yazi(None, 206, 170, "=", SARI, 34)
                  + f"<path d='M262 200 V122 q0 -8 8 -10 V92 h26 v20 q8 2 8 10 V200 z' fill='{SU}' stroke='{ACIK}' stroke-width='3'/>" + yazi(None, 283, 170, "1 L", "#fff", 17), cls="iz-gizli")
           + kutucuk("y-kop", 60, 26, 280, 36, "1 dm³ = 1 L,  1 cm³ = 1 mL", SARI, 16), bas=hopP(0))
D1.de("Merhaba! Ben metreküp basamağındayım. Hacimde her basamak bin demek.", vurgu=["bas"])
D1.de("Bir basamak iniyorum: küçük birime geçerken bin ile çarp.", ac=["c1"], zip=[hopP(1)], vurgu=["c1"])
D1.de("İki basamak daha. Her inişte yine bin ile çarparız.", ac=["c2", "c3"], zip=[hopP(2), hopP(3)], vurgu=["c2", "c3"])
D1.de("Yukarı çıkarken bine böleriz.", kapa=["c1", "c2", "c3"], ac=["d1", "d2", "d3"], zip=[hopP(2), hopP(1), hopP(0)], vurgu=["d1", "d2", "d3"])
D1.de("Örnek: iki metreküp, iki bin desimetreküp eder.", kapa=["d1", "d2", "d3"], ac=["y-iki", "c1"], zip=[hopP(1)], vurgu=["y-iki"])
D1.de("Şimdi köprü geliyor: bir desimetreküplük küpün suyu tam bir litredir.", kapa=["bas", "c1", "y-iki"], ac=["kopru"], git=(206, 118), vurgu=["kopru"])
D1.de("Akılda kalsın: Bir desimetreküp bir litre, bir santimetreküp bir mililitre.", ac=["y-kop"], git=(206, 84), vurgu=["y-kop"])
D1.de("Şimdi sıra sende.", kapa=["kopru", "y-kop"], ac=["bas"], git=PB)
D1 = D1.bitir("4 dm³ kaç cm³tür?", ["40 cm³", "4000 cm³"], 1, "Hacimde her basamağın kaç olduğunu söyleyen cümleyi hatırla.",
              ara={"sonra": 3, "soru": "Bin ile çarpınca hangi yöne gideriz? Dokun.", "hedef": "b3", "dokun": ["b0", "b3"], "es": {"b2": "b3"}, "gizle": ["d1", "d2", "d3"], "yanlis": "Bin ile çarpınca aşağı, küçük birime ineriz."})

# Litreye çevirme (MEB 11. soru): mL, cL, dL satırları
def satir(id_, y, sol, renk): return grup(id_, f"<rect x='150' y='{y}' width='226' height='40' rx='10' fill='#26305a' stroke='{renk}' stroke-width='2'/>" + yazi(None, 263, y + 27, sol, renk, 19), cls="iz-gizli")
surahi = (f"<path d='M40 96 V228 q0 12 12 12 H100 q12 0 12 -12 V96' fill='{SU}' fill-opacity='.55'/><path d='M36 70 V228 q0 16 16 16 H100 q16 0 16 -16 V70' fill='none' stroke='{ACIK}' stroke-width='4' stroke-linecap='round'/>"
          f"<path d='M116 108 q22 2 20 44 q-3 30 -20 32' fill='none' stroke='{ACIK}' stroke-width='6'/>" + yazi(None, 76, 176, "1 L", ACIK, 26))
D2 = Sahne("Litreye çevir", "1 litre 1000 mililitre, 100 santilitre, 10 desilitredir",
           grup("sur", surahi) + satir("r-ml", 74, "1 L = 1000 mL", SARI) + satir("r-cl", 122, "1 L = 100 cL", YESIL) + satir("r-dl", 170, "1 L = 10 dL", MAVI)
           + yazi("y-bol", 263, 58, "litreye çevirirken böl", ACIK, 16, "iz-gizli")
           + yazi("y-o1", 200, 272, "400 mL → 400 : 1000 = 0,4 L", SARI, 18, "iz-gizli") + yazi("y-o2", 200, 272, "80 cL → 80 : 100 = 0,8 L", YESIL, 18, "iz-gizli"))
D2.de("Bu sürahi tam bir litre su alıyor. Bir litre, bin mililitredir.", ac=["r-ml"], zip=[(76, 74), (250, 56)], vurgu=["r-ml"])
D2.de("Bir litre, yüz santilitre. Bir litre, on desilitre.", ac=["r-cl", "r-dl"], zip=[(180, 128), (180, 176)], vurgu=["r-cl", "r-dl"])
D2.de("Litreye çevirirken bu sayıya bölersin.", ac=["y-bol"], git=(374, 46), vurgu=["y-bol"])
D2.de("Dört yüz mililitre: dört yüzü bine böl, sıfır virgül dört litre.", ac=["y-o1"], git=(354, 256), vurgu=["r-ml", "y-o1"])
D2.de("Seksen santilitre: sekseni yüze böl, sıfır virgül sekiz litre.", kapa=["y-o1"], ac=["y-o2"], git=(60, 262), vurgu=["r-cl", "y-o2"])
D2.de("Akılda kalsın: Mililitrede bin, santilitrede yüz, desilitrede on.", kapa=["y-o2"], zip=[(180, 80), (180, 128), (180, 176)], vurgu=["r-ml", "r-cl", "r-dl"])
D2.de("Şimdi sıra sende.", kapa=["r-ml", "r-cl", "r-dl", "y-bol"], git=PB)
D2 = D2.bitir("20 cL kaç litredir?", ["0,2 L", "2 L"], 0, "Santilitreyi litreye çevirirken hangi sayıya böldüğümüzü hatırla.",
              ara={"sonra": 1, "soru": "Santilitre satırı hangisi? Dokun.", "hedef": "r-cl", "dokun": ["r-ml", "r-cl", "r-dl"], "yanlis": "Santilitre kısaca cL diye yazılır."})

# ================= E. Kapla mı, doldur mu? =================
kum = [(236, 176), (346, 176), (376, 146), (266, 146)]
E1s = Sahne("Kapla mı, doldur mu?", "Kaplama yüzey alanı, doldurma hacim ister",
            grup("kutuK", kutu_dolu(100, 70, 74, 40, 220)) + grup("kumas", kutu_dolu(100, 70, 74, 40, 220, ("#e76f9b", "#f59bbb", "#c24d79"))
                 + "".join(f"<circle cx='{x}' cy='{y}' r='4.5' fill='#fff'/>" for x, y in ((60, 200), (90, 176), (120, 202), (62, 162), (118, 160), (90, 210), (84, 132), (122, 122))), cls="iz-gizli")
            + grup("kutuD", f"<path d='M236 220 H346 L376 190 V116 M346 220 V146 M236 220 V146 M236 146 H346 L376 116 H266 Z' fill='none' stroke='{ACIK}' stroke-width='3' stroke-linejoin='round'/>")
            + grup("kum", poly([(236, 220), (346, 220), (346, 160), (236, 160)], "#e0b66a", ACIK, 2) + poly([(346, 220), (376, 190), (376, 130), (346, 160)], "#b98d45", ACIK, 2) + poly([(236, 160), (346, 160), (376, 130), (266, 130)], "#f3d28f", ACIK, 2), cls="iz-gizli")
            + yazi("y-kap", 108, 250, "kapla: yüzey alanı", "#f59bbb", 16, "iz-gizli") + yazi("y-dol", 306, 250, "doldur: hacim", "#f3d28f", 16, "iz-gizli")
            + grup("y-ko", yazi(None, 108, 68, "kumaş · boya · kâğıt", ACIK, 14), cls="iz-gizli") + grup("y-do", yazi(None, 306, 68, "su · kum · küçük kutu", ACIK, 14), cls="iz-gizli")
            + grup("y-fiyat", yazi(None, 108, 92, "ücret = alan · 1 dm² fiyatı", ACIK, 13), cls="iz-gizli") + grup("y-kac", yazi(None, 306, 92, "kaç torba = büyük : küçük", ACIK, 13), cls="iz-gizli")
            + kutucuk("y-sor", 66, 14, 268, 34, "Kaplıyor mu, dolduruyor mu?", SARI, 17))
E1s.de("Problemi okuyunca önce kendine sor: Kaplıyor mu, dolduruyor mu?", ac=["y-sor"], git=(200, 72), vurgu=["y-sor"])
E1s.de("Kumaş, boya, kâğıt kutunun dışını kaplar. O zaman yüzey alanını bul.", ac=["kumas", "y-kap", "y-ko"], git=(106, 112), vurgu=["y-kap"])
E1s.de("Su, kum, küçük kutular içini doldurur. O zaman hacmi bul.", ac=["kum", "y-dol", "y-do"], git=(306, 142), vurgu=["y-dol"])
E1s.de("Kumaşın ücreti sorulursa: yüzey alanını, bir birim karenin fiyatıyla çarp.", ac=["y-fiyat"], git=(200, 116), vurgu=["y-fiyat"])
E1s.de("Kaç torba toprak gerekir diye sorarsa: büyük hacmi küçük hacme böl.", ac=["y-kac"], git=(210, 170), vurgu=["y-kac"])
E1s.de("Takılırsan önce şunu yaz: Kaplama, yüzey alanı. Doldurma, hacim.", zip=[(20, 246), (222, 246)], vurgu=["y-kap", "y-dol"])
E1s.de("Şimdi sıra sende.", kapa=["y-kap", "y-dol", "y-ko", "y-do", "y-fiyat", "y-kac", "kumas", "kum"], git=PB)
E1s = E1s.bitir("Bir havuzun içi suyla doldurulacak. Kaç litre su gerektiğini bulmak için neyi hesaplarız?", ["Yüzey alanını", "Hacmini"], 1, "Suyun kaplama mı, doldurma mı işi olduğunu düşün.",
                ara={"sonra": 3, "soru": "Boya için hangi kutudaki gibi hesap yaparız? Dokun.", "hedef": "kumas", "dokun": ["kumas", "kum"], "es": {"kutuK": "kumas", "kutuD": "kum"}, "gizle": ["y-ko", "y-do", "y-fiyat"]})

U, UX, UY = 5, 40, 238     # akvaryum: 25 cm en, 20 cm boy; 1 cm = 5 px
ua, ub = 125, 80
def su_g(id_, h0, h1):
    """Suyun üç yüzü: ön yüz uzar, üst yüz kayar (iz-afin)."""
    M = lambda h: (mat(ua, 0, 0, -h, UX, UY), mat(ub / 2, -ub / 2, 0, -h, UX + ua, UY), mat(ua, 0, ub / 2, -ub / 2, UX, UY - h))
    p0, p1 = M(h0), M(h1)
    return "".join(f"<rect class='iz-afin' style='--a:{x};--b:{y}' width='1' height='1' fill='{r}' fill-opacity='0.9'/>" for x, y, r in zip(p0, p1, (SU, SU_K, "#a9dcfb")))
E2s = Sahne("Suyun yüksekliği", "Su hacmi bölü taban alanı, suyun yüksekliğini verir",
            grup("su1", su_g("s", 1, 50), cls="")
            + tel("kap", ua, ub, 130, UX, UY)
            + yazi("o-a", UX + ua / 2, 258, "25 cm", EN, 14) + yazi("o-b", UX + ua + 34, 226, "20 cm", BOY, 14, hiza="start")
            + yazi("y-bir", 312, 62, "5 L = 5000 cm³", MAVI, 16, "iz-gizli") + yazi("y-tab", 312, 90, "25 · 20 = 500 cm²", EN, 15, "iz-gizli") + yazi("y-yuk", 312, 120, "5000 : 500 = 10 cm", SARI, 16, "iz-gizli"))
E2s.de("Boş akvaryuma beş litre su döküyorum. Su ne kadar yükselecek?", sinif={}, git=(120, 60), vurgu=["kap"])
E2s.de("Önce birimi değiştir: beş litre, beş bin santimetreküp.", ac=["y-bir"], git=(230, 44), vurgu=["y-bir"])
E2s.de("Taban alanı: yirmi beş çarpı yirmi, beş yüz santimetrekare.", ac=["y-tab"], git=(312, 118), vurgu=["y-tab"])
E2s.de("Su hacmini taban alanına böl: su on santimetre yükselir.", ac=["y-yuk"], git=(312, 146), vurgu=["y-yuk"])
E2s.de("Akılda kalsın: Önce birimleri eşitle, sonra taban alanını bul.", git=(312, 34), vurgu=["y-bir", "y-tab"])
E2s.de("Şimdi sıra sende.", kapa=["y-bir", "y-tab", "y-yuk", "o-a", "o-b"], git=PB)
E2s.ad[0]["sinif"] = {"su1": "+b"}
E2s = E2s.bitir("Taban alanı 100 cm² olan bir kaba 500 cm³ su konuldu. Suyun yüksekliği kaç cm olur?", ["5 cm", "50 cm"], 0, "Su hacmini neye böldüğümüzü hatırla.")

# ================= F. Ortanca, tepe değer, açıklık, uç değer (MEB 16 ve 17. sorular) =================
HX = lambda i: 62 + i * 58
def kart_s(id_, v, i0, i1, renk=MAVI):
    return grup(id_, f"<rect x='-23' y='-26' width='46' height='52' rx='9' fill='#26305a' stroke='{renk}' stroke-width='3'/>" + yazi(None, 0, 9, str(v), renk, 25), kayma(HX(i0), 76), kayma(HX(i1), 150))
SIRASIZ, SIRALI = [7, 3, 9, 3, 5], [3, 3, 5, 7, 9]
F1 = Sahne("Ortanca, tepe değer, açıklık", "Sırala: 3, 3, 5, 7, 9. Ortanca 5, tepe değer 3, açıklık 6",
           kart_s("k7", 7, 0, 3) + kart_s("k3a", 3, 1, 0) + kart_s("k9", 9, 2, 4) + kart_s("k3b", 3, 3, 1) + kart_s("k5", 5, 4, 2)
           + yazi("y-sira", 178, 66, "küçükten büyüğe", ACIK, 16, "iz-gizli")
           + f"<rect id='h-orta' class='iz-gizli' x='{HX(2) - 29}' y='118' width='58' height='64' rx='12' fill='none' stroke='{YESIL}' stroke-width='5'/>" + yazi("y-ort", HX(2), 204, "ortanca 5", YESIL, 17, "iz-gizli")
           + f"<path id='h-tepe' class='iz-gizli' d='M{HX(0) - 22} 186 H{HX(1) + 22}' stroke='{SARI}' stroke-width='5' stroke-linecap='round'/>" + yazi("y-tepe", HX(0) + 29, 226, "tepe değer 3", SARI, 17, "iz-gizli")
           + yazi("y-ac", HX(3) + 34, 226, "açıklık 9 − 3 = 6", KIRMIZI, 17, "iz-gizli")
           + grup("cift", "".join(f"<rect x='{70 + i * 58}' y='70' width='46' height='52' rx='9' fill='#26305a' stroke='{YESIL if i in (1, 2) else MAVI}' stroke-width='{5 if i in (1, 2) else 3}'/>" + yazi(None, 93 + i * 58, 105, str(v), YESIL if i in (1, 2) else MAVI, 25) for i, v in enumerate((2, 5, 7, 8))) + yazi(None, 180, 156, "ortada iki sayı: 5 ve 7", ACIK, 16) + yazi(None, 180, 190, "5 + 7 = 12,  12 : 2 = 6", YESIL, 20) + yazi(None, 180, 218, "ortanca 6", YESIL, 17), cls="iz-gizli"))
F1.de("Beş çocuğun okuduğu kitap sayıları burada. Ama sayılar karışık duruyor.", zip=[(HX(0), 34), (HX(2), 34), (HX(4), 34)], vurgu=["k7", "k3a", "k9", "k3b", "k5"])
F1.de("Önce küçükten büyüğe sırala: üç, üç, beş, yedi, dokuz.", ac=["y-sira"], sinif={k: "+b" for k in ("k7", "k3a", "k9", "k3b", "k5")}, git=(330, 96), vurgu=["y-sira"])
F1.de("Tam ortadaki sayı ortancadır: beş.", ac=["h-orta", "y-ort"], git=(HX(2) + 6, 108), vurgu=["y-ort"])
F1.de("En çok tekrar eden sayı tepe değerdir. Üç sayısı iki kez geçiyor: tepe değer üç.", ac=["h-tepe", "y-tepe"], git=(36, 108), vurgu=["y-tepe"])
F1.de("Açıklık, en büyük eksi en küçük: dokuz eksi üç, altı.", ac=["y-ac"], git=(HX(4) + 6, 108), vurgu=["y-ac"])
F1.de("Ortada iki sayı kalırsa onları topla, ikiye böl. Beş ve yedi: ortanca altı.", kapa=["k7", "k3a", "k9", "k3b", "k5", "y-sira", "h-orta", "y-ort", "h-tepe", "y-tepe", "y-ac"], ac=["cift"], git=(180, 56), vurgu=["cift"])
F1.de("Akılda kalsın: Önce hep sırala. Takılırsan sıraladığını yazman bile bir adımdır.", git=(330, 150), vurgu=["cift"])
F1.de("Şimdi sıra sende. Sayılar yine karışık.", kapa=["cift"], git=PB)
F1 = F1.bitir("Sayılar: 8, 2, 4. Ortanca kaçtır?", ["2", "4"], 1, "Ortaya bakmadan önce sayılara ne yaptığımızı hatırla.",
              ara={"sonra": 1, "soru": "Sıranın tam ortasındaki karta dokun.", "hedef": "k5", "dokun": ["k3b", "k5", "k7", "k9"], "yanlis": "Solunda ve sağında ikişer kart olan, ortadakidir."})

BIL = [("4", 4), ("5", 5), ("6", 6), ("7", 7), ("48", 48)]
UY_ = lambda v: 240 - v * 3.6
bilye = "".join(grup(f"b{i}", f"<rect x='{44 + i * 50}' y='{UY_(v)}' width='36' height='{v * 3.6:.1f}' rx='4' fill='{'#ffb3c7' if v > 40 else MAVI}' stroke='#1b2340' stroke-width='2'/>" + yazi(None, 62 + i * 50, UY_(v) - 7, t, ACIK, 16)) for i, (t, v) in enumerate(BIL))
F2 = Sahne("Uç değer varsa", "Bilye sayıları 4, 5, 6, 7, 48: ortalama 14, ortanca 6",
           f"<path d='M34 240 H296' stroke='{ACIK}' stroke-width='3' stroke-linecap='round'/>" + bilye
           + yazi("y-uc", 182, 80, "uç değer →", "#ffb3c7", 17, "iz-gizli")
           + f"<path id='c-ort' class='iz-gizli' d='M34 {UY_(14)} H296' stroke='{KIRMIZI}' stroke-width='3' stroke-dasharray='8 6'/>" + yazi("y-ort", 346, 170, "ortalama", KIRMIZI, 15, "iz-gizli") + yazi("y-ort2", 346, 192, "70 : 5 = 14", KIRMIZI, 16, "iz-gizli")
           + f"<rect id='c-med' class='iz-gizli' x='139' y='{UY_(6) - 26}' width='46' height='54' rx='9' fill='none' stroke='{YESIL}' stroke-width='4.5'/>" + yazi("y-med", 162, 262, "ortanca 6", YESIL, 17, "iz-gizli")
           + kutucuk("y-cevap", 14, 8, 372, 34, "Ortanca, çünkü uç değer ortalamayı bozar.", SARI, 16))
F2.de("Dört arkadaşın bilyelerini sayıyorum: dört, beş, altı, yedi.", zip=[(62, 186), (112, 182), (162, 178), (212, 174)], vurgu=["b0", "b1", "b2", "b3"])
F2.de("Beşinci arkadaşın tam kırk sekiz bilyesi var!", git=(300, 52))
F2.de("Kırk sekiz, öbürlerinden çok uzakta. Böyle sayıya uç değer denir.", ac=["y-uc"], git=(110, 66), vurgu=["b4", "y-uc"])
F2.de("Ortalama on dört çıkıyor. Ama kimsede on dört civarı bilye yok. Uç değer ortalamayı büyüttü.", ac=["c-ort", "y-ort", "y-ort2"], git=(346, 134), vurgu=["y-ort", "y-ort2"])
F2.de("Ortanca ise altı: çocukların çoğuna yakın. Uç değer onu etkilemedi.", ac=["c-med", "y-med"], git=(162, 180), vurgu=["y-med"])
F2.de("Gerekçeni böyle yaz: Ortanca, çünkü uç değer ortalamayı bozar.", kapa=["y-uc"], ac=["y-cevap"], git=(356, 70), vurgu=["y-cevap"])
F2.de("Akılda kalsın: Çok uzak bir sayı görürsen ortancayı seç.", git=(346, 230), vurgu=["c-med", "b4"])
F2.de("Şimdi sıra sende.", kapa=["y-cevap", "c-ort", "y-ort", "y-ort2", "c-med", "y-med"], git=PB)
F2 = F2.bitir("Bir listede öbürlerinden çok büyük bir sayı var. Listeyi anlatmak için hangisini seçmelisin?", ["Ortalamayı", "Ortancayı"], 1, "Hangisinin çocukların çoğuna yakın çıktığını hatırla.",
              ara={"sonra": 1, "soru": "Öbürlerinden çok uzak olan sütun hangisi? Dokun.", "hedef": "b4", "dokun": ["b0", "b2", "b3", "b4"], "yanlis": "Boyu öbürlerine hiç benzemeyen sütunu bul."})

# ================= G. Ortalama, açıklık, sapma =================
Q, QX, QY = 22, (70, 140, 210), 244
def sut(i, n, r, k0=0): return "".join(f"<rect x='{QX[i]}' y='{QY - (k + 1) * Q}' width='44' height='{Q}' rx='4' fill='{r}' stroke='#1b2340' stroke-width='2'/>" for k in range(k0, k0 + n))
G1 = Sahne("Ortalama ve açıklık", "Üç maçta atılan sayılar 2, 5, 8: ortalama 5, açıklık 6",
           grup("s1", sut(0, 2, MAVI)) + grup("s2", sut(1, 5, YESIL)) + grup("s3", sut(2, 5, "#ffb3c7"))
           + grup("uc", sut(2, 3, SARI, 5), kayma(0, 0), kayma(QX[0] - QX[2], 3 * Q))
           + "".join(yazi(f"o-{i}", QX[i] + 22, QY + 19, t, ACIK, 14) for i, t in enumerate(("1. maç", "2. maç", "3. maç")))
           + grup("sayilar", yazi(None, QX[0] + 22, QY - 2 * Q - 7, "2", ACIK, 17) + yazi(None, QX[1] + 22, QY - 5 * Q - 7, "5", ACIK, 17) + yazi(None, QX[2] + 22, QY - 8 * Q - 7, "8", ACIK, 17))
           + yazi("y-top", 326, 102, "2 + 5 + 8 = 15", ACIK, 15, "iz-gizli") + yazi("y-ort", 326, 130, "15 : 3 = 5", SARI, 19, "iz-gizli") + yazi("y-ortad", 326, 150, "ortalama", SARI, 13, "iz-gizli")
           + f"<line id='y-cizgi' class='iz-gizli' x1='56' y1='{QY - 5 * Q}' x2='268' y2='{QY - 5 * Q}' stroke='{SARI}' stroke-width='3.5' stroke-dasharray='8 6'/>"
           + yazi("y-ac", 326, 196, "8 − 2 = 6", KIRMIZI, 19, "iz-gizli") + yazi("y-acad", 326, 216, "açıklık", KIRMIZI, 13, "iz-gizli")
           + yazi("y-akil", 190, 34, "ortalama: topla, böl · açıklık: büyük − küçük", SARI, 15, "iz-gizli"))
G1.de("Üç maçta atılan sayılar: iki, beş ve sekiz.", zip=[(QX[0] + 22, 160), (QX[1] + 22, 94), (QX[2] + 22, 28)], vurgu=["sayilar"])
G1.de("Aritmetik ortalama için hepsini topla: on beş. Maç sayısına böl: on beş bölü üç, beş.", ac=["y-top", "y-ort", "y-ortad"], git=(326, 70), vurgu=["y-ort"])
G1.de("Bak, uzun sütundan üç küp alıp kısa sütuna veriyorum. Hepsi beş oldu. Ortalama budur.", kapa=["sayilar"], ac=["y-cizgi"], sinif={"uc": "+b"}, git=(QX[0] + 22, 112), vurgu=["y-cizgi"])
G1.de("Şimdi geri koyalım. Açıklık, en büyük sayı eksi en küçük sayı: sekiz eksi iki, altı.", kapa=["y-cizgi"], ac=["y-ac", "y-acad", "sayilar"], sinif={"uc": "-b"}, git=(326, 240), vurgu=["y-ac"])
G1.de("Akılda kalsın: Ortalamada topla ve böl, açıklıkta büyükten küçüğü çıkar.", ac=["y-akil"], git=(290, 60), vurgu=["y-akil"])
G1.de("Şimdi sıra sende.", kapa=["y-top", "y-ort", "y-ortad", "y-ac", "y-acad", "y-akil"], git=PB)
G1 = G1.bitir("Üç günde okunan sayfalar: 3, 6 ve 12. Açıklık kaçtır?", ["9", "15"], 0, "Açıklıkta en büyük ve en küçük sayıyla ne yaptığımızı hatırla.",
              ara={"sonra": 2, "soru": "Uzun sütundan alıp kısaya verdiğim küpler hangileri? Dokun.", "hedef": "uc", "dokun": ["uc", "s1", "s2", "s3"]})

NX = lambda v: 46 + v * 17
def cizgi_n(id_, y, ad_, L, renk):
    s = f"<line x1='{NX(0)}' y1='{y}' x2='{NX(20)}' y2='{y}' stroke='{ACIK}' stroke-width='2.5' stroke-linecap='round'/>" + yazi(None, NX(0) - 10, y - 32, ad_, renk, 16, hiza="start")
    s += "".join(f"<circle cx='{NX(v):.0f}' cy='{y}' r='8' fill='{renk}' stroke='#1b2340' stroke-width='2'/>" + yazi(None, NX(v), y + 24, str(v), ACIK, 13) for v in L)
    return grup(id_, s)
def uzak(id_, y, L, renk): return grup(id_, "".join(f"<path d='M{NX(v):.0f} {y - 11 - 9 * j} H{NX(10):.0f}' stroke='{renk}' stroke-width='4' stroke-linecap='round'/>" for v, j in L), cls="iz-gizli")
G2 = Sahne("Hangisi istikrarlı?", "Ortalamaları aynı iki oyuncu: sapması küçük olan daha istikrarlı",
           cizgi_n("mert", 100, "Mert", [8, 9, 11, 12], YESIL) + cizgi_n("naz", 200, "Naz", [3, 5, 15, 17], "#ffb3c7")
           + f"<line id='y-orta' class='iz-gizli' x1='{NX(10):.0f}' y1='66' x2='{NX(10):.0f}' y2='216' stroke='{SARI}' stroke-width='3' stroke-dasharray='7 5'/>" + yazi("y-on", NX(10), 56, "ortalama 10", SARI, 14, "iz-gizli")
           + uzak("u-mert", 100, [(8, 1), (9, 0), (11, 0), (12, 1)], YESIL) + uzak("u-naz", 200, [(3, 1), (5, 0), (15, 0), (17, 1)], "#ffb3c7")
           + yazi("y-mu", 330, 72, "2, 1, 1, 2", YESIL, 14, "iz-gizli") + yazi("y-nu", 338, 168, "7, 5, 5, 7", "#ffb3c7", 14, "iz-gizli")
           + yazi("y-ms", 110, 254, "6 : 4 = 1,5", YESIL, 17, "iz-gizli") + yazi("y-ns", 270, 254, "24 : 4 = 6", "#ffb3c7", 17, "iz-gizli") + yazi("y-sap", 190, 276, "ortalama mutlak sapma", ACIK, 13, "iz-gizli")
           + kutucuk("y-cevap", 34, 4, 332, 32, "Mert, çünkü sapması daha küçük.", SARI, 16))
G2.de("İki oyuncunun da ortalaması on. Ama noktaları hiç benzemiyor.", ac=["y-orta", "y-on"], git=(290, 40), vurgu=["y-on"])
G2.de("Mert'in sayıları ortalamaya yakın. Uzaklıkları: iki, bir, bir, iki.", ac=["u-mert", "y-mu"], git=(380, 66), vurgu=["mert"])
G2.de("Naz'ın sayıları dağınık. Uzaklıkları: yedi, beş, beş, yedi. Uzaklık eksi olmaz.", ac=["u-naz", "y-nu"], git=(376, 220), vurgu=["naz"])
G2.de("Uzaklıkları topla, veri sayısına böl. Mert bir buçuk, Naz altı. Buna ortalama mutlak sapma denir.", ac=["y-ms", "y-ns", "y-sap"], git=(190, 240), vurgu=["y-ms", "y-ns"])
G2.de("Açıklığı ya da sapması küçük olan daha istikrarlıdır. Gerekçeni yaz: Mert, çünkü sapması daha küçük.", ac=["y-cevap"], git=(382, 54), vurgu=["y-cevap"])
G2.de("Akılda kalsın: Ortalama tek başına yetmez. Sapması küçük olan istikrarlı.", git=(24, 100), vurgu=["mert"])
G2.de("Şimdi sıra sende.", kapa=["y-cevap", "y-ms", "y-ns", "y-sap", "y-mu", "y-nu", "u-mert", "u-naz", "y-orta", "y-on"], git=PB)
G2 = G2.bitir("İki koşucunun ortalama süreleri aynı. Birincinin açıklığı 12, ikincinin açıklığı 3. Hangisi daha istikrarlı?", ["Birinci koşucu", "İkinci koşucu"], 1, "Az dağılan mı, çok dağılan mı istikrarlıydı? O cümleyi hatırla.",
              ara={"sonra": 2, "soru": "Sayıları daha dağınık olan kim? Dokun.", "hedef": "naz", "dokun": ["naz", "mert"], "gizle": ["y-mu", "y-nu"]})

# ================= H. Evren ve örneklem (küçük ek kart) =================
def kisi(x, y, renk, k=1.0):
    return f"<g transform='translate({x:.0f} {y:.0f}) scale({k})'><circle cx='0' cy='-13' r='6.5' fill='#ffd7b0'/><path d='M-9 9 q0 -14 9 -14 q9 0 9 14 z' fill='{renk}'/></g>"
SINIF = [("5", "#8fc1ff"), ("6", "#7be0b0"), ("7", "#ffb3c7"), ("8", "#d6b6ff")]
SEC = {0: (1, 5), 1: (3, 6), 2: (0, 4), 3: (2, 7)}
okul = "".join(yazi(None, 40, 118 + r * 44, f"{n}. sınıf", c, 13) + "".join(kisi(86 + i * 34, 118 + r * 44, c) for i in range(8)) for r, (n, c) in enumerate(SINIF))
halka = "".join(f"<circle cx='{86 + i * 34}' cy='{112 + r * 44}' r='19' fill='none' stroke='{SARI}' stroke-width='3.5'/>" for r in SEC for i in SEC[r])
H1 = Sahne("Hepsi mi, seçilenler mi?", "Evren bütün grup, örneklem seçilen küçük grup",
           grup("okul", okul, cls="")
           + f"<rect id='evren' class='iz-gizli' x='10' y='84' width='332' height='190' rx='16' fill='#ffffff' fill-opacity='0' stroke='{YESIL}' stroke-width='4'/>"
           + grup("ornek", halka, cls="iz-gizli")
           + kutucuk("y-ev", 30, 22, 292, 40, "Evren: hepsi", YESIL, 19) + kutucuk("y-or", 30, 22, 292, 40, "Örneklem: seçilenler", SARI, 19))
H1.de("Okuldaki öğrencilerin en sevdiği oyunu merak ediyorum.", git=(366, 60), vurgu=["okul"])
H1.de("Merak ettiğim grubun hepsine evren denir.", ac=["evren", "y-ev"], git=(366, 150), vurgu=["y-ev"])
H1.de("Herkese sormak zor. Her sınıftan birkaç kişi seçiyorum. Seçtiklerime örneklem denir.", kapa=["y-ev"], ac=["ornek", "y-or"], zip=[(366, 118), (366, 162), (366, 206), (366, 250)], vurgu=["ornek", "y-or"])
H1.de("Akılda kalsın: Evren hepsi, örneklem seçilenler.", git=(366, 90), vurgu=["evren", "ornek"])
H1.de("Şimdi sıra sende.", kapa=["evren", "ornek", "y-or"], git=PB)
H1 = H1.bitir("Bir sitede 90 aile var. 12 aile seçip onlara sorduk. Seçtiğimiz 12 aileye ne denir?", ["Evren", "Örneklem"], 1, "Herkese sormak zor olduğunda ne yaptığımı söyleyen cümleyi hatırla.",
              ara={"sonra": 2, "soru": "Evreni gösteren çizgi hangisi? Dokun.", "hedef": "evren", "dokun": ["evren", "ornek"], "gizle": ["y-or"], "yanlis": "Evren grubun hepsidir: yeşil çerçevenin içi."})

IZLE = {"baslik": "Pisi ile yazılıya hatırla", "yazili": True,
        "bolumler": [A1, A2, C1, E1s, D1, D2, E2s, F1, F2, G1, G2, H1]}
