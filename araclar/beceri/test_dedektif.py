"""Matematik İşlem Dedektifi testi (Playwright; 6 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_dedektif.py
Denetler: menüde u1k12'nin önünde 🕵️ satırı (tr1'de yok); #dedektif; kart 4 satır, 4 seviye, yalnız 0. açık; Beceri 3. seviye geçilmediyse öneri;
Pisi anlatıyor; 0. seviye (kelimeden işarete, tuşla; işaret yanlışında ipucu ve kartın 1. satırı); 1. seviye (ne soruluyor → işlemi seç → tahmin →
hesap; adım yanlışlarında ipucu, hesapta yanda Pisi'nin kartı ve bcIpucu, anlam satırı, sayı doğrusu); 2. seviye fark (çevirme satırı, cevap artı,
iki yanlışta gösterilir); 3. seviye karışık (iki tür de gelir); seviye açılması, tamamlanma ✓ ve tekrar zamanı; olaylar; robot u1k6 bağlamı;
Animasyon ve Beceri sayfasında satır; Beceri sayfasında bağlantı; dar ekran; Veli Paneli bölümü; konsol hatası yok."""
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

def say(t):
    return int(t.replace("−", "-").replace("(", "").replace(")", "").replace("+", ""))

def hesap(page):   # hesap satırındaki işlem: "a op b = ?"
    t = page.inner_text(".dt-hesap-islem").replace("\n", " ")
    m = re.match(r"\s*(\S+)\s*([+−])\s*(\S+)\s*=", t)
    a, op, b = say(m.group(1)), m.group(2), say(m.group(3))
    return a + (-b if op == "−" else b)

EKSI = ["altı", "borç", "gider", "zarar", "kaybetti", "düştü", "aşağı indi", "harcadı"]
def tani_cevap(t):
    if t.strip() in ("deniz seviyesi", "zemin kat"): return 0
    n = max(int(x) for x in re.findall(r"\d+", t))
    return -n if any(w in t for w in EKSI) else n

def yaz(page, v):
    s = str(v)
    for ch in s.lstrip("-"): page.click(f".kp-k[data-k='{ch}']")
    if s.startswith("-"): page.click(".kp-k[data-k='−']")
    page.click(".kp-ok"); page.wait_for_timeout(150)

def adim_dogru(page, yanlis=0):
    """Sıradaki adımı çöz: yanlis kadar yanlış şık seç, sonra doğrusunu (gösterilmediyse)."""
    page.wait_for_timeout(420)
    kutu = page.locator(".bc-adim").last
    for _ in range(yanlis):
        y = kutu.locator(".opt[data-dd='0']:not([disabled])")
        if y.count(): y.first.click(); page.wait_for_timeout(150)
    d = kutu.locator(".opt[data-dd='1']:not([disabled])")
    if d.count() and not d.first.get_attribute("class").__contains__("right"): d.first.click()
    page.wait_for_timeout(950)

def problem_coz(page, hesap_mod="dogru"):
    tip = "fark" if "Fark" in page.inner_text(".bc-adim .opt[data-dd='1']") else "degisim"
    adim_dogru(page); adim_dogru(page); adim_dogru(page)
    page.wait_for_selector(".dt-hesap:not([hidden])")
    r = hesap(page)
    if hesap_mod == "dogru": yaz(page, r)
    else: yaz(page, r + 1); page.wait_for_timeout(300); yaz(page, r + 2)
    page.wait_for_timeout(200)
    return tip, r

def ileri(page):
    page.click("[data-dt-ileri]"); page.wait_for_timeout(300)

def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(400)

def kayit(page):
    return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:dedektif') || '{}')")

