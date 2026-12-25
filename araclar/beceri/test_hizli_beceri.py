"""⚡ Hızlı görünümde beceri ve Dedektif (isteğe bağlı; 25 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_hizli_beceri.py [--resim /tmp/hb]
Denetler: açık konunun menüsünde beceri önce / Dedektif sonra, konu başı önerisi, bugün tur yapılınca öneri kalkar, son ekrandaki düğmeler,
beceri sayfasında menü Hızlı kalır ve seviyeler görünür, konuya dönüş, bitti sayılması beceri istemez, Detaylı menü değişmez, başka derste hiçbiri yok."""
import json, os, sys
from playwright.sync_api import sync_playwright
RES = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
SONUC = []
def ok(ad, k, ek=""): SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))
SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 2); setTimeout(() => u.onend && u.onend(), 12); }, cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
def olaylar(p): return p.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const g = q.result.transaction('olaylar').objectStore('olaylar').getAll(); g.onsuccess = () => r(g.result); }; })""")
def sayfa(b, ayar=None, ek="", en=1366, boy=768):
    p = b.new_context(viewport={"width": en, "height": boy}).new_page(); p.hata = []
    p.on("console", lambda m: p.hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None); p.on("pageerror", lambda e: p.hata.append("PAGEERROR " + str(e)))
    p.route("**/fonts.g*/**", lambda r: r.abort()); p.route("**/ses/*.mp3", lambda r: r.fulfill(status=404, body="")); p.add_init_script(SES)
    p.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) { localStorage.setItem('ela7:ayar', %s); %s } } catch (e) {}" % (json.dumps(json.dumps(ayar or {"gorunum": "hizli"})), ek)); return p
def ac(p, kod, h): p.goto("about:blank"); p.goto(f"http://localhost:8765/{kod}/#{h}")
def resim(p, ad):
    if RES: p.wait_for_timeout(500); p.screenshot(path=f"{RES}-{ad}.png")
ALT = "[...document.querySelectorAll('#yan .hk-alt > .topic')].map(e => e.dataset.beceri ? 'b:' + e.dataset.beceri : e.dataset.dedektif ? 'd:' + e.dataset.dedektif : 'n')"
TUR = "localStorage.setItem('ela7:mat1:beceri', JSON.stringify({sev: {1: {turlar: [{t: Date.now(), d: 7, n: 8, i: 6, h: {}}], gecti: true}}, anlat: {}}));"
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = sayfa(b)
    ac(p, "mat1", "u1k6"); p.wait_for_selector("[data-hkgit]"); L = p.evaluate(ALT)
    ok("u1k6 menüsü: beceri başta, Dedektif sonda, arada bölümler", L[0] == "b:toplama" and L[-1] == "d:tamsayi" and L.count("n") == len(L) - 2 >= 7, str(L))
    ok("Yalnız açık konuda; Ara Durak yok", p.locator("#yan .topic.beceri").count() == 2 and p.locator("#yan .topic.durak").count() == 0)
    ok("Konu başında tek satır öneri", p.is_visible("#hkHazir") and "Toplama ve Çıkarma" in p.inner_text("#hkHazir"))
    y = p.evaluate("[document.querySelector('.iz-sahne').getBoundingClientRect().bottom, innerHeight, document.querySelector('.hk-hazir').getBoundingClientRect().height]"); ok("Öneriyle birlikte animasyon ilk ekrana sığıyor", y[0] <= y[1] and y[2] <= 60, str(y)); resim(p, "1-basta")
    p.click(".iz-baslat"); ok("Animasyon başlayınca öneri kalkar", not p.is_visible("#hkHazir")); ac(p, "mat1", "u1k6"); p.wait_for_selector("[data-hkgit]"); ok("  ilk bölüm bitmediyse yeniden açılışta yine var", p.is_visible("#hkHazir"))
    p.click("[data-hk-hazir]"); p.wait_for_timeout(500); ok("Öneri beceriyi açtı, tur / anlatım başladı", "#beceri" in p.url and p.locator(".sev-liste").count() == 0)
    ok("Menü Hızlı kaldı, beceri işaretli, seviyeler altında", p.get_attribute("#yan [data-gor=hizli]", "aria-pressed") == "true" and p.get_attribute("#yan [data-beceri=toplama]", "aria-current") == "true" and p.locator("#yan [data-bsevgit]").count() >= 3); resim(p, "2-beceri")
    ok("Beceri sayfasında 'Konuya geç' düğmesi", p.locator(".hk-konuya").count() == 1); p.click(".hk-konuya"); p.wait_for_selector("[data-hkgit]"); ok("  konu Hızlı'da açıldı", "u1k6" in p.url and p.locator(".tab").count() == 0)
    p.locator("[data-hkgit]").last.click(); ok("Son ekranda Dedektif ve beceri düğmesi, 'isteğe bağlı' yazısı", p.locator("[data-hk-dt=tamsayi]").count() == 1 and p.locator("[data-hk-bc=toplama]").count() == 1 and "isteğe bağlı" in p.inner_text(".hk-tur")); resim(p, "3-son")
    p.click("[data-hk-dt=tamsayi]"); p.wait_for_timeout(500); ok("Dedektif açıldı, menüde işaretli", "#dedektif" in p.url and p.get_attribute("#yan [data-dedektif=tamsayi]", "aria-current") == "true"); resim(p, "4-dedektif")
    p.click("#yan .topic[data-id=u1k6]"); p.wait_for_selector("[data-hkgit]"); ok("Menüden konu adına dokununca konuya dönülür", "u1k6" in p.url)
    p.click("#yan [data-beceri=toplama]"); p.wait_for_selector(".sev-liste"); ok("Menüden beceri: seviye listesi", "#beceri" in p.url)
    p.wait_for_timeout(300); e = [(x["olay"], x.get("hizliYer")) for x in olaylar(p) if x["olay"] in ("beceri-ac", "dedektif-ac")]; ok("Kayıt: nereden açıldı", e == [("beceri-ac", "basta"), ("dedektif-ac", "sonda"), ("beceri-ac", "menu")], str(e))
    p.click("#yan [data-gor=detayli]"); ok("Detaylı menü değişmedi (bütün beceriler ve duraklar)", p.locator("#yan .topic.beceri").count() > 5 and p.locator("#yan .topic.durak").count() > 2); ok("Konsol hatası yok", not p.hata, str(p.hata[:3]))
    q = sayfa(b, ek=TUR); ac(q, "mat1", "u1k6"); q.wait_for_selector("[data-hkgit]"); ok("Bugün bir tur yapıldıysa öneri çıkmaz", not q.is_visible("#hkHazir")); q.locator("[data-hkgit]").last.click(); ok("  son ekranda ✓", "✓" in q.inner_text("[data-hk-bc=toplama]"))
    ac(q, "mat1", "u1k7"); q.wait_for_selector("[data-hkgit]"); L = q.evaluate(ALT); ok("u1k7: iki beceri başta, Dedektif sonda (kartlı konu)", L[:2] == ["b:tablo", "b:carpma"] and L[-1] == "d:carpma", str(L)); ok("  öneri ilk beceri", "Çarpım tablosu" in q.inner_text("#hkHazir")); resim(q, "5-u1k7")
    ac(q, "mat1", "u3k1"); q.wait_for_selector("[data-hkgit]"); ok("Becerisi olmayan konu: hiçbiri yok", q.locator("#yan .topic.beceri").count() == 0 and not q.is_visible("#hkHazir")); q.locator("[data-hkgit]").last.click(); ok("  son ekranda da yok", q.locator(".hk-tur").count() == 0)
    ac(q, "mat1", "u2k8"); q.wait_for_selector("[data-hkgit]"); L = q.evaluate(ALT); ok("u2k8: yalnız Dedektif", "d:problem" == L[-1] and not any(x.startswith("b:") for x in L), str(L))
    ac(q, "fen1", "u3k1"); q.wait_for_selector("[data-hkgit]"); ok("Fen: beceri satırı ve öneri yok", q.locator("#yan .topic.beceri").count() == 0 and not q.is_visible("#hkHazir")); ok("Konsol hatası yok", not q.hata, str(q.hata[:3]))
    t = sayfa(b, en=390, boy=844); ac(t, "mat1", "u1k6"); t.wait_for_selector(".iz-sahne"); ok("Telefonda öneri görünür, taşma yok", t.is_visible("#hkHazir") and t.evaluate("document.documentElement.scrollWidth <= innerWidth")); resim(t, "6-telefon")
    # bitti sayılması beceri istemez
    t2 = sayfa(b, {"gorunum": "hizli", "araSoru": False}); ac(t2, "mat1", "u2k7"); t2.wait_for_selector("[data-hkgit]"); V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "mat1", "izle", "u2k7.json"), encoding="utf-8"))["bolumler"]
    for i, x in enumerate(V):
        t2.locator("[data-hkgit]").nth(i).click(); w = t2.locator(".iz-baslat"); w.first.click() if w.count() else None; t2.wait_for_selector(".iz-soru:not([hidden])", timeout=90000); s = x["sor"]
        t2.locator(f".iz-sahne svg #{s['hedef']}").dispatch_event("click") if s.get("hedef") else t2.click(f"[data-izs='{s['dogru']}']"); t2.wait_for_selector(".iz-son [data-hk-ileri]", timeout=20000)
    t2.locator("[data-hkgit]").last.click(); ok("Beceri yapılmadan da 'Ödeve hazırsın' ve bitti kaydı", "Ödeve hazırsın" in t2.inner_text("#hkBox") and t2.evaluate("!!localStorage.getItem('ela7:mat1:hizli-bitti:u2k7')")); ok("Konsol hatası yok", not t2.hata and not t.hata, str((t2.hata + t.hata)[:3]))
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
