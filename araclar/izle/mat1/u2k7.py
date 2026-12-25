# Matematik u2k7 — Sıvı Ölçme Birimleri · İzle verisi ("Pisi su dolduruyor"; 17 Aralık 2026). Kısa: 3 bölüm.
# Sözler u2k7 kavram kartlarıyla: 1 dm³ = 1 L (s. 147), 1 L = 10 dL = 100 cL = 1000 mL (s. 148), su seviyesi farkı (s. 148–149). Sayılar kitap dışı.
# 2. bölüm Beceri "Birim basamakları" 3. seviyesinin, 1. bölüm 4. seviyesinin "▶ Önce izle"si.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_birim.py")).items() if not k.startswith("__")})


def olcek(x, y, sy): return f"matrix(1,0,0,{sy:.3f},{x:.1f},{y:.1f})"


# ---------- 1. Bir küp, bir litre ----------
C, CX, CY = 104, 54, 250
SISE = "M-24 0 V-84 Q-24 -100 -10 -108 V-128 H10 V-108 Q24 -100 24 -84 V0 Z"
su_kup = poly([(0, 0), (C, 0), (C, -C), (0, -C)], SU, "none", 0, " fill-opacity='0.85'") + poly([(C, 0), (C + C / 2, -C / 2), (C + C / 2, -C * 1.5), (C, -C)], "#3b8fc9", "none", 0, " fill-opacity='0.85'") + poly([(0, -C), (C, -C), (C * 1.5, -C * 1.5), (C / 2, -C * 1.5)], "#a9dcfa", "none", 0, " fill-opacity='0.9'")
B1 = svg("Ayrıtı 1 desimetre olan küp kap tam 1 litre su alır",
         grup("su", su_kup, kayma(CX, CY).replace("matrix(1,0,0,1", "matrix(1,0,0,0.01"), kayma(CX, CY), "iz-gizli") + tel("kap", C, C, C, CX, CY)
         + yazi("y-en", CX + C / 2, CY + 20, "1 dm", EN, 15) + yazi("y-hac", 120, 78, "1 dm³", ACIK, 17, "iz-gizli")
         + grup("sise", f"<g transform='translate(282 250)'>" + grup("sisesu", "<rect x='-22' y='-92' width='44' height='90' fill='" + SU + "'/>", "matrix(1,0,0,1,0,0)", "matrix(1,0,0,0.02,0,-1)")
                + f"<path d='{SISE}' fill='none' stroke='{ACIK}' stroke-width='3' stroke-linejoin='round'/><rect x='-12' y='-138' width='24' height='10' rx='3' fill='#d9480f'/></g>" + yazi(None, 282, 272, "1 L", ACIK, 17), cls="iz-gizli")
         + yazi("y-1", 288, 34, "1 dm³ = 1 L", SARI, 21, "iz-gizli") + yazi("y-2", 288, 64, "1 cm³ = 1 mL", KUP[0], 18, "iz-gizli")
         + grup("minik", blok(1, 1, 1, 344, 150, 14, (("#a9dcfa", SU, "#3b8fc9"))) + yazi(None, 354, 170, "1 cm³", ACIK, 13), cls="iz-gizli") + pisi(*PB))
BOLUM1 = {
    "baslik": "Bir küp, bir litre", "sahne": B1,
    "adimlar": [
        ad("Bu boş bir küp kap. Her ayrıtı bir desimetre: hacmi bir desimetreküp.", ac=["y-hac"], vurgu=["kap", "y-hac"]),
        ad("Bu da bir litrelik su şişesi. Sıvıları litreyle ölçeriz.", ac=["sise"], vurgu=["sise"]),
        ad("Şişedeki suyu kaba boşaltıyorum. Kap tam doldu!", ac=["su"], sinif={"su": "+b", "sisesu": "+b"}),
        ad("Demek ki bir desimetreküp, bir litre eder.", ac=["y-1"], vurgu=["y-1"]),
        ad("İkisini de bin eş parçaya bölelim. Küçük parçalar da eşit: bir santimetreküp, bir mililitre.", ac=["minik", "y-2"], vurgu=["minik", "y-2"]),
        ad("Akılda kalsın: Bir desimetreküp, bir litre eder.", vurgu=["y-1"]),
        ad("Şimdi sıra sende. Soruyu dikkatle oku.", kapa=["y-1", "y-2", "minik", "su", "sise", "y-hac", "y-en"]),
    ],
    "ozet": [2, 3, 4],
    "ara": {"sonra": 2, "soru": "Bir litre su şimdi nerede? Dokun.", "hedef": "kap", "dokun": ["kap", "sise"], "es": {"su": "kap"}},
    "sor": {"soru": "Hangi küp kap 1 mL suyla tam dolar?", "secenekler": ["Ayrıtı 1 dm olan küp", "Ayrıtı 1 cm olan küp"], "dogru": 1,
            "ipucu": "Mililitreden söz eden cümleyi hatırla."},
}

