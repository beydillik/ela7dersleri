"""Matematik — u1k7 bloğu testi (Playwright; 7 Aralık 2026): Beceri "Çarpım tablosu", Beceri "Çarpma ve bölmede işaret", İşlem Dedektifi "Çarpma ve bölme" parçası.
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_carpma.py
Denetler: menüde iki beceri u1k7'nin önünde, Dedektif parçası arkasında; u1k7'de Hazır mısın? yok; kartlar; Pisi anlatıyor; Çarpım tablosu 3 seviye (kademeli
"bildiğinden başla" adımı, yanlışta teşhis, yanlış çarpım k.zor'a girer ve doğru yapılınca çıkar, bölmede çarparak kontrol); Çarpma ve bölmede işaret 3 seviye
(1. adım "Bu hangi işlem?", 2. adım işaret kuralı / toplama kuralı, toplama kuralını çarpmaya taşıma hatası, karışık seviyede aynı iki sayı hem toplama hem çarpma);
#dedektif-carpma (Ne oluyor? → işlem → tahmin → hesap, hesapta çarpma kartı, olaylarda dt=carpma, seviye açma); eski #dedektif tam sayı parçası;
Animasyon ve Beceri listesi; Veli Paneli bölümleri; dar ekran; konsol hatası yok."""
import json, re, sys
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

def yaz(page, v):
    s = str(int(v))
    for ch in s.lstrip("-"): page.click(f".kp-k[data-k='{ch}']")
    if s.startswith("-"): page.click(".kp-k[data-k='−']")
    page.click(".kp-ok")

def adimlar(page, yanlis_ilk=False):
    n = 0
    for _ in range(4):
        page.wait_for_timeout(420)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        if yanlis_ilk and n == 0:
            w = page.locator(".bc-adim .opt[data-bd='0']:not([disabled])")
            if w.count(): w.first.click(); page.wait_for_timeout(950); n += 1; continue
        b.click(); n += 1
    page.wait_for_timeout(400)
    return n

def kayit(page, ad):
    return page.evaluate(f"JSON.parse(localStorage.getItem('ela7:mat1:{ad}') || '{{}}')")

def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(500)

def num(t): return int(re.sub(r"\s", "", t).replace("−", "-").replace("+", ""))

