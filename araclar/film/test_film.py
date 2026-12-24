"""Sitede çizilen film testi (Playwright). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/film/test_film.py <kod> <konu> [--resim /tmp/fl] — film gerçek süresinde oynar (≈3 dk).
Denetler: veri (cümle ≤ 32 kelime, soru şeması, sahnesi olmayan adım), Hızlı şeridinde film, oynatma, duraklat/devam, alt yazı, yanlış → ipucu → doğru,
dokunmalı soru, bitiş kaydı, sonraki adım, bölüm değişince filmin durması, konsol hatası."""
import json, os, re, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ses")); import uret as U   # ücretli ses dosyası adları (filmSes)
from playwright.sync_api import sync_playwright
KOD, KONU = sys.argv[1], sys.argv[2]; RES = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "public", KOD))
F = json.load(open(f"{KOK}/film/{KONU}.json", encoding="utf-8")); D = json.load(open(f"{KOK}/konular/{KONU}.json", encoding="utf-8")); JS = open(f"{KOK}/film/{KONU}.js", encoding="utf-8").read()
V = json.load(open(f"{KOK}/izle/{KONU}.json", encoding="utf-8")); SONUC = []
def ok(ad, k, ek=""): SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""), flush=True)
L = F["adimlar"]; ids = [a["id"] for a in L]; SOR = [a["sor"] for a in L if a.get("sor")]
ok("kimlikler benzersiz ve hepsinin sahnesi var", len(set(ids)) == len(ids) and all(re.search(rf"\b{i}\b", JS) for i in ids))
uz = [a["id"] for a in L if a.get("s") and len(a["s"].split()) > 32]; ok("cümleler en çok 32 kelime", not uz, str(uz))
ok("sorular: doğru şık, ipucu, dağılım", all(0 <= q["dogru"] < len(q["secenekler"]) and q.get("ipucu") for q in SOR) and len({q["dogru"] for q in SOR if not q.get("dokun")}) > 1)
eski = {k["soru"]["soru"] for k in D["kavramlar"] if k.get("soru")} | {q["soru"] for q in D["sorular"]} | {b["sor"]["soru"] for b in V["bolumler"]}
ok("konudaki sorularla aynı değil", not [q["soru"] for q in SOR if q["soru"] in eski])
print(f"   {len(L)} adım, {len(SOR)} soru, {sum(len(a['s'].split()) for a in L if a.get('s'))} kelime")
SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = []; let no = 0;
  const ss = { getVoices: () => v, speak(u) { const n = ++no; window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => n === no && u.onend && u.onend(), u.text.split(' ').length * 300); }, cancel() { no++; }, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_context(viewport={"width": 1366, "height": 768}).new_page(); hata = []
    p.on("pageerror", lambda e: hata.append(str(e))); p.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text else None)
    mp3 = set(); p.on("response", lambda y: mp3.add(y.url.split("/")[-1][:-4]) if y.url.endswith(".mp3") and y.ok else None)
    p.route("**/fonts.g*/**", lambda r: r.abort()); p.add_init_script(SES)
    resim = lambda ad: p.screenshot(path=f"{RES}-{ad}.png") if RES else None
    p.goto(f"http://localhost:8765/{KOD}/#{KONU}/hizli"); p.wait_for_selector("[data-hkgit]")
    n = p.locator("[data-hkgit]").count(); beklenen = len(V["bolumler"]) - len(D["film"]["yerine"]) + 1; fi = min(D["film"]["yerine"])
    ok("Hızlı'da film, animasyon bölümlerinin yerinde", "Film:" in p.locator("[data-hkgit]").nth(fi).inner_text() and p.locator("[data-hkgit]:has-text('Film:')").count() == 1 and n >= beklenen + 2, str(n))
    p.click(f"[data-hkgit='{fi}']"); p.wait_for_selector(".film canvas"); p.wait_for_timeout(1500); resim("1-oynuyor")
    k = p.evaluate("(() => { const r = document.querySelector('.film-kare').getBoundingClientRect(), z = document.querySelector('.film .iz-kontrol').getBoundingClientRect(); return [r.width, z.bottom, innerHeight]; })()"); ok("film ve düğmeler ekrana sığıyor", k[1] <= k[2], str(k))
    p.click("[data-f=dur]"); a1 = p.evaluate("document.querySelector('.film canvas').toDataURL('image/jpeg', .3).length"); p.wait_for_timeout(700); a2 = p.evaluate("document.querySelector('.film canvas').toDataURL('image/jpeg', .3).length"); ok("Duraklat kareyi donduruyor", a1 == a2)
    p.click("[data-f=dur]"); p.click("[data-f=alt]"); p.wait_for_timeout(300); ok("Alt yazı açılıyor", p.is_visible(".film-alt") and p.inner_text(".film-alt") in [a.get("s") for a in L]); resim("2-altyazi"); p.click("[data-f=alt]")
    t0 = time.time()
    for no, q in enumerate(SOR):
        p.wait_for_selector(".film-soru:not([hidden]) [data-fs]", timeout=120000); p.wait_for_timeout(700); resim(f"3-soru{no + 1}")
        if no == 0:
            p.click(f".film-soru [data-fs='{1 - q['dogru']}']"); p.wait_for_timeout(200); ok("yanlışta ipucu", q["ipucu"] in p.inner_text(".film-geri")); resim("4-ipucu")
        p.click(f".film-soru [data-fs='{q['dogru']}']"); p.wait_for_selector(".film-ileri"); p.wait_for_timeout(150); resim(f"5-dogru{no + 1}")
        kut = p.evaluate("(() => { const a = document.querySelector('.film-panel').getBoundingClientRect(), k = document.querySelector('.film-kare').getBoundingClientRect(); return a.left >= k.left - 1 && a.right <= k.right + 1 && a.bottom <= k.bottom + 1; })()"); ok(f"soru {no + 1}: doğru, panel karenin içinde", "✓" in p.inner_text(".film-geri") and kut)
        p.click(".film-ileri")
    p.wait_for_selector(".hk-film ~ .iz-son [data-hk-ileri]", timeout=60000); print(f"   film süresi (sorular hızlı geçilerek): {time.time() - t0:.0f} sn"); resim("6-bitti")
    ok("film bitti, bölüm işaretlendi", p.get_attribute(f"[data-hkgit='{fi}']", "class").find("bitti") >= 0)
    soz = p.evaluate("window.__soz")
    if D.get("filmSes"):   # onaylı film: her cümle hazır dosyadan çalmalı, tarayıcı sesine düşmemeli
        anah = U.anahtar(json.load(open(f"{KOK}/ders.json", encoding="utf-8"))["bot"]["ses"]); yok = [a["id"] for a in L if a.get("s") and U.h_of(anah, U.ses_metin(a["s"])) not in mp3]
        ok("bütün cümleler robotun hazır sesiyle çaldı", not yok and not soz, f"dosyası çalmayan {yok}, tarayıcı sesi {soz[:3]}")
    else: ok("bütün cümleler okundu", all(a["s"] in soz for a in L if a.get("s")), str([a["id"] for a in L if a.get("s") and a["s"] not in soz]))
    p.click(".hk-film ~ .iz-son [data-hk-ileri]"); p.wait_for_selector(".hap-liste"); ok("filmden sonra Hap bilgi", True)
    p.click(f"[data-hkgit='{fi}']"); p.wait_for_timeout(1200); p.click("[data-hkgit='0']"); p.wait_for_timeout(500); s1 = p.evaluate("window.__soz.length"); ok("başka bölüme geçince film duruyor", p.locator(".film").count() == 0)
    ol = p.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; })""")
    ok("kayıt: film-soru × soru sayısı, film-bitti", sum(o["olay"] == "film-soru" for o in ol) == len(SOR) and any(o["olay"] == "film-bitti" for o in ol))
    ok("konsol hatası yok", not hata, str(hata[:3])); b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti"); sys.exit(0 if all(SONUC) else 1)
