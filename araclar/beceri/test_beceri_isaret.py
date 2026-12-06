"""Matematik Beceri Atölyesi — u1k1 becerisi "Artı ve eksi gerçek hayatta" testi (Playwright; 7 Aralık 2026).
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_isaret.py
Denetler: #beceri-isaret açılır; kart (eksi/artı kelimeleri, başlangıç çizgisi, ★); 2 seviye (1 Kelimeden sayıya, 2 Sayıyı tanı); menüde satır
u1k1'in önünde; ilk girişte Pisi anlatıyor; kademeli adım ("… hangi işareti verir?"), yanlışta kartın satırı; tuşla cevap, hata teşhisi
(kelime / sifir / sayi); sayı doğrusunda yer; tur sonu ve seviye açılması; 2. seviyede u1k6 animasyonu ve Sayıyı tanı turu; eski toplama kaydının
0. seviyesi taşınır; olaylarda bc=isaret; robot u1k1 bağlamıyla; başlık düğmesi sıradaki beceriye; Veli Paneli; konsol hatası yok."""
import json, re, sys
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Emel Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

EKSI = ["altı", "borç", "gider", "zarar", "kaybetti", "düştü", "aşağı indi", "harcadı"]
def kelime_cevap(t):
    sayi = re.findall(r"\d+", t)
    if not sayi or t.strip() in ("deniz seviyesi", "zemin kat"): return 0
    n = int(sayi[-1])
    if "borcunu ödedi" in t: return n
    return -n if any(w in t for w in EKSI) else n

def yaz(page, v):
    s = str(v)
    for ch in s.lstrip("-"): page.click(f".kp-k[data-k='{ch}']")
    if s.startswith("-"): page.click(".kp-k[data-k='−']")
    page.click(".kp-ok")

def adim_dogru(page):
    page.wait_for_timeout(300)
    b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
    if b.count(): b.click(); page.wait_for_timeout(450); return 1
    return 0

def kayit(page):
    return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:beceri-isaret') || '{}')")

def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

