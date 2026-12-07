"""Matematik — Beceri "Kesir parçaları ve denk kesir" testi (Playwright; 7 Aralık 2026). u1k2 Rasyonel Sayılar'ın önünde.
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_kesir.py
Denetler: menüde beceri u1k2'nin önünde; u1k2'de Hazır mısın? yok; kart 4 satır (u1k2/u1k4 sözleri); Pisi anlatıyor; kesir kutuları (pay/payda,
tam sayılı kesirde tam kısım; "↓ Paydaya geç", kutuya dokunma, boş kutu ve payda 0 uyarısı); 4 seviye (parça → bileşik/tam sayılı → genişlet → sadeleştir),
öbür türden sorular karışık, paydayı 10/100 yapan sorular; teşhisler (pay-payda ters, genişletmede ekleme, sadeleştirmede aynen yazma / çıkarma / genişletme);
kademeli adımlar; olaylar (bc=kesir); Animasyon ve Beceri listesi; Veli Paneli bölümü; dar ekran; konsol hatası yok."""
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

BILGI = """() => { const s = document.querySelector('.bc-sol'), sek = s.querySelector('.ks-sekil svg'), isl = s.querySelector('.bc-islem');
  const ks = isl ? [...isl.querySelectorAll('.kesir-w')].map(w => ({ tam: w.firstChild && w.firstChild.nodeType === 3 ? w.firstChild.textContent.trim() : '',
    p: w.querySelector('.kesir > span:first-child').innerText.trim(), d: w.querySelector('.kesir > span:last-child').innerText.trim() })) : [];
  return { sek: sek ? { N: sek.querySelectorAll('.ks-p').length, on: sek.querySelectorAll('.ks-p.on').length, m: sek.querySelectorAll('rect.ks-dis').length || 1 } : null,
    metin: s.querySelector('.bc-tani-soru') ? s.querySelector('.bc-tani-soru').innerText : '', ks, kesir: !!s.querySelector('.ks-ekran'), tam: !!s.querySelector('.ks-tam') }; }"""

