"""İzle (anlatımlı animasyon) verisini üretir ve doğrular.

Kullanım:  python3 -I araclar/izle/uret.py <kod> <konu> [<konu>…]
Veri:      araclar/izle/<kod>/<konu>.py  → IZLE sözlüğü (baslik, bolumler)
Çıktı:     public/<kod>/izle/<konu>.json ve konu dosyasına "izle": <bölüm sayısı> (her bölüm ayrı Öğren adımı)
Hata varsa hiçbir şey yazılmaz. Ayrıntı: docs/izle.md
"""
import json, os, re, sys, runpy

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EYLEM = {"s", "ac", "kapa", "vurgu", "sinif", "yol", "sure", "isaret"}
EN_COK_KELIME = 32          # Chrome uzun cümleyi kesebiliyor; adım cümleleri kısa
BOLUM_SN = (12, 60)         # bölüm başına tahmini süre aralığı (sn)


def kelime(s):
    return len(re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû]+", s))


def denetle(kod, konu, V):
    h = []
    if not V.get("baslik"): h.append("baslik yok")
    bl = V.get("bolumler") or []
    if not 2 <= len(bl) <= (20 if V.get("yazili") else 7): h.append(f"bölüm sayısı {len(bl)} (2–7 olmalı)")
    for i, b in enumerate(bl, 1):
        yer = f"bölüm {i}"
        sv = b.get("sahne", "")
        oz = b.get("ozet")   # Ara Durak "Hatırla ve İzle": doğru cevaptan sonra oynanan adım sıraları (yoksa "Akılda kalsın" + son adım)
        if oz is not None and (not oz or sorted(set(oz)) != oz or not all(isinstance(x, int) and 0 <= x < len(b.get("adimlar") or []) for x in oz)):
            h.append(f"{yer}: ozet artan, geçerli adım sıraları olmalı")
        ts = b.get("tekrarSahne")   # Ara Durak sorusu bu bölümün sahnesinde sorulur (kendi sahnesi cevabı ele veriyorsa)
        if ts is not None:
            if not (isinstance(ts, int) and 0 <= ts < len(bl)): h.append(f"{yer}: tekrarSahne geçersiz")
            elif (b.get("sor") or {}).get("hedef") and not re.search(r"id='" + re.escape(b["sor"]["hedef"]) + r"'[^>]*data-tik|data-tik[^>]*id='" + re.escape(b["sor"]["hedef"]) + "'", bl[ts].get("sahne", "")):
                h.append(f"{yer}: tekrarSahne'de hedef '{b['sor']['hedef']}' dokunulabilir değil")
        if not sv.startswith("<svg") or "viewBox" not in sv: h.append(f"{yer}: sahne svg değil")
        if '"' in sv: h.append(f"{yer}: sahnede çift tırnak")
        idler = set(re.findall(r"id='([^']+)'", sv))
        tik = set(re.findall(r"id='([^']+)'[^>]*data-tik", sv)) | set(re.findall(r"data-tik[^>]*id='([^']+)'", sv))
        def var(id_, ne):
            if id_ not in idler: h.append(f"{yer}: {ne} '{id_}' sahnede yok")
        def eylem(ad, ne):
            for k in ad:
                if k not in EYLEM: h.append(f"{yer} {ne}: bilinmeyen alan {k}")
            for k in ("ac", "kapa", "vurgu"):
                for x in ad.get(k, []): var(x, k)
            for x in ad.get("sinif", {}): var(x, "sinif")
            if ad.get("isaret"): var(ad["isaret"], "isaret")
            if "yol" in ad:
                var(ad["yol"].get("n", ""), "yol nesnesi")
                for p in ad["yol"].get("p", []):
                    var(p if isinstance(p, str) else p.get("p", ""), "yol")
        if b.get("bas"): eylem(b["bas"], "bas")
        ads = b.get("adimlar") or []
        if not 2 <= len(ads) <= 9: h.append(f"{yer}: adım sayısı {len(ads)} (2–9)")
        sn = 0
        for j, ad in enumerate(ads, 1):
            if not ad.get("s"): h.append(f"{yer} adım {j}: anlatım yok"); continue
            if kelime(ad["s"]) > EN_COK_KELIME: h.append(f"{yer} adım {j}: {kelime(ad['s'])} kelime (en çok {EN_COK_KELIME})")
            sn += max(1.8, kelime(ad["s"]) * .43 + .3) + .45
            eylem(ad, f"adım {j}")
        if not BOLUM_SN[0] <= sn <= BOLUM_SN[1]: h.append(f"{yer}: tahmini {sn:.0f} sn ({BOLUM_SN[0]}–{BOLUM_SN[1]})")
        q = b.get("sor") or {}
        if not q.get("soru") or not q.get("ipucu"): h.append(f"{yer}: soru/ipucu yok")
        if "hedef" in q:
            if q["hedef"] not in tik: h.append(f"{yer}: hedef '{q['hedef']}' dokunulabilir (data-tik) değil")
            if not q.get("ad"): h.append(f"{yer}: hedefin adı (ad) yok")
            if len(tik) < 3: h.append(f"{yer}: dokunulabilir öge 3'ten az")
        elif len(q.get("secenekler", [])) != 2 or q.get("dogru") not in (0, 1): h.append(f"{yer}: 2 seçenek ve dogru 0/1 olmalı")
        ar = b.get("ara")   # ⚡ Hızlı'da bölüm ortasında "dur, göster": {sonra: adım sırası (0'dan), soru, hedef, dokun: [ögeler]}
        if ar is not None:
            if not {"sonra", "soru", "hedef", "dokun"} <= set(ar) <= {"sonra", "soru", "hedef", "dokun", "es", "gizle", "yanlis"}: h.append(f"{yer} ara: alanlar sonra, soru, hedef, dokun (isteğe bağlı es, gizle, yanlis) olmalı")
            else:
                if not 1 <= ar["sonra"] <= len(ads) - 3: h.append(f"{yer} ara: sonra 1–{len(ads) - 3} olmalı (bölüm sorusuna en az 2 adım kalsın)")
                if not 2 <= len(ar["dokun"]) <= 4 or ar["hedef"] not in ar["dokun"]: h.append(f"{yer} ara: dokun 2–4 öge, hedef içinde olmalı")
                for x in ar["dokun"] + ar.get("gizle", []) + list(ar.get("es", {})): var(x, "ara ögesi")
                if not set(ar.get("es", {}).values()) <= set(ar["dokun"]): h.append(f"{yer} ara: es değeri dokun listesinde olmalı")
                if kelime(ar["soru"]) > 9: h.append(f"{yer} ara: soru en çok 9 kelime")
                if ar["soru"] == q.get("soru"): h.append(f"{yer} ara: bölüm sorusuyla aynı")
                b["_ara"] = [round(sum(max(1.8, kelime(x["s"]) * .43 + .3) + .45 for x in ads[k:m])) for k, m in ((0, ar["sonra"] + 1), (ar["sonra"] + 1, len(ads)))]
        b["_sn"] = round(sn)
    if V.get("yazili"): return h   # Yazılıya Hazırlık animasyonu (yazılı verisindeki kazanım "anim" ile bağlanır): konu dosyası, kart ve hap yok
    # kavram kartı kareleri: her kavramın karesi olmalı (kavram adı birebir), adım ve ögeler var olmalı
    kd = json.load(open(os.path.join(KOK, "public", kod, "konular", konu + ".json"), encoding="utf-8"))
    adlar = [k["ad"] for k in kd["kavramlar"]]
    kk = V.get("kartlar") or {}
    for x in V.get("hap") or []:   # boşluklu hap bilgi: {doğru|çeldirici…}; doğru kelimeyle akildaKalsin[i]'nin aynısı olmalı
        m = re.fullmatch(r"(.*)\{([^{}]+)\}(.*)", x.get("c", ""))
        if not m or not 2 <= len(m[2].split("|")) <= 3: h.append(f"hap {x.get('i')}: tek boşluk, 2–3 seçenek olmalı"); continue
        if not 0 <= x["i"] < len(kd["akildaKalsin"]) or m[1] + m[2].split("|")[0] + m[3] != kd["akildaKalsin"][x["i"]]: h.append(f"hap {x['i']}: akildaKalsin ile aynı değil")
    for ad_ in adlar:
        if ad_ not in kk and ad_ not in (V.get("karesiz") or []): h.append(f"kart karesi yok: {ad_}")   # karesiz: animasyonda karşılığı olmayan kavram kendi çizimiyle kalır
    for ad_, k in kk.items():
        yer = f"kart '{ad_}'"
        if ad_ not in adlar: h.append(f"{yer}: konuda böyle kavram yok"); continue
        if not 0 <= k.get("bolum", -1) < len(bl): h.append(f"{yer}: bolum hatalı"); continue
        b = bl[k["bolum"]]; n = len(b.get("adimlar", []))
        if not 0 <= k.get("kadar", -1) <= n: h.append(f"{yer}: kadar 0–{n} olmalı")
        idler = set(re.findall(r"id='([^']+)'", b.get("sahne", "")))
        for x in k.get("vurgu", []):
            if x not in idler: h.append(f"{yer}: vurgu '{x}' sahnede yok")
        kl = k.get("klip")
        if kl is not None and not (isinstance(kl, list) and len(kl) == 2 and 0 <= kl[0] < kl[1] <= n): h.append(f"{yer}: klip [ilk, son] 0 ≤ ilk < son ≤ {n} olmalı")
    return h


