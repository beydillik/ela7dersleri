"""Matematik Beceri Atölyesi — u1k3 becerisi "Uzaklığı zıplayarak say" testi (Playwright; 7 Aralık 2026).
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_uzaklik.py
Denetler: menüde u1k3'ün önünde; u1k3'ün Hazır mısın?'ı kalır; kart (4 satır, u1k3 sözleri); 3 seviye ve kilitler; ilk girişte Pisi anlatıyor;
zıplama adımı (önce başlangıca dokun, birer birer zıpla; yanlış başlangıç → 1. satır, atlama/ters yön → 2. satır, iki yanlışta yanıp sönen ipucu);
tuşla cevap ve hata teşhisi (eksi → 4. satır, sayma → 2. satır, konum → 1. satır, yer → 3. satır); kademeli adımın kapanması; 2. seviyede |a| ve
"mutlak değeri m olan iki sayı"; 3. seviyede başlangıcı 0 olmayan (200 g, 500 g, 14.00) ve konum soruları; tur sonu ve seviye açma; olaylarda bc=uzaklik;
robot u1k3 bağlamıyla; Animasyon ve Beceri sayfası; Veli Paneli; dar ekranda taşma yok; konsol hatası yok."""
import json, re
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

def say(t): return int(t.replace("−", "-"))
def coz(t):
    """Soru metninden {tip, ref, v, cevap}"""
    if "ikisine de" in t: m = int(re.search(r"değeri (\d+)", t).group(1)); return {"tip": "iki", "m": m}
    if t.strip().startswith("|"): v = say(re.search(r"\|([−-]?\d+)\|", t).group(1)); return {"tip": "sembol", "ref": 0, "v": v, "cevap": abs(v)}
    if "sayısı 0'a" in t: v = say(re.search(r"([−-]?\d+) sayısı", t).group(1)); return {"tip": "sifir", "ref": 0, "v": v, "cevap": abs(v)}
    m = re.search(r"paketleri (\d+) gram olmalı\. Bir paket (\d+) gram", t)
    if m: r, v = int(m.group(1)), int(m.group(2)); return {"tip": "ref", "ref": r, "v": v, "cevap": abs(v - r)}
    m = re.search(r": (\d+)\.(\d+)\. Bu saat", t)
    if m: v = int(m.group(1)) * 60 + int(m.group(2)) - 14 * 60; return {"tip": "ref", "ref": 0, "v": v, "cevap": abs(v)}
    m = re.search(r"(\d+) kat (aşağı|yukarı)", t)
    if m: v = int(m.group(1)) * (-1 if m.group(2) == "aşağı" else 1); return {"tip": "konum", "ref": 0, "v": v, "cevap": v} if "düğmesine" in t else {"tip": "ref", "ref": 0, "v": v, "cevap": abs(v)}
    m = re.search(r"(\d+) metre altında", t)
    if m: v = -int(m.group(1)); return {"tip": "konum", "ref": 0, "v": v, "cevap": v} if "konumunu" in t else {"tip": "ref", "ref": 0, "v": v, "cevap": abs(v)}
    raise ValueError("çözülemedi: " + t)

def yaz(page, v):
    s = str(v)
    for ch in s.lstrip("-"): page.click(f".kp-k[data-k='{ch}']")
    if s.startswith("-"): page.click(".kp-k[data-k='−']")
    page.click(".kp-ok"); page.wait_for_timeout(250)

def dokun(page, x): page.locator(f".bz-dogru .sd-hit[data-x='{x}']").dispatch_event("click"); page.wait_for_timeout(200)
def zipla(page, q):
    """Zıplama adımı açıksa başlangıca dokun ve birer birer zıpla; açık değilse False"""
    if not page.locator(".bz-dogru .sd-hit").count(): return False
    dokun(page, q["ref"]); x = q["ref"]; s = 1 if q["v"] > x else -1
    while x != q["v"]: x += s; dokun(page, x)
    return True
def soru_coz(page, cevap=None):
    t = page.inner_text(".bz-soru"); q = coz(t)
    if q["tip"] == "iki": dokun(page, q["m"]); dokun(page, -q["m"]); return q, False
    z = zipla(page, q) if q["tip"] != "konum" else False
    yaz(page, q["cevap"] if cevap is None else cevap); return q, z