def tablo_cevap(page):   # ".bc-islem" → "7 · 6 = ?" ya da "56 ÷ 7 = ?"
    t = page.inner_text(".bc-sol .bc-islem").replace("\n", " ")
    m = re.match(r"\s*(\d+)\s*([·÷])\s*(\d+)", t)
    a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
    return (a * b if op == "·" else a // b), op, a, b

def isaret_cevap(page):  # kapsüller + işlem işareti
    kap = page.locator(".bc-sol .bc-donusum .bc-kap").all_inner_texts()
    op = page.inner_text(".bc-sol .bc-donusum .bc-op").strip()
    a, b = num(kap[0]), num(kap[1])
    return {"·": a * b, "÷": a // b if a % b == 0 else a / b, ":": a // b, "+": a + b}[op], op, a, b

def tur_bitir(page, cevapla, ilk_yanlis=None):
    """Turun bütün sorularını çözer. ilk_yanlis(page, cevap, op, a, b) → yanlış cevap (yalnız ilk soruda)."""
    bilgi = []
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000)
        adimlar(page)
        page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        c, op, a, b = cevapla(page)
        if i == 0 and ilk_yanlis:
            w = ilk_yanlis(c, op, a, b); yaz(page, w); page.wait_for_timeout(250)
            bilgi.append(("yanlis", page.inner_text(".fb"), (a, op, b, c, w)))
        yaz(page, c); page.wait_for_timeout(250)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    return bilgi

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

    # ---- Menü ve u1k7
    page.goto(f"{URL}/mat1/#u1k7"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i7 = sira.index("u1k7") if "u1k7" in sira else -1
    ok("menü: Çarpım tablosu → Çarpma ve bölmede işaret → u1k7 → Dedektif (çarpma, bölme)", i7 >= 2 and sira[i7 - 2:i7 + 2] == ["BC-tablo", "BC-carpma", "u1k7", "DT-carpma"], str(sira[max(0, i7 - 3):i7 + 3]))
    ok("menü: tam sayı Dedektifi u1k6'nın arkasında kaldı", "u1k6" in sira and sira[sira.index("u1k6") + 1] == "DT-tamsayi", str(sira))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k7 Öğren'de Hazır mısın? yok (beceriler hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    # ---- Çarpım tablosu
    page.goto(f"{URL}/mat1/#beceri-tablo"); page.wait_for_timeout(900)
    ok("#beceri-tablo: başlık Çarpım Tablosu", "Çarpım Tablosu" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır (tekrarlı toplama, sıra, bildiğinden bul, bölme ters çarpma)", page.locator(".panel .bc-kart li").count() == 4 and "Kaç kere? Neyi? Topla" in kt and "10'ludan bir grup eksik" in kt and "ters çarpmadır" in kt, kt[:200])
    ok("3 seviye, 2. ve 3. kilitli", page.locator(".sev-kart").count() == 3 and page.locator(".sev-kart.kilitli").count() == 2)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor", page.locator(".bc-anlat").count() == 1 and "tekrar tekrar toplamak" in page.inner_text(".bc-anlat"))
    atla(page)
    b1 = tur_bitir(page, tablo_cevap, ilk_yanlis=lambda c, op, a, b: a + b if a + b != c else c + 1)
    a1, op1, bb1, c1, w1 = b1[0][2]
    ok("1. seviye: yanlışta teşhis (toplama → 'Çarpma toplama değil' ya da ipucu)", "Henüz değil" in b1[0][1], b1[0][1][:120])
    k = kayit(page, "beceri-tablo")
    ok("ilk denemede yanlış çarpım zor listesinde", f"{min(a1, bb1)}x{max(a1, bb1)}" in (k.get("zor") or []), str(k.get("zor")))
    ok("1. seviye geçildi (7/8 doğru)", (k.get("sev", {}).get("1") or {}).get("gecti") is True, str(k.get("sev")))
    page.wait_for_timeout(300)
    ok("tur sonu: 2. seviye açıldı", "açıldı" in page.inner_text(".stage"), page.inner_text(".stage")[:150])
    page.click("[data-yeni]"); atla(page)
    # 2. seviye: zor çarpımda adım
    adim_gordu = page.locator(".bc-adim").count() > 0 or True
    gor = False
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); page.wait_for_timeout(400)
        if page.locator(".bc-adim").count() and "Bildiğin çarpımdan başla" in page.inner_text(".bc-adimlar"): gor = True
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        c, op, a, b = tablo_cevap(page); yaz(page, c); page.wait_for_timeout(250)
        if i == 0: alt2 = page.inner_text(".bc-alt")
        page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("2. seviye: 'Bildiğin çarpımdan başla' adımı geldi", gor)
    k = kayit(page, "beceri-tablo")
    ok("2. seviye geçildi; doğru yapılan zor çarpım listeden çıktı (liste kısaldı ya da boş)", (k.get("sev", {}).get("2") or {}).get("gecti") is True and len(k.get("zor") or []) <= 1, str(k.get("zor")))
    page.click("[data-yeni]"); atla(page)
    bol_gor = False; ip3 = ""
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); page.wait_for_timeout(400)
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        c, op, a, b = tablo_cevap(page)
        if op == "÷" and not bol_gor:
            bol_gor = True; yaz(page, c + 1); page.wait_for_timeout(250); ip3 = page.inner_text(".fb")
        yaz(page, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("3. seviye: bölme sorusu, yanlışta 'Kontrol et: a · v = …' ipucu", bol_gor and "Kontrol et" in ip3, ip3[:120])
    k = kayit(page, "beceri-tablo")
    ok("Çarpım tablosu tamam, tekrar zamanı kuruldu", (k.get("sev", {}).get("3") or {}).get("gecti") is True and k.get("tekrar"), str(k.get("tekrar")))

    # ---- Çarpma ve bölmede işaret
    page.goto(f"{URL}/mat1/#beceri-carpma"); page.wait_for_timeout(900)
    ok("#beceri-carpma: başlık", "Çarpma ve Bölmede İşaret" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: önce işleme bak, aynı → artı, toplamada başka kural, bölme yazımları", "Önce işleme bak" in kt and "Aynı işaret → artı" in kt and "Toplamada başka kural" in kt and "kesir çizgisi" in kt, kt[:250])
    ok("sayfada Dedektif (çarpma, bölme) bağlantısı", page.locator(".dt-bag a[href='#dedektif-carpma']").count() == 1)
    page.click("[data-bsev='1']"); page.wait_for_timeout(400); atla(page)
    page.wait_for_selector(".bc-adim", timeout=5000)
    a1t = page.inner_text(".bc-adimlar")
    ok("1. adım: 'Bu hangi işlem?' (Toplama / Çarpma ya da bölme)", "Bu hangi işlem" in a1t and "Toplama" in a1t and "Çarpma ya da bölme" in a1t, a1t[:100])
    # işlem adımında yanlış seç → doğrusu gösterilir
    page.locator(".bc-adim .opt[data-bd='0']").first.click(); page.wait_for_timeout(1000)
    ok("işlem adımında yanlışta doğrusu gösterilir, 2. adım gelir", page.locator(".bc-adim").count() == 2 and page.locator(".bc-adim .opt.right").count() >= 1)
    adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
    c, op, a, b = isaret_cevap(page)
    yaz(page, -c if c != 0 else 1); page.wait_for_timeout(250)
    fbt = page.inner_text(".fb")
    ok("ters işarette teşhis: 'işaret yanlış'", "işaret yanlış" in fbt or "Toplama" in fbt or "Henüz" in fbt, fbt[:120])
    yaz(page, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    turler = set(); tasima = ""
    for i in range(7):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        c, op, a, b = isaret_cevap(page); turler.add(op)
        if op == "·" and a < 0 and b < 0 and not tasima:
            yaz(page, -c); page.wait_for_timeout(250); tasima = page.inner_text(".fb")
        yaz(page, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("1. seviyede çarpma ve toplama karışık", "·" in turler and "+" in turler, str(turler))
    if tasima: ok("iki eksiyi çarparken eksi yazınca: 'Toplamada işaret korunur, çarpmada korunmaz'", "çarpmada korunmaz" in tasima, tasima[:140])
    k = kayit(page, "beceri-carpma")
    ok("1. seviye geçildi (en az 6/8)", (k.get("sev", {}).get("1") or {}).get("gecti") is True, str(k.get("sev")))
    page.click("[data-yeni]"); atla(page)
    turler = set()
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        c, op, a, b = isaret_cevap(page); turler.add(op)
        if i == 0: page.screenshot(path="/tmp/carpma_bolme.png")
        yaz(page, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("2. seviye: bölme (÷ ya da :) ağırlıklı, çarpma karışık", ("÷" in turler or ":" in turler) and "·" in turler, str(turler))
    page.click("[data-yeni]"); atla(page)
    sorular = []
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        c, op, a, b = isaret_cevap(page); sorular.append((op, a, b))
        yaz(page, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    cift = [(a, b) for (op, a, b) in sorular if op == "·" and ("+", a, b) in sorular]
    ok("3. seviye: aynı iki sayı hem toplama hem çarpma (2 çift)", len(cift) >= 2, str(sorular))
    k = kayit(page, "beceri-carpma")
    ok("Çarpma ve bölmede işaret tamam", (k.get("sev", {}).get("3") or {}).get("gecti") is True)
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") == "carpma"]
    ok("olaylar: beceri-soru bc=carpma, tur alanı", len(ev) >= 24 and all(o.get("tur") in ("carp", "bol", "topla") for o in ev), str(len(ev)))

    # ---- Dedektif: çarpma ve bölme
    page.goto(f"{URL}/mat1/#dedektif-carpma"); page.wait_for_timeout(900)
    ok("#dedektif-carpma: başlık 'Çarpma mı, Bölme mi?'", "Çarpma mı, Bölme mi?" in page.inner_text(".konu-head h2"))
    ok("Dedektif kartı: tekrar → çarp, paylaştır → böl", "tekrar ediyorsa çarp" in page.inner_text(".panel .dt-kart") and "Paylaştırma varsa" in page.inner_text(".panel .dt-kart"))
    ok("öbür parçaya bağlantı (#dedektif)", page.locator(".dt-bag a[href='#dedektif']").count() == 1)
    ok("menüde Dedektif açıkken 3 seviye satırı", page.locator(".yan-alt [data-dsevgit]").count() == 3)
    for sev in (1, 2, 3):
        page.click(f"[data-dsev='{sev - 1}']"); atla(page)
        tipler = []
        for i in range(6):
            page.wait_for_selector(".dt-problem", timeout=8000)
            if sev == 1 and i == 0:
                t1 = page.inner_text(".bc-adimlar")
                ok("1. adım 'Ne oluyor?' (çarp / böl)", "Ne oluyor" in t1 and "tekrar ediyor" in t1 and "böl" in t1, t1[:120])
            for _ in range(3):
                page.wait_for_timeout(420)
                bt = page.locator(".bc-adim .opt[data-dd='1']:not([disabled])")
                if bt.count(): bt.click()
            page.wait_for_selector(".dt-hesap:not([hidden])", timeout=5000)
            if sev == 1 and i == 0: ok("hesapta yan kart Pisi'nin çarpma kartı", "Çarpma ve bölmede işaret" in page.inner_text(".dt-yan"))
            t = page.inner_text(".dt-hesap-islem").replace("−", "-")
            m = re.match(r"\s*\(?(-?\d+)\)?\s*([·÷+])\s*\(?(-?\d+)\)?", t)
            a, op, b = int(m.group(1)), m.group(2), int(m.group(3)); tipler.append(op)
            c = a * b if op == "·" else a // b if op == "÷" else a + b
            yaz(page, c); page.wait_for_timeout(300)
            page.click("[data-dt-ileri]"); page.wait_for_timeout(350)
        if sev == 3: ok("3. seviye: çarpma, bölme ve toplama karışık", set(tipler) == {"·", "÷", "+"}, str(tipler))
        else: ok(f"{sev}. seviye: {'çarpma' if sev == 1 else 'bölme'} ağırlıklı, öbürü karışık", tipler.count("·" if sev == 1 else "÷") == 4 and tipler.count("÷" if sev == 1 else "·") == 2, str(tipler))
        page.wait_for_timeout(300)
        page.click("[data-ana]"); page.wait_for_timeout(500)
    k = kayit(page, "dedektif-carpma")
    ok("Dedektif (çarpma) 3 seviye geçildi, tekrar zamanı", all((k.get("sev", {}).get(str(n)) or {}).get("gecti") for n in (1, 2, 3)) and k.get("tekrar"), str(k.get("sev", {}).keys()))
    ev = [o for o in olaylar(page) if o.get("olay") == "dedektif-soru" and o.get("dt") == "carpma"]
    ok("olaylar: dedektif-soru dt=carpma (18 problem)", len(ev) >= 18, str(len(ev)))
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    if page.locator(".bot-fab").count():
        page.click(".bot-fab"); page.wait_for_timeout(300)
        page.fill("#botForm input, #botForm textarea", "Neden böldük?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(700)
        ok("robot: Dedektif (çarpma) u1k7 bağlamıyla", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k7", str(sor_govde[-1:]))
        page.keyboard.press("Escape")
    page.evaluate("document.querySelectorAll('.bot-panel').forEach(p => p.hidden = true)")
    # ---- Eski adres
    page.evaluate("localStorage.setItem('ela7:mat1:dedektif', JSON.stringify({sev: {0: {gecti: true, turlar: [{t: Date.now(), d: 8, n: 8, i: 8, h: {}}]}}, anlat: {1: true}}))")
    page.goto(f"{URL}/mat1/#dedektif"); page.wait_for_timeout(800)
    ok("#dedektif hâlâ tam sayı parçası (Problemde Hangi İşlem?, 4 seviye)", "Problemde Hangi İşlem?" in page.inner_text(".konu-head h2") and page.locator(".sev-kart").count() == 4)
    page.click("[data-dsev='1']"); atla(page); page.wait_for_selector(".dt-problem")
    for _ in range(3):
        page.wait_for_timeout(420); bt = page.locator(".bc-adim .opt[data-dd='1']:not([disabled])")
        if bt.count(): bt.click()
    page.wait_for_selector(".dt-hesap:not([hidden])")
    ok("tam sayı Dedektifinde hesap kartı toplama kartı (başka beceri açılmış olsa da)", "Toplama ve çıkarmada" in page.inner_text(".dt-yan"), page.inner_text(".dt-yan")[:80])

    # ---- Animasyon ve Beceri
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(1500)
    at = page.inner_text("#panel")
    ok("Animasyon ve Beceri: iki yeni beceri ve iki Dedektif parçası", "Çarpım tablosu" in at and "Çarpma ve bölmede işaret" in at and "İşlem Dedektifi (çarpma, bölme)" in at and "İşlem Dedektifi (toplama, çıkarma)" in at, at[:300])
    page.click("[data-sdedektif='carpma']"); page.wait_for_timeout(800)
    ok("listeden Dedektif (çarpma) bir tur açılır", page.url.endswith("#dedektif-carpma") and page.locator(".dt-problem").count() == 1, page.url)

    # ---- Dar ekran
    page.goto(f"{URL}/mat1/#beceri-carpma"); page.wait_for_timeout(700)
    page.set_viewport_size({"width": 390, "height": 800}); page.click("[data-bsev='3']"); atla(page); page.wait_for_timeout(500)
    page.screenshot(path="/tmp/carpma_dar.png", full_page=True)
    ok("dar ekranda yatay taşma yok (beceri)", not page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2"))
    page.goto(f"{URL}/mat1/#dedektif-carpma"); page.wait_for_timeout(700); page.click("[data-dsev='2']"); atla(page); page.wait_for_timeout(500)
    page.screenshot(path="/tmp/dt_carpma_dar.png", full_page=True)
    ok("dar ekranda yatay taşma yok (Dedektif)", not page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2"))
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
    ok("Veli Paneli: Çarpım Tablosu, Çarpma ve Bölmede İşaret, iki Dedektif parçası", "Çarpım Tablosu" in vt and "Çarpma ve Bölmede İşaret" in vt and "İşlem Dedektifi (çarpma, bölme)" in vt and "Paylaştır → böl" in vt, vt[-600:])
    ok("konsol hatası yok", not hatalar, " | ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