def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    kod, konular = sys.argv[1], sys.argv[2:]
    yaz, hata = [], []
    for konu in konular:
        V = runpy.run_path(os.path.join(KOK, "araclar", "izle", kod, konu + ".py"))["IZLE"]
        V = json.loads(json.dumps(V))
        h = denetle(kod, konu, V)
        hata += [f"{konu}: {x}" for x in h]
        print(f"{konu}: {len(V['bolumler'])} bölüm | adım {[len(b['adimlar']) for b in V['bolumler']]} | tahmini sn {[b['_sn'] for b in V['bolumler']]} (toplam ≈{sum(b['_sn'] for b in V['bolumler'])}) | soru türü {['dokun' if 'hedef' in b['sor'] else 'seçmeli' for b in V['bolumler']]}")
        if any("ara" in b for b in V["bolumler"]): print(f"   ara soru: {[b.get('_ara') for b in V['bolumler']]} (tahmini sn: ara sorudan önce, sonra) | boşluklu hap {len(V.get('hap') or [])}")
        for b in V["bolumler"]: b.pop("_sn", None); b.pop("_ara", None)
        if V.get("yazili"): yaz.append((os.path.join(KOK, "public", kod, "izle", konu + ".json"), V, None)); continue
        kd = os.path.join(KOK, "public", kod, "konular", konu + ".json")
        d = json.load(open(kd, encoding="utf-8")); d["izle"] = len(V["bolumler"])
        if V.pop("sesHazir", False): d["sesHazir"] = True   # veri dosyasında onay (üretilen konularda, ör. gen_mat1.py, konu JSON'u yeniden yazılınca kaybolmasın)
        yaz += [(os.path.join(KOK, "public", kod, "izle", konu + ".json"), V, None), (kd, d, 1)]
    if hata:
        print("HATA:", *hata, sep="\n"); sys.exit(1)
    for yol, d, ind in yaz:
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        open(yol, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=None if ind else (",", ":")) + "\n")
    # ders.json "animasyon": true → başlıkta 🎬 Animasyonlar düğmesi (Hızlı Tekrar listesi). Biçim bozulmasın diye satır olarak eklenir.
    dj = os.path.join(KOK, "public", kod, "ders.json"); t = open(dj, encoding="utf-8").read()
    if '"animasyon"' not in t and any(ind for *_, ind in yaz):   # yalnız yazılı animasyonu (yazili: True) varsa düğme eklenmez: liste boş olurdu
        t2 = re.sub(r'(\n "donem": [^\n]*,\n)', r'\1 "animasyon": true,\n', t, count=1)
        if t2 != t and json.loads(t2).get("animasyon") is True: open(dj, "w", encoding="utf-8").write(t2); print("ders.json: animasyon: true eklendi")
        else: print("UYARI: ders.json'a \"animasyon\": true elle eklenmeli")
    print("Yazıldı.")


main()
