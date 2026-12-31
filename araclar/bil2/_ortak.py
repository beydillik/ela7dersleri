"""Teknoloji ve Tasarım 2. dönem konu betiklerinin ortak yardımcıları (31 Aralık 2026). Kullanım: python3 araclar/bil2/u6.py. Kurallar: docs/izle.md "Teknoloji ve Tasarım 2. dönem"."""
import json, os, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RENK = ["#7a5ce0", "#2f7fb8", "#2f9e6e", "#d9822b", "#c2487f", "#1f9e8f"]
def S(soru, sec, dogru, ipucu, acik, kav=None): return {"soru": soru, "secenekler": sec, "dogru": dogru, "ipucu": ipucu, "aciklama": acik, **({"kavram": kav} if kav else {})}
def V(ad, svg, aciklama, ek, akilda, soru): return {"ad": ad, "svg": svg, "aciklama": aciklama, "ek": ek, "akilda": akilda, "soru": soru}
def yaz(no, KONU, ders="bil2"):
    """Konu JSON'larını yazar, ders.json'da hazir yapar, sonra hizli/uret.py (kartlı) ve izle/uret.py (animasyonlu) üreticilerini çalıştırır."""
    yol = f"{K}/public/{ders}/ders.json"; DJ = json.load(open(yol, encoding="utf-8")); U = next(u for u in DJ["uniteler"] if u["no"] == no)
    for id_, d in KONU.items():
        t = next(k for k in U["konular"] if k["id"] == id_); t["hazir"] = True
        assert t["kaynakSayfalar"], id_ + ": kaynakSayfalar boş (robot kaynak metnini bulamaz)"
        for i, k in enumerate(d["kavramlar"]): k["renk"] = RENK[i]
        ad = {k["ad"] for k in d["kavramlar"]}
        for q in d["sorular"]: assert q["kavram"] in ad, q["soru"]
        for q in [k["soru"] for k in d["kavramlar"]] + d["sorular"]: assert len(q["secenekler"]) == 3 and 0 <= q["dogru"] < 3 and q["ipucu"], q["soru"]
        with open(f"{K}/public/{ders}/konular/{id_}.json", "w", encoding="utf-8") as f: json.dump({"id": id_, "unite": U["ad"], "baslik": t["baslik"], "sayfalar": t["sayfalar"], **d, "isinma": False, "eskiKonu": False}, f, ensure_ascii=False, indent=1); f.write("\n")
        print(id_, "kavram", len(d["kavramlar"]), "| test", len(d["sorular"]), "| akılda", len(d["akildaKalsin"]), "| doğru", [[q["dogru"] for q in L].count(i) for L in ([k["soru"] for k in d["kavramlar"]], d["sorular"]) for i in range(3)])
    with open(yol, "w", encoding="utf-8") as f: json.dump(DJ, f, ensure_ascii=False, indent=1); f.write("\n")
    iz = [k for k in KONU if os.path.exists(f"{K}/araclar/izle/{ders}/{k}.py")]; hz = [k for k in KONU if k not in iz]
    for b, l in (("hizli", hz), ("izle", iz)):
        if l: subprocess.run([sys.executable, "-I", f"araclar/{b}/uret.py", ders, *l], cwd=K, check=True)
