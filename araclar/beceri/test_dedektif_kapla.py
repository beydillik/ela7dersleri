"""İşlem Dedektifi "Kapla mı, doldur mu?" testi (u2k5'in arkasında, #dedektif-kapla). Playwright; 17 Aralık 2026.
Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_dedektif_kapla.py [--resim /tmp/dt]
Üretici denetimi: 3 seviye × 400 tur (cevaplar ölçülerden yeniden hesaplanır, işlem şıkları gerçekten hesaplanıp tek doğru mu bakılır, teşhisler).
Arayüz: kısa seviye (hesapsız), işlem + hesap, aynı kutuya iki soru; yanlışta ipucu; tur sonu; Veli Paneli; dar ekran."""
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
  '  window.__I = { klTurUret, klHata, DT_SEV_KP };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')
DENETIM = r"""() => { const I = window.__I, H = [], tes = {}, say = {};
  const he = t => Function("return " + t.replace(/·/g, "*"))(), T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  for (const sv of I.DT_SEV_KP) { let son = []; for (let t = 0; t < 400; t++) {
    const L = I.klTurUret(sv, { son }); son = [...son, ...L.map(x => x.anahtar)].slice(-30);
    if (L.length !== (sv.kisa ? 8 : 6)) H.push("sayı " + sv.no + " " + L.length);
    if (new Set(L.map(x => x.anahtar)).size !== L.length) H.push("tekrar " + sv.no);
    const ds = L.filter(x => x.tip === "doldur" || x.tip === "yer").length; if (ds !== L.length / 2) H.push("denge " + sv.no);
    if (sv.kisa) { if (L[0].tip === "yer") H.push("ilk soru tuzak"); continue; }
    L.forEach((o, i) => { const { a, b, c } = o, V = a * b * c, S = 2 * (a * b + a * c + b * c), r = { doldur: V, kapla: S, kapaksiz: S - a * b }[o.tip];
      if (r !== o.r || he(o.islem) !== r) H.push("cevap " + o.anahtar);
      const d = o.secenek.filter(x => x[1] === 1); if (d.length !== 1 || he(d[0][0]) !== r) H.push("işlem " + o.anahtar);
      if (o.secenek.filter(x => x[1] !== 1).some(x => he(x[0]) === r) || new Set(o.secenek.map(x => x[0])).size !== 3) H.push("şık " + o.anahtar);
      if (r > 999 || /undefined|NaN|null/.test(o.metin + o.soru + o.sonSoz)) H.push("metin " + o.anahtar);
      const h = I.klHata(o); if (o.tip === "doldur") T("doldur: yüzey alanı yazdı", h(S).h); else T(o.tip + ": hacim yazdı", h(V).h);
      if (o.tip === "kapla") T("2 ile çarpmadı", h(S / 2).h); if (o.tip === "kapaksiz") T("üst yüzü de saydı", h(S).h);
      if (sv.no === 3) { const e = L[i % 2 ? i - 1 : i + 1]; if (e.a !== a || e.b !== b || e.c !== c || e.baglam !== o.baglam || (e.tip === "doldur") === (o.tip === "doldur")) H.push("çift " + o.anahtar); } });
    if (sv.no === 3 && L.filter(x => x.tip === "kapaksiz").length !== 1) H.push("kapaksız sayısı"); } }
  return { H: [...new Set(H)].slice(0, 20), tes }; }"""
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
o_ = lambda page: page.evaluate("(() => { const o = window.__liste[window.__st.i]; return {tip: o.tip, r: o.r, V: o.V, S: o.S, baglam: o.baglam}; })()")
def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(400)
kayit = lambda page: page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:dedektif-kapla') || '{}')")
def resim(page, ad):
    if RESIM: page.screenshot(path=f"{RESIM}/{ad}.png", full_page=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    ctx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))
    page.goto(f"{URL}/mat1/#dedektif-kapla"); page.wait_for_timeout(1200)
    d = page.evaluate(DENETIM); te = d["tes"]
    ok("üretici: 3 seviye × 400 tur hatasız", not d["H"], "; ".join(d["H"]))
    b = lambda k, h: te.get(k) and set(te[k]) == {h}
    ok("teşhisler: doldurda yüzey → yuzey, kaplada hacim → hacim, 2 ile çarpmadı → iki, üst yüz → hepsi",
       b("doldur: yüzey alanı yazdı", "yuzey") and b("kapla: hacim yazdı", "hacim") and b("kapaksiz: hacim yazdı", "hacim") and b("2 ile çarpmadı", "iki") and b("üst yüzü de saydı", "hepsi"), json.dumps(te, ensure_ascii=False))
    ok("başlık, 4 satırlık kart, 3 seviye (yalnız 1. açık), beceri önerisi", "Kapla mı, Doldur mu?" in page.inner_text(".konu-head h2") and page.locator(".panel .dt-kart li").count() == 4 and page.locator(".sev-kart").count() == 3
       and page.locator("[data-dsev]").count() == 1 and page.locator(".dt-oneri a[href='#beceri-hacim']").count() == 1)
    resim(page, "kl_ana")
    page.click("[data-dsev='0']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor", page.locator(".bc-anlat").count() == 1 and page.locator(".bc-anlat-gorsel svg").count() >= 1); atla(page)
    for i in range(8):
        o = o_(page)
        if i == 0:
            resim(page, "kl_s1"); adim(page); adim(page, yanlis=1)
            page.wait_for_timeout(300); resim(page, "kl_s1_son")
            ok("kısa seviye: tuş takımı yok, birim yanlışı ipucuyla düzelir", page.locator(".kp-ekran").count() == 0 and page.locator(".dt-anlam").count() == 1, page.inner_text(".dt-stage")[:200])
        elif i == 1: adim(page, yanlis=1); adim(page)
        else: adim(page); adim(page)
        page.wait_for_selector(".bc-ileri:not([hidden])"); page.click("[data-dt-ileri]"); page.wait_for_timeout(200)
    k = kayit(page)["sev"]["1"]["turlar"][0]
    ok("1. seviye turu: 8 soru, ana soruda yanılınca 'birlikte öğrendik'", k["n"] == 8 and k["d"] == 7 and k["i"] == 6, str(k)); resim(page, "kl_tur")
    page.click("[data-yeni]"); atla(page)
    for i in range(6):
        o = o_(page); adim(page); 
        if i == 0: adim(page, yanlis=1); resim(page, "kl_s2")
        else: adim(page)
        page.wait_for_selector(".dt-hesap:not([hidden])"); page.wait_for_timeout(150)
        if i == 1:
            yaz(page, o["S"] if o["tip"] == "doldur" else o["V"])
            ok("hesapta öbür ölçüyü yazınca ipucu ve Pisi kartında satır", "Henüz değil" in page.inner_text(".fb") and page.locator(".dt-yan .bc-kart li.yanik").count() == 1, page.inner_text(".fb")); resim(page, "kl_s2_hata")
        yaz(page, o["r"])
        if i == 2: resim(page, "kl_s2_son")
        page.click("[data-dt-ileri]"); page.wait_for_timeout(200)
    k = kayit(page)["sev"]["2"]["turlar"][0]; ok("2. seviye turu: 6/6 doğru", k["d"] == 6 and k["n"] == 6, str(k))
    page.click("[data-yeni]"); atla(page); bag = []; kap = False
    for i in range(6):
        o = o_(page); bag.append(o["baglam"])
        if i == 1: ok("2. soruda 'Aynı kutu, 2. soru' yazısı", "Aynı kutu, 2. soru" in page.text_content(".dt-stage .kicker"))
        adim(page); adim(page); page.wait_for_selector(".dt-hesap:not([hidden])"); page.wait_for_timeout(150)
        if o["tip"] == "kapaksiz" and not kap: kap = True; resim(page, "kl_s3_kapaksiz")
        yaz(page, o["r"]); page.click("[data-dt-ileri]"); page.wait_for_timeout(200)
    k = kayit(page); ok("3. seviye: 3 kutu × 2 soru, geçti, tekrar zamanı", bag[0] == bag[1] and bag[2] == bag[3] and bag[4] == bag[5] and k["sev"]["3"]["gecti"] and k["tekrar"]["n"] == 0, str(bag))
    soz = " | ".join(page.evaluate("window.__soz")); ok("seslendirme: br² / br³ ham okunmuyor", "br²" not in soz and "br³" not in soz and " br " not in soz and " br," not in soz, soz[:300])
    page.click("[data-ana]"); page.wait_for_timeout(300); page.set_viewport_size({"width": 390, "height": 800}); page.locator("[data-dsev='2']").click(); atla(page); adim(page); page.wait_for_timeout(500)
    resim(page, "kl_dar"); ok("dar ekranda yatay taşma yok", not page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2"))
    page.set_viewport_size({"width": 1366, "height": 768})
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(1000)
    if page.locator("#vkYerel").count(): page.click("#vkYerel"); page.wait_for_timeout(300)
    if page.locator("#pin1").count():
        page.fill("#pin1", "1234")
        if page.locator("#pin2").count(): page.fill("#pin2", "1234")
        page.click("#pinF button"); page.wait_for_timeout(800)
    page.locator("[data-vs='mat1']").first.click(); page.wait_for_timeout(600); vt = page.inner_text("body")
    ok("Veli Paneli: bölüm ve 'yüzleri mi, içi mi' adımı", "Kapla mı, doldur mu?" in vt and "yüzleri mi, içi mi" in vt)
    ok("konsol hatası yok", not hatalar, " | ".join(hatalar[:3])); br.close()
print(f"\n{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