# ---------- 2. Sıvı basamakları ----------
P0 = (b_ust(0)[0], b_ust(0)[1] - 17)
deger = "".join(yazi(f"y-d{n}", b_ust(n)[0], 288, t, SARI, 17, "iz-gizli") for n, t in enumerate(["1", "10", "100", "1000"]))
B2 = svg("Sıvı birimleri basamakları: L, dL, cL, mL; her basamak 10",
         basamaklar(["L", "dL", "cL", "mL"]) + deger + gecis("y-c", "× 10", CARP) + gecis("y-b", "÷ 10", BOL)
         + yazi("y-hs", 262, 34, "hacim: 1000", ACIK, 16, "iz-gizli") + yazi("y-sv", 262, 60, "sıvı: 10", SARI, 18, "iz-gizli")
         + yazi("y-es", 262, 46, "200 cL = 2 L", KUP[0], 19, "iz-gizli")
         + "".join(hop(f"i{n}", n - 1, n) for n in (1, 2, 3)) + "".join(hop(f"g{n}", n, n - 1) for n in (3, 2, 1)) + pisi(*P0))
BOLUM2 = {
    "baslik": "Sıvı basamakları", "sahne": B2,
    "adimlar": [
        ad("Sıvı birimleri de basamak basamak dizilir: litre, desilitre, santilitre, mililitre.", vurgu=["b0", "b1", "b2", "b3"]),
        ad("Burada her basamak yalnız on. Aşağı inerken on ile çarparız.", ac=["y-c1", "y-c2", "y-c3"], vurgu=["y-c1", "y-c2", "y-c3"]),
        ad("Bir litreyle iniyorum: on desilitre, yüz santilitre, bin mililitre.", ac=["y-d0", "y-d1", "y-d2", "y-d3"], yol=["i1", "i2", "i3"]),
        ad("Yukarı çıkarken her basamakta ona böleriz.", kapa=["y-c1", "y-c2", "y-c3"], ac=["y-b1", "y-b2", "y-b3"], yol=["g3", "g2", "g1"]),
        ad("Dikkat: Hacimde her basamak bin, sıvıda on.", ac=["y-hs", "y-sv"], vurgu=["y-sv"]),
        ad("Karşılaştırmadan önce aynı birime çevir. İki yüz santilitre büyük görünür ama iki litreyle eşit.", kapa=["y-hs", "y-sv"], ac=["y-es"], vurgu=["y-es"]),
        ad("Akılda kalsın: Sıvıda her basamak on.", vurgu=["y-b1", "y-b2", "y-b3"]),
        ad("Şimdi sıra sende. Basamakları say.", kapa=["y-b1", "y-b2", "y-b3", "y-d0", "y-d1", "y-d2", "y-d3", "y-es"]),
    ],
    "ozet": [1, 2, 3, 4],
    "ara": {"sonra": 3, "soru": "Litreden iki basamak aşağıda hangisi var? Dokun.", "hedef": "b2", "dokun": ["b2", "b0", "b1", "b3"]},
    "sor": {"soru": "6 cL kaç mL'dir?", "secenekler": ["60 mL", "600 mL"], "dogru": 0,
            "ipucu": "Sıvıda bir basamağın kaç olduğunu söyleyen cümleyi hatırla."},
}

