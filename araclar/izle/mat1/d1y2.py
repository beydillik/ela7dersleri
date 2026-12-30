# Matematik 1. Dönem 2. Yazılı (Senaryo 3) — "Hatırla ve Tekrarla" animasyonları (30 Aralık 2026, Kemal'in isteği: Ela okuma kartını
# okumadan geçiyor; son derslerdeki yöntemle sesli, animasyonlu, Pisi sahnenin içinde). Konu (kazanım) başına 2 kısa bölüm.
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

# ================= B. Yüzey alanını yorumlama =================
S, BX1, BY1 = 78, 112, 214
f1, f2 = yuzler(S, S, S, BX1, BY1), yuzler(S, S, S, BX1 + S, BY1)
tahta = ("#d9a066", "#eec08c", "#b97f48")
sol_yuz2 = [(BX1 + S, BY1), (BX1 + S + S / 2, BY1 - S / 2), (BX1 + S + S / 2, BY1 - S - S / 2), (BX1 + S, BY1 - S)]
B1 = Sahne("Kesince ne olur?", "Bir blok kesilince iki yeni yüz açılır",
           grup("sol", grup("solOn", poly(f1["on"], tahta[0], ACIK, 2)) + poly(f1["ust"], tahta[1], ACIK, 2) + poly(f1["sag"], tahta[2], ACIK, 2)
                + grup("yeni1", poly(f1["sag"], KIRMIZI, ACIK, 2), cls="iz-gizli"), kayma(0, 0), kayma(-52, 0))
           + grup("sag", poly(f2["on"], tahta[0], ACIK, 2) + grup("sagUst", poly(f2["ust"], tahta[1], ACIK, 2)) + poly(f2["sag"], tahta[2], ACIK, 2)
                  + grup("yeni2", poly(sol_yuz2, KIRMIZI, KIRMIZI, 2.5, " fill-opacity='0.35' stroke-dasharray='6 4'"), cls="iz-gizli"), kayma(0, 0), kayma(52, 0))
           + grup("tam", (lambda f: poly(f["on"], tahta[0], ACIK, 2) + poly(f["ust"], tahta[1], ACIK, 2) + poly(f["sag"], tahta[2], ACIK, 2))(yuzler(2 * S, S, S, BX1, BY1)))
           + f"<path id='kes' class='iz-gizli' d='M{BX1 + S} {BY1 + 12} V{BY1 - S} L{BX1 + S + S / 2 + 8} {BY1 - S - S / 2 - 8}' stroke='{KIRMIZI}' stroke-width='5' stroke-dasharray='9 6' fill='none' stroke-linecap='round'/>"
           + yazi("y-iki", 200, 40, "2 yeni yüz", KIRMIZI, 19, "iz-gizli") + yazi("y-art", 200, 66, "4 + 4 = 8 cm² arttı", SARI, 17, "iz-gizli")
           + yazi("y-az", 200, 48, "2 yüz içeride kaldı: azaldı", YESIL, 17, "iz-gizli")
           + kutucuk("y-cevap", 34, 240, 300, 46, ["Eşit değil, çünkü kesilen", "yerde 2 yeni yüz oluştu."], SARI, 15))