def ileri(page): page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
def yanik(page): return page.evaluate("[...document.querySelectorAll('.bc-kart li.yanik')].map(l => +l.dataset.satir)")
def kayit(page): return page.evaluate("JSON.parse(localStorage.getItem('ela7:mat1:beceri-uzaklik') || '{}')")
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

    page.goto(f"{URL}/mat1/#u1k3"); page.wait_for_timeout(1000)
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : ''))")
    ok("menüde 'Beceri: Uzaklığı zıplayarak say' u1k3'ün hemen önünde", "BC-uzaklik" in sira and sira[sira.index("BC-uzaklik") + 1] == "u1k3", str(sira[:8]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k3 Öğren Hazır mısın? ile açılır (hazirlikKalsin: kesir/ondalık yerleştirme)", "Hazır mısın" in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    page.goto(f"{URL}/mat1/#beceri-uzaklik"); page.wait_for_timeout(900)
    ok("başlık: Uzaklığı Zıplayarak Say", "Uzaklığı Zıplayarak Say" in page.inner_text(".konu-head h2"))
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k3 sözleri (Önce başlangıcı bul · Az ya da çok, uzaklık aynı · İşareti sil · hiç eksi olmaz)",
       page.locator(".panel .bc-kart li").count() == 4 and all(w in kt for w in ["Önce başlangıcı bul", "Az ya da çok, uzaklık aynı", "İşareti sil, sayı kalır", "Mutlak değer hiç eksi olmaz", "Uzaklık = zıplama sayısı"]), kt[:300])
    ok("kart alt başlığında işlemin adı", "Uzaklıkta ve mutlak değerde" in kt)
    ok("3 seviye; 2. ve 3. kilitli", page.locator(".sev-kart").count() == 3 and page.locator(".sev-kart.kilitli").count() == 2)
    ok("altta öbür becerilere bağlantı", page.locator(".dt-bag a[href='#beceri-isaret']").count() == 1 and page.locator(".dt-bag a[href='#beceri']").count() == 1)

    # ---- 1. seviye: ilk girişte Pisi anlatıyor
    page.click("[data-bsev='1']"); page.wait_for_timeout(400)
    ok("ilk girişte 'Pisi anlatıyor'", page.locator(".bc-anlat").count() == 1 and "anlatıyor" in page.locator(".bc-anlat .kicker").text_content())
    page.wait_for_selector("[data-an-tur]:not([hidden])", timeout=20000)
    ok("anlatımın sonunda iki yönde 4'er zıplama yayı", page.locator(".bc-anlat-gorsel .bz-yay").count() == 8)
    page.click("[data-an-tur]"); page.wait_for_timeout(500)
    ok("tur başladı: Soru 1 / 8, ilk soru kolay (−2…−4)", "Soru 1 / 8" in page.inner_text(".progress") and coz(page.inner_text(".bz-soru"))["v"] in (-2, -3, -4))
    ok("zıplama adımı: önce başlangıç (başlangıç halkası henüz yok)", "Önce başlangıcı bul" in page.inner_text(".bz-yon") and page.locator(".bz-dogru .bz-ref").count() == 0)
    ok("tuş takımı zıplamadan önce gizli", page.locator(".bc-yaz").is_hidden())
    q = coz(page.inner_text(".bz-soru"))
    dokun(page, q["v"])   # yanlış başlangıç
    ok("yanlış başlangıç → kartın 1. satırı yanar, 'Sıfıra dokun'", yanik(page) == [1] and "Sıfıra dokun" in page.inner_text(".bz-yon"), page.inner_text(".bz-yon"))
    dokun(page, 1); page.wait_for_timeout(600)
    ok("ikinci yanlışta başlangıç yanıp söner (ipucu)", page.locator(".bz-dogru .sd-hit.bz-ipucu[data-x='0']").count() == 1)
    dokun(page, 0)
    ok("başlangıçta Pisi ve altın halka", page.locator(".bz-dogru .bz-pisi").count() == 1 and page.locator(".bz-dogru .bz-ref").count() == 1)
    dokun(page, -2)   # atlama
    ok("atlama → 2. satır, 'Birer birer zıpla'", yanik(page) == [2] and "Birer birer" in page.inner_text(".bz-yon"), page.inner_text(".bz-yon"))
    dokun(page, 1)    # ters yön
    ok("ters yön → 'öbür tarafta'", "öbür tarafta" in page.inner_text(".bz-yon"), page.inner_text(".bz-yon"))
    x = 0
    while x != q["v"]: x -= 1; dokun(page, x)
    ok("sayıya gelince yaylar = uzaklık ve tuş takımı açılır", page.locator(".bz-dogru .bz-yay").count() == abs(q["v"]) and not page.locator(".bc-yaz").is_hidden() and "Geldin" in page.inner_text(".bz-yon"))
    yaz(page, q["v"])   # eksi yazdı
    ok("eksi cevap → 'Uzaklık hiç eksi olmaz', 4. satır", "hiç eksi olmaz" in page.inner_text(".fb") and yanik(page) == [4], page.inner_text(".fb"))
    yaz(page, abs(q["v"]) + 1)
    ok("ikinci yanlışta doğrusu gösterilir; sayı doğrusunda yaylar", "Doğru cevap" in page.inner_text(".fb") and page.locator(".bc-alt .bz-yay").count() == abs(q["v"]))
    ileri(page)
    # 2. soru: sayma hatası
    q, _ = soru_coz(page, cevap=None) if False else (coz(page.inner_text(".bz-soru")), None)
    zipla(page, q); yaz(page, abs(q["v"]) + 1)
    ok("bir fazla → 'Başlangıç noktasını sayma', 2. satır", "Başlangıç noktasını sayma" in page.inner_text(".fb") and yanik(page) == [2], page.inner_text(".fb"))
    yaz(page, abs(q["v"]))
    ok("ikinci denemede doğru → 'İpucunu' / 'İkinci denemede'", "Doğru!" in page.inner_text(".fb"))
    ileri(page)
    # 3–8: hepsi ilk seferde → 6 art arda doğru zıplama → adım kapanır
    kapandi_soru = None
    for i in range(2, 8):
        z_var = page.locator(".bz-dogru .sd-hit").count() > 0
        if not z_var and kapandi_soru is None: kapandi_soru = i
        soru_coz(page)
        if i < 7: ileri(page)
    ok("art arda 6 doğru zıplamadan sonra robot notu (adım kapandı)", page.locator(".bc-not").count() >= 1 or kapandi_soru is not None)
    k = kayit(page)
    ok("kayıtta 1. seviyenin zıplama adımı kapandı", k.get("adim", {}).get("1", {}).get("acik") is False, str(k.get("adim")))
    page.click("[data-bc-ileri]"); page.wait_for_timeout(500)
    ok("tur sonu: 7/8 doğru → 2. seviye açıldı", "Yeni seviye açıldı" in page.inner_text(".stage"), page.inner_text(".stage")[:200])
    ok("tur sonu 'Sıradaki hedefin' yalnız eşik altında (burada yok)", "Sıradaki hedefin" not in page.inner_text(".stage"))
    # adım kapalıyken yeni tur: tuş takımı doğrudan
    page.click("[data-tekrar]"); page.wait_for_timeout(500)
    ok("adım kapalı: tuş takımı açık, dokunma noktası yok, sayı işaretli", not page.locator(".bc-yaz").is_hidden() and page.locator(".bz-dogru .sd-hit").count() == 0 and page.locator(".bz-dogru .sd-pt").count() == 1)
    page.click("[data-bc-bitir]"); page.wait_for_timeout(400)

    # ---- 2. seviye
    page.click("[data-bsev='2']"); page.wait_for_timeout(400)
    page.wait_for_selector("[data-an-tur]:not([hidden])", timeout=20000)
    ok("2. seviye anlatımının sonunda iki cevap (4 ve −4)", page.locator(".bc-anlat-gorsel .sd-pt").count() == 2)
    page.click("[data-an-tur]"); page.wait_for_timeout(500)
    tipler = []
    for i in range(8):
        t = page.inner_text(".bz-soru"); q = coz(t); tipler.append(q["tip"])
        if i == 0: ok("2. seviye ilk soru |a| biçiminde", q["tip"] == "sembol", t)
        if q["tip"] == "iki":
            dokun(page, q["m"] + 1)
            ok("iki: yanlış nokta → kartın 4. satırı, 'biri sağda, biri solda' ya da başlangıç notu", yanik(page) == [4] and ("sağda" in page.inner_text(".fb") or "başlangıç" in page.inner_text(".fb")), page.inner_text(".fb"))
            dokun(page, q["m"])
            ok("iki: birini bulunca 'Bir tane daha var!'", "Bir tane daha" in page.inner_text(".bz-yon"))
            dokun(page, -q["m"])
            ok("iki: ikisi bulununca bitti, açıklamada iki sayı", "Doğru!" in page.inner_text(".fb") and str(q["m"]) in page.inner_text(".bc-alt"))
            tipler[-1] = "iki✓"
        else: soru_coz(page)
        if i < 7: ileri(page)
    ok("2. seviyede türler: |a| ≥ 4, iki 2, 0'a uzaklık 1", tipler.count("sembol") >= 4 and sum(1 for x in tipler if x.startswith("iki")) == 2 and tipler.count("sifir") == 1, str(tipler))
    page.click("[data-bc-ileri]"); page.wait_for_timeout(500)
    ok("2. seviye geçildi → 3. seviye açıldı", "Yeni seviye açıldı" in page.inner_text(".stage"), page.inner_text(".stage")[:160])
    page.click("[data-yeni]"); page.wait_for_timeout(400)
    page.wait_for_selector("[data-an-tur]:not([hidden])", timeout=20000)
    ok("3. seviye anlatımının sonu: düğme −3 (yer mi, uzaklık mı)", "düğme −3" in page.inner_text(".bc-anlat-gorsel"))
    page.click("[data-an-tur]"); page.wait_for_timeout(500)

    # ---- 3. seviye
    t = page.inner_text(".bz-soru"); q = coz(t)
    ok("3. seviye ilk soru kahve (hedef 200 g)", q["tip"] == "ref" and q["ref"] == 200, t)
    ok("200 g: etiketler renksiz (notr), başlangıç henüz işaretsiz", page.locator(".bz-dogru .sd-num.bz-num").count() >= 7 and page.locator(".bz-dogru .bz-ref").count() == 0)
    dokun(page, q["v"])
    ok("yanlış başlangıç → 'Başlangıç noktası hedef: 200 gram'", "200 gram" in page.inner_text(".bz-yon"), page.inner_text(".bz-yon"))
    dokun(page, 200); x = 200; s = 1 if q["v"] > 200 else -1
    while x != q["v"]: x += s; dokun(page, x)
    yaz(page, q["v"])   # paketin kendisini yazdı
    ok("paketin kütlesini yazdı → 'konum' teşhisi, 1. satır", "paketin kendi kütlesi" in page.inner_text(".fb") and yanik(page) == [1], page.inner_text(".fb"))
    yaz(page, q["cevap"])
    ok("açıklama: 'Eksik/Fazla olması fark etmez'", "fark etmez" in page.inner_text(".bc-alt"))
    ileri(page)
    gor, konum_test = [], False
    for i in range(1, 8):
        t = page.inner_text(".bz-soru"); q = coz(t); gor.append(q["tip"] + (":saat" if "saat" in t else ":cay" if "Çay" in t else ":kahve" if "Kahve" in t else ":kat" if "kat" in t else ":sondaj"))
        if q["tip"] == "konum" and not konum_test:
            konum_test = True
            ok("konum sorusunda zıplama yok, tuş takımı açık", page.locator(".bz-dogru .sd-hit").count() == 0 and not page.locator(".bc-yaz").is_hidden())
            yaz(page, -q["v"])
            ok("konum: uzaklığı yazdı → 'yeri soruyor', 1. satır", "yeri soruyor" in page.inner_text(".fb") and yanik(page) == [1], page.inner_text(".fb"))
            yaz(page, q["v"])
            ok("konum açıklaması: 'Yer eksi olabilir' ya da 'yüzeyine uzaklığı'", "uzaklı" in page.inner_text(".bc-alt"), page.inner_text(".bc-alt")[:120])
        else: soru_coz(page)
        if i < 7: ileri(page)
    ok("3. seviyede 2 konum + saat + çay", sum(1 for g in gor if g.startswith("konum")) == 2 and any("saat" in g for g in gor) and any("cay" in g for g in gor), str(gor))
    page.click("[data-bc-ileri]"); page.wait_for_timeout(500)
    ok("3. seviye geçildi: beceri tamam", "Bütün seviyeleri geçtin" in page.inner_text(".stage"), page.inner_text(".stage")[:200])
    k = kayit(page)
    ok("tekrar zamanı kuruldu (3 gün)", bool(k.get("tekrar")) and k["tekrar"]["n"] == 0)
    ol = olaylar(page)
    bs = [o for o in ol if o.get("olay") == "beceri-soru" and o.get("bc") == "uzaklik"]
    ok("olaylar: beceri-soru bc=uzaklik, tur alanı, zıplama adımı", len(bs) >= 24 and {"sifir", "sembol", "iki", "ref", "konum"} <= {o.get("tur") for o in bs}
       and any(o.get("olay") == "beceri-adim-sec" and o.get("adim") == "zipla" for o in ol), str(len(bs)))
    ok("olay: beceri-adim kapandi", any(o.get("olay") == "beceri-adim" and o.get("durum") == "kapandi" and o.get("bc") == "uzaklik" for o in ol))
    ok("ilk yanlış adımlar kayıtta (baslangic, zipla, eksi, sayma, konum, yer, iki)", {"baslangic", "zipla", "eksi", "sayma", "konum", "yer", "iki"} <= set(",".join(o.get("hata") or "" for o in bs).split(",")))
    ok("sesli: soru metinleri okunuyor", any("sıfıra kaç birim uzakta" in s for s in page.evaluate("window.__soz")))

    # ---- Robot bağlamı
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')")
    page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Mutlak değer ne?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot sorusu u1k3 bağlamıyla gider", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k3", str(sor_govde[-1:]))

    # ---- Animasyon ve Beceri sayfası, Veli Paneli
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    at = page.inner_text("#content")
    ok("Animasyon ve Beceri sayfasında 'Uzaklığı zıplayarak say' u1k3 sırasında", "Uzaklığı zıplayarak say" in at and at.index("Artı ve eksi") < at.index("Uzaklığı zıplayarak") < at.index("Toplama ve Çıkarma"), at[:400])
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(1000)
    if page.locator("#vkYerel").count(): page.click("#vkYerel"); page.wait_for_timeout(300)
    if page.locator("#pin1").count():
        page.fill("#pin1", "1234")
        if page.locator("#pin2").count(): page.fill("#pin2", "1234")
        page.click("#pinF button"); page.wait_for_timeout(800)
    page.locator("[data-vs='mat1']").first.click(); page.wait_for_timeout(600)
    vt = page.inner_text("body")
    ok("Veli Paneli: Uzaklığı Zıplayarak Say bölümü, seviye adları", "Uzaklığı Zıplayarak Say" in vt and "Başlangıç noktası" in vt, vt[:200])

    # ---- Dar ekran
    m = br.new_context(viewport={"width": 390, "height": 844}); m.add_init_script(SES); m.route("**/fonts.g*/**", lambda r: r.abort())
    m.add_init_script("localStorage.setItem('ela7:mat1:beceri-uzaklik', JSON.stringify({anlat: {1: true, 2: true, 3: true}, sev: {1: {turlar: [{t:1,d:8,n:8,i:8}], gecti: true}, 2: {turlar: [{t:1,d:8,n:8,i:8}], gecti: true}}}))")
    mp = m.new_page(); mp.goto(f"{URL}/mat1/#beceri-uzaklik"); mp.wait_for_timeout(900); mp.click("[data-bsev='3']"); mp.wait_for_timeout(500)
    tasma = mp.evaluate("document.documentElement.scrollWidth - window.innerWidth")
    bw = mp.evaluate("(() => { const r = document.querySelector('.bz-dogru svg').getBoundingClientRect(); return [r.left, r.right]; })()")
    ok("dar ekran: yatay taşma yok, sayı doğrusu ekranda", tasma <= 1 and bw[0] >= 0 and bw[1] <= 391, f"{tasma} {bw}")
    hit = mp.evaluate("(() => { const r = document.querySelector('.bz-dogru .sd-hit rect').getBoundingClientRect(); return r.width; })()")
    ok("dar ekran: dokunma alanı ≥ 28 px", hit >= 28, str(hit))
    m.close()

    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()
import sys
print(f"\n{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
