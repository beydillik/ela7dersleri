"""Matematik 2. dönem "Harfli terimler" becerisi testi (mat2 u8k2'nin önünde, #beceri-harf; 27 Aralık 2026) ve yeniden önerilen "toplama" (u8k2), "carpma" (u8k3).
Playwright. Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_beceri_harf.py [--resim /tmp/harf]
Üretici denetimi: 3 seviye × 400 tur (8 soru, tekrarsız; cevap ifadenin metninden yeniden hesaplanır; adım şıkları tek doğru; teşhisler).
Arayüz: kart, Pisi anlatıyor, her seviyeden bir tur, kayıt anahtarı (mat2), harfli ifadelerin sesli okunuşu, dar ekran, konsol hatası."""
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
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();', '  window.__I = { hfTurUret, mathSay };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const H = [], tur = {}, tes = {}, T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  const coz = s => { const o = []; s.replace(/\s/g, "").replace(/([+−]?)(\d*)([a-z]?)/g, (m, i, n, h) => { if (m) o.push([(i === "−" ? -1 : 1) * (n ? +n : 1), h]); return ""; }); return o; };
  for (const no of [1, 2, 3]) for (let t = 0; t < 400; t++) {
    const L = window.__I.hfTurUret(no, { son: [] });
    if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(no + " soru sayısı/tekrar");
    for (const q of L) {
      tur[no] = tur[no] || {}; tur[no][q.tur] = (tur[no][q.tur] || 0) + 1;
      const [ad, ifade, hh] = q.k.split(":"), P = coz(ifade), h = hh || q.birim, V = ad === "mi" ? (P[0][1] === P[1][1] ? "b" : "k") : P.filter(x => x[1] === h).reduce((s, x) => s + x[0], 0);
      if (V !== q.cevap || (ad === "bir" && Math.abs(V) < 2)) H.push(`cevap ${q.k} ${q.cevap} ≠ ${V}`);
      if (ad === "kat" && P.filter(x => x[1] === h).length !== 1) H.push("harf iki kez " + q.k);
      if (!q.ses || /<|\[\[|undefined/.test(q.ses)) H.push("ses " + q.k);
      if (/undefined|NaN|null|\+ −|− −/.test(q.html + q.son(1).html + JSON.stringify(q.adimlar))) H.push("metin " + q.k + " " + JSON.stringify(q.adimlar));
      for (const a of q.adimlar) { if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length) H.push("adım şık " + q.k + JSON.stringify(a.sec));
        if (!a.ipucu || !a.sonra || !a.satir) H.push("adım alan " + q.k); }
      const den = ad === "mi" ? q.secim.map(x => x[1]).filter(x => x !== q.cevap) : [q.cevap + 1, q.cevap + 7, -q.cevap, 0].filter(x => x !== q.cevap);
      for (const v of den) { const e = q.hata(v); if (!e.h || !e.m || !e.satir || /<|\[\[|undefined/.test(e.m)) H.push("teşhis " + q.k); }
      if (q.tur === "gizli") { T("gizli 0", q.hata(0).h); T("işaret", q.hata(-V).h); }
      if (q.tur === "tek") T("işaret", q.hata(-V).h);
      if (q.tur === "karisik" || q.tur === "sabit") T("hepsi", q.hata(P.reduce((s, x) => s + x[0], 0)).h);
      if (q.tur === "bir1") T("gizli toplamda", q.hata(P.reduce((s, x) => s + (Math.abs(x[0]) === 1 ? 0 : x[0]), 0)).h);
    }
  }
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
        if q["tur"] == "birles":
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
    page.goto(f"{URL}/mat2/#u8k2"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM); ok("üretici: 3 seviye × 400 tur hatasız", not d["H"], "; ".join(d["H"]))
    print("  tür dağılımı:", json.dumps({k: {t: round(n / 400, 2) for t, n in v.items()} for k, v in d["tur"].items()}, ensure_ascii=False))
    b = lambda k, h: set(d["tes"].get(k, {})) == {h}
    ok("teşhis: gizli, isaret, hepsi", b("gizli 0", "gizli") and b("işaret", "isaret") and b("hepsi", "hepsi") and b("gizli toplamda", "gizli"), json.dumps(d["tes"], ensure_ascii=False))
    CIFT = [("3a + 5b − a = 2a + 5b", "3 a artı 5 b eksi a eşittir 2 a artı 5 b"), ("−3ab", "eksi 3 a b"), ("a − (−4b)", "a eksi eksi 4 b"), ("2(x + 3)", "2 çarpı parantez içinde x artı 3,"), ("−(x − 1)", "eksi parantez içinde x eksi 1,"),
            ("7k² ile 4b²", "7 k kare ile 4 b kare"), ("Alan 5 m² ve 3 cm (s. 97)", "Alan 5 metrekare ve 3 cm"), ("Katsayı −1'dir.", "Katsayı eksi 1'dir."), ("Kesir [[−3/5]]", "Kesir 5'te eksi 3"), ("180 + 30 · n TL", "180 artı 30 çarpı n TL"), ("u (harfler) x", "u (harfler) x")]
    oku = page.evaluate("l => l.map(window.__I.mathSay)", [x for x, _ in CIFT])
    ok("sesli okuma: harfli ifadeler", [o.strip() for o in oku] == [y for _, y in CIFT], "; ".join(f"{o!r}≠{y!r}" for o, (_, y) in zip(oku, CIFT) if o.strip() != y))
    ok("Hızlı menüde beceri var", "Harfli terimler" in page.inner_text("body"))
    for no, svad in ((1, "Harfin önündeki sayı"), (2, "Benzerleri birleştir"), (3, "Karışık harfler")):
        page.goto(f"{URL}/mat2/#beceri-harf"); page.reload(); page.wait_for_timeout(900)
        if no == 1:
            ok("başlık, 4 satırlık kart, 3 seviye", "Harfli Terimler" in page.inner_text(".konu-head h2") and page.locator(".panel .bc-kart li").count() == 4 and page.locator(".sev-kart").count() == 3)
            if RESIM: page.screenshot(path=f"{RESIM}/ana.png", full_page=True)
        page.click(f"[data-bsev='{no}']"); page.wait_for_timeout(500)
        ok(f"{no}. seviyeye ilk girişte Pisi anlatıyor", page.locator(".bc-anlat").count() == 1)
        if RESIM: page.wait_for_timeout(1700); page.screenshot(path=f"{RESIM}/anlat{no}.png", full_page=True)
        page.locator("[data-an-atla]:not([hidden]), [data-an-tur]:not([hidden])").first.click(); page.wait_for_timeout(500)
        ok(f"{no}. seviye adı", svad in page.text_content("#panel")); tur(page, no); page.wait_for_timeout(400)
        k = page.evaluate("JSON.parse(localStorage.getItem('ela7:mat2:beceri-harf') || '{}')")
        ok(f"{no}. seviye geçildi, kayıt ela7:mat2:beceri-harf", ((k.get("sev") or {}).get(str(no)) or {}).get("gecti"), json.dumps(k)[:200])
        if no == 3: ok("bitiş sözü", "konusu seni bekliyor" in page.inner_text("#panel"))
    for h, sz, kon in (("beceri", "Harfli terimlerde katsayılar", "toplama"), ("beceri-carpma", "Parantez açarken", "carpma")):
        page.goto(f"{URL}/mat2/#{h}"); page.reload(); page.wait_for_timeout(900)
        ok(f"mat2'de {kon} becerisi, kendi giriş sözüyle", sz in page.inner_text("#panel") and page.locator(".sev-kart").count() >= 3)
    page.set_viewport_size({"width": 390, "height": 800}); page.goto(f"{URL}/mat2/#beceri-harf"); page.reload(); page.wait_for_timeout(700); page.click("[data-bsev='3']"); page.wait_for_timeout(700)
    ok("dar ekranda yatay taşma yok", page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
    if RESIM: page.screenshot(path=f"{RESIM}/dar.png", full_page=True)
    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3])); br.close()
print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti"); sys.exit(0 if all(SONUC) else 1)