B1.de("Bu tahta bloğun dışını boyadık. Boyanan yer onun yüzey alanı.", git=(200, 80), vurgu=["tam"])
B1.de("Şimdi bloğu tam ortasından kesiyorum.", ac=["kes"], git=(176, 256), vurgu=["kes"])
B1.de("Parçalar ayrıldı. Bak, içeriden boyasız iki yeni yüz çıktı.", kapa=["kes", "tam"], ac=["yeni1", "yeni2", "y-iki"], sinif={"sol": "+b", "sag": "+b"}, git=(206, 112), vurgu=["yeni1", "yeni2"])
B1.de("Yeni yüzlerin her biri dört santimetrekare olsun. Toplam yüzey alanı sekiz arttı.", ac=["y-art"], git=(320, 60), vurgu=["y-art"])
B1.de("Tersini yapalım. Parçaları yapıştırınca iki yüz içeride kalır, yüzey alanı azalır.", kapa=["yeni1", "yeni2", "y-iki", "y-art"], ac=["y-az"], sinif={"sol": "-b", "sag": "-b"}, git=(210, 82), vurgu=["y-az"])
B1.de("Alanlar eşit mi diye sorulursa sebebini de yaz: Eşit değil, çünkü kesilen yerde iki yeni yüz oluştu.", kapa=["y-az"], ac=["y-cevap", "yeni1", "yeni2"], sinif={"sol": "+b", "sag": "+b"}, git=(360, 262), vurgu=["y-cevap"])
B1.de("Şimdi sıra sende.", kapa=["y-cevap", "yeni1", "yeni2"], ac=["tam"], sinif={"sol": "-b", "sag": "-b"}, git=PB)
B1 = B1.bitir("Bir peynir kalıbı ortadan ikiye kesildi. İki parçanın toplam yüzey alanı ne olur?", ["Kesilmeden öncekinden büyük olur.", "Kesilmeden öncekiyle aynı kalır."], 0, "Kesilen yerde ne olduğunu gösteren anı hatırla.",
              ara={"sonra": 2, "soru": "Kesince açılan yeni yüz hangisi? Dokun.", "hedef": "yeni1", "dokun": ["yeni1", "solOn", "sagUst"], "es": {"yeni2": "yeni1"}, "gizle": ["y-iki"]})

E1, EKX, EKY = 88, 60, 224
ek = yuzler(120, 90, 76, 40, 214)
B2 = Sahne("Yüzler ya da ayrıtlar verilirse", "Yüz alanları verilen kutu ve ayrıtlarının toplamı verilen küp",
           grup("kutu", poly(ek["on"], YUZ[1], ACIK, 2) + poly(ek["ust"], YUZ[0], ACIK, 2) + poly(ek["sag"], YUZ[2], ACIK, 2)
                + yazi(None, 100, 182, "15 cm²", "#1b2340", 17) + yazi(None, 122, 121, "20 cm²", "#1b2340", 16) + yazi(None, 182, 158, "10", "#1b2340", 15))
           + yazi("y-top", 306, 120, "20 + 15 + 10 = 45", ACIK, 15, "iz-gizli") + yazi("y-iki", 306, 152, "2 · 45 = 90 cm²", SARI, 17, "iz-gizli")
           + grup("kup", tel("t1", E1, E1, E1, EKX, EKY, sw=5), cls="iz-gizli")
           + yazi("y-on2", 290, 96, "12 eşit ayrıt", ACIK, 17, "iz-gizli") + yazi("y-verilen", 116, 262, "toplam 72 cm", MAVI, 15, "iz-gizli")
           + yazi("y-bol", 290, 130, "72 : 12 = 6 cm", MAVI, 17, "iz-gizli") + yazi("y-alan", 290, 164, "6 · 36 = 216 cm²", SARI, 18, "iz-gizli")
           + kutucuk("y-akil", 60, 24, 280, 34, "önce 1 ayrıt, sonra alan", SARI, 17))
B2.de("Bu kutunun ayrıt uzunlukları verilmemiş. Yüzlerinin alanları verilmiş.", git=(112, 74), vurgu=["kutu"])
B2.de("Kolay. Alanları topla: kırk beş. İki ile çarp: doksan santimetrekare.", ac=["y-top", "y-iki"], git=(306, 88), vurgu=["y-iki"])
B2.de("İkinci soru: Bir küpün bütün ayrıtlarının toplamı yetmiş iki santimetre.", kapa=["kutu", "y-top", "y-iki"], ac=["kup", "y-verilen"], git=(200, 252), vurgu=["y-verilen"])
B2.de("Küpün ayrıtlarını sayıyorum: altta dört, üstte dört, yanlarda dört. On iki eşit ayrıt.", ac=["y-on2"], zip=[(104, 216), (126, 112), (172, 178)], vurgu=["y-on2"])
B2.de("Yetmiş iki bölü on iki, altı. Bir ayrıt altı santimetre.", ac=["y-bol"], git=(196, 126), vurgu=["y-bol"])
B2.de("Bir karenin alanı otuz altı. Altı tane kare var: yüzey alanı iki yüz on altı santimetrekare.", ac=["y-alan"], git=(196, 160), vurgu=["y-alan"])
B2.de("Akılda kalsın: Önce bir ayrıtı bul, sonra alanı hesapla.", ac=["y-akil"], git=(360, 80), vurgu=["y-akil"])
B2.de("Şimdi sıra sende. Küpe dikkatle bak.", kapa=["y-on2", "y-verilen", "y-bol", "y-alan", "y-akil"], git=PB)
B2 = B2.bitir("Bir küpün bütün ayrıtlarının toplamı 24 cm. Bir ayrıtı kaç cm?", ["4 cm", "2 cm"], 1, "Küpün kaç eşit ayrıtı olduğunu hatırla; resimden sayabilirsin.")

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

