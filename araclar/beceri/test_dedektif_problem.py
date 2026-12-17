"""İşlem Dedektifi "Kutu, kumaş, akvaryum" testi (u2k8'in arkasında, #dedektif-problem). Playwright; 17 Aralık 2026.
Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_dedektif_problem.py [--resim /tmp/dt]
Üretici denetimi: 3 seviye × 600 tur; cevaplar problemin METNİNDEKİ sayılardan bağımsız hesaplanır (kutu için boşluksuz dizilme de denetlenir).
Arayüz: plan, birim adımı, iki hesap; yanlışta ipucu ve gösterme; tur sonu; Veli Paneli; dar ekran."""
import json, sys
from playwright.sync_api import sync_playwright
URL = "http://localhost:8765"
RESIM = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))
SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
SRC = open("public/ortak/defter.js", encoding="utf-8").read()
SRC = SRC.replace('    KAYIT.olay("dedektif-basla", { seviye: sv.no });', '    KAYIT.olay("dedektif-basla", { seviye: sv.no }); window.__liste = liste; window.__st = st;')
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();',
  '  window.__I = { prTurUret, DT_SEV_PR };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')
DENETIM = r"""() => { const I = window.__I, H = [], say = {}, tes = {};
  const he = t => Function("return " + t.replace(/·/g, "*").replace(/÷/g, "/").replace(/−/g, "-"))(), dz = t => t.replace(/<[^>]+>/g, "").replace(/\u00a0/g, " ");
  const T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  const uz = t => [...t.matchAll(/(\d+) (dm|cm)(?![²³])/g)].map(m => m[2] === "cm" ? +m[1] / 10 : +m[1]);   // hepsi dm
  // metinden bağımsız çözüm
  const coz = o => { const m = dz(o.metin), u = uz(m);
    if (o.tip === "kutu") { const B = u.slice(0, 3), k = u.length === 4 ? [u[3], u[3], u[3]] : u.slice(3, 6); if (!B.every((x, i) => x % k[i] === 0)) H.push("dizilmez " + o.anahtar); return B[0] * B[1] * B[2] / (k[0] * k[1] * k[2]); }
    if (o.tip === "kapla") { const f = +m.match(/(\d+) TL/)[1], [a, c] = u.length === 1 ? [u[0], u[0]] : u; return (2 * a * a + 4 * a * c) * f; }
    if (o.tip === "yuk") return +m.match(/(\d+) (L|dm³) su/)[1] / (u[0] * u[1]);
    if (o.tip === "ekle") return Math.round(u[0] * u[1] * u[3] * 1000);
    if (o.tip === "su") return u[0] * u[1] * u[3];
    const n = [...m.matchAll(/(\d+)/g)].map(x => +x[1]); return n[0] * n[1] / 1000; };
  const DAG = { 1: { kutu: 3, kapla: 3 }, 2: { yuk: 3, ekle: 2, su: 1 }, 3: { kutu: 1, kapla: 2, yuk: 1, ekle: 1, m3: 1 } };
  for (const sv of I.DT_SEV_PR) { let son = []; for (let t = 0; t < 600; t++) {
    const L = I.prTurUret(sv, { son }); son = [...son, ...L.map(x => x.anahtar)].slice(-30);
    const d = {}; L.forEach(o => d[o.tip] = (d[o.tip] || 0) + 1); if (Object.keys(DAG[sv.no]).some(k => d[k] !== DAG[sv.no][k]) || L.length !== 6) H.push("dağılım " + sv.no + JSON.stringify(d));
    if (new Set(L.map(x => x.anahtar)).size !== 6) H.push("tekrar " + sv.no);
    if (sv.no === 3) { const f = L.filter(o => !o.ayni).length; say["farkli" + f] = (say["farkli" + f] || 0) + 1; if (f < 2 || f > 4) H.push("birim dengesi " + f); }
    for (const o of L) { const h1 = o.hesap[0], h2 = o.hesap[1], m = dz(o.metin);
      if (coz(o) !== o.r || h2.r !== o.r) H.push(`cevap ${o.anahtar}: ${coz(o)} ≠ ${o.r}`);
      for (const h of o.hesap) { if (he(h.islem) !== h.r) H.push("işlem " + o.anahtar); if (!Number.isInteger(h.r) || h.r < 1 || h.r > 99999) H.push("aralık " + o.anahtar);
        for (const v of [1, h.r + 1, h1.r, 2 * h.r, 10 * h.r]) if (v !== h.r) { const x = h.hata(v); if (!x || !x.h || !x.m || !x.satir || /undefined|NaN/.test(x.m)) H.push("teşhis " + o.anahtar); } }
      if (o.plan.filter(x => x[1] === 1).length !== 1 || new Set(o.plan.map(x => x[0])).size !== 3 || o.plan.some(x => !x[1] && !x[2])) H.push("plan " + o.anahtar);
      if (/undefined|NaN|null/.test(m + o.soru + o.sonSoz + o.svg + JSON.stringify(o.hesap) + o.plan.join())) H.push("metin " + o.anahtar);
      const b = new Set([...(dz(o.metin + " " + o.soru)).matchAll(/(?:\d |kaç )(dm|cm|L|litre|m³)/g)].map(x => x[1] === "litre" ? "L" : x[1]));   // dm², dm³ → dm sayılır
      if (sv.no === 3 && (b.size > 1) === o.ayni) H.push("birim adımı " + o.anahtar + [...b]);
      if (!o.ayni && !o.cevir) H.push("çevirme notu " + o.anahtar);
      if (o.tip === "kapla") { const a = o.hesap[0]; T("kapla: fiyatı ekledi", h2.hata(h1.r + o.r / h1.r).h); }
      if (o.tip === "kutu") T("kutu: hacimde kaldı", h2.hata(h1.r).h);
      if (o.tip === "ekle") T("ekle: taban alanında kaldı", h2.hata(h1.r).h);
      if (o.tip === "m3") T("m3: litrede kaldı", h2.hata(h1.r).h); } } }
  return { H: [...new Set(H)].slice(0, 20), tes, say }; }"""
