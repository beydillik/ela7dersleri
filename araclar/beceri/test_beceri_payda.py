"""Matematik — Beceri "Payda kapısı" testi (Playwright; 7 Aralık 2026). u1k8 Rasyonel Sayılarla Toplama ve Çıkarma'nın önünde.
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_payda.py
Denetler: menüde beceri u1k8'in önünde; u1k8'de Hazır mısın? yok; kart 4 satır (u1k8 sözleri); Pisi anlatıyor; 4 seviye (payda aynı → büyük payda →
iki kesri de genişlet → eksi kesirler), tür dağılımı (2.–3. seviyede paydası aynı 2 soru, 4.'de 3); adımlar (Paydalar aynı mı? / Ortak payda / genişlet / işaret);
teşhisler (paydaları topladı, payı genişletmedi, işaret ters); işaret tuşu (4. seviye); denk kesir kabul; olaylar (bc=payda); Animasyon ve Beceri listesi;
Veli Paneli bölümü; dar ekran; konsol hatası yok."""
import json, re, sys
from fractions import Fraction
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""


BILGI = """() => { const isl = document.querySelector('.bc-sol .bc-islem'); const t = isl.innerText.replace(/\\s+/g, ' ');
  const ks = [...isl.querySelectorAll('.kesir-w')].map(w => ({ eksi: w.innerText.trim().startsWith('−'),
    p: +w.querySelector('.kesir > span:first-child').innerText.trim(), d: +w.querySelector('.kesir > span:last-child').innerText.trim() }));
  const op = /\\)\\s*−|\\d\\s*−\\s*[\\d(]/.test(t.replace(/^\\(?−/, '')) ? '-' : '+';
  return { ks, op, t, isr: !!document.querySelector('.ks-isr') }; }"""

def coz(page):
    b = page.evaluate(BILGI); k0, k1 = b["ks"][0], b["ks"][1]
    A = Fraction(-k0["p"] if k0["eksi"] else k0["p"], k0["d"]); C = Fraction(-k1["p"] if k1["eksi"] else k1["p"], k1["d"])
    r = A + C if b["op"] == "+" else A - C
    tur = "ayni" if k0["d"] == k1["d"] else ("kat" if max(k0["d"], k1["d"]) % min(k0["d"], k1["d"]) == 0 else "ikisi")
    return tur, r, b

def tus(page, s):
    for ch in str(s): page.click(f".kp-k[data-k='{ch}']")

def yaz(page, p, d, eksi=False):
    if eksi: page.click(".kp-k[data-k='isaret']")
    tus(page, p); page.click(".kp-k[data-k='sonraki']"); tus(page, d); page.click(".kp-ok")

def yazR(page, r): yaz(page, abs(r.numerator), r.denominator, r < 0)

def adimlar(page, yanlis=False):
    n = 0; metin = []
    for _ in range(4):
        page.wait_for_timeout(450)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        metin.append(page.locator(".bc-adim").last.inner_text())
        if yanlis and n == 0:
            page.locator(".bc-adim .opt[data-bd='0']:not([disabled])").first.click(); page.wait_for_timeout(500); n += 1; continue
        b.click(); n += 1
    page.wait_for_timeout(400)
    return metin

def kayit(page): return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:beceri-payda') || '{}')")
def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")
def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(500)

