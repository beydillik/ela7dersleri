"""Ara Durak → Hatırla ve İzle testi (Playwright; 3 Aralık 2026). Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_izle_tekrar.py <kod> <durak>   (ör. fen1 u3t1)
Denetler: İzle'li konusu olan durakta sekme var ve varsayılan açılış; her bölümde önce özet (yalnız özet adımları okunur), sonra soru
(4 Aralık 2026); ilk bölüm doğru → sonraki bölüm; ikinci bölüm iki yanlış → bölüm baştan oynar, soru yeniden sorulur;
tekrar hızı (1,15 kat); bitişte sayım ve Hatırla'ya geçiş; izle-tekrar kaydı; ilerleme (izle:<konu>) yazılmaz; konsol hatası yok."""
import json, os, sys
from playwright.sync_api import sync_playwright
import re as _re
_ROMA = {"I": "Birinci", "II": "İkinci", "III": "Üçüncü", "IV": "Dördüncü", "V": "Beşinci", "VI": "Altıncı", "VII": "Yedinci", "VIII": "Sekizinci",
         "IX": "Dokuzuncu", "X": "Onuncu", "XI": "On birinci", "XII": "On ikinci"}
def sesad(s):   # defter.js mathSay ile aynı: "II. Mehmed" sesli okumada "İkinci Mehmed"
    return _re.sub(r"(^|[\s(\"“])(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)\.(?=\s+[A-ZÇĞİÖŞÜ])", lambda m: m.group(1) + _ROMA[m.group(2)], s)

KOD, DURAK = sys.argv[1], sys.argv[2]
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
D = json.load(open(os.path.join(KOK, "public", KOD, "konular", DURAK + ".json"), encoding="utf-8"))
BL = []
for id_ in D["kapsar"]:
    k = json.load(open(os.path.join(KOK, "public", KOD, "konular", id_ + ".json"), encoding="utf-8"))
    if not k.get("izle"): continue
    V = json.load(open(os.path.join(KOK, "public", KOD, "izle", id_ + ".json"), encoding="utf-8"))
    BL += [(id_, i, b) for i, b in enumerate(V["bolumler"])]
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
        if dogru:   # gerçek dokunuş: organın ortasına (üstteki şekiller dokunuşu yutmamalı)
            nk = page.evaluate("""h => { const r = document.querySelector('.iz-sahne svg #' + h).getBoundingClientRect();
              for (let i = 1; i < 12; i++) for (let j = 1; j < 12; j++) { const x = r.x + r.width * i / 12, y = r.y + r.height * j / 12, e = document.elementFromPoint(x, y);
                if (e && e.closest('[data-tik]') && e.closest('[data-tik]').id === h) return [x, y]; } return null; }""", q["hedef"])
            ok(f"{q['hedef']}: organın üstünde dokunulabilir nokta var", nk); page.mouse.click(*nk)
        else:
            yanlis = page.evaluate(f"[...document.querySelectorAll('.iz-sahne svg [data-tik]')].map(e => e.id).filter(i => i !== '{q['hedef']}')[0]")
            page.locator(f".iz-sahne svg #{yanlis}").dispatch_event("click")
    else:
        i = q["dogru"] if dogru else (q["dogru"] + 1) % len(q["secenekler"])
        page.click(f"[data-izs='{i}']")

