"""Matematik 2. dönem "Kaç katı?" becerisi testi (mat2 u6k1'in önünde, #beceri-kat; 27 Aralık 2026) ve mat2'de yeniden önerilen "kesir" becerisi (u6k3'ün önünde).
Playwright. Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_beceri_kat.py [--resim /tmp/kat]
Üretici denetimi: 3 seviye × 400 tur (8 soru, tekrarsız; cevap soru anahtarındaki sayılardan yeniden hesaplanır; adım şıkları tek doğru; teşhisler).
Arayüz: menüde yeri, kart, Pisi anlatıyor, her seviyeden bir tur, seviye açma, kayıt anahtarı (mat2), sesli okuma (oran), Veli Paneli, konsol hatası."""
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
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();', '  window.__I = { ktTurUret, mathSay };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const H = [], tur = {}, tes = {}, T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  for (const no of [1, 2, 3]) for (let t = 0; t < 400; t++) {
    const L = window.__I.ktTurUret(no, { son: [] });
    if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(no + " soru sayısı/tekrar");
    for (const q of L) {
      tur[no] = tur[no] || {}; tur[no][q.tur] = (tur[no][q.tur] || 0) + 1;
      const [ad, r] = q.k.split(":"), n = r.split(",").map(Number);
      const V = ad === "fark" ? n[1] - n[0] : ad === "kat" || ad === "carpan" ? n[1] / n[0] : ad === "bul" ? n[0] * n[1] : n[2] * n[1] / n[0];
      if (V !== q.cevap || !Number.isInteger(V) || V < 2 || V > 99) H.push(`cevap ${q.k} ${q.cevap} ≠ ${V}`);
      if (!q.ses || /<|\[\[|undefined/.test(q.ses)) H.push("ses " + q.k);
      if (/undefined|NaN|null/.test(q.html + q.son(1).html + JSON.stringify(q.adimlar))) H.push("metin " + q.k);
      for (const a of q.adimlar) { if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length) H.push("adım şık " + q.k);
        if (!a.ipucu || !a.sonra || !a.satir) H.push("adım alan " + q.k); }
      for (const v of [q.cevap + 1, q.cevap + 7, 0]) { const h = q.hata(v); if (!h.h || !h.m || !h.satir || /<|\[\[|undefined/.test(h.m)) H.push("teşhis " + q.k); }
      if (ad === "kat") T("kat sorusunda fark", q.hata(n[1] - n[0]).h);
      if (ad === "fark") T("fark sorusunda kat", q.hata(n[1] / n[0]).h);
      if (ad === "bul" && n[0] + n[1] !== V) T("fazlası", q.hata(n[0] + n[1]).h);
      if (ad === "sira") { T("alta ekledi", q.hata(n[2] + n[1] - n[0]).h); T("yalnız kat", q.hata(n[1] / n[0]).h); }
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
    for ch in str(v): page.click(f".kp-k[data-k='{ch}']")
    page.click(".kp-ok")
def tur(page, no):
    gorulen = set()
    for i in range(8):
        page.wait_for_selector("[data-bc-ileri]", state="attached", timeout=8000); q = soru(page)
        yeni = q["tur"] not in gorulen; gorulen.add(q["tur"])
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        if RESIM and yeni: page.screenshot(path=f"{RESIM}/s{no}_{q['tur']}.png", full_page=True)
        if i == 1:
            yaz(page, q["cevap"] + 1); page.wait_for_timeout(250)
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
    page.goto(f"{URL}/mat2/#u6k1"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM); ok("üretici: 3 seviye × 400 tur hatasız", not d["H"], "; ".join(d["H"]))
    print("  tür dağılımı:", json.dumps({k: {t: round(n / 400, 2) for t, n in v.items()} for k, v in d["tur"].items()}, ensure_ascii=False))
    b = lambda k, h: set(d["tes"].get(k, {})) == {h}
    ok("teşhis: fark, kat, fazlasi, ekle, yarim", b("kat sorusunda fark", "fark") and b("fark sorusunda kat", "kat") and b("fazlası", "fazlasi") and b("alta ekledi", "ekle") and b("yalnız kat", "yarim"), json.dumps(d["tes"], ensure_ascii=False))
    oku = page.evaluate("l => l.map(window.__I.mathSay)", ["Oran 2 : 3 ya da 2/3 diye yazılır.", "280 ÷ 4 = 70 km/sa.", "Kızlar sınıfın [[7/15]]'sidir.", "Akılda kalsın: 4 : ?", "40 TL/kg", "24\u00a0000 liranın %15'i"])
    ok("sesli okuma: oran, birim, kesir", oku == ["Oran 2 bölü 3 ya da 2 bölü 3 diye yazılır.", "280 bölü 4 eşittir 70 kilometre bölü saat.", "Kızlar sınıfın 15'te 7'sidir.", "Akılda kalsın: 4 bölü ?", "40 lira bölü kilogram", "24000 liranın yüzde 15'i"], str(oku))
    ok("Hızlı menüde beceri u6k1'de var", "Kaç katı?" in page.inner_text("body"))
    for no, svad in ((1, "Kaç fazla mı"), (2, "Kaçla çarpılır"), (3, "İki sıra, aynı kat")):
        page.goto(f"{URL}/mat2/#beceri-kat"); page.reload(); page.wait_for_timeout(900)
        if no == 1:
            ok("başlık, 4 satırlık kart, 3 seviye", "Kaç Katı?" in page.inner_text(".konu-head h2") and page.locator(".panel .bc-kart li").count() == 4 and page.locator(".sev-kart").count() == 3)
            if RESIM: page.screenshot(path=f"{RESIM}/ana.png", full_page=True)
        page.click(f"[data-bsev='{no}']"); page.wait_for_timeout(500)
        ok(f"{no}. seviyeye ilk girişte Pisi anlatıyor", page.locator(".bc-anlat").count() == 1)
        if RESIM: page.wait_for_timeout(1700); page.screenshot(path=f"{RESIM}/anlat{no}.png", full_page=True)
        page.locator("[data-an-atla]:not([hidden]), [data-an-tur]:not([hidden])").first.click(); page.wait_for_timeout(500)
        ok(f"{no}. seviye adı", svad in page.text_content("#panel")); tur(page, no); page.wait_for_timeout(400)
        k = page.evaluate("JSON.parse(localStorage.getItem('ela7:mat2:beceri-kat') || '{}')")
        ok(f"{no}. seviye geçildi, kayıt ela7:mat2:beceri-kat", ((k.get("sev") or {}).get(str(no)) or {}).get("gecti"), json.dumps(k)[:200])
        if no == 3: ok("bitiş sözü", "Oran konuları seni bekliyor" in page.inner_text("#panel"))
    page.goto(f"{URL}/mat2/#beceri-kesir"); page.reload(); page.wait_for_timeout(900)
    ok("mat2'de kesir becerisi, kendi giriş sözüyle", "ilk dönem yapmıştık" in page.inner_text("#panel") and page.locator(".sev-kart").count() == 4)
    page.set_viewport_size({"width": 390, "height": 800}); page.goto(f"{URL}/mat2/#beceri-kat"); page.reload(); page.wait_for_timeout(700); page.click("[data-bsev='3']"); page.wait_for_timeout(700)
    ok("dar ekranda yatay taşma yok", page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
    if RESIM: page.screenshot(path=f"{RESIM}/dar.png", full_page=True)
    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3])); br.close()
print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti"); sys.exit(0 if all(SONUC) else 1)
