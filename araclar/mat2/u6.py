"""Matematik 2. dönem 6. tema konu dosyaları, 1. parça (u6k1–u6k4; 27 Aralık 2026).
Kullanım: python3 -I araclar/mat2/u6.py  → public/mat2/konular/u6k*.json; ardından kendiliğinden izle/uret.py (u6k1, u6k3) ve hizli/uret.py (u6k2, u6k4) çalışır.
Konu JSON'unu elle düzenleme; burada düzelt. Kitap: s. 38–56. Kitaptaki sayılar kullanılınca sayfa yazılı, öteki örnekler bizimdir (cevap anahtarı PDF'te yok).
Yazım: oran "3 : 2" ya da "3/2" (sesli "3 bölü 2"); kesir belirten yerde [[3/2]] (sesli "2'de 3")."""
import json, os, runpy, subprocess, sys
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

D = json.load(open(f"{K}/public/mat2/ders.json", encoding="utf-8")); KB = {k["id"]: (u["ad"], k) for u in D["uniteler"] for k in u["konular"]}
for k, v in KONU.items():
    u, m = KB[k]
    for i, x in enumerate(v["kavramlar"]): x["renk"] = RENK[i]; x["svg"] = KART[x["ad"]]
    kv = [{a_: x[a_] for a_ in ("ad", "renk", "svg", "aciklama", "ek", "akilda", "cozum", "soru") if a_ in x} for x in v["kavramlar"]]
    ad = {x["ad"] for x in kv}; assert all(q["kavram"] in ad for q in v["sorular"]) and len(v["sorular"]) == 8 and len({q["soru"] for q in v["sorular"]}) == 8, k
    assert ad == {q["kavram"] for q in v["sorular"]}, (k, ad - {q["kavram"] for q in v["sorular"]})
    d_ = {"id": k, "unite": u, "baslik": m["baslik"], "sayfalar": m["sayfalar"], "giris": v["giris"], "kavramlar": kv, "akildaKalsin": v["akildaKalsin"], "sorular": v["sorular"], "isinma": False, "eskiKonu": False}
    open(f"{K}/public/mat2/konular/{k}.json", "w", encoding="utf-8").write(json.dumps(d_, ensure_ascii=False, indent=1) + "\n")
    s = [q["dogru"] for q in [x["soru"] for x in kv] + v["sorular"] if "dogru" in q]; print(k, "kavram", len(kv), "| Test", len(v["sorular"]), "| tuş takımı", sum("cevap" in q for q in v["sorular"]), "| doğru şık yeri", [s.count(i) for i in range(3)])
for y, ks in (("izle", ["u6k1", "u6k3"]), ("hizli", ["u6k2", "u6k4"])):
    if subprocess.run([sys.executable, "-I", f"{K}/araclar/{y}/uret.py", "mat2", *ks]).returncode: sys.exit(1)