F, FX, FY = 38, 40, 236
C2 = Sahne("Ayrıt 2 katına çıkınca", "Bir ayrıt iki katı: hacim iki katı. Üç ayrıt iki katı: hacim sekiz katı",
           grup("arka", "".join(kupler(4, 1, FX, FY, F, k, KUP, j0=1) for k in (0, 1)), kayma(40, -40), kayma(0, 0), "iz-gizli")
           + grup("ilk", kupler(2, 1, FX, FY, F, 0, ALTIN)) + grup("ust", kupler(2, 1, FX, FY, F, 1), kayma(0, -50), kayma(0, 0), "iz-gizli")
           + grup("yan", "".join(kupler(2, 1, FX, FY, F, k, KUP, i0=2) for k in (0, 1)), kayma(50, 0), kayma(0, 0), "iz-gizli")
           + yazi("y-0", 314, 222, "2 küp", ALTIN[0], 17) + yazi("y-1", 314, 192, "yükseklik 2 katı: 4 küp", YUK, 13, "iz-gizli") + yazi("y-2", 314, 162, "üç ayrıt 2 katı: 16 küp", BOY, 13, "iz-gizli")
           + yazi("y-sekiz", 200, 44, "2 · 2 · 2 = 8 katı", SARI, 21, "iz-gizli")
           + kutucuk("y-cevap", 30, 62, 330, 46, ["Hacim 2 katına çıkar, çünkü", "taban aynı, yükseklik 2 katı."], SARI, 15))
C2.de("Küçük bir kutu: içinde iki küp var.", git=(78, 180), vurgu=["ilk"])
C2.de("Yalnız yüksekliği iki katına çıkaralım. İki küp dört oldu: hacim de iki katı.", ac=["ust", "y-1"], sinif={"ust": "+b"}, git=(78, 140), vurgu=["y-1"])
C2.de("Sınavda sebebini yaz: Hacim iki katına çıkar, çünkü taban aynı, yükseklik iki katı.", ac=["y-cevap"], git=(374, 128), vurgu=["y-cevap"])
C2.de("Şimdi enini ve boyunu da iki katına çıkaralım.", kapa=["y-cevap"], ac=["yan", "arka", "y-2"], sinif={"yan": "+b", "arka": "+b"}, git=(120, 116), vurgu=["y-2"])
C2.de("İki küpten on altı küpe çıktık. İki çarpı iki çarpı iki: hacim sekiz katı oldu.", ac=["y-sekiz"], git=(320, 70), vurgu=["y-sekiz"])
C2.de("Akılda kalsın: Bir ayrıt iki katı, hacim iki katı. Üç ayrıt iki katı, hacim sekiz katı.", git=(200, 78), vurgu=["y-1", "y-2"])
C2.de("Şimdi sıra sende. Soruyu dikkatle oku.", kapa=["y-0", "y-1", "y-2", "y-sekiz", "ust", "yan", "arka"], git=PB)
C2 = C2.bitir("Hacmi 10 cm³ olan bir kutunun üç ayrıtı da 2 katına çıkarıldı. Yeni hacmi kaçtır?", ["80 cm³", "20 cm³"], 0, "Sarı kutunun bütün ayrıtları büyüyünce kaç katına çıktığını hatırla.",
              ara={"sonra": 3, "soru": "Yalnız yükseklik büyüyünce eklenen küpler hangileri? Dokun.", "hedef": "ust", "dokun": ["ust", "yan", "ilk"], "yanlis": "Yükseklik büyüyünce küpler üste eklendi."})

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

