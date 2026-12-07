"""Matematik — Beceri "Hangi kural?" (çarpma: u1k9'un önünde; bölme: u1k11'in önünde) ve İşlem Dedektifi kesirli parçası (u1k11'in arkasında) testi.
Playwright; 7 Aralık 2026. Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_kural.py
Test kopyasında defter.js'e iki satır eklenir (window.__liste / window.__st: turun soruları ve sırası; yalnız bu betikte), cevaplar sorunun kendisinden alınır.
Ayrıca üretici denetimi: her parça/seviye için 300 tur (cevap = kesir hesabı, denk kesir kabul, adım şıkları tek doğru ve farklı, adım numaraları, kartın satırları,
1. adım "Hangi kural?", tipik yanlışların teşhisi), Dedektif kesirli 300 tur (cevap, şıklar, hesap teşhisçisi doğru cevabı kabul ediyor)."""
import json, re, sys
from fractions import Fraction
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

SRC = open("public/ortak/defter.js", encoding="utf-8").read()
SRC = SRC.replace("const st = { i: 0, sonuc: [], t0: simdi() };", "const st = { i: 0, sonuc: [], t0: simdi() }; window.__liste = liste; window.__st = st;")
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();',
  '  window.__I = { krTurUret, kdTurUret, krSoru, pdSoru };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const I = window.__I, g = (a, b) => b ? g(b, a % b) : Math.abs(a), F = (p, q) => { const k = g(p, q) || 1; return [p / k, q / k]; };
  const val = (a, b, c, d, op) => op === "*" ? F(a * c, b * d) : op === "/" ? F(a * d * Math.sign(c), b * Math.abs(c)) : F(op === "+" ? a * d + c * b : a * d - c * b, b * d);
  const H = [], tur = {}, tes = {};
  const T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  for (const id of ["kural", "kuralb"]) for (const no of [1, 2, 3]) for (let t = 0; t < 300; t++) {
    const L = I.krTurUret(no, { son: [] }, id), an = `${id}${no}`;
    if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(an + " soru sayısı/tekrar");
    tur[an] = tur[an] || {}; L.forEach(q => tur[an][q.tur] = (tur[an][q.tur] || 0) + 1);
    for (const q of L) {
      const m = q.k.match(/^(?:kr\d|krpd\d):(-?\d+)\/(\d+)([*/+-])(-?\d+)\/(\d+)$/);
      if (m) {
        const [a, b, op, c, d] = [+m[1], +m[2], m[3], +m[4], +m[5]], [P, Q] = val(a, b, c, d, op), cv = typeof q.cevap === "number" ? [q.cevap, 1] : [q.cevap.s * q.cevap.p, q.cevap.d];
        if (cv[0] * Q !== P * cv[1] || !q.dogru(q.cevap) || P === 0) H.push("cevap " + q.k);
        if (typeof q.cevap === "object" && !q.dogru({ p: q.cevap.p * 3, d: q.cevap.d * 3, s: q.cevap.s })) H.push("denk " + q.k);
        if (no < 3 && (a < 0 || c < 0)) H.push("eksi erken " + q.k);
        if (no === 3 && typeof q.cevap === "object" && !q.isaretli) H.push("işaretsiz " + q.k);
        if (op === "*" && b > 1 && d > 1) T("*: paydaları topladı", q.hata({ p: Math.abs(a * c), d: b + d, s: Math.sign(a * c) || 1 }).h);
        if (op === "*") { const s = a * d + c * b; if (s && s * Q !== P * b * d) T("*: topladı", q.hata({ p: Math.abs(s), d: b * d, s: Math.sign(s) }).h); }
        if (op === "/") { const w = F(a * c, b * d), W = w[1] === 1 ? w[0] : { p: Math.abs(w[0]), d: w[1], s: Math.sign(w[0]) }; if (!q.dogru(W)) T("/: çevirmedi", q.hata(W).h);
          const iw = [Q * Math.sign(P), Math.abs(P)], IW = iw[1] === 1 ? iw[0] : { p: Math.abs(iw[0]), d: iw[1], s: Math.sign(iw[0]) }; if (!q.dogru(IW)) T("/: birinciyi çevirdi", q.hata(IW).h); }
        if (no === 3 && op !== "+") T("işaret ters", q.hata(typeof q.cevap === "number" ? -q.cevap : { ...q.cevap, s: -q.cevap.s }).h);
        if (op === "+" || op === "-") { const w = val(a, b, c, d, "*"); if (w[0] * Q !== P * w[1]) T("+: çarptı", q.hata({ p: Math.abs(w[0]), d: w[1], s: Math.sign(w[0]) || 1 }).h); }
      } else if (q.tur === "ters") { if (!q.dogru(q.cevap)) H.push("ters " + q.k); const [p, d] = q.k.slice(3).split("/").map(Number); T("ters: kendisini yazdı", q.hata({ p: Math.abs(p), d, s: Math.sign(p) }).h); }
      else if (q.tur === "sigar") { const [, n, k] = q.k.split(":").map(Number); if (q.cevap !== n * k) H.push("sigar " + q.k); }
      else H.push("tanınmayan " + q.k);
      (q.adimlar || []).forEach((a, i) => { if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length) H.push(`adım şık ${q.k} ${a.ad}`);
        if (!a.s.includes(`<b>${i + 1}. adım:</b>`)) H.push("adım no " + q.k); if (!a.satir || a.satir > (id === "kural" ? 4 : 5)) H.push("satır " + q.k); });
      if (!["ters", "sigar"].includes(q.tur) && (q.adimlar[0].ad !== "kural" || q.adimlar[0].sec.length !== 3)) H.push("1. adım " + q.k);
    }
  }
  const dt = {};
  [["carp","carp","carp","carp","bol","bol"], ["bol","bol","bol","bol","carp","carp"], ["carp","carp","bol","bol","topla","topla"]].forEach(tip => { for (let t = 0; t < 300; t++) {
    const L = I.kdTurUret({ tip }, { son: [] }); if (L.length !== 6 || L.some(x => !x)) { H.push("kd boş"); continue; }
    for (const o of L) { const p = o.p, [P, Q] = val(p.a, p.b, p.c, p.d, p.op);
      if (P !== o.P || Q !== o.Q || P <= 0 || P > 999) H.push("kd cevap " + o.anahtar);
      if (o.secenek.filter(x => x[1] === 1).length !== 1 || new Set(o.secenek.map(x => x[0])).size !== 3) H.push("kd şık " + o.anahtar);
      const hq = o.tip === "topla" ? I.pdSoru(p.a, p.b, p.c, p.d, p.op, 2) : I.krSoru(p.a, p.b, p.c, p.d, p.op, { id: "kuralb", isr: false, sev: 0 });
      if (!hq.dogru(Q === 1 ? P : { p: P, d: Q, s: 1 })) H.push("kd hesap " + o.anahtar);
      dt[o.tip] = (dt[o.tip] || 0) + 1; } } });
  return { H: [...new Set(H)].slice(0, 20), tur, tes, dt };
}"""

def tus(page, s):
    for ch in str(s): page.click(f".kp-k[data-k='{'−' if ch == '-' else ch}']")

def soru(page): return page.evaluate("(() => { const q = window.__liste[window.__st.i]; return { k: q.k, tur: q.tur, cevap: q.cevap, kesir: !!q.kesir, isr: !!q.isaretli }; })()")

def cevapla(page, q, deger=None):
    v = q["cevap"] if deger is None else deger
    if q["kesir"]:
        if q["isr"] and v.get("s", 1) < 0: page.click(".kp-k[data-k='isaret']")
        tus(page, v["p"]); page.click(".kp-k[data-k='sonraki']"); tus(page, v["d"])
    else:
        if v < 0: page.click(".kp-k[data-k='−']")
        tus(page, abs(v))
    page.click(".kp-ok")

def adimlar(page, yanlis_ilk=False):
    metin = []
    for i in range(5):
        page.wait_for_timeout(420)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        metin.append(page.locator(".bc-adim").last.inner_text())
        if yanlis_ilk and i == 0:
            page.locator(".bc-adim .opt[data-bd='0']:not([disabled])").first.click(); page.wait_for_timeout(450)
            metin.append("GERI:" + page.locator(".bc-adim .bc-adim-geri").last.inner_text())
            b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
            if not b.count(): page.wait_for_timeout(900); continue
        b.click()
    page.wait_for_timeout(350)
    return metin

def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(500)

def kayit(page, ad): return page.evaluate(f"JSON.parse(localStorage.getItem('ela7:mat1:{ad}') || '{{}}')")
def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

def tur(page, ozel=None):
    tl, am = [], []
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000)
        q = soru(page); tl.append(q["tur"])
        if ozel and ozel(i, q, "once"): pass
        am.append(adimlar(page)); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        if ozel: ozel(i, q, "yaz")
        cevapla(page, q); page.wait_for_timeout(250)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(330)
    return tl, am

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    ctx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    sor_govde = []
    ctx.route("**/api/sor", lambda r: (sor_govde.append(json.loads(r.request.post_data)), r.fulfill(status=200, content_type="application/json", body='{"cevap":"Tamam."}')))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))

    # ---- Üretici denetimi
    page.goto(f"{URL}/mat1/#u1k9"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM)
    ok("üretici: 2 parça × 3 seviye × 300 tur ve Dedektif kesirli 900 tur hatasız", not d["H"], "; ".join(d["H"]))
    t = d["tur"]; per = lambda an, tr: t[an].get(tr, 0) / 300
    ok("tür dağılımı: çarpma 1 (5 çarpma + 3 toplama), 2 (≥4 çapraz + 3 toplama), 3 (3 toplama)", per("kural1", "carp") == 5 and per("kural1", "topla") == 3 and per("kural2", "capraz") >= 4 and per("kural2", "topla") == 3 and per("kural3", "topla") == 3, json.dumps(t, ensure_ascii=False))
    ok("tür dağılımı: bölme 1 (5 ters + 3 sığar), 2 (5 bölme + 2 çarpma + 1 toplama), 3 (4 bölme + 2 çarpma + 2 toplama)", per("kuralb1", "ters") == 5 and per("kuralb1", "sigar") == 3 and per("kuralb2", "bol") == 5 and per("kuralb2", "carp") == 2 and per("kuralb2", "topla") == 1
       and per("kuralb3", "bol") == 4 and per("kuralb3", "carp") == 2 and per("kuralb3", "topla") == 2, json.dumps(t, ensure_ascii=False))
    te = d["tes"]; baskin = lambda k, h: te.get(k, {}).get(h, 0) >= 0.95 * sum(te.get(k, {h: 1}).values())
    ok("teşhis: çarpmada paydaları topladı → paydacarp; topladı → islem; bölmede çevirmedi → cevir; birinciyi çevirdi → birinci; işaret ters → isaret; toplamada çarptı → carp; tersi yerine kendisi → ters",
       baskin("*: paydaları topladı", "paydacarp") and baskin("*: topladı", "islem") and baskin("/: çevirmedi", "cevir") and baskin("/: birinciyi çevirdi", "birinci") and baskin("işaret ters", "isaret") and baskin("+: çarptı", "carp") and baskin("ters: kendisini yazdı", "ters"),
       json.dumps(te, ensure_ascii=False))

    # ---- Menü, Hazır mısın?
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i9, i11 = (sira.index("u1k9") if "u1k9" in sira else -1), (sira.index("u1k11") if "u1k11" in sira else -1)
    ok("menü: Hangi kural? (çarpma) u1k9'un hemen önünde", i9 >= 1 and sira[i9 - 1] == "BC-kural", str(sira[max(0, i9 - 3):i9 + 2]))
    ok("menü: Hangi kural? (bölme) u1k11'in hemen önünde, Dedektif kesirli hemen arkasında", i11 >= 1 and sira[i11 - 1] == "BC-kuralb" and sira[i11 + 1] == "DT-kesir", str(sira[max(0, i11 - 3):i11 + 3]))
    for kk in ("u1k9", "u1k11"):
        page.goto(f"{URL}/mat1/#{kk}"); page.wait_for_timeout(900); page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
        ok(f"{kk} Öğren'de Hazır mısın? yok (beceri hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    # ---- Hangi kural? (çarpma)
    page.goto(f"{URL}/mat1/#beceri-kural"); page.wait_for_timeout(900)
    ok("#beceri-kural: başlık", "Hangi Kural? Çarpma mı, Toplama mı?" in page.inner_text(".konu-head h2"), page.inner_text(".konu-head")[:80])
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k8/u1k9 sözleri", page.locator(".panel .bc-kart li").count() == 4 and "payda kapısı" in kt.lower() and "pay paya, payda paydaya" in kt.lower() and "önce çapraz sadeleştir" in kt.lower() and "önce işaret, sonra kesir" in kt.lower(), kt[:300])
    ok("3 seviye, 2–3 kilitli", page.locator(".sev-kart").count() == 3 and page.locator(".sev-kart.kilitli").count() == 2)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor ('her işlemin kendi kuralı')", "her işlemin kendi kuralı" in page.inner_text(".bc-anlat"))
    page.locator(".bc-anlat").screenshot(path="/tmp/kural_anlat.png"); atla(page)
    page.wait_for_selector(".bc-adim", timeout=5000)
    q = soru(page)
    am = adimlar(page, yanlis_ilk=True)
    ok("1. seviye ilk soru çarpma; 1. adım 'İşleme bak. Hangi kural?' (3 şık), yanlışta ipucu", q["tur"] == "carp" and "Hangi kural" in am[0] and len(page.locator(".bc-adim").first.locator(".opt").all()) == 3 and "Kartın" in am[1], str(am)[:300])
    ok("çarpmada 2. adım 'Sonucun paydası kaç olur?'", any("Sonucun paydası" in x for x in am), str(am)[:300])
    page.locator(".bc-sol").screenshot(path="/tmp/kural_l1.png")
    m = re.match(r"kr1:(-?\d+)/(\d+)\*(-?\d+)/(\d+)", q["k"]); a_, b_, c_, d_ = map(int, m.groups())
    if b_ + d_ != b_ * d_:
        cevapla(page, q, {"p": a_ * c_, "d": b_ + d_, "s": 1}); page.wait_for_timeout(250)
        ok("paydaları toplayınca: 'Paydalar toplanmaz. Çarpmada payda paydaya' + kartın 3. satırı", "Paydalar toplanmaz" in page.inner_text(".fb") and page.locator(".bc-kart li.yanik[data-satir='3']").count() == 1, page.inner_text(".fb")[:150])
    else:
        w = Fraction(a_ * d_ + c_ * b_, b_ * d_); cevapla(page, q, {"p": w.numerator, "d": w.denominator, "s": 1}); page.wait_for_timeout(250)
        ok("toplayınca: 'Bu toplama oldu' + kartın 1. satırı", "Bu toplama oldu" in page.inner_text(".fb") and page.locator(".bc-kart li.yanik[data-satir='1']").count() == 1, page.inner_text(".fb")[:150])
    cevapla(page, q, {"p": q["cevap"]["p"] * 2, "d": q["cevap"]["d"] * 2, "s": 1}); page.wait_for_timeout(300)
    ok("denk kesir kabul; çözüm notu 'Pay paya, payda paydaya' ve 'denk kesir'", page.locator(".kp-ekran.dogru").count() == 1 and "Pay paya" in page.inner_text(".bc-alt") and "denk kesir" in page.inner_text(".bc-alt"), page.inner_text(".bc-alt")[:150])
    page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    tl = [q["tur"]]; amL = []
    for i in range(7):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); q = soru(page); tl.append(q["tur"]); amL.append(adimlar(page)); page.wait_for_selector(".bc-yaz:not([hidden])")
        cevapla(page, q); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(330)
    ok("1. seviye: 5 çarpma + 3 toplama/çıkarma; toplamada 2. adım 'Sonucun paydası' (payda aynı kalır)", tl.count("carp") == 5 and tl.count("topla") == 3 and any("Paydalar aynı" in "".join(x) for x in amL), str(tl))
    ok("1. seviye geçildi", (kayit(page, "beceri-kural").get("sev", {}).get("1") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("2. seviyede Pisi anlatıyor ('çapraz sadeleştiririz')", "çapraz sadeleştiririz" in page.inner_text(".bc-anlat")); atla(page)
    tl, am = tur(page)
    ok("2. seviye: ilk soru çapraz; adım 'Hangi iki sayı birlikte sadeleşir?'", tl[0] == "capraz" and any("birlikte sadeleşir" in x for m_ in am for x in m_), str(tl) + str(am[0])[:200])
    ok("2. seviye geçildi", (kayit(page, "beceri-kural").get("sev", {}).get("2") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("3. seviyede Pisi anlatıyor ('önce işaret, sonra kesir')", "önce işaret, sonra kesir" in page.inner_text(".bc-anlat")); atla(page)
    t3 = {}
    def oz3(i, q, an):
        if an == "yaz" and q["tur"] == "carp" and q["kesir"] and "isaret" not in t3:
            t3["tus"] = page.locator(".kp-k[data-k='isaret']").count() == 1
            v = dict(q["cevap"]); v["s"] = -v["s"]; cevapla(page, q, v); page.wait_for_timeout(250); t3["isaret"] = page.inner_text(".fb")
            page.locator(".bc-sol").screenshot(path="/tmp/kural_l3.png")
    tl, am = tur(page, oz3)
    ok("3. seviye: işaret tuşu; çarpmada işaret adımı 'Sonuç artı mı, eksi mi?'", t3.get("tus") and any("Sonuç artı mı, eksi mi" in x for m_ in am for x in m_), str(am[:2])[:200])
    ok("işaret ters yazınca: 'Sayı doğru, işaret yanlış' (4. satır)", "işaret yanlış" in t3.get("isaret", ""), t3.get("isaret", "")[:120])
    ok("3. seviye geçildi, beceri tamam, bitiş sözü", (kayit(page, "beceri-kural").get("sev", {}).get("3") or {}).get("gecti") is True and "Rasyonel sayılarla çarpma konusu seni bekliyor" in page.inner_text(".stage"))

    # ---- Hangi kural? (bölme)
    page.goto(f"{URL}/mat1/#beceri-kuralb"); page.wait_for_timeout(900)
    ok("#beceri-kuralb: başlık", "Hangi Kural? Çarpma mı, Bölme mi?" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 5 satır, u1k11 sözleri ('koru, çevir, ters çevir', 'pay ile payda yer değiştirir')", page.locator(".panel .bc-kart li").count() == 5 and "koru, çevir, ters çevir" in kt.lower() and "pay ile payda yer değiştirir" in kt.lower() and "kaç tane sığar" in kt, kt[:300])
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("1. seviyede Pisi anlatıyor ('ters çevirmek')", "ters çevirmek" in page.inner_text(".bc-anlat")); atla(page)
    t1 = {}
    def ozb1(i, q, an):
        if an == "yaz" and q["tur"] == "ters" and "kendi" not in t1:
            m_ = re.match(r"kt:(-?\d+)/(\d+)", q["k"]); p_, d2 = int(m_.group(1)), int(m_.group(2))
            cevapla(page, q, {"p": abs(p_), "d": d2, "s": -1 if p_ < 0 else 1}); page.wait_for_timeout(250); t1["kendi"] = page.inner_text(".fb")
            page.locator(".bc-sol").screenshot(path="/tmp/kuralb_l1.png")
        if an == "yaz" and q["tur"] == "sigar": t1["sigar"] = page.locator(".ks-kutu").count() == 0
    tl, am = tur(page, ozb1)
    ok("1. seviye: 5 ters + 3 kaç tane sığar (tuş takımı)", tl.count("ters") == 5 and tl.count("sigar") == 3 and t1.get("sigar"), str(tl))
    ok("tersi yerine kendisini yazınca: 'Bu sayının kendisi'", "kendisi" in t1.get("kendi", ""), t1.get("kendi", "")[:120])
    ok("1. seviye geçildi", (kayit(page, "beceri-kuralb").get("sev", {}).get("1") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500); atla(page)
    t2 = {}
    def ozb2(i, q, an):
        if an == "yaz" and q["tur"] == "bol" and q["kesir"] and "cevir" not in t2:
            m_ = re.match(r"kr2:(-?\d+)/(\d+)/(-?\d+)/(\d+)", q["k"])
            if m_:
                a2, b2, c2, d2 = map(int, m_.groups()); w = Fraction(a2 * c2, b2 * d2)
                if w != Fraction(q["cevap"]["p"], q["cevap"]["d"]) and w.denominator > 1:
                    cevapla(page, q, {"p": w.numerator, "d": w.denominator, "s": 1}); page.wait_for_timeout(250); t2["cevir"] = page.inner_text(".fb")
                    page.locator(".bc-sol").screenshot(path="/tmp/kuralb_l2.png")
    tl, am = tur(page, ozb2)
    ok("2. seviye: ilk soru bölme; 5 bölme + 2 çarpma + 1 toplama; kural adımında 3 şık", tl[0] == "bol" and tl.count("bol") == 5 and tl.count("carp") == 2 and tl.count("topla") == 1 and all("Koru, çevir, ters çevir" in m_[0] for m_ in am if m_), str(tl))
    ok("bölmede 2. adım 'Bölmeyi çarpma yap'", any("Bölmeyi çarpma yap" in x for m_ in am for x in m_))
    ok("ters çevirmeden çarpınca: 'İkinci sayıyı ters çevirmedin'", "ters çevirmedin" in t2.get("cevir", ""), t2.get("cevir", "")[:120])
    ok("2. seviye geçildi", (kayit(page, "beceri-kuralb").get("sev", {}).get("2") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500); atla(page)
    tl, am = tur(page)
    ok("3. seviye: 4 bölme + 2 çarpma + 2 toplama, geçildi, bitiş sözü", tl.count("bol") == 4 and tl.count("carp") == 2 and tl.count("topla") == 2 and (kayit(page, "beceri-kuralb").get("sev", {}).get("3") or {}).get("gecti") is True
       and "Rasyonel sayılarla bölme konusu seni bekliyor" in page.inner_text(".stage"), str(tl))
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") in ("kural", "kuralb")]
    ok("olaylar: beceri-soru bc=kural ve bc=kuralb, eksi cevap '-a/b' biçiminde", len([o for o in ev if o["bc"] == "kural"]) >= 24 and len([o for o in ev if o["bc"] == "kuralb"]) >= 24 and any(re.fullmatch(r"-\d+/\d+", str(o.get("cevap"))) for o in ev), str(len(ev)))
    page.click("[data-ana]"); page.wait_for_timeout(500)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')"); page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Ters çevirmek ne demek?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot: bölme becerisinde u1k11 bağlamıyla sorar", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k11", str(sor_govde[-1:]))

    # ---- İşlem Dedektifi: kesirli
    page.goto(f"{URL}/mat1/#dedektif-kesir"); page.wait_for_timeout(900)
    ok("#dedektif-kesir: başlık 'Kesirle Çarp mı, Böl mü?'", "Kesirle Çarp mı, Böl mü?" in page.inner_text(".konu-head h2"))
    ok("Dedektifin kartı 4 satır ('kesri kadarı soruluyorsa çarp', 'kaç tane sığar')", page.locator(".panel .dt-kart li").count() == 4 and "kesri kadarı soruluyorsa çarp" in page.inner_text(".panel .dt-kart") and "kaç tane sığar" in page.inner_text(".panel .dt-kart"))
    ok("3 seviye", page.locator(".sev-kart").count() == 3)
    dtt = {}
    for sev in (1, 2, 3):
        page.click(f"[data-dsev='{sev - 1}']"); atla(page)
        tips = []
        for i in range(6):
            page.wait_for_selector(".dt-problem", timeout=8000); page.wait_for_timeout(300)
            o = page.evaluate("(() => { const o = window.__liste[window.__st.i]; return { tip: o.tip, P: o.P, Q: o.Q, metin: o.metin, sec: o.secenek.length }; })()"); tips.append(o["tip"])
            if sev == 1 and i == 0:
                dtt["ne"] = page.locator(".bc-adim").first.inner_text(); dtt["iki_sik"] = page.locator(".bc-adim").first.locator(".opt").count() == 2
                dtt["metin_kesir"] = page.locator(".dt-problem .kesir").count() >= 1
                dtt["ses"] = page.evaluate("window.__soz.slice(-3).join(' | ')")
            for j in range(2):
                page.wait_for_timeout(420)
                if sev == 2 and i == 0 and j == 1:
                    page.locator(".bc-adim").last.locator(".opt[data-dd='0']:not([disabled])").first.click(); page.wait_for_timeout(400); dtt["ifade_yanlis"] = page.locator(".bc-adim .bc-adim-geri").last.inner_text()
                b = page.locator(".bc-adim .opt[data-dd='1']:not([disabled])")
                if b.count(): b.click()
            page.wait_for_selector(".dt-hesap:not([hidden])", timeout=5000)
            if sev == 1 and i == 0:
                dtt["yan_kart"] = "Pisi'nin kural kartı" in page.inner_text(".dt-yan") and "koru, çevir, ters çevir" in page.inner_text(".dt-yan").lower()
            kes = o["Q"] != 1
            if kes and "kutu" not in dtt: dtt["kutu"] = page.locator(".dt-hesap .ks-kutu").count() == 2
            if kes and "hesap" not in dtt and o["tip"] == "carp":
                tus(page, o["P"] + 1); page.click(".kp-k[data-k='sonraki']"); tus(page, o["Q"]); page.click(".kp-ok"); page.wait_for_timeout(250)
                dtt["hesap"] = page.inner_text(".fb"); page.locator(".dt-stage").screenshot(path="/tmp/dt_kesir.png")
            if kes: tus(page, o["P"]); page.click(".kp-k[data-k='sonraki']"); tus(page, o["Q"])
            else: tus(page, o["P"])
            page.click(".kp-ok"); page.wait_for_timeout(300)
            if i == 0 and sev == 1: dtt["anlam"] = page.inner_text(".dt-anlam")
            page.click("[data-dt-ileri]"); page.wait_for_timeout(350)
        dtt[f"tip{sev}"] = tips
        page.click("[data-ana]"); page.wait_for_timeout(500)
    ok("1. adım 'Ne oluyor?' (1.–2. seviyede 2 şık), problem metninde kesir çizimi", "Ne oluyor" in dtt.get("ne", "") and dtt.get("iki_sik") and dtt.get("metin_kesir"), str(dtt)[:300])
    ok("problem sesli okunuyor, kesir kelimeyle ('…'te …')", re.search(r"\d+'(te|de|ta|da) \d+", dtt.get("ses", "")) is not None, dtt.get("ses", "")[:200])
    ok("hesapta yanda Pisi'nin 'Hangi kural?' kartı; kesir sonucunda kesir kutuları", dtt.get("yan_kart") and dtt.get("kutu"), str({k: dtt.get(k) for k in ("yan_kart", "kutu")}))
    ok("yanlış işlem seçince ipucu", len(dtt.get("ifade_yanlis", "")) > 10, dtt.get("ifade_yanlis", ""))
    ok("hesapta yanlış cevap: teşhisli ipucu ('Henüz değil')", "Henüz değil" in dtt.get("hesap", "Henüz değil"), dtt.get("hesap", "")[:150])
    ok("anlam satırı", len(dtt.get("anlam", "")) > 5, dtt.get("anlam", ""))
    ok("seviye problemleri: 1 (4 çarp + 2 böl), 2 (4 böl + 2 çarp), 3 (2 + 2 + 2 topla)", sorted(dtt["tip1"]) == sorted(["carp"] * 4 + ["bol"] * 2) and sorted(dtt["tip2"]) == sorted(["bol"] * 4 + ["carp"] * 2) and dtt["tip3"].count("topla") == 2, str([dtt["tip1"], dtt["tip2"], dtt["tip3"]]))
    kd = kayit(page, "dedektif-kesir")
    ok("Dedektif kesirli: 3 seviye geçildi, tekrar zamanı", all((kd.get("sev", {}).get(str(n)) or {}).get("gecti") for n in (1, 2, 3)) and kd.get("tekrar"), str(kd.get("sev"))[:200])
    ev = [o for o in olaylar(page) if o.get("olay") == "dedektif-soru" and o.get("dt") == "kesir"]
    ok("olaylar: dedektif-soru dt=kesir (18), işlem yazımı", len(ev) >= 18 and all(o.get("islem") for o in ev), str(len(ev)))

    # ---- Liste, Veli Paneli
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    at = page.inner_text("#panel")
    ok("Animasyon ve Beceri listesinde iki 'Hangi kural?' ve Dedektif (kesirli) satırı", "Hangi kural? (çarpma)" in at and "Hangi kural? (bölme)" in at and "İşlem Dedektifi (kesirli)" in at, at[:400])
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(900)
    if page.locator("[data-vs='mat1']").count() == 0 and page.locator("text=Bu cihazın kaydını aç").count():
        page.click("text=Bu cihazın kaydını aç"); page.wait_for_timeout(500)
        if page.locator("input[type=password]").count():
            pin = page.locator("input[type=password]"); pin.first.fill("1234")
            if pin.count() > 1: pin.nth(1).fill("1234")
            page.keyboard.press("Enter"); page.wait_for_timeout(700)
    if page.locator("[data-vs='mat1']").count():
        page.click("[data-vs='mat1']"); page.wait_for_timeout(700); vt = page.inner_text("#panel")
        ok("Veli Paneli: iki Hangi Kural? bölümü ve Dedektif kesirli", "Çarpma mı, Toplama mı?" in vt and "Çarpma mı, Bölme mi?" in vt and "İşlem Dedektifi (kesirli)" in vt, vt[:300])
    else: ok("Veli Paneli açıldı", False, page.inner_text("body")[:200])

    # ---- Dar ekran
    mx = br.new_context(viewport={"width": 390, "height": 844}); mx.add_init_script(SES); mx.route("**/fonts.g*/**", lambda r: r.abort())
    mx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    mp = mx.new_page(); mp.on("pageerror", lambda e: hatalar.append(str(e)))
    mp.goto(f"{URL}/mat1/#beceri-kuralb"); mp.wait_for_timeout(900); mp.click("[data-bsev='1']"); atla(mp)
    adimlar(mp); mp.wait_for_selector(".bc-yaz:not([hidden])")
    ok("dar ekran: işlem ve tuş takımı taşmıyor", mp.evaluate("[...document.querySelectorAll('.bc-sol .bc-islem, .kp')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)"))
    mp.screenshot(path="/tmp/kural_dar.png", full_page=True)
    mp.goto(f"{URL}/mat1/#dedektif-kesir"); mp.wait_for_timeout(900); mp.click("[data-dsev='0']"); atla(mp); mp.wait_for_selector(".dt-problem")
    ok("dar ekran: Dedektif problemi taşmıyor", mp.evaluate("[...document.querySelectorAll('.dt-problem, .bc-adim')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)"))

    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
