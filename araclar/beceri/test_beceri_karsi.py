"""Matematik — Beceri "Sağdaki büyüktür" testi (Playwright; 7 Aralık 2026). u1k5 Karşılaştırma ve Sıralama'nın önünde.
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_karsi.py
Denetler: menüde beceri u1k5'in önünde; u1k5'in Hazır mısın?'ı kalıyor; kart 4 satır (u1k5 sözleri); Pisi anlatıyor; 4 seviye; seçmeli cevap (<, >, =;
"Hangisi daha büyük/küçük?"), sayı doğrusunda yerleştirme adımı, işaret → 0'a uzaklık adımları, sırayla dokunma (geri al), dikey sayı doğrusu;
öbür türden sorular karışık; teşhisler (eksiler ters, işaret, eşit, sıra, dikey); kademeli adımların kapanması; olaylar (bc=karsi);
Animasyon ve Beceri listesi; Veli Paneli bölümü; dar ekran; konsol hatası yok."""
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

# Sayı (.bc-s): kesir ya da ondalık/tam → "p/d" metni
BILGI = """() => { const s = document.querySelector('.bc-sol'), say = e => { const k = e.querySelector('.kesir');
    if (k) return (e.classList.contains('bc-neg') ? '-' : '') + k.children[0].innerText.trim() + '/' + k.children[1].innerText.trim();
    return e.innerText.trim().replace('−', '-').replace(',', '.'); };
  const isl = s.querySelector('.ka-islem');
  return { tur: s.querySelector('.ka-sira-opts') ? 'sira' : s.querySelector('.ka-dikey-kutu') ? 'dikey' : s.querySelector('.ka-bos') ? 'sembol' : 'secim',
    sayi: isl ? [...isl.querySelectorAll(':scope > .bc-s')].map(say) : [], metin: (s.querySelector('.bc-tani-soru') || {}).innerText || '',
    oge: [...s.querySelectorAll('.ka-ogesi')].map(say), sec: [...s.querySelectorAll('.bc-son-opts .opt')].map(b => ({ v: b.dataset.sv, t: b.innerText.split('\\n')[0].trim() })),
    b: s.querySelector('.ka-dikey-kutu') ? [...s.querySelectorAll('.bc-tani-soru b')].map(x => x.innerText) : [] }; }"""

F = lambda t: Fraction(t)

def coz(page):
    """→ (tür, cevap, bilgi): sembol "-1"/"1"/"0"; seçim "a"/"b"/"e"; sıra indeks listesi; dikey "a"/"b" """
    b = page.evaluate(BILGI); t = b["tur"]
    if t == "sembol":
        x, y = map(F, b["sayi"]); return "sembol", str((x > y) - (x < y)), b
    if t == "secim":
        x, y = map(F, b["sayi"]); buyuk = "büyük" in b["metin"]
        return ("buyuk" if buyuk else "kucuk"), ("e" if x == y else ("a" if (x > y) == buyuk else "b")), b
    if t == "sira":
        v = [F(s) for s in b["oge"]]; buyukten = "büyükten küçüğe" in b["metin"]
        return "sira", sorted(range(len(v)), key=lambda i: v[i], reverse=buyukten), b
    nums = [int(re.sub(r"[^\d−-]", "", s).replace("−", "-") or 0) for s in b["b"]]
    m = b["metin"]
    if "deniz seviyesinin" in m:   # "Balık deniz seviyesinin 3 metre altında (−3)" → parantez içi
        nums = [int(x.replace("−", "-")) for x in re.findall(r"\(([−-]?\d+)\)", m)]
    kucuk = any(k in m for k in ("daha soğuk", "daha derinde", "daha aşağıda"))
    a, c = nums[0], nums[1]
    return "dikey", ("a" if (a < c) == kucuk else "b"), b

def adimlar(page, yanlis=False):
    n = 0
    for _ in range(4):
        page.wait_for_timeout(480)
        if page.locator(".ka-yer .sd-hit").count():   # sayı doğrusunda yerleştirme
            hedef = page.inner_text(".ka-yer-soru")
            m = re.search(r"([−-]?\d+) sayısına", hedef)
            if not m: break
            v = int(m.group(1).replace("−", "-"))
            if yanlis and n == 0:
                ys = page.locator(f".ka-yer .sd-hit:not([data-x='{v}'])").first; ys.dispatch_event("click"); page.wait_for_timeout(250); n += 1; continue
            page.locator(f".ka-yer .sd-hit[data-x='{v}']").dispatch_event("click"); n += 1; continue
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        if yanlis and n == 0:
            page.locator(".bc-adim .opt[data-bd='0']:not([disabled])").first.click(); page.wait_for_timeout(500); n += 1; continue
        b.first.click(); n += 1
    page.wait_for_timeout(450)
    return n