def adim(page, yanlis=0):
    page.wait_for_timeout(450); k = page.locator(".bc-adim").last
    for _ in range(yanlis):
        y = k.locator(".opt[data-dd='0']:not([disabled])")
        if y.count(): y.first.click(); page.wait_for_timeout(120)
    d = k.locator(".opt[data-dd='1']:not([disabled])")
    if d.count(): d.first.click()
    page.wait_for_timeout(200 if not yanlis else 950)
def yaz(page, v):
    for ch in str(v): page.click(f".kp-k[data-k='{ch}']")
    page.click(".kp-ok"); page.wait_for_timeout(150)
o_ = lambda page: page.evaluate("(() => { const o = window.__liste[window.__st.i]; return {tip: o.tip, r: o.r, ayni: o.ayni, h: o.hesap.map(h => h.r)}; })()")
def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(400)
kayit = lambda page: page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:dedektif-problem') || '{}')")
def resim(page, ad):
    if RESIM: page.screenshot(path=f"{RESIM}/{ad}.png", full_page=True)
def hesap(page, o, n=0):
    page.wait_for_selector(".dt-hesap:not([hidden]) .kp-ok"); yaz(page, o["h"][0]); page.wait_for_timeout(850); yaz(page, o["h"][1]); page.wait_for_selector(".bc-ileri:not([hidden])")
ileri = lambda page: (page.click("[data-dt-ileri]"), page.wait_for_timeout(250))

with sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    ctx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))
    page.goto(f"{URL}/mat1/#dedektif-problem"); page.wait_for_timeout(1200)
    d = page.evaluate(DENETIM); te = d["tes"]; print("  farklı birimli soru dağılımı:", d["say"])
    ok("üretici: 3 seviye × 600 tur hatasız (cevaplar metinden hesaplandı)", not d["H"], "; ".join(d["H"]))
    b = lambda k, h: te.get(k) and set(te[k]) == {h}
    ok("teşhisler: fiyatı ekledi → topla, hacimde/alanda kaldı → yarim, litrede kaldı → birim",
       b("kapla: fiyatı ekledi", "topla") and b("kutu: hacimde kaldı", "yarim") and b("ekle: taban alanında kaldı", "yarim") and b("m3: litrede kaldı", "birim"), json.dumps(te, ensure_ascii=False))
    ok("başlık, 5 satırlık kart, 3 seviye (yalnız 1. açık), 'Kapla mı, doldur mu?' önerisi", "Kutu, Kumaş, Akvaryum" in page.inner_text(".konu-head h2") and page.locator(".panel .dt-kart li").count() == 5 and page.locator(".sev-kart").count() == 3
       and page.locator("[data-dsev]").count() == 1 and page.locator(".dt-oneri a[href='#dedektif-kapla']").count() == 1)
    ok("menüde u2k8'den hemen sonra", page.evaluate("(() => { const a = [...document.querySelectorAll('#yan .yan-tam .topic')].map(x => x.textContent); const i = a.findIndex(x => x.includes('Yüzey Alanı ve Hacim Problemleri')); return i >= 0 && a.slice(i + 1, i + 3).some(x => x.includes('Kutu, kumaş, akvaryum')); })()"))
    resim(page, "pr_ana")
    page.click("[data-dsev='0']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor", page.locator(".bc-anlat").count() == 1 and page.locator(".bc-anlat-gorsel svg").count() >= 1); atla(page)
    for i in range(6):
        o = o_(page)
        if i == 0: resim(page, "pr_s1")
        if i == 1: adim(page); adim(page, yanlis=1)
        elif i == 2: adim(page); adim(page, yanlis=2)
        else: adim(page); adim(page)
        if i == 0:
            page.wait_for_selector(".kp-ok"); yaz(page, 1); ok("1. hesapta yanlış: ipucu ve kartta tek satır yanar", "Henüz değil" in page.inner_text(".fb") and page.locator(".dt-yan .bc-kart li.yanik").count() == 1, page.inner_text(".fb")); resim(page, "pr_s1_hata")
            yaz(page, o["h"][0]); page.wait_for_timeout(850); ok("ara bilgi yazılı kalır, 2. hesap açılır", "2. hesap" in page.inner_text(".bc-yaz-not") and "✓" in page.inner_text(".dt-ara")); resim(page, "pr_s1_h2")
            yaz(page, o["h"][1]); page.wait_for_selector(".bc-ileri:not([hidden])"); resim(page, "pr_s1_son")
        elif i == 3:
            page.wait_for_selector(".kp-ok"); yaz(page, 1); yaz(page, 1); ok("ara bilgi iki yanlışta gösterilir", "Birlikte gördük" in page.inner_text(".fb")); page.wait_for_timeout(1950)
            yaz(page, o["h"][1]); page.wait_for_selector(".bc-ileri:not([hidden])")
        else: hesap(page, o)
        ileri(page)
    k = kayit(page)["sev"]["1"]["turlar"][0]; ok("1. seviye turu: 6 soru; plan ya da ara bilgi gösterilince sayılmaz (4), ilk seferde 2", k["n"] == 6 and k["d"] == 4 and k["i"] == 2, str(k)); resim(page, "pr_tur")
    page.click("[data-tekrar]"); atla(page)
    if True:
        for i in range(6): o = o_(page); adim(page); adim(page); hesap(page, o); ileri(page)
        page.click("[data-yeni]"); atla(page)
    gor = set()
    for i in range(6):
        o = o_(page); adim(page); adim(page); page.wait_for_selector(".kp-ok")
        if o["tip"] not in gor: gor.add(o["tip"]); resim(page, "pr_s2_" + o["tip"])
        hesap(page, o); ileri(page)
    k = kayit(page)["sev"]["2"]["turlar"][0]; ok("2. seviye turu: 6/6", k["d"] == 6 and k["i"] == 6 and gor == {"yuk", "ekle", "su"}, str(k))
    page.click("[data-yeni]"); atla(page); gor = set(); bir = None
    for i in range(6):
        o = o_(page); adim(page); page.wait_for_timeout(450)
        if i == 0: ok("3. seviyede 'Birimler aynı mı?' adımı", "Birimler aynı mı?" in page.locator(".bc-adim").last.inner_text())
        adim(page); page.wait_for_selector(".kp-ok")
        if not o["ayni"]: ok(f"farklı birimde çevirme notu ({o['tip']})", "çevir" in page.inner_text(".dt-ara").lower())
        if o["tip"] not in gor: gor.add(o["tip"]); resim(page, "pr_s3_" + o["tip"])
        hesap(page, o); ileri(page)
    k = kayit(page); ok("3. seviye: 6/6, geçti, tekrar zamanı", k["sev"]["3"]["gecti"] and k["sev"]["3"]["turlar"][0]["i"] == 6 and k["tekrar"]["n"] == 0, str(k["sev"]["3"]))
    soz = " | ".join(page.evaluate("window.__soz")); ok("seslendirme: dm², dm³, cm³, m³ ham okunmuyor", not any(x in soz for x in ["²", "³", "undefined", "<", "÷"]), next((s for s in soz.split(" | ") if any(x in s for x in ["²", "³", "<", "÷"])), ""))
    page.click("[data-ana]"); page.wait_for_timeout(300); page.set_viewport_size({"width": 390, "height": 800}); page.locator("[data-dsev='2']").click(); atla(page); adim(page); page.wait_for_timeout(500); adim(page); page.wait_for_selector(".kp-ok")
    resim(page, "pr_dar"); ok("dar ekranda yatay taşma yok", not page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2"))
    page.set_viewport_size({"width": 1366, "height": 768})
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(1000)
    if page.locator("#vkYerel").count(): page.click("#vkYerel"); page.wait_for_timeout(300)
    if page.locator("#pin1").count():
        page.fill("#pin1", "1234")
        if page.locator("#pin2").count(): page.fill("#pin2", "1234")
        page.click("#pinF button"); page.wait_for_timeout(800)
    page.locator("[data-vs='mat1']").first.click(); page.wait_for_timeout(600); vt = page.inner_text("body")
    ok("Veli Paneli: bölüm ve 'planı seçmek' adımı", "Dedektif: Kutu, kumaş, akvaryum" in vt and "planı seçmek" in vt)
    ok("konsol hatası yok", not hatalar, " | ".join(hatalar[:3])); br.close()
print(f"\n{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