# ---------- 3. Taşın hacmi ----------
DX, DY, DW, DS = 130, 262, 120, 0.4    # dereceli kap: sol, taban, genişlik, 1 mL = 0.4 px
yc = lambda m: DY - m * DS
TAS = "<path d='M-30 14 Q-38 -6 -18 -18 Q0 -28 18 -18 Q38 -8 30 12 Q10 24 -30 14Z' fill='#8a94a6' stroke='#1b2340' stroke-width='2'/><path d='M-14 -8 q10 -8 22 -2' stroke='#c3cad8' stroke-width='3' fill='none' stroke-linecap='round'/>"
cizgiler = "".join(f"<line x1='{DX}' y1='{yc(m):.1f}' x2='{DX + (26 if m % 100 == 0 else 14)}' y2='{yc(m):.1f}' stroke='{ACIK}' stroke-width='2'/>" + (yazi(None, DX - 8, yc(m) + 5, str(m), ACIK, 12, hiza="end") if m % 100 == 0 else "") for m in range(50, 501, 50))
B3 = svg("Dereceli kapta su 100 mL'den 350 mL'ye yükseliyor: taşın hacmi 250 cm³",
         grup("su", f"<rect x='0' y='-{350 * DS:.0f}' width='{DW}' height='{350 * DS:.0f}' fill='{SU}' fill-opacity='0.8'/>", olcek(DX, DY, 100 / 350), olcek(DX, DY, 1))
         + grup("tas", TAS, kayma(DX + 68, 34), kayma(DX + 68, DY - 18)) + f"<path d='M{DX} 52 V{DY} H{DX + DW} V52' fill='none' stroke='{ACIK}' stroke-width='3' stroke-linejoin='round'/>" + cizgiler + yazi(None, DX - 8, 44, "mL", ACIK, 13, hiza="end")
         + grup("y-once", f"<line x1='{DX}' y1='{yc(100):.1f}' x2='{DX + DW + 12}' y2='{yc(100):.1f}' stroke='{SARI}' stroke-width='3' stroke-dasharray='6 4'/>" + yazi(None, DX + DW + 18, yc(100) + 5, "önce 100", SARI, 15, hiza="start"), cls="iz-gizli")
         + grup("y-sonra", f"<line x1='{DX}' y1='{yc(350):.1f}' x2='{DX + DW + 12}' y2='{yc(350):.1f}' stroke='{CARP}' stroke-width='3' stroke-dasharray='6 4'/>" + yazi(None, DX + DW + 18, yc(350) + 5, "sonra 350", CARP, 15, hiza="start"), cls="iz-gizli")
         + yazi("y-fark", 326, 64, "350 − 100 = 250", KUP[0], 15, "iz-gizli") + yazi("y-cm", 326, 90, "taş: 250 cm³", SARI, 17, "iz-gizli") + pisi(*PB))
BOLUM3 = {
    "baslik": "Su neden yükseldi?", "sahne": B3,
    "adimlar": [
        ad("Bu taşın düzgün bir şekli yok. Ayrıtlarını çarpamayız, hacmini suyla ölçeriz.", vurgu=["tas"]),
        ad("Dereceli kapta yüz mililitre su var.", ac=["y-once"], vurgu=["y-once"]),
        ad("Taşı suya bırakıyorum. Taş suyun içinde yer kaplıyor, su yükseliyor.", sinif={"tas": "+b", "su": "+b"}),
        ad("Su üç yüz elliye çıktı. Fark: üç yüz elli eksi yüz, iki yüz elli mililitre.", ac=["y-sonra", "y-fark"], vurgu=["y-fark"]),
        ad("Bir mililitre bir santimetreküp. Demek ki taşın hacmi iki yüz elli santimetreküp.", ac=["y-cm"], vurgu=["y-cm"]),
        ad("Akılda kalsın: Sonraki seviyeden önceki seviyeyi çıkar.", vurgu=["y-once", "y-sonra"]),
        ad("Şimdi sıra sende. Bu kaba dikkatle bak.", kapa=["y-once", "y-sonra", "y-fark", "y-cm"]),
    ],
    "ozet": [1, 2, 3, 4],
    "ara": {"sonra": 3, "soru": "Taşın hacmini hangi yazı söylüyor? Dokun.", "hedef": "y-fark", "dokun": ["y-fark", "y-once", "y-sonra"]},
    "sor": {"soru": "Taşı sudan çıkarırsak ve hiç su dökülmezse su hangi çizgiye iner?", "secenekler": ["250 mL", "100 mL"], "dogru": 1,
            "ipucu": "Taş yokken kapta ne kadar su olduğunu söyleyen cümleyi hatırla."},
}

IZLE = {
    "baslik": "Pisi su dolduruyor: sıvı birimleri",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 2, "c": "1\u00a0L = 10\u00a0dL = 100\u00a0cL = 1000\u00a0mL; sıvıda her basamak {× 10|× 1000}."},
            {"i": 4, "c": "Düzgün olmayan cismin hacmi = su seviyesindeki {fark|toplam}."}],
    "bolumler": [BOLUM1, BOLUM2, BOLUM3],
    "kartlar": {
        "Litre": {"bolum": 0, "kadar": 2, "vurgu": ["sise"], "klip": [1, 3]},
        "1\u00a0dm³ = 1\u00a0L": {"bolum": 0, "kadar": 4, "vurgu": ["y-1"], "klip": [0, 4]},
        "Sıvı Basamakları": {"bolum": 1, "kadar": 3, "vurgu": ["y-c1", "y-c2", "y-c3"], "klip": [1, 4]},
        "1\u00a0mL = 1\u00a0cm³": {"bolum": 0, "kadar": 5, "vurgu": ["y-2"], "klip": [3, 5]},
        "Su Seviyesi Farkı": {"bolum": 2, "kadar": 5, "vurgu": ["y-fark"], "klip": [1, 5]},
        "Aynı Birime Çevir, Sırala": {"bolum": 1, "kadar": 6, "vurgu": ["y-es"], "klip": [5, 6]},
    },
}
