"""Matematik 2. dönem "Sözden ifadeye" (u8k5 önünde, #beceri-soz) ve "Terazi" (u8k6 önünde, #beceri-terazi) becerileri testi; yeniden önerilen "payda" (u8k7). 28 Aralık 2026.
Playwright. Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_beceri_denklem.py [--resim /tmp/denk]
Üretici denetimi: 2 beceri × 3 seviye × 400 tur; şıkların hepsi sayı konarak hesaplanır (doğru şık söze uyar, yanlışlar başka sonuç verir), denklemde bulunan değer yerine konur.
Arayüz: kart, Pisi anlatıyor, her seviyeden bir tur, kayıt, harfli kesir okunuşu ve çizimi, dar ekran, konsol hatası."""
import json, os, sys
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
RESIM = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
if RESIM: os.makedirs(RESIM, exist_ok=True)
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
SRC = open("public/ortak/defter.js", encoding="utf-8").read()
SRC = SRC.replace("const st = { i: 0, sonuc: [], t0: simdi() };", "const st = { i: 0, sonuc: [], t0: simdi() }; window.__liste = liste; window.__st = st;")
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();', '  window.__I = { szTurUret, trTurUret, mathSay, fx, sesMetin };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const H = [], tur = {}, tes = {}, T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  const deg = (s, x) => Function("return " + s.replace(/−/g, "-").replace(/÷/g, "/").replace(/·/g, "*").replace(/(\d)([a-z(])/g, "$1*$2").replace(/[a-z]/g, `(${x})`))();
  const PAY = { "yarısı": 2, "üçte biri": 3, "dörtte biri": 4 }, uyg = (v, o) => { let m; for (const p in PAY) if (o.startsWith(p.slice(0, -1))) return v / PAY[p]; m = o.match(/^(\d+) (.)/); const s = +m[1]; return m[2] === "f" ? v + s : m[2] === "e" ? v - s : v * s; };
  const ortak = (ad, no, q) => {
    const t = ad + no; tur[t] = tur[t] || {}; tur[t][q.tur] = (tur[t][q.tur] || 0) + 1;
    if (!q.ses || /<|\[\[|undefined/.test(q.ses)) H.push("ses " + q.k);
    if (/undefined|NaN|null|\+ −|− −|nın\b.*ğın/.test(q.html + q.son(1).html + JSON.stringify(q.adimlar))) H.push("metin " + q.k);
    for (const a of q.adimlar) if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length || !a.ipucu || !a.sonra || !a.satir) H.push("adım " + q.k + JSON.stringify(a));
    const den = q.secim ? q.secim.map(x => x[1]).filter(x => x !== q.cevap) : [q.cevap + 1, -q.cevap, 0, 99].filter(x => x !== q.cevap);
    for (const v of den) { const e = q.hata(v); if (!e.h || !e.m || !e.satir || /<|undefined|NaN/.test(e.m)) H.push("teşhis " + q.k + v); if (q.secim) T(v, e.h); }
    if (q.secim && (q.secim.length !== 3 || new Set(q.secim.map(x => x[0])).size !== 3 || q.secim.filter(x => x[1] === "d").length !== 1)) H.push("şık " + q.k + JSON.stringify(q.secim)); };
  for (const no of [1, 2, 3]) for (let t = 0; t < 400; t++) {
    for (const ad of ["soz", "terazi"]) { const L = window.__I[ad === "soz" ? "szTurUret" : "trTurUret"](no, { son: [] });
      if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(ad + no + " soru sayısı/tekrar " + L.length);
      for (const q of L) { ortak(ad, no, q);
        if (ad === "soz") {   // sözü bağımsız oku: ifadeyle karşılaştır
          const c = q.html.match(/normal">([^<]*)</)[1]; let f;
          if (q.tur === "durum") { let m; f = (m = c.match(/(\d+)(?: TL)? (fazla|eksik)/)) ? x => m[2] === "fazla" ? x + +m[1] : x - m[1] : (m = c.match(/(\d+) katı/)) ? x => x * m[1] : x => uyg(x, Object.keys(PAY).find(p => c.includes(p))); }
          else { const m = c.replace(/ \d+ ediyor\.$/, "").match(/^Bir sayının (.+?)(?:n[ıi]n (.+))?$/); f = x => { const v = uyg(x, m[1]); return m[2] ? uyg(v, m[2]) : v; }; }
          for (const [y, v] of q.secim) { const e = y.split(" = ")[0], es = [7, 23, 60].every(x => Math.abs(deg(e, x) - f(x)) < 1e-9); if (es !== (v === "d")) H.push(`söz ${c} | ${y} ${v}`); }
          if (q.tur === "denklem") { const r = +q.cevapYaz.split(" = ")[1]; let bul = 0; for (let x = 1; x < 99; x++) if (f(x) === r) bul++; if (bul !== 1) H.push("denklem çözümü " + c); }
        } else {
          const S = q.k.split(":")[1], [sol, sag] = S.split(" = "), sg = +sag.replace("−", "-"), koy = x => Math.abs(deg(sol, x) - sg) < 1e-9;
          if (no > 1) { if (!Number.isInteger(q.cevap) || !koy(q.cevap) || koy(q.cevap + 1)) H.push("cevap " + q.k + " " + q.cevap); if (Math.abs(sg) > 200) H.push("büyük " + q.k); }
          else { let x = null; for (let i = 1; i < 200; i++) if (koy(i)) x = i; if (x === null) H.push("çözüm yok " + q.k); }
          if (no === 3 && q.adimlar.length === 2) { const m = sol.match(/^(\d+)[a-z]/); T("yarım", q.hata(q.cevap * m[1]).h); }
          if (no === 2) T(q.tur === "eksiharf" ? "eksi harf" : "eksi işaret", q.hata(-q.cevap).h); }
      } } }
  return { H: [...new Set(H)].slice(0, 25), tur, tes };
}"""

def soru(page): return page.evaluate("(() => { const q = window.__liste[window.__st.i]; return { k: q.k, tur: q.tur, cevap: q.cevap }; })()")
def adimlar(page):
    for i in range(4):
        page.wait_for_timeout(420); b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        b.click()
    page.wait_for_timeout(300)
def yaz(page, v):
    for ch in str(v).replace("-", "−"): page.click(f".kp-k[data-k='{ch}']")
    page.click(".kp-ok")
def tur(page, no):
    gorulen = set(); denendi = False
    for i in range(8):
        page.wait_for_selector("[data-bc-ileri]", state="attached", timeout=8000); q = soru(page)
        yeni = q["tur"] not in gorulen; gorulen.add(q["tur"])
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        if RESIM and yeni: page.screenshot(path=f"{RESIM}/s{no}_{q['tur']}.png", full_page=True)
        if q["cevap"] == "d":
            page.click(f".bc-son-opts .opt[data-sv='{q['cevap']}']"); page.wait_for_timeout(250)
            if page.locator(".fb.ok").count() != 1: ok(f"doğru sayıldı {q}", False)
            if RESIM and yeni: page.screenshot(path=f"{RESIM}/g{no}_{q['tur']}.png", full_page=True)
            page.click("[data-bc-ileri]"); page.wait_for_timeout(300); continue
        if not denendi:
            denendi = True; yaz(page, q["cevap"] + 1); page.wait_for_timeout(250)
            ok(f"{no}. seviye: yanlış cevapta ipucu ve kart satırı", page.locator(".fb.hint").count() == 1 and page.locator(".bc-kart li.yanik").count() == 1)
        yaz(page, q["cevap"]); page.wait_for_timeout(250)
        if page.locator(".fb.ok").count() != 1: ok(f"doğru sayıldı {q}", False)
        if RESIM and yeni: page.screenshot(path=f"{RESIM}/g{no}_{q['tur']}.png", full_page=True)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(300)

with sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={"width": 1366, "height": 768}); ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    ctx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))
    page.goto(f"{URL}/mat2/#u8k5"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM); ok("üretici: 2 beceri × 3 seviye × 400 tur hatasız", not d["H"], "; ".join(d["H"]))
    print("  tür dağılımı:", json.dumps({k: {t: round(n / 400, 2) for t, n in v.items()} for k, v in d["tur"].items()}, ensure_ascii=False)); print("  teşhis:", json.dumps(d["tes"], ensure_ascii=False))
    ok("teşhis: iki adımlıda ilk adımda durmak → yarim", set(d["tes"].get("yarım", {})) == {"yarim"})
    CIFT = [("[[x/2]] − 4 = 7", "x bölü 2 eksi 4 eşittir 7"), ("[[(k − 4)/2]] = 7", "k eksi 4, hepsi bölü 2 eşittir 7"), ("[[x/3]] + [[x/5]] = 48", "x bölü 3 artı x bölü 5 eşittir 48"), ("[[3/5]]", "5'te 3"), ("x = −6", "x eşittir eksi 6"), ("a + 8 = 28", "a artı 8 eşittir 28")]
    oku = page.evaluate("l => l.map(s => window.__I.mathSay(window.__I.sesMetin(s)))", [x for x, _ in CIFT]); oku2 = page.evaluate("l => l.map(window.__I.mathSay)", [x for x, _ in CIFT])
    ok("sesli okuma: harfli kesirler", all(y in (a.strip(), b.strip()) for a, b, (_, y) in zip(oku, oku2, CIFT)) and all("[[" not in a and "/" not in a for a in oku[:3] + oku2[:3]), f"{oku} {oku2}")
    ok("harfli kesir alt alta çizilir", page.evaluate("window.__I.fx('[[(k − 4)/2]]')").count("<span>k − 4</span><span>2</span>") == 1)
    m1 = page.inner_text("body"); page.goto(f"{URL}/mat2/#u8k6"); page.wait_for_timeout(800)
    ok("Hızlı menüde iki beceri konularının önünde", "Sözden ifadeye" in m1 and "Terazi" in page.inner_text("body"))
    for kod, bas, svl in (("soz", "Sözden İfadeye", ("Tek sözü çevir", "İki söz arka arkaya", "Hangisi önce?")), ("terazi", "Terazi", ("Ters işlemi seç", "Tek adımda çöz", "İki adımda çöz"))):
        for no, svad in enumerate(svl, 1):
            page.goto(f"{URL}/mat2/#beceri-{kod}"); page.reload(); page.wait_for_timeout(900)
            if no == 1:
                ok(f"{kod}: başlık, 4 satırlık kart, 3 seviye", bas in page.inner_text(".konu-head h2") and page.locator(".panel .bc-kart li").count() == 4 and page.locator(".sev-kart").count() == 3)
                if RESIM: page.screenshot(path=f"{RESIM}/ana_{kod}.png", full_page=True)
            page.click(f"[data-bsev='{no}']"); page.wait_for_timeout(500)
            ok(f"{kod} {no}: ilk girişte Pisi anlatıyor", page.locator(".bc-anlat").count() == 1)
            if RESIM: page.wait_for_timeout(1700); page.screenshot(path=f"{RESIM}/anlat_{kod}{no}.png", full_page=True)
            page.locator("[data-an-atla]:not([hidden]), [data-an-tur]:not([hidden])").first.click(); page.wait_for_timeout(500)
            ok(f"{kod} {no}. seviye adı", svad in page.text_content("#panel")); tur(page, f"{kod}{no}"); page.wait_for_timeout(400)
            k = page.evaluate(f"JSON.parse(localStorage.getItem('ela7:mat2:beceri-{kod}') || '{{}}')")
            ok(f"{kod} {no}. seviye geçildi, kayıt", ((k.get("sev") or {}).get(str(no)) or {}).get("gecti"), json.dumps(k)[:200])
        ok(f"{kod}: bitiş sözü", "konusu seni bekliyor" in page.inner_text("#panel"))
    page.goto(f"{URL}/mat2/#beceri-payda"); page.reload(); page.wait_for_timeout(900)
    ok("mat2'de payda becerisi, kendi giriş sözüyle", "Kesirli denklemlerde" in page.inner_text("#panel") and page.locator(".sev-kart").count() >= 3)
    page.set_viewport_size({"width": 390, "height": 800})
    for kod in ("soz", "terazi"):
        page.goto(f"{URL}/mat2/#beceri-{kod}"); page.reload(); page.wait_for_timeout(700); page.click("[data-bsev='3']"); page.wait_for_timeout(700)
        ok(f"{kod}: dar ekranda yatay taşma yok", page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
        if RESIM: page.screenshot(path=f"{RESIM}/dar_{kod}.png", full_page=True)
    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3])); br.close()
print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti"); sys.exit(0 if all(SONUC) else 1)