KBX, KBY, KBW, KBH = 60, 246, 130, 180    # dereceli kap: 0–600 mL
sv_ = lambda ml: KBH * ml / 600
kap = (f"<path d='M{KBX} {KBY - KBH - 8} V{KBY} H{KBX + KBW} V{KBY - KBH - 8}' fill='none' stroke='{ACIK}' stroke-width='4' stroke-linejoin='round'/>"
       + "".join(f"<line x1='{KBX + KBW - 16}' y1='{KBY - sv_(m)}' x2='{KBX + KBW}' y2='{KBY - sv_(m)}' stroke='{ACIK}' stroke-width='2'/>" + yazi(None, KBX + KBW + 8, KBY - sv_(m) + 5, str(m), ACIK, 13, hiza="start") for m in (100, 200, 300, 400, 500)))
D2 = Sahne("Sıvı ve batan taş", "Litre basamakları ve su seviyesinin yükselmesi",
           grup("bas", basamaklar(["L", "dL", "cL", "mL"])) + gecis("c", "· 10", CARP, -4) + yazi("y-bin", 262, 44, "1 L = 1000 mL", SARI, 18, "iz-gizli")
           + grup("kap", f"<rect id='su' class='iz-afin' style='--a:matrix({KBW},0,0,{-sv_(300):.1f},{KBX},{KBY});--b:matrix({KBW},0,0,{-sv_(500):.1f},{KBX},{KBY})' width='1' height='1' fill='{SU}' fill-opacity='0.85'/>" + kap + yazi(None, KBX + KBW / 2, 274, "mL", ACIK, 14), cls="iz-gizli")
           + grup("tas", "<path d='M-26 14 q-6 -22 14 -28 q22 -10 34 8 q12 18 -4 24 z' fill='#8d93a8' stroke='#1b2340' stroke-width='2'/>", kayma(124, 34), kayma(124, 230), "iz-gizli")
           + yazi("y-once", 310, 160, "önce 300", ACIK, 16, "iz-gizli") + yazi("y-sonra", 310, 130, "sonra 500", ACIK, 16, "iz-gizli")
           + yazi("y-fark", 310, 92, "500 − 300 = 200", SARI, 17, "iz-gizli") + yazi("y-kup", 310, 66, "200 mL = 200 cm³", SARI, 16, "iz-gizli"), bas=hopP(0))
D2.de("Sıvı basamakları küçük: her basamak on. Litre, desilitre, santilitre, mililitre.", ac=["c1", "c2", "c3"], zip=[hopP(1), hopP(2), hopP(3)], vurgu=["c1", "c2", "c3"])
D2.de("Üç kere on ile çarptık: bir litre, bin mililitre.", ac=["y-bin"], git=(262, 74), vurgu=["y-bin"])
D2.de("Şimdi bir kapta üç yüz mililitre su var.", kapa=["bas", "c1", "c2", "c3", "y-bin"], ac=["kap", "y-once"], git=(310, 190), vurgu=["y-once"])
D2.de("Taşı atıyorum. Taş battı, su beş yüze yükseldi.", ac=["tas", "y-sonra"], sinif={"tas": "+b", "su": "+b"}, git=(210, 44), vurgu=["y-sonra"])
D2.de("Taşın hacmi suyun yükseldiği kadardır. Sonraki sayıdan önceki sayıyı çıkar: iki yüz mililitre.", ac=["y-fark"], git=(310, 190), vurgu=["y-fark"])
D2.de("Bir mililitre, bir santimetreküp. Taş iki yüz santimetreküp.", ac=["y-kup"], git=(310, 32), vurgu=["y-kup"])
D2.de("Akılda kalsın: Hacimde bin, sıvıda on. Batan taşta farkı bul.", git=(310, 190), vurgu=["y-fark"])
D2.de("Şimdi sıra sende.", kapa=["y-once", "y-sonra", "y-fark", "y-kup", "tas"], sinif={"su": "-b"}, git=PB)
D2 = D2.bitir("Kapta 300 mL su vardı. Taş tamamen batınca su 400 mL çizgisine çıktı. Taşın hacmi kaç cm³tür?", ["100 cm³", "700 cm³"], 0, "Taşın hacmini söyleyen cümleyi hatırla: su ne kadar yükseldi?")

