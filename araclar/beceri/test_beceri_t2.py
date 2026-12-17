"""Matematik — 2. tema becerileri testi: "Önden bak, kareleri say" (u2k1'in önünde, #beceri-gorunum) ve "Üç çift yüz" (u2k3'ün önünde, #beceri-yuzey),
"Katman katman" (u2k4'ün önünde, #beceri-hacim; 17 Aralık 2026), "Birim basamakları" (u2k6'nın önünde, #beceri-basamak; 17 Aralık 2026).
Playwright; 10 Aralık 2026. Önce: cd public && python3 -m http.server 8765 &   Kullanım: python3 araclar/beceri/test_beceri_t2.py [--resim /tmp/t2]
Üretici denetimi: dört beceri × 4 seviye × 300 tur (8 soru, tekrarsız; cevap küp koordinatlarından / kenarlardan yeniden hesaplanır; görünüm seçeneklerinde
tek doğru ve üç farklı çizim; adım şıkları tek doğru; teşhisler: saklı küpü saydı → sakli, toplamı 2 ile çarpmadı → iki, hacim → hacim, kenar topladı → topla).
Arayüz: menüde konunun hemen önünde, kart, seviyeye ilk girişte animasyon (izle), tur (adımlar + cevap), seçenekli görünüm sorusu, tur sonu, ekran görüntüsü."""
import json, sys
from playwright.sync_api import sync_playwright

URL = "http://localhost:8765"
RESIM = sys.argv[sys.argv.index("--resim") + 1] if "--resim" in sys.argv else None
SONUC = []
def ok(ad, k, ek=""):
    SONUC.append(bool(k)); print(("✓ " if k else "✗ ") + ad + (f"  [{ek}]" if ek and not k else ""))

