import re
"""Yazılıya Hazırlık veri üretici ve doğrulayıcı (bütün dersler için ortak).
Kullanım: araclar/yazili/<kod>_<id>.py dosyası Y = Yazili("fen1", "d1y1", ...) ile başlar, kazanım, formül,
MEB sorusu (ikizleriyle), Kuark'ın hatası ve prova yazılılarını ekler, en sonda Y.yaz() çağırır.
Çıktı: public/<kod>/yazili/<id>.json. JSON elle düzenlenmez; betik düzenlenip yeniden çalıştırılır.

Madde (bir sorunun a, b, c… kısmı):
  {"harf", "soru", "formul"?, "iskele"? (Sınav Provası soru biçimi: secim/dy/dytablo/bosluk/eslestir/kisa),
   "cevap"? (örnek cevap), "anahtarlar"? [{"ad", "k": [kök…]} | {"ad", "sira": [[kök…], [kök…], …]}], "puan"? (prova)}
  - iskele + cevap: önce iskele (seçmeli/eşleştirme…) sonra yazma; yalnız iskele: madde iskeleyle puanlanır.
  - Anahtar kökleri Türkçe karakterli yazılır; motor karşılaştırırken harfleri sadeleştirir (ı→i, ş→s…).
"""
import json, os, re, unicodedata

KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ISKELE_TUR = {"secim", "dy", "dytablo", "bosluk", "eslestir", "kisa", "grupla", "doldur"}


def sade(s):
    # sayı yazımı (Matematik): gerçek eksi/tire → "-", eksiden sonraki ve bölü çevresindeki boşluk atılır (motordaki yzSade ile aynı)
    # kıvrık kesme → düz kesme; rakam arasındaki nokta → virgül (0.5 = 0,5)
    s = re.sub(r"(\d)\.(?=\d)", r"\1,", re.sub("[’‘´`]", "'", str(s)))
    s = re.sub(r"\s*/\s*", "/", re.sub(r"-\s+(?=\d)", "-", str(s).replace("−", "-").replace("–", "-")))
    s = s.replace("I", "ı").replace("İ", "i").lower()
    s = s.translate(str.maketrans("ıçğöşüâîû", "icgosuaiu"))
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def kok_bul(t, x, i=0):
    """Kökün sade metindeki yeri (-1 yok). "#" ile başlayan kök sayı sınırı ister: "#20" 200'de, "#2" 2,5'te bulunmaz (motordaki yzKok ile aynı)."""
    x = sade(x)
    if x.startswith("^"):   # "^arı": yalnız kelime başında ("onların" içinde bulunmaz)
        y = t.find(x[1:], i)
        while y > 0 and t[y - 1].isalnum(): y = t.find(x[1:], y + 1)
        return y
    if not x.startswith("#"): return t.find(x, i)
    x = x[1:]; rk = lambda j: 0 <= j < len(t) and t[j] in "0123456789"
    y = t.find(x, i)
    while y >= 0:
        s = y + len(x)
        once = x[0] in "0123456789" and (rk(y - 1) or (y > 0 and t[y - 1] == "," and rk(y - 2)))
        if not once and not rk(s) and not (s < len(t) and t[s] == "," and rk(s + 1)): return y
        y = t.find(x, y + 1)
    return -1


def sira_tamam(metin, sira):
    """Sıra anahtarı: her öğe (alternatif kökler) bir öncekinden SONRA geçmeli (açgözlü arama; motordaki yzSira ile aynı)."""
    t, i = sade(metin), 0
    for alt in sira:
        yer = [kok_bul(t, x, i) for x in alt]; yer = [y for y in yer if y >= 0]
        if not yer: return False
        i = min(yer) + 1
    return True