def tur(page, ozel=None):
    turler = []; adim_m = []
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000)
        adim_m.append(adimlar(page)); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        t, r, b = coz(page); turler.append(t)
        if ozel: ozel(i, t, r, b)
        yazR(page, r); page.wait_for_timeout(250)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    return turler, adim_m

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

    # ---- Menü ve u1k8
    page.goto(f"{URL}/mat1/#u1k8"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i8 = sira.index("u1k8") if "u1k8" in sira else -1
    ok("menü: Payda kapısı becerisi u1k8'in hemen önünde", i8 >= 1 and sira[i8 - 1] == "BC-payda", str(sira[max(0, i8 - 3):i8 + 2]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k8 Öğren'de Hazır mısın? yok (beceri hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    # ---- Beceri sayfası
    page.goto(f"{URL}/mat1/#beceri-payda"); page.wait_for_timeout(900)
    ok("#beceri-payda: başlık", "Payda Kapısı" in page.inner_text(".konu-head h2"), page.inner_text(".konu-head")[:80])
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k8 sözleri", page.locator(".panel .bc-kart li").count() == 4 and "payda sabit, paylar toplanır" in kt and "önce payda, sonra pay" in kt
       and "Büyük paydanın katlarını say" in kt and "Eksi işareti paya aittir" in kt, kt[:300])
    ok("4 seviye, 2–4 kilitli", page.locator(".sev-kart").count() == 4 and page.locator(".sev-kart.kilitli").count() == 3)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor ('payda kapısı', şerit)", page.locator(".bc-anlat").count() == 1 and "payda kapısı" in page.inner_text(".bc-anlat"))
    atla(page)

    # ---- 1. seviye: ilk soru ve teşhisler
    page.wait_for_selector(".bc-adim", timeout=5000)
    am = page.inner_text(".bc-adimlar")
    ok("1. seviye 1. adım: 'Sonucun paydası kaç olur?'", "Sonucun paydası kaç olur" in am, am[:100])
    page.locator(".bc-sol").screenshot(path="/tmp/payda_l1.png")
    adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
    ok("kesir kutuları, işaret tuşu yok", page.locator(".ks-kutu[data-kb=p]").count() == 1 and not page.locator(".ks-isr").count() and not page.locator(".kp-k[data-k='isaret']").count())
    t, r, b = coz(page); k0, k1 = b["ks"]
    ham = k0["p"] + k1["p"] if b["op"] == "+" else k0["p"] - k1["p"]
    yaz(page, ham, 2 * k0["d"]); page.wait_for_timeout(250)
    ok("paydaları toplayınca: 'Paydalar hiç toplanmaz' + kartın 1. satırı", "Paydalar hiç toplanmaz" in page.inner_text(".fb") and page.locator(".bc-kart li.yanik[data-satir='1']").count() == 1, page.inner_text(".fb")[:120])
    yaz(page, r.numerator * 2, r.denominator * 2); page.wait_for_timeout(300)
    ok("denk kesir kabul (ikinci deneme), çözüm notu 'Payda … kaldı'", page.locator(".kp-ekran.dogru").count() == 1 and "kaldı" in page.inner_text(".bc-alt"), page.inner_text(".bc-alt")[:120])
    page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    tl = ["ayni"]; ops = [b["op"]]
    for i in range(7):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        t, r, b = coz(page); tl.append(t); ops.append(b["op"]); yazR(page, r); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("1. seviye: hepsi paydası aynı; 5 toplama + 3 çıkarma", tl.count("ayni") == 8 and ops.count("+") == 5 and ops.count("-") == 3, f"{tl} {ops}")
    k = kayit(page)
    ok("1. seviye geçildi", (k.get("sev", {}).get("1") or {}).get("gecti") is True, str(k.get("sev")))

    # ---- 2. seviye
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("2. seviyeye girişte Pisi anlatıyor ('kapı kapalı')", "Kapı kapalı" in page.inner_text(".bc-anlat") or "kapı kapalı" in page.inner_text(".bc-anlat"))
    atla(page)
    t2 = {}
    pd2 = []
    def oz2(i, t, r, b):
        k0, k1 = b["ks"]; pd2.append(b)
        if t == "kat" and "genis" not in t2:
            D = max(k0["d"], k1["d"]); ham = k0["p"] + k1["p"] if b["op"] == "+" else k0["p"] - k1["p"]
            if ham > 0 and Fraction(ham, D) != r: yaz(page, ham, D); page.wait_for_timeout(250); t2["genis"] = page.inner_text(".fb")
        if i == 0: page.locator(".bc-sol").screenshot(path="/tmp/payda_l2.png")
    tl, am = tur(page, oz2)
    ok("2. seviye ilk soru 'kat'; 5 kat + 3 aynı; paydalar ≤ 12", tl[0] == "kat" and tl.count("kat") == 5 and tl.count("ayni") == 3 and all(max(b_["ks"][0]["d"], b_["ks"][1]["d"]) <= 12 for b_ in pd2), str(tl))
    ok("ortak payda adımı: '…'nin katlarını say' (ilgi eki)", any(re.search(r"\d+'(nin|ün|nın|un|in) katlarını say", x) for m in am for x in m), str(am)[:200])
    ok("2. seviye adımları: Kapıya bak → Ortak payda → genişlet", any("Kapıya bak" in m[0] for m in am if m) and any(len(m) == 3 and "Ortak payda" in m[1] and "genişlet" in m[2] for m in am), str(am[:2])[:300])
    ok("payı genişletmeyince: 'Payı da genişlet' (3. satır)", "Payı da genişlet" in t2.get("genis", ""), t2.get("genis", "")[:120])
    ok("2. seviye geçildi", (kayit(page).get("sev", {}).get("2") or {}).get("gecti") is True)

    # ---- 3. seviye
    page.click("[data-yeni]"); atla(page)
    t3 = {}
    def oz3(i, t, r, b):
        k0, k1 = b["ks"]
        if t == "ikisi" and "payda" not in t3:
            ham = k0["p"] + k1["p"] if b["op"] == "+" else k0["p"] - k1["p"]
            if ham > 0: yaz(page, ham, k0["d"] + k1["d"]); page.wait_for_timeout(250); t3["payda"] = page.inner_text(".fb")
    tl, am = tur(page, oz3)
    ok("3. seviye ilk soru 'ikisi'; 4 ikisi + 1 kat + 3 aynı", tl[0] == "ikisi" and tl.count("ikisi") == 4 and tl.count("kat") == 1 and tl.count("ayni") == 3, str(tl))
    ok("iki kesri de genişletme adımı ('İki kesri de … paydalı yap')", any(len(m) == 3 and "İki kesri de" in m[2] for m in am), str(am)[:300])
    ok("1/2 + 1/3 = 2/5 hatası: 'Paydalar hiç toplanmaz. Kapı kapalı'", "Paydalar hiç toplanmaz" in t3.get("payda", "") and "Kapı kapalı" in t3.get("payda", ""), t3.get("payda", "")[:120])
    ok("3. seviye geçildi", (kayit(page).get("sev", {}).get("3") or {}).get("gecti") is True)

    # ---- 4. seviye: eksi kesirler, işaret tuşu
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("4. seviyeye girişte Pisi anlatıyor ('Eksi işareti paya aittir')", "Eksi işareti paya aittir" in page.inner_text(".bc-anlat"))
    atla(page)
    t4 = {}
    def oz4(i, t, r, b):
        if i == 0:
            t4["tus"] = page.locator(".kp-k[data-k='isaret']").count() == 1 and page.locator(".ks-isr").count() == 1
            page.click(".kp-k[data-k='isaret']"); t4["on"] = page.locator(".ks-isr.on").count() == 1
            page.click(".ks-isr"); t4["off"] = page.locator(".ks-isr.on").count() == 0
            page.locator(".bc-sol").screenshot(path="/tmp/payda_l4.png")
        if r < 0 and "isaret" not in t4:
            yaz(page, abs(r.numerator), r.denominator, False); page.wait_for_timeout(250); t4["isaret"] = page.inner_text(".fb")
    tl, am = tur(page, oz4)
    ok("4. seviye: işaret tuşu ve kutu önünde işaret; dokununca eksi olur, yeniden dokununca kalkar", t4.get("tus") and t4.get("on") and t4.get("off"), str(t4))
    ok("4. seviye: ilk soru paydası aynı; 3 aynı + 3 kat + 2 ikisi", tl[0] == "ayni" and tl.count("ayni") == 3 and tl.count("kat") == 3 and tl.count("ikisi") == 2, str(tl))
    ok("4. seviye son adım: 'İşaretleri aynı mı, farklı mı?'", any(am) and all("İşaretleri aynı mı" in m[-1] for m in am if m), str(am[:2])[:300])
    ok("eksi sonucu artı yazınca: 'Sonucun işaretine bak' + kural (4. satır)", "Sonucun işaretine bak" in t4.get("isaret", "") and "İşaretler" in t4.get("isaret", ""), t4.get("isaret", "")[:120])
    k = kayit(page)
    ok("4. seviye geçildi, beceri tamam, tekrar zamanı kuruldu", (k.get("sev", {}).get("4") or {}).get("gecti") is True and k.get("tekrar"), str(k.get("sev", {}).get("4")))
    ok("tur sonu: bitiş sözü", "Payda kapısını artık hiç atlamıyorsun" in page.inner_text(".stage"), page.inner_text(".stage")[:200])

    # ---- Olaylar, robot, liste, Veli Paneli
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") == "payda"]
    ok("olaylar: beceri-soru bc=payda, eksi cevap '-3/6' biçiminde", len(ev) >= 32 and any(re.fullmatch(r"-\d+/\d+", str(o.get("cevap"))) for o in ev), str(len(ev)))
    ok("olaylarda tür alanı", all(o.get("tur") in ("ayni", "kat", "ikisi") for o in ev))
    page.click("[data-ana]"); page.wait_for_timeout(600)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Payda ne demek?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot: beceride u1k8 bağlamıyla sorar", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k8", str(sor_govde[-1:]))
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    at = page.inner_text("#panel")
    ok("Animasyon ve Beceri listesinde Payda kapısı satırı", "Payda kapısı" in at, at[:300])
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(900)
    if page.locator("[data-vs='mat1']").count() == 0 and page.locator("text=Bu cihazın kaydını aç").count():
        page.click("text=Bu cihazın kaydını aç"); page.wait_for_timeout(500)
        if page.locator("input[type=password]").count():
            pin = page.locator("input[type=password]"); pin.first.fill("1234")
            if pin.count() > 1: pin.nth(1).fill("1234")
            page.keyboard.press("Enter"); page.wait_for_timeout(700)
    if page.locator("[data-vs='mat1']").count():
        page.click("[data-vs='mat1']"); page.wait_for_timeout(700)
        vt = page.inner_text("#panel")
        ok("Veli Paneli: Payda Kapısı bölümü, 4 seviye", "Payda Kapısı" in vt and "Eksi kesirler" in vt, vt[:200])
    else: ok("Veli Paneli açıldı", False, page.inner_text("body")[:200])

    # ---- Dar ekran (4. seviye: işaret kutusu + iki kesir)
    m = br.new_context(viewport={"width": 390, "height": 844}); m.add_init_script(SES); m.route("**/fonts.g*/**", lambda r: r.abort())
    mp = m.new_page(); mp.on("pageerror", lambda e: hatalar.append(str(e)))
    mp.goto(f"{URL}/mat1/#beceri-payda"); mp.wait_for_timeout(900); mp.click("[data-bsev='1']"); atla(mp)
    adimlar(mp); mp.wait_for_selector(".bc-yaz:not([hidden])")
    gen = mp.evaluate("[...document.querySelectorAll('.bc-sol .bc-islem, .kp')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)")
    ok("dar ekran: işlem ve tuş takımı taşmıyor", gen)
    mp.screenshot(path="/tmp/payda_dar.png", full_page=True)

    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