def coz(page):
    """→ (tür, cevap): cevap int ya da (t, p, d) / (p, d)"""
    b = page.evaluate(BILGI); m = b["metin"]
    if b["sek"]:
        n = b["sek"]["N"] // b["sek"]["m"]; k = b["sek"]["on"]
        if "Boyanmayan" in m: return "parca-bos", (n - k, n)
        if "tam sayılı kesirle" in m: return "sekilTam", (k // n, k % n, n)
        if "bileşik kesirle" in m: return "sekilBil", (k, n)
        return "parca", (k, n)
    k0 = b["ks"][0]
    if "Tam sayılı kesir olarak" in m: p, d = int(k0["p"]), int(k0["d"]); return "tam", (p // d, p % d, d)
    if "Bileşik kesir olarak" in m: t, p, d = int(k0["tam"]), int(k0["p"]), int(k0["d"]); return "bil", (t * d + p, d)
    if "En sade" in m: f = Fraction(int(k0["p"]), int(k0["d"])); return "sade", (f.numerator, f.denominator)
    k1 = b["ks"][1]; p0, d0 = int(k0["p"]), int(k0["d"])
    if "?" in k1["p"]: D = int(k1["d"]); return ("gen" if D > d0 else "sadeEksik"), p0 * D // d0
    P = int(k1["p"]); return "genD", d0 * P // p0

def tus(page, s):
    for ch in str(s): page.click(f".kp-k[data-k='{ch}']")

def yaz(page, c):
    if isinstance(c, tuple):
        for i, x in enumerate(c):
            if i: page.click(".kp-k[data-k='sonraki']")
            tus(page, x)
    else: tus(page, c)
    page.click(".kp-ok")

def adimlar(page, yanlis=False):
    n = 0
    for _ in range(3):
        page.wait_for_timeout(420)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        if yanlis and n == 0:
            page.locator(".bc-adim .opt[data-bd='0']:not([disabled])").first.click(); page.wait_for_timeout(500); n += 1; continue
        b.click(); n += 1
    page.wait_for_timeout(400)
    return n

def kayit(page): return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:beceri-kesir') || '{}')")
def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")
def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(500)

def tur(page, ozel=None):
    """Turun 8 sorusu. ozel(i, tür, cevap, page) → True ise o soruda kendi işini yaptı (doğru cevabı yine biz yazarız)."""
    turler = []
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000)
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        t, c = coz(page); turler.append(t)
        if ozel: ozel(i, t, c)
        yaz(page, c); page.wait_for_timeout(250)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    return turler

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

    # ---- Menü ve u1k2
    page.goto(f"{URL}/mat1/#u1k2"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i2 = sira.index("u1k2") if "u1k2" in sira else -1
    ok("menü: Kesir parçaları becerisi u1k2'nin hemen önünde", i2 >= 1 and sira[i2 - 1] == "BC-kesir", str(sira[max(0, i2 - 3):i2 + 2]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k2 Öğren'de Hazır mısın? yok (beceri hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])
    page.goto(f"{URL}/mat1/#u1k4"); page.wait_for_timeout(800); page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k4'ün Hazır mısın?'ı kalıyor (ondalık, bölünebilme)", "Hazır mısın" in page.inner_text("#panel"))

    # ---- Beceri sayfası
    page.goto(f"{URL}/mat1/#beceri-kesir"); page.wait_for_timeout(900)
    ok("#beceri-kesir: başlık", "Kesir Parçaları ve Denk Kesir" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k2/u1k4 sözleri", page.locator(".panel .bc-kart li").count() == 4 and "Payda: bütün kaç eş parça? Pay: kaç parça aldık?" in kt
       and "Bölüm tam, kalan pay" in kt and "üstü ve altı aynı sayıyla çarp" in kt and "üstü ve altı aynı sayıya böl" in kt, kt[:300])
    ok("4 seviye, 2–4 kilitli", page.locator(".sev-kart").count() == 4 and page.locator(".sev-kart.kilitli").count() == 3)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor (şerit çizimi)", page.locator(".bc-anlat").count() == 1 and page.locator(".bc-anlat .ks-sekil").count() >= 1)
    atla(page)

    # ---- 1. seviye: kutular ve teşhisler (ilk soru)
    page.wait_for_selector(".bc-adim", timeout=5000)
    ok("1. seviye ilk soru: şekil + 'Boyalı kısım'", page.locator(".bc-sol .ks-sekil svg").count() == 1 and "Boyalı" in page.inner_text(".bc-sol .bc-tani-soru"))
    ok("1. adım: 'Bütün kaç eş parçaya bölünmüş? Bu sayı payda'", "Bu sayı payda" in page.inner_text(".bc-adimlar"))
    page.locator(".bc-sol").screenshot(path="/tmp/kesir_l1.png")
    adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
    ok("kesir kutuları: pay ve payda, tam kutusu yok", page.locator(".ks-kutu[data-kb=p]").count() == 1 and page.locator(".ks-kutu[data-kb=d]").count() == 1 and not page.locator(".ks-tam").count())
    t, (p, d) = coz(page)
    tus(page, p); page.click(".kp-ok"); page.wait_for_timeout(200)
    ok("boş kutu uyarısı: 'Önce kutuları doldur … payda'", "Önce kutuları doldur" in page.inner_text(".fb") and "payda" in page.inner_text(".fb"))
    ok("boş kutu uyarısında payda kutusu seçili", page.locator(".ks-kutu.akt[data-kb=d]").count() == 1)
    tus(page, "0"); page.click(".kp-ok"); page.wait_for_timeout(200)
    ok("payda 0 uyarısı (deneme sayılmaz)", "Payda 0 olamaz" in page.inner_text(".fb"))
    page.click(".kp-k[data-k='sil']"); page.click(".ks-kutu[data-kb=p]")
    ok("kutuya dokununca o kutu seçilir; tuş 'Paydaya geç' olur", page.locator(".ks-kutu.akt[data-kb=p]").count() == 1 and "Paydaya geç" in page.inner_text(".kp-k[data-k=sonraki]"))
    page.click(".kp-k[data-k='sil']"); page.click(".kp-k[data-k='sil']")
    if p != d:
        yaz(page, (d, p)); page.wait_for_timeout(250)
        ok("pay-payda ters: 'yeri karıştı' + kartın 1. satırı yanar", "yeri karıştı" in page.inner_text(".fb") and page.locator(".bc-kart li.yanik[data-satir='1']").count() == 1, page.inner_text(".fb")[:120])
    yaz(page, (p, d)); page.wait_for_timeout(300)
    ok("doğru cevap: kutular yeşil, çözüm notu", page.locator(".kp-ekran.dogru").count() == 1 and "Payda" in page.inner_text(".bc-alt"))
    page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    tl = ["parca"]
    for i in range(7):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        t, c = coz(page); tl.append(t); yaz(page, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("1. seviye: 6 boyalı + 2 boyanmayan soru (soruyu okuma)", tl.count("parca-bos") == 2 and tl.count("parca") == 6, str(tl))
    k = kayit(page)
    ok("1. seviye geçildi (7/8 + ipucuyla)", (k.get("sev", {}).get("1") or {}).get("gecti") is True, str(k.get("sev")))
    ok("tur sonu: 2. seviye açıldı", "açıldı" in page.inner_text(".stage"))

    # ---- 2. seviye: bileşik ↔ tam sayılı
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("2. seviyeye girişte Pisi anlatıyor ('bileşik kesir')", "bileşik kesir" in page.inner_text(".bc-anlat"))
    atla(page)
    tam_kutu = {}
    def oz2(i, t, c):
        if t in ("sekilTam", "tam"): tam_kutu[t] = page.locator(".ks-tam").count() == 1 and "Paya geç" in page.inner_text(".kp-k[data-k=sonraki]")
        if i == 0: page.locator(".bc-sol").screenshot(path="/tmp/kesir_l2.png")
    tl = tur(page, oz2)
    ok("2. seviye ilk soru şekilli tam sayılı kesir", tl[0] == "sekilTam", str(tl))
    ok("2. seviye türleri: şekil (tam, bileşik), tam sayılıya çevir, bileşiğe çevir + 1 parça sorusu",
       tl.count("sekilTam") == 2 and tl.count("sekilBil") == 1 and tl.count("tam") == 2 and tl.count("bil") == 2 and tl.count("parca") == 1, str(tl))
    ok("tam sayılı kesirde üç kutu (tam, pay, payda), ilk kutu tam", all(tam_kutu.values()) and len(tam_kutu) == 2, str(tam_kutu))
    ok("2. seviye geçildi", (kayit(page).get("sev", {}).get("2") or {}).get("gecti") is True)

    # ---- 3. seviye: genişlet
    page.click("[data-yeni]"); atla(page)
    teshis3 = {}
    def oz3(i, t, c):
        if t == "gen" and "topla" not in teshis3:
            b = page.evaluate(BILGI); a, bb = int(b["ks"][0]["p"]), int(b["ks"][0]["d"]); D = int(b["ks"][1]["d"])
            w = a + (D - bb)
            if w != c: yaz(page, w); page.wait_for_timeout(250); teshis3["topla"] = page.inner_text(".fb")
        if t == "gen" and "resim" not in teshis3: teshis3["resim"] = True
    tl = tur(page, oz3)
    ok("3. seviye: genişletme ağırlıklı + 2 bileşik/tam sayılı", sum(x in ("gen", "genD") for x in tl) == 6 and sum(x in ("tam", "bil") for x in tl) == 2, str(tl))
    ok("genişletmede ekleme yapınca: 'ekleme yok, çarpma var'", "ekleme yok, çarpma var" in teshis3.get("topla", ""), teshis3.get("topla", "")[:120])
    # paydayı 10/100 yapan sorular: üretici her turda 2 tane koyar → birkaç turda görünür
    gor100 = False
    for _ in range(3):
        page.click("[data-tekrar]"); page.wait_for_timeout(400)
        for i in range(8):
            page.wait_for_selector(".kp-ok", state="attached", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
            b = page.evaluate(BILGI)
            if len(b["ks"]) > 1 and b["ks"][1]["d"] in ("10", "100"): gor100 = True
            t, c = coz(page); yaz(page, c); page.wait_for_timeout(200); page.click("[data-bc-ileri]"); page.wait_for_timeout(300)
        if gor100: break
    ok("paydayı 10 ya da 100 yapan soru geldi (u1k4 hazırlığı)", gor100)
    k = kayit(page)
    ok("3. seviye geçildi; art arda doğrularla adımlar kapandı", (k.get("sev", {}).get("3") or {}).get("gecti") is True and (k.get("adim", {}).get("3") or {}).get("acik") is False, str(k.get("adim")))

    # ---- 4. seviye: sadeleştir
    page.click("[data-ana]"); page.wait_for_timeout(600)
    page.click("[data-bsev='4']"); atla(page)
    t4 = {}
    def oz4(i, t, c):
        if t == "sade" and "aynen" not in t4:
            b = page.evaluate(BILGI); P, D = int(b["ks"][0]["p"]), int(b["ks"][0]["d"])
            yaz(page, (P, D)); page.wait_for_timeout(250); t4["aynen"] = page.inner_text(".fb")
        elif t == "sade" and "cikar" not in t4:
            b = page.evaluate(BILGI); P, D = int(b["ks"][0]["p"]), int(b["ks"][0]["d"])
            if P > 1: yaz(page, (P - 1, D - 1)); page.wait_for_timeout(250); t4["cikar"] = page.inner_text(".fb")
        elif t == "sade" and "genis" not in t4:
            b = page.evaluate(BILGI); P, D = int(b["ks"][0]["p"]), int(b["ks"][0]["d"])
            yaz(page, (2 * P, 2 * D)); page.wait_for_timeout(250); t4["genis"] = page.inner_text(".fb")
        if i == 0: t4["adim"] = page.inner_text(".bc-adimlar")
    tl = tur(page, oz4)
    ok("4. seviye ilk soru 'En sade hâlini yaz', adım 'birlikte hangi sayıya tam bölünür'", tl[0] == "sade" and "birlikte hangi sayıya tam bölünür" in t4.get("adim", ""), t4.get("adim", "")[:100])
    ok("4. seviye: 4 sade + 2 eksik pay + 2 genişletme (çarp mı böl mü)", tl.count("sade") == 4 and tl.count("sadeEksik") == 2 and sum(x in ("gen", "genD") for x in tl) == 2, str(tl))
    ok("kesri aynen yazınca: 'Kesri aynen yazdın'", "aynen yazdın" in t4.get("aynen", ""), t4.get("aynen", "")[:100])
    ok("çıkarma yapınca: 'çıkarma yok, bölme var'", "çıkarma yok" in t4.get("cikar", ""), t4.get("cikar", "")[:100])
    ok("genişletince: 'Bu genişletme oldu'", "genişletme oldu" in t4.get("genis", ""), t4.get("genis", "")[:100])
    k = kayit(page)
    # 3 sorunun ilk denemesi yanlış → 5/8 ilk denemede, ikinci denemeler doğru → %100 doğru sayılır (1 + 2)
    ok("4. seviye geçildi, beceri tamam, tekrar zamanı kuruldu", (k.get("sev", {}).get("4") or {}).get("gecti") is True and k.get("tekrar"), str(k.get("sev", {}).get("4")))
    ok("tur sonu: bitiş sözü", "rasyonel sayılar konusu seni bekliyor" in page.inner_text(".stage"), page.inner_text(".stage")[:200])

    # ---- Olaylar, robot, liste, Veli Paneli
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") == "kesir"]
    ok("olaylar: beceri-soru bc=kesir, cevap '3/4' ya da '1 2/3' biçiminde", len(ev) >= 40 and any(re.fullmatch(r"(\d+ )?\d+/\d+", str(o.get("cevap"))) for o in ev), str(len(ev)))
    ok("olaylarda tür alanı", all(o.get("tur") in ("parca", "sekilTam", "sekilBil", "tam", "bil", "gen", "sade", "sadeEksik") for o in ev))
    page.click("[data-ana]"); page.wait_for_timeout(600)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Pay ne demek?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot: beceride u1k2 bağlamıyla sorar", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k2", str(sor_govde[-1:]))
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    at = page.inner_text("#panel")
    ok("Animasyon ve Beceri listesinde Kesir parçaları satırı", "Kesir parçaları ve denk kesir" in at, at[:300])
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
        ok("Veli Paneli: Kesir Parçaları ve Denk Kesir bölümü, 4 seviye", "Kesir Parçaları ve Denk Kesir" in vt and "Sadeleştir" in vt, vt[:200])
    else: ok("Veli Paneli açıldı", False, page.inner_text("body")[:200])

    # ---- Dar ekran
    m = br.new_context(viewport={"width": 390, "height": 844}); m.add_init_script(SES); m.route("**/fonts.g*/**", lambda r: r.abort())
    mp = m.new_page(); mp.on("pageerror", lambda e: hatalar.append(str(e)))
    mp.goto(f"{URL}/mat1/#beceri-kesir"); mp.wait_for_timeout(900); mp.click("[data-bsev='1']"); atla(mp)
    adimlar(mp); mp.wait_for_selector(".bc-yaz:not([hidden])")
    gen = mp.evaluate("[...document.querySelectorAll('.bc-sol .ks-sekil svg, .kp')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)")
    ok("dar ekran: şekil ve tuş takımı taşmıyor", gen)
    mp.screenshot(path="/tmp/kesir_dar.png", full_page=True)

    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
