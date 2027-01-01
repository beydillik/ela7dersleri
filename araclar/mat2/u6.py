"""Matematik 2. dönem 6. tema konu dosyaları (u6k1–u6k7; 27 Aralık 2026).
Kullanım: python3 -I araclar/mat2/u6.py  → public/mat2/konular/u6k*.json; ardından kendiliğinden izle/uret.py (u6k1, u6k3, u6k5) ve hizli/uret.py (u6k2, u6k4, u6k6, u6k7) çalışır.
Konu JSON'unu elle düzenleme; burada düzelt. Kitap: s. 38–72. Kitaptaki sayılar kullanılınca sayfa yazılı, öteki örnekler bizimdir (cevap anahtarı PDF'te yok).
Yazım: oran "3 : 2" ya da "3/2" (sesli "3 bölü 2"); kesir belirten yerde [[3/2]] (sesli "2'de 3")."""
import json, math, os, re, runpy, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
globals().update({k: v for k, v in runpy.run_path(f"{K}/araclar/izle/mat2/_oran.py").items() if not k.startswith("__")})
RENK = ["#1d8f80", "#2364c7", "#d9661f", "#c2255c", "#2f9e44", "#7048c8", "#b7791f"]
yz = lambda x, y, t, r=SARI, s=14, h="middle": yazi(None, x, y, t, r, s, "", h)
def kesirciz(x, y, a, b, renk=ACIK, s=26, w=30): return yz(x, y - 6, a, renk, s) + f"<path d='M{x - w / 2},{y} h{w}' stroke='{renk}' stroke-width='3' stroke-linecap='round'/>" + yz(x, y + s * .9, b, renk, s)
araba = lambda x, y, r: f"<path d='M{x - 13},{y + 4} v-6 l5,-1 l4,-7 h9 l5,7 l4,1 v6 Z' fill='{r}' stroke='{KOYU}' stroke-width='1.2'/><circle cx='{x - 6}' cy='{y + 5}' r='3.6' fill='#dbeafe'/><circle cx='{x + 8}' cy='{y + 5}' r='3.6' fill='#dbeafe'/>"
top_ = lambda x, y, r, c=9: f"<circle cx='{x}' cy='{y}' r='{c}' fill='{r}' stroke='{KOYU}' stroke-width='1.4'/>"

# ---------- kart çizimleri (120×120) ----------
paketk = lambda x, y, w, h, r, t, f: f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='6' fill='{r}' stroke='{KOYU}' stroke-width='1.6'/>" + yz(x + w / 2, y + h / 2 + 5, t, KOYU, 14) + yz(x + w / 2, y + h + 17, f, ACIK, 13)
KART = {
 "Toplamsal Karşılaştırma": kart(serit(14, 34, 92, 18, MAV), serit(14, 66, 40, 18, TUR), f"<rect x='54' y='66' width='52' height='18' rx='3' fill='none' stroke='{SARI}' stroke-width='2.4' stroke-dasharray='5 4'/>", yz(80, 104, "fark")),
 "Çarpımsal Karşılaştırma": kart(serit(14, 34, 92, 18, MAV), serit(14, 66, 92, 18, TUR, 4), yz(60, 104, "4 katı")),
 "Sözden İlişkiyi Tanı": kart(yz(60, 42, "kaç fazla?", ACIK, 15), yz(60, 62, "−", SARI, 24), yz(60, 86, "kaç katı?", ACIK, 15), yz(60, 108, "÷", SARI, 24)),
 "Kaçta Kaçı?": kart(serit(14, 34, 30, 18, YES), serit(14, 60, 90, 18, "#ffe066", 3), serit(14, 60, 30, 18, YES), yz(60, 104, "üçte biri")),
 "Katı mı, Katı Kadar Fazla mı?": kart(serit(14, 24, 23, 15, YES), serit(14, 47, 69, 15, "#ffe066", 3), serit(14, 70, 92, 15, MAV, 4), serit(14, 70, 23, 15, YES), kose(37, 106, 96), yz(71, 114, "fazlası", SARI, 12)),
 "Aynı Artış, Farklı Kat": kart(*[f"<rect x='{x}' y='{96 - h * 4}' width='16' height='{h * 4}' fill='{r}' stroke='{KOYU}' stroke-width='1.2'/>" for x, h, r in ((18, 8, "#8bc34a"), (36, 12, TUR), (68, 12, "#8bc34a"), (86, 16, TUR))], f"<path d='M12,96 H110' stroke='{ACIK}' stroke-width='2.4'/>", yz(35, 38, "+4", SARI, 14), yz(85, 24, "+4", SARI, 14)),
 "Oran": kart(*[araba(26 + i * 33, 32, "#ffe066") for i in range(2)], *[araba(26 + i * 33, 58, MAV) for i in range(3)], yz(38, 96, "2 : 3", ACIK, 20), kesirciz(88, 88, "2", "3", ACIK, 17, 20)),
 "Sıra Önemli": kart(yz(60, 48, "2 : 3", ACIK, 26), yz(60, 70, "≠", KIR, 22), yz(60, 98, "3 : 2", ACIK, 26)),
 "Parça-Parça Oranı": kart(*[serit(14 + i * 13, 38, 13, 26, "#ffe066" if i < 4 else MAV, 1, 0) for i in range(7)], kose(16, 64, 26, "#ffe066", 4), kose(68, 103, 26, MAV, 4), yz(60, 96, "4 : 3", ACIK, 22)),
 "Parça-Bütün Oranı": kart(*[serit(14 + i * 13, 42, 13, 26, "#ffe066" if i < 4 else MAV, 1, 0) for i in range(7)], kose(16, 64, 30, "#ffe066", 4), kose(16, 103, 78, ACIK, 4), yz(60, 104, "4 : 7", ACIK, 20)),
 "Birimsiz Oran": kart(yz(50, 48, "3 kg", ACIK, 20), f"<path d='M26,57 h48' stroke='{ACIK}' stroke-width='3'/>", yz(50, 80, "5 kg", ACIK, 20), f"<path d='M56,45 l18,-10 M56,77 l18,-10' stroke='{KIR}' stroke-width='3'/>", yz(60, 106, "aynı birim")),
 "Birimli Oran": kart(yz(60, 48, "120 km", ACIK, 20), f"<path d='M22,57 h76' stroke='{ACIK}' stroke-width='3'/>", yz(60, 80, "2 sa.", ACIK, 20), yz(60, 106, "60 km/sa.")),
 "Denk Oran": kart(limon(26, 34, 8), limon(46, 34, 8), *[bardak(70 + i * 17, 34, .7) for i in range(3)], *[limon(16 + i * 11, 64, 5) for i in range(4)], *[bardak(64 + i * 8.6, 64, .38) for i in range(6)], yz(60, 100, "2 : 3 = 4 : 6", SARI, 16)),
 "Eklemek Oranı Bozar": kart(yz(60, 40, "2 : 3", ACIK, 22), yz(34, 64, "+1", KIR, 15), yz(86, 64, "+1", KIR, 15), yz(60, 92, "3 : 4", ACIK, 22), yz(96, 34, "✗", KIR, 20)),
 "Yatay İlişki": kart(hucre(28, 42, 32, 26, "2", MAV, "#26315a", 16), hucre(60, 42, 32, 26, "8", MAV, "#26315a", 16), hucre(28, 68, 32, 26, "5", TUR, "#26315a", 16), hucre(60, 68, 32, 26, "20", TUR, "#26315a", 16), yayok(44, 38, 74, 38, 0, -14, KIR, 2.6, 6), yayok(44, 98, 74, 98, 0, 14, KIR, 2.6, 6), yz(98, 34, "× 4", KIR, 13), yz(98, 110, "× 4", KIR, 13)),
 "Dikey İlişki": kart(hucre(12, 34, 30, 28, "2", MAV, "#26315a", 16), hucre(42, 34, 30, 28, "4", MAV, "#26315a", 16), hucre(12, 62, 30, 28, "5", TUR, "#26315a", 16), hucre(42, 62, 30, 28, "10", TUR, "#26315a", 16), yayok(75, 44, 75, 80, 14, 0, "#c3a6ff", 2.6, 6), yz(99, 67, "× 2,5", "#c3a6ff", 12)),
 "Denk Oranları Topla": kart(yz(60, 36, "2 : 5", ACIK, 19), yz(60, 60, "6 : 15", ACIK, 19), yz(22, 50, "+", SARI, 20), f"<path d='M20,70 h80' stroke='{ACIK}' stroke-width='2.4'/>", yz(60, 94, "8 : 20", SARI, 21)),
 "Çift Sayı Doğrusu": kart(dogru(14, 100, 46), dogru(14, 100, 76), *[cizik(x, 46, 5) + cizik(x, 76, 5) + yz(x, 34, a, MAV, 13) + yz(x, 98, b, TUR, 13) for x, a, b in ((20, "0", "0"), (42, "1", "80"), (86, "3", "240"))]),
 "En Sade Oran": kart(yz(60, 38, "12 : 8", ACIK, 20), yayok(30, 42, 30, 80, -12, 0, KIR, 2.6, 6), yz(60, 66, "÷ 4", KIR, 16), yz(60, 98, "3 : 2", SARI, 25)),
 "Birim Oran": kart(yz(60, 46, "6 : 2", ACIK, 22), yz(60, 66, "↓", SOLUK, 18), yz(48, 96, "3 :", ACIK, 26), yz(78, 96, "1", SARI, 30)),
 "İkisini de Aynı Sayıya Böl": kart(yz(28, 44, "4 kg", ACIK, 16), yz(92, 44, "60 TL", ACIK, 16), yayok(28, 50, 28, 86, -12, 0, KIR, 2.6, 6), yayok(92, 50, 92, 86, 12, 0, KIR, 2.6, 6), yz(60, 74, "÷ 4", KIR, 16), yz(28, 104, "1 kg", SARI, 16), yz(92, 104, "15 TL", SARI, 16)),
 "İki Yönlü Birim Oran": kart(yz(60, 34, "3 : 4", ACIK, 20), yz(32, 72, "1 :", SARI, 20), kesirciz(54, 66, "4", "3", ACIK, 14, 16), kesirciz(74, 92, "3", "4", ACIK, 14, 16), yz(98, 98, ": 1", SARI, 20)),
 "Birimin Anlamı": kart(f"<path d='M22,82 A38,38 0 0 1 98,82' fill='none' stroke='{ACIK}' stroke-width='6' stroke-linecap='round'/><path d='M60,82 L82,56' stroke='{KIR}' stroke-width='4' stroke-linecap='round'/><circle cx='60' cy='82' r='6' fill='{SARI}'/>", yz(60, 108, "km/sa.", SARI, 17)),
 "Hangisi Ekonomik?": kart(paketk(14, 40, 38, 44, YES, "A", "12 TL"), paketk(68, 40, 38, 44, TUR, "B", "10 TL"), yz(60, 28, "1 kg kaç TL?", SARI, 13)),
 "Ortak Miktarda Eşitle": kart(yz(28, 34, "30 g", ACIK, 14), yz(92, 34, "40 g", ACIK, 14), yayok(28, 40, 50, 66, -8, 6, KIR, 2.6, 6), yayok(92, 40, 70, 66, 8, 6, KIR, 2.6, 6), yz(24, 64, "× 4", KIR, 13), yz(98, 64, "× 3", KIR, 13), yz(60, 92, "120 g", SARI, 20)),
}

