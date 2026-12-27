# Matematik 2. dönem u6k5 — Orantı: Doğru, Ters, Orantısız · İzle verisi (kitap s. 57–61, 71)
# Kitaptan: 3 bilet 150 TL (s. 57), ürün ve tutar tablosu 4–24, 8–48 (s. 58), ofis kirası 24 000 TL ve musluk tablosu 5–12, 10–6 (s. 59), Yusuf ile Merve'nin yaşları (s. 71).
# Kitap dışı: tabloların üçüncü satırları (12–72, 15–4) ve soru örnekleri.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_oran.py")).items() if not k.startswith("__")})
kisi = lambda x, y, r=MAV: f"<circle cx='{x}' cy='{y - 9}' r='6.5' fill='#ffd7b0' stroke='{KOYU}' stroke-width='1.2'/><path d='M{x - 8},{y + 14} v-8 a8,8 0 0 1 16,0 v8 Z' fill='{r}' stroke='{KOYU}' stroke-width='1.2'/>"
def tablo(x, y, w, h, bas, satir, s=19, rk=(MAV, TUR)):
    return "".join(hucre(x + j * w, y, w, 28, t, rk[j], "#303c6b", 15) for j, t in enumerate(bas)) + "".join(hucre(x + j * w, y + 28 + i * h, w, h, t, ACIK, "#26315a", s) for i, r in enumerate(satir) for j, t in enumerate(r))