SES = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}]; window.__soz = [];
  const ss = { getVoices: () => v, speak(u) { window.__soz.push(u.text); setTimeout(() => u.onstart && u.onstart(), 5); setTimeout(() => u.onend && u.onend(), 30); },
    cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })();"""

SRC = open("public/ortak/defter.js", encoding="utf-8").read()
SRC = SRC.replace("const st = { i: 0, sonuc: [], t0: simdi() };", "const st = { i: 0, sonuc: [], t0: simdi() }; window.__liste = liste; window.__st = st;")
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();',
  '  window.__I = { grTurUret, yzTurUret, hcTurUret, brTurUret, mathSay, kpGor, kpTop, kpKupler };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const I = window.__I, H = [], tur = {}, tes = {};
  const T = (k, h) => { tes[k] = tes[k] || {}; tes[k][h] = (tes[k][h] || 0) + 1; };
  const yap = k => { const m = k.match(/:([\d/]+)$/); return m ? m[1].split("/").map(r => r.split("").map(Number)) : null; };
  for (const [ad, f] of [["g", I.grTurUret], ["y", I.yzTurUret], ["h", I.hcTurUret], ["b", I.brTurUret]]) for (const no of [1, 2, 3, 4]) for (let t = 0; t < 300; t++) {
    const L = f(no, { son: [] }); const key = ad + no;
    if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(key + " soru sayısı/tekrar");
    tur[key] = tur[key] || {}; L.forEach(q => tur[key][q.tur] = (tur[key][q.tur] || 0) + 1);
    for (const q of L) {
      if (!q.ses || /<|\[\[/.test(q.ses)) H.push("ses " + q.k);
      (q.adimlar || []).forEach((a, i) => { if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length) H.push(`adım şık ${q.k} ${a.ad}`);
        if (!a.s.includes(`<b>${i + 1}. adım:</b>`)) H.push("adım no " + q.k); if (!a.satir || a.satir > 5) H.push("satır " + q.k); if (!a.ipucu || !a.sonra) H.push("ipucu/sonra " + q.k); });
      if (q.secim) {
        if (q.secim.length !== 3 || new Set(q.secim.map(x => x[0])).size !== 3 || !q.secim.some(x => x[1] === q.cevap)) H.push("seçim " + q.k);
        q.secim.filter(x => x[1] !== q.cevap).forEach(x => { const h = q.hata(x[1]); if (!h.h || !h.m || /<|\[\[/.test(h.m)) H.push("seçim teşhis " + q.k); });
      } else {
        if (ad !== "b" && (typeof q.cevap !== "number" || q.cevap < 0 || q.cevap > 999)) H.push("cevap aralık " + q.k);
        const h = q.hata(q.cevap + 7); if (!h.h || !h.m || h.satir > 5 || /<|\[\[/.test(h.m)) H.push("teşhis " + q.k);
      }
      const sn = q.son(1, null); if (!sn.html) H.push("son " + q.k);
      // cevabı yeniden hesapla
      const Y = ad === "g" ? yap(q.k) : null;
      if (Y && !q.secim) {
        const y = { I: Y[0].length, J: Y.length, h: Y }, top = I.kpTop(y);
        const V = q.tur === "onsay" ? I.kpGor(y, "on").length : q.tur === "ustsay" ? I.kpGor(y, "ust").length : q.tur === "sagsay" ? I.kpGor(y, "sag").length : q.tur === "kupsay" ? top : q.tur === "sakli" ? top - I.kpGor(y, "on").length : null;
        if (V !== q.cevap) H.push("görünüm cevabı " + q.k + " " + V + "≠" + q.cevap);
        if (q.tur === "sakli" && q.cevap < 1) H.push("saklı yok " + q.k);
        if (top !== q.cevap && (q.tur === "onsay" || q.tur === "kupsay" || q.tur === "sakli")) T(q.tur + " toplamı yazdı", q.hata(top).h);
      }
      if (ad === "b") {   // birimler bağımsız tablodan (mm³ cinsinden) yeniden hesaplanır
        const U = { "m³": 1e9, "dm³": 1e6, "cm³": 1e3, "mm³": 1, "L": 1e6, "dL": 1e5, "cL": 1e4, "mL": 1e3 }, m = q.ses.match(/^([\d,]+) (\S+) kaç (\S+)\?$/);
        if (!m) { H.push("soru biçimi " + q.ses); continue; }
        const v = +m[1].replace(",", "."), k = U[m[2]] / U[m[3]], V = +(v * k).toPrecision(10), say = x => +x.toPrecision(10);
        if (V !== q.cevap) H.push(`birim cevabı ${q.ses} ${q.cevap} ≠ ${V}`);
        if (!q.secim && (String(V).replace(/\D/g, "").length > q.hane || (!q.virgul && !Number.isInteger(V)))) H.push("tuşla yazılamaz " + q.ses);
        if (q.secim && (q.secim.length !== 3 || new Set(q.secim.map(s => s[1])).size !== 3 || q.secim.filter(s => s[1] === V).length !== 1)) H.push("şık " + q.ses);
        if (no < 4 && !q.html.includes("br-svg")) H.push("çizim yok " + q.ses);
        if (/undefined|NaN|null/.test(q.html + q.son().html + JSON.stringify(q.adimlar))) H.push("metin " + q.ses);
        if (q.tur !== "kopru" && q.tur !== "kopru2") { if (!q.secim) T("ters yön", q.hata(say(v / k)).h); if (!q.secim) T("aynı sayı", q.hata(v).h);
          if (m[2].endsWith("³") && !q.secim) T("hacimde 10", q.hata(say(k > 1 ? v * 10 : v / 10)).h);
          if (m[2].endsWith("L") && (k === 10 || k === .1)) T("sıvıda 1000", q.hata(say(k > 1 ? v * 1000 : v / 1000)).h);
          if (m[2].endsWith("L") && (k === 100 || k === 1000)) T("tek basamak", q.hata(v * 10).h); if (q.secim) T("hacimde tek basamak", q.hata(String(v * 1000)).h); }
        if (q.tur === "kopru") T("köprüde çarptı", q.hata(v * 1000).h); if (q.tur === "kopru2") T("köprü başı", q.hata(v).h); }
      if (ad === "h") { const n = q.k.split(":")[2].split(",").map(Number), [a, b, c] = n, hacim = a * b * c;
        const V = q.tur === "kat" || q.tur === "kenar" ? a * b : q.tur === "eksik" || q.tur === "katsay" ? c : hacim;
        if (V !== q.cevap) H.push("hacim cevabı " + q.k);
        if (q.cevap < 2) H.push("küçük cevap " + q.k);
        if (["priz", "kutu", "hacim"].includes(q.tur)) T("bir katmanı yazdı", q.hata(a * b).h);
        if (q.tur === "hacim") { T("ayrıtları topladı", q.hata(a + b + c).h); if (2 * (a * b + a * c + b * c) !== hacim) T("yüzey alanını yazdı", q.hata(2 * (a * b + a * c + b * c)).h); }
        if (q.tur === "kenar" && a + b - 1 !== V) T("dizili küpleri saydı", q.hata(a + b - 1).h);
        if (q.tur === "eksik" && hacim - a * b !== c && c > 2) T("çıkardı", q.hata(hacim - a * b).h); }
      if (ad === "y") { const m = q.k.match(/:(\d+),(\d+),(\d+)$/), mk = q.k.match(/:kup:(\d+)$/), mp = q.k.match(/:kp:(\d+),(\d+)$/);
        if (m) { const [a, b, c] = m.slice(1).map(Number), S = a * b + a * c + b * c;
          const V = q.tur === "tam" ? 2 * S : q.tur === "kapaksiz" || q.tur === "blok" ? 2 * S - a * b : q.tur === "yan" ? 2 * (a * c + b * c) : q.tur === "yuz" ? { on: a * c, ust: a * b, yan: b * c }[q.k.split(":")[2]] : null;
          if (V !== null && V !== q.cevap) H.push("yüzey cevabı " + q.k);
          if (q.tur === "tam" && !q.k.includes(":kap:")) { T("toplam (2 ile çarpmadı)", q.hata(S).h); T("hacim", q.hata(a * b * c).h); }
          if (q.tur === "yuz") { const [p, r] = q.k.split(":")[2] === "on" ? [a, c] : q.k.split(":")[2] === "ust" ? [a, b] : [b, c]; T("kenarları topladı", q.hata(p + r).h); } }
        if (mk) { const a = +mk[1]; if (q.cevap !== 6 * a * a) H.push("küp " + q.k); T("küp bir yüz", q.hata(a * a).h); }
        if (mp) { const a = +mp[1], b = +mp[2]; if (q.cevap !== 2 * a * a + 4 * a * b) H.push("kare prizma " + q.k); } }
    }
  }
  return { H: [...new Set(H)].slice(0, 25), tur, tes };
}"""

