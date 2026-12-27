"""⚡ Hızlı, animasyonsuz konu: kartta "cümlede göster" + boşluklu hap + kısaltılmış kart. Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/hizli/test_kart_ara.py <kod> <konu> [--resim /tmp/ka]"""
import json, os, re, sys
from playwright.sync_api import sync_playwright
KOD, KONU = sys.argv[1:3]; RES = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); D = json.load(open(f"{K}/public/{KOD}/konular/{KONU}.json", encoding="utf-8")); HZ = D["hizli"]
KV = [{**k, **{a: b for a, b in HZ["kart"].get(k["ad"], {}).items() if a != "ara"}} for k in D["kavramlar"]]   # Hızlı'da görünen (kısaltılmış) kart
EN = json.load(open(f"{K}/public/{KOD}/ders.json", encoding="utf-8")).get("dil") == "en"
SIRA = [i for i, k in enumerate(KV) if "ara" in HZ["kart"].get(k["ad"], {})]; SONUC = []
def ok(ad, k, ek=""): SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))
SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}, {name: 'Microsoft Jenny Online (Natural)', lang: 'en-US'}]; window.__soz = []; window.__en = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); if (u.lang === 'en-US') window.__en.push(u.text); setTimeout(() => u.onstart && u.onstart(), 2); setTimeout(() => u.onend && u.onend(), 25); }, cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
OLAY = """() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; })"""
def sayfa(b, ayar, w=1366, h=768, ek=""):
    p = b.new_context(viewport={"width": w, "height": h}).new_page(); p.hata = []
    p.on("console", lambda m: p.hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None); p.on("pageerror", lambda e: p.hata.append("PAGEERROR " + str(e)))
    p.route("**/fonts.g*/**", lambda r: r.abort()); p.route("**/ses/*", lambda r: r.fulfill(status=404, body="")); p.add_init_script(SES)
    p.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) { localStorage.setItem('ela7:ayar', '%s'); %s } } catch (e) {}" % (json.dumps(ayar), ek)); return p
