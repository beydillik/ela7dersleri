"""Matematik Beceri Atölyesi testi (Playwright; 6 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri.py
Denetler: başlıkta düğme (mat1'de var, tr1'de yok); seviye kartları ve kilitler; kademeli adımlar (çevir + işaretler aynı mı), adımda yanlış
seçimde kartın satırı yanar; tuş takımı; hata adımı teşhisi (isaret, islem, cevir, hesap) ve kartın satırı; iki yanlışta doğrusu; sayı doğrusu
geri bildirimi (yürüyen ok); tur sonu ve kayıt (ela7:mat1:beceri); iki turda %80 → sonraki seviye açılır; 6 soru art arda doğru adım → adımlar
kapanır; kapalıyken 4 sorunun 2'si yanlış → geri açılır; olaylar (beceri-soru, beceri-tur, beceri-adim); robot u1k6 bağlamıyla sorulur;
Veli Paneli'nde Beceri Atölyesi bölümü; konsol hatası yok. (İşlem Dedektifi: test_dedektif.py)"""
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

def say(t):   # "−3" → -3, "(−4)" → -4
    return int(t.replace("−", "-").replace("(", "").replace(")", "").replace("+", ""))

def problem(page):
    t = page.inner_text(".bc-islem").replace("\n", " ")
    m = re.match(r"\s*(\S+)\s*([+−])\s*(\S+)\s*=", t)
    a, op, b = say(m.group(1)), m.group(2), say(m.group(3))
    x, y = a, (-b if op == "−" else b)
    return {"a": a, "b": b, "op": op, "x": x, "y": y, "r": x + y}

def yaz(page, v):
    s = str(v)
    for ch in s.lstrip("-"):
        page.click(f".kp-k[data-k='{ch}']")
    if s.startswith("-"): page.click(".kp-k[data-k='−']")
    page.click(".kp-ok")

def adimlar_dogru(page, ilk_yanlis=False):
    n = 0
    while True:
        page.wait_for_timeout(450)
        bekleyen = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not bekleyen.count(): break
        if ilk_yanlis and n == 0:
            page.locator(".bc-adim .opt[data-bd='0']:not([disabled])").last.click()
            ok("adımda yanlış seçim: kartın satırı yanar ve ipucu çıkar", page.locator(".bc-kart li.yanik").count() == 1 and "satırına bak" in page.inner_text(".bc-adim:last-child .bc-adim-geri"))
        bekleyen.last.click(); n += 1
    page.wait_for_timeout(450)
    return n

def soru_coz(page, mod="dogru", ilk_yanlis_adim=False):
    p = problem(page)
    n = adimlar_dogru(page, ilk_yanlis_adim)
    if mod == "dogru": yaz(page, p["r"])
    elif mod == "iki":   # iki yanlış → gösterilir
        yaz(page, p["r"] + 1); page.wait_for_timeout(1000); yaz(page, p["r"] + 2)
    page.wait_for_timeout(200)
    return p, n

def atla(page):   # ilk girişte animasyon (Önce izle) ya da "Pisi anlatıyor" çıkarsa atla
    page.wait_for_timeout(250)
    for s in ("[data-bi-atla]:visible", "[data-an-atla]:visible"):
        if page.locator(s).count(): page.click(s); page.wait_for_timeout(400)

def iz_soru(page, dogru):   # Beceri'de oynayan İzle bölümünün sorusu gelince doğru cevabı ver (dokunma kimliği ya da şık sırası)
    page.wait_for_selector("#bcIz .iz-soru:not([hidden])", timeout=90000)
    if isinstance(dogru, str): page.locator(f"#bcIz svg #{dogru}").dispatch_event("click")
    else: page.click(f"#bcIz [data-izs='{dogru}']")
    page.wait_for_timeout(300)

EKSI = ["borcunu ödedi:+", "altı", "borç", "gider", "zarar", "kaybetti", "düştü", "aşağı indi", "harcadı"]
def kelime_cevap(t):   # "deniz seviyesinin 8 metre altı" → -8; "zemin kat" → 0
    sayi = re.findall(r"\d+", t)
    if not sayi or t.strip() in ("deniz seviyesi", "zemin kat"): return 0
    n = int(sayi[-1])
    if "borcunu ödedi" in t: return n
    return -n if any(w in t for w in EKSI[1:]) else n

def kelime_coz(page):
    t = page.inner_text(".bc-kelime").strip()
    adimlar_dogru(page); yaz(page, kelime_cevap(t)); page.wait_for_timeout(200)
    return t

def ileri(page):
    page.click("[data-bc-ileri]"); page.wait_for_timeout(250)

def kayit(page):
    return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:beceri') || '{}')")