def iz_soru(page, dogru):
    page.wait_for_selector("#bcIz .iz-soru:not([hidden])", timeout=90000)
    page.locator(f"#bcIz svg #{dogru}").dispatch_event("click") if isinstance(dogru, str) else page.click(f"#bcIz [data-izs='{dogru}']")
    page.wait_for_timeout(300)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    sor_govde = []
    ctx.route("**/api/sor", lambda r: (sor_govde.append(json.loads(r.request.post_data)), r.fulfill(status=200, content_type="application/json", body='{"cevap":"Tamam."}')))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))

    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : ''))")
    ok("menüde 'Beceri: Artı ve eksi' u1k1'in hemen önünde", "BC-isaret" in sira and sira[sira.index("BC-isaret") + 1] == "u1k1", str(sira))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k1 Öğren Hazır mısın? ile açılır (hazirlikKalsin: beceri başka şeyi hazırlıyor)", "Hazır mısın" in page.inner_text("#panel"), page.inner_text("#panel")[:120])
    page.click(".head-actions a[href='#beceri']"); page.wait_for_timeout(800)
    ok("başlık düğmesi → #beceri-isaret", page.url.endswith("#beceri-isaret"), page.url)
    ok("başlık: Artı ve Eksi Gerçek Hayatta", "Artı ve Eksi" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: eksi kelimeleri, artı kelimeleri, başlangıç çizgisi, ★ satırı (4 satır)", page.locator(".panel .bc-kart li").count() == 4 and "borç" in kt and "borcunu ödedi" in kt and "başlangıç çizgisi" in kt and "İşaret sayının parçasıdır" in kt, kt[:200])
    ok("kart alt başlığı 'Artı ve eksi sayılarda'", "Artı ve eksi sayılarda" in kt)
    ok("2 seviye, yalnız 1. açık", page.locator(".sev-kart").count() == 2 and page.locator("[data-bsev]").count() == 1 and page.locator("[data-bsev='1']").count() == 1)
    ok("altta öbür beceriye bağlantı (Toplama), Dedektif bağlantısı yok", page.locator(".dt-bag a[href='#beceri']").count() == 1 and page.locator(".dt-bag a[href='#dedektif']").count() == 0)

    # ---- 1. seviye: ilk girişte Pisi anlatıyor
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor (kartın 1. satırı yanık)", page.locator(".bc-anlat").count() == 1 and page.get_attribute(".bc-kart li.yanik", "data-satir") == "1")
    page.wait_for_timeout(5000)
    ok("anlatım 5 cümle, sonda sayı doğrusu ve 'Tura başla'", page.locator("[data-an-tur]:visible").count() == 1 and page.locator(".bc-anlat-nokta span.gecti").count() == 5 and page.locator(".bc-anlat-gorsel svg").count() == 1)
    ok("kayıt: anlatıldı", kayit(page).get("anlat", {}).get("1") is True)
    page.click("[data-an-tur]"); page.wait_for_timeout(400)

    # S1: adımda yanlış, sonra işaret ters, sonra doğru
    t = page.inner_text(".bc-kelime").strip(); v = kelime_cevap(t)
    ok("kelime sorusu: ifade + altı çizili kelime + tuş takımı gizli", page.locator(".bc-kelime .dt-k").count() == 1 and page.locator(".bc-yaz").is_hidden() == (v != 0), t)
    if v != 0:
        page.locator(".bc-adim .opt[data-bd='0']").click(); page.wait_for_timeout(200)
        ok("adımda yanlış: kartın satırı yanar, 'satırına bak'", page.locator(".bc-kart li.yanik").count() == 1 and "satırına bak" in page.inner_text(".bc-adim-geri"))
        adim_dogru(page)
        ok("adım doğru → tuş takımı açılır", page.locator(".bc-yaz").is_visible())
        yaz(page, -v); page.wait_for_timeout(300)
        ok("işaret ters: 'kelime' teşhisi", ("eksi demektir" in page.inner_text(".fb")) or ("artı demektir" in page.inner_text(".fb")), page.inner_text(".fb"))
        page.wait_for_timeout(300); yaz(page, v); page.wait_for_timeout(300)
    else:
        yaz(page, 5); page.wait_for_timeout(300)
        ok("sıfırda yanlış: 'başlangıç çizgisi' teşhisi", "başlangıç çizgisi" in page.inner_text(".fb"))
        yaz(page, 0); page.wait_for_timeout(300)
    ok("ikinci denemede doğru → övgü ve kapsül", "Doğru" in page.inner_text(".fb") and page.locator(".fb .bc-kap").count() == 1)
    ok("sayı doğrusu / yer bilgisi (konumda 0'ın solu/sağı, değişimde 'Bu bir değişim')", any(w in page.inner_text(".bc-alt") for w in ("0'ın", "Başlangıç çizgisi", "değişim")))
    page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    sayi_dogrusu_goruldu = False
    for i in range(1, 8):
        t = page.inner_text(".bc-kelime").strip(); v = kelime_cevap(t)
        adim_dogru(page); yaz(page, v); page.wait_for_timeout(250)
        if 0 < abs(v) <= 12 and page.locator(".bc-alt svg").count(): sayi_dogrusu_goruldu = True
        ok(f"soru {i + 1} doğru: {t} = {v}", "Doğru" in page.inner_text(".fb"), page.inner_text(".fb")) if i == 1 else None
        page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    ok("küçük sayılarda sayı doğrusu çizildi", sayi_dogrusu_goruldu)
    page.wait_for_timeout(300)
    k = kayit(page)
    ok("tur sonu: 1. seviye geçti, 2. seviye açıldı", k["sev"]["1"]["gecti"] and page.locator("[data-yeni]").count() == 1, str(k.get("sev")))
    ok("hata adımı kayıtta (kelime ya da sifir)", any(h in (k["sev"]["1"]["turlar"][0].get("h") or {}) for h in ("kelime", "sifir")), str(k["sev"]["1"]["turlar"][0]))

    # ---- 2. seviye: Sayıyı tanı (ilk girişte u1k6 animasyonu)
    page.click("[data-yeni]"); page.wait_for_timeout(800)
    ok("Sayıyı tanı: ilk girişte u1k6 animasyonu (1 / 2)", page.locator(".bc-izle #bcIz .iz-sahne").count() == 1 and "1 / 2" in page.inner_text(".bc-izle .kicker"), page.inner_text("#panel")[:120])
    iz_soru(page, "q-isr"); page.click("[data-bi-ileri]"); iz_soru(page, "q-3")
    page.click("[data-bi-ileri]"); page.wait_for_timeout(400)
    ok("2. seviye kicker ve kart ★ satırı", "2. SEV" in page.inner_text(".bc-stage .kicker").upper() and page.locator(".bc-kart li[data-satir='0']").count() == 1)
    for i in range(8):
        if page.locator(".bc-toklar.dokun").count():
            for j in page.evaluate("[...document.querySelectorAll('.bc-tok:not(.bc-tok-op)')].map(b => b.dataset.tok)"):
                page.click(f".bc-tok[data-tok='{j}']"); page.wait_for_timeout(100)
        else: page.locator(".bc-opts .opt[data-td='1']").click()
        page.wait_for_timeout(200); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    k = kayit(page)
    ok("Sayıyı tanı turu: 8/8, seviye geçti, beceri tamam → tekrar zamanı kuruldu", k["sev"]["2"]["turlar"][0]["d"] == 8 and k["sev"]["2"]["gecti"] and k.get("tekrar"), str(k.get("tekrar")))
    ok("tur sonu mesajı: 'artıyı ve eksiyi her yerde'", "her yerde" in page.inner_text("#panel"))
    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(800)
    ok("menüde Artı ve eksi ✓", page.locator(".yan-tam .topic.beceri[data-beceri='isaret'] .tik-tamam").count() == 1)
    page.click(".head-actions a[href='#beceri']"); page.wait_for_timeout(800)
    ok("Artı ve eksi bitince başlık düğmesi → toplama (#beceri)", page.url.endswith("#beceri") and "Toplama" in page.inner_text(".konu-head h2"), page.url)

    # ---- Robot bağlamı ve olaylar
    page.goto(f"{URL}/mat1/#beceri-isaret"); page.wait_for_timeout(800)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    if page.locator(".bot-fab").count():
        page.click(".bot-fab"); page.wait_for_timeout(300)
        page.fill("#botForm input, #botForm textarea", "Borç neden eksi?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
        ok("robot sorusu u1k1 bağlamıyla gider", bool(sor_govde) and sor_govde[-1]["konu"] == "u1k1", str(sor_govde[-1:]))
        page.keyboard.press("Escape")
    ev = olaylar(page); bs = [e for e in ev if e["olay"] == "beceri-soru"]
    ok("beceri-soru olaylarında bc=isaret, kelime sorusunda tur/kelime alanı", bs and all(e.get("bc") == "isaret" for e in bs) and any(e.get("tur") == "kelime" and e.get("kelime") for e in bs))
    ok("beceri-adim-sec adim=kelime", any(e["olay"] == "beceri-adim-sec" and e.get("adim") == "kelime" for e in ev))

    # ---- Eski toplama kaydındaki 0. seviye taşınır
    page.evaluate("""() => { localStorage.removeItem('ela7:mat1:beceri-isaret'); localStorage.setItem('ela7:mat1:beceri', JSON.stringify({sev: {0: {turlar: [{t:1,d:8,n:8,i:8}], gecti: true}}, anlat: {0: true}})); }""")
    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(500); page.goto(f"{URL}/mat1/#beceri-isaret"); page.wait_for_timeout(800)
    k = kayit(page)
    ok("eski 'Sayıyı tanı' kaydı 2. seviyeye taşındı; 1. seviye açık, beceri tamam değil", k["sev"].get("2", {}).get("gecti") and page.locator("[data-bsev='1']").count() == 1 and page.locator(".yan-tam .topic.beceri[data-beceri='isaret'] .tik-tamam").count() == 0, str(k))

    # ---- Dar ekran
    page.set_viewport_size({"width": 390, "height": 800}); page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(300)
    page.screenshot(path="/tmp/beceri_isaret_dar.png", full_page=True)
    ok("dar ekranda yatay taşma yok", not page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2"))
    page.set_viewport_size({"width": 1366, "height": 768}); page.wait_for_timeout(200)
    page.screenshot(path="/tmp/beceri_isaret.png", full_page=True)

    # ---- Veli Paneli
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(1000)
    if page.locator("#vkYerel").count(): page.click("#vkYerel"); page.wait_for_timeout(300)
    if page.locator("#pin1").count():
        page.fill("#pin1", "1234")
        if page.locator("#pin2").count(): page.fill("#pin2", "1234")
        page.click("#pinF button"); page.wait_for_timeout(800)
    page.locator("[data-vs='mat1']").first.click(); page.wait_for_timeout(600)
    vt = page.inner_text("body")
    ok("Veli Paneli: iki beceri bölümü (Artı ve Eksi + Toplama)", "Artı ve Eksi Gerçek Hayatta" in vt and "Tam Sayılarla Toplama ve Çıkarma" in vt and "1. Kelimeden sayıya" in vt)
    ok("konsol hatası yok", not hatalar, " | ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
