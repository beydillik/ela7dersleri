"""İzle adımı testi (Playwright; 2. tur, 3 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_izle.py <kod> <konu> [--resim klasör]
Denetler: her bölüm ayrı Öğren adımı; ilk bölüm "İzlemeye başla" ile, sonrakiler Devam'la kendiliğinden başlar; Devam soru cevaplanınca açılır;
yanlış → ipucu, doğru; alt yazı düğmesi; Kuark işaret ediyor ve soru gelince köşesine dönüyor; kavram kartı Kuark sesiyle okunuyor (cümle sarı),
Devam okuma bitince açılıyor; kartta animasyon karesi ve "Animasyonda izle" klibi; kayıt; yeniden açılış.
Ses listesi uyumu: araclar/ses/uret.py'nin çıkardığı cümlelerle sahte bir liste.json verilir; sitenin istediği her cümle listede olmalı
(ela7Ses.eksik boş). Ses dosyaları 404 döner, site tarayıcı sesine (sahte) düşer.
--resim: her bölüm sonunun ve ilk kartın ekran görüntüsü (yazı çakışması, taşma için bak; sahte saatte CSS geçişleri ilerlemez)."""
import json, os, runpy, sys
from playwright.sync_api import sync_playwright
import re as _re
_ROMA = {"I": "Birinci", "II": "İkinci", "III": "Üçüncü", "IV": "Dördüncü", "V": "Beşinci", "VI": "Altıncı", "VII": "Yedinci", "VIII": "Sekizinci",
         "IX": "Dokuzuncu", "X": "Onuncu", "XI": "On birinci", "XII": "On ikinci"}
def sesad(s):   # defter.js mathSay ile aynı: "II. Mehmed" sesli okumada "İkinci Mehmed"
    s = _re.sub(r"%\s*(\d)", r"yüzde \1", s)   # "%100" → "yüzde 100"
    return _re.sub(r"(^|[\s(\"“])(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)\.(?=\s+[A-ZÇĞİÖŞÜ])", lambda m: m.group(1) + _ROMA[m.group(2)], s)

KOD, KONU = sys.argv[1], sys.argv[2]
RESIM = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
V = json.load(open(os.path.join(KOK, "public", KOD, "izle", KONU + ".json"), encoding="utf-8"))
D = json.load(open(os.path.join(KOK, "public", KOD, "konular", KONU + ".json"), encoding="utf-8"))
SU = runpy.run_path(os.path.join(KOK, "araclar", "ses", "uret.py"), run_name="test")
CFG, GEREKLI = SU["gerekli"](KOD)
KART = SU["gerekli"](KOD, kartlar=True)[1]   # kart cümleleri: 5 Aralık 2026'dan beri tarayıcı sesiyle ("kartlar": "koru" → var olanlar listede kalır)
KORU = (CFG or {}).get("kartlar") == "koru"
LISTE = {"anahtar": SU["anahtar"](CFG), "uzanti": "mp3", "dosyalar": {h: 1 for h in (list(GEREKLI) + (list(KART) if KORU else []))}} if CFG else None
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """
(() => { const v = [{name: 'Microsoft Emel Online (Natural)', lang: 'tr-TR'}];
  window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 40); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true });
  window.SpeechSynthesisUtterance = function (t) { this.text = t; };
})();"""