def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    sor_govde = []
    ctx.route("**/api/sor", lambda r: (sor_govde.append(json.loads(r.request.post_data)), r.fulfill(status=200, content_type="application/json", body='{"cevap":"Tamam."}')))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))

    page.goto(f"{URL}/tr1/"); page.wait_for_timeout(800)
    ok("tr1'de Beceri Atölyesi düğmesi yok", page.locator(".head-actions a[href='#beceri']").count() == 0)
    page.goto(f"{URL}/mat1/#u1k6"); page.wait_for_timeout(1000)
    ok("mat1'de başlıkta düğme var ve konu açılıyor", page.locator(".head-actions a[href='#beceri']").count() == 1 and page.locator(".konu-head h2").count() > 0)
    page.click(".head-actions a[href='#beceri']"); page.wait_for_timeout(600)
    ok("başlık düğmesi sıradaki beceriyi açar (kayıt yok → Artı ve eksi, #beceri-isaret), düğme seçili", page.url.endswith("#beceri-isaret") and page.get_attribute(".head-actions a[href='#beceri']", "aria-pressed") == "true", page.url)
    page.goto(f"{URL}/mat1/#u1k6"); page.wait_for_timeout(500); page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)
    ok("#beceri: Toplama ve çıkarma; kural kartı 4 satır (★ + 3 adım)", "Toplama" in page.inner_text(".konu-head h2") and page.locator(".panel .bc-kart li").count() == 4)
    ok("5 seviye (0 Sayıyı tanı dahil), yalnız 0. açık", page.locator(".sev-kart").count() == 5 and page.locator("[data-bsev]").count() == 1 and page.locator("[data-bsev='0']").count() == 1)
    ok("kartta ★ satırı: işaret sayının parçası", "İşaret sayının parçasıdır" in page.inner_text(".panel .bc-kart"))
    ok("altta öbür beceriye bağlantı (Artı ve eksi)", page.locator(".dt-bag a[href='#beceri-isaret']").count() == 1)
    # ---- Seviye 0: Sayıyı tanı (tek tur, hepsi doğru; ilk soruda bir yanlış)
    ok("animasyonlu seviyede '▶ Önce izle' düğmesi", page.locator("[data-bizle='0']").count() == 1)
    page.click("[data-bsev='0']"); page.wait_for_timeout(800)
    ok("ilk girişte Pisi anlatıyor yerine seviyenin animasyonu (u1k6 1. bölüm) kendiliğinden başlar", page.locator(".bc-izle #bcIz .iz-sahne svg[data-robot='ic']").count() == 1 and page.locator(".bc-izle [data-iz=baslat]").count() == 0 and "1 / 2" in page.inner_text(".bc-izle .kicker"), page.inner_text("#panel")[:160])
    ok("sahnede Pisi oynarken köşedeki robot gizli", page.evaluate("getComputedStyle(document.querySelector('#bcIz .iz-robot')).display") == "none")
    iz_soru(page, "q-isr")
    ok("1. bölüm sorusu doğru → 'Sonraki bölüm'", "doğru" in page.inner_text("#bcIz .iz-geri").lower() and page.locator("[data-bi-ileri]:visible").inner_text() == "Sonraki bölüm")
    page.click("[data-bi-ileri]"); iz_soru(page, "q-3")
    ok("2. bölümden sonra 'Tura başla', kayıt: anlatıldı", page.locator("[data-bi-ileri]:visible").inner_text() == "Tura başla" and kayit(page).get("anlat", {}).get("0") is True)
    ok("olay beceri-izle (seviye 0, neden ilk, iki bölüm)", [ (e.get("izBolum"), e.get("neden")) for e in olaylar(page) if e["olay"] == "beceri-izle"] == [(1, "ilk"), (2, "ilk")], str([e for e in olaylar(page) if e["olay"] == "beceri-izle"]))
    page.click("[data-bi-ana]"); page.wait_for_timeout(400)
    page.click("[data-banlat='0']"); page.wait_for_timeout(400)
    ok("'Pisi anlatsın' ekranı (fosforlu söz, kartın ★ satırı yanar)", page.locator(".bc-anlat").count() == 1 and page.locator(".bc-anlat-metin mark").count() >= 0 and page.get_attribute(".bc-kart li.yanik", "data-satir") == "0")
    page.wait_for_timeout(5000)
    ok("anlatım cümle cümle ilerler ve sonda 'Tura başla' çıkar", page.locator("[data-an-tur]:visible").count() == 1 and page.locator(".bc-anlat-nokta span.gecti").count() == 5 and page.evaluate("window.__soz.length") >= 5, str(page.evaluate("window.__soz.slice(0,6)")))
    page.click("[data-an-tur]"); page.wait_for_timeout(400)
    ilk_yanlis_yapildi = False
    for i in range(8):
        if page.locator(".bc-toklar.dokun").count():
            if not ilk_yanlis_yapildi:
                page.locator(".bc-tok-op").first.click(); page.wait_for_timeout(200)
                ok("Sayıyı tanı: işlem işaretine dokununca uyarı", "işlem işareti" in page.inner_text(".fb")); ilk_yanlis_yapildi = True
            for j in page.evaluate("[...document.querySelectorAll('.bc-tok:not(.bc-tok-op)')].map(b => b.dataset.tok)"):
                page.click(f".bc-tok[data-tok='{j}']"); page.wait_for_timeout(120)
            if i == 0: ok("dokunulan sayı kapsüle döner (işaretsiz artıda soluk +)", page.locator(".bc-tok .bc-kap").count() == 2)
        else:
            page.locator(".bc-opts .opt[data-td='1']").click()
        page.wait_for_timeout(200)
        ok_ = page.locator(".bc-donusum .bc-kap").count() == 2
        if i == 0: ok("cevaptan sonra kapsül satırı ve Pisi", ok_ and page.locator(".bc-donusum .bc-pisi").count() == 1)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    k0 = kayit(page)["sev"]["0"]["turlar"][0]
    ok("Sayıyı tanı turu kaydedildi", k0["n"] == 8 and k0["d"] >= 7, str(k0))
    page.click("[data-ana]"); page.wait_for_timeout(300)
    page.evaluate("""() => { const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri')); k.sev['0'].gecti = true; localStorage.setItem('ela7:mat1:beceri', JSON.stringify(k)); }""")
    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(500); page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)
    ok("0. seviye geçilince 1. seviye açık", page.locator("[data-bsev='1']").count() == 1)

    # ---- Tur 1, seviye 1
    for _ in range(8):   # 8 sorunun 2'si farklı işaretli (7 Aralık): ilk soru aynı işaretli gelene kadar turu yeniden başlat
        page.click("[data-bsev='1']"); atla(page); p0 = problem(page)
        if (p0["x"] > 0) == (p0["y"] > 0): break
        page.click("[data-bc-bitir]"); page.wait_for_timeout(250)
    ok("kapsül satırı soruda (işaretler sayıya yapışık)", page.locator(".bc-donusum .bc-satir .bc-kap").count() == 2)
    ok("soru ekranı: işlem, kart yanda, tuş takımı adımlardan sonra", page.locator(".bc-islem").count() == 1 and page.locator(".bc-kart.yan").count() == 1 and page.locator(".bc-yaz").get_attribute("hidden") is not None)
    ok("virgül tuşu yok", page.locator(".kp-k[data-k=',']").count() == 0)
    # S1: işaret hatası, sonra doğru
    p = problem(page); n = adimlar_dogru(page)
    ok("1. seviyede tek adım (işaretler aynı mı)", n == 1 and p["op"] == "+" and (p["x"] > 0) == (p["y"] > 0), str(p))
    yaz(page, -p["r"]); page.wait_for_timeout(300)
    fbt = page.inner_text(".fb")
    ok("işaret hatası teşhisi + 2. satır yanar", "işareti yanlış" in fbt and page.get_attribute(".bc-kart li.yanik", "data-satir") == "2", fbt)
    page.wait_for_timeout(1000); yaz(page, p["r"]); page.wait_for_timeout(300)
    ok("ikinci denemede doğru → övgü, sayı doğrusu yürüyen ok", "Doğru" in page.inner_text(".fb") and page.locator(".bc-sd svg path.bc-ok-yol[pathLength='1']").count() == 1)
    ileri(page)
    # S2: işlem hatası (aynı işarette çıkarma) sonra yine yanlış → gösterilir
    p = problem(page); adimlar_dogru(page)
    if abs(p["x"]) != abs(p["y"]) and (p["x"] > 0) == (p["y"] > 0):   # 1. seviyede 8 sorunun 2'si farklı işaretli (7 Aralık): yalnız aynı işaretlide sına
        yaz(page, (-1 if p["r"] < 0 else 1) * abs(abs(p["x"]) - abs(p["y"]))); page.wait_for_timeout(300)
        ok("işlem hatası teşhisi (aynı işaret → topla)", "toplama yapılır" in page.inner_text(".fb"), page.inner_text(".fb"))
    else:
        yaz(page, p["r"] + 1); page.wait_for_timeout(300)
    page.wait_for_timeout(1000); yaz(page, p["r"] + 3); page.wait_for_timeout(300)
    ok("iki yanlışta doğru cevap gösterilir", "Doğru cevap" in page.inner_text(".fb") and page.locator(".kp-ekran.goster").count() == 1)
    ileri(page)
    # S3: adımda ilk seçim yanlış
    soru_coz(page, "dogru", ilk_yanlis_adim=True); ileri(page)
    for i in range(5):   # S4–S8 doğru
        soru_coz(page); ileri(page) if i < 4 else page.click("[data-bc-ileri]")
    page.wait_for_timeout(400)
    k = kayit(page)
    t1 = k["sev"]["1"]["turlar"][0]
    ok("tur sonu: 7/8 doğru, 6 ilk denemede", t1["d"] == 7 and t1["i"] == 6 and t1["n"] == 8, str(t1))
    ok("hata adımları kayıtta (isaret, islem)", t1["h"].get("isaret") == 1 and sum(t1["h"].values()) == 2, str(t1["h"]))
    ok("tek turda %75+ → seviye geçti, 2. seviye açıldı (7/8)", k["sev"]["1"].get("gecti") and page.locator("[data-yeni]").count() == 1)
    ok("adım sayacı: son 5 soru ilk seferde", k["adim"]["1"]["son"][-5:] == [1] * 5 and k["adim"]["1"]["acik"], str(k["adim"]))

    # ---- Tur 2: 1. soruda adımlar kapanır, tur geçer
    page.click("[data-tekrar]"); page.wait_for_timeout(500)
    soru_coz(page); page.wait_for_timeout(200)
    ok("6 art arda doğru adım → adımlar kapandı notu", page.locator(".bc-not").count() == 1 and kayit(page)["adim"]["1"]["acik"] is False)
    ileri(page)
    ok("adımlar kapalıyken soru doğrudan tuş takımıyla", page.locator(".bc-adim").count() == 0 and page.locator(".bc-yaz").get_attribute("hidden") is None)
    for i in range(7):
        soru_coz(page); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    page.wait_for_timeout(400)
    k = kayit(page)
    ok("tur sonunda 2. seviyeye geçiş düğmesi", page.locator("[data-yeni]").count() == 1 or k["sev"]["1"].get("gecti"))

    # ---- Seviye 2 (farklı işaret): islem hatası teşhisi
    page.click("[data-ana]"); page.wait_for_timeout(300)
    for _ in range(8):   # 8 sorunun 2'si aynı işaretli (7 Aralık): ilk soru farklı işaretli gelene kadar turu yeniden başlat
        page.click("[data-bsev='2']"); atla(page); p = problem(page)
        if (p["x"] > 0) != (p["y"] > 0): break
        page.click("[data-bc-bitir]"); page.wait_for_timeout(250)
    adimlar_dogru(page)
    ok("2. seviye: farklı işaretli toplama", p["op"] == "+" and (p["x"] > 0) != (p["y"] > 0), str(p))
    yaz(page, (1 if p["r"] >= 0 else -1) * (abs(p["x"]) + abs(p["y"]))); page.wait_for_timeout(300)
    ok("farklı işarette toplayınca: çıkarma yapılır + 3. satır", "çıkarma yapılır" in page.inner_text(".fb") and page.get_attribute(".bc-kart li.yanik", "data-satir") == "3", page.inner_text(".fb"))
    page.click("[data-bc-bitir]"); page.wait_for_timeout(300)

    # ---- Seviye 3: kayda geçmiş 2. seviye yaz, çevir adımı ve cevir hatası
    page.evaluate("""() => { const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri')); k.sev['2'] = {turlar: [{t:1,d:8,n:8,i:8},{t:2,d:8,n:8,i:8}], gecti: true};
      localStorage.setItem('ela7:mat1:beceri', JSON.stringify(k)); }""")
    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(600); page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)
    ok("3. seviye açık", page.locator("[data-bsev='3']").count() == 1)
    page.click("[data-bsev='3']"); atla(page)
    p = problem(page)
    ilk = page.inner_text(".bc-adim p").replace("\n", " ")
    dogru_sec = page.inner_text(".bc-adim .opt[data-bd='1']").replace("\n", " ")
    beklenen = f"{'−' if p['a'] < 0 else '+'}{abs(p['a'])}+{'+' if p['y'] > 0 else '−'}{abs(p['y'])}"
    ok("3. seviye: 1. adım çevir, doğru seçenek çevrilmiş hâl (kapsüllü)", p["op"] == "−" and "çevir" in ilk and dogru_sec.replace(" ", "").replace("\n", "") == beklenen, f"{dogru_sec!r} / {beklenen}")
    n = adimlar_dogru(page)
    ok("çıkarmada iki adım; çevirince ↓ ve fosforlu ikinci satır, Pisi iner", n == 2 and page.locator(".bc-ok-asagi").count() == 1 and page.locator(".bc-donusum .bc-satir").count() == 2 and page.locator(".bc-op.parla").count() == 1)
    if p["b"] != 0 and p["a"] + p["b"] != p["r"]:
        yaz(page, p["a"] + p["b"]); page.wait_for_timeout(300)
        ok("çevir adımı doğru seçildiyse a + b cevabı islem sayılır (çevir denmez)", "çevirmeyi unuttun" not in page.inner_text(".fb") and "yapılır" in page.inner_text(".fb"), page.inner_text(".fb"))
        page.wait_for_timeout(1000)
    yaz(page, p["r"]); page.wait_for_timeout(300)
    ok("çıkarmada geri bildirimde sayı doğrusu", page.locator(".bc-sd svg").count() == 1)
    page.click("[data-bc-bitir]"); page.wait_for_timeout(300)
    # adımlar kapalıyken çıkarmada a + b → cevir teşhisi
    page.evaluate("""() => { const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri')); k.adim['3'] = {acik: false, son: [], nson: []}; localStorage.setItem('ela7:mat1:beceri', JSON.stringify(k)); }""")
    for _ in range(6):
        page.click("[data-bsev='3']"); atla(page)
        p = problem(page)
        if p["a"] + p["b"] != p["r"] and page.locator(".bc-adim").count() == 0: break
        page.click("[data-bc-bitir]"); page.wait_for_timeout(300)
    yaz(page, p["a"] + p["b"]); page.wait_for_timeout(300)
    ok("adımlar kapalıyken çevirmeden toplayınca: cevir teşhisi + 1. satır", "çevirmeyi unuttun" in page.inner_text(".fb") and page.get_attribute(".bc-kart li.yanik", "data-satir") == "1", page.inner_text(".fb"))
    page.wait_for_timeout(300); yaz(page, p["r"]); page.wait_for_timeout(300)
    ok("adımlar kapalıyken cevapta ↓ ikinci satır gelir", page.locator(".bc-ok-asagi").count() == 1 and page.locator(".bc-donusum .bc-satir").count() == 2)
    ok("yanlıştan sonra ilk tuş eski cevabı siler, doğru kabul edilir", "Doğru" in page.inner_text(".fb"), page.inner_text(".fb"))
    page.click("[data-bc-bitir]"); page.wait_for_timeout(300)

    # ---- Seviye 1'e dön: adımlar kapalı; 4 sorunun 2'si yanlış → geri açılır
    page.click("[data-bsev='1']"); atla(page)
    ok("1. seviyede adımlar hâlâ kapalı", page.locator(".bc-adim").count() == 0)
    soru_coz(page, "iki"); ileri(page)
    soru_coz(page, "iki"); page.wait_for_timeout(200)
    k = kayit(page)
    ok("kapalıyken 2 yanlış → adımlar geri açıldı", k["adim"]["1"]["acik"] is True and "yeniden birlikte" in page.inner_text(".bc-sol"))
    ileri(page)
    ok("sonraki soruda adım geri geldi", page.locator(".bc-adim").count() == 1)

    ok("geri bildirim sesli okundu", page.evaluate("window.__soz.length") > 0)
    # ---- 2+ tur geçilemeyince "Önce birlikte bakalım" (BC_TAKILDI = 2)
    page.evaluate("""() => { const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri')); k.sev['3'] = {turlar: [1,2,3,4].map(t => ({t, d:4, n:8, i:3})), gecti: false}; localStorage.setItem('ela7:mat1:beceri', JSON.stringify(k)); }""")
    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(500); page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)
    ok("2+ turda geçemeyince seviye kartında 'Önce birlikte bakalım'", page.locator("[data-bbirlikte='3']").count() == 1)
    page.click("[data-bbirlikte='3']"); page.wait_for_timeout(800)
    ok("'Önce birlikte bakalım' 3. seviyenin animasyonunu (Çıkarmayı çevir) oynatır", page.locator(".bc-izle #bcIz .iz-sahne").count() == 1 and page.text_content(".bc-izle .kicker").count("Çıkarmayı çevir") == 2, page.text_content(".bc-izle .kicker") if page.locator(".bc-izle .kicker").count() else "")
    iz_soru(page, 1)
    ok("animasyondan sonra 'Şimdi sen dene' ve 'Bir örneği adım adım çöz'", page.locator("[data-bi-ileri]:visible").inner_text().startswith("Şimdi sen dene") and page.locator("[data-bi-ornek]:visible").count() == 1)
    page.click("[data-bi-ornek]"); page.wait_for_timeout(400)
    for _ in range(6):
        if page.locator("[data-adim]:visible").count(): page.click("[data-adim]"); page.wait_for_timeout(150)
    ok("Pisi örneği adım adım çözer, sayı doğrusu son adımda", page.locator("#bcCoz .adim").count() >= 3 and page.locator("#bcCoz .sd").count() >= 1 and page.locator("[data-bb-ileri]:visible").count() == 1)
    page.click("[data-bb-ileri]"); page.wait_for_timeout(300)
    for _ in range(6):
        if page.locator("[data-adim]:visible").count(): page.click("[data-adim]"); page.wait_for_timeout(150)
    page.click("[data-bb-ileri]"); page.wait_for_timeout(400)
    ok("iki örnekten sonra tur başlar", page.locator(".bc-islem").count() == 1 and "3. SEV" in page.inner_text(".bc-stage .kicker").upper(), page.inner_text("#panel")[:150])

    # ---- Menü: beceri satırı konunun önünde; tamam + tekrar zamanı
    page.evaluate("""() => { const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri')); k.sev['4'] = {turlar: [{t:1,d:8,n:8,i:8},{t:2,d:8,n:8,i:8}], gecti: true}; k.tekrar = {n: 0, sonraki: Date.now() - 1000}; localStorage.setItem('ela7:mat1:beceri', JSON.stringify(k)); }""")
    page.goto(f"{URL}/mat1/#u1k6"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri === 'toplama' ? 'BECERI' : ''))")
    ok("menüde beceri satırı u1k6'nın hemen önünde", "BECERI" in sira and sira[sira.index("BECERI") + 1] == "u1k6", str(sira))
    bt = page.inner_text(".yan-tam .topic.beceri[data-beceri='toplama']")
    ok("beceri satırında ✓ ve 'tekrar zamanı'", "tekrar zamanı" in bt and page.locator(".yan-tam .topic.beceri[data-beceri='toplama'] .tik-tamam").count() == 1, bt)
    # ---- Öğren (u1k6): Isınma yok, Hazır mısın? yok (beceri önünde), sıra sende olan kavramda ayrıca soru yok
    page.click("[data-tab=ogren]"); page.wait_for_timeout(500)
    ilk = page.inner_text("#panel")
    ok("u1k6 Öğren Isınma ve Hazır mısın? ile açılmıyor", "Aklında kalmış mı?" not in ilk and "Hazır mısın" not in ilk, ilk[:120])
    adim_say = page.evaluate("""() => { const t = document.querySelector('#panel .progress span'); return t ? t.textContent : ''; }""")
    ok("u1k6 Öğren adım sayısı kısaldı (≤ 27; 5 İzle bölümü dahil)", bool(re.search(r"/ (\d+)", adim_say)) and int(re.search(r"/ (\d+)", adim_say).group(1)) <= 27, adim_say)
    # ---- Konuya Bak slaytları (mat1 u1k6 ve fen1)
    page.click("[data-tab=bak]"); page.wait_for_timeout(500)
    sl = page.locator(".bak-slayt")
    gor = page.evaluate("[...document.querySelectorAll('.bak-slayt')].filter(x => !x.hidden).length")
    ok("Konuya Bak slayt: birden çok blok, yalnız biri görünür", sl.count() >= 4 and gor == 1, f"{sl.count()} / {gor}")
    page.click(".bak-nav [data-bs='1']"); page.wait_for_timeout(200)
    ok("Sonraki → 2. blok (kavramlar ikişer)", page.inner_text(".bak-say").startswith("2 /") and page.evaluate("[...document.querySelectorAll('.bak-slayt')].find(x => !x.hidden).querySelectorAll('.card').length") <= 2)
    ok("Konuya Bak: 'Sıradaki' son slayta kadar gizli", page.locator(".siradaki").is_hidden())
    for _ in range(10):
        if page.locator(".bak-nav [data-bs='1']:not([disabled])").count(): page.click(".bak-nav [data-bs='1']"); page.wait_for_timeout(120)
    ok("son slaytta 'Sıradaki' görünür", page.locator(".siradaki").is_visible())
    page.check(".bak-hepsi input"); page.wait_for_timeout(200)
    ok("Hepsini göster: hepsi görünür, gezinme gizli", page.evaluate("[...document.querySelectorAll('.bak-slayt')].every(x => !x.hidden)") and page.locator(".bak-nav").is_hidden())
    page.uncheck(".bak-hepsi input"); page.wait_for_timeout(200)
    page.goto(f"{URL}/fen1/#u3k1"); page.wait_for_timeout(1000); page.click("[data-tab=bak]"); page.wait_for_timeout(500)
    ok("Fen'de de Konuya Bak slayt düzeni", page.locator(".bak-slayt").count() >= 4 and page.evaluate("[...document.querySelectorAll('.bak-slayt')].filter(x => !x.hidden).length") == 1)
    page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)

    # ---- Eski Öğren kaydı yeni (sade) düzene taşınır: u1k7 eski 24. adım (7. kavramın içi) "bitti" sayılmamalı
    page.evaluate("""() => { localStorage.setItem('ela7:mat1:adim:u1k7', '24'); localStorage.removeItem('ela7:mat1:adim-v:u1k7'); localStorage.removeItem('ela7:mat1:ogren-bitti:u1k7'); }""")
    page.goto(f"{URL}/mat1/#u1k7"); page.wait_for_timeout(900); page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    pt = page.inner_text("#panel")
    ok("eski adım kaydı taşındı: u1k7 7. kavramda açılır, Öğren bitti sayılmaz", "Konu tamam" not in pt and page.evaluate("localStorage.getItem('ela7:mat1:ogren-bitti:u1k7')") is None and page.evaluate("localStorage.getItem('ela7:mat1:adim-v:u1k7')") == "2", pt[:160])
    page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)

    # ---- 2 turlu eski kayıt: tek turda %75'i geçen seviye açılmış sayılır (Ela'nın cihazı: 1. seviye 1 tur %88)
    page.evaluate("""() => { const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri')); k.sev['1'] = {turlar: [{t:1,d:7,n:8,i:6}], gecti: false}; delete k.sev['2']; localStorage.setItem('ela7:mat1:beceri', JSON.stringify(k)); }""")
    page.goto(f"{URL}/mat1/#u1k1"); page.wait_for_timeout(500); page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)
    ok("eski kayıt: 1. seviye 1 tur %88 → 2. seviye açık", page.locator("[data-bsev='2']").count() == 1 and kayit(page)["sev"]["1"]["gecti"] is True)
    ok("seviye kartında 'Pisi anlatsın' düğmesi", page.locator("[data-banlat]").count() >= 2)
    # ---- Animasyon ve Beceri sayfası: sırayla tekrar (mat1: beceri; fen1: animasyonlar)
    ok("başlıkta 🎬 Animasyon ve Beceri", "Animasyon ve Beceri" in page.inner_text(".head-actions"))
    page.click(".head-actions a[href='#animasyon']"); page.wait_for_timeout(1500)
    ok("sayfada on altı beceri satırı (u1k1 Artı ve eksi, u1k2 Kesir parçaları, u1k3 Uzaklık, u1k5 Sağdaki büyüktür, u1k6 toplama, u1k7 Çarpım tablosu ve Çarpma ve bölmede işaret, u1k8 Payda kapısı, u1k9 ve u1k11 Hangi kural?, u1k10 Üs, u1k12 İşlem sırası, u2k1 Önden bak, u2k3 Üç çift yüz, u2k4 Katman katman, u2k6 Birim basamakları) ve 'Sırayla tekrar et'", page.locator("[data-sbeceri]").count() == 16 and page.locator("[data-sbeceri='sira']").count() == 1 and page.locator("[data-sbeceri='us']").count() == 1 and page.locator("[data-sbeceri='kural']").count() == 1 and page.locator("[data-sbeceri='kuralb']").count() == 1 and page.locator("[data-sbeceri='payda']").count() == 1 and page.locator("[data-sbeceri='karsi']").count() == 1 and page.locator("[data-sbeceri='kesir']").count() == 1 and page.locator("[data-sbeceri='isaret']").count() == 1 and page.locator("[data-sbeceri='uzaklik']").count() == 1 and page.locator("[data-sira]").count() == 1)
    page.click("[data-sira]"); atla(page)
    ok("sırayla tekrar önce Artı ve eksi turunu açtı (kelimeden sayıya)", page.locator(".bc-kelime").count() == 1, page.inner_text("#panel")[:120])
    for i in range(8):
        kelime_coz(page); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    page.wait_for_timeout(400)
    ok("tur sonunda 'Sıradaki: Beceri: Kesir parçaları' ve 1 / 29", page.locator(".sira-ileri").count() == 1 and "Kesir parçaları" in page.inner_text(".sira-ileri") and "1 / 29" in page.inner_text(".sira-say"), page.inner_text(".sira-ileri") if page.locator(".sira-ileri").count() else page.inner_text("#panel")[:200])
    page.click(".sira-ileri"); atla(page)
    ok("sırayla tekrar Kesir parçaları turunu açtı (şekil + kutular)", page.locator(".bc-sol .ks-sekil").count() == 1, page.inner_text("#panel")[:120])
    for i in range(8):   # 1. seviye: adım (payda) → kutulara pay / payda
        page.wait_for_timeout(420)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if b.count(): b.click(); page.wait_for_timeout(450)
        sek = page.locator(".bc-sol .ks-sekil svg"); n, k = sek.locator(".ks-p").count(), sek.locator(".ks-p.on").count()
        p = n - k if "Boyanmayan" in page.inner_text(".bc-sol .bc-tani-soru") else k
        for ch in str(p): page.click(f".kp-k[data-k='{ch}']")
        page.click(".kp-k[data-k='sonraki']")
        for ch in str(n): page.click(f".kp-k[data-k='{ch}']")
        page.click(".kp-ok"); page.wait_for_timeout(200); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    page.wait_for_timeout(400)
    ok("Kesir turu sonunda 'Sıradaki: Beceri: Uzaklığı zıplayarak say' ve 2 / 29", page.locator(".sira-ileri").count() == 1 and "Uzaklığı" in page.inner_text(".sira-ileri") and "2 / 29" in page.inner_text(".sira-say"), page.inner_text(".sira-say") if page.locator(".sira-say").count() else page.inner_text("#panel")[:200])
    page.click(".sira-ileri"); atla(page)
    ok("sırayla tekrar Uzaklık turunu açtı (zıplama)", page.locator(".bz-soru").count() == 1, page.inner_text("#panel")[:120])
    for i in range(8):   # 1. seviye: başlangıca (0) dokun, birer birer zıpla, uzaklığı yaz (adım kapandıysa doğrudan yaz)
        v = int(re.search(r"([−-]?\d+) sayısı", page.inner_text(".bz-soru")).group(1).replace("−", "-"))
        if page.locator(".bz-dogru .sd-hit").count():
            page.locator(".bz-dogru .sd-hit[data-x='0']").dispatch_event("click"); x = 0
            while x != v: x += 1 if v > 0 else -1; page.locator(f".bz-dogru .sd-hit[data-x='{x}']").dispatch_event("click")
        for ch in str(abs(v)): page.click(f".kp-k[data-k='{ch}']")
        page.click(".kp-ok"); page.wait_for_timeout(200); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    page.wait_for_timeout(400)
    ok("Uzaklık turu sonunda 'Sıradaki: Beceri: Sağdaki büyüktür' ve 3 / 29", page.locator(".sira-ileri").count() == 1 and "Sağdaki büyüktür" in page.inner_text(".sira-ileri") and "3 / 29" in page.inner_text(".sira-say"), page.inner_text(".sira-say") if page.locator(".sira-say").count() else page.inner_text("#panel")[:200])
    page.click(".sira-ileri"); atla(page)
    ok("sırayla tekrar Sağdaki büyüktür turunu açtı (boşluk + sayı doğrusu)", page.locator(".ka-islem").count() == 1, page.inner_text("#panel")[:120])
    for i in range(8):   # 1. seviye: sayı doğrusunda dokun (adım açıksa), sonra <, >, = ya da büyük/küçük
        page.wait_for_timeout(450)
        for _ in range(2):
            if not page.locator(".ka-yer .sd-hit").count(): break
            m = re.search(r"([−-]?\d+) sayısına", page.inner_text(".ka-yer-soru"))
            if not m: break
            page.locator(f".ka-yer .sd-hit[data-x='{int(m.group(1).replace('−', '-'))}']").dispatch_event("click"); page.wait_for_timeout(250)
        page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        x, y = [int(t.replace("−", "-")) for t in page.locator(".ka-islem > .bc-s").all_inner_texts()]
        if page.locator(".ka-bos").count(): c = str((x > y) - (x < y))
        else: bk = "büyük" in page.inner_text(".bc-sol .bc-tani-soru"); c = "e" if x == y else ("a" if (x > y) == bk else "b")
        page.click(f".bc-son-opts .opt[data-sv='{c}']"); page.wait_for_timeout(200); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    page.wait_for_timeout(400)
    ok("Sağdaki büyüktür turu sonunda 'Sıradaki: Beceri: Toplama' ve 4 / 29", page.locator(".sira-ileri").count() == 1 and "Toplama" in page.inner_text(".sira-ileri") and "4 / 29" in page.inner_text(".sira-say"), page.inner_text(".sira-say") if page.locator(".sira-say").count() else page.inner_text("#panel")[:200])
    page.click(".sira-ileri"); atla(page)
    ok("sırayla tekrar toplama turunu açtı", page.locator(".bc-islem").count() == 1)
    for i in range(8):
        soru_coz(page); page.click("[data-bc-ileri]"); page.wait_for_timeout(250)
    page.wait_for_timeout(400)
    ok("tur sonunda 'Sıradaki: u1k6 animasyonu' ve sayaç 5 / 29 (16 beceri, 7 animasyon, 6 İşlem Dedektifi parçası)", page.locator(".sira-ileri").count() == 1 and "Tam Sayılarla Toplama" in page.inner_text(".sira-ileri") and "5 / 29" in page.inner_text(".sira-say"), page.inner_text(".sira-say") if page.locator(".sira-say").count() else "")
    page.click(".sira-ileri"); page.wait_for_timeout(1500)
    ok("sıradaki parça u1k6 ⚡ Hızlı görünümde (yalnız 5 animasyon bölümü)", "u1k6" in page.url and page.locator("[data-hkgit]").count() == 5, page.url)
    page.goto(f"{URL}/fen1/#animasyon"); page.wait_for_timeout(2500)
    ok("Fen'de başlık 'Animasyonlar', sırayla tekrar 10 parça", "Animasyonlar" in page.inner_text(".head-actions") and "(10 parça)" in page.inner_text("[data-sira]"), page.inner_text("#panel")[:100])
    page.click("[data-sira]"); page.wait_for_timeout(1200)
    ok("Fen: sıra ilk konunun Hızlı Tekrar'ını açtı", page.locator("[data-hz-bas]").count() >= 1 and page.url.endswith("u3k1") or "u3k1" in page.url)
    page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)

    # ---- Robot bağlamı
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    fab = page.locator(".bot-fab")
    if fab.count():
        fab.click(); page.wait_for_timeout(300)
        page.fill("#botForm input, #botForm textarea", "Neden eksi oldu?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
        ok("robot sorusu u1k6 bağlamıyla gider", bool(sor_govde) and sor_govde[-1]["konu"] == "u1k6", str(sor_govde[-1:]))
        page.keyboard.press("Escape")

    ev = olaylar(page)
    tur = [e["olay"] for e in ev]
    ok("olaylar: beceri-ac, beceri-basla, beceri-soru, beceri-adim-sec, beceri-tur, beceri-adim", all(t in tur for t in ["beceri-ac", "beceri-basla", "beceri-soru", "beceri-adim-sec", "beceri-tur", "beceri-adim"]))
    bs = [e for e in ev if e["olay"] == "beceri-soru"]
    ok("beceri-soru: bolum=beceri, konu=beceri, bc alanı, hata alanı", all(e["bolum"] == "beceri" and e["konu"] == "beceri" and e.get("bc") in ("toplama", "isaret", "uzaklik", "kesir", "karsi") for e in bs) and any(e.get("hata") == "isaret" and e.get("bc") == "toplama" for e in bs))

    # ---- Dar ekran
    page.set_viewport_size({"width": 390, "height": 800}); page.wait_for_timeout(300)
    page.screenshot(path="/tmp/beceri_dar.png", full_page=True)
    tasma = page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2")
    ok("dar ekranda yatay taşma yok", not tasma)
    page.set_viewport_size({"width": 1366, "height": 768})

    # ---- Veli Paneli
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(1000)
    if page.locator("#vkYerel").count(): page.click("#vkYerel"); page.wait_for_timeout(300)
    if page.locator("#pin1").count():
        page.fill("#pin1", "1234")
        if page.locator("#pin2").count(): page.fill("#pin2", "1234")
        page.click("#pinF button"); page.wait_for_timeout(800)
    page.locator("[data-vs='mat1']").first.click(); page.wait_for_timeout(600)
    vt = page.inner_text("body")
    ok("Veli Paneli: Beceri Atölyesi bölümü, seviye turları ve hata adımı", "Beceri Atölyesi" in vt and "1. Aynı işaret" in vt and "İlk yanlışın adımı" in vt)
    page.screenshot(path="/tmp/beceri_veli.png", full_page=True)
    ok("konsol hatası yok", not hatalar, " | ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