def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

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

    page.goto(f"{URL}/tr1/"); page.wait_for_timeout(800)
    ok("tr1'de dedektif satırı yok", page.locator("[data-dedektif]").count() == 0)
    page.goto(f"{URL}/mat1/#u1k12"); page.wait_for_timeout(1200)
    sira = page.evaluate("[...document.querySelectorAll('.yan-konular .topic')].map(b => b.dataset.id || (b.hasAttribute('data-dedektif') ? 'DT' : b.dataset.beceri === 'toplama' ? 'BC' : b.hasAttribute('data-beceri') ? 'BC-' + b.dataset.beceri : '?'))")
    ok("menüde 🧮 u1k6'nın önünde, 🕵️ u1k6'nın hemen arkasında", "DT" in sira and sira[sira.index("DT") - 1] == "u1k6" and sira[sira.index("BC") + 1] == "u1k6", str(sira))
    ok("Matematik konusunda Tekrar sekmesi yok, Konuya Bak → Test", page.locator(".tab[data-tab='tekrar']").count() == 0 and page.locator(".tab[data-tab='test']").count() == 1)
    page.click(".tab[data-tab='bak']"); page.wait_for_timeout(400)
    ok("Konuya Bak'ın sıradakisi Test", "Test" in page.inner_text(".siradaki") if page.locator(".siradaki").count() else False)
    page.goto(f"{URL}/mat1/#u1t3"); page.wait_for_timeout(1000)
    ok("Matematik Ara Durak'ta Oyunlar sekmesi yok", page.locator(".tab[data-tab='oyunlar']").count() == 0 and page.locator(".tab[data-tab='tarama']").count() == 1)
    page.goto(f"{URL}/fen1/#u3k1"); page.wait_for_timeout(1000)
    ok("Fen'de Tekrar sekmesi duruyor", page.locator(".tab[data-tab='tekrar']").count() == 1)
    page.goto(f"{URL}/mat1/#u1k6"); page.wait_for_timeout(1000)
    page.click(".yan-konular [data-dedektif]"); page.wait_for_timeout(700)
    ok("#dedektif açıldı, başlık", page.url.endswith("#dedektif") and "İşlem Dedektifi" in page.inner_text(".konu-head h2"))
    ok("Dedektifin kartı 4 satır", page.locator(".panel .dt-kart li").count() == 4)
    ok("menüde dedektifin altında 4 seviye satırı (yalnız 0. açık)", page.locator(".yan-alt [data-dsevgit]").count() == 4 and page.locator(".yan-alt [data-dsevgit]:not([disabled])").count() == 1)
    ok("4 seviye, yalnız 0. açık", page.locator(".sev-kart").count() == 4 and page.locator("[data-dsev]").count() == 1 and page.locator("[data-dsev='0']").count() == 1)
    ok("Beceri 3. seviye geçilmedi → öneri ve bağlantı", page.locator(".dt-oneri a[href='#beceri']").count() == 1)

    # ---- Seviye 0
    page.click("[data-dsev='0']"); page.wait_for_timeout(400)
    ok("ilk girişte Pisi anlatıyor (kartın 1. satırı yanar)", page.locator(".bc-anlat").count() == 1 and page.get_attribute(".bc-kart li.yanik", "data-satir") == "1")
    page.wait_for_timeout(4200)
    ok("anlatım biter, 'Tura başla' çıkar, kayıt anlat", page.locator("[data-an-tur]:visible").count() == 1 and kayit(page).get("anlat", {}).get("0") is True)
    page.click("[data-an-tur]"); page.wait_for_timeout(400)
    ok("turda menüde bulunulan seviye işaretli (0)", page.get_attribute(".yan-alt [data-dsevgit='0']", "aria-current") == "true")
    for i in range(8):
        t = page.inner_text(".dt-ifade-buyuk"); v = tani_cevap(t)
        if i == 0:
            yaz(page, -v if v != 0 else 5)
            ok("0. seviye yanlışta ipucu ve kartın 1. satırı", "Henüz değil" in page.inner_text(".fb") and page.get_attribute(".bc-kart li.yanik", "data-satir") == "1", page.inner_text(".fb"))
        yaz(page, v)
        if i == 0: ok("doğru cevapta kelimenin anlamı söylenir", "demek" in page.inner_text(".fb") or "başlangıç" in page.inner_text(".fb"), page.inner_text(".fb"))
        ileri(page)
    k0 = kayit(page)["sev"]["0"]
    ok("0. seviye turu: 8 soru, 8 doğru (1 ipucuyla), geçti", k0["turlar"][0]["n"] == 8 and k0["turlar"][0]["d"] == 8 and k0["turlar"][0]["i"] == 7 and k0["gecti"], str(k0))
    ok("tur sonu: '1. seviyeyi dene'", page.locator("[data-yeni]").count() == 1)

    # ---- Seviye 1: son durum
    page.click("[data-yeni]"); atla(page)
    ok("1. seviye problem ekranı: metin, sarı soru, işaret kelimesi", page.locator(".dt-problem mark").count() == 1 and page.locator(".dt-problem .dt-k").count() >= 1)
    ok("1. adım 'Ne soruluyor?' iki şık, doğrusu son durum", page.locator(".bc-adim .opt").count() == 2 and "Son durum" in page.inner_text(".bc-adim .opt[data-dd='1']"))
    adim_dogru(page, yanlis=1)
    ok("ne soruluyor yanlış → ipucu ve doğrusu gösterilir", page.locator(".bc-adim").first.locator(".opt.right").count() == 1 and "başlangıç" in page.inner_text(".bc-adim .bc-adim-geri").lower())
    page.wait_for_timeout(200)
    ok("2. adım: üç işlem seçeneği", page.locator(".bc-adim").nth(1).locator(".opt").count() == 3)
    adim_dogru(page, yanlis=1)
    ok("işlem yanlışında kartın satırına yönlendirme", "satırına bak" in page.locator(".bc-adim").nth(1).inner_text() or "İşlem:" in page.locator(".bc-adim").nth(1).inner_text())
    adim_dogru(page)
    ok("tahminden sonra hesap açılır, yanda Pisi'nin kartı", page.locator(".dt-hesap:not([hidden])").count() == 1 and "Çıkarma varsa" in page.inner_text(".dt-yan"))
    r = hesap(page)
    yaz(page, -r if r != 0 else 3)
    ok("hesapta yanlış → Beceri'nin ipucu, Pisi kartında satır yanar", "Henüz değil" in page.inner_text(".fb") and page.locator(".dt-yan .bc-kart li.yanik").count() == 1, page.inner_text(".fb"))
    yaz(page, r)
    ok("doğru: anlam satırı ve sayı doğrusu", page.locator(".dt-anlam").count() == 1 and "→" in page.inner_text(".dt-anlam") and page.locator(".bc-alt .sd-wrap").count() == 1)
    ileri(page)
    for i in range(5):
        tip, _ = problem_coz(page); ileri(page)
    k1 = kayit(page)["sev"]["1"]
    ok("1. seviye turu: 6 doğru, 5 hepsi ilk seferde, geçti", k1["turlar"][0]["d"] == 6 and k1["turlar"][0]["i"] == 5 and k1["gecti"], str(k1))
    ok("tur sonunda en çok zorlanılan yer yok (geçti) ve 2. seviye düğmesi", page.locator("[data-yeni]").count() == 1)

    # ---- Seviye 2: fark
    page.click("[data-yeni]"); atla(page)
    tipler = []
    for i in range(6):
        ok_f = "Fark" in page.inner_text(".bc-adim .opt[data-dd='1']")
        if i == 0: ok("2. seviyede ne soruluyor: fark", ok_f)
        tip, r = problem_coz(page, "iki" if i == 1 else "dogru"); tipler.append(tip)
        if i == 0: ok("fark: çevirme satırı ve artı cevap", page.locator(".dt-hesap .bc-donusum .bc-satir").count() == 2 and r > 0)
        if i == 1: ok("iki yanlış hesapta doğru cevap gösterilir", "Doğru cevap" in page.inner_text(".fb"))
        ileri(page)
    k2 = kayit(page)["sev"]["2"]
    ok("2. seviye: hepsi fark, 5/6 doğru, geçti", set(tipler) == {"fark"} and k2["turlar"][0]["d"] == 5 and k2["gecti"], str(k2))

    # ---- Seviye 3: karışık
    page.click("[data-yeni]"); atla(page)
    tipler = []
    for i in range(6):
        tip, _ = problem_coz(page); tipler.append(tip); ileri(page)
    ok("3. seviye karışık: 3 son durum + 3 fark", tipler.count("fark") == 3 and tipler.count("degisim") == 3, str(tipler))
    k = kayit(page)
    ok("son seviye geçti → tekrar zamanı kuruldu (3 gün)", k["sev"]["3"]["gecti"] and k.get("tekrar", {}).get("n") == 0)
    page.click("[data-ana]"); page.wait_for_timeout(400)
    ok("menüde seviyeler ✓ ve hiçbiri işaretli değil (seviye listesi)", page.locator(".yan-alt .tik-tamam").count() == 4 and page.locator(".yan-alt [aria-current='true']").count() == 0)
    page.click(".yan-alt [data-dsevgit='2']"); page.wait_for_timeout(500)
    ok("menüden seviyeye dokununca o seviye açılır", "2. seviye" in page.text_content(".dt-stage .kicker") and page.get_attribute(".yan-alt [data-dsevgit='2']", "aria-current") == "true")
    page.click("[data-dt-bitir]"); page.wait_for_timeout(400)
    ok("menüde dedektif ✓", page.locator("[data-dedektif] .tik-tamam").count() == 1)

    # ---- Olaylar
    ev = olaylar(page); tur = [e["olay"] for e in ev]
    ok("olaylar: dedektif-ac, -anlat, -basla, -adim-sec, -soru, -tur", all(t in tur for t in ["dedektif-ac", "dedektif-anlat", "dedektif-basla", "dedektif-adim-sec", "dedektif-soru", "dedektif-tur"]))
    ds = [e for e in ev if e["olay"] == "dedektif-soru"]
    ok("dedektif-soru: bolum/konu dedektif, hata sırası (neden, ifade, hesap:…)", all(e["bolum"] == "dedektif" and e["konu"] == "dedektif" for e in ds) and any(str(e.get("hata", "")).startswith("neden,ifade,hesap:") for e in ds), str([e.get("hata") for e in ds][:12]))
    ok("dedektif-tur 4 kez", tur.count("dedektif-tur") == 4)

    # ---- Robot bağlamı
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    fab = page.locator(".bot-fab")
    if fab.count():
        fab.click(); page.wait_for_timeout(300)
        page.fill("#botForm input, #botForm textarea", "Fark neden artı?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
        ok("robot sorusu u1k6 bağlamıyla gider", bool(sor_govde) and sor_govde[-1]["konu"] == "u1k6", str(sor_govde[-1:]))
        page.keyboard.press("Escape")

    # ---- Animasyon ve Beceri sayfası, Beceri bağlantısı
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(1500)
    ok("Animasyon ve Beceri sayfasında 🕵️ satırları (tam sayı parçası tamamlandı ✓, çarpma, kesirli, karışık, kapla-doldur ve kutu-kumaş-akvaryum parçaları da listede)", page.locator("[data-sdedektif]").count() == 6 and "tamamlandı" in page.inner_text("[data-sdedektif='tamsayi']"))
    page.click("[data-sdedektif='tamsayi']"); page.wait_for_timeout(600)
    ok("satır dedektif turunu açar (karışık seviye)", page.url.endswith("#dedektif") and "3. seviye" in page.text_content(".dt-stage .kicker"))
    page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(800)
    ok("Beceri sayfasında 'Konudan sonra: İşlem Dedektifi' bağlantısı", page.locator(".dt-bag a[href='#dedektif']").count() == 1 and "Konudan sonra" in page.inner_text(".dt-bag"))
    ok("Beceri açıkken menüde 5 seviye satırı", page.locator(".yan-alt [data-bsevgit]").count() == 5)

    # ---- Dar ekran
    page.goto(f"{URL}/mat1/#dedektif"); page.wait_for_timeout(700)
    page.locator("[data-dsev='3']").dispatch_event("click"); atla(page)   # açık kalan robot paneli tıklamayı örtebilir
    page.evaluate("document.querySelectorAll('.bot-panel').forEach(p => p.hidden = true)")   # robot paneli açık kalırsa dar ekranda düğmeleri örter
    page.set_viewport_size({"width": 390, "height": 800}); page.wait_for_timeout(300)
    adim_dogru(page); adim_dogru(page); adim_dogru(page)
    page.screenshot(path="/tmp/dedektif_dar.png", full_page=True)
    ok("dar ekranda yatay taşma yok", not page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2"))
    page.set_viewport_size({"width": 1366, "height": 768}); page.wait_for_timeout(300)
    page.screenshot(path="/tmp/dedektif_genis.png", full_page=True)

    # ---- Veli Paneli
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(1000)
    if page.locator("#vkYerel").count(): page.click("#vkYerel"); page.wait_for_timeout(300)
    if page.locator("#pin1").count():
        page.fill("#pin1", "1234")
        if page.locator("#pin2").count(): page.fill("#pin2", "1234")
        page.click("#pinF button"); page.wait_for_timeout(800)
    page.locator("[data-vs='mat1']").first.click(); page.wait_for_timeout(600)
    vt = page.inner_text("body")
    ok("Veli Paneli: İşlem Dedektifi bölümü, seviyeler ve ilk yanlışın adımı", "İşlem Dedektifi" in vt and "2. Fark" in vt and "İlk yanlışın adımı" in vt)
    ok("konsol hatası yok", not hatalar, " | ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
