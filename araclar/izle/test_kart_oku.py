"""Sesli kart testi (Playwright; 5 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_kart_oku.py <kod> <konu>   (ör. din1 u2k1, ing1 u1k1, mat1 u1k1)
Denetler: İzle'siz konuda ilk bilgi kartında "<robot> okusun" düğmesi; ilk okumada Devam kilitli, okuma bitince açılır;
okunan cümleler: kavram adı, açıklama, "Akılda kalsın"; okunan cümle sarı (okunuyor); İngilizce derste {{…}} ve kavram adı
en-US sesiyle; Veli ayarı kartOku: false → eski düzen (Dinle düğmesi, okuma yok); konsol hatası yok."""
import json, os, sys
from playwright.sync_api import sync_playwright

KOD, KONU = sys.argv[1], sys.argv[2]
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DERS = json.load(open(os.path.join(KOK, "public", KOD, "ders.json"), encoding="utf-8"))
D = json.load(open(os.path.join(KOK, "public", KOD, "konular", KONU + ".json"), encoding="utf-8"))
EN = DERS.get("dil") == "en"
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Emel Online (Natural)', lang: 'tr-TR'}, {name: 'Microsoft Jenny Online (Natural)', lang: 'en-US'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push([u.text, u.lang]); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 120); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

def ilk_kart(page):
    page.goto(f"http://localhost:8765/{KOD}/#{KONU}"); page.wait_for_selector("#panel")
    page.click("[data-tab=ogren]"); page.wait_for_timeout(400)
    for _ in range(20):
        if page.query_selector(".stage .info-grid h3"): return True
        b = page.query_selector("[data-next]:not([aria-disabled=true]):not([disabled])") or page.query_selector("[data-hz-basla]")
        if not b:   # Isınma / soru: şıkları sırayla dene (bu testin konusu değil)
            for o in page.query_selector_all(".stage button.opt[data-o]"):
                if o.is_enabled(): o.click(); page.wait_for_timeout(400)
                if page.query_selector("[data-next]:not([aria-disabled=true]):not([disabled])"): break
            b = page.query_selector("[data-next]:not([aria-disabled=true]):not([disabled])")
            if not b: return False
        b.click(); page.wait_for_timeout(300)
    return False

with sync_playwright() as pw:
    br = pw.chromium.launch(); hata = []
    for kapali in (False, True):
        ctx = br.new_context(viewport={"width": 1366, "height": 900}); page = ctx.new_page()
        page.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None)
        page.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)))
        page.route("**/fonts.g*/**", lambda r: r.abort())
        page.route("**/ortak/bulut.js", lambda r: r.fulfill(body="", content_type="text/javascript"))
        page.route(f"**/{KOD}/ses/*", lambda r: r.fulfill(status=404, body=""))
        page.add_init_script(SES)
        ayar = {"mod": "destekli", "hazirlikAtla": True}
        if kapali: ayar["kartOku"] = False
        page.add_init_script(f"localStorage.setItem('ela7:ayar', JSON.stringify({json.dumps(ayar)})); localStorage.setItem('ela7:{KOD}:hazirlik:{KONU}', JSON.stringify({{r: [1,1,1,1], t: []}}));")
        ok(("[kapalı] " if kapali else "") + "İlk bilgi kartına gelindi", ilk_kart(page))
        k = D["kavramlar"][0]
        if not kapali:
            btn = page.query_selector("[data-kart-oku]")
            ok(f"'{DERS['bot']['ad']} okusun' düğmesi var", btn and DERS["bot"]["ad"] in btn.inner_text())
            ok("İlk okumada Devam kilitli", page.get_attribute("[data-next]", "aria-disabled") == "true")
            if page.get_attribute("[data-next]", "aria-disabled") == "true" and not page.evaluate("window.__soz.length"): btn.click()
            page.wait_for_timeout(300)
            ok("Okunan cümle sarı", page.query_selector("[data-okc].okunuyor") is not None)
            page.wait_for_function("() => !document.querySelector('[data-next]').hasAttribute('aria-disabled')", timeout=30000)
            ok("Okuma bitince Devam açıldı", True)
            soz = page.evaluate("window.__soz"); metin = " ".join(t for t, _ in soz)
            ok("Kavram adı okundu", k["ad"].split()[0].strip("{}") in metin, metin[:120])
            ok("'Akılda kalsın' okundu", "Akılda kalsın" in metin)
            if EN:
                en = [t for t, l in soz if l == "en-US"]
                ok(f"İngilizce kısımlar en-US sesiyle ({len(en)})", en and any(k["ad"] in t for t in en), str(soz[:4]))
            ok("Cümleler parça parça (köşeli/süslü parantez bölünmedi)", not any(("{{" in t) or ("[[" in t) for t, _ in soz))
        else:
            ok("[kapalı] Okuma düğmesi yok, eski Dinle düğmesi var", page.query_selector("[data-kart-oku]") is None and page.query_selector(".stage [data-say]") is not None)
            page.wait_for_timeout(600)
            ok("[kapalı] Kendiliğinden okuma yok", not page.evaluate("window.__soz.length"))
        ctx.close()
    ok("Konsol hatası yok", not hata, " | ".join(hata[:3]))
    br.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti")