def tus(page, s):
    for ch in (str(s).replace(".", ",") if not isinstance(s, float) or s != int(s) else str(int(s))): page.click(f".kp-k[data-k='{ch}']")

def soru(page): return page.evaluate("(() => { const q = window.__liste[window.__st.i]; return { k: q.k, tur: q.tur, cevap: q.cevap, sec: !!q.secim }; })()")

def adimlar(page):
    for i in range(5):
        page.wait_for_timeout(420)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        b.click()
    page.wait_for_timeout(350)

def cevapla(page, q, yanlis=False):
    if q["sec"]:
        sel = f".bc-son-opts .opt[data-sv='{q['cevap']}']" if not yanlis else f".bc-son-opts .opt:not([data-sv='{q['cevap']}'])"
        page.locator(sel).first.click()
    else:
        tus(page, q["cevap"] + (1 if yanlis else 0)); page.click(".kp-ok")

def tur(page, ad, resim=False):
    turler = []
    for i in range(8):
        page.wait_for_selector("[data-bc-ileri]", state="attached", timeout=8000)
        q = soru(page); turler.append(q["tur"])
        adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        if resim and RESIM and i < 2: page.screenshot(path=f"{RESIM}/{ad}_soru{i}.png", full_page=True)
        if i == 1:
            cevapla(page, q, yanlis=True); page.wait_for_timeout(300)
            ok(f"{ad}: yanlış cevapta ipucu ve kart satırı", page.locator(".fb.hint").count() == 1 and page.locator(".bc-kart li.yanik").count() == 1, page.inner_text(".fb")[:120])
            if not q["sec"]: page.wait_for_timeout(100)
        cevapla(page, q); page.wait_for_timeout(250)
        if resim and RESIM and i == 0: page.screenshot(path=f"{RESIM}/{ad}_geri.png", full_page=True)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(330)
    return turler

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    ctx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    ctx.route("**/api/sor", lambda r: r.fulfill(status=200, content_type="application/json", body='{"cevap":"Tamam."}'))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))

    page.goto(f"{URL}/mat1/#u2k1"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM)
    ok("üretici: 4 beceri × 4 seviye × 300 tur hatasız", not d["H"], "; ".join(d["H"]))
    print("  tür dağılımı:", json.dumps({k: {t: round(n / 300, 2) for t, n in v.items()} for k, v in d["tur"].items()}, ensure_ascii=False))
    te = d["tes"]; baskin = lambda k, h: te.get(k) and te[k].get(h, 0) >= 0.9 * sum(te[k].values())
    ok("teşhis: saklıyı saydı → sakli; 2 ile çarpmadı → iki; hacim → hacim; kenarları topladı → topla; küpte bir yüz → bir",
       baskin("onsay toplamı yazdı", "sakli") and baskin("sakli toplamı yazdı", "ters") and baskin("toplam (2 ile çarpmadı)", "iki") and baskin("hacim", "hacim") and baskin("kenarları topladı", "topla") and baskin("küp bir yüz", "bir"),
       json.dumps(te, ensure_ascii=False))

    ok("hacim teşhisi: bir katman → katman; topladı → topla; yüzey alanı → yuzey; yalnız dizili küpler → bosyer; çıkardı → cikar",
       baskin("bir katmanı yazdı", "katman") and baskin("ayrıtları topladı", "topla") and baskin("yüzey alanını yazdı", "yuzey") and baskin("dizili küpleri saydı", "bosyer") and baskin("çıkardı", "cikar"), json.dumps(te, ensure_ascii=False))

    oku = page.evaluate("l => l.map(window.__I.mathSay)", ["4 m³ kaç dm³?", "2,5 m kaç dm?", "3 L kaç mL?", "cL'den L'ye"])
    ok("sesli okuma: metreküp, desimetreküp, litre, mililitre", oku == ["4 metreküp kaç desimetreküp?", "2,5 metre kaç desimetre?", "3 litre kaç mililitre?", "santilitre'den litre'ye"], str(oku))
    ok("birim teşhisi: ters, ayni, onla, binle, eksikbas, kopru, koprubasi",
       baskin("ters yön", "ters") and baskin("aynı sayı", "ayni") and baskin("hacimde 10", "onla") and baskin("sıvıda 1000", "binle") and baskin("tek basamak", "eksikbas") and baskin("hacimde tek basamak", "eksikbas") and baskin("köprüde çarptı", "kopru") and baskin("köprü başı", "koprubasi"), json.dumps(te, ensure_ascii=False))

    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i1, i3 = (sira.index("u2k1") if "u2k1" in sira else -1), (sira.index("u2k3") if "u2k3" in sira else -1)
    ok("menü: Önden bak u2k1'in, Üç çift yüz u2k3'ün hemen önünde", i1 > 0 and sira[i1 - 1] == "BC-gorunum" and i3 > 0 and sira[i3 - 1] == "BC-yuzey", str(sira[max(0, i1 - 2):i3 + 1]))
    ok("menü: Katman katman u2k4'ün önünde, 'Kapla mı, doldur mu?' u2k5'in arkasında", sira[sira.index("u2k4") - 1] == "BC-hacim" and sira[sira.index("u2k5") + 1] == "DT-kapla", str(sira[-12:]))
    ok("menü: Birim basamakları u2k6'nın önünde", sira[sira.index("u2k6") - 1] == "BC-basamak", str(sira[-12:]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u2k1 Öğren'de Hazır mısın? yok (beceri hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    for ad, baslik, satir in [("gorunum", "Önden Bak, Kareleri Say", 5), ("yuzey", "Üç Çift Yüz", 4), ("hacim", "Katman Katman", 4), ("basamak", "Birim Basamakları", 4)]:
        page.goto(f"{URL}/mat1/#beceri-{ad}"); page.wait_for_timeout(900)
        ok(f"#beceri-{ad}: başlık", baslik in page.inner_text(".konu-head h2"), page.inner_text(".konu-head")[:80])
        ok(f"{ad}: kart {satir} satır, 4 seviye, ▶ Önce izle", page.locator(".panel .bc-kart li").count() == satir and page.locator(".sev-kart").count() == 4 and page.locator("[data-bizle]").count() >= 1)
        if RESIM: page.screenshot(path=f"{RESIM}/{ad}_ana.png", full_page=True)
        page.click("[data-bsev='1']"); page.wait_for_timeout(1500)
        ok(f"{ad}: seviyeye ilk girişte animasyon (izle)", page.locator(".bc-izle").count() == 1 and page.locator(".iz-sahne svg").count() >= 1, page.inner_text("#panel")[:150])
        if RESIM: page.screenshot(path=f"{RESIM}/{ad}_izle.png", full_page=True)
        page.click("[data-bi-atla]"); page.wait_for_timeout(600)
        tl = tur(page, ad, resim=True)
        page.wait_for_timeout(500)
        ok(f"{ad}: 1. seviye turu bitti, sonuç ekranı", "doğru" in page.inner_text("#panel").lower(), page.inner_text("#panel")[:200])
        if RESIM: page.screenshot(path=f"{RESIM}/{ad}_sonu.png", full_page=True)
        k = page.evaluate(f"JSON.parse(localStorage.getItem('ela7:mat1:beceri-{ad}') || '{{}}')")
        ok(f"{ad}: 2. seviye açıldı (7/8 ≥ %75)", ((k.get("sev") or {}).get("1") or {}).get("gecti"), json.dumps(k)[:200])
        # 2.–4. seviyeden birer tur (görsel kontrol)
        for no in (2, 3, 4):
            page.goto(f"{URL}/mat1/#beceri-{ad}"); page.wait_for_timeout(700)
            page.evaluate(f"(() => {{ const k = JSON.parse(localStorage.getItem('ela7:mat1:beceri-{ad}') || '{{}}'); k.sev = k.sev || {{}}; for (const n of [1,2,3]) k.sev[n] = {{...(k.sev[n] || {{}}), gecti: true, turlar: [{{t: Date.now(), d: 8, n: 8, i: 8, h: 0}}]}}; k.anlat = {{1: true, 2: true, 3: true, 4: true}}; localStorage.setItem('ela7:mat1:beceri-{ad}', JSON.stringify(k)); }})()")
            page.reload(); page.wait_for_timeout(900)
            page.click(f"[data-bsev='{no}']"); page.wait_for_timeout(700)
            q = soru(page); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
            if RESIM: page.screenshot(path=f"{RESIM}/{ad}_s{no}.png", full_page=True)
            cevapla(page, q); page.wait_for_timeout(300)
            ok(f"{ad} {no}. seviye: ilk soru ({q['tur']}) doğru sayıldı", page.locator(".fb.ok").count() == 1, page.inner_text(".fb")[:100])
        page.reload(); page.wait_for_timeout(900)
        page.click("[data-banlat='1']"); page.wait_for_timeout(500)
        ok(f"{ad}: Pisi anlatsın açılıyor", page.locator(".bc-anlat").count() == 1 and page.locator(".bc-anlat-gorsel svg").count() >= 1)
    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()
print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