def cevapla(page, t, c):
    if t == "sira":
        for i in c: page.locator(f".ka-ogesi[data-si='{i}']").click(); page.wait_for_timeout(60)
    else: page.locator(f".bc-son-opts .opt[data-sv='{c}']").click()

def yanlis_ver(page, t, c):
    if t == "sira":
        w = list(c); w[0], w[1] = w[1], w[0]
        for i in w: page.locator(f".ka-ogesi[data-si='{i}']").click(); page.wait_for_timeout(60)
        page.wait_for_timeout(1100)
    else:
        page.locator(f".bc-son-opts .opt:not([data-sv='{c}'])").first.click(); page.wait_for_timeout(250)

def kayit(page): return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:beceri-karsi') || '{}')")
def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")
def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(500)

def tur(page, ozel=None):
    turler = []
    for i in range(8):
        page.wait_for_selector(".bc-sol", timeout=8000); page.wait_for_timeout(150)
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        t, c, b = coz(page); turler.append(t)
        if ozel: ozel(i, t, c, b)
        cevapla(page, t, c); page.wait_for_timeout(250)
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

    # ---- Menü ve u1k5
    page.goto(f"{URL}/mat1/#u1k5"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i5 = sira.index("u1k5") if "u1k5" in sira else -1
    ok("menü: Sağdaki büyüktür becerisi u1k5'in hemen önünde", i5 >= 1 and sira[i5 - 1] == "BC-karsi", str(sira[max(0, i5 - 3):i5 + 2]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k5'in Hazır mısın?'ı kalıyor (payda eşitleme, kesirden ondalığa)", "Hazır mısın" in page.inner_text("#panel"))

    # ---- Beceri sayfası
    page.goto(f"{URL}/mat1/#beceri-karsi"); page.wait_for_timeout(900)
    ok("#beceri-karsi: başlık", "Sağdaki Büyüktür" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k5 sözleri", page.locator(".panel .bc-kart li").count() == 4 and "Sağdaki büyük." in kt and "Negatif < 0 < pozitif." in kt
       and "Eksiler ters sıralanır." in kt and "0'a daha uzak olan küçüktür" in kt and "Dikey sayı doğrusunda yukarıdaki büyük" in kt, kt[:300])
    ok("4 seviye, 2–4 kilitli", page.locator(".sev-kart").count() == 4 and page.locator(".sev-kart.kilitli").count() == 3)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    ok("ilk girişte Pisi anlatıyor (sayı doğrusu)", page.locator(".bc-anlat").count() == 1 and page.locator(".bc-anlat svg.sd").count() >= 1)
    atla(page)

    # ---- 1. seviye: yerleştirme adımı, sembol, teşhis
    page.wait_for_selector(".bc-adim", timeout=5000)
    b0 = page.evaluate(BILGI)
    ok("1. seviye ilk soru: işaretleri farklı iki tam sayı, boşluk", b0["tur"] == "sembol" and len(b0["sayi"]) == 2 and (F(b0["sayi"][0]) < 0) != (F(b0["sayi"][1]) < 0), str(b0["sayi"]))
    ok("1. adım: sayı doğrusunda dokun ('… sayısına dokun')", page.locator(".ka-yer .sd-hit").count() >= 6 and "sayısına dokun" in page.inner_text(".ka-yer-soru"))
    page.locator(".bc-sol").screenshot(path="/tmp/karsi_l1.png")
    v0 = int(re.search(r"([−-]?\d+) sayısına", page.inner_text(".ka-yer-soru")).group(1).replace("−", "-"))
    page.locator(f".ka-yer .sd-hit:not([data-x='{v0}'])").first.dispatch_event("click"); page.wait_for_timeout(250)
    ok("yanlış yere dokununca 'Burası değil' + kartın 1. satırı yanar", "Burası değil" in page.inner_text(".bc-adimlar") and page.locator(".bc-kart li.yanik[data-satir='1']").count() == 1, page.inner_text(".bc-adimlar")[:200])
    adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
    ok("iki sayı da sayı doğrusunda işaretli, ✓ 'sağdaki büyük'", page.locator(".ka-yer circle.sd-pt").count() >= 1 and "sağdaki büyük" in page.inner_text(".bc-adimlar"))
    ok("cevap seçenekleri <, >, = (tuş takımı yok)", [s["t"] for s in page.evaluate(BILGI)["sec"]] == ["<", ">", "="] and not page.locator(".bc-sol .kp-ok").count(), str(page.evaluate(BILGI)["sec"]))
    t, c, b = coz(page)
    yanlis_ver(page, t, c)
    ok("yanlış sembol: teşhis (negatif < 0 < pozitif ya da eşit değil) + kart satırı", any(s in page.inner_text(".fb") for s in ("0'dan da artı", "eşit değil", "0'ın")) and page.locator(".bc-kart li.yanik").count() == 1, page.inner_text(".fb")[:150])
    cevapla(page, t, c); page.wait_for_timeout(300)
    ok("doğru: boşluk sembolle doldu, okunuş ve sayı doğrusu", page.locator(".ka-bos .bc-soru.tamam").count() == 1 and "Okunuşu" in page.inner_text(".bc-alt") and page.locator(".bc-alt svg.sd").count() == 1, page.inner_text(".bc-alt")[:150])
    page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    tl = ["sembol"]; ikiEksi = 0
    for i in range(7):
        page.wait_for_selector(".bc-sol", timeout=8000); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        t, c, b = coz(page); tl.append(t)
        if len(b["sayi"]) == 2 and F(b["sayi"][0]) < 0 and F(b["sayi"][1]) < 0: ikiEksi += 1
        cevapla(page, t, c); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ok("1. seviye: 6 sembol + 1 'büyük' + 1 'küçük'; öbür türden iki eksi sayı", tl.count("sembol") == 6 and tl.count("buyuk") == 1 and tl.count("kucuk") == 1 and ikiEksi >= 2, f"{tl} ikiEksi={ikiEksi}")
    k = kayit(page)
    ok("1. seviye geçildi", (k.get("sev", {}).get("1") or {}).get("gecti") is True, str(k.get("sev")))
    ok("tur sonu: 2. seviye açıldı", "açıldı" in page.inner_text(".stage"))

    # ---- 2. seviye: eksiler ters sıralanır
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("2. seviyeye girişte Pisi anlatıyor ('ters sıralanır')", "ters sıralanır" in page.inner_text(".bc-anlat"))
    atla(page)
    t2 = {}
    def oz2(i, t, c, b):
        if i == 0: t2["adim"] = page.inner_text(".bc-adimlar")
        x = [F(s) for s in b["sayi"]]
        if t == "sembol" and len(x) == 2 and x[0] < 0 and x[1] < 0 and "eksi" not in t2:
            yanlis_ver(page, t, c); t2["eksi"] = page.inner_text(".fb")
    tl = tur(page, oz2)
    ok("2. seviye ilk soru iki eksi; adımlar 'İşaretlere bak' → 'Hangisi 0'a daha uzak?'", "İşaretlere bak" in t2.get("adim", "") and "0'a daha uzak" in t2.get("adim", ""), t2.get("adim", "")[:200])
    ok("iki eksi sayıda yanlış: 'İki eksi sayıdan 0'a daha uzak olan küçüktür'", "0'a daha uzak olan küçüktür" in t2.get("eksi", ""), t2.get("eksi", "")[:150])
    ok("2. seviye: 5 sembol + 1 büyük + 2 küçük", tl.count("sembol") == 5 and tl.count("buyuk") == 1 and tl.count("kucuk") == 2, str(tl))
    ok("2. seviye geçildi", (kayit(page).get("sev", {}).get("2") or {}).get("gecti") is True)

    # ---- 3. seviye: kesir ve ondalık
    page.click("[data-yeni]"); atla(page)
    kesirli = [0]; denk = [0]; ondalik = [0]
    def oz3(i, t, c, b):
        if any("/" in s for s in b["sayi"]): kesirli[0] += 1
        if any("." in s for s in b["sayi"]): ondalik[0] += 1
        if c == "0": denk[0] += 1
        if i == 0: page.locator(".bc-sol").screenshot(path="/tmp/karsi_l3.png")
    tl = tur(page, oz3)
    ok("3. seviye: kesirli ve ondalıklı sorular", kesirli[0] >= 4 and ondalik[0] >= 1, f"kesir={kesirli[0]} ondalık={ondalik[0]}")
    gor_denk = denk[0] > 0
    for _ in range(4):
        if gor_denk: break
        page.click("[data-tekrar]"); page.wait_for_timeout(400)
        def oz3b(i, t, c, b):
            global gor_denk
            if c == "0": gor_denk = True
        tur(page, oz3b)
    ok("denk kesir sorusu geldi (cevap =)", gor_denk)
    k = kayit(page)
    ok("3. seviye geçildi; art arda doğrularla adımlar kapandı", (k.get("sev", {}).get("3") or {}).get("gecti") is True and (k.get("adim", {}).get("3") or {}).get("acik") is False, str(k.get("adim")))

    # ---- 4. seviye: sırala ve dikey
    page.click("[data-ana]"); page.wait_for_timeout(600)
    page.click("[data-bsev='4']"); atla(page)
    t4 = {}
    def oz4(i, t, c, b):
        if i == 0: t4["ilk"] = (t, b["metin"]); t4["adim"] = page.inner_text(".bc-adimlar")
        if t == "sira" and "geri" not in t4:
            page.locator(f".ka-ogesi[data-si='{c[0]}']").click(); page.click("[data-sgeri]"); page.wait_for_timeout(100)
            t4["geri"] = page.locator(".ka-yuva.dolu").count() == 0
        elif t == "sira" and "yanlis" not in t4:
            yanlis_ver(page, t, c); t4["yanlis"] = page.inner_text(".fb")
        if t == "dikey" and "dikey" not in t4:
            t4["svg"] = page.locator(".ka-dikey svg.sd").count() == 1
            yanlis_ver(page, t, c); t4["dikey"] = page.inner_text(".fb")
            if "geçti" not in t4: page.locator(".bc-sol").screenshot(path="/tmp/karsi_dikey.png")
    tl = tur(page, oz4)
    ok("4. seviye ilk soru küçükten büyüğe sıralama, 1. adım 'En küçük sayı hangisi?'", t4["ilk"][0] == "sira" and "küçükten büyüğe" in t4["ilk"][1] and "En küçük sayı" in t4.get("adim", ""), str(t4.get("ilk")))
    ok("4. seviye: 5 sıralama + 3 dikey", tl.count("sira") == 5 and tl.count("dikey") == 3, str(tl))
    ok("sıralamada 'Geri al' son dokunuşu siler", t4.get("geri") is True)
    ok("yanlış sıra: teşhis ('yeniden bak')", "yeniden bak" in t4.get("yanlis", ""), t4.get("yanlis", "")[:150])
    ok("dikey: sayı doğrusu dikey çizili; yanlışta 'sayıca küçük/büyük olandır'", t4.get("svg") and "sayıca" in t4.get("dikey", ""), t4.get("dikey", "")[:150])
    k = kayit(page)
    ok("4. seviye geçildi, beceri tamam, tekrar zamanı kuruldu", (k.get("sev", {}).get("4") or {}).get("gecti") is True and k.get("tekrar"), str(k.get("sev", {}).get("4")))
    ok("tur sonu: bitiş sözü", "karşılaştırma ve sıralama konusu seni bekliyor" in page.inner_text(".stage"), page.inner_text(".stage")[:200])

    # ---- Olaylar, robot, liste, Veli Paneli
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") == "karsi"]
    ok("olaylar: beceri-soru bc=karsi, cevap <, >, = ya da sıra", len(ev) >= 32 and any(o.get("cevap") in ("<", ">", "=") for o in ev) and any(" < " in str(o.get("cevap")) or " > " in str(o.get("cevap")) for o in ev), str(len(ev)))
    ok("olaylarda tür alanı", all(o.get("tur") in ("sembol", "buyuk", "kucuk", "sira", "dikey") for o in ev))
    ok("adım olayları: yer, isaret, uzak, uc, yon", {"yer", "isaret", "uzak", "uc", "yon"} <= {o.get("adim") for o in olaylar(page) if o.get("olay") == "beceri-adim-sec" and o.get("bc") == "karsi"})
    page.click("[data-ana]"); page.wait_for_timeout(600)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Hangisi büyük?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot: beceride u1k5 bağlamıyla sorar", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k5", str(sor_govde[-1:]))
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    at = page.inner_text("#panel")
    ok("Animasyon ve Beceri listesinde Sağdaki büyüktür satırı", "Sağdaki büyüktür" in at, at[:300])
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
        ok("Veli Paneli: Sağdaki Büyüktür bölümü, 4 seviye", "Sağdaki Büyüktür" in vt and "Sırala ve dikey sayı doğrusu" in vt, vt[:200])
    else: ok("Veli Paneli açıldı", False, page.inner_text("body")[:200])

    # ---- Dar ekran
    m = br.new_context(viewport={"width": 390, "height": 844}); m.add_init_script(SES); m.route("**/fonts.g*/**", lambda r: r.abort())
    mp = m.new_page(); mp.on("pageerror", lambda e: hatalar.append(str(e)))
    mp.goto(f"{URL}/mat1/#beceri-karsi"); mp.wait_for_timeout(900); mp.click("[data-bsev='1']"); atla(mp)
    mp.wait_for_selector(".bc-adim", timeout=5000)
    gen1 = mp.evaluate("[...document.querySelectorAll('.bc-sol .ka-yer svg, .bc-sol .ka-islem')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)")
    adimlar(mp); mp.wait_for_selector(".bc-yaz:not([hidden])")
    gen2 = mp.evaluate("[...document.querySelectorAll('.bc-son-opts')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)")
    ok("dar ekran: sayı doğrusu ve seçenekler taşmıyor", gen1 and gen2, f"{gen1} {gen2}")
    mp.screenshot(path="/tmp/karsi_dar.png", full_page=True)

    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
