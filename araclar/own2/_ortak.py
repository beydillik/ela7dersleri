"""Own It 2. dönem konu betiklerinin ortak yardımcıları (Unit 6'dan başlayarak; 30 Aralık 2026). Kullanım: u6.py. Kurallar: docs/izle.md "İngilizce Own It 2. dönem"."""
import json, os, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RENK = ["#2f7fb8", "#c0453f", "#2f9e6e", "#7a5ce0", "#d9822b", "#c2487f", "#1f9e8f"]
def S(soru, sec, dogru, ipucu, acik, kav=None, **k): return {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {}), **k}
def D(ses, sec, dogru, ipucu, tr, kav):   # dinleme
    ne = "cümleyi" if ses.endswith((".", "!", "?")) else "kelimeyi" if " " not in ses else "sözü"
    return S(f"Dinle. Hangi {ne} duydun?", sec, dogru, ipucu, f"Duyduğun {ne[:-2]} {{{{{ses}}}}} {tr} (cümle bizim)" if ne == "cümleyi" else f"Duyduğun {'söz' if ne == 'sözü' else 'kelime'} {{{{{ses}}}}}: {tr}.", kav, dinle=ses)
def M(baslik, metin, kanit, kip, serit, soru, sec, dogru, ipucu, acik, kav, istek, anahtar, kanitne, ele):   # kısa metinli, kanıtlı
    return S(soru, sec, dogru, ipucu, acik + " (metin bizim)", kav, metinBaslik=baslik, metin=["{{" + c + "}}" for c in metin], kanit=kanit, kanitIpucu=kip, serit=serit,
             yardim={"adimlar": [f"Soru ne istiyor? {istek}", f"Anahtar kelime: {anahtar}", f"Kanıt: {kanitne}", f"Şıkları ele: {ele}"]})
def V(ad, svg, aciklama, ek, akilda, ornek, tr, soru, formul=None): return {"ad": ad, "svg": svg, "aciklama": aciklama, "ek": ek, "akilda": akilda, "ornek": ornek, "ornekTr": tr, **({"formul": formul} if formul else {}), "soru": soru}
def F(*p): return [{"t": t, "r": r, **({"alt": a} if a else {})} for t, r, a in p]
def W(*p): return [{"en": a, "tr": b} for a, b in p]
C = W
def yaz(no, KONU, ders="own2"):   # ders="ing2": tek kitap, konuda "s": [sayfalar]
    """Konu JSON'larını yazar, ders.json'da hazir yapar, sonra hizli/uret.py (kartlı) ve izle/uret.py (animasyonlu) üreticilerini çalıştırır."""
    yol = f"{K}/public/{ders}/ders.json"; DJ = json.load(open(yol, encoding="utf-8")); U = next(u for u in DJ["uniteler"] if u["no"] == no)
    for id_, d in KONU.items():
        t = next(k for k in U["konular"] if k["id"] == id_); sb, wb = d.pop("sb", None) or d.pop("s"), d.pop("wb", [])
        t["sayfalar"] = ("SB s. " if ders == "own2" else "s. ") + ", ".join(map(str, sb)) + (" · WB s. " + ", ".join(map(str, wb)) if wb else ""); t["sayfalar"] = d.pop("sayfalar", None) or t["sayfalar"]; t["kaynakSayfalar"] = [[n, n] for n in sb] + [[1000 + n, 1000 + n] for n in wb]; t["hazir"] = True
        for i, k in enumerate(d["kavramlar"]): k["renk"] = RENK[i]
        with open(f"{K}/public/{ders}/konular/{id_}.json", "w", encoding="utf-8") as f: json.dump({"id": id_, "unite": U["ad"], "baslik": t["baslik"], "sayfalar": t["sayfalar"], **d, "isinma": False, "eskiKonu": False}, f, ensure_ascii=False, indent=1); f.write("\n")
        print(id_, "kavram", len(d["kavramlar"]), "| test", len(d["sorular"]), "| doğru", [[q["dogru"] for q in L].count(i) for L in ([k["soru"] for k in d["kavramlar"]], d["sorular"]) for i in range(3)])
    with open(yol, "w", encoding="utf-8") as f: json.dump(DJ, f, ensure_ascii=False, indent=1); f.write("\n")
    iz = [k for k in KONU if os.path.exists(f"{K}/araclar/izle/{ders}/{k}.py")]; hz = [k for k in KONU if k not in iz]
    for b, l in (("hizli", hz), ("izle", iz)):
        if l: subprocess.run([sys.executable, "-I", f"araclar/{b}/uret.py", ders, *l], cwd=K, check=False)