# ================= E. Kapla mı, doldur mu? =================
kum = [(236, 176), (346, 176), (376, 146), (266, 146)]
E1s = Sahne("Kapla mı, doldur mu?", "Kaplama yüzey alanı, doldurma hacim ister",
            grup("kutuK", kutu_dolu(100, 70, 74, 40, 220)) + grup("kumas", kutu_dolu(100, 70, 74, 40, 220, ("#e76f9b", "#f59bbb", "#c24d79"))
                 + "".join(f"<circle cx='{x}' cy='{y}' r='4.5' fill='#fff'/>" for x, y in ((60, 200), (90, 176), (120, 202), (62, 162), (118, 160), (90, 210), (84, 132), (122, 122))), cls="iz-gizli")
            + grup("kutuD", f"<path d='M236 220 H346 L376 190 V116 M346 220 V146 M236 220 V146 M236 146 H346 L376 116 H266 Z' fill='none' stroke='{ACIK}' stroke-width='3' stroke-linejoin='round'/>")
            + grup("kum", poly([(236, 220), (346, 220), (346, 160), (236, 160)], "#e0b66a", ACIK, 2) + poly([(346, 220), (376, 190), (376, 130), (346, 160)], "#b98d45", ACIK, 2) + poly([(236, 160), (346, 160), (376, 130), (266, 130)], "#f3d28f", ACIK, 2), cls="iz-gizli")
            + yazi("y-kap", 108, 250, "kapla: yüzey alanı", "#f59bbb", 16, "iz-gizli") + yazi("y-dol", 306, 250, "doldur: hacim", "#f3d28f", 16, "iz-gizli")
            + grup("y-ko", yazi(None, 108, 68, "kumaş · boya · kâğıt", ACIK, 14), cls="iz-gizli") + grup("y-do", yazi(None, 306, 68, "su · kum · küçük kutu", ACIK, 14), cls="iz-gizli")
            + grup("y-fiyat", yazi(None, 108, 92, "ücret = alan · 1 dm² fiyatı", ACIK, 13), cls="iz-gizli") + grup("y-kac", yazi(None, 306, 92, "kaç tane = büyük : küçük", ACIK, 13), cls="iz-gizli")
            + kutucuk("y-sor", 66, 14, 268, 34, "Kaplıyor mu, dolduruyor mu?", SARI, 17))
E1s.de("Problemi okuyunca önce kendine sor: Kaplıyor mu, dolduruyor mu?", ac=["y-sor"], git=(200, 72), vurgu=["y-sor"])
E1s.de("Kumaş, boya, kâğıt kutunun dışını kaplar. O zaman yüzey alanını bul.", ac=["kumas", "y-kap", "y-ko"], git=(106, 112), vurgu=["y-kap"])
E1s.de("Su, kum, küçük kutular içini doldurur. O zaman hacmi bul.", ac=["kum", "y-dol", "y-do"], git=(306, 142), vurgu=["y-dol"])
E1s.de("Kumaşın ücreti sorulursa: yüzey alanını, bir birim karenin fiyatıyla çarp.", ac=["y-fiyat"], git=(200, 116), vurgu=["y-fiyat"])
E1s.de("Kaç torba, kaç kutu sığar diye sorarsa: büyük hacmi küçük hacme böl.", ac=["y-kac"], git=(210, 170), vurgu=["y-kac"])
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
            grup("su1", su_g("s", 1, 50), cls="") + grup("su2", su_g("t", 50, 65), cls="iz-gizli")
            + tel("kap", ua, ub, 130, UX, UY)
            + yazi("o-a", UX + ua / 2, 258, "25 cm", EN, 14) + yazi("o-b", UX + ua + 34, 226, "20 cm", BOY, 14, hiza="start")
            + grup("tas", "<path d='M-22 12 q-6 -20 12 -24 q20 -8 30 8 q10 14 -4 20 z' fill='#8d93a8' stroke='#1b2340' stroke-width='2'/>", kayma(100, 44), kayma(100, 222), "iz-gizli")
            + yazi("y-bir", 312, 62, "5 L = 5000 cm³", MAVI, 16, "iz-gizli") + yazi("y-tab", 312, 90, "25 · 20 = 500 cm²", EN, 15, "iz-gizli") + yazi("y-yuk", 312, 120, "5000 : 500 = 10 cm", SARI, 16, "iz-gizli")
            + yazi("y-art", 312, 156, "su 3 cm yükseldi", ACIK, 14, "iz-gizli") + yazi("y-tas", 312, 182, "500 · 3 = 1500 cm³", SARI, 16, "iz-gizli"))