with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={"width": 1366, "height": 900})
    page = ctx.new_page(); hata = []; mp3 = []
    page.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None)
    page.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)))
    page.route("**/fonts.g*/**", lambda r: r.abort())
    page.route("**/ortak/bulut.js", lambda r: r.fulfill(body="", content_type="text/javascript"))
    if LISTE:
        page.route(f"**/{KOD}/ses/liste.json", lambda r: r.fulfill(body=json.dumps(LISTE), content_type="application/json"))
        page.route(f"**/{KOD}/ses/*.mp3", lambda r: (mp3.append(r.request.url), r.fulfill(status=404, body="")))
    page.add_init_script(SES + "localStorage.setItem('ela7:ayar', JSON.stringify({mod:'ozel', gorunum:'detayli', sikBekle:true, oyunKilit:true, ogrenKilit:true, hataDur:true, kartBekle:true, tamamEsik:75}));")
    # Konunun önünde beceri yoksa Öğren "Hazır mısın?" ile başlar (ör. mat1 u2k2); bu test İzle'yi sınar: hazırlığı olmayan konu dosyası verilir
    _kd = json.load(open(f"public/{KOD}/konular/{KONU}.json", encoding="utf-8")); _kd.pop("hazirlik", None)
    page.route(f"**/{KOD}/konular/{KONU}.json", lambda r: r.fulfill(body=json.dumps(_kd, ensure_ascii=False), content_type="application/json"))
    page.clock.install()
    page.goto(f"http://localhost:8765/{KOD}/#{KONU}"); page.wait_for_selector("#panel .stage")
    page.click("[data-tab=ogren]"); page.clock.run_for(500)
    page.evaluate("document.querySelectorAll('.koc').forEach(x => x.remove())")
    page.wait_for_selector(".iz-baslat")
    n = len(V["bolumler"])
    toplam = int(page.inner_text("#pgTxt").split("/")[1])
    ok(f"Öğren: {n} İzle adımı + kartlar (adım sayısı {toplam})", D.get("izle") == n and page.inner_text("#pgTxt").startswith("Adım 1 /"))
    ok("Öğren İzle adımıyla başlıyor, Devam kapalı", page.is_visible(".iz-stage") and page.is_disabled("[data-next]"))
    ok("Alt yazı düğmesi var, 'Yazıyla izle' yok", page.is_visible("[data-iz=alt]") and "Yazıyla" not in page.inner_text(".iz-stage"))
    if RESIM: os.makedirs(RESIM, exist_ok=True); page.locator(".iz-stage").screenshot(path=f"{RESIM}/{KONU}-0.png")
    page.click(".iz-baslat")
    isaret_gordu = False
    for i, bol in enumerate(V["bolumler"]):
        ok(f"Bölüm {i + 1}: kicker ve bölüm adı", f"Bölüm {i + 1} / {n}" in page.text_content(".iz-stage .kicker"))
        if i > 0: ok(f"Bölüm {i + 1}: Devam'la kendiliğinden başladı (Başlat düğmesi yok)", not page.query_selector(".iz-baslat"))
        if i == 1:
            page.click("[data-iz=alt]"); page.clock.run_for(600)
            ok("Alt yazı açılınca anlatım görünüyor", page.is_visible(".iz-altyazi") and len(page.inner_text(".iz-altyazi")) > 5)
            page.click("[data-iz=alt]")
        for _ in range(400):
            page.clock.run_for(500)
            if page.evaluate("!!document.querySelector('.iz-robot.isaret')"): isaret_gordu = True
            if page.is_visible(".iz-soru:not([hidden]) .rd-balon"): break
        ok(f"Bölüm {i + 1} sonunda soru geldi", page.is_visible(".iz-soru:not([hidden])"))
        page.clock.run_for(200)
        ok(f"Bölüm {i + 1}: soru gelince Kuark köşesinde (işaret yok)", not page.query_selector(".iz-robot.isaret"))
        if RESIM:
            page.add_style_tag(content=".iz-sahne * { transition: none !important; }")
            page.locator(".iz-stage").screenshot(path=f"{RESIM}/{KONU}-{i + 1}.png")
        q = bol["sor"]
        if "hedef" in q:
            yanlis = next(x for x in page.locator(".iz-sahne svg [data-tik]").evaluate_all("e => e.map(x => x.id)") if x != q["hedef"])
            page.locator(f".iz-sahne svg #{yanlis}").dispatch_event("click")
            ok(f"Bölüm {i + 1}: yanlışta ipucu", "Hayır, bu değil" in page.inner_text(".iz-geri"))
            page.locator(f".iz-sahne svg #{q['hedef']}").dispatch_event("click")
        else:
            page.click(f"[data-izs='{1 - q['dogru']}']")
            ok(f"Bölüm {i + 1}: yanlışta ipucu", "Hayır, bu değil" in page.inner_text(".iz-geri"))
            page.click(f"[data-izs='{q['dogru']}']")
        ok(f"Bölüm {i + 1}: doğru cevap kabul, Devam açık", "✓" in page.inner_text(".iz-geri") and not page.is_disabled("[data-next]"))
        if i < n - 1:
            ok(f"Bölüm {i + 1}: 'Sonraki bölüm' düğmesi yok (tek düğme Devam)", not page.query_selector("[data-iz=sonraki]") and not page.query_selector(".iz-nokta"))
            page.click("[data-next]"); page.clock.run_for(400)
    ok("Kuark anlatırken işaret etti", isaret_gordu)
    ok("Anlatım cümleleri okundu", len(page.evaluate("window.__soz")) >= sum(len(x["adimlar"]) for x in V["bolumler"]))
    kay = page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result.filter(x => x.olay === 'izle' || x.olay === 'izle-bitti').map(x => x.olay + ':' + (x.sonuc ?? ''))); }; })""")
    ok("Kayıt: her bölüm için izle olayı + izle-bitti", kay.count("izle-bitti:") == 1 and len([k for k in kay if k.startswith("izle:")]) == n, str(kay))
    ok("Son bölümde düğme 'Kavram kartlarına geç'", "Kavram kartlarına geç" in page.inner_text("[data-next]"))
    # ---------- kavram kartı
    soz0 = len(page.evaluate("window.__soz"))
    page.click("[data-next]"); page.clock.run_for(300)
    ok("Devam → ilk kavram kartı (İzle'li kart)", page.is_visible(".iz-kart .info-grid"))
    ok("Kart okunurken Devam kilitli ve cümle sarı", page.locator("[data-next]").get_attribute("aria-disabled") == "true" and page.query_selector(".iz-kart [data-okc].okunuyor") is not None)
    page.locator("[data-next]").dispatch_event("click"); page.clock.run_for(100)   # aria-disabled: gerçek tıklama bekler
    ok("Erken dokunuşta not çıkıyor, kart değişmiyor", page.is_visible(".iz-kart-not") and page.is_visible(".iz-kart"))
    for _ in range(60):
        page.clock.run_for(500)
        if page.locator("[data-next]").get_attribute("aria-disabled") != "true": break
    k0 = D["kavramlar"][0]
    soz = page.evaluate("window.__soz")[soz0:]
    ok("Kart Kuark sesiyle okundu (ad + akılda kalsın)", any(sesad(k0["ad"]) in x for x in soz) and any("Akılda kalsın" in x for x in soz), str(soz[:3]))
    ok("Okuma bitince Devam açıldı, sarı kalmadı", page.locator("[data-next]").get_attribute("aria-disabled") != "true" and not page.query_selector(".iz-kart [data-okc].okunuyor"))
    page.clock.run_for(300)
    ok("Kartta animasyon karesi (sahne + Kuark) ve 'Animasyonda izle'", page.query_selector("#izKare .iz-sahne svg[viewBox='0 0 400 300']") is not None and page.is_visible("[data-iz-klip]"))
    if RESIM: page.locator(".iz-kart").screenshot(path=f"{RESIM}/{KONU}-kart1.png")
    page.click("[data-iz-klip]"); page.clock.run_for(300)
    ok("Klip oynuyor (kartın içinde)", page.query_selector("#izKare .iz-klip") is not None)
    for _ in range(120):
        page.clock.run_for(500)
        if page.is_disabled("#izKare [data-iz=dur]"): break
    ok("Klip bitti, soru sorulmadı, 'Kareye dön' var", page.is_visible("[data-iz-kare]") and not page.query_selector("#izKare .iz-soru"))
    page.click("[data-iz-kare]"); page.clock.run_for(200)
    ok("Kareye dönüldü", page.is_visible("[data-iz-klip]"))
    if LISTE and not D.get("sesHazir"):
        print("   (bilgi) konu sesHazir değil: ses üretilmez, tarayıcı sesi kullanılır; ses listesi denetimi atlandı")
    elif LISTE:
        eksik = [e for e in page.evaluate("[...window.ela7Ses.eksik]") if e not in set(KART.values())]   # kartlar tarayıcı sesiyle: eksik sayılmaz
        ok(f"Ses listesi uyumu: sitenin istediği her cümle üreticinin listesinde ({len(GEREKLI)} cümle)", not eksik, " | ".join(eksik[:3]))
        ok("Ses dosyası istendi (yoksa tarayıcı sesine düştü)", len(mp3) > 0)
    # ---------- yeniden açılış
    page.reload(); page.wait_for_selector("#panel .stage"); page.click("[data-tab=ogren]"); page.clock.run_for(300)
    page.evaluate("document.querySelectorAll('.koc').forEach(x => x.remove())")
    ok("Yeniden açınca kart kilitli değil (bir kez okundu), kendiliğinden okumuyor", page.is_visible(".iz-kart") and page.locator("[data-next]").get_attribute("aria-disabled") != "true")
    page.click("[data-prev]"); page.clock.run_for(300)
    ok("Geri → son İzle bölümü: Devam hemen açık, 'Bölümü tekrar izle'", page.is_visible(".iz-stage") and not page.is_disabled("[data-next]") and "tekrar izle" in page.inner_text(".iz-baslat"))
    ok("Konsol hatası yok", not hata, " | ".join(hata[:3]))
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti")
sys.exit(0 if all(SONUC) else 1)
