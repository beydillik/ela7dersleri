"""Konu → 🎬 Hızlı Tekrar ve 🎬 Animasyonlar testi (Playwright; 4 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_hizli.py <kod> <konu> [<izlesiz konu>] [<animasyonsuz ders>]   (ör. fen1 u3k10 u1k1 tr1)
Denetler: başlıkta Animasyonlar düğmesi ve liste; listeden konu → Hızlı Tekrar sekmesi; başlamadan oynamıyor; önce bölümün bütün adımları
(1,15 kat) sonra soru; iki yanlışta doğrusu gösterilir, bölüm baştan oynamaz; bölüm seçimi; bitiş sayımı; izle-tekrar (hizli: true),
hizli-basla, hizli-bitti kayıtları; İzle ilerlemesi (izle:<konu>) ve Öğren yazılmaz; sekme hatırlanmaz; #<konu>/hizli bağlantısı;
İzle'siz konuda sekme yok; animasyonsuz derste düğme yok; konsol hatası yok."""
import json, os, sys
from playwright.sync_api import sync_playwright
import re as _re
_ROMA = {"I": "Birinci", "II": "İkinci", "III": "Üçüncü", "IV": "Dördüncü", "V": "Beşinci", "VI": "Altıncı", "VII": "Yedinci", "VIII": "Sekizinci",
         "IX": "Dokuzuncu", "X": "Onuncu", "XI": "On birinci", "XII": "On ikinci"}
def sesad(s):   # defter.js mathSay ile aynı: "II. Mehmed" sesli okumada "İkinci Mehmed"
    s = _re.sub(r"(^|[\s(\"“])(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)\.(?=\s+[A-ZÇĞİÖŞÜ])", lambda m: m.group(1) + _ROMA[m.group(2)], s)
    s = _re.sub(r"(?<![A-Za-z])mL(?![A-Za-z])", "mililitre", s)   # birimler (17 Aralık 2026)
    # işaretli sayılar (Matematik İzle sorularında): mathSay'in işaret kuralları
    s = _re.sub(r"(^|[\s(=:,;])[-−](\d)", r"\1eksi \2", s); s = _re.sub(r"(^|[\s(=:,;])\+(\d)", r"\1artı \2", s)
    s = _re.sub(r"\s=\s", " eşittir ", s); s = _re.sub(r"(\d)\s[-−]\s", r"\1 eksi ", s); return _re.sub(r"(\d|\))\s\+\s", r"\1 artı ", s)

KOD, KONU = sys.argv[1], sys.argv[2]
IZSIZ = sys.argv[3] if len(sys.argv) > 3 else None
DERS2 = sys.argv[4] if len(sys.argv) > 4 else None
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
V = json.load(open(os.path.join(KOK, "public", KOD, "izle", KONU + ".json"), encoding="utf-8"))
BL = V["bolumler"]; N = len(BL)
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Emel Online (Natural)', lang: 'tr-TR'}]; window.__soz = []; window.__hiz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); window.__hiz.push(u.rate); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

def cevapla(page, b, dogru=True):
    q = b["sor"]
    if q.get("hedef"):
        if dogru: page.locator(f".iz-sahne svg #{q['hedef']}").dispatch_event("click")
        else:
            y = page.evaluate(f"[...document.querySelectorAll('.iz-sahne svg [data-tik]')].map(e => e.id).filter(i => i !== '{q['hedef']}')[0]")
            page.locator(f".iz-sahne svg #{y}").dispatch_event("click")
    else:
        i = q["dogru"] if dogru else (q["dogru"] + 1) % len(q["secenekler"])
        page.click(f"[data-izs='{i}']")

