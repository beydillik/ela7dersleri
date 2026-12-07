"""Matematik — Beceri "Üs = kaç kere çarpılır" (u1k10 Üslü İfadeler'in önünde) testi. Playwright; 7 Aralık 2026.
Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_beceri_us.py
Test kopyasında defter.js'e iki satır eklenir (window.__liste / window.__st), cevaplar sorunun kendisinden alınır.
Üretici denetimi: 3 seviye × 400 tur (cevap = üs hesabı, değer ≤ 999, kesirde denk kabul, adım şıkları tek doğru ve farklı, adım numaraları,
kartın satırları 1–4, tür dağılımı, tipik yanlışların teşhisi: 5·4 → carp, işaret ters → isaret, parantezsiz +9 → parantez, paydasız → payda, çarpı işaretini saydı → nokta)."""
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
  '  window.__I = { usTurUret };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const I = window.__I, H = [], tur = {}, tes = {};
  const T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  for (const no of [1, 2, 3]) for (let t = 0; t < 400; t++) {
    const L = I.usTurUret(no, { son: [] });
    if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(no + " soru sayısı/tekrar");
    tur[no] = tur[no] || {}; L.forEach(q => tur[no][q.tur] = (tur[no][q.tur] || 0) + 1);
    for (const q of L) {
      let m;
      if ((m = q.k.match(/^us\d:(p?)(-?\d+)\^(\d+)$/))) {
        const par = !m[1], a = +m[2], n = +m[3], V = par ? a ** n : -(Math.abs(a) ** n);
        if (q.cevap !== V || Math.abs(V) > 999) H.push("cevap " + q.k);
        if (no === 1 && a < 0) H.push("eksi erken " + q.k);
        if (Math.abs(a) > 1 && n > 1 && Math.abs(a) * n !== Math.abs(V)) T("taban·üs", q.hata(Math.sign(V) * Math.abs(a) * n).h);
        if (V !== 0 && (a < 0 || !par)) T(par ? "işaret ters" : "parantezsiz +", q.hata(-V).h);
      } else if ((m = q.k.match(/^uu:(\d+)\^(\d+)$/))) { if (q.cevap !== +m[2]) H.push("üs " + q.k); T("çarpı saydı", q.hata(+m[2] - 1).h); }
      else if ((m = q.k.match(/^ua:(\d+)\^(\d+):(us|taban)$/))) { if (q.cevap !== (m[3] === "us" ? +m[2] : +m[1])) H.push("ad " + q.k); }
      else if ((m = q.k.match(/^uo:(\d+)\^(\d+)$/))) { if (q.cevap !== (+m[1]) ** (+m[2])) H.push("özel " + q.k); }
      else if ((m = q.k.match(/^ud:(\d+)\*(\d+)$/))) { if (q.cevap !== m[1] * m[2]) H.push("düz " + q.k); T("düzde üs aldı", q.hata((+m[1]) ** (+m[2])).h); }
      else if ((m = q.k.match(/^uk\d:(-?\d+)\/(\d+)\^(\d+)$/))) {
        const p = +m[1], d = +m[2], n = +m[3], P = (p < 0 && n % 2 ? -1 : 1) * Math.abs(p) ** n, Q = d ** n, c = q.cevap;
        if (c.s * c.p * Q !== P * c.d || !q.dogru(c) || Q > 999) H.push("kesir " + q.k);
        if (!q.dogru({ p: c.p * 2, d: c.d * 2, s: c.s })) H.push("denk " + q.k);
        if (!q.isaretli) H.push("işaretsiz " + q.k);
        if (d ** n !== d) T("paydasız", q.hata({ p: Math.abs(p) ** n, d, s: Math.sign(P) }).h);
        if (p < 0) T("kesir işaret ters", q.hata({ ...c, s: -c.s }).h);
      } else H.push("tanınmayan " + q.k);
      (q.adimlar || []).forEach((a, i) => { if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length) H.push(`adım şık ${q.k} ${a.ad}`);
        if (!a.s.includes(`<b>${i + 1}. adım:</b>`)) H.push("adım no " + q.k); if (!a.satir || a.satir > 4) H.push("satır " + q.k); if (!a.ipucu || !a.sonra) H.push("ipucu/sonra " + q.k);
        if (i > 0 && /<sup|kesir/.test(a.s) && !a.ses) H.push("adım sesi " + q.k); });
      if (!q.ses || /<|\[\[/.test(q.ses)) H.push("ses " + q.k);
      const ht = q.hata(typeof q.cevap === "number" ? q.cevap + 7 : { p: q.cevap.p + 1, d: q.cevap.d, s: q.cevap.s }); if (!ht.h || !ht.m || ht.satir > 4 || /<|\[\[/.test(ht.m)) H.push("teşhis " + q.k);
      const sn = q.son(1, null); if (!sn.html) H.push("son " + q.k);
    }
  }
  return { H: [...new Set(H)].slice(0, 20), tur, tes };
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

    page.goto(f"{URL}/mat1/#u1k10"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM)
    ok("üretici: 3 seviye × 400 tur hatasız", not d["H"], "; ".join(d["H"]))
    t = d["tur"]; per = lambda no, tr: t[str(no)].get(tr, 0) / 400
    ok("tür dağılımı: 1 (4 değer + üs + taban/üs + özel + düz), 2 (5 eksi + 2 parantezsiz + 1 değer), 3 (5 kesir + 2 eksi kesir + 1 eksi taban)",
       per(1, "deger") == 4 and per(1, "us") == 1 and per(1, "ad") == 1 and per(1, "ozel") == 1 and per(1, "duz") == 1
       and per(2, "eksi") == 5 and per(2, "parantez") == 2 and per(2, "deger") == 1 and per(3, "kesir") == 5 and per(3, "kesireksi") == 2 and per(3, "eksi") == 1, json.dumps(t, ensure_ascii=False))
    te = d["tes"]; baskin = lambda k, h: te.get(k, {}).get(h, 0) >= 0.95 * sum(te.get(k, {h: 1}).values())
    ok("teşhis: taban·üs → carp; işaret ters → isaret; parantezsiz + → parantez; paydasız → payda; çarpı işaretini saydı → nokta; düzde üs → duz",
       baskin("taban·üs", "carp") and baskin("işaret ters", "isaret") and baskin("parantezsiz +", "parantez") and baskin("paydasız", "payda") and baskin("çarpı saydı", "nokta") and baskin("düzde üs aldı", "duz") and baskin("kesir işaret ters", "isaret"),
       json.dumps(te, ensure_ascii=False))

    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i10 = sira.index("u1k10") if "u1k10" in sira else -1
    ok("menü: Üs = kaç kere çarpılır u1k10'un hemen önünde (u1k9'dan sonra)", i10 >= 2 and sira[i10 - 1] == "BC-us" and sira[i10 - 2] == "u1k9", str(sira[max(0, i10 - 3):i10 + 2]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k10 Öğren'de Hazır mısın? yok (beceri hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    page.goto(f"{URL}/mat1/#beceri-us"); page.wait_for_timeout(900)
    ok("#beceri-us: başlık", "Üs = Kaç Kere Çarpılır?" in page.inner_text(".konu-head h2"), page.inner_text(".konu-head")[:80])
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k10 sözleri", page.locator(".panel .bc-kart li").count() == 4 and "Kaç kere çarpıldı? Üste yaz." in kt and "değildir" in kt and "çift üs artı, tek üs eksi" in kt and "pay da payda da kuvvetlenir" in kt.lower() and "Parantez yoksa eksi dışarıda" in kt and "1 hep 1, 0 hep 0" in kt, kt[:400])
    page.locator(".panel .bc-kart").screenshot(path="/tmp/us_kart.png")
    ok("3 seviye, 2–3 kilitli", page.locator(".sev-kart").count() == 3 and page.locator(".sev-kart.kilitli").count() == 2)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor ('üslü ifade')", "üslü ifade" in page.inner_text(".bc-anlat"))
    page.locator(".bc-anlat").screenshot(path="/tmp/us_anlat.png"); atla(page)
    page.wait_for_selector(".bc-adim", timeout=5000)
    q = soru(page)
    am = adimlar(page, yanlis_ilk=True)
    ok("1. seviye ilk soru değer; 1. adım 'Uzun yaz' (3 şık), yanlışta 'Kartın 2. satırına bak'", q["tur"] == "deger" and "Uzun yaz" in am[0] and "Kartın 2. satırına" in am[1], str(am)[:300])
    page.locator(".bc-sol").screenshot(path="/tmp/us_l1.png")
    m = re.match(r"us1:(\d+)\^(\d+)", q["k"]); a_, n_ = int(m.group(1)), int(m.group(2))
    cevapla(page, q, a_ * n_); page.wait_for_timeout(250)
    ok("taban · üs yazınca: 'Üs çarpılmaz!' + kartın 2. satırı yanar", "Üs çarpılmaz" in page.inner_text(".fb") and page.locator(".bc-kart li.yanik[data-satir='2']").count() == 1, page.inner_text(".fb")[:150])
    cevapla(page, q); page.wait_for_timeout(300)
    ok("doğru: çözümde uzun yazılış ve 'İkişer ikişer'", page.locator(".kp-ekran.dogru").count() == 1 and "İkişer ikişer" in page.inner_text(".bc-alt"), page.inner_text(".bc-alt")[:200])
    page.locator(".bc-sol").screenshot(path="/tmp/us_l1_cozum.png")
    page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    tl = [q["tur"]]; t1 = {}
    for i in range(7):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); q = soru(page); tl.append(q["tur"])
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        if q["tur"] == "us" and "nokta" not in t1:
            cevapla(page, q, q["cevap"] - 1); page.wait_for_timeout(250); t1["nokta"] = page.inner_text(".fb"); page.locator(".bc-sol").screenshot(path="/tmp/us_l1_us.png")
        cevapla(page, q); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(330)
    ok("1. seviye: 4 değer + üs + taban/üs + özel + düz", sorted(tl) == sorted(["deger"] * 4 + ["us", "ad", "ozel", "duz"]), str(tl))
    ok("üste çarpı işaretlerini sayınca: 'Çarpı işaretlerini saydın'", "Çarpı işaretlerini saydın" in t1.get("nokta", ""), t1.get("nokta", "")[:120])
    ok("1. seviye geçildi", (kayit(page, "beceri-us").get("sev", {}).get("1") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("2. seviyede Pisi anlatıyor ('parantez içine')", "parantez içine" in page.inner_text(".bc-anlat")); atla(page)
    t2 = {}
    def oz2(i, q, an):
        if an == "yaz" and q["tur"] == "eksi" and "isaret" not in t2:
            cevapla(page, q, -q["cevap"]); page.wait_for_timeout(250); t2["isaret"] = page.inner_text(".fb"); page.locator(".bc-sol").screenshot(path="/tmp/us_l2.png")
        if an == "yaz" and q["tur"] == "parantez" and "par" not in t2:
            cevapla(page, q, -q["cevap"]); page.wait_for_timeout(250); t2["par"] = page.inner_text(".fb"); page.locator(".bc-sol").screenshot(path="/tmp/us_l2_par.png")
    tl, am = tur(page, oz2)
    ok("2. seviye: ilk soru eksi taban; adım 'Sonuç artı mı, eksi mi?' ve 'Parantez var mı?'", tl[0] == "eksi" and any("Sonuç artı mı, eksi mi" in x for m_ in am for x in m_) and any("Parantez var mı" in x for m_ in am for x in m_), str(tl))
    ok("işaret ters: 'Üs … çift/tek' teşhisi; parantezsizde artı yazınca 'Parantez yok'", ("çift" in t2.get("isaret", "") or "tek" in t2.get("isaret", "")) and "Parantez yok" in t2.get("par", ""), str(t2)[:200])
    ok("2. seviye geçildi", (kayit(page, "beceri-us").get("sev", {}).get("2") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("3. seviyede Pisi anlatıyor ('pay da payda da kuvvetlenir')", "pay da payda da kuvvetlenir" in page.inner_text(".bc-anlat")); atla(page)
    t3 = {}
    def oz3(i, q, an):
        if an == "yaz" and q["tur"] == "kesir" and "payda" not in t3:
            m_ = re.match(r"uk3:(-?\d+)/(\d+)\^(\d+)", q["k"]); p_, d_, n2 = map(int, m_.groups())
            if d_ ** n2 != d_ and abs(p_) ** n2 != q["cevap"]["p"] * 0 + abs(p_) ** n2 * 0 + -1:
                cevapla(page, q, {"p": abs(p_) ** n2, "d": d_, "s": 1}); page.wait_for_timeout(250); t3["payda"] = page.inner_text(".fb"); page.locator(".bc-sol").screenshot(path="/tmp/us_l3.png")
            t3["tus"] = page.locator(".kp-k[data-k='isaret']").count() == 1
    tl, am = tur(page, oz3)
    ok("3. seviye: 5 kesir + 2 eksi kesir + 1 eksi taban, işaret tuşu, 'Uzun yaz' adımı", sorted(tl) == sorted(["kesir"] * 5 + ["kesireksi"] * 2 + ["eksi"]) and t3.get("tus") and any("Uzun yaz" in x for m_ in am for x in m_), str(tl))
    ok("paydayı kuvvetlendirmeyince: 'Paydayı da kuvvetle'", "Paydayı da kuvvetle" in t3.get("payda", ""), t3.get("payda", "")[:120])
    ok("3. seviye geçildi, beceri tamam, bitiş sözü", (kayit(page, "beceri-us").get("sev", {}).get("3") or {}).get("gecti") is True and "Üslü ifadeler konusu seni bekliyor" in page.inner_text(".stage"))
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") == "us"]
    ok("olaylar: beceri-soru bc=us (≥24), kesirli cevap 'a/b' biçiminde", len(ev) >= 24 and any(re.fullmatch(r"-?\d+/\d+", str(o.get("cevap"))) for o in ev), str(len(ev)))
    page.click("[data-ana]"); page.wait_for_timeout(500)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')"); page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Üs ne demek?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot: üs becerisinde u1k10 bağlamıyla sorar", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k10", str(sor_govde[-1:]))

    # Dar ekran ve Animasyon ve Beceri sayfası
    page.set_viewport_size({"width": 390, "height": 800}); page.goto(f"{URL}/mat1/#beceri-us"); page.wait_for_timeout(800)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500); atla(page); page.wait_for_selector(".kp-ok", state="attached", timeout=8000)
    gen = page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
    page.screenshot(path="/tmp/us_dar.png", full_page=True)
    ok("dar ekranda yatay taşma yok", gen)
    page.set_viewport_size({"width": 1366, "height": 768}); page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    ok("Animasyon ve Beceri sayfasında 'us' satırı", page.locator("[data-sbeceri='us']").count() == 1)
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(800)
    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()
print(f"\n{sum(SONUC)} / {len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