def parca_ok(p, metin):
    """Basamak 2 parça kontrolü (motordaki yzParcaOk ile aynı)."""
    t = sade(metin).strip()
    if not t: return False
    if p.get("serbest"): return len(t) >= 3
    if p.get("hepsi"): return all(any(kok_bul(t, x) >= 0 for x in g) for g in p["hepsi"])
    if p.get("sira"): return sira_tamam(metin, p["sira"])
    return any(kok_bul(t, x) >= 0 for x in p.get("k", []))


def anahtar_var(a, metin):
    return sira_tamam(metin, a["sira"]) if a.get("sira") else any(kok_bul(sade(metin), x) >= 0 for x in a.get("k", []))


# Hızlı Tekrar mini oyunları (kazanım.hizli.oyun)
def BOS(c, n=None): return {"t": "bosluk", "c": c, **({"n": n} if n else {})}
def DY(s, d, n): return {"t": "dy", "s": s, "d": d, "n": n}
def SINAV(s, n, *o): return {"t": "sinav", "s": s, "n": n, "o": list(o)}
def SIRALA(s, *o): return {"t": "sira", "s": s, "o": list(o)}


class Yazili:
    def __init__(self, kod, id, **ust):
        """ust: baslik, ders, senaryo, sure, tarih, dagilim, giris, kapsamDisi, puanNotu, kaynakNotu, mebToplam, mebHaric; isteğe bağlı
        soruBaslik/soruEtiket/soruGiris (MEB dışı soru seti, ör. öğretmenin çalışma kâğıdı), kazanimAd ("konu"),
        ikizsiz=True (yalnız verilen sorular: "Benzerini çöz" yok)."""
        self.kod, self.id = kod, id
        self.d = {"id": id, **ust, "kazanimlar": [], "formuller": [], "mebSorular": [], "kuarkHata": [], "provalar": []}

    def kazanim(self, **k): self.d["kazanimlar"].append(k); return k
    def formul(self, **k): self.d["formuller"].append(k); return k
    def meb(self, **k): self.d["mebSorular"].append(k); return k
    def oturum(self, ad, yalniz, birlikte):
        """Oturum: önce Ela tek başına, sonra birlikte (docs/motor-notlari.md → Oturumlar). Adım metni "tür" ya da "tür:id" (okuma ve kuark'ta id'ler virgülle)."""
        def ad_(x):
            t, _, i = x.partition(":"); return {"t": t, **({"id": i.split(",") if t in ("okuma", "kuark") else i} if i else {})}
        O = self.d.setdefault("oturumlar", []); O.append({"id": f"o{len(O) + 1}", "ad": ad, "yalniz": [ad_(x) for x in yalniz], "birlikte": [ad_(x) for x in birlikte]})
    def _oturumlar(self, h):
        d = self.d; O = d.get("oturumlar")
        if not O: return
        S = {q["id"]: q for q in d["mebSorular"] + d.get("ekSorular", [])}; coz, ht, izl, dol = [], [], [], []
        for o in O:
            for b in ("yalniz", "birlikte"):
                gor = set()
                for s in o[b]:
                    t, i, y = s["t"], s.get("id"), f"oturum {o['id']} {b} {s}"
                    if str(s) in gor: h.append(y + ": iki kez")
                    gor.add(str(s))
                    if t in ("ht", "izle"):   # izle: yalnız animasyon (Ela tek başına); boşlukları "doldur" adımında babasıyla
                        ht.append(i)
                        if i not in self.kodlar: h.append(y + ": konu yok")
                        if t == "izle": izl.append(i)
                    elif t == "doldur":
                        dol.append(i)
                        if i not in izl: h.append(y + ": önce izle")
                    elif t == "hizli":
                        if not any(k.get("hizli") for k in d["kazanimlar"]): h.append(y + ": hizli verisi yok")
                    elif t in ("soru", "tekrar", "ikiz"):
                        if i not in S: h.append(y + ": soru yok"); continue
                        if t == "soru":
                            coz.append(i)
                            if S[i]["kazanim"] not in ht: h.append(y + ": konusu daha önce anlatılmadı")
                        elif i not in coz: h.append(y + ": soru daha önce çözülmedi")
                        if t == "ikiz" and not S[i].get("ikizler"): h.append(y + ": benzeri yok")
                    elif t == "okuma":
                        if b != "birlikte" or any(x not in coz for x in i): h.append(y + ": okunacak soru önce yazılmalı")
                    elif t == "kuark":
                        if not any(k["kazanim"] in (i or self.kodlar) for k in d["kuarkHata"]): h.append(y + ": madde yok")
                    elif t == "prova":
                        if b != "birlikte" or i not in {p["id"] for p in d["provalar"]}: h.append(y + ": prova")
                    elif t not in ("kart", "eksik"): h.append(y + ": tür?")
        if sorted(ht) != sorted(self.kodlar): h.append(f"oturum: konular {sorted(self.kodlar - set(ht))} eksik ya da iki kez")
        if sorted(izl) != sorted(dol): h.append(f"oturum: izle {izl} ile doldur {dol} aynı konular olmalı")
        v = d.get("vakit", []); kal = [i for i in S if coz.count(i) + v.count(i) != 1]
        if kal: h.append(f"oturum: {kal} oturumlarda ya da vakit listesinde tam bir kez olmalı")
        if [i for i in v if S.get(i, {}).get("oncelik") == 3]: h.append("vakit: ★★★ soru vakit listesinde olamaz")
        print("oturum", len(O), "| yalnız adım", [len(o["yalniz"]) for o in O], "| birlikte adım", [len(o["birlikte"]) for o in O], "| vakit kalırsa", v)
    def ek(self, **k):
        """Ek Sorular: ayrı bölüm (menüde kendi adımı, kendi çalışma kâğıdı). Kısa cevap kartlarına, Konu Tekrarı'na ve MEB çalışma kâğıdına girmez. ikiz isteğe bağlı; `bilgi`: soru üstünde robot cümlesi."""
        self.d.setdefault("ekSorular", []).append({"ek": True, **k}); return k
    def kuark(self, **k): self.d["kuarkHata"].append(k); return k
    def prova(self, **k): self.d["provalar"].append(k); return k

    # ---------- doğrulama ----------
    def _iskele(self, q, yer, h):
        t = q.get("tur")
        if t not in ISKELE_TUR: h.append(f"{yer}: iskele türü '{t}'"); return
        if t == "secim":
            s = q.get("secenekler", [])
            if len(s) != 4 or len(set(s)) != 4 or not 0 <= q.get("dogru", -1) < 4: h.append(f"{yer}: secim 4 farklı şık + dogru")
        elif t == "dy":
            if not isinstance(q.get("dogru"), bool) or not q.get("ifade"): h.append(f"{yer}: dy")
        elif t == "dytablo":
            if len(q.get("ifadeler", [])) < 2 or any(not isinstance(x.get("d"), bool) for x in q["ifadeler"]): h.append(f"{yer}: dytablo")
        elif t == "bosluk":
            cs = q.get("cumleler", [])
            if len(cs) < 2 or any(c["c"].count("___") != 1 for c in cs) or len({c["cevap"] for c in cs}) != len(cs): h.append(f"{yer}: bosluk")
            if set(q.get("havuz", [])) & {c["cevap"] for c in cs}: h.append(f"{yer}: havuzda cevap var (cevaplar motorca eklenir)")
        elif t == "eslestir":
            if not 3 <= len(q.get("ciftler", [])) <= 5: h.append(f"{yer}: eslestir 3–5 çift")
        elif t == "kisa":
            if not q.get("yanit"): h.append(f"{yer}: kisa yanit")
        elif t == "grupla":   # kâğıt biçimi: kelimeleri kutulara yerleştir
            uy = [m for b in q.get("kutular", []) for m in b.get("uyeler", [])]
            if len(q.get("kutular", [])) < 2 or len(uy) != len(set(uy)) or (q.get("kelimeler") and sorted(q["kelimeler"]) != sorted(uy)): h.append(f"{yer}: grupla (2+ kutu, tekrarsız üye)")
        elif t == "doldur":   # kâğıt biçimi: cümle içi boşluklar (yazı ya da daire)
            for x in q.get("cumleler", []):
                if x["c"].count("___") != len(x.get("b", [])) or not x.get("b") or any(not b.get("cevap") for b in x["b"]): h.append(f"{yer}: doldur '{x['c'][:30]}' boşluk/cevap")
                for b in x.get("b", []):
                    if b.get("secenekler") and b["cevap"] not in b["secenekler"]: h.append(f"{yer}: doldur seçeneklerde cevap yok")
        if not q.get("aciklama"): h.append(f"{yer}: iskele açıklaması yok")

    def _madde(self, m, yer, h, prova=False):
        if not m.get("soru"): h.append(f"{yer}: soru yok")
        if not m.get("iskele") and not m.get("cevap"): h.append(f"{yer}: ne iskele ne cevap")
        if m.get("iskele"): self._iskele(m["iskele"], yer + " iskele", h)
        if m.get("formul") and m["formul"] not in {f["id"] for f in self.d["formuller"]}: h.append(f"{yer}: formül yok '{m['formul']}'")
        if m.get("cevap"):
            an = m.get("anahtarlar") or []
            if not an: h.append(f"{yer}: anahtar yok")
            for a in an:
                if not a.get("ad") or not (a.get("k") or a.get("sira")): h.append(f"{yer}: anahtar eksik {a}")
                # örnek cevap kendi anahtarlarını karşılamalı (motorun otomatik işaretlemesiyle aynı mantık)
                cv = sade(m["cevap"])
                if a.get("k") and not any(kok_bul(cv, x) >= 0 for x in a["k"]): h.append(f"{yer}: örnek cevap '{a['ad']}' anahtarını karşılamıyor")
                if a.get("sira") and not sira_tamam(cv, a["sira"]): h.append(f"{yer}: örnek cevap sıra anahtarını karşılamıyor")
        if prova and not isinstance(m.get("puan"), int): h.append(f"{yer}: puan yok")
        if m.get("basamak"): self._basamak(m, yer, h)

    def _basamak(self, m, yer, h):
        b, an = m["basamak"], m.get("anahtarlar") or []
        sec = b.get("sec")
        if sec is not None and (len(sec.get("secenekler", [])) != 3 or len(set(sec["secenekler"])) != 3 or sec.get("dogru") != 0 or not sec.get("ipucu") or not sec.get("aciklama")): h.append(f"{yer}: basamak 1 (3 farklı şık, dogru 0, ipucu, açıklama)")
        if not b.get("parcalar"): h.append(f"{yer}: parça yok")
        for j, p in enumerate(b.get("parcalar", [])):
            if not p.get("bas") or not p.get("ornek") or len(p.get("havuz", [])) != 2: h.append(f"{yer} parça {j + 1}: bas/ornek/havuz(2)")
            if not parca_ok(p, p.get("ornek", "")): h.append(f"{yer} parça {j + 1}: örnek kendi kontrolünü geçmiyor")
            if not p.get("serbest") and any(parca_ok(p, x) for x in p.get("havuz", [])): h.append(f"{yer} parça {j + 1}: çeldirici doğru sayılıyor")
        sablon = " ".join(p.get("bas", "") for p in b.get("parcalar", []))
        for a in an:
            if (a.get("k") and any(kok_bul(sade(sablon), x) >= 0 for x in a["k"])) or (a.get("sira") and sira_tamam(sablon, a["sira"])):
                h.append(f"{yer}: cümle başları '{a['ad']}' anahtarını kendiliğinden karşılıyor")
        kc = m.get("kisaCevap", "")
        if not kc: h.append(f"{yer}: kısa cevap yok")
        elif an:
            r = sum(1 for a in an if (a.get("k") and any(kok_bul(sade(kc), x) >= 0 for x in a["k"])) or (a.get("sira") and sira_tamam(kc, a["sira"]))) / len(an)
            if r < .7: h.append(f"{yer}: kısa cevap anahtarların %{round(r * 100)}'ini karşılıyor (en az %70)")
        if len(kc) > len(m.get("cevap", "")) and len(m.get("cevap", "")) > 40: h.append(f"{yer}: kısa cevap örnek cevaptan uzun")

    def _soru(self, q, yer, h, prova=False):
        if q.get("kazanim") not in self.kodlar: h.append(f"{yer}: kazanım yok '{q.get('kazanim')}'")
        if not q.get("maddeler"): h.append(f"{yer}: madde yok")
        harfler = [m.get("harf") for m in q.get("maddeler", [])]
        if harfler != list("abcdefgh"[:len(harfler)]): h.append(f"{yer}: harfler {harfler}")
        for m in q.get("maddeler", []): self._madde(m, f"{yer}{m.get('harf')}", h, prova)
        if prova and sum(m.get("puan", 0) for m in q["maddeler"]) != q.get("puan"): h.append(f"{yer}: madde puanları toplamı ≠ {q.get('puan')}")
        if "svg" in q and '"' in q["svg"]: h.append(f"{yer}: SVG'de çift tırnak")

    def dogrula(self):
        h, d = [], self.d
        self.kodlar = {k["kod"] for k in d["kazanimlar"]}
        konular = {k["id"] for u in json.load(open(f"{KOK}/public/{self.kod}/ders.json", encoding="utf-8"))["uniteler"] for k in u["konular"]}
        for k in d["kazanimlar"]:
            for f in ("kod", "ad", "kisa", "soru", "konular", "maddeler", "kelimeler", "hatalar"):
                if not k.get(f): h.append(f"{k.get('kod')}: {f} eksik")
            for c in k.get("konular", []):
                if c not in konular: h.append(f"{k['kod']}: konu yok {c}")
        ids = set()
        for q in d["mebSorular"] + d.get("ekSorular", []):
            if bool(q.get("ek")) != bool(q.get("etiket")) or (not q.get("ek") and not q.get("no")): h.append(q["id"] + ": no ya da (ek + etiket) gerekli")   # ek: MEB dışı, bizim yazdığımız soru
            if q["id"] in ids: h.append("id tekrar " + q["id"])
            ids.add(q["id"]); self._soru(q, q["id"], h)
            if len(q.get("ikizler", [])) < 1 and q in d["mebSorular"] and not d.get("ikizsiz") and q.get("oncelik", 3) == 3: h.append(q["id"] + ": ikiz yok")
            for i, z in enumerate(q.get("ikizler", [])):
                z.setdefault("kazanim", q["kazanim"]); z.setdefault("id", f"{q['id']}i{i + 1}")
                if z["id"] in ids: h.append("id tekrar " + z["id"])
                ids.add(z["id"]); self._soru(z, z["id"], h)
        for i, k in enumerate(d["kuarkHata"]):
            if k.get("kazanim") not in self.kodlar: h.append(f"kuark {i}: kazanım")
            if len(k.get("secenekler", [])) != 3 or not 0 <= k.get("dogru", -1) < 3 or len(set(k["secenekler"])) != 3: h.append(f"kuark {i}: 3 şık")
            for f in ("soru", "kuark", "ipucu", "aciklama", "dogruCevap"):
                if not k.get(f): h.append(f"kuark {i}: {f} yok")
            t = k.get("tamamla")
            if t:
                if k.get("tur") not in ("eksik", "yanilgi"): h.append(f"kuark {i}: tur eksik|yanilgi")
                if not parca_ok(t, t.get("ornek", "")) or len(t.get("havuz", [])) != 2 or any(parca_ok(t, x) for x in t["havuz"]): h.append(f"kuark {i}: tamamla (örnek kontrolü / 2 çeldirici)")
        yan = sum(1 for k in d["kuarkHata"] if k.get("tur") == "yanilgi")
        if yan > len(d["kuarkHata"]) / 2: h.append(f"kuark: yanılgı türü {yan} (eksik türünden az olmalı)")
        for z in d["kazanimlar"]:   # Hatırladığını Tekrarla: {doğru|çeldirici…}
            for j, t in enumerate(z.get("tekrar", [])):
                bs = re.findall(r"\{([^{}]+)\}", t["c"])
                if not bs or "{" in re.sub(r"\{[^{}]+\}", "", t["c"]) or not t.get("s"): h.append(f"{z['kod']} tekrar {j + 1}: boşluk/sayfa")
                for b in bs:
                    o = [x.strip() for x in b.split("|")]
                    if len(o) < 2 or len(set(o)) != len(o) or not all(o): h.append(f"{z['kod']} tekrar {j + 1}: '{b}' en az 1 çeldirici, tekrarsız")
            if z.get("tekrar") and len(z["tekrar"]) < 4: h.append(f"{z['kod']}: tekrar en az 4 cümle")
        for q in [z for q0 in d["mebSorular"] + d.get("ekSorular", []) for z in [q0, *(q0.get("ikizler") or [])]]:
            for x in q.get("alt", []):
                if x not in " ".join(q.get("metin", [])): h.append(f"{q['id']}: altı çizili '{x}' metinde yok")
            for m in q["maddeler"]:
                for x in m.get("tetik", []):
                    if x not in m["soru"]: h.append(f"{q['id']}{m['harf']}: tetik '{x}' soru metninde yok")
        # MEB kapsamı (Kemal, 5 Kasım 2026): MEB dokümanındaki her soru ya sitede ya da gerekçeli olarak hariç.
        # mebToplam = dokümandaki soru sayısı; mebHaric = [{no, kazanim, ad, sinir?}] (kazanım MEB'in "öğrenme çıktısı – soru no" tablosundan).
        if d.get("dagilim") and not d.get("soruBaslik"):
            if not isinstance(d.get("mebToplam"), int): h.append("mebToplam yok (MEB dokümanındaki soru sayısı) ve mebHaric listesi")
            else:
                dahil = [q.get("no") for q in d["mebSorular"] if not q.get("ek")]; haric = [x.get("no") for x in d.get("mebHaric", [])]
                # mebAyrilan (Kemal, 30 Aralık 2026: "az ama öz"): senaryoya giren ama bilerek konmayan sorular [{no, kazanim, neden}]; sitede numarası ve nedeniyle görünür
                ayr = [x.get("no") for x in d.get("mebAyrilan", [])]
                if any(not x.get("kazanim") or not x.get("neden") for x in d.get("mebAyrilan", [])): h.append("mebAyrilan: kazanim ve neden gerekli")
                if sorted(dahil + haric + ayr) != list(range(1, d["mebToplam"] + 1)): h.append(f"MEB kapsamı: dahil {sorted(dahil)} + ayrılan {sorted(ayr)} + hariç {sorted(haric)} ≠ 1–{d['mebToplam']} (eksik ya da çift soru)")
                senaryo = set(d["dagilim"])
                for x in d.get("mebHaric", []):
                    if not x.get("kazanim") or not x.get("ad"): h.append(f"MEB hariç {x.get('no')}: kazanim ve ad gerekli")
                    if x.get("kazanim") in senaryo: h.append(f"MEB hariç {x.get('no')}: {x['kazanim']} senaryoda var ({d['dagilim'][x['kazanim']]} soru) → bu soru dahil edilmeli")
        if d.get("sozluk"):   # İngilizce metin sözlüğü: her kelime en az bir MEB/benzer metninde geçmeli
            tum = " ".join(p for q in d["mebSorular"] + [z for q0 in d["mebSorular"] for z in q0.get("ikizler", [])] for p in q.get("metin", [])).lower()
            for w, tr in d["sozluk"].items():
                if not tr or not re.search(r"\b" + re.escape(w.lower()) + r"\b", tum): h.append(f"sözlük: '{w}' metinlerde yok")
        dag = {}
        ust = {k["kod"]: k["ust"] for k in d["kazanimlar"] if k.get("ust")}
        for p in d["provalar"]:
            if p["id"] in ids: h.append("id tekrar " + p["id"])
            ids.add(p["id"]); top = 0; say = {}
            for n, q in enumerate(p["sorular"]):
                self._soru(q, f"{p['id']}-{n + 1}", h, prova=True); top += q.get("puan", 0)
                u = ust.get(q["kazanim"], q["kazanim"]); say[u] = say.get(u, 0) + 1   # alt konu → senaryodaki kazanım (kazanım "ust" alanı)
            if top != 100: h.append(f"{p['id']}: toplam puan {top}")
            for q in p["sorular"]:
                if q.get("benzer") and q["benzer"] not in {x["id"] for x in d["mebSorular"]}: h.append(f"{p['id']}: benzer '{q['benzer']}' yok")
            if d.get("dagilim") and say != d["dagilim"]: h.append(f"{p['id']}: dağılım {say} ≠ senaryo {d['dagilim']}")
        self._oturumlar(h); self._hizli(h)
        return h
    def _hizli(self, h):
        """Hızlı Tekrar verisi (kazanım.hizli) ve prova maddelerinin adımları (m.adim; Birlikte çöz ekranı)."""
        d = self.d; Z = [z for z in d["kazanimlar"] if z.get("hizli")]; say = {}
        if Z and len(Z) != len(d["kazanimlar"]): h.append(f"hızlı: {[z['kod'] for z in d['kazanimlar'] if not z.get('hizli')]} eksik")
        for z in Z:
            H, y = z["hizli"], f"hızlı {z['kisa']}"
            if "anim" in H and H["anim"] not in z.get("anim", []): h.append(y + ": anim bu konunun bölümü değil")
            if not 1 <= len(H["hap"]) <= 4 or not 2 <= len(H["oyun"]) <= 5: h.append(y + ": 1-4 hap, 2-5 oyun")
            for g in H["oyun"]:
                t = g["t"]; say[t] = say.get(t, 0) + 1
                if t == "bosluk":
                    B = [b.split("|") for b in re.findall(r"\{([^{}]+)\}", g["c"])]
                    if not B or any(len(set(b)) != len(b) or len(b) < 2 for b in B): h.append(f"{y}: boşluk {g['c']}")
                elif t == "dy":
                    if not isinstance(g.get("d"), bool) or not g.get("n"): h.append(f"{y}: dy {g['s']}")
                elif t in ("sinav", "sira"):
                    if len(set(g["o"])) != len(g["o"]) or len(g["o"]) < 2 or not g.get("s") or (t == "sinav" and not g.get("n")): h.append(f"{y}: {t} {g['s']}")
                else: h.append(f"{y}: oyun türü {t}")
        if Z: print("hızlı tekrar:", sum(len(z["hizli"]["hap"]) for z in Z), "hap,", sum(say.values()), "mini oyun", say)
        n = 0
        for p in d["provalar"]:
            for i, q in enumerate(p["sorular"]):
                for m in q["maddeler"]:
                    for j, a in enumerate(m.get("adim", [])):
                        n += 1; y = f"{p['id']}-{i + 1}{m['harf']} adım {j + 1}"
                        if not parca_ok(a, a["ornek"]): h.append(y + ": örnek kendi kontrolünü geçmiyor")
                        if any(parca_ok(a, x) for x in a["havuz"]): h.append(y + ": çeldirici doğru sayılıyor")
                    if m.get("adim"):
                        tam = " ".join(a["bas"] + " " + a["ornek"] for a in m["adim"])
                        if sum(anahtar_var(a, tam) for a in m["anahtarlar"]) < len(m["anahtarlar"]) and len(m["adim"]) != len(m["anahtarlar"]): h.append(f"{p['id']}-{i + 1}{m['harf']}: adımlar anahtarların hepsini karşılamıyor")
        if n: print("prova adımı", n, "| adımsız madde", sum(1 for p in d["provalar"] for q in p["sorular"] for m in q["maddeler"] if not m.get("adim")))
    def hizli(self, kod, anim, hap, *oyun):
        next(z for z in self.d["kazanimlar"] if z["kod"] == kod)["hizli"] = {**({} if anim is None else {"anim": anim}), "hap": hap, "oyun": list(oyun)}
    def adim(self, prova, **A):
        """Prova maddelerine adımlar: adim("p1", s1a=[P(…)], s1b=[…])"""
        p = next(x for x in self.d["provalar"] if x["id"] == prova)
        for ad, l in A.items(): next(m for m in p["sorular"][int(ad[1:-1]) - 1]["maddeler"] if m["harf"] == ad[-1])["adim"] = l

    def yaz(self):
        h = self.dogrula()
        d = self.d
        madde = lambda qs: sum(len(q["maddeler"]) for q in qs)
        ikiz = [z for q in d["mebSorular"] for z in q.get("ikizler", [])]
        print(f"kazanım {len(d['kazanimlar'])} | formül {len(d['formuller'])} | MEB soru {len(d['mebSorular'])} ({madde(d['mebSorular'])} madde) | "
              f"ikiz {len(ikiz)} ({madde(ikiz)} madde) | Kuark'ın hatası {len(d['kuarkHata'])} | prova {len(d['provalar'])} × "
              f"{[len(p['sorular']) for p in d['provalar']]} soru ({sum(madde(p['sorular']) for p in d['provalar'])} madde)")
        if d.get("ekSorular"): ekz = [z for q in d["ekSorular"] for z in q.get("ikizler") or []]; print(f"Ek Sorular: {len(d['ekSorular'])} ({madde(d['ekSorular'])} madde) + {len(ekz)} benzer ({madde(ekz)} madde)")
        dag = [k["dogru"] for k in d["kuarkHata"]]
        bm = [m for q in d["mebSorular"] for m in q["maddeler"] if m.get("basamak")]
        print(f"basamaklı madde {len(bm)} | parça {sum(len(m['basamak']['parcalar']) for m in bm)} | kısa cevap ort. {round(sum(len(m['kisaCevap']) for m in bm) / max(1, len(bm)))} harf (örnek cevap ort. {round(sum(len(m['cevap']) for m in bm) / max(1, len(bm)))})")
        print("Kuark doğru şık dağılımı (motor karıştırır):", [dag.count(i) for i in range(3)])
        if d.get("mebToplam"):
            print(f"MEB kapsamı: {d['mebToplam']} soru → sitede {sum(1 for q in d['mebSorular'] if not q.get('ek'))} (+{sum(1 for q in d['mebSorular'] if q.get('ek'))} ek), kenara ayrılan {[x['no'] for x in d.get('mebAyrilan', [])]}, hariç {len(d.get('mebHaric', []))} "
                  f"{[(x['no'], x['kazanim']) for x in d.get('mebHaric', [])] if d.get('mebHaric') else ''}".rstrip())
        if h:
            print("HATA:", *h, sep="\n"); raise SystemExit(1)
        os.makedirs(f"{KOK}/public/{self.kod}/yazili", exist_ok=True)
        f = f"{KOK}/public/{self.kod}/yazili/{self.id}.json"
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("Sorun yok. Yazıldı:", os.path.relpath(f, KOK))