# 1. bölüm: orantı ve doğru orantı (1 bilet = 50 TL = 23 birim)
def bilet(id_, y, n, cls=""): return grup(id_, dizi(kisi, n, 34, y, 22) + serit(176, y - 13, n * 23, 26, TUR) + yazi(None, 176 + n * 23 + 8, y + 6, f"{n * 50} TL", ACIK, 17, "", "start"), cls)
S1 = svg("Tiyatroya giden kişi sayısı ve ödenen para", bilet("r-3", 56, 3) + bilet("r-6", 126, 6, "iz-gizli")
         + grup("o-2", yazi(None, 66, 96, "× 2", KIR, 19) + yazi(None, 220, 96, "× 2", KIR, 19), "iz-gizli")
         + yazi("e-or", 200, 188, "3 : 150 = 6 : 300", SARI, 27, "iz-gizli") + yazi("e-ad", 176, 224, "orantı", ACIK, 21, "iz-gizli") + yazi("e-do", 176, 258, "doğru orantı", YES, 21, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + "".join(tikla(i, x, 84, 112, 100, tablo(x, 84, 56, 36, ("ekmek", "TL"), (("2", "20"), ("4", b)))) for i, x, b in (("q-a", 14, "30"), ("q-b", 144, "40"), ("q-c", 274, "22"))) + "</g>"
         + kay("y-p1", *PB, 340, 236, 372, 250) + kay("y-p2", 340, 236, *PB, 372, 250) + pisi(*PB))
B1 = {"baslik": "Tiyatroya kaç kişi?", "sahne": S1, "adimlar": [
    ad("Üç arkadaş tiyatro biletleri için yüz elli lira ödedi.", vurgu=["r-3"]),
    ad("Altı kişi gitseydi? Kişi iki katına çıkar, para da iki katına çıkar: üç yüz lira.", ac=["r-6", "o-2"], vurgu=["o-2"]),
    ad("Üç bölü yüz elli ile altı bölü üç yüz eşittir. İki oranın eşitliğine orantı denir.", ac=["e-or", "e-ad"], vurgu=["e-or"], yol=["y-p1"]),
    ad("Burada kişi sayısı da para da aynı yönde ve aynı oranda değişti. Bu bir doğru orantıdır.", ac=["e-do"], vurgu=["e-do"]),
    ad("Akılda kalsın: Doğru orantıda biri kaç katına çıkarsa, öteki de o kadar katına çıkar.", vurgu=["o-2"]),
    ad("Şimdi sıra sende. Üç fırının fiyat tablosuna bak.", kapa=["r-3", "r-6", "o-2", "e-or", "e-ad", "e-do"], ac=["soruOrn"], yol=["y-p2"]),
  ], "ozet": [1, 2, 4], "sor": {"soru": "Ekmek ile para hangi tabloda doğru orantılı? Dokun.", "hedef": "q-b", "ad": "4 ekmeğin 40 TL olduğu tablo", "ipucu": "“Altı kişi gitseydi” diye başlayan cümleyi hatırla."}}

# 2. bölüm: ters orantı (24 000 TL = 288 birim; şeridin boyu hep aynı)
def kira(id_, y, n, t, cls=""): return tikla(id_, 34, y - 16, 306, 46, serit(40, y, 288, 26, "#3a4a86", n, 3) + serit(40, y, 288 / n, 26, TUR, 1, 3) + yazi(None, 40, y - 5, t, ACIK, 15, "", "start"), cls)
S2 = svg("Ofis kirasının 1, 2 ve 3 avukat arasında paylaşılması", kira("k-1", 36, 1, "1 kişi: 24 000 TL") + kira("k-2", 92, 2, "2 kişi: kişi başı 12 000 TL", "iz-gizli") + kira("k-3", 148, 3, "3 kişi: kişi başı 8 000 TL", "iz-gizli")
         + yazi("e-carp", 200, 206, "1 · 24 000 = 2 · 12 000 = 3 · 8 000", SARI, 18, "iz-gizli") + yazi("e-ad", 176, 244, "ters orantı", ACIK, 22, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + dizi(kisi, 4, 90, 82, 60) + serit(40, 120, 288, 34, "#3a4a86", 4, 3) + serit(40, 120, 72, 34, TUR, 1, 3) + yazi(None, 76, 144, "?", KOYU, 24) + yazi(None, 184, 184, "toplam kira: 24 000 TL", ACIK, 18) + "</g>" + pisi(*PB))
B2 = {"baslik": "Ofis kalabalıklaşıyor", "sahne": S2, "adimlar": [
    ad("Bir avukat, ofisi için ayda yirmi dört bin lira kira ödüyor.", vurgu=["k-1"]),
    ad("İkinci avukat geldi, kirayı paylaştılar. Kişi iki katına çıktı, kişi başı kira yarıya indi: on iki bin.", ac=["k-2"], vurgu=["k-2"]),
    ad("Üç kişi olunca kişi başı sekiz bin lira düşer. Kişi arttıkça pay küçülüyor.", ac=["k-3"], vurgu=["k-3"]),
    ad("Kişi sayısı ile kişi başı kirayı çarpalım. Sonuç hep yirmi dört bin!", ac=["e-carp"], vurgu=["e-carp"]),
    ad("Akılda kalsın: Biri artarken öteki azalıyor ve çarpım hep aynıysa, bu ters orantıdır.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Ofise dördüncü avukat da geliyor.", kapa=["k-1", "k-2", "k-3", "e-carp", "e-ad"], ac=["soruOrn"]),
  ], "ozet": [1, 2, 4], "ara": {"sonra": 2, "soru": "Kişi başı en az kira hangi satırda? Dokun.", "hedef": "k-3", "dokun": ["k-1", "k-2", "k-3"]},
  "sor": {"soru": "4 kişi olunca kişi başı kira kaç lira olur?", "secenekler": ["32 000 lira", "6 000 lira"], "dogru": 1, "ipucu": "Kişi arttıkça paya ne olduğunu hatırla."}}

# 3. bölüm: tabloda sınama
W3, H3 = 54, 34
son = lambda id_, x, bas, t: grup(id_, hucre(x, 44, 50, 28, bas, SARI, "#303c6b", 12) + "".join(hucre(x, 72 + i * H3, 50, H3, t, SARI, "#26315a", 19) for i in range(3)), "iz-gizli")
S3 = svg("Ürün ve para tablosu ile musluk hızı ve süre tablosu", tikla("t-a", 24, 40, 108, 138, tablo(24, 44, W3, H3, ("ürün", "TL"), (("4", "24"), ("8", "48"), ("12", "72")))) + tikla("t-b", 214, 40, 108, 138, tablo(214, 44, W3, H3, ("hız", "saat"), (("5", "12"), ("10", "6"), ("15", "4"))))
         + son("s-a", 132, "bölüm", "6") + son("s-b", 322, "çarpım", "60")
         + yazi("e-a1", 103, 206, "bölüm hep 6", SARI, 18, "iz-gizli") + yazi("e-a2", 103, 234, "doğru orantı", YES, 20, "iz-gizli") + yazi("e-b1", 293, 206, "çarpım hep 60", SARI, 18, "iz-gizli") + yazi("e-b2", 283, 234, "ters orantı", KIR, 20, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + tablo(114, 60, 76, 40, ("işçi", "gün"), (("2", "30"), ("3", "20"), ("6", "10")), 22) + "</g>" + pisi(*PB))
B3 = {"baslik": "Tabloyu sına", "sahne": S3, "adimlar": [
    ad("İki tablomuz var. Solda ürün sayısı ve para. Sağda musluğun hızı ve havuzun dolma süresi.", vurgu=["t-a", "t-b"]),
    ad("Solda parayı ürün sayısına bölelim. Her satırda altı çıkıyor.", ac=["s-a", "e-a1"], vurgu=["s-a"]),
    ad("Bölüm hep aynı. Demek ki ürün sayısı ile para doğru orantılı.", ac=["e-a2"], vurgu=["e-a2"]),
    ad("Sağda bölüm değişiyor. O zaman iki sayıyı çarpalım. Her satırda altmış çıkıyor.", ac=["s-b", "e-b1"], vurgu=["s-b"]),
    ad("Çarpım hep aynı. Musluk hızlanınca süre kısalıyor. Bu ters orantı.", ac=["e-b2"], vurgu=["e-b2"]),
    ad("Akılda kalsın: Tabloda önce böl. Bölüm değişiyorsa bir de çarp.", vurgu=["s-a", "s-b"]),
    ad("Şimdi sıra sende. Bu tabloda işçi sayısı ve işin bitme süresi var.", kapa=["t-a", "t-b", "s-a", "s-b", "e-a1", "e-a2", "e-b1", "e-b2"], ac=["soruOrn"]),
  ], "ozet": [1, 3, 5], "ara": {"sonra": 4, "soru": "Sayılarından biri büyürken öteki küçülen tabloya dokun.", "hedef": "t-b", "dokun": ["t-a", "t-b"], "gizle": ["s-a", "s-b"]},
  "sor": {"soru": "Bu tabloda nasıl bir ilişki var?", "secenekler": ["Ters orantı", "Doğru orantı"], "dogru": 0, "ipucu": "İki tabloyu sınarken yaptığımız iki işlemi burada da dene."}}

# 4. bölüm: orantılı değil (1 yaş = 11 birim)
yas = lambda id_, y, a, b, cls="": grup(id_, serit(40, y, a * 11, 22, MAV, 1, 3) + yazi(None, 40 + a * 11 + 8, y + 17, f"Yusuf {a}", ACIK, 16, "", "start") + serit(40, y + 27, b * 11, 22, TUR, 1, 3) + yazi(None, 40 + b * 11 + 8, y + 44, f"Merve {b}", ACIK, 16, "", "start"), cls)
def soruk(id_, x, a, b, c, d): return tikla(id_, x, 74, 114, 124, f"<rect x='{x}' y='74' width='114' height='124' rx='12' fill='#3a4a86'/>" + yazi(None, x + 57, 104, a, MAV, 17) + yazi(None, x + 57, 126, b, TUR, 17) + f"<path d='M{x + 14},138 h86' stroke='{SOLUK}' stroke-width='1.6'/>" + yazi(None, x + 57, 162, c, MAV, 17) + yazi(None, x + 57, 184, d, TUR, 17))
S4 = svg("Yusuf ile Merve yaş şeritleri", yas("p-1", 34, 5, 10) + yazi("e-k1", 310, 64, "2 katı", SARI, 20, "iz-gizli") + yazi("t-yil", 40, 122, "10 yıl sonra", SOLUK, 16, "iz-gizli", "start") + yas("p-2", 132, 15, 20, "iz-gizli")
         + yazi("e-k2", 176, 214, "15'in 2 katı 20 değil", KIR, 20, "iz-gizli") + yazi("e-ad", 176, 252, "orantılı değil", ACIK, 21, "iz-gizli")
         + "<g id='soruOrn' class='iz-gizli'>" + soruk("q-a", 14, "3 kalem", "30 TL", "6 kalem", "60 TL") + soruk("q-b", 143, "2 saat", "10 km", "4 saat", "20 km") + soruk("q-c", 272, "4 yaş", "102 cm", "8 yaş", "128 cm") + "</g>" + pisi(*PB))
B4 = {"baslik": "On yıl sonra", "sahne": S4, "adimlar": [
    ad("Yusuf beş, Merve on yaşında. Merve'nin yaşı, Yusuf'un yaşının iki katı.", ac=["e-k1"], vurgu=["p-1"]),
    ad("On yıl geçti. Yusuf on beş, Merve yirmi yaşında. İkisinin de yaşı arttı.", ac=["t-yil", "p-2"], vurgu=["p-2"]),
    ad("Ama yirmi, on beşin iki katı değil! Kat değişti.", ac=["e-k2"], vurgu=["e-k2"]),
    ad("Yaşları çarpsak o da değişir. Demek ki bu iki yaş orantılı değil.", ac=["e-ad"], vurgu=["e-ad"]),
    ad("Akılda kalsın: Birlikte artmak yetmez. Bölüm ya da çarpım hep aynı kalmalı.", vurgu=["e-ad"]),
    ad("Şimdi sıra sende. Üç kartta ikişer satır var. Üstten alta nasıl değiştiklerine bak.", kapa=["p-1", "e-k1", "t-yil", "p-2", "e-k2", "e-ad"], ac=["soruOrn"]),
  ], "ozet": [0, 2, 4], "sor": {"soru": "Orantılı olmayan karta dokun.", "hedef": "q-c", "ad": "yaş ve boy kartı", "ipucu": "“Ama” diye başlayan cümlede neye baktığımızı hatırla."}}
IZLE = {"baslik": "Pisi sınıyor: orantı var mı?",
        "hap": [{"i": 2, "c": "Doğru orantıda {bölüm|çarpım} hep aynıdır."}, {"i": 3, "c": "Ters orantıda biri artarken öteki {azalır|artar}."}],
        "bolumler": [B1, B2, B3, B4],
        "kartlar": {"Orantı": {"bolum": 0, "kadar": 3, "vurgu": ["e-or"], "klip": [0, 3]},
                    "Doğru Orantı": {"bolum": 0, "kadar": 4, "vurgu": ["o-2"], "klip": [1, 5]},
                    "Aynı Yönlü mü, Zıt Yönlü mü?": {"bolum": 1, "kadar": 3, "vurgu": ["k-3"], "klip": [0, 3]},
                    "Ters Orantı": {"bolum": 1, "kadar": 5, "vurgu": ["e-carp"], "klip": [1, 5]},
                    "Tablodan Tanı": {"bolum": 2, "kadar": 5, "vurgu": ["s-a", "s-b"], "klip": [1, 6]},
                    "Orantılı Değil": {"bolum": 3, "kadar": 4, "vurgu": ["e-k2"], "klip": [0, 5]}}}