def ac(p): p.goto(f"http://localhost:8765/{KOD}/#{KONU}/hizli"); p.wait_for_selector("[data-hkgit]", state="attached")
def git(p, i): p.locator("[data-hkgit]").nth(i).dispatch_event("click")
soru = lambda i: HZ["kart"][KV[i]["ad"]]["ara"]
duz = lambda s: re.sub(r"\W+", "", s).lower()
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = sayfa(b, {"gorunum": "hizli"}); ac(p)
    for n, i in enumerate(SIRA):
        a = soru(i); git(p, i); p.evaluate("window.__soz = []"); git(p, i); p.wait_for_selector(".kart-ara", timeout=20000); p.wait_for_timeout(500); soz = p.evaluate("window.__soz")
        son = (KV[i]["aciklama"] if a["yer"] == "a" else re.sub(r"\s*\(s\. [^)]*\)\s*$", "", KV[i]["ek"])).split()[-1]; top = duz("".join(soz)); sq = duz(a["soru"])   # {{…}} parçaları ayrı okunur: birleştirip bak
        ok(f"Kart {i + 1} ({KV[i]['ad']}): robot {'açıklamadan' if a['yer'] == 'a' else 'karttan'} sonra durdu, soruyu söyledi", top.endswith(sq) and (re.search(r"\d", son) or top[:-len(sq)].endswith(duz(son)[-5:])), str(soz[-3:]))
        y = p.evaluate("(() => { const r = document.querySelector('.kart-ara').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; })()"); ok("  Soru ve cümle ekranda", y[0] >= 0 and y[1] <= y[2] + 1, str(y))
        ok("  Devam kilitli", "kilitli" in p.get_attribute("[data-hk-ileri]", "class"))
        if RES: p.wait_for_timeout(300); p.screenshot(path=f"{RES}-{i + 1}-soru.png")
        yanlis = n == 1; p.evaluate("window.__soz = []"); p.locator(f".kart-ara [data-ka='{0 if yanlis else 1}']").first.click()
        ok(f"  {'Yanlış' if yanlis else 'Doğru'} dokunuş: geri bildirim, doğru parça yeşil", ("Burası değil" if yanlis else "Evet, burası") in p.inner_text(".ka-geri") and p.locator("[data-ka='1'].dogru").count() == 1)
        if RES: p.wait_for_timeout(100); p.screenshot(path=f"{RES}-{i + 1}-cevap.png")
        p.wait_for_function("!document.querySelector('[data-hk-ileri]').classList.contains('kilitli')", timeout=20000); soz = p.evaluate("window.__soz")
        ok("  Kart kaldığı yerden sürdü, sonuna kadar okundu", any(x.startswith("Akılda kalsın") for x in soz[-3:]) and not any(duz(x) == duz(KV[i]["aciklama"].split(".")[0]) for x in soz[1:]), str(soz))
        if EN and "·" not in a["cumle"]: ok("  Cümle İngilizce sesle okundu", re.sub(r"\{\+?|\}", "", a["cumle"]) in p.evaluate("window.__en"), str(soz[:3]))
        p.click("[data-hk-ileri]"); ok("  Sonra kavram sorusu geldi", p.locator(".hk-soru .q").count() == 1); p.click("[data-hk-geri]"); p.wait_for_timeout(1500); ok("  Geri dönünce cümle yeniden sorulmadı", p.locator(".kart-ara").count() == 0)
    KIS = [i for i, k in enumerate(KV) if set(HZ["kart"].get(k["ad"], {})) - {"ara"}]
    for i in KIS if EN else KIS[:2]: git(p, i); t = p.inner_text("#hkBox"); ok(f"Kart {i + 1}: kaynak notu Hızlı'da yok", "kitap dışı" not in t and not re.search(r"Kitap .* (sorar|yazdırır|buldurur)" + (r"|\bKitap(ta|taki)?\b|\bKitabın\b|\bWorkbook|\((SB |WB )?s\." if EN else ""), t), t[:200])
    st = json.loads(p.evaluate(f"localStorage.getItem('ela7:{KOD}:hk:{KONU}')")); ok("Puana yazılmadı", not st["s"], str(st))
    git(p, SIRA[2] if len(SIRA) > 2 else SIRA[0])
    q = sayfa(b, {"gorunum": "hizli"}); ac(q); git(q, SIRA[0]); q.wait_for_selector(".kart-ara"); q.evaluate("window.__soz = []"); q.wait_for_timeout(22500); c = [x for x in q.evaluate("window.__soz") if x.startswith("Seni bekliyorum")]; ok("10 sn dokunmayınca bir kez seslendi", len(c) == 1, str(c))
    git(q, SIRA[1]); q.evaluate("window.__soz = []"); q.wait_for_selector(".kart-ara"); ok("Soru açıkken başka karta geçilince o kart kendi sorusuna geldi", q.locator(".kart-ara").count() == 1 and re.sub(r"[{}]", "", soru(SIRA[1])["soru"]) in q.inner_text(".kart-ara"))
    q.click("[data-kart-oku]"); q.wait_for_timeout(100); q.click("[data-kart-oku]"); q.wait_for_timeout(60); ok("Ses kapatılıp açılınca kart baştan, soru yeniden gelecek", q.locator(".kart-ara").count() == 0); q.wait_for_selector(".kart-ara")
    # hap
    hs = next(k for k in range(p.locator("[data-hkgit]").count()) if "Hap bilgi" in p.locator("[data-hkgit]").nth(k).inner_text()); git(p, hs)
    for h in HZ["hap"]:
        d = re.search(r"\{([^{}|]+)\|", h["c"])[1]; p.wait_for_selector(f".hap-bos.okunuyor[data-hap-bos='{h['i']}']", timeout=20000); p.wait_for_timeout(200)
        if RES and h is HZ["hap"][0]: p.screenshot(path=f"{RES}-hap.png")
        p.locator(f"[data-hap-bos='{h['i']}'] [data-hs]").filter(has_text=re.compile("^" + re.escape(d) + "$")).click(); ok(f"Hap {h['i'] + 1}: boşluk tamamlandı", duz(p.locator(".hap-liste > li").nth(h["i"]).inner_text()) == duz(f"{h['i'] + 1}" + D["akildaKalsin"][h["i"]]), p.locator(".hap-liste > li").nth(h["i"]).inner_text())
    p.wait_for_function("!document.querySelector('.hap-liste .bekliyor, .hap-liste .okunuyor')", timeout=30000); ok("Hap sonuna kadar okundu", True); ok("“·” işareti çarpı diye okunmadı", KOD.startswith("mat") or not any("çarpı" in x for x in p.evaluate("window.__soz")))
    e = [x for x in p.evaluate(OLAY) if x["olay"] == "ara-soru"]; ok("Kayıt: kavram, cevap, sonuç", len(e) == len(SIRA) and all(x["kart"] and x["kavram"] and x["cevap"] for x in e) and [x["sonuc"] for x in e][1] == 0, str(e)[:300]); ok("Konsol hatası yok", not p.hata and not q.hata, str((p.hata + q.hata)[:3]))
    # ses kapalı: kart okunduktan sonra Devam'da sorulur
    s = sayfa(b, {"gorunum": "hizli"}, ek=f"localStorage.setItem('ela7:kartSes', 'false'); localStorage.setItem('ela7:{KOD}:ogren-bitti:{KONU}', 'true');"); ac(s); git(s, SIRA[0]); s.wait_for_timeout(300); ok("Ses kapalı: kart açılınca soru yok", s.locator(".kart-ara").count() == 0)
    s.click("[data-hk-ileri]"); ok("  Devam'a basınca cümle geldi", s.locator(".kart-ara").count() == 1); s.click("[data-hk-ileri]"); ok("  İkinci dokunuşta hatırlattı", s.locator(".kart-ara").count() == 1); s.click(".kart-ara [data-ka='1']"); s.wait_for_selector(".hk-soru .q", timeout=5000); ok("  Cevaptan sonra kavram sorusu, robot konuşmadı", s.evaluate("window.__soz.length") == 0, str(s.evaluate("window.__soz")))
    # ayar kapalı ve Detaylı
    s = sayfa(b, {"gorunum": "hizli", "araSoru": False}); ac(s); git(s, SIRA[0]); s.wait_for_function("window.__soz.some(x => x.startsWith('Akılda kalsın'))"); ok("Ayar kapalı: cümle sorusu yok", s.locator(".kart-ara").count() == 0); git(s, hs); ok("  Hap boşluksuz", s.locator(".hap-bos").count() == 0)
    s = sayfa(b, {"gorunum": "detayli", "ogrenKilit": False}); s.goto(f"http://localhost:8765/{KOD}/#{KONU}"); s.wait_for_selector("#panel"); s.wait_for_timeout(500); ok("Detaylı: cümle sorusu yok", s.locator(".kart-ara").count() == 0)
    for ad, w, h in (("tablet", 1180, 820), ("telefon", 390, 844)):
        s = sayfa(b, {"gorunum": "hizli"}, w, h); ac(s); git(s, SIRA[1]); s.wait_for_selector(".kart-ara"); s.wait_for_timeout(900); y = s.evaluate("(() => { const r = document.querySelector('.kart-ara').getBoundingClientRect(); return [r.top, r.bottom, innerHeight, document.documentElement.scrollWidth - innerWidth]; })()"); ok(f"{ad}: soru ekranda, taşma yok", y[0] >= 0 and y[1] <= y[2] + 1 and y[3] <= 0, str(y))
        if RES: s.screenshot(path=f"{RES}-{ad}.png")
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