E2s.de("Boş akvaryuma beş litre su döküyorum. Su ne kadar yükselecek?", sinif={}, git=(120, 60), vurgu=["kap"])
E2s.de("Önce birimi değiştir: beş litre, beş bin santimetreküp.", ac=["y-bir"], git=(230, 44), vurgu=["y-bir"])
E2s.de("Taban alanı: yirmi beş çarpı yirmi, beş yüz santimetrekare.", ac=["y-tab"], git=(312, 118), vurgu=["y-tab"])
E2s.de("Su hacmini taban alanına böl: su on santimetre yükselir.", ac=["y-yuk"], git=(312, 146), vurgu=["y-yuk"])
E2s.de("Şimdi taşı atıyorum. Su üç santimetre daha yükseldi.", kapa=["su1"], ac=["su2", "tas", "y-art"], git=(160, 60), vurgu=["y-art"])
E2s.de("Taşın hacmi, taban alanı çarpı yükselme: beş yüz çarpı üç, bin beş yüz.", ac=["y-tas"], git=(312, 208), vurgu=["y-tas"])
E2s.de("Akılda kalsın: Önce birimleri eşitle, sonra taban alanını bul.", git=(312, 34), vurgu=["y-bir", "y-tab"])
E2s.de("Şimdi sıra sende.", kapa=["y-bir", "y-tab", "y-yuk", "y-art", "y-tas", "su2", "tas", "o-a", "o-b"], ac=["su1"], git=PB)
E2s.ad[0]["sinif"] = {"su1": "+b"}; E2s.ad[4]["sinif"] = {"su2": "+b", "tas": "+b"}
E2s = E2s.bitir("Taban alanı 100 cm² olan bir kaba 500 cm³ su konuldu. Suyun yüksekliği kaç cm olur?", ["5 cm", "50 cm"], 0, "Su hacmini neye böldüğümüzü hatırla.")

# ================= F. Araştırma sorusu, veri türü, grafik =================
def kisi(x, y, renk, k=1.0):
    return f"<g transform='translate({x:.0f} {y:.0f}) scale({k})'><circle cx='0' cy='-13' r='6.5' fill='#ffd7b0'/><path d='M-9 9 q0 -14 9 -14 q9 0 9 14 z' fill='{renk}'/></g>"
SINIF = [("5", "#8fc1ff"), ("6", "#7be0b0"), ("7", "#ffb3c7"), ("8", "#d6b6ff")]
SEC = {0: (1, 5), 1: (3, 6), 2: (0, 4), 3: (2, 7)}
okul = "".join(yazi(None, 40, 118 + r * 44, f"{n}. sınıf", c, 13) + "".join(kisi(86 + i * 34, 118 + r * 44, c) for i in range(8)) for r, (n, c) in enumerate(SINIF))
halka = "".join(f"<circle cx='{86 + i * 34}' cy='{112 + r * 44}' r='19' fill='none' stroke='{SARI}' stroke-width='3.5'/>" for r in SEC for i in SEC[r])
F1 = Sahne("Kime sorulur?", "Araştırma sorusu, evren ve örneklem",
           grup("tek", kisi(200, 188, "#8fc1ff", 2.2), cls="") + kutucuk("y-anket", 50, 70, 300, 38, "Günde kaç saat uyursun?", MAVI, 17)
           + grup("okul", okul, cls="iz-gizli") + kutucuk("y-aras", 14, 18, 372, 46, ["Okulumuzdaki öğrencilerin uyku", "sürelerinin eğilimi nasıldır?"], SARI, 16)
           + f"<rect id='evren' class='iz-gizli' x='10' y='84' width='332' height='190' rx='16' fill='#ffffff' fill-opacity='0' stroke='{YESIL}' stroke-width='4'/>"
           + grup("ornek", halka, cls="iz-gizli")
           + yazi("y-ev", 176, 292, "evren: bütün öğrenciler", YESIL, 15, "iz-gizli") + yazi("y-or", 176, 292, "örneklem: her sınıftan birkaç kişi", SARI, 15, "iz-gizli"))
