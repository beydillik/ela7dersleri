"""⚡ Hızlı, animasyonsuz konu: araclar/hizli/<kod>.py → konu dosyasında `hizli` alanı. Hata varsa hiçbir şey yazmaz. Kullanım: python3 -I araclar/hizli/uret.py tr1 [konu…]
İngilizce derste ayrıca: "(s. N)" notları silinir, "kisa" ile not kısaltılır, göster cümlesi İngilizce olmalı, boşluk {{…}} içinde olabilir."""
import glob, json, os, re, runpy, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
kod = sys.argv[1]; V = {a: b for y in sorted(glob.glob(f"{K}/araclar/hizli/{kod}.py") + glob.glob(f"{K}/araclar/hizli/{kod}_*.py")) for a, b in runpy.run_path(y)["KONU"].items()}; sec = sys.argv[2:] or list(V); hata = []; yaz = []
M = runpy.run_path(f"{K}/araclar/hizli/{kod}.py") if os.path.exists(f"{K}/araclar/hizli/{kod}.py") else {}
EN = json.load(open(f"{K}/public/{kod}/ders.json", encoding="utf-8")).get("dil") == "en"
kel = lambda s: re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû]+", s)
def cumleler(s):   # defter.js sesCumleler ile aynı bölme (sayfa atıfı cümlenin parçası)
    t, out, c = s.split(), [], []
    for i, w in enumerate(t):
        c.append(w); n = t[i + 1] if i + 1 < len(t) else None; b = " ".join(c)
        if b.count("{{") != b.count("}}") or b.count("[[") != b.count("]]"): continue
        if (re.search(r'[.!?…]["”)\]}]*$', w) or re.search(r"\((?:SB |WB )?s\.\s?\d[^()]*\)$", b)) and (n is None or re.match(r'[A-ZÇĞİÖŞÜÂÎÛ0-9"“({]', n)) and not re.match(r"^(X?(IX|IV|V?I{0,3}))\.$", w) and not re.match(r"^\(?(s|ss|vb|vs|örn|bkz|yy|Dr|Prof|Hz|No|SB|WB)\.$", w, re.I) and not re.match(r"^\((s|SB|WB)\b", n or ""): out.append(b); c = []
    return out + ([" ".join(c)] if c else [])