with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={"width": 1366, "height": 900}); page = ctx.new_page(); hata = []
    page.on("console", lambda m: hata.append(m.text) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None)
    page.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)))
    page.route("**/fonts.g*/**", lambda r: r.abort())
    page.route("**/ortak/bulut.js", lambda r: r.fulfill(body="", content_type="text/javascript"))
    page.route(f"**/{KOD}/ses/*", lambda r: r.fulfill(status=404, body=""))
    page.add_init_script(SES)
    page.goto(f"http://localhost:8765/{KOD}/#{DURAK}"); page.wait_for_selector("#panel")
    ok("Hatırla ve İzle sekmesi var ve varsayılan açık", page.is_visible("[data-tab=izle]") and page.get_attribute("[data-tab=izle]", "aria-selected") == "true")
    page.wait_for_selector(".iz-soru:not([hidden])", timeout=60000)
    soz = page.evaluate("window.__soz"); oz = BL[0][2].get("ozet")
    oynanan = [i for i, a in enumerate(BL[0][2]["adimlar"]) if any(sesad(a["s"]) == s for s in soz)]
    ok(f"Bölüm 1: soru gelmeden önce yalnız özet adımları okundu {oynanan}", oz and oynanan == oz, f"beklenen {oz}")
    ok("Bölüm 1: sekmede 'Özet' yazıyor", "Özet" in page.inner_text("#iztBas"))
    hz = page.evaluate("window.__hiz")
    ok("Tekrar hızı 1,15 kat", all(abs(h - 1.1 * 1.15) < 1e-6 for h in hz), str(hz[-3:]))
    cevapla(page, BL[0][2]); page.wait_for_selector("#iztDevam:not([hidden])", timeout=20000)
    ok("Bölüm 1 doğru → bölüm baştan oynamadı", "Baştan" not in page.inner_text("#iztBas"))
    page.evaluate("window.__soz = []")
    page.click("#iztDevam"); page.wait_for_selector(".iz-soru:not([hidden])", timeout=60000)
    oz2 = BL[1][2].get("ozet"); soz = page.evaluate("window.__soz")
    ok("Bölüm 2: önce özet, sonra soru", oz2 and [i for i, a in enumerate(BL[1][2]["adimlar"]) if any(sesad(a["s"]) == s for s in soz)] == oz2)
    page.evaluate("window.__soz = []")
    cevapla(page, BL[1][2], False); page.wait_for_timeout(300); cevapla(page, BL[1][2], False)
    page.wait_for_selector(".iz-soru:not([hidden])", state="detached", timeout=10000)
    page.wait_for_selector(".iz-soru:not([hidden])", timeout=90000)
    soz = page.evaluate("window.__soz")
    ok("Bölüm 2 iki yanlış → bölümün bütün adımları oynadı, soru yeniden geldi", all(any(sesad(a["s"]) == s for s in soz) for a in BL[1][2]["adimlar"]))
    cevapla(page, BL[1][2]); page.wait_for_selector("#iztDevam:not([hidden])", timeout=20000); page.click("#iztDevam")
    for id_, i, bl in BL[2:]:
        page.wait_for_selector(".iz-soru:not([hidden])", timeout=90000); cevapla(page, bl)
        try: page.wait_for_selector("#iztDevam:not([hidden])", timeout=60000)
        except Exception:
            print("TAKILDI", repr([id_, i, page.inner_text("#iztBas"), page.inner_text("#iztGeri")[:100], page.evaluate("window.__soz.slice(-3)"), page.inner_text(".iz-soru")[:200] if page.query_selector(".iz-soru") else None])); raise
        page.click("#iztDevam")
    page.wait_for_selector("#iztDevam:not([hidden])", timeout=10000)
    son = page.inner_text("#iztGeri")
    ok(f"Bitiş: {len(BL)} bölümün {len(BL) - 1} tanesi ilk seferde", f"{len(BL)} bölümün {len(BL) - 1}" in son, son[:80])
    page.click("#iztDevam"); page.wait_for_timeout(300)
    ok("Hatırla'ya geçti", page.get_attribute("[data-tab=hatirla]", "aria-selected") == "true")
    kayit = page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const t = q.result.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result.filter(o => o.olay === 'izle-tekrar')); }; q.onerror = () => r([]); })""")
    ok(f"izle-tekrar kaydı ({len(kayit)})", len(kayit) == len(BL) and kayit[1]["tam"] is True and kayit[1]["sonuc"] == 0 and kayit[1]["sonra"] == 1 and kayit[0]["sonuc"] == 1, json.dumps(kayit[:2], ensure_ascii=False)[:200])
    ilerleme = page.evaluate(f"Object.keys(localStorage).filter(k => /:izle:/.test(k))")
    ok("Konunun İzle ilerlemesi yazılmadı", not ilerleme, str(ilerleme))
    ok("Konsol hatası yok", not hata, " | ".join(hata[:3]))
    b.close()
print(f"{sum(SONUC)}/{len(SONUC)} geçti")