# ---------- soru çizimleri (300×180) ----------
def tablo2(et, ad1, ad2, ust, alt, w=54):
    x0, y0, h = 88, 46, 42
    return gorsel(et, hucre(12, y0, 76, h, ad1, MAV, "#303c6b", 15), hucre(12, y0 + h, 76, h, ad2, TUR, "#303c6b", 15),
                  *[hucre(x0 + i * w, y0, w, h, t, SARI if t == "?" else ACIK) for i, t in enumerate(ust)], *[hucre(x0 + i * w, y0 + h, w, h, t, SARI if t == "?" else ACIK) for i, t in enumerate(alt)])
def cift(et, ad1, ad2, L):
    y1, y2 = 70, 118
    return gorsel(et, dogru(70, 276, y1), dogru(70, 276, y2), yz(34, y1 + 5, ad1, MAV, 14), yz(34, y2 + 5, ad2, TUR, 14),
                  *[cizik(x, y1) + cizik(x, y2) + yz(x, y1 - 14, a, SARI if a == "?" else MAV, 15) + yz(x, y2 + 26, b, SARI if b == "?" else TUR, 15) for x, a, b in L])
SV = {
 "seritler": gorsel("Yeşil şerit 6 birim, turuncu şerit 24 birim", serit(28, 62, 60, 26, YES), yz(28, 54, "6 cm", ACIK, 15, "start"), serit(28, 122, 240, 26, TUR), yz(28, 114, "24 cm", ACIK, 15, "start")),
 "toplar": gorsel("7 kırmızı, 4 mavi top", *[top_(48 + i * 34, 66, KIR, 13) for i in range(7)], *[top_(48 + i * 34, 112, MAV, 13) for i in range(4)]),
 "tab": tablo2("Defter sayısı ve fiyat tablosu", "defter", "TL", ["3", "6", "?"], ["45", "90", "135"]),
 "cift": cift("Çift sayı doğrusu: 6 dakikada 30 litre, 2 dakikada soru işareti, 8 dakikada 40 litre", "dakika", "litre", [(70, "0", "0"), (118, "2", "?"), (214, "6", "30"), (262, "8", "40")]),
}
S = lambda soru, sec, dogru, ipucu, acik, kav=None, **k: {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k}
N = lambda soru, cevap, ipucu, acik, adim, kav=None, **k: {"soru": soru, "cevap": str(cevap), "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k, "yardim": {"adimlar": adim}}
def KV(ad, aciklama, ek, akilda, soru, cozum=None): return {"ad": ad, "aciklama": aciklama, "ek": ek, "akilda": akilda, **({"cozum": cozum} if cozum else {}), "soru": soru}
CZ = lambda baslik, problem, adimlar, sonuc: {"baslik": baslik, "problem": problem, "adimlar": [{"metin": m, "islem": i} for m, i in adimlar], "sonuc": sonuc}

KONU = {}
KONU["u6k1"] = {"giris": "İki uzunluğu, iki süreyi ya da iki parayı nasıl karşılaştırırız? İki yol var: Biri “kaç fazla?”, öteki “kaç katı?” diye sorar. İkisi de doğrudur ama cevapları farklıdır.",
 "kavramlar": [
  KV("Toplamsal Karşılaştırma", "Bir sayının ötekinden ne kadar fazla ya da ne kadar az olduğunu bulmaktır. Toplama ya da çıkarma yaparız.", "Dinozorun boynu 15 m, zürafanınki 2,5 m. Fark 12,5 metredir. (s. 38)", "Kaç fazla? Çıkar.",
     N("Çağan 36 dakika, Ali 12 dakika koştu. Çağan kaç dakika fazla koştu?", 24, "Kartın akılda kalsın sözüne bak.", "36 − 12 = 24 dakika. (s. 39)", ["“Fazla” sözü hangi işlemi ister?", "36'dan 12'yi çıkar."], birim="dk")),
  KV("Çarpımsal Karşılaştırma", "Bir sayının ötekinin kaç katı ya da kaçta kaçı olduğunu bulmaktır. Çarpma ya da bölme yaparız.", "Zürafanın boynu, dinozorun boynuna 6 kez sığar. Dinozorun boynu 6 katıdır. (s. 38)", "Kaç katı? Böl.",
     N("Çağan 36 dakika, Ali 12 dakika koştu. Çağan'ın süresi Ali'nin süresinin kaç katı?", 3, "Kartın akılda kalsın sözüne bak.", "36 ÷ 12 = 3 katı. (s. 39)", ["“Katı” sözü hangi işlemi ister?", "36'nın içinde kaç tane 12 var?"])),
  KV("Sözden İlişkiyi Tanı", "Cümlede “fazla, az, uzun, kısa” ile bir miktar varsa ilişki toplamsaldır. “Katı, kaçta kaçı” varsa çarpımsaldır.", "“Her 1 bardak pirinç için 1,5 bardak su” sözü de çarpımsaldır. Pirinç 2 katına çıkarsa su da 2 katına çıkar. (s. 39)", "Fazla mı, katı mı?",
     S("Hangisi çarpımsal bir karşılaştırmadır?", ["Ece, Can'dan 4 cm uzundur.", "Ece'nin kitap sayısı Can'ınkinin 2 katıdır.", "Can'ın 3 kalemi eksiktir."], 1, "Kartta çarpımsal ilişki için yazan sözleri şıklarda ara.", "“Katı” sözü çarpımsal ilişkiyi gösterir. (s. 39)")),
  KV("Kaçta Kaçı?", "Büyüğün küçüğün kaç katı olduğunu bulduysan, tersten de söyleyebilirsin.", "Sarı kalem yeşilin 3 katıysa yeşil kalem sarının [[1/3]]'idir. (s. 39)", "Tersten söyle",
     S("Mavi ip, kırmızı ipin 5 katı. Kırmızı ip, mavi ipin kaçta kaçıdır?", ["[[1/5]]'i", "[[5/1]]'i", "[[1/4]]'i"], 0, "Karttaki sarı ve yeşil kalemi düşün.", "Mavi ipin içinde 5 kırmızı ip var. Kırmızı ip, mavinin [[1/5]]'idir. (s. 39)")),
  KV("Katı mı, Katı Kadar Fazla mı?", "“3 katı” için sayıyı 3 ile çarparız. “3 katı kadar fazla” için bu sonuca sayının kendisini de ekleriz.", "5'in 3 katı 15'tir. 5'ten 3 katı kadar fazla olan sayı 5 + 15 = 20'dir. (s. 39)", "“Katı kadar fazla” varsa kendisini de ekle",
     N("Bir ip 4 metre. Öteki ip bundan 2 katı kadar fazla. Öteki ip kaç metredir?", 12, "Kartta “kadar fazla” sözünden sonra ne yaptığımıza bak.", "4'ün 2 katı 8'dir. 4 + 8 = 12 metre. (s. 39)", ["Önce 4'ün 2 katını bul.", "“Kadar fazla” dediği için 4'ü de ekle."], birim="m")),
  KV("Aynı Artış, Farklı Kat", "İki şey aynı miktarda artabilir ama katları farklı olabilir. Küçük olan, boyuna göre daha çok büyümüş olur.", "Fesleğen 8'den 12'ye, nane 12'den 16'ya çıktı. İkisi de 4 cm uzadı. Fesleğen 1,5 katına, nane bundan azına çıktı. (s. 40)", "Artış aynı, kat başka",
     S("Fesleğen ve nane aynı miktarda uzadı. Kendi boyuna göre hangisi daha çok uzadı?", ["Nane", "İkisi eşit", "Fesleğen"], 2, "Bilgi kartında 1,5 katına çıkan fideyi bul.", "Fesleğen 1,5 katına çıktı; nane daha az katına. (s. 40)")),
 ],
 "akildaKalsin": ["Kaç fazla sorusunda çıkarma yaparız.", "Kaç katı sorusunda bölme yaparız.", "Fazla ve az sözleri toplamsal ilişkiyi gösterir.", "Kat ve kaçta kaç sözleri çarpımsal ilişkiyi gösterir.", "“3 katı kadar fazla” derken sayının kendisi de eklenir.", "Artış aynı olsa bile kat farklı olabilir."],
 "sorular": [
  N("Görselde iki şerit var. Turuncu şerit, yeşil şeridin kaç katıdır?", 4, "Yeşil şeridi turuncunun üstüne yan yana dizdiğini düşün.", "24 ÷ 6 = 4 katı. (s. 39)", ["Soru farkı mı, katı mı istiyor?", "24'ün içinde kaç tane 6 var?"], "Çarpımsal Karşılaştırma", svg=SV["seritler"]),
  S("“Su faturamız geçen aydan 60 TL az geldi.” Bu nasıl bir karşılaştırmadır?", ["Çarpımsal", "Toplamsal", "Karşılaştırma değildir"], 1, "Cümlede “kat” sözü mü var, yoksa bir miktar mı?", "“60 TL az” farkı söyler; bu toplamsal karşılaştırmadır. (s. 39)", "Sözden İlişkiyi Tanı"),
  N("Defne'nin 7 çıkartması var. Kuzey'in çıkartmaları Defne'ninkilerin 3 katı. Kuzey'in kaç çıkartması var?", 21, "“3 katı” ile “3 fazla”yı karıştırma.", "7 · 3 = 21 çıkartma.", ["“3 katı” ne demek?", "7'yi 3 kez topla ya da 3 ile çarp."], "Çarpımsal Karşılaştırma"),
  N("Zürafa 5,5 m, fil 3 m boyunda. Zürafa filden kaç metre uzundur?", "2,5", "Soru farkı mı, katı mı istiyor?", "5,5 − 3 = 2,5 metre.", ["Uzunlukların farkı soruluyor.", "5,5'ten 3'ü çıkar."], "Toplamsal Karşılaştırma", birim="m"),
  S("Küçük şişe, büyük şişenin [[1/4]]'i kadar su alıyor. Büyük şişe, küçük şişenin kaç katı su alır?", ["3 katı", "[[1/4]] katı", "4 katı"], 2, "İki şişeyi yer değiştirerek düşün.", "Büyük şişenin içinde 4 küçük şişelik yer var: 4 katı. (s. 39)", "Kaçta Kaçı?"),
  S("Ada'nın 10 TL'si var. Mert'in parası Ada'nınkinden 2 katı kadar fazla. Mert'in kaç lirası var?", ["30 TL", "20 TL", "12 TL"], 0, "“2 katı” ile “2 katı kadar fazla” aynı şey mi?", "10'un 2 katı 20'dir. 10 + 20 = 30 TL. (s. 39)", "Katı mı, Katı Kadar Fazla mı?"),
  S("A fidanı 2 cm'den 6 cm'ye, B fidanı 10 cm'den 14 cm'ye uzadı. Hangisi doğrudur?", ["İkisi de 3 katına çıktı.", "İkisi de 4 cm uzadı ama A'nın katı daha büyük.", "B'nin katı daha büyük."], 1, "Her fidan için hem farkı hem katı bul.", "Artış ikisinde de 4 cm. A 3 katına, B 1,4 katına çıktı. (s. 40)", "Aynı Artış, Farklı Kat"),
  S("Bilet fiyatı 20 TL'den 60 TL'ye çıktı. Hangisi yanlıştır?", ["40 TL arttı.", "3 katına çıktı.", "2 katına çıktı."], 2, "Bir şıkta fark, ikisinde kat var. Hepsini hesapla.", "60 − 20 = 40 TL artış ve 60 ÷ 20 = 3 katı. “2 katı” yanlıştır.", "Çarpımsal Karşılaştırma"),
 ]}
KONU["u6k2"] = {"giris": "İki sayıyı bölerek karşılaştırmanın bir adı var: oran. Oranı nasıl yazarız, sırası neden önemli, bazen neden birimi olur? Hepsini tek tek göreceğiz.",
 "kavramlar": [
  KV("Oran", "Oran, iki niceliğin çarpımsal olarak karşılaştırılmasıdır. Nicelik, sayabildiğimiz ya da ölçebildiğimiz şeydir.", "2 sarı, 3 mavi araba var. Sarıların mavilere oranı 2 : 3 ya da 2/3 diye yazılır. “2 bölü 3” diye okunur. (s. 41)", "İki sayıyı bölerek karşılaştır",
     S("“2 : 3” oranı nasıl okunur?", ["2 çarpı 3", "2 bölü 3", "2 eksi 3"], 1, "Kartın son cümlesine bak.", "a : b oranı “a bölü b” diye okunur. (s. 41)")),
  KV("Sıra Önemli", "Oranda önce söylenen önce yazılır. Sıra değişirse oran da değişir.", "2 sarı, 3 mavi araba için: Sarının maviye oranı 2 : 3, mavinin sarıya oranı 3 : 2'dir. (s. 41)", "Önce söylenen öne",
     S("5 akbalıkçıl, 3 arı kuşu var. Arı kuşlarının akbalıkçıllara oranı nedir?", ["3 : 5", "5 : 3", "3 : 8"], 0, "Soruda önce hangi kuş söylendi?", "Önce arı kuşu söylendi: 3 : 5. (s. 41)")),
  KV("Parça-Parça Oranı", "Bir bütünün iki parçasını birbiriyle karşılaştırırsak parça-parça oranı kurarız.", "7 kız, 8 erkek olan sınıfta kızların erkeklere oranı 7 : 8'dir. Kesir gibi yazılsa da bir kesir belirtmez. (s. 44)", "Parça ile parça",
     S("Hangisi parça-parça oranıdır?", ["Kızların tüm sınıfa oranı", "Erkeklerin tüm sınıfa oranı", "Kızların erkeklere oranı"], 2, "“Tüm” sözü olan şıkları düşün: Orada ne var?", "Kızlar ve erkekler sınıfın iki parçasıdır. (s. 44)")),
  KV("Parça-Bütün Oranı", "Bir parçayı bütünle karşılaştırırsak parça-bütün oranı kurarız. Bu oran bir kesir belirtir.", "7 kız, 8 erkek: Sınıf 15 kişi. Kızların sınıfa oranı 7 : 15'tir; kızlar sınıfın [[7/15]]'sidir. (s. 44)", "Önce bütünü bul",
     N("Kutuda 4 kırmızı, 5 mavi kalem var. Kırmızıların bütün kalemlere oranı 4 : ?", 9, "Kutudaki bütün kalemleri say.", "4 + 5 = 9 kalem. Oran 4 : 9'dur. (s. 44)", ["Bütün, iki rengin toplamıdır.", "4 ile 5'i topla."]),
     CZ("Bütünü bulup oranı yaz", "Bir sepette 6 elma ve 4 armut var. Elmaların bütün meyvelere oranı kaçtır?", [("Parçaları yaz.", "6 elma, 4 armut"), ("Bütünü bul.", "6 + 4 = 10 meyve"), ("Önce söyleneni öne yaz.", "6 : 10")], "Oran 6 : 10'dur.")),
  KV("Birimsiz Oran", "Aynı birimle ölçülen iki niceliğin oranında birim kalmaz. Buna birimsiz oran denir.", "İki kedinin kütleleri 3 kg ve 5 kg. Kütlelerinin oranı 3/5'tir; kg yazılmaz. (s. 44)", "Aynı birim, birim yok",
     S("6 metrelik ipin 11 metrelik ipe oranı nasıl yazılır?", ["6/11 metre", "6/11", "17 metre"], 1, "İki uzunluğun birimlerini karşılaştır.", "İkisi de metre olduğu için oran birimsizdir: 6/11. (s. 44)")),
  KV("Birimli Oran", "Farklı birimlerle ölçülen iki niceliğin oranında birim yazılır. Buna birimli oran denir.", "3 saatte 90 litre su kullanılırsa oran 90 ÷ 3 = 30 L/sa. olur. Bu, 1 saatte kullanılan suyu anlatır. (s. 45)", "Farklı birim, birim yaz",
     S("Hangisi birimli orandır?", ["120 cm'nin 160 cm'ye oranı", "4 kg'ın 7 kg'a oranı", "250 km'nin 5 saate oranı"], 2, "Her şıkta iki birim aynı mı, farklı mı?", "Kilometre ve saat farklı birimlerdir: 250 ÷ 5 = 50 km/sa. (s. 45)")),
 ],
 "akildaKalsin": ["Oran, iki niceliği bölerek karşılaştırır.", "Oranda önce söylenen önce yazılır.", "Parça-bütün oranı için önce bütünü bul.", "Parça-bütün oranı kesir belirtir, parça-parça oranı belirtmez.", "Birimler aynıysa oran birimsizdir.", "Birimler farklıysa oranın birimi yazılır."],
 "sorular": [
  S("Görseldeki mavi topların kırmızı toplara oranı kaçtır?", ["4 : 7", "7 : 4", "4 : 11"], 0, "Soruda önce söylenen rengi bul, sonra say.", "4 mavi, 7 kırmızı top var. Önce mavi söylendi: 4 : 7. (s. 41)", "Sıra Önemli", svg=SV["toplar"]),
  S("Tarifte 2 ölçek yulaf, 1 ölçek badem, 3 ölçek üzüm var. 3 : 1 oranı neyi anlatır?", ["Yulafın bademe oranını", "Bademin üzüme oranını", "Üzümün bademe oranını"], 2, "Oranın ilk sayısı hangi malzemenin?", "3 üzümün, 1 bademin ölçeğidir. Üzümün bademe oranı 3 : 1'dir. (s. 41)", "Oran"),
  N("Ali 70 sayfalık kitabın 30 sayfasını okudu. Okuduklarının kalan sayfalara oranı 30 : ?", 40, "Kalan sayfaları soru söylemiyor; önce onu bul.", "70 − 30 = 40 sayfa kaldı. Oran 30 : 40'tır. (s. 46)", ["Bütün 70, okunan parça 30.", "Kalan parçayı bul."], "Parça-Parça Oranı"),
  S("40 soruluk sınavda 32 doğru var. Doğruların bütün sorulara oranı için hangisi doğrudur?", ["Parça-parça oranıdır, 32 : 8.", "Parça-bütün oranıdır, 32 : 40.", "Birimli orandır, 40 : 32."], 1, "“Bütün sorular” sözüne dikkat et.", "Doğrular parça, 40 soru bütündür: 32 : 40. (s. 44)", "Parça-Bütün Oranı"),
  N("Bir araç 4 saatte 280 km gitti. Yolun süreye oranı kaç km/sa.?", 70, "km/sa. birimi 1 saat için ne söyler?", "280 ÷ 4 = 70 km/sa. (s. 45)", ["Birim km/sa.: Önce km, sonra saat.", "280'i 4'e böl."], "Birimli Oran", birim="km/sa."),
  S("Hangi oranın yanına birim yazılmaz?", ["60 TL'nin 5 kilograma oranı", "8 kg'ın 12 kg'a oranı", "90 sorunun 180 dakikaya oranı"], 1, "Her şıkta iki niceliğin birimini yaz.", "kg ve kg aynı birim olduğu için oran birimsizdir. (s. 44, 55)", "Birimsiz Oran"),
  S("Sınıfta 12 kız, 13 erkek var. Hangi oran bir kesir belirtir?", ["Kızların sınıfa oranı", "Kızların erkeklere oranı", "Erkeklerin kızlara oranı"], 0, "Kesir neyi anlatırdı? Şıklarda onu ara.", "Kesir, bütünün bir parçasını anlatır. Kızların sınıfa oranı 12 : 25'tir. (s. 44)", "Parça-Bütün Oranı"),
  S("Can, 4 kedi ve 7 köpek için “Köpeklerin kedilere oranı 4 : 7” yazdı. Can neyi karıştırdı?", ["Toplama ile çıkarmayı", "Oranın birimini", "Sayıların sırasını"], 2, "Cümlede önce söylenen hayvanı bul, sonra Can'ın ilk sayısına bak.", "Önce köpek söylendi; oran 7 : 4 olmalıydı. (s. 41)", "Sıra Önemli"),
 ]}
KONU["u6k3"] = {"giris": "Limonatanın tadı aynı kalsın ama miktarı artsın istiyoruz. Ne yapmalıyız? İki malzemeyi de aynı sayıyla çarparsak oran denk kalır.",
 "kavramlar": [
  KV("Denk Oran", "Aynı çarpımsal ilişkiye sahip oranlara denk oranlar denir.", "2 limon ve 3 bardak su ile 4 limon ve 6 bardak su aynı tadı verir: 2 : 3 = 4 : 6. (s. 47, 49)", "Miktar değişir, oran aynı",
     S("İkisini de 2 ile çarparsan 5 : 3 oranı hangi denk orana dönüşür?", ["7 : 5", "10 : 6", "10 : 3"], 1, "Karttaki limon ve suyun ikisine de ne olduğuna bak.", "5 · 2 = 10 ve 3 · 2 = 6. (s. 49)")),
  KV("Eklemek Oranı Bozar", "Denk oran bulmak için iki sayıyı da aynı sayıyla çarparız ya da böleriz. İkisine de aynı sayıyı eklersek oran değişir.", "2 : 3 tarifine birer tane eklersek 3 : 4 olur ve tat değişir.", "Ekleme yok, çarp ya da böl",
     S("4 : 5 oranına denk oran bulmak için hangisi yapılmaz?", ["İkisine de 3 eklemek", "İkisini de 3 ile çarpmak", "İkisini de 10 ile çarpmak"], 0, "Karttaki akılda kalsın sözüne bak.", "Aynı sayıyı eklemek oranı bozar: 7 : 8 denk değildir.")),
  KV("Yatay İlişki", "Oranları yan yana yazınca iki sıra da aynı sayıyla çarpılır. Biri kaç katına çıkarsa öteki de o kadar katına çıkar.", "2 kalem 5 TL ise 8 kalem 20 TL'dir. Kalem de para da 4 katına çıktı. (s. 49)", "İki sıra, aynı kat",
     N("3 bilet 40 TL. Bilet sayısı 2 katına çıkarsa ödenen para kaç TL olur?", 80, "Bilet sayısına ne olduysa paraya da aynısı olur.", "40 · 2 = 80 TL. (s. 49)", ["Bilet 2 katına çıktı.", "Parayı da 2 katına çıkar."], birim="TL")),
  KV("Dikey İlişki", "Bir orandaki iki sayı arasında da bir kat vardır. Bu kat bütün denk oranlarda aynıdır.", "2 mavi kovaya 5 sarı kova: Sarı her zaman mavinin 2,5 katıdır. 4 maviye 10, 6 maviye 15 sarı gerekir. (s. 48)", "Yukarıdan aşağı hep aynı kat",
     N("Bir tarifte su, unun hep 3 katı. 5 bardak una kaç bardak su gerekir?", 15, "Undan suya geçerken hangi sayıyla çarpılıyor?", "5 · 3 = 15 bardak. (s. 48)", ["Su, unun kaç katı?", "5'i bu sayıyla çarp."])),
  KV("Denk Oranları Topla", "Denk iki oranın ilk sayılarını kendi arasında, ikinci sayılarını kendi arasında toplarsan yine denk oran bulursun.", "2 : 5 ve 6 : 15 denktir. 2 + 6 = 8, 5 + 15 = 20: 8 : 20 de denktir. Çıkarma da olur. (s. 50)", "Denkleri topla, yine denk",
     S("7 : 4 ve 14 : 8 denk oranlar. İkisini toplarsan hangi denk oranı bulursun?", ["21 : 8", "18 : 15", "21 : 12"], 2, "İlk sayıları ayrı, ikinci sayıları ayrı topla.", "7 + 14 = 21 ve 4 + 8 = 12. (s. 50)")),
  KV("Çift Sayı Doğrusu", "Alt alta iki sayı doğrusu çizeriz. Birbirine karşılık gelen sayılar aynı hizada durur.", "3 metre kumaş 240 TL ise 1 metre 80 TL, 5 metre 400 TL'dir. Üstte ne yaptıysak altta da onu yaptık.", "Üstte ne, altta da o",
     N("Çift sayı doğrusunda 4 kg'ın altında 100 TL var. 1 kg'ın altına kaç yazılır?", 25, "4'ten 1'e nasıl gelirsin?", "4 ÷ 4 = 1 ve 100 ÷ 4 = 25 TL. (s. 49)", ["4'ü hangi sayıya bölersen 1 olur?", "100'ü de aynı sayıya böl."], birim="TL")),
  KV("En Sade Oran", "Denk oranlar içinde en küçük tam sayılardan oluşan orana en sade oran denir. Sayıları aralarında asaldır: 1'den başka ortak bölenleri yoktur.", "12 : 8 oranında ikisini de 4'e bölersek 3 : 2 olur. (s. 50)", "Ortak bölen kalmayana dek böl",
     S("30 kalem, 24 silgi var. 30 : 24 oranının en sade hâli hangisidir?", ["15 : 12", "5 : 4", "6 : 5"], 1, "Şıktaki iki sayının ortak böleni kaldı mı?", "İkisini de 6'ya böl: 5 : 4. (s. 50)"),
     CZ("Oranı sadeleştir", "18 : 24 oranının en sade hâlini bulalım.", [("İkisini de bölen bir sayı bul: 2.", "18 ÷ 2 = 9, 24 ÷ 2 = 12"), ("9 ve 12'yi de bölen var: 3.", "9 ÷ 3 = 3, 12 ÷ 3 = 4"), ("3 ile 4'ün 1'den başka ortak böleni yok. Dur.", "3 : 4")], "En sade hâli 3 : 4'tür.")),
 ],
 "akildaKalsin": ["Denk oranlarda çarpımsal ilişki aynıdır.", "İki sayıya da aynı sayıyı eklemek oranı bozar.", "Biri kaç katına çıkarsa öteki de o kadar katına çıkar.", "Çift sayı doğrusunda üstte ne yaparsan altta da onu yap.", "Denk iki oranı toplarsan yine denk oran bulursun.", "En sade oranda sayılar aralarında asaldır."],
 "sorular": [
  S("Hangisi 4 : 12 oranına denktir?", ["6 : 14", "6 : 18", "8 : 16"], 1, "4 : 12 oranında ikinci sayı birincinin kaç katı?", "12, 4'ün 3 katıdır. 18 de 6'nın 3 katıdır. (s. 49)", "Dikey İlişki"),
  N("Tabloda oranlar denk. Soru işareti yerine hangi sayı gelir?", 9, "Tabloda 45 TL'den 135 TL'ye nasıl gelinmiş?", "45'ten 135'e 3 katına çıkılmış. 3 · 3 = 9 defter. İki sütunu toplasan da 3 + 6 = 9 bulursun. (s. 49)", ["135, 45'in kaç katı?", "3'ü de aynı sayıyla çarp."], "Yatay İlişki", svg=SV["tab"]),
  S("Mira 3 : 7 oranından 6 : 10 oranını buldu ve “Denk.” dedi. Nerede hata yaptı?", ["İkisini de 2 ile çarptı.", "Sayıların sırasını değiştirdi.", "İkisine de 3 ekledi."], 2, "3'ten 6'ya ve 7'den 10'a nasıl gidildiğini yaz.", "3 + 3 = 6 ve 7 + 3 = 10. Eklemek oranı bozar; denk olan 6 : 14'tür.", "Eklemek Oranı Bozar"),
  N("Bir musluk 6 dakikada 30 litre su akıtıyor. Çift sayı doğrusuna göre 2 dakikada kaç litre akar?", 10, "Üstteki doğruda 6'dan 2'ye nasıl gelirsin?", "6 ÷ 3 = 2 ve 30 ÷ 3 = 10 litre. (s. 49)", ["6'yı hangi sayıya bölersen 2 olur?", "30'u da aynı sayıya böl."], "Çift Sayı Doğrusu", birim="L", svg=SV["cift"]),
  S("35 kitap ve 14 dergi eş setlere ayrılacak. En çok set yapılırsa her sette kaç kitap, kaç dergi olur?", ["5 kitap, 2 dergi", "7 kitap, 5 dergi", "7 kitap, 2 dergi"], 0, "En çok kaç set yapılabilir?", "İkisi de 7'ye bölünür: 5 kitap, 2 dergi. (s. 56)", "En Sade Oran"),
  S("5 : 2 ve 20 : 8 denk oranlardır. Bunlara göre hangisi de denktir?", ["25 : 16", "15 : 6", "15 : 10"], 1, "Denk iki oranla yeni bir denk oran nasıl bulunuyordu?", "20 − 5 = 15 ve 8 − 2 = 6. 15 : 6 da denktir. (s. 50)", "Denk Oranları Topla"),
  N("3 paket makarna 8 kişiye yetiyor. 24 kişi için kaç paket gerekir?", 9, "Kişi sayısı kaç katına çıktı?", "24 kişi, 8'in 3 katı. 3 · 3 = 9 paket.", ["8 kişiden 24 kişiye kaç kat var?", "Paketi de aynı sayıyla çarp."], "Yatay İlişki", birim="paket"),
  S("Pembe boyada kırmızının beyaza oranı 1 : 3. Hangi karışım aynı pembeyi verir?", ["3 kırmızı, 5 beyaz", "3 kırmızı, 6 beyaz", "3 kırmızı, 9 beyaz"], 2, "Beyaz, kırmızının kaç katı olmalı?", "Beyaz hep kırmızının 3 katı: 3 · 3 = 9. (s. 48)", "Denk Oran"),
 ]}
KONU["u6k4"] = {"giris": "Markette iki paket var: Biri küçük ve ucuz, öteki büyük ve pahalı. Hangisi daha hesaplı? Cevabı bulmak için ikisini de 1'e indireceğiz.",
 "kavramlar": [
  KV("Birim Oran", "Sayılarından biri 1 olan orana birim oran denir.", "3 kutu süt 60 TL ise 1 kutu 20 TL'dir. 1 : 20 bir birim orandır. (s. 52)", "Biri 1 olacak",
     S("Hangisi birim orandır?", ["2 : 4", "1 : 8", "10 : 5"], 1, "Oranların içinde hangi sayıyı arıyorsun?", "1 : 8 oranında sayılardan biri 1'dir. (s. 52)")),
  KV("İkisini de Aynı Sayıya Böl", "1'e düşen miktarı bulmak için iki sayıyı da 1 yapmak istediğin sayıya bölersin.", "4 kg elma 60 TL. 1 kg istiyorsak ikisini de 4'e böleriz: 1 kg 15 TL. (s. 51)", "1 olacak sayıya böl",
     N("5 kalem 45 TL. 1 kalem kaç TL'dir?", 9, "Hangi sayının 1 olmasını istiyorsun?", "İkisini de 5'e böl: 45 ÷ 5 = 9 TL. (s. 51)", ["5 kalemi 1 kaleme indirmek için kaça bölersin?", "45'i de aynı sayıya böl."], birim="TL"),
     CZ("1'den istenen miktara git", "3 saatte 216 km giden araç 5 saatte kaç km gider?", [("Önce 1 saati bul.", "216 ÷ 3 = 72 km"), ("Sonra 5 saate çık.", "72 · 5 = 360 km")], "Araç 5 saatte 360 km gider.")),
  KV("İki Yönlü Birim Oran", "Her orandan iki birim oran çıkar. Ya birinci sayıyı ya da ikinci sayıyı 1 yaparız.", "Ali 3 sayfayı 4 dakikada okudu. 1 sayfa [[4/3]] dakika sürer. 1 dakikada [[3/4]] sayfa okur. (s. 51)", "Hangisi 1 olsun?",
     S("5 kaşık kakaoya 3 bardak süt koyuyoruz. 1 bardak süte kaç kaşık kakao düşer?", ["[[3/5]]", "[[5/3]]", "[[1/3]]"], 1, "Hangisinin 1 olması isteniyor: kakao mu, süt mü?", "İkisini de 3'e böleriz: 5 ÷ 3 = [[5/3]] kaşık. (s. 52)")),
  KV("Birimin Anlamı", "Birim oranın birimi, 1'e ne düştüğünü söyler. “km/sa.” 1 saatte gidilen kilometreyi anlatır.", "“TL/kg” 1 kilogramın kaç lira olduğunu, “L/sa.” 1 saatte akan litreyi anlatır. (s. 45)", "Çizgiden sonraki birim 1 tanedir",
     S("“Fiyatı 40 TL/kg” ne demektir?", ["40 kg'ı 1 TL", "1 TL'si 40 kg", "1 kg'ı 40 TL"], 2, "Akılda kalsın sözüne bak: Eğik çizgiden sonra hangi birim var?", "TL/kg, 1 kilogramın fiyatını söyler. (s. 45, 52)")),
  KV("Hangisi Ekonomik?", "İki ürünü karşılaştırmak için ikisinin de 1 birimlik fiyatını buluruz. Birim fiyatı düşük olan daha ekonomiktir.", "3 kg pirinç 120 TL, 5 kg pirinç 175 TL. 1 kilogramları 40 TL ve 35 TL. Büyük paket daha ekonomik. (s. 53)", "1 birimin fiyatına bak",
     S("A: 2 L süt 50 TL. B: 3 L süt 60 TL. Hangisi daha ekonomiktir?", ["B, çünkü litresi 20 TL", "A, çünkü 50, 60'tan küçük", "A, çünkü litresi 20 TL"], 0, "İkisinin de 1 litresini hesapla.", "A: 50 ÷ 2 = 25 TL. B: 60 ÷ 3 = 20 TL. B daha ekonomik. (s. 53)")),
  KV("Ortak Miktarda Eşitle", "Bölme zor çıkıyorsa iki ürünü aynı miktara getirip fiyatlarını karşılaştırabilirsin.", "A: 30 g 50 TL, B: 40 g 60 TL. İkisini 120 g yapalım: A 200 TL, B 180 TL. B daha ekonomik. (s. 53)", "Miktarı eşitle, fiyata bak",
     N("30 g ve 40 g'lık paketleri 120 g'da eşitliyoruz. 30 g'lık paketten kaç tane gerekir?", 4, "120'nin içinde kaç tane 30 var?", "120 ÷ 30 = 4 paket. (s. 53)", ["30, 60, 90 diye say.", "120'ye kaçıncıda ulaştın?"], birim="paket")),
 ],
 "akildaKalsin": ["Sayılarından biri 1 olan orana birim oran denir.", "1'e indirmek için iki sayıyı da aynı sayıya böl.", "Her orandan iki birim oran çıkar.", "km/sa. 1 saatte gidilen kilometreyi söyler.", "Birim fiyatı düşük olan ürün daha ekonomiktir.", "Miktarları eşitleyip fiyatları karşılaştırabilirsin."],
 "sorular": [
  N("Bir tren 10 saatte 330 km yol aldı. Tren saatte kaç km yol alır?", 33, "Saatin 1 olması gerekiyor.", "330 ÷ 10 = 33 km. (s. 56)", ["10 saati 1 saate indir.", "330'u da aynı sayıya böl."], "Birim Oran", birim="km"),
  N("20 litrelik su 125 TL. 1 litresi kaç TL'dir?", "6,25", "Litreyi 1 yapmak için neye bölersin?", "125 ÷ 20 = 6,25 TL. (s. 56)", ["Önce 10'a böl: 12,5.", "20, 10'un 2 katı. Sonucu bir de 2'ye böl."], "İkisini de Aynı Sayıya Böl", birim="TL"),
  S("Haritada 15 cm, gerçekte 6 km'dir. Haritada kaç cm, gerçekte 1 km'dir?", ["0,4 cm", "2,5 cm", "9 cm"], 1, "Haritadaki uzunluk mu, gerçek uzunluk mu 1 olacak?", "15 ÷ 6 = 2,5 cm. (s. 52)", "İki Yönlü Birim Oran"),
  S("Patenci 60 dakikada 18 km, koşucu 40 dakikada 8 km gitti. Hangisi daha hızlıdır?", ["Patenci", "Koşucu", "Hızları eşit"], 0, "Süreler farklı. Karşılaştırmak için ne yapmalısın?", "120 dakikada patenci 36 km, koşucu 24 km gider. Patenci daha hızlı. (s. 53)", "Ortak Miktarda Eşitle"),
  S("Celal Aşkın dakikada 156 kelime yazdı. Bu hızın birimi hangisidir?", ["dakika/kelime", "kelime · dakika", "kelime/dakika"], 2, "1 dakikaya ne düştüğünü söyleyen birimi ara.", "1 dakikada yazılan kelime: 156 kelime/dakika. (s. 46)", "Birimin Anlamı"),
  S("X: 4 defter 100 TL. Y: 6 defter 132 TL. Hangisi doğrudur?", ["Y daha ekonomik, defteri 22 TL.", "X daha ekonomik, defteri 22 TL.", "X daha ekonomik, çünkü 100 TL."], 0, "Paketlerdeki defter sayısı farklı. Neyi karşılaştırman gerekir?", "X: 100 ÷ 4 = 25 TL. Y: 132 ÷ 6 = 22 TL. Y daha ekonomik. (s. 53)", "Hangisi Ekonomik?"),
  N("15 g bademde 90 kcal enerji var. 40 g bademde kaç kcal vardır?", 240, "Önce 1 grama düşen enerjiyi bul.", "90 ÷ 15 = 6 kcal, 6 · 40 = 240 kcal. (s. 56)", ["1 gramda kaç kcal var?", "Bulduğunu 40 ile çarp."], "İkisini de Aynı Sayıya Böl", birim="kcal"),
  S("4 işçi 1 günde 20 metre duvar örüyor. “20 ÷ 4 = 5” sonucu neyi söyler?", ["1 metre duvarı 5 işçi örer.", "5 işçi 4 metre duvar örer.", "1 işçiye 5 metre duvar düşer."], 2, "Hangi sayıyı 1 yapmak için 4'e böldük?", "İşçi sayısını 1'e indirdik; 1 işçiye 5 metre düşer. (s. 51)", "Birimin Anlamı"),
 ]}

# ---------- Blok 3: orantı, doğru orantı problemleri, yüzde ----------
ok_ = lambda x, y1, y2, r: f"<path d='M{x},{y1} V{y2}' stroke='{r}' stroke-width='5' stroke-linecap='round'/><path d='M{x - 7},{y2 + (9 if y2 < y1 else -9)} L{x},{y2} L{x + 7},{y2 + (9 if y2 < y1 else -9)}' stroke='{r}' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
def tablok(x, y, w, h, satir, s=14): return "".join(hucre(x + j * w, y + i * h, w, h, t, (MAV, TUR, SARI)[j], "#26315a", s) for i, r in enumerate(satir) for j, t in enumerate(r))
yuzde = lambda x, y, w, p, r=SARI, h=20: serit(x, y, w, h, "#3a4a86", 1, 3) + serit(x, y, w * p / 100, h, r, 1, 3)
teker = lambda cx, cy, r, n: f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{ACIK}' stroke-width='5'/>" + "".join(f"<path d='M{cx},{cy} L{cx + r * math.sin(2 * math.pi * i / n):.1f},{cy - r * math.cos(2 * math.pi * i / n):.1f}' stroke='{MAV}' stroke-width='4'/>" for i in range(n)) + f"<circle cx='{cx}' cy='{cy}' r='5' fill='{SARI}'/>"
KART.update({
 "Orantı": kart(kesirciz(30, 62, "3", "150", ACIK, 19, 34), yz(60, 69, "=", SARI, 24), kesirciz(90, 62, "6", "300", ACIK, 19, 34)),
 "Aynı Yönlü mü, Zıt Yönlü mü?": kart(ok_(24, 56, 26, MAV), ok_(44, 56, 26, TUR), yz(83, 46, "aynı", ACIK, 16), f"<path d='M14,66 H106' stroke='{SOLUK}' stroke-width='1.6'/>", ok_(24, 106, 76, MAV), ok_(44, 76, 106, TUR), yz(83, 97, "zıt", ACIK, 16)),
 "Doğru Orantı": kart(tablok(20, 18, 40, 24, (("4", "24"), ("8", "48"))), yz(60, 88, "24 ÷ 4 = 6", ACIK, 15), yz(60, 107, "48 ÷ 8 = 6", ACIK, 15)),
 "Ters Orantı": kart(tablok(20, 18, 40, 24, (("5", "12"), ("10", "6"))), yz(60, 88, "5 · 12 = 60", ACIK, 15), yz(60, 107, "10 · 6 = 60", ACIK, 15)),
 "Tablodan Tanı": kart(yz(60, 36, "bölüm aynı", ACIK, 15), yz(60, 54, "→ doğru", MAV, 15), f"<path d='M20,63 H100' stroke='{SOLUK}' stroke-width='1.6'/>", yz(60, 84, "çarpım aynı", ACIK, 15), yz(60, 102, "→ ters", TUR, 15)),
 "Orantılı Değil": kart(serit(14, 26, 20, 14, MAV), serit(14, 43, 40, 14, TUR), yz(88, 47, "2 katı", ACIK, 14), serit(14, 72, 60, 14, MAV), serit(14, 89, 80, 14, TUR), yz(103, 86, "?", KIR, 22)),
 "Önce Tabloya Yaz": kart(hucre(14, 26, 46, 22, "saat", MAV, "#303c6b", 13), hucre(60, 26, 46, 22, "poğaça", TUR, "#303c6b", 11), tablok(14, 48, 46, 25, (("4", "120"), ("7", "?")), 16)),
 "Kat Bulma": kart(tablok(30, 34, 32, 28, (("4", "70"), ("12", "?")), 15), yayok(26, 46, 26, 80, -12, 0, KIR, 2.6, 6), yayok(98, 46, 98, 80, 12, 0, KIR, 2.6, 6), yz(60, 112, "× 3", KIR, 17)),
 "1'e İnme": kart(tablok(28, 16, 32, 27, (("4", "120"), ("1", "30"), ("7", "210")), 14), yayok(25, 30, 25, 54, -10, 0, KIR, 2.4, 6), yayok(25, 58, 25, 84, -10, 0, YES, 2.4, 6), yz(60, 112, "÷ 4, sonra × 7", SARI, 13)),
 "İçler-Dışlar Çarpımı": kart(yz(60, 66, "2 : 3 = 5 : 7,5", ACIK, 15), f"<path d='M12,48 V34 H102 V48' stroke='{MAV}' stroke-width='3' fill='none'/><path d='M34,76 V88 H74 V76' stroke='{TUR}' stroke-width='3' fill='none'/>", yz(57, 27, "dışlar", MAV, 13), yz(54, 104, "içler", TUR, 13)),
 "Ölçek": kart(f"<path d='M10,58 H110 M34,58 V26 M86,58 V26 M10,56 Q20,36 34,28 Q60,72 86,28 Q100,36 110,56' stroke='{ACIK}' stroke-width='3.4' fill='none' stroke-linecap='round'/>", yz(60, 82, "1 cm", MAV, 15), yz(60, 102, "gerçekte 20 m", TUR, 13)),
 "Oranla Paylaştırma": kart(*[serit(15 + i * 13, 34, 13, 26, MAV if i < 3 else TUR, 1, 0) for i in range(7)], yz(34, 80, "3", MAV, 18), yz(80, 80, "4", TUR, 18), yz(60, 104, "7 eş parça", SARI, 15)),
 "Bütün, %100": kart(yuzde(14, 40, 92, 75), yz(48, 32, "%75", SARI, 15), yz(94, 32, "%100", ACIK, 13), yz(60, 88, "parça ve bütün", ACIK, 13)),
 "Parçayı Bulma": kart(yuzde(14, 34, 92, 30), yz(28, 72, "?", SARI, 22), yz(92, 71, "200", ACIK, 16), yz(60, 102, "%30'u kaç?", ACIK, 15)),
 "Bütünü Bulma": kart(yuzde(14, 34, 92, 75), "".join(f"<path d='M{14 + 23 * i},34 v20' stroke='{KOYU}' stroke-width='2'/>" for i in (1, 2, 3)), yz(48, 72, "9", SARI, 18), yz(98, 73, "?", ACIK, 22), yz(60, 102, "%75'i 9", ACIK, 15)),
 "Yüzde Kaçı?": kart(kesirciz(34, 56, "28", "80", ACIK, 21, 34), yz(82, 63, "× 100", KIR, 16), yz(60, 104, "%35", SARI, 22)),
 "İndirimli Fiyat": kart(f"<path d='M18,54 L44,26 H102 V82 H44 Z' fill='{TUR}' stroke='{KOYU}' stroke-width='2'/><circle cx='38' cy='54' r='5' fill='{KOYU}'/>", yz(73, 61, "−%15", KOYU, 18), yz(60, 106, "indirimi çıkar", ACIK, 13)),
 "Kalan Yüzdeden Git": kart(serit(14, 36, 78, 24, YES, 1, 3), serit(92, 36, 14, 24, KIR, 1, 3), yz(53, 53, "%85", KOYU, 15), yz(60, 88, "%100 − %15", ACIK, 15), yz(60, 107, "= %85", YES, 15)),
 "Zam": kart(serit(12, 36, 80, 24, MAV, 1, 3), serit(92, 36, 16, 24, TUR, 1, 3), yz(52, 53, "%100", KOYU, 15), yz(60, 88, "%100 + %20", ACIK, 15), yz(60, 107, "= %120", SARI, 15)),
})
SV.update({
 "gri": cift("Çift sayı doğrusu: 6 dakikada 27 litre, 12 dakikada 54 litre, 18 dakikada soru işareti", "dakika", "litre", [(70, "0", "0"), (130, "6", "27"), (190, "12", "54"), (250, "18", "?")]),
 "teker": gorsel("3 telli tekerlekte teller arası 120 derece, 4 telli tekerlekte 90 derece", teker(80, 80, 50, 3), teker(220, 80, 50, 4), yz(80, 160, "3 tel: 120°", ACIK, 16), yz(220, 160, "4 tel: 90°", ACIK, 16)),
 "cd": gorsel("C ve D tablosu: 10 ile 20, 11 ile 40, 12 ile 60", hucre(80, 14, 70, 34, "C", MAV, "#303c6b", 17), hucre(150, 14, 70, 34, "D", TUR, "#303c6b", 17), tablok(80, 48, 70, 38, (("10", "20"), ("11", "40"), ("12", "60")), 18)),
 "yol": tablo2("Saat ve kilometre tablosu", "saat", "km", ["3", "5"], ["240", "?"], 76),
 "yuz40": cift("Çift sayı doğrusu: yüzde 40 ile 60 sayfa, yüzde 100 ile soru işareti", "yüzde", "sayfa", [(70, "0", "0"), (146, "40", "60"), (260, "100", "?")]),
})
KONU["u6k5"] = {"giris": "İki şey birlikte değişebilir: bilet sayısı ile para, işçi sayısı ile süre gibi. Bazen ikisi de artar, bazen biri artarken öteki azalır. Bazen de aralarında hiç orantı yoktur.",
 "kavramlar": [
  KV("Orantı", "Aynı çarpımsal ilişkiye sahip iki oranın eşitliğine orantı denir. Yani denk iki oranı eşitlersek orantı kurarız.", "3 bilet 150 TL ise 6 bilet 300 TL'dir. 3 : 150 = 6 : 300 bir orantıdır. (s. 57)", "İki oran eşit",
     N("2 : 5 = 8 : ? orantısında soru işareti yerine hangi sayı gelir?", 20, "2'den 8'e nasıl gelinmiş?", "2 · 4 = 8 ve 5 · 4 = 20. (s. 57, 61)", ["8 sayısı 2'nin kaç katı?", "5'i de aynı sayıyla çarp."])),
  KV("Aynı Yönlü mü, Zıt Yönlü mü?", "İki nicelik birlikte artıp birlikte azalıyorsa değişim aynı yönlüdür. Biri artarken öteki azalıyorsa zıt yönlüdür.", "Ürün sayısı artarsa ödenen para da artar: aynı yönlü. Musluk hızlanırsa havuzun dolma süresi azalır: zıt yönlü. (s. 58, 59)", "İkisi de mi artıyor?",
     S("Hangisinde nicelikler zıt yönlü değişir?", ["Alınan yumurta sayısı ile ödenen para", "Koşucunun hızı ile yarışı bitirme süresi", "Karenin kenarı ile çevresi"], 1, "Her şıkta ilk niceliği büyüt. İkincisine ne olur?", "Koşucu hızlanırsa yarışı daha kısa sürede bitirir. (s. 61)")),
  KV("Doğru Orantı", "Aynı yönlü ve sabit çarpımsal ilişki içeren nicelikler doğru orantılıdır. Biri kaç katına çıkarsa öteki de o kadar katına çıkar.", "4 ürün 24 TL, 8 ürün 48 TL. Parayı ürün sayısına bölersek hep 6 çıkar. Bölüm sabittir. (s. 58)", "Bölüm hep aynı",
     S("Karenin kenarı 3 katına çıkarsa çevresi ne olur?", ["3 cm artar.", "Değişmez.", "3 katına çıkar."], 2, "Kenarı 2 cm olan bir kareyle dene: çevresi 8 cm.", "Kenar 2 cm iken çevre 8 cm, kenar 6 cm iken çevre 24 cm. İkisi de 3 katına çıktı. (s. 58)")),
  KV("Ters Orantı", "Zıt yönlü ve sabit çarpımsal ilişki içeren nicelikler ters orantılıdır. Biri 2 katına çıkarsa öteki yarıya iner.", "Musluk saatte 5 metreküp akıtınca havuz 12 saatte, 10 metreküp akıtınca 6 saatte dolar. 5 · 12 = 10 · 6 = 60. Çarpım sabittir. (s. 59)", "Çarpım hep aynı",
     N("Bir işi 2 işçi 12 günde bitiriyor. Aynı hızla çalışan 4 işçi bu işi kaç günde bitirir?", 6, "İşçi sayısı 2 katına çıktı. Süre uzar mı, kısalır mı?", "2 · 12 = 24 ve 24 ÷ 4 = 6 gün. (s. 61)", ["4 işçi, 2 işçinin kaç katı? Süre buna göre nasıl değişir?", "2 işçinin satırında çarpım kaç? 4 işçinin satırında kaç olmalı?"], birim="gün"),
     CZ("Çarpımdan bul", "Bir havuzu 3 eş musluk 8 saatte dolduruyor. 6 musluk kaç saatte doldurur?", [("Musluk 2 katına çıkınca süre yarıya iner: ters orantı.", "çarpım sabit"), ("Bildiğin satırı çarp.", "3 · 8 = 24"), ("24'ü yeni musluk sayısına böl.", "24 ÷ 6 = 4")], "6 musluk havuzu 4 saatte doldurur.")),
  KV("Tablodan Tanı", "Her satırda ikinci sayıyı birinciye böl. Bölüm hep aynıysa doğru orantı vardır. Bölüm değişiyorsa çarp. Çarpım hep aynıysa ters orantı vardır.", "50 ile 75, 70 ile 105, 100 ile 150: ikinci sayı hep birincinin 1,5 katı. Doğru orantı. (s. 61)", "Önce böl, sonra çarp",
     S("Tabloda 2 ile 18, 3 ile 12, 4 ile 9 yan yana. Bu tablo hangisini gösterir?", ["Doğru orantı", "Ters orantı", "Orantı yok"], 1, "Her satırdaki iki sayıyı önce böl, sonra çarp.", "2 · 18 = 3 · 12 = 4 · 9 = 36. Çarpım sabit. (s. 61)")),
  KV("Orantılı Değil", "Bölüm de çarpım da sabit değilse nicelikler orantılı değildir. Birlikte artmak yetmez. Birinin artıp ötekinin azalması da yetmez.", "Yusuf 5, Merve 10 yaşında. Yusuf 15 olunca Merve 20 yaşında olur. Merve artık Yusuf'un 2 katı değildir. (s. 71)", "Birlikte artmak yetmez",
     S("Hangi iki nicelik orantılı değildir?", ["Aynı sütten alınan kutu sayısı ile ödenen para", "Sabit hızla giden arabanın süresi ile yolu", "Kişinin kitap sayısı ile kitap okuma süresi"], 2, "Birini 2 katına çıkar. Ötekinin ne olacağını kesin bilebilir misin?", "Çok kitabı olan biri az okuyabilir. Aralarında sabit bir kat yoktur. (s. 57)")),
 ],
 "akildaKalsin": ["İki oranın eşitliğine orantı denir.", "Doğru orantıda biri kaç katına çıkarsa öteki de o kadar katına çıkar.", "Doğru orantıda bölüm hep aynıdır.", "Ters orantıda biri artarken öteki azalır.", "Ters orantıda çarpım hep aynıdır.", "Bölüm de çarpım da değişiyorsa orantı yoktur."],
 "sorular": [
  N("Su filtresi sabit hızla çalışıyor. Çift sayı doğrusuna göre 18 dakikada kaç litre su arıtır?", 81, "18 dakikaya 6 dakikadan nasıl gelirsin?", "18 sayısı 6'nın 3 katı. 27 · 3 = 81 litre. (s. 58)", ["6 dakikadan 18 dakikaya kaç kat var?", "27'yi de aynı sayıyla çarp."], "Doğru Orantı", birim="L", svg=SV["gri"]),
  N("Tekerlekteki teller eşit aralıklı. 6 tel olursa yan yana iki tel arası kaç derece olur?", 60, "Tel sayısı artınca açıya ne oluyor? Bu hangi orantı?", "3 · 120 = 4 · 90 = 360. 360 ÷ 6 = 60 derece. (s. 60)", ["3 telli ve 4 telli tekerlekte hangi işlemin sonucu aynı çıkıyor?", "6 telde de aynı sonuç çıkmalı. Açı kaç olur?"], "Ters Orantı", birim="°", svg=SV["teker"]),
  S("Görseldeki C ve D sayıları için hangisi doğrudur?", ["Doğru orantılıdır.", "Ters orantılıdır.", "Orantılı değildir."], 2, "Önce D'yi C'ye böl, sonra ikisini çarp.", "20 ÷ 10 = 2 ama 60 ÷ 12 = 5. Çarpımlar da farklı: 200, 440, 720. (s. 61)", "Tablodan Tanı", svg=SV["cd"]),
  N("? : 6 = 14 : 42 orantısında soru işareti yerine hangi sayı gelir?", 2, "42'den 6'ya nasıl gelinmiş?", "42 ÷ 7 = 6 ve 14 ÷ 7 = 2. (s. 61)", ["42'yi hangi sayıya bölersen 6 olur?", "14'ü de aynı sayıya böl."], "Orantı"),
  S("Eş makineler belli bir miktar ürün üretiyor. Makine sayısı artarsa üretim süresi nasıl değişir?", ["Süre artar, değişim aynı yönlüdür.", "Süre azalır, değişim zıt yönlüdür.", "Süre değişmez."], 1, "Aynı işi daha çok makine yaparsa iş ne zaman biter?", "Makine artar, süre azalır: zıt yönlü değişim. (s. 61)", "Aynı Yönlü mü, Zıt Yönlü mü?"),
  S("1 tişört güneşte 40 dakikada kuruyor. Yan yana aynı anda asılan 10 tişört kaç dakikada kurur?", ["400 dakikada", "4 dakikada", "40 dakikada"], 2, "Tişörtler sırayla mı kuruyor, birlikte mi?", "Hepsi aynı anda kurur: yine 40 dakika. Tişört sayısı ile süre orantılı değildir. (s. 71)", "Orantılı Değil"),
  S("Selin “2 eş musluk havuzu 8 saatte doldurursa 4 eş musluk 16 saatte doldurur.” dedi. Nerede hata yaptı?", ["Ters orantıyı doğru orantı sandı.", "2 ile 8'i toplamayı unuttu.", "Musluk sayısını yarıya indirdi."], 0, "Musluk çoğalınca havuz daha geç mi dolar?", "Musluk 2 katına çıkınca süre yarıya iner: 4 saat. (s. 59)", "Ters Orantı"),
  S("Hangi iki nicelik doğru orantılıdır?", ["Fotokopi sayfası sayısı ile ödenen ücret", "İşçi sayısı ile işin bitme süresi", "Çocuğun yaşı ile boyu"], 0, "Birini 2 katına çıkar. Öteki de tam 2 katına çıkıyor mu?", "Sayfa sayısı 2 katına çıkarsa ücret de 2 katına çıkar. (s. 61)", "Doğru Orantı"),
 ]}
KONU["u6k6"] = {"giris": "Doğru orantı problemlerinde üç sayı bilinir, dördüncüsü aranır. Aynı problemi birkaç yoldan çözebiliriz. Hepsini göreceğiz, sen sana kolay geleni seçeceksin.",
 "kavramlar": [
  KV("Önce Tabloya Yaz", "Problemdeki iki niceliği bul ve küçük bir tabloya yaz. Aynı birimler aynı sütunda, birbirine ait sayılar yan yana durur.", "4 saatte 120 poğaça pişiyor. 7 saatte kaç tane pişer? 4'ün yanına 120, 7'nin yanına soru işareti yazarız. (s. 66)", "Birbirine ait olan yan yana",
     S("6 kalem 48 TL, 9 kalem kaç TL? Tabloda 48 hangi sayının yanına yazılır?", ["6", "9", "57"], 0, "48 TL kaç kalemin parası?", "48 TL, 6 kalemin parasıdır. 9'un yanına soru işareti gelir. (s. 66)")),
  KV("Kat Bulma", "İstenen sayı, bildiğin sayının kaç katı? Önce bunu bul. Sonra öteki niceliği de aynı sayıyla çarp.", "4 defter 70 TL. 12 defter, 4 defterin 3 katıdır. 70 · 3 = 210 TL. (s. 66, 68)", "Kaç katıysa o kadar",
     N("5 tepsi börek için 8 yumurta gerekiyor. 15 tepsi için kaç yumurta gerekir?", 24, "Tepsi sayısı kaç katına çıktı?", "15 sayısı 5'in 3 katı. 8 · 3 = 24 yumurta. (s. 66)", ["5'ten 15'e hangi sayıyla çarparak gelirsin?", "8'i de aynı sayıyla çarp."])),
  KV("1'e İnme", "Kat kolay çıkmıyorsa önce 1'e düşeni bul. Sonra istenen sayıyla çarp.", "4 saatte 120 poğaça ise 1 saatte 120 ÷ 4 = 30 poğaça pişer. 7 saatte 30 · 7 = 210 poğaça pişer. (s. 66)", "Önce 1'i bul",
     N("Yazıcı 5 dakikada 60 sayfa basıyor. Aynı hızla 8 dakikada kaç sayfa basar?", 96, "5'ten 8'e kolay bir kat var mı? Yoksa önce kaça inersin?", "60 ÷ 5 = 12 ve 12 · 8 = 96 sayfa. (s. 66)", ["60'ı 5'e böl.", "Bulduğunu 8 ile çarp."], birim="sayfa"),
     CZ("Önce 1, sonra istenen", "3 kg portakal 105 TL. 5 kg portakal kaç TL?", [("Tabloya yaz.", "3 kg: 105 TL, 5 kg: ?"), ("1 kilogramı bul.", "105 ÷ 3 = 35 TL"), ("5 ile çarp.", "35 · 5 = 175 TL")], "5 kg portakal 175 TL'dir.")),
  KV("İçler-Dışlar Çarpımı", "Bir orantıda kenardaki iki sayının çarpımı, içteki iki sayının çarpımına eşittir. Bu yönteme içler-dışlar çarpımı denir.", "2 : 3 = 5 : 7,5 orantısına bak. Dışlar: 2 ile 7,5. İçler: 3 ile 5. 2 · 7,5 = 15 ve 3 · 5 = 15. (s. 66)", "İçler çarpımı = dışlar çarpımı",
     S("3 : 4 = 9 : 12 orantısında içler çarpımı hangisidir?", ["3 · 12", "4 · 9", "3 · 9"], 1, "Dört sayıdan ortada duran ikisini bul.", "İçler 4 ve 9'dur: 4 · 9 = 36. Dışlar da 3 · 12 = 36 eder. (s. 66)"),
     CZ("Soru işaretini bul", "6 : 9 = 10 : ? orantısında soru işareti kaçtır?", [("Ortadaki iki sayıyı çarp.", "9 · 10 = 90"), ("Kenardaki 6 ile soru işaretinin çarpımı da 90 olmalı.", "6 · ? = 90"), ("90'ı 6'ya böl.", "90 ÷ 6 = 15")], "Soru işareti 15'tir.")),
  KV("Ölçek", "Maket, plan ve haritada bütün uzunluklar aynı oranda küçültülür. Bu orana ölçek denir.", "4600 metrelik köprünün maketi 230 cm. Makette 1 cm, gerçekte 20 metredir. 320 metrelik kule makette 320 ÷ 20 = 16 cm olur. (s. 62, 63)", "Hepsi aynı oranda küçülür",
     N("Ev planında 1 cm, gerçekte 50 cm'dir. Planda 6 cm olan duvar gerçekte kaç cm'dir?", 300, "Plandaki her 1 cm gerçekte ne kadar?", "6 · 50 = 300 cm, yani 3 metre. (s. 72)", ["Planda 2 cm olan duvar gerçekte kaç cm olur?", "Şimdi 6 cm için düşün."], birim="cm")),
  KV("Oranla Paylaştırma", "Bir şeyi verilen oranda paylaştırırken önce oranın sayılarını topla. Bu, kaç eş parça olduğunu söyler.", "35 fide 3 : 4 oranında paylaşılsın. 3 + 4 = 7 eş parça. Bir parça 35 ÷ 7 = 5 fide. Paylar 15 ve 20 fide olur. (s. 68)", "Topla, böl, çarp",
     N("Bilyeler iki arkadaşa 2 : 3 oranında paylaştırılacak. Bilyeler önce kaç eş parçaya ayrılır?", 5, "Oranın iki sayısı neyi anlatıyor?", "2 + 3 = 5 eş parça. (s. 68)", ["Her arkadaş kaç parça alacak?", "Bütün parçaları yan yana koysan kaç parça olur?"], birim="parça"),
     CZ("Topla, böl, çarp", "24 kurabiye 1 : 3 oranında paylaşılsın.", [("Oranın sayılarını topla.", "1 + 3 = 4 eş parça"), ("Bir parçayı bul.", "24 ÷ 4 = 6 kurabiye"), ("Payları bul.", "1 · 6 = 6 ve 3 · 6 = 18")], "Paylar 6 ve 18 kurabiyedir. 6 + 18 = 24.")),
 ],
 "akildaKalsin": ["Birbirine ait iki sayıyı tabloda yan yana yaz.", "Biri kaç katına çıkarsa öteki de o kadar katına çıkar.", "Kat kolay çıkmazsa önce 1'e düşeni bul.", "Orantıda içler çarpımı dışlar çarpımına eşittir.", "Maket ve planda bütün uzunluklar aynı oranda küçülür.", "Oranla paylaştırırken önce oranın sayılarını topla."],
 "sorular": [
  N("Araba sabit hızla gidiyor. Tabloda soru işareti yerine hangi sayı gelir?", 400, "3'ten 5'e kolay bir kat yok. Başka hangi yol vardı?", "240 ÷ 3 = 80 km ve 80 · 5 = 400 km. (s. 66)", ["1 saatte kaç km gider?", "Bulduğunu 5 ile çarp."], "1'e İnme", birim="km", svg=SV["yol"]),
  N("90 metrelik geminin maketi 45 cm. Geminin direği gerçekte 30 metre. Maketteki direk kaç cm olur?", 15, "Makette 1 cm, gerçekte kaç metre?", "90 ÷ 45 = 2: Makette 1 cm, gerçekte 2 metre. 30 ÷ 2 = 15 cm. (s. 63)", ["90 metre 45 cm olmuş. 1 cm'ye kaç metre düşer?", "30 metrede bundan kaç tane var?"], "Ölçek", birim="cm"),
  S("4 kg un 100 TL. Deniz, 6 kg un için “102 TL” dedi. Nerede hata yaptı?", ["100'ü 2 ile çarptı.", "Kilolar 2 arttı diye paraya da 2 ekledi.", "Kiloları ters yazdı."], 1, "100'den 102'ye nasıl gidildiğine bak.", "Doğru orantıda aynı sayı eklenmez. 1 kg 25 TL, 6 kg 150 TL'dir. (s. 66)", "Kat Bulma"),
  N("6 : 8 = 15 : ? orantısında soru işareti yerine hangi sayı gelir?", 20, "Hangi iki sayının çarpımını hemen bulabilirsin?", "8 · 15 = 120 ve 120 ÷ 6 = 20. (s. 66)", ["Ortadaki iki sayıyı çarp.", "6'yı kaçla çarparsan aynı sonuç çıkar?"], "İçler-Dışlar Çarpımı"),
  N("Defne ile Ege 48 çıkartmayı 3 : 5 oranında paylaştı. Defne kaç çıkartma aldı?", 18, "Kaç eş parça var, Defne kaçını alıyor?", "3 + 5 = 8 parça, 48 ÷ 8 = 6. Defne 3 · 6 = 18 çıkartma aldı. (s. 68)", ["Önce bir parçada kaç çıkartma olduğunu bul.", "İlk söylenen Defne: oranın ilk sayısı onun."], "Oranla Paylaştırma"),
  S("3 saatte 84 km giden bisikletli, 5 saatte kaç km gider? Hangi orantı doğru kurulmuştur?", ["3 : 84 = ? : 5", "3 : 5 = ? : 84", "3 : 84 = 5 : ?"], 2, "Eşitliğin iki yanında da saat ve km aynı sırada mı?", "3 saatin eşi 84 km, 5 saatin eşi soru işareti. Bu yüzden 3 : 84 = 5 : ? olur. (s. 66)", "Önce Tabloya Yaz"),
  N("1 metrekareye 36 kasımpatı dikiliyor. 2,5 metrekareye kaç kasımpatı dikilir?", 90, "Alan 1'den 2,5'e çıktı.", "36 · 2,5 = 90 kasımpatı. (s. 72)", ["2 metrekareye kaç kasımpatı dikilir?", "Yarım metrekareye kaç kasımpatı dikilir? Onu da ekle."], "Kat Bulma"),
  S("Hangi problem doğru orantı problemi değildir?", ["2 paket un 60 TL ise 5 paket kaç TL?", "3 işçi duvarı 8 günde örerse 6 işçi kaç günde örer?", "4 saatte 20 oyuncak yapılırsa 9 saatte kaç oyuncak yapılır?"], 1, "Her şıkta ilk niceliği büyüt. İkincisi de büyüyor mu?", "İşçi 2 katına çıkınca süre yarıya iner: ters orantı. Ötekiler doğru orantıdır. (s. 61, 66)", "Önce Tabloya Yaz"),
 ]}
KONU["u6k7"] = {"giris": "Sınavda %75 başarı, mağazada %15 indirim… Yüzde her yerde. Yüzde problemi de bir orantı problemidir: Bütünün yanına 100 yazarız, gerisini biliyorsun.",
 "kavramlar": [
  KV("Bütün, %100", "Yüzde, bütün 100 eş parça olsaydı kaç parça alacağımızı söyler. Bu yüzden bütün, her zaman %100'e karşılık gelir.", "Nur soruların %75'ini doğru yapmış, bu 9 soruymuş. 9'un yanına 75, soruların hepsinin yanına 100 yazarız. (s. 64)", "Bütünün yanına 100",
     S("40 kişilik sınıfın %30'u gözlüklü. %100'ün yanına hangi sayı yazılır?", ["30", "12", "40"], 2, "Sınıfta toplam kaç kişi var?", "Bütün, sınıftaki 40 kişidir. (s. 64)")),
  KV("Parçayı Bulma", "Bütün belli, parça soruluyorsa önce %1'i ya da %10'u bul. Sonra istenen yüzdeye çık.", "200'ün %10'u 20'dir. %30'u bunun 3 katı: 60. (s. 67)", "Önce %10, sonra çarp",
     N("80 sayısının %20'si kaçtır?", 16, "%20'ye hangi kolay yüzdeden çıkabilirsin?", "%10'u 8, %20'si 8 · 2 = 16. (s. 67)", ["80'i 10'a böl.", "%20, %10'un kaç katı?"])),
  KV("Bütünü Bulma", "Parça ve yüzdesi belli, bütün soruluyorsa önce kolay bir yüzdeye in. Sonra %100'e çık.", "%75'i 9 olan sayıyı arayalım. 3'e bölersek %25'i 3 olur. 4 ile çarparsak %100'ü 12 olur. (s. 64)", "İn, sonra %100'e çık",
     N("Bir sayının %20'si 6'dır. Bu sayı kaçtır?", 30, "%20'den %100'e nasıl çıkarsın?", "%100, %20'nin 5 katı. 6 · 5 = 30. (s. 64)", ["%100'ün içinde kaç tane %20 var?", "6'yı da aynı sayıyla çarp."]),
     CZ("Bütünü bul", "Bir otoparkın %60'ı dolu, bu 90 araba. Otopark kaç arabalık?", [("Kolay bir yüzdeye in: 6'ya böl.", "%10 → 90 ÷ 6 = 15"), ("%100'e çık: 10 ile çarp.", "15 · 10 = 150")], "Otopark 150 arabalıktır.")),
  KV("Yüzde Kaçı?", "Parça ve bütün belli, yüzde soruluyorsa parçayı bütüne böl ve 100 ile çarp.", "80 ton suyun 28 tonu arıtılmış. 28 ÷ 80 = 0,35 ve 0,35 · 100 = 35. Suyun %35'i arıtılmış. (s. 65)", "Parça ÷ bütün × 100",
     N("20 atışın 13'ü isabet etti. Atışların yüzde kaçı isabet etti?", 65, "20 atış 100 atış olsaydı 13 kaç olurdu?", "20 · 5 = 100 ve 13 · 5 = 65: %65. (s. 65)", ["20'yi kaçla çarparsan 100 olur?", "13'ü de aynı sayıyla çarp."])),
  KV("İndirimli Fiyat", "Önce indirim tutarını bul. Sonra bu tutarı eski fiyattan çıkar.", "24 000 TL'lik bilgisayarda %15 indirim: %10'u 2400, %5'i 1200, toplam 3600 TL. 24 000 − 3600 = 20 400 TL. (s. 67)", "Bul, sonra çıkar",
     N("400 TL'lik montta %10 indirim var. İndirimli fiyatı kaç TL'dir?", 360, "Bulduğun tutar indirim mi, yeni fiyat mı?", "400'ün %10'u 40. 400 − 40 = 360 TL. (s. 67)", ["400'ün %10'unu bul.", "Bu tutar indirim. Fiyat artar mı, azalır mı? Buna göre bitir."], birim="TL")),
  KV("Kalan Yüzdeden Git", "İndirim yüzdesini %100'den çıkarırsan ödenecek yüzdeyi bulursun. Eski fiyatın bu yüzdesi, indirimli fiyattır.", "%15 indirimde %100 − %15 = %85 öderiz. 24 000 TL'nin %85'i 20 400 TL'dir. (s. 67)", "Kalan yüzdeyi öde",
     S("Üründe %30 indirim var. Eski fiyatın yüzde kaçını öderiz?", ["%130", "%70", "%30"], 1, "Bütün %100'dü. İndirim bundan ne kadar götürdü?", "%100 − %30 = %70. (s. 67)")),
  KV("Zam", "Zamda fiyat artar. Önce zam tutarını bul, sonra eski fiyata ekle.", "24 000 TL'lik bilgisayara %15 zam gelirse 3600 TL eklenir: 27 600 TL. Bu, eski fiyatın %115'idir. (s. 67)", "Bul, sonra ekle",
     N("200 TL'lik ayakkabıya %20 zam geldi. Yeni fiyatı kaç TL'dir?", 240, "Fiyat artacak mı, azalacak mı?", "200'ün %20'si 40. 200 + 40 = 240 TL. (s. 67)", ["200'ün %20'sini bul.", "Bu tutar zam. Fiyat artar mı, azalır mı? Buna göre bitir."], birim="TL")),
 ],
 "akildaKalsin": ["Yüzde problemlerinde bütün %100'e karşılık gelir.", "Parçayı bulmak için önce %10'u ya da %1'i bul.", "Bütünü bulmak için kolay bir yüzdeye in, sonra %100'e çık.", "Yüzde kaçı sorusunda parçayı bütüne böl, 100 ile çarp.", "İndirimde bulduğun tutarı eski fiyattan çıkar.", "Zamda bulduğun tutarı eski fiyata ekle."],
 "sorular": [
  N("Elif kitabın %40'ını okudu, bu 60 sayfa. Kitabın tamamı kaç sayfadır?", 150, "40'tan 100'e tek adımda çıkmak zor. Önce hangi kolay yüzdeye inebilirsin?", "%20'si 30 sayfa, %100'ü 30 · 5 = 150 sayfa. (s. 64)", ["%40'ı 2'ye bölersen %20 olur. 60'ı da 2'ye böl.", "%20'den %100'e 5 ile çarparak çık."], "Bütünü Bulma", birim="sayfa", svg=SV["yuz40"]),
  N("Bir tesise gelen 50 ton suyun 12 tonu arıtıldı. Suyun yüzde kaçı arıtıldı?", 24, "50 ton yerine 100 ton su gelseydi kaç tonu arıtılırdı?", "50 · 2 = 100 ve 12 · 2 = 24: %24. (s. 65)", ["50'yi kaçla çarparsan 100 olur?", "12'yi de aynı sayıyla çarp."], "Yüzde Kaçı?"),
  S("500 TL'lik çantada %20 indirim var. Can “Yeni fiyat 100 TL.” dedi. Nerede hata yaptı?", ["İndirim tutarını yeni fiyat sandı.", "İndirimi eski fiyata ekledi.", "%20'yi yanlış hesapladı."], 0, "500'ün %20'sini bul. Bu sayı neyi anlatıyor?", "500'ün %20'si 100 TL; bu, indirim tutarıdır. Yeni fiyat 500 − 100 = 400 TL. (s. 67)", "İndirimli Fiyat"),
  N("250 TL'lik oyunda %30 indirim var. Kasada kaç TL ödenir?", 175, "Fiyatın yüzde kaçı ödenecek?", "%70'i ödenir. %10'u 25, %70'i 25 · 7 = 175 TL. (s. 67)", ["%100'den %30'u çıkar.", "250'nin %10'unu bul. Ödenecek yüzde bunun kaç katı?"], "Kalan Yüzdeden Git", birim="TL"),
  S("Hangi soruda bütünü arıyoruz?", ["80'in %25'i kaçtır?", "%25'i 80 olan sayı kaçtır?", "80'in yüzde kaçı 20'dir?"], 1, "Her soruda %100'ün yanına yazılacak sayı belli mi?", "%25'i 80 ise 80 parçadır, %100'ü bilmiyoruz. (s. 64)", "Bütün, %100"),
  N("600 kişilik salonun %45'i dolu. Salonda kaç kişi var?", 270, "%45'i hesabı kolay iki yüzdeye ayırabilir misin?", "%10'u 60. %40'ı 240, %5'i 30. 240 + 30 = 270 kişi. (s. 67)", ["600'ün %10'u kaç? %40'ı bunun kaç katı?", "Geriye %5 kaldı. Bu, %10'un ne kadarı?"], "Parçayı Bulma", birim="kişi"),
  N("80 TL'lik bilete %25 zam geldi. Bilet şimdi kaç TL?", 100, "%25, bütünün dörtte biridir.", "80 ÷ 4 = 20 TL zam. 80 + 20 = 100 TL. (s. 67)", ["80'in dörtte birini bul.", "Bu tutar zam. Yeni fiyatı bulmak için ne yaparsın?"], "Zam", birim="TL"),
  S("Aynı top A mağazasında 400 TL ve %25 indirimli, B mağazasında indirimsiz 320 TL. Hangisi doğrudur?", ["B daha ucuz, çünkü 320 TL daha küçük bir sayı.", "İkisi aynı fiyat.", "A daha ucuz, çünkü 300 TL oluyor."], 2, "Önce A mağazasında ödenecek parayı hesapla.", "400'ün %25'i 100. A'da 300 TL ödenir, B'de 320 TL. (s. 67)", "İndirimli Fiyat"),
 ]}

BIN = lambda x: re.sub(r"(?<!\d)(\d{1,3}) (\d{3})(?!\d)", "\\1\u00a0\\2", x) if isinstance(x, str) else [BIN(y) for y in x] if isinstance(x, list) else {a: b if a == "svg" else BIN(b) for a, b in x.items()} if isinstance(x, dict) else x   # "24 000" satır sonunda bölünmesin, tek sayı okunsun

D = json.load(open(f"{K}/public/mat2/ders.json", encoding="utf-8")); KB = {k["id"]: (u["ad"], k) for u in D["uniteler"] for k in u["konular"]}
for k, v in KONU.items():
    u, m = KB[k]
    for i, x in enumerate(v["kavramlar"]): x["renk"] = RENK[i]; x["svg"] = KART[x["ad"]]
    kv = [{a_: x[a_] for a_ in ("ad", "renk", "svg", "aciklama", "ek", "akilda", "cozum", "soru") if a_ in x} for x in v["kavramlar"]]
    ad = {x["ad"] for x in kv}; assert all(q["kavram"] in ad for q in v["sorular"]) and len(v["sorular"]) == 8 and len({q["soru"] for q in v["sorular"]}) == 8, k
    assert ad == {q["kavram"] for q in v["sorular"]}, (k, ad - {q["kavram"] for q in v["sorular"]})
    d_ = {"id": k, "unite": u, "baslik": m["baslik"], "sayfalar": m["sayfalar"], "giris": v["giris"], "kavramlar": kv, "akildaKalsin": v["akildaKalsin"], "sorular": v["sorular"], "isinma": False, "eskiKonu": False}; d_ = BIN(d_)
    open(f"{K}/public/mat2/konular/{k}.json", "w", encoding="utf-8").write(json.dumps(d_, ensure_ascii=False, indent=1) + "\n")
    s = [q["dogru"] for q in [x["soru"] for x in kv] + v["sorular"] if "dogru" in q]; print(k, "kavram", len(kv), "| Test", len(v["sorular"]), "| tuş takımı", sum("cevap" in q for q in v["sorular"]), "| doğru şık yeri", [s.count(i) for i in range(3)])
for y, ks in (("izle", ["u6k1", "u6k3", "u6k5", "u6k7"]), ("hizli", ["u6k2", "u6k4", "u6k6"])):
    if subprocess.run([sys.executable, "-I", f"{K}/araclar/{y}/uret.py", "mat2", *ks]).returncode: sys.exit(1)
