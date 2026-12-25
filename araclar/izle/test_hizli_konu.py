"""⚡ Hızlı / 📖 Detaylı görünüm testi (Playwright; 24 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_hizli_konu.py <kod> <konu> [--resim /tmp/hk]
Denetler: Detaylı varsayılan (bağlı olmayan cihaz), düğmeyle Hızlı; bölüm şeridi; bütün akış (animasyon / kart + soru → hap → oyun → son);
hizli-bitti kaydı, ⚡ işareti, kilitli Test'in açılması; İzle ilerlemesi; seçim hatırlanır; komşu konu; yarım kalan yerden devam;
bölüm atlanınca "bitti" sayılmaz; veli ayarı değişince seçim sıfırlanır; 'Sırayla tekrar et'; sınıf modu Detaylı; konsol hatası yok."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
KOD, KONU = sys.argv[1], sys.argv[2]
RES = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "public", KOD))
D = json.load(open(f"{KOK}/konular/{KONU}.json", encoding="utf-8")); DERS = json.load(open(f"{KOK}/ders.json", encoding="utf-8"))
izp = f"{KOK}/izle/{KONU}.json"; V = json.load(open(izp, encoding="utf-8")) if D.get("izle") and os.path.exists(izp) else None
KS = [k["id"] for u in DERS["uniteler"] for k in u["konular"] if k.get("hazir") and k.get("tur") != "tarama"]
YER = KS.index(KONU); N = len(V["bolumler"]) if V else len(D["kavramlar"]); OYUN = 0 if DERS.get("tekrarYok") and not V else 1
FILM = min(D["film"]["yerine"]) if D.get("film") and V else -1   # film, bu bölümlerin yerinde (ayrıntılı test: araclar/film/test_film.py)
if FILM >= 0: V["bolumler"] = [b for i, b in enumerate(V["bolumler"]) if i not in D["film"]["yerine"]]; V["bolumler"].insert(FILM, None); N = len(V["bolumler"])
SORU = N if FILM < 0 else N - 1 + sum(1 for a in json.load(open(f"{KOK}/film/{KONU}.json", encoding="utf-8"))["adimlar"] if a.get("sor"))
SONUC = []
def ok(ad, k, ek=""): SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))
SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}, {name: 'Microsoft Jenny Online (Natural)', lang: 'en-US'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 2); setTimeout(() => u.onend && u.onend(), 12); }, cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
def resim(p, ad):
    if RES: p.wait_for_timeout(500); p.screenshot(path=f"{RES}-{KOD}-{KONU}-{ad}.png")
def izsoru(p, b):
    q = b["sor"]
    p.locator(f".iz-sahne svg #{q['hedef']}").dispatch_event("click") if q.get("hedef") else p.click(f"[data-izs='{q['dogru']}']")
def araGec(p, b):   # bölüm ortasındaki "dur, göster" (ayrıntılı test: test_ara.py)
    if b and b.get("ara"): p.wait_for_selector("svg.iz-ara-dokun", timeout=60000); p.locator(f".iz-sahne svg #{b['ara']['hedef']}").dispatch_event("click")
def soru(p, kap, q):   # kavram sorusu: yalnız seçmeli; yazma / nokta testte atlanır
    if "secenekler" in q:
        i = q["dogru"]; b = p.locator(f"{kap} .opt").nth(i); b.wait_for()
        p.wait_for_function("e => !e.disabled", arg=b.element_handle(), timeout=8000); b.dispatch_event("click")
        return True
    return False
def filmGec(p):   # çizgiden her soruya atlayıp cevaplar, sonra son sahneyi oynatır
    A = json.load(open(f"{KOK}/film/{KONU}.json", encoding="utf-8"))["adimlar"]; p.wait_for_selector(".film canvas")
    for k, a in enumerate(A):
        if a.get("sor"): p.click(f"[data-fk='{k}']"); p.click(f".film-soru [data-fs='{a['sor']['dogru']}']"); p.wait_for_selector(".film-ileri")
    p.click(f"[data-fk='{len(A) - 1}']"); p.wait_for_selector(".hk-film ~ .iz-son [data-hk-ileri]", timeout=40000); p.click(".hk-film ~ .iz-son [data-hk-ileri]")
def ls(p, k): return p.evaluate("k => JSON.parse(localStorage.getItem(k))", f"ela7:{KOD}:{k}")
def ac(p, h): p.goto("about:blank"); p.goto(f"http://localhost:8765/{KOD}/#{h}")
with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={"width": 1366, "height": 768}); p = ctx.new_page(); hata = []
    p.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None); p.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)))
    p.route("**/fonts.g*/**", lambda r: r.abort()); p.route(f"**/{KOD}/ses/*", lambda r: r.fulfill(status=404, body="")); p.add_init_script(SES)
    p.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({gorunum: 'detayli', ogrenKilit: true, sikBekle: false})) } catch (e) {}")
    ac(p, KONU); p.wait_for_selector(".tab")
    ok("Bağlı olmayan cihazda Detaylı açılır, sekmeler yerinde", p.is_visible("[data-tab=ogren]") and p.get_attribute("#yan [data-gor=detayli]", "aria-pressed") == "true")
    p.click("[data-tab=test]"); ok("Öğren de Hızlı da bitmeden Test kilitli", "Önce Öğren" in p.inner_text("#panel"))
    p.evaluate("document.querySelectorAll('.koc').forEach(e => e.remove())")
    p.click("#yan [data-gor=hizli]"); p.wait_for_selector("[data-hkgit]")
    say = p.locator("[data-hkgit]").count(); ok(f"Şerit: {N} bölüm + hap{' + oyun' if OYUN else ''} + ödev", say == N + 2 + OYUN, str(say))
    ok("Hızlı'da sekme yok; başlamadan ses yok", p.locator(".tab").count() == 0 and (V is None or not p.evaluate("window.__soz.length")))
    resim(p, "1-ilk")
    ok("Hızlı menüsünde konular ve bölümler; Ara Durak yok, beceri / Dedektif yalnız Matematik'te açık konunun altında", p.locator("#yan .topic.durak, #yan .topic.beceri:not(.hk-alt .topic)").count() == 0 and (KOD.startswith("mat") or p.locator("#yan .topic.beceri").count() == 0) and p.locator("#yan .topic:not(.alt)").count() >= 1)
    y = p.evaluate("(document.querySelector('.iz-sahne') || document.querySelector('#hkBox .stage')).getBoundingClientRect().top - document.querySelector('.masthead').getBoundingClientRect().bottom")
    ok("Üst taraf tek satır (içerik bandın en çok 100 px altında)", y <= (150 if p.is_visible("#hkHazir") else 100), str(y))   # Matematik: beceri önerisi bir satır ekler
    # önce atlayarak sona git: bitti sayılmamalı
    p.locator("[data-hkgit]").last.click(); ok("Bölümler görülmeden 'bitti' sayılmaz", "Bakmadığın bölüm" in p.inner_text("#hkBox") and ls(p, f"hizli-bitti:{KONU}") is None)
    p.click("[data-hk-git]"); atlanan = 0
    for i in range(N):
        if i == FILM: filmGec(p); continue
        if V:
            araGec(p, V["bolumler"][i]); p.wait_for_selector(".iz-soru:not([hidden])", timeout=90000)
            if i == 1: resim(p, "2-soru"); g = p.evaluate("(() => { const s = document.querySelector('.iz-sahne').getBoundingClientRect(), q = document.querySelector('.iz-soru').getBoundingClientRect(); return [s.top, s.bottom, q.top, q.bottom, s.right <= q.left + 1]; })()"); ok("Soru animasyonun yanında (kaydırma gerekmez)", g[4] and g[3] < 768, str(g))
            izsoru(p, V["bolumler"][i])
        else:
            k = D["kavramlar"][i]
            if "ara" in D.get("hizli", {}).get("kart", {}).get(k["ad"], {}): p.wait_for_selector(".kart-ara", timeout=20000); p.click(".kart-ara [data-ka='1']")   # cümlede göster
            p.wait_for_selector("#hkBox [data-hk-ileri]:not(.kilitli)", timeout=30000)
            if i == 0: resim(p, "2-kart")
            p.click("#hkBox [data-hk-ileri]")
            if k.get("soru"):
                p.wait_for_selector(".hk-soru .q")
                if i == 0: resim(p, "3-soru")
                if not soru(p, ".hk-soru", k["soru"]): atlanan += 1; p.locator("[data-hkgit]").nth(i + 1).click(); continue
        p.wait_for_selector("#hkBox [data-hk-ileri]:not([disabled])", timeout=10000)
        if i == 1:   # yarım bırak, yeniden aç: kaldığı bölüm
            p.click("#hkBox [data-hk-ileri]"); p.wait_for_timeout(200); ac(p, KONU); p.wait_for_selector("[data-hkgit]")
            ok("Seçim hatırlandı ve kaldığı bölümden açıldı", p.get_attribute("[data-hkgit='2']", "aria-current") == "true" and p.locator("[data-hkgit].bitti").count() >= 1)
            p.click(".iz-baslat") if V else p.click("[data-kart-oku]")   # yenilenince ses için bir dokunuş gerekir (Öğren ile aynı)
            continue
        p.click("#hkBox [data-hk-ileri]")
    p.wait_for_selector(".hap-liste"); ok(f"Hap bilgi: {len(D['akildaKalsin'])} madde", p.locator(".hap-liste > li").count() == len(D["akildaKalsin"]))
    for h in ((V or {}).get("hap") or D.get("hizli", {}).get("hap", [])): p.click(f".hap-bos.okunuyor[data-hap-bos='{h['i']}'] [data-hs=\"{re.search(r'[{]([^{}|]+)[|]', h['c'])[1]}\"]", timeout=30000)
    p.wait_for_function("document.querySelectorAll('.hap-liste .bekliyor').length === 0 && !document.querySelector('.hap-liste .okunuyor')", timeout=30000); resim(p, "4-hap")
    p.click("#hkBox [data-hk-ileri]")
    if OYUN: p.wait_for_selector(".hk-oyun"); p.wait_for_timeout(200); resim(p, "5-oyun"); ok("Kısa oyun açıldı", len(p.inner_text("#hkOyun")) > 20); p.click(".hk-oyun > .stage-nav [data-hk-ileri]")
    p.wait_for_selector(".hk-son")
    if atlanan: print(f"   (bilgi) {atlanan} yazma/nokta sorusu testte atlandı"); p.evaluate(f"localStorage.setItem('ela7:{KOD}:hizli-bitti:{KONU}', JSON.stringify({{t:'2026-12-24',kez:1,ilk:1,toplam:1}}))"); 
    else:
        h = ls(p, f"hizli-bitti:{KONU}"); ok("Bitti: 'Ödeve hazırsın', kayıt ve ⚡ işareti", "Ödeve hazırsın" in p.inner_text(".hk-son") and h and h["toplam"] == SORU, str(h))
        p.wait_for_timeout(100); ok("Menüde ⚡", p.locator(f"#yan .topic[data-id={KONU}] .tik-hizli").count() == 1)
    resim(p, "6-son")
    if V: ok("İzle ilerlemesi yazıldı (Öğren'de yeniden zorunlu değil)", ls(p, f"izle:{KONU}") == (-1 if FILM < 0 else FILM))
    ok("Öğren bitti yazılmadı", ls(p, f"ogren-bitti:{KONU}") is None)
    p.click("[data-hk-test]"); p.wait_for_selector("[data-tab=test][aria-selected=true]"); ok("'Testi çöz' → Detaylı'da Test açık (kilit kalktı)", "Önce Öğren" not in p.inner_text("#panel"))
    ol = p.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; })""")
    ad = [o["olay"] for o in ol]; ok("Kayıtlar: gorunum, hizli-konu-basla, hap" + ("" if atlanan else ", hizli-konu-bitti"), all(x in ad for x in ["gorunum", "hizli-konu-basla", "hap"] + ([] if atlanan else ["hizli-konu-bitti"])), str(set(ad)))
    # menüden başka konu
    ok("Testten sonra menü Detaylı", p.get_attribute("#yan [data-gor=detayli]", "aria-pressed") == "true" and p.locator("[data-hkgit]").count() == 0)
    p.evaluate("document.querySelectorAll('.koc').forEach(e => e.remove())"); p.click("#yan [data-gor=hizli]"); p.wait_for_selector("[data-hkgit]")
    kom = p.eval_on_selector_all("#yan .topic[data-id]", "(e, k) => e.map(x => x.dataset.id).filter(i => i !== k)[0]", KONU)
    if kom: p.click(f"#yan .topic[data-id={kom}]"); p.wait_for_function(f"location.hash === '#{kom}'"); p.wait_for_selector("[data-hkgit]"); ok("Menüden başka konu tek dokunuşla Hızlı açıldı", p.locator(".tab").count() == 0)
    ac(p, KONU); p.wait_for_selector("[data-hkgit]")
    # ders adresi: biten konudan sıradakine
    if not atlanan and YER + 1 < len(KS):
        p.goto("about:blank"); p.goto(f"http://localhost:8765/{KOD}/"); p.wait_for_selector("[data-hkgit], .tab"); p.wait_for_timeout(300)
        ok("Ders açılınca sıradaki konu", p.evaluate("location.hash") == "#" + KS[YER + 1], p.evaluate("location.hash"))
    # sınıf modu → Detaylı
    ac(p, KONU); p.wait_for_selector("[data-hkgit]"); p.click("#sinifBtn"); p.wait_for_selector(".tab"); ok("Sınıf modu Detaylı", p.locator("[data-hkgit]").count() == 0); p.click("#sinifBtn"); p.wait_for_selector("[data-hkgit]"); ok("Sınıf modu kapanınca Hızlı", True)
    # veli ayarı değişince seçim sıfırlanır
    p.evaluate("localStorage.setItem('ela7:ayar', JSON.stringify({gorunum: 'hizli'}))"); p.click("#yan [data-gor=detayli]"); p.wait_for_selector(".tab")
    p.evaluate("localStorage.setItem('ela7:ayar', JSON.stringify({gorunum: 'detayli'}))"); p.evaluate("localStorage.setItem('ela7:gorunum-el', JSON.stringify({v:'hizli', imza:'hizli'}))")
    ac(p, KONU); p.wait_for_selector(".tab"); ok("Veli ayarı değişince Ela'nın seçimi sıfırlandı", p.is_visible("[data-tab=ogren]"))
    if DERS.get("animasyon"):
        ac(p, "animasyon"); p.click("[data-sira]"); p.wait_for_timeout(800); ilk = p.locator("[data-hkgit]").count()
        if ilk: 
            ok("Sırayla tekrar et → Hızlı görünümde yalnız animasyon bölümleri", "Hap bilgi" not in p.inner_text("#yan"))
            kk = p.evaluate("location.hash.slice(1)"); B = json.load(open(f"{KOK}/izle/{kk}.json", encoding="utf-8"))["bolumler"]
            for i, bl in enumerate(B): p.wait_for_selector(".iz-soru:not([hidden])", timeout=90000); izsoru(p, bl); p.wait_for_selector("[data-hk-ileri], .sira-ileri"); p.click("[data-hk-ileri]") if i < len(B) - 1 else p.click(".sira-ileri")
            p.wait_for_timeout(600); ok("'Sıradaki' bir sonraki parçayı açtı", p.evaluate("location.hash.slice(1)") != kk)
    ok("Konsol hatası yok", not hata, str(hata[:3])); b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