def kayitlar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll();
      t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={"width": 1366, "height": 900}); page = ctx.new_page(); hata = []
    page.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None)
    page.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)))
    page.route("**/fonts.g*/**", lambda r: r.abort())
    page.route("**/ortak/bulut.js", lambda r: r.fulfill(body="", content_type="text/javascript"))
    page.route(f"**/{KOD}/ses/*", lambda r: r.fulfill(status=404, body=""))
    page.add_init_script(SES + "try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({gorunum: 'detayli'})) } catch (e) {}")   # 2. dönem dersleri Hızlı açılır (gorunum: hizli); bu test Detaylı'nın sekmesine bakar
    page.goto(f"http://localhost:8765/{KOD}/#{KONU}"); page.wait_for_selector("#panel")
    ok("Başlıkta 🎬 Animasyonlar düğmesi", page.is_visible(".head-actions a[href='#animasyon']"))
    ok("Konuda 🎬 Hızlı Tekrar sekmesi var, açılışta seçili değil", page.is_visible("[data-tab=hizli]") and page.get_attribute("[data-tab=hizli]", "aria-selected") != "true")
    page.click(".head-actions a[href='#animasyon']"); page.wait_for_selector(".anim-satir")
    satir = page.eval_on_selector_all(".anim-satir", "e => e.map(x => x.dataset.anim)")
    ok(f"Animasyonlar listesi ({len(satir)} konu) {KONU}'yu içeriyor", KONU in satir)
    page.click(f".anim-satir[data-anim='{KONU}']"); page.wait_for_selector("[data-hkgit]")
    ok("Listeden konu → ⚡ Hızlı görünüm (24 Aralık 2026)", page.is_visible("#hkBox .iz-sahne") and page.locator(".tab").count() == 0)
    page.goto("about:blank"); page.goto(f"http://localhost:8765/{KOD}/#{KONU}"); page.wait_for_selector("[data-tab=hizli]")
    page.evaluate("window.__soz = []; window.__hiz = []"); page.click("[data-tab=hizli]"); page.wait_for_selector(".hzt-sec")
    page.wait_for_timeout(400)
    ok("Başlamadan oynamıyor (adım cümlesi yok)", not any(sesad(a["s"]) in page.evaluate("window.__soz") for a in BL[0]["adimlar"]))
    ok(f"Bölüm seçimi: {N} bölüm düğmesi + Hepsini izle", page.locator("[data-hz-bas]").count() == N + 1)
    page.click("[data-hz-bas='0']"); page.wait_for_selector(".iz-soru:not([hidden])", timeout=90000)
    page.wait_for_timeout(400)   # tarayıcı sesi 150 ms sonra başlar (sesBaslat)
    soz = page.evaluate("window.__soz")
    ok("Bölüm 1: önce bütün adımlar oynadı, sonra soru", all(sesad(a["s"]) in soz for a in BL[0]["adimlar"]) and soz[-1] == sesad(BL[0]["sor"]["soru"]), str(soz[-1:]) + " ≠ " + sesad(BL[0]["sor"]["soru"]))
    hz = page.evaluate("window.__hiz")
    ok("Hız 1,15 kat", all(abs(h - 1.1 * 1.15) < 1e-6 for h in hz[:len(BL[0]["adimlar"])]), str(hz[:3]))
    cevapla(page, BL[0]); page.wait_for_selector("#hztDevam:not([hidden])", timeout=10000)
    ok("Doğru → 'Sonraki bölüm'", page.inner_text("#hztDevam") == "Sonraki bölüm")
    page.click("#hztDevam"); page.wait_for_selector(".iz-soru:not([hidden])", timeout=90000)
    page.evaluate("window.__soz = []")
    cevapla(page, BL[1], False); page.wait_for_timeout(300)
    ok("İlk yanlışta ipucu", BL[1]["sor"]["ipucu"][:20] in page.inner_text(".iz-geri"))
    cevapla(page, BL[1], False); page.wait_for_selector("#hztDevam:not([hidden])", timeout=10000)
    page.wait_for_timeout(800)
    soz = page.evaluate("window.__soz")
    ok("İki yanlış → doğrusu gösterildi, bölüm baştan oynamadı", "Doğrusu" in page.inner_text(".iz-geri") and not any(sesad(a["s"]) in soz for a in BL[1]["adimlar"]))
    page.click("#hztDevam")
    for i in range(2, N):
        page.wait_for_selector(".iz-soru:not([hidden])", timeout=90000); cevapla(page, BL[i])
        page.wait_for_selector("#hztDevam:not([hidden])", timeout=10000); page.click("#hztDevam")
    page.wait_for_selector("#hztDevam:not([hidden])", timeout=10000)
    son = page.inner_text("#hztGeri")
    ok(f"Bitiş: {N} sorunun {N - 1} tanesi ilk seferde", f"{N} sorunun {N - 1}" in son, son[:80])
    k = kayitlar(page)
    it = [o for o in k if o["olay"] == "izle-tekrar" and o.get("hizli")]
    ok(f"izle-tekrar (hizli) kaydı {len(it)} = {N}, sonuçlar", len(it) == N and [o["sonuc"] for o in it] == [1, 0] + [1] * (N - 2), str([o.get("sonuc") for o in it]))
    ok("hizli-basla ve hizli-bitti kaydı", any(o["olay"] == "hizli-basla" for o in k) and any(o["olay"] == "hizli-bitti" and o["ilk"] == N - 1 for o in k))
    ok("bolum alanı 'hizli'", all(o.get("bolum") == "hizli" for o in it))
    ok("İzle ilerlemesi ve Öğren yazılmadı", page.evaluate(f"localStorage.getItem('ela7:{KOD}:izle:{KONU}') === null && localStorage.getItem('ela7:{KOD}:ogren-bitti:{KONU}') === null"))
    ok("İzle kaydı (Öğren) yazılmadı", not any(o["olay"] == "izle" for o in k))
    page.click("#hztDevam"); page.wait_for_selector(".hzt-sec")
    ok("'Baştan izle' başlangıç ekranına döndü", page.is_visible("[data-hz-bas='0']"))
    page.click(f"[data-hz-bas='{N - 1}']"); page.wait_for_selector("#hztBas")
    page.wait_for_timeout(200)
    ok("Bölüm seçimi: son bölümden başladı", f"Bölüm {N} / {N}" in page.inner_text("#hztBas"))
    # sekme hatırlanmaz
    page.goto(f"http://localhost:8765/{KOD}/#u0k0"); page.goto(f"http://localhost:8765/{KOD}/#{KONU}"); page.wait_for_selector("[data-tab=hizli]")
    page.wait_for_timeout(300)
    ok("Konu yeniden açılınca Hızlı Tekrar'da açılmıyor", page.get_attribute("[data-tab=hizli]", "aria-selected") != "true")
    page.goto("about:blank"); page.goto(f"http://localhost:8765/{KOD}/#{KONU}/hizli"); page.wait_for_selector("[data-hkgit]")   # aynı belgede hash değişimi + reload yarışırdı
    ok("#konu/hizli bağlantısı ⚡ Hızlı görünümü açıyor", page.get_attribute("#yan [data-gor=hizli]", "aria-pressed") == "true")
    page.click("#botFab") if page.is_visible("#botFab") else None
    if IZSIZ:
        page.goto(f"http://localhost:8765/{KOD}/#{IZSIZ}"); page.reload(); page.wait_for_selector("[data-tab=ogren]")
        ok(f"İzle'siz konuda ({IZSIZ}) sekme yok", page.locator("[data-tab=hizli]").count() == 0)
    if DERS2:
        page.goto(f"http://localhost:8765/{DERS2}/"); page.wait_for_selector("#panel")
        ok(f"Animasyonsuz derste ({DERS2}) Animasyonlar düğmesi yok", page.locator(".head-actions a[href='#animasyon']").count() == 0)
    ok("Konsol hatası yok", not hata, str(hata[:3]))
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