F1.de("Günde kaç saat uyursun? Bu anket sorusudur. Herkese ayrı ayrı sorulur.", ac=["y-anket"], git=(258, 176), vurgu=["y-anket"])
F1.de("Araştırma sorusu bütün grubu sorar: Öğrencilerin uyku sürelerinin eğilimi nasıldır?", kapa=["tek", "y-anket"], ac=["okul", "y-aras"], git=(366, 86), vurgu=["y-aras"])
F1.de("Merak ettiğimiz grubun hepsine evren denir. Burada evren, okuldaki bütün öğrenciler.", ac=["evren", "y-ev"], git=(366, 150), vurgu=["y-ev"])
F1.de("Herkese sormak zor. Her sınıftan birkaç kişi seçiyorum. Seçtiklerime örneklem denir.", kapa=["y-ev"], ac=["ornek", "y-or"], zip=[(366, 118), (366, 162), (366, 206), (366, 250)], vurgu=["ornek", "y-or"])
F1.de("Yalnız bir sınıftan seçersek olmaz. Örneklem bütün okulu temsil etmeli.", git=(366, 200), vurgu=["okul"])
F1.de("Akılda kalsın: Evren hepsi, örneklem seçilenler. Araştırma sorusunun sonuna “eğilimi nasıldır” yaz.", git=(366, 90), vurgu=["evren", "ornek"])
F1.de("Şimdi sıra sende.", kapa=["evren", "ornek", "y-or", "y-aras"], git=PB)
F1 = F1.bitir("Okulda 400 öğrenci var. Her sınıftan 4 kişi seçip onlara sorduk. Seçtiğimiz öğrencilere ne denir?", ["Evren", "Örneklem"], 1, "Herkese sormak zor olduğunda ne yaptığımızı söyleyen cümleyi hatırla.",
              ara={"sonra": 3, "soru": "Evreni gösteren çizgi hangisi? Dokun.", "hedef": "evren", "dokun": ["evren", "ornek"], "gizle": ["y-or"], "yanlis": "Evren grubun hepsidir: yeşil çerçevenin içi."})

GX, GY, GW, GH = 60, 236, 270, 160           # grafik: 5 gün; 0–20 °C
V = [8, 10, 17, 13, 15]
gx = lambda i: GX + 24 + i * 56
gy = lambda v: GY - v * GH / 20
eksen = (f"<path d='M{GX} {GY - GH - 10} V{GY} H{GX + GW}' stroke='{ACIK}' stroke-width='3' fill='none' stroke-linecap='round'/>"
         + "".join(f"<line x1='{GX}' y1='{gy(v)}' x2='{GX + GW - 6}' y2='{gy(v)}' stroke='#3a4570' stroke-width='1.2'/>" + yazi(None, GX - 8, gy(v) + 5, str(v), ACIK, 12, hiza="end") for v in (5, 10, 15, 20))
         + "".join(yazi(None, gx(i), GY + 19, f"{i + 1}. gün", ACIK, 12) for i in range(5)) + yazi(None, GX - 4, GY - GH - 18, "°C", ACIK, 13))
parca = "".join(f"<g id='g{i + 1}' data-tik='1'><line x1='{gx(i):.0f}' y1='{gy(V[i]):.0f}' x2='{gx(i + 1):.0f}' y2='{gy(V[i + 1]):.0f}' stroke='#ffffff' stroke-opacity='0.01' stroke-width='26'/>"
                f"<line x1='{gx(i):.0f}' y1='{gy(V[i]):.0f}' x2='{gx(i + 1):.0f}' y2='{gy(V[i + 1]):.0f}' stroke='{SU}' stroke-width='5' stroke-linecap='round'/></g>" for i in range(4))
