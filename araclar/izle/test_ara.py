"""⚡ Hızlı'da ara sorular testi: "dur, göster" + boşluklu hap bilgi (Playwright; 25 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_ara.py <kod> <konu> [--resim /tmp/ara]
Denetler: soru doğru adımdan sonra gelir, animasyon durur, etiketler gizlenir; gerçek fare tıklaması (ince ögede yakını sayılır), boş yere dokunmak saymaz;
doğru / yanlış akış, animasyon kaldığı adımdan sürer, etiketler geri gelir; "bölümü baştan"da yeniden sorulmaz; 10 sn sonra robot bir kez seslenir;
puana yazılmaz; hap boşlukları; Devam'da bir kez hatırlatma; ayar kapalıyken ve Detaylı'da hiç yok; kayıtlar; konsol hatası yok."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
KOD, KONU = sys.argv[1], sys.argv[2]
RES = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "public", KOD))
D = json.load(open(f"{KOK}/konular/{KONU}.json", encoding="utf-8")); V = json.load(open(f"{KOK}/izle/{KONU}.json", encoding="utf-8"))
FILM = (D.get("film") or {}).get("yerine", []); B = [(i, b) for i, b in enumerate(V["bolumler"]) if b.get("ara") and i not in FILM]
SONUC = []
def ok(ad, k, ek=""): SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))
SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 2); setTimeout(() => u.onend && u.onend(), 12); }, cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
OLAY = """() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; })"""
# hedefin gerçekten çizilen bir noktası (ekran koordinatı); kay: o noktadan bu kadar piksel yanı
NOKTA = """([id, kay]) => { const g = document.querySelector('.iz-sahne svg #' + id), ara = g.getAttribute('data-ara') || id, ps = [g, ...g.querySelectorAll('path, circle, rect, ellipse, polygon, line')].filter(x => x.getPointAtLength);
  for (const p of ps) for (let f = .5, k = 0; k < 9; k++, f = (f + .11) % 1) { const n = p.getPointAtLength(p.getTotalLength() * f), m = p.getScreenCTM(), x = n.x * m.a + n.y * m.c + m.e + kay, y = n.x * m.b + n.y * m.d + m.f, e = document.elementFromPoint(x, y);
    if (e && e.closest('.iz-sahne svg') && (kay || e.closest('#' + id) || (e.closest('[data-ara]') && e.closest('[data-ara]').getAttribute('data-ara') === ara))) return [x, y]; }
  for (const t of [g, ...g.querySelectorAll('text, tspan')].filter(x => x.getNumberOfChars)) for (const r of t.getClientRects()) for (const f of [.5, .3, .7]) { const x = r.left + r.width * f + kay, y = r.top + r.height * .5, e = document.elementFromPoint(x, y);   // yalnız yazıdan oluşan hedef (Matematik)
    if (e && e.closest('.iz-sahne svg') && (kay || e.closest('#' + id) || (e.closest('[data-ara]') && e.closest('[data-ara]').getAttribute('data-ara') === ara))) return [x, y]; } return null; }"""
# robotun söylediği ile verideki yazıyı karşılaştırırken Romen rakamı sesli hâline çevrilir ("III. Ahmed" → "Üçüncü Ahmed"; defter.js mathSay ile aynı)
_ROMA = dict(zip("I II III IV V VI VII VIII IX X XI XII".split(), ["Birinci", "İkinci", "Üçüncü", "Dördüncü", "Beşinci", "Altıncı", "Yedinci", "Sekizinci", "Dokuzuncu", "Onuncu", "On Birinci", "On İkinci"]))
def sesad(s): return re.sub(r"(^|[\s(\"“])(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)\.(?=\s+[A-ZÇĞİÖŞÜ])", lambda m: m.group(1) + _ROMA[m.group(2)], s)
if KOD.startswith("mat"):   # Matematik'te robotun okuduğu yazı doğrudan motorun mathSay'inden alınır ("3a + b" → "3 a artı b"; 27 Aralık 2026)
    _SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../public/ortak/defter.js"), encoding="utf-8").read(); _MS = "\n  const mathSay = s => "; assert _SRC.count(_MS) == 1
    _SRC = _SRC.replace(_MS, "\n  window.__ms = s => mathSay(s);" + _MS)
    def sesad(s): return p.evaluate("s => window.__ms(s)", s).strip()
EN = json.load(open(f"{KOK}/ders.json", encoding="utf-8")).get("dil") == "en"   # İngilizce derste {{…}} parçaları ayrı ayrı okunur: söylenenler birleştirilip harf harf karşılaştırılır (30 Aralık 2026)
duz = lambda s: re.sub(r"\W+", "", s).lower()
# sahnede çevresinde (30 px) dokunulacak öge olmayan bir nokta
BOS = """() => { const r = document.querySelector('.iz-sahne').getBoundingClientRect(), v = (x, y) => { const e = document.elementFromPoint(x, y); return e && e.closest('[data-ara]'); };
  for (let y = r.top + 40; y < r.bottom - 40; y += 24) for (let x = r.left + 40; x < r.right - 40; x += 24) { let bos = !v(x, y); for (let k = 0; bos && k < 16; k++) for (const d of [10, 20, 30]) if (v(x + d * Math.cos(k * Math.PI / 8), y + d * Math.sin(k * Math.PI / 8))) bos = false; if (bos) return [x, y]; } return null; }"""
def ls(p, k): return p.evaluate("k => JSON.parse(localStorage.getItem(k))", f"ela7:{KOD}:{k}")
def sayfa(b, ayar, w=1366, h=768):
    ctx = b.new_context(viewport={"width": w, "height": h}); p = ctx.new_page(); p.hata = []
    p.on("console", lambda m: p.hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None); p.on("pageerror", lambda e: p.hata.append("PAGEERROR " + str(e)))
    p.route("**/fonts.g*/**", lambda r: r.abort()); p.route(f"**/{KOD}/ses/*", lambda r: r.fulfill(status=404, body="")); p.add_init_script(SES)
    if KOD.startswith("mat"): p.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=_SRC))
    p.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', '%s') } catch (e) {}" % json.dumps(ayar))
    return p
def git(p, sira): p.wait_for_selector("[data-hkgit]"); p.locator("[data-hkgit]").nth(sira).click()
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = sayfa(b, {"gorunum": "hizli", "ogrenKilit": True})
    p.goto(f"http://localhost:8765/{KOD}/#{KONU}/hizli")
    for n, (i, bl) in enumerate(B):
        a = bl["ara"]; sira = i - sum(1 for f in FILM if f < i)
        git(p, sira); p.evaluate("window.__soz = []"); p.wait_for_selector("svg.iz-ara-dokun", timeout=60000); p.wait_for_timeout(700)
        soz = p.evaluate("window.__soz"); ok(f"Bölüm {i + 1}: soru {a['sonra'] + 1}. adımdan hemen sonra", duz("".join(soz)).endswith(duz(bl["adimlar"][a["sonra"]]["s"]) + duz(a["soru"])) if EN else soz[-1] == sesad(a["soru"]) and sesad(bl["adimlar"][a["sonra"]]["s"])[:25] in soz[-2], str(soz[-2:]))
        ok("  Etiketler gizli, düğmeler gizli, soru animasyonla aynı ekranda", p.evaluate("[...document.querySelectorAll(\".iz-sahne svg [id^='e-'], .iz-sahne svg [id^='l-']\")].every(e => +getComputedStyle(e).opacity < .05) && getComputedStyle(document.querySelector('.iz-kontrol')).display === 'none' && document.querySelector('.iz-ara').getBoundingClientRect().bottom <= innerHeight"))
        if RES: p.screenshot(path=f"{RES}-{i + 1}-soru.png")
        bos = p.evaluate(BOS); p.mouse.click(*bos) if bos else None; p.wait_for_timeout(100)
        ok("  Boş yere dokunmak saymadı", p.locator("svg.iz-ara-dokun").count() == 1)
        yanlis = n == 1; hed = next(x for x in a["dokun"] if x != a["hedef"]) if yanlis else a["hedef"]
        for x in a["dokun"]: ok(f"  '{x}' fareyle dokunulabilir", p.evaluate(NOKTA, [x, 0]) is not None)
        for x, y in a.get("es", {}).items(): ok(f"  '{x}' de '{y}' sayılır", p.evaluate(NOKTA, [x, 0]) is not None and p.get_attribute(f".iz-sahne svg #{x}", "data-ara") == y); hed = x if not yanlis and y == hed else hed
        ok("  Gizlenecek ögeler gizli", all(float(p.evaluate("i => getComputedStyle(document.querySelector('.iz-sahne svg #' + i)).opacity", x)) < .05 for x in a.get("gizle", [])))
        p.evaluate("window.__soz = []"); p.mouse.click(*p.evaluate(NOKTA, [hed, 0])); p.wait_for_timeout(60)
        ok(f"  {'Yanlış' if yanlis else 'Doğru'} dokunuş: geri bildirim, doğru yer parlıyor", ("Burası değil" if yanlis else "Evet, burası") in p.inner_text(".iz-ara") and p.evaluate("id => document.querySelector('.iz-sahne svg #' + id).classList.contains('iz-vurgu')", a["hedef"]))
        if RES: p.wait_for_timeout(150); p.screenshot(path=f"{RES}-{i + 1}-cevap.png")
        p.wait_for_function("() => document.querySelector('.iz-ara').hidden", timeout=8000); p.wait_for_timeout(150); soz = p.evaluate("window.__soz")
        ok("  Animasyon sıradaki adımdan sürdü, etiketler geri geldi", (duz(bl["adimlar"][a["sonra"] + 1]["s"])[:25] in duz("".join(soz[1:])) if EN else sesad(bl["adimlar"][a["sonra"] + 1]["s"])[:25] in soz[1]) and p.evaluate("document.querySelector('.iz-kontrol').hidden === false && !document.querySelector('.iz-ara-acik, [data-ara]')"), str(soz))
        p.wait_for_selector(".iz-soru:not([hidden])", timeout=60000); ok("  Bölüm sonu sorusu yerinde", re.sub(r"\{\{|\}\}", "", bl["sor"]["soru"]).split(".")[0] in p.inner_text(".iz-soru"))
        if n == 0:
            p.click("[data-iz=bastan]"); p.wait_for_selector(".iz-soru:not([hidden])", timeout=60000); ok("  'Bölümü baştan' izlenince ara soru yeniden gelmedi", p.evaluate("t => window.__soz.filter(x => x === t).length", sesad(a["soru"])) == 0)
    st = ls(p, f"hk:{KONU}"); ok("Ara soru puana yazılmadı", not st["s"], str(st))
    # robot bir kez seslenir
    git(p, B[0][0]); p.wait_for_selector("svg.iz-ara-dokun", timeout=60000); p.evaluate("window.__soz = []"); p.wait_for_timeout(23000)
    c = [x for x in p.evaluate("window.__soz") if x.startswith("Seni bekliyorum")]; ok("10 sn dokunmayınca robot yalnız bir kez seslendi", len(c) == 1, str(c)); p.mouse.click(*p.evaluate(NOKTA, [B[0][1]["ara"]["hedef"], 6]))
    p.wait_for_timeout(50); ok("6 piksel yanına dokunmak da sayıldı", "Evet, burası" in p.inner_text(".iz-ara"))
    # soru açıkken menüden başka bölüme geçilir: eski sorunun 10 sn'lik seslenişi yeni bölümü kesmez (25 Aralık 2026 düzeltmesi)
    if len(B) > 1:
        yer = lambda i: i - sum(1 for f in FILM if f < i); git(p, yer(B[0][0])); p.wait_for_selector("svg.iz-ara-dokun", timeout=60000); p.wait_for_timeout(9000); git(p, yer(B[1][0])); p.evaluate("window.__soz = []"); p.wait_for_timeout(1800)
        ok("Soru açıkken başka bölüme geçince eski soru seslenmedi", not any(sesad(B[0][1]["ara"]["soru"]) in x for x in p.evaluate("window.__soz"))); p.wait_for_selector("svg.iz-ara-dokun", timeout=60000); ok("  Yeni bölüm takılmadan kendi sorusuna geldi", B[1][1]["ara"]["soru"] in p.inner_text(".iz-ara"))
    # hap
    H = V.get("hap", []); son = p.locator("[data-hkgit]").count(); hs = next(k for k in range(son) if "Hap bilgi" in p.locator("[data-hkgit]").nth(k).inner_text())
    if H:
        git(p, hs); p.evaluate("window.__soz = []")
        for k, h in enumerate(H):
            S = re.search(r"\{([^{}]*\|[^{}]*)\}", h["c"])[1].split("|"); tam = re.sub(r"\{\{|\}\}", "", D["akildaKalsin"][h["i"]])
            p.wait_for_selector(f".hap-bos.okunuyor[data-hap-bos='{h['i']}']", timeout=20000); p.wait_for_timeout(400)
            soz = p.evaluate("window.__soz"); ok(f"Hap {h['i'] + 1}: robot boşlukta durdu, cevabı söylemedi", S[0] not in soz[-1], soz[-1])
            if RES: p.screenshot(path=f"{RES}-hap{k + 1}.png")
            if k == 0:
                p.wait_for_timeout(10500); ok("  10 sn seçmeyince robot seslendi", sum("Seni bekliyorum" in x for x in p.evaluate("window.__soz")) == 1)
                p.click("#hkBox [data-hk-ileri]"); p.wait_for_timeout(100); ok("  Devam bir kez hatırlattı, geçmedi", p.locator(".hap-liste").count() == 1)
            p.click(f"[data-hap-bos='{h['i']}'] [data-hs=\"{S[0] if k == 0 else S[1]}\"]"); p.wait_for_timeout(60)
            ok(f"  {'Doğru' if k == 0 else 'Yanlış'} seçim: cümle doğru kelimeyle tamam", p.locator(".hap-liste > li").nth(h["i"]).inner_text().replace("\n", " ").strip().endswith(tam) and p.locator(".hap-kelime.gosterildi").count() == (0 if k == 0 else 1), p.locator(".hap-liste > li").nth(h["i"]).inner_text())
        p.wait_for_function("!document.querySelector('.hap-liste .bekliyor, .hap-liste .okunuyor, .hap-bos')", timeout=20000); ok("Hap sonuna kadar okundu", hs in ls(p, f"hk:{KONU}")["b"])
        if RES: p.screenshot(path=f"{RES}-hap-son.png")
        git(p, hs - 1); git(p, hs); ok("Biten hap bilgide boşluk yeniden sorulmaz", p.locator(".hap-bos").count() == 0)
    ol = p.evaluate(OLAY); ar = [o for o in ol if o["olay"] == "ara-soru"]; hb = [o for o in ol if o["olay"] == "hap-bosluk"]
    ok("Kayıtlar: ara-soru ve hap-bosluk", [o["sonuc"] for o in ar] == [0 if n == 1 else 1 for n in range(len(B))] + [1] and ar[-1]["cagri"] and not ar[0]["cagri"] and ar[-1]["sureSn"] > 20 and [o["sonuc"] for o in hb] == [1, 0][:len(H)], str([(o["sonuc"], o["sureSn"], o["cagri"]) for o in ar]))
    ok("Konsol hatası yok", not p.hata, str(p.hata[:3]))
    # ayar kapalı
    p = sayfa(b, {"gorunum": "hizli", "araSoru": False}); p.goto(f"http://localhost:8765/{KOD}/#{KONU}/hizli"); git(p, B[0][0]); p.wait_for_selector(".iz-soru:not([hidden])", timeout=60000); ok("Ayar kapalı: ara soru yok", sesad(B[0][1]["ara"]["soru"]) not in p.evaluate("window.__soz"))
    if H: git(p, hs); ok("Ayar kapalı: hap boşluksuz", p.locator(".hap-bos").count() == 0)
    # Detaylı
    p = sayfa(b, {"gorunum": "detayli"}); _h = {k: v for k, v in D.items() if k != "hazirlik"}; p.route(f"**/konular/{KONU}.json*", lambda r: r.fulfill(json=_h))   # Matematik'te Öğren'in başındaki Hazırlık atlanır
    p.goto(f"http://localhost:8765/{KOD}/#{KONU}"); p.click("[data-tab=ogren]"); p.click(".iz-baslat"); p.wait_for_selector(".iz-soru:not([hidden])", timeout=60000); ok("Detaylı: ara soru yok", sesad(B[0][1]["ara"]["soru"]) not in p.evaluate("window.__soz"))
    # tablet ve telefon: soru ekranda
    for ad, w, h in (("tablet", 1180, 820), ("telefon", 390, 844)):
        p = sayfa(b, {"gorunum": "hizli"}, w, h); p.goto(f"http://localhost:8765/{KOD}/#{KONU}/hizli"); p.wait_for_selector(".iz-sahne"); p.locator("[data-hkgit]").nth(B[0][0]).dispatch_event("click")
        p.wait_for_selector("svg.iz-ara-dokun", timeout=60000); p.wait_for_timeout(600); y = p.evaluate("[document.querySelector('.iz-sahne').getBoundingClientRect().top, document.querySelector('.iz-ara').getBoundingClientRect().bottom, document.documentElement.scrollWidth - innerWidth]")
        ok(f"{ad}: animasyon ve soru aynı ekranda, taşma yok", y[0] >= 0 and y[1] <= h and y[2] <= 0, str(y))
        if RES: p.screenshot(path=f"{RES}-{ad}.png")
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