for k in sec:
    y = f"{K}/public/{kod}/konular/{k}.json"; d = json.load(open(y, encoding="utf-8")); v = V[k]; h = lambda m: hata.append(f"{k}: {m}")
    KV = {x["ad"]: x for x in d["kavramlar"]}; kart = {}; once = sonra = 0
    eski = " ".join(json.dumps(x, ensure_ascii=False) for x in [d["sorular"], d.get("kisaCevap"), [x.get("soru") for x in d["kavramlar"]]])
    duz = lambda s: " ".join(kel(s)).lower(); tum = duz(json.dumps({a: b for a, b in d.items() if a != "hizli"}, ensure_ascii=False)); kitap = duz(open(f"{K}/kaynaklar/{kod}/unite{k[1:k.index('k')]}.md", encoding="utf-8").read()) if EN else ""
    for ad, bas in v.get("gec", {}).items():
        if ad not in KV: h(f"kavram yok: {ad}"); continue
        C = cumleler(KV[ad].get("ek") or ""); at = []
        for b in bas:
            e = [i for i, c in enumerate(C) if c.startswith(b)]
            if len(e) != 1: h(f"{ad}: çıkarılacak cümle bulunamadı / tek değil: {b} → {len(e)}")
            at += e
        kart.setdefault(ad, {})["ek"] = " ".join(c for i, c in enumerate(C) if i not in at)
    for x in d["kavramlar"]:   # "(kitap dışı …)" ayraçları da Hızlı'da okunmaz
        e = kart.get(x["ad"], {}).get("ek", x.get("ek") or ""); t = re.sub(r"\s*\((?:[^()]*, )?(?:örnek )?kitap dışı[^()]*\)|\s*\([^()]*biz saydık\)", "", e).replace(".”.", ".”")
        if t != e: kart.setdefault(x["ad"], {})["ek"] = t
    for ad, L in v.get("kisa", {}).items():   # not kısaltma: [(alan, eski parça, yeni parça)]
        if ad not in KV: h(f"kavram yok: {ad}"); continue
        for alan, a, b in L:
            m = kart.get(ad, {}).get(alan, KV[ad].get(alan) or "")
            if m.count(a) != 1: h(f"{ad}: kısaltılacak parça bulunamadı / tek değil: {a}")
            kart.setdefault(ad, {})[alan] = m.replace(a, b).strip()
    for ad, a in v.get("yeni", {}).items():   # {kavram: yeni ek}: notla iç içe geçmiş ek baştan yazılır
        if ad not in KV: h(f"kavram yok: {ad}"); continue
        kart.setdefault(ad, {})["ek"] = a
    for x in d["kavramlar"]:   # NOT_SIL: [(kalıp, yerine)] derse özgü kaynak notları; NOT_YASAK: kalırsa hata
        for alan in ("aciklama", "ek") if "NOT_SIL" in M else ():
            e = kart.get(x["ad"], {}).get(alan, x.get(alan) or ""); t = e
            for a, b in M["NOT_SIL"]: t = re.sub(a, b, t)
            t = t.strip()
            if t != e: kart.setdefault(x["ad"], {})[alan] = t
            if re.search(M["NOT_YASAK"], t): h(f"{x['ad']}: {alan} içinde kaynak notu kaldı: {t}")
    if EN:
        for x in d["kavramlar"]:
            for alan in ("aciklama", "ek", "ornekTr"):
                e = kart.get(x["ad"], {}).get(alan, x.get(alan) or ""); t = re.sub(r"\s*\((?:SB |WB )?s\.\s?\d[^()]*\)", "", e)
                if t != e: kart.setdefault(x["ad"], {})[alan] = t
                if re.search(r"\bKitap(ta|taki|ı)?\b|\bKitabın\b|\bWorkbook|\((?:SB |WB )?s\.", t): h(f"{x['ad']}: {alan} içinde kaynak notu kaldı: {t}")
    for ad, a in v["ara"].items():
        if ad not in KV: h(f"kavram yok: {ad}"); continue
        yer, soru, cum = a[:3]; P = re.findall(r"\{(\+?)([^}]+)\}", cum)
        if yer not in ("a", "e"): h(f"{ad}: yer")
        if sum(1 for p in P if p[0]) != 1 or not 2 <= len(P) <= 4: h(f"{ad}: 2–4 parça, tek doğru olmalı")
        if len(kel(soru)) > 9: h(f"{ad}: soru 9 kelimeyi geçiyor")
        if EN and re.search("[çğıöşüÇĞİÖŞÜ]|\\{\\{", cum): h(f"{ad}: cümle İngilizce olmalı ({{{{ }}}} olmadan)")
        if not soru.endswith("?"): h(f"{ad}: soru ? ile bitmeli")
        dog = next((p[1] for p in P if p[0]), ""); ort = {w.lower() for w in kel(soru) if len(w) > 3} & {w.lower() for w in kel(dog)}
        if ort: h(f"{ad}: soruda cevabın kelimesi geçiyor: {ort}")
        if EN:   # cümlenin parçaları konuda ya da kitapta birebir geçmesin (5+ kelimelik cümle)
            for c in re.split(r"(?<=[.!?])\s+|·", re.sub(r"\{\+?|\}", "", cum)):
                if len(kel(c)) > 4 and (duz(c) in tum or duz(c) in kitap): h(f"{ad}: cümle konuda ya da kitapta var: {c}")
        if soru in eski: h(f"{ad}: soru konuda var")
        kart.setdefault(ad, {})["ara"] = {"yer": yer, "soru": soru + " Dokun.", "cumle": cum, **({"yanlis": a[3]} if len(a) > 3 else {})}
    hap = []
    for i, c in v["hap"]:
        m = re.match(r"^(.+?)\{([^{}|]+\|[^{}]+)\}(.*)$", c)
        if not m or len(m[2].split("|")) != 2: h(f"hap {i}: tek boşluk, 2 seçenek"); continue
        if m[1] + m[2].split("|")[0] + m[3] != d["akildaKalsin"][i]: h(f"hap {i}: akildaKalsin ile aynı değil")
        hap.append({"i": i, "c": c})
    for x in d["kavramlar"]:
        s = lambda ek, ac: round(len(kel(" ".join([x["ad"], ac, re.sub(r"\((?:SB |WB )?s\.\s?\d[^()]*\)", "", ek or ""), x["akilda"]]))) * .43)   # sayfa notu sesli okunmaz
        z = kart.get(x["ad"], {}); once += s(x.get("ek"), x["aciklama"]); sonra += s(z.get("ek", x.get("ek")), z.get("aciklama", x["aciklama"]))
    d["hizli"] = {"kart": kart, "hap": hap}; yaz.append((y, d))
    print(f"{k}: cümlede göster {len(v['ara'])} | boşluklu hap {len(hap)} | kısaltılan kart {sum(1 for z in kart.values() if set(z) - {'ara'})} | tahmini kart okuma {once} → {sonra} sn")
if hata: print("HATA:", *hata, sep="\n"); sys.exit(1)
for y, d in yaz: open(y, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print("Yazıldı.")