nokta = "".join(f"<circle cx='{gx(i):.0f}' cy='{gy(v):.0f}' r='6' fill='{SARI}' stroke='#1b2340' stroke-width='2'/>" + yazi(None, gx(i), gy(v) - 13, str(v), SARI, 14) for i, v in enumerate(V))
F2 = Sahne("Say, ölç, çizgiyi oku", "Kesikli ve sürekli veri, çizgi grafiği",
           grup("kesik", kutucuk(None, 20, 30, 172, 34, "kesikli: sayılır", MAVI, 16, cls="").replace("id='None'", "") + "".join(kisi(58 + i * 48, 150, "#8fc1ff", 1.7) + yazi(None, 58 + i * 48, 192, str(i + 1), ACIK, 18) for i in range(3)) + yazi(None, 106, 226, "kardeş sayısı", ACIK, 15), cls="iz-gizli")
           + grup("surek", kutucuk(None, 208, 30, 172, 34, "sürekli: ölçülür", YESIL, 16, cls="").replace("id='None'", "") + kisi(270, 178, "#7be0b0", 3.4)
                  + f"<rect x='316' y='92' width='22' height='118' fill='#f3d28f' stroke='#1b2340' stroke-width='2'/>" + "".join(f"<line x1='316' y1='{100 + i * 10}' x2='{326 if i % 5 else 332}' y2='{100 + i * 10}' stroke='#1b2340' stroke-width='1.6'/>" for i in range(11))
                  + yazi(None, 294, 232, "boy: 151,4 cm", ACIK, 15), cls="iz-gizli")
           + grup("grafik", eksen + parca + nokta, cls="iz-gizli")
           + yazi("y-fark", 246, 48, "17 − 10 = 7: en çok artış", SARI, 15, "iz-gizli") + yazi("y-tah", 200, 24, "“artış sürerse 17 olabilir”", YESIL, 16, "iz-gizli"))
F2.de("Sayarak bulduğun veri kesiklidir. Kardeş sayısı gibi: bir, iki, üç. İki buçuk kardeş olmaz.", ac=["kesik"], zip=[(58, 104), (106, 104), (154, 104)], vurgu=["kesik"])
F2.de("Ölçerek bulduğun veri süreklidir. Boy, süre, sıcaklık gibi: arada hep başka değer vardır.", ac=["surek"], git=(360, 110), vurgu=["surek"])
F2.de("Zamanla değişen veriyi çizgi grafiğiyle göster. Burada beş günün sıcaklığı var.", kapa=["kesik", "surek"], ac=["grafik"], git=(368, 176), vurgu=["grafik"])
F2.de("Çizgi yukarı çıkıyorsa artış, aşağı iniyorsa azalış var.", zip=[(gx(0), gy(8) - 46), (gx(1), gy(10) - 46), (gx(2), gy(17) - 46), (gx(3), gy(13) - 46), (gx(4), gy(15) - 46)])
F2.de("En çok nerede arttı? Farklara bak: on yedi eksi on, yedi. İkinci günden üçüncü güne.", ac=["y-fark"], git=(120, 96), vurgu=["y-fark", "g2"])
F2.de("Tahmini eğilime bakarak yaz: Artış sürerse on yedi olabilir. Kesin olur deme.", kapa=["y-fark"], ac=["y-tah"], git=(360, 90), vurgu=["y-tah"])
F2.de("Şimdi sıra sende. Grafiğe dikkatle bak.", kapa=["y-tah"], git=(372, 272))
F2 = F2.bitir("Sıcaklık hangi iki gün arasında azalmış? Çizgide o parçaya dokun.", None, None, "Çizginin azalışta hangi yöne gittiğini söyleyen cümleyi hatırla.", hedef="g3", ad="3. günden 4. güne inen parça",
              ara={"sonra": 1, "soru": "Koşu süresi hangi tür veridir? Dokun.", "hedef": "surek", "dokun": ["kesik", "surek"], "yanlis": "Süre ölçülür, yani sürekli veridir."})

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
G2.de("Akılda kalsın: Ortalamalar aynıysa dağılmaya bak. Az dağılan istikrarlı.", git=(24, 100), vurgu=["mert"])
G2.de("Şimdi sıra sende.", kapa=["y-cevap", "y-ms", "y-ns", "y-sap", "y-mu", "y-nu", "u-mert", "u-naz", "y-orta", "y-on"], git=PB)
G2 = G2.bitir("İki koşucunun ortalama süreleri aynı. Birincinin açıklığı 12, ikincinin açıklığı 3. Hangisi daha istikrarlı?", ["Birinci koşucu", "İkinci koşucu"], 1, "Az dağılan mı, çok dağılan mı istikrarlıydı? O cümleyi hatırla.",
              ara={"sonra": 2, "soru": "Sayıları daha dağınık olan kim? Dokun.", "hedef": "naz", "dokun": ["naz", "mert"], "gizle": ["y-mu", "y-nu"]})

IZLE = {"baslik": "Pisi ile yazılıya hatırla", "yazili": True,
        "bolumler": [A1, A2, B1, B2, C1, C2, D1, D2, E1s, E2s, F1, F2, G1, G2]}
