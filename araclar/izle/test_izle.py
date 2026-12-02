"""İzle adımı testi (Playwright). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_izle.py <kod> <konu> [--resim klasör] [--yazi]
Bütün bölümleri oynatır (sahte ses, sahte saat), her bölüm sonunda soruyu önce bir kez yanlış sonra doğru cevaplar,
Öğren'in Devam'ının ancak sonda açıldığını ve yeniden açınca hemen açık olduğunu denetler. --resim: her bölüm sonunda ekran görüntüsü."""
import json, os, sys
from playwright.sync_api import sync_playwright

KOD, KONU = sys.argv[1], sys.argv[2]
RESIM = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
YAZI = "--yazi" in sys.argv
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
V = json.load(open(os.path.join(KOK, "public", KOD, "izle", KONU + ".json"), encoding="utf-8"))
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """
(() => { const v = [{name: 'Microsoft Emel Online (Natural)', lang: 'tr-TR'}];
  window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 40); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true });
  window.SpeechSynthesisUtterance = function (t) { this.text = t; };
})();"""

with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={"width": 1366, "height": 900})
    page = ctx.new_page(); hata = []
    page.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text else None)
    page.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)))
    page.route("**/fonts.g*/**", lambda r: r.abort())
    page.route("**/ortak/bulut.js", lambda r: r.fulfill(body="", content_type="text/javascript"))
    page.add_init_script(SES + "localStorage.setItem('ela7:ayar', JSON.stringify({mod:'ozel', sikBekle:true, oyunKilit:true, ogrenKilit:true, hataDur:true, kartBekle:true, tamamEsik:75}));"
                         + ("localStorage.setItem('ela7:izle-yazi','true');" if YAZI else ""))
    page.clock.install()
    page.goto(f"http://localhost:8765/{KOD}/#{KONU}"); page.wait_for_selector("#panel .stage")
    page.click("[data-tab=ogren]"); page.clock.run_for(500)
    page.evaluate("document.querySelectorAll('.koc').forEach(x => x.remove())")
    page.wait_for_selector(".iz-baslat")
    ok("Öğren İzle adımıyla başlıyor", page.is_visible(".iz-stage"))
    ok("Devam ilk izleyişte kapalı", page.is_disabled("[data-next]"))
    if RESIM: os.makedirs(RESIM, exist_ok=True); page.locator(".iz-stage").screenshot(path=f"{RESIM}/{KONU}-0.png")
    page.click(".iz-baslat")
    for i, bol in enumerate(V["bolumler"]):
        for _ in range(400):
            page.clock.run_for(500)
            if page.is_visible(".iz-soru:not([hidden]) .rd-balon"): break
        ok(f"Bölüm {i + 1} sonunda soru geldi", page.is_visible(".iz-soru:not([hidden])"))
        if RESIM: page.locator(".iz-stage").screenshot(path=f"{RESIM}/{KONU}-{i + 1}.png")
        q = bol["sor"]
        if "hedef" in q:
            yanlis = next(x for x in page.locator(".iz-sahne svg [data-tik]").evaluate_all("e => e.map(x => x.id)") if x != q["hedef"])
            page.locator(f".iz-sahne svg #{yanlis}").dispatch_event("click")
            ok(f"Bölüm {i + 1}: yanlışta ipucu", "Tam değil" in page.inner_text(".iz-geri"))
            page.locator(f".iz-sahne svg #{q['hedef']}").dispatch_event("click")
        else:
            page.click(f"[data-izs='{1 - q['dogru']}']")
            ok(f"Bölüm {i + 1}: yanlışta ipucu", "Tam değil" in page.inner_text(".iz-geri"))
            page.click(f"[data-izs='{q['dogru']}']")
        ok(f"Bölüm {i + 1}: doğru cevap kabul", "✓" in page.inner_text(".iz-geri"))
        son = i == len(V["bolumler"]) - 1
        ok(f"Bölüm {i + 1}: Devam {'açık' if son else 'kapalı'}", page.is_disabled("[data-next]") != son)
        if not son: page.click("[data-iz=sonraki]")
    ok("Anlatım cümleleri okundu", YAZI or len(page.evaluate("window.__soz")) >= sum(len(x["adimlar"]) for x in V["bolumler"]))
    kay = page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result.filter(x => x.olay === 'izle' || x.olay === 'izle-bitti').map(x => x.olay + ':' + (x.sonuc ?? ''))); }; })""")
    ok("Kayıt: her bölüm için izle olayı + izle-bitti", kay.count("izle-bitti:") == 1 and len([k for k in kay if k.startswith("izle:")]) == len(V["bolumler"]), str(kay))
    page.click("[data-next]"); page.clock.run_for(300)
    ok("Devam → ilk kavram kartı", page.is_visible(".info-grid"))
    page.reload(); page.wait_for_selector("#panel .stage"); page.click("[data-tab=ogren]"); page.clock.run_for(300)
    page.evaluate("document.querySelectorAll('.koc').forEach(x => x.remove())")
    if page.is_visible("[data-prev]:not([disabled])"): page.click("[data-prev]"); page.clock.run_for(300)
    ok("Yeniden açınca İzle'de Devam hemen açık", page.is_visible(".iz-stage") and not page.is_disabled("[data-next]"))
    ok("Konsol hatası yok", not hata, " | ".join(hata[:3]))
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
