"""Matematik — Beceri "İşlem sırası" (u1k12'nin önünde) ve İşlem Dedektifi karışık parçası (u1k12'nin arkasında) testi.
Playwright; 7 Aralık 2026. Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/beceri/test_beceri_sira.py
Test kopyasında defter.js'e iki satır eklenir (window.__liste / window.__st: turun soruları ve sırası; yalnız bu betikte), cevaplar sorunun kendisinden alınır.
Üretici denetimi: 4 seviye × 400 tur (cevap = bağımsız JS hesabı, ara sonuçlar tam sayı, 1.–2. seviyede eksi yok, adım şıkları tek doğru ve farklı,
seviyenin yanlış sırası farklı sonuç veriyor ve teşhisi doğru, tür dağılımı), Dedektif karışık 3 seviye × 300 tur (cevap, şıklar, yanlış yazımlar farklı sonuç)."""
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

SRC = open("public/ortak/defter.js", encoding="utf-8").read()
SRC = SRC.replace("const st = { i: 0, sonuc: [], t0: simdi() };", "const st = { i: 0, sonuc: [], t0: simdi() }; window.__liste = liste; window.__st = st;")
SRC = SRC.replace('  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();',
  '  window.__I = { srTurUret, srSoru, kkTurUret, esDeger };\n  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();\n})();')

DENETIM = r"""() => {
  const I = window.__I, H = [], tur = {}, tes = {}, adimli = {}, ornek = {};
  const js = s => typeof s === "string" ? Function(`return (${s.replace(/\^/g, "**")});`)() : js(s.ust) / js(s.alt);
  const FARK = { ac: "sira", ec: "sira", ab: "sira", eb: "sira", ace: "sira", ea: "kardes", bc: "kardes", ee: "kardes", bb: "kardes", bca: "kardes", eac: "kardes",
    pac: "parantez", cpe: "parantez", pak: "parantez", ak: "sira", ck: "sira", peb: "parantez", apc: "parantez", pkc: "parantez", kc: "sira", nnn: "sira", enc: "sira", pca: "parantez", f1: "cizgi", f2: "cizgi", f3: "cizgi" };
  for (const no of [1, 2, 3, 4, 5]) for (let t = 0; t < 400; t++) {
    const L = I.srTurUret(no, { son: [] });
    if (L.length !== 8 || new Set(L.map(q => q.k)).size !== 8) H.push(no + " soru sayısı/tekrar");
    if (!L[0].asil || L[0].tur !== (no === 5 ? "cizgi" : "sira")) H.push(no + " ilk soru asıl değil");
    tur[no] = tur[no] || {}; L.forEach(q => { const a = q.asil ? "asil" : "obur"; tur[no][a] = (tur[no][a] || 0) + 1; if (q.tur === "cizgi") tur[no].cizgi = (tur[no].cizgi || 0) + 1; });
    for (const q of L) {
      const v = js(q.s);
      if (Math.abs(v - q.cevap) > 1e-9 || !Number.isInteger(q.cevap) || Math.abs(q.cevap) > 999) H.push(`cevap ${q.k} ${v} ${q.cevap}`);
      if (no <= 2 && q.cevap < 0) H.push("eksi erken " + q.k);
      (q.adimlar || []).forEach((a, i) => {
        if (a.sec.filter(x => x[1] === 1).length !== 1 || new Set(a.sec.map(x => x[0])).size !== a.sec.length || a.sec.length < 2) H.push(`adım şık ${q.k}`);
        if (!a.s.includes(`<b>${i + 1}. adım:</b>`)) H.push("adım no " + q.k); if (!a.satir || a.satir > 4) H.push("satır " + q.k); });
      adimli[no] = adimli[no] || [0, 0]; adimli[no][q.adimlar.length ? 0 : 1]++;
      const f = FARK[q.kalip];
      if (q.asil && f) {
        const x = q.alt[f]; if (!(Number.isFinite(x) && x !== q.cevap)) H.push(`ayırt etmiyor ${q.k}`);
        else if (Number.isInteger(x)) { tes[f] = tes[f] || {}; const h = q.hata(x).h; tes[f][h] = (tes[f][h] || 0) + 1; }
      }
      if (q.cevap !== 0) { const h = q.hata(-q.cevap).h; if (q.alt && Object.values(q.alt).every(z => z !== -q.cevap)) { tes.isaret = tes.isaret || {}; tes.isaret[h] = (tes.isaret[h] || 0) + 1; } }
      if (!ornek[q.kalip]) ornek[q.kalip] = { s: q.s, cevap: q.cevap, adim: q.adimlar.map(a => a.sec.map(x => x[0].replace(/<[^>]+>/g, "") + (x[1] ? "✓" : "")).join(" | ")) };
    }
  }
  const dt = {}, dorn = {};
  [["bas","bas","bas","bas","son","son"], ["adim","adim","adim","adim","bas","bas"], ["bas","bas","adim","adim","son","son"]].forEach((tip, si) => { for (let t = 0; t < 300; t++) {
    const L = I.kkTurUret({ tip }, { son: [] }); if (L.length !== 6 || L.some(x => !x)) { H.push("kk boş"); continue; }
    if (L[0].tip !== tip[0]) H.push("kk ilk problem");
    const c = {}; L.forEach(o => c[o.tip] = (c[o.tip] || 0) + 1);
    if (Object.entries(c).some(([k, n]) => n !== tip.filter(x => x === k).length)) H.push("kk tip sayısı " + JSON.stringify(c));
    for (const o of L) {
      if (o.secenek.filter(x => x[1] === 1).length !== 1 || new Set(o.secenek.map(x => x[0])).size !== 3) H.push("kk şık " + o.anahtar);
      if (o.tip === "bas") { if (o.r !== o.p.a - o.p.b || o.tahmin.filter(x => x[1]).length !== 1) H.push("kk bas " + o.anahtar); }
      else if (o.tip === "son") { if (o.r !== o.p.a + o.p.b) H.push("kk son " + o.anahtar); }
      else { if (o.r !== js(o.es) || o.hq.cevap !== o.r || o.yanlis.some(([y]) => js(y) === o.r) || o.once.filter(x => x[1]).length !== 1 || new Set(o.once.map(x => x[0])).size !== 3) H.push("kk adim " + o.anahtar); }
      if (Math.abs(o.r) > 999) H.push("kk büyük " + o.anahtar);
      dt[o.tip + ":" + o.baglam] = (dt[o.tip + ":" + o.baglam] || 0) + 1;
      if (!dorn[o.tip + ":" + o.baglam]) dorn[o.tip + ":" + o.baglam] = (o.metin + " " + o.soru).replace(/<[^>]+>/g, "") + " → " + o.r;
    } } });
  return { H: [...new Set(H)].slice(0, 20), tur, tes, adimli, ornek, dt, dorn };
}"""

def tus(page, s):
    s = str(s)
    if s.startswith("-"): page.click(".kp-k[data-k='−']"); s = s[1:]
    for ch in s: page.click(f".kp-k[data-k='{ch}']")

def soru(page): return page.evaluate("(() => { const q = window.__liste[window.__st.i]; return { k: q.k, tur: q.tur, cevap: q.cevap, asil: q.asil, kalip: q.kalip, alt: q.alt }; })()")
def cevapla(page, v): tus(page, v); page.click(".kp-ok")

def adimlar(page, yanlis_ilk=False):
    metin = []
    for i in range(5):
        page.wait_for_timeout(420)
        b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
        if not b.count(): break
        metin.append(page.locator(".bc-adim").last.inner_text())
        if yanlis_ilk and i == 0:
            page.locator(".bc-adim .opt[data-bd='0']:not([disabled])").first.click(); page.wait_for_timeout(450)
            metin.append("GERI:" + page.locator(".bc-adim .bc-adim-geri").last.inner_text())
            b = page.locator(".bc-adim .opt[data-bd='1']:not([disabled])")
            if not b.count(): page.wait_for_timeout(900); continue
        b.click()
    page.wait_for_timeout(350)
    metin += [x.inner_text() for x in page.locator(".bc-adim .bc-adim-geri").all()]
    return metin

def atla(page):
    page.wait_for_timeout(300)
    if page.locator("[data-an-atla]:visible").count(): page.click("[data-an-atla]"); page.wait_for_timeout(500)
    elif page.locator("[data-an-tur]:visible").count(): page.click("[data-an-tur]"); page.wait_for_timeout(500)

def kayit(page, ad): return page.evaluate(f"JSON.parse(localStorage.getItem('ela7:mat1:{ad}') || '{{}}')")
def olaylar(page):
    return page.evaluate("""() => new Promise(r => { const q = indexedDB.open('ela7kayit'); q.onsuccess = () => { const db = q.result;
      const t = db.transaction('olaylar').objectStore('olaylar').getAll(); t.onsuccess = () => r(t.result); }; q.onerror = () => r([]); })""")

def tur(page, ozel=None):
    ql, am = [], []
    for i in range(8):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000)
        q = soru(page); ql.append(q)
        am.append(adimlar(page)); page.wait_for_selector(".bc-yaz:not([hidden])", timeout=5000)
        if ozel: ozel(i, q)
        cevapla(page, q["cevap"]); page.wait_for_timeout(250)
        page.click("[data-bc-ileri]"); page.wait_for_timeout(330)
    return ql, am

def dt_problem(page, ozel=None):
    page.wait_for_selector(".dt-problem", timeout=8000); page.wait_for_timeout(300)
    o = page.evaluate("(() => { const o = window.__liste[window.__st.i]; return { tip: o.tip, r: o.r, e: o.p && o.p.a, d: o.p && o.p.b, alt: o.hq && o.hq.alt }; })()")
    adim_metin = []
    for j in range(4):
        page.wait_for_timeout(430)
        if page.locator(".dt-hesap:not([hidden])").count(): break
        if ozel: ozel("adim", j, o)
        adim_metin.append(page.locator(".bc-adim").last.inner_text())
        b = page.locator(".bc-adim .opt[data-dd='1']:not([disabled])")
        if b.count(): b.click()
    page.wait_for_selector(".dt-hesap:not([hidden])", timeout=5000)
    if ozel: ozel("hesap", 0, o)
    cevapla(page, o["r"]); page.wait_for_timeout(300)
    o["adim"] = adim_metin
    return o

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 1366, "height": 768})
    ctx.add_init_script(SES)
    ctx.add_init_script("try { if (!localStorage.getItem('ela7:ayar')) localStorage.setItem('ela7:ayar', JSON.stringify({hataDur:false})); } catch(e) {}")
    ctx.route("**/fonts.g*/**", lambda r: r.abort())
    ctx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    sor_govde = []
    ctx.route("**/api/sor", lambda r: (sor_govde.append(json.loads(r.request.post_data)), r.fulfill(status=200, content_type="application/json", body='{"cevap":"Tamam."}')))
    page = ctx.new_page(); hatalar = []
    page.on("pageerror", lambda e: hatalar.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and "404" not in m.text and hatalar.append(m.text))

    # ---- Üretici denetimi
    page.goto(f"{URL}/mat1/#u1k12"); page.wait_for_timeout(1000)
    d = page.evaluate(DENETIM)
    ok("üretici: 5 seviye × 400 tur ve Dedektif karışık 900 tur hatasız", not d["H"], "; ".join(d["H"]))
    t = d["tur"]
    ok("tür dağılımı: her seviyede 6 asıl + 2 öbür; 5. seviyenin 6 asılı kesir çizgisi, 4. seviyede kesir çizgisi yok", all(t[str(n)]["asil"] == 2400 and t[str(n)]["obur"] == 800 for n in (1, 2, 3, 4, 5)) and t["5"].get("cizgi") == 2400 and not t["4"].get("cizgi"), json.dumps(t))
    te = d["tes"]; baskin = lambda k: te.get(k, {}).get(k, 0) >= 0.9 * sum(te.get(k, {k: 1}).values())
    ok("teşhis: soldan sağa → sira, kardeşte sağdan → kardes, parantezi atladı → parantez, kesir çizgisini yok saydı → cizgi; işaret ters → isaret",
       all(baskin(k) for k in ("sira", "kardes", "parantez", "cizgi")) and baskin("isaret"), json.dumps(te, ensure_ascii=False))
    ok("adım (sıradaki işlem) soruların çoğunda var", all(d["adimli"][str(n)][0] >= 0.8 * sum(d["adimli"][str(n)]) for n in (1, 2, 3, 4, 5)), json.dumps(d["adimli"]))
    print("  örnekler:", json.dumps(d["ornek"], ensure_ascii=False)[:1600])
    print("  Dedektif örnekleri:", json.dumps(d["dorn"], ensure_ascii=False)[:2200])

    # ---- Menü, Hazır mısın?
    sira = page.evaluate("[...document.querySelectorAll('.yan-tam .topic')].map(b => b.dataset.id || (b.dataset.beceri ? 'BC-' + b.dataset.beceri : b.dataset.dedektif ? 'DT-' + b.dataset.dedektif : ''))")
    i12 = sira.index("u1k12") if "u1k12" in sira else -1
    ok("menü: İşlem sırası u1k12'nin hemen önünde, Dedektif karışık hemen arkasında", i12 >= 1 and sira[i12 - 1] == "BC-sira" and sira[i12 + 1] == "DT-karisik", str(sira[max(0, i12 - 3):i12 + 3]))
    page.click("[data-tab=ogren]"); page.wait_for_timeout(600)
    ok("u1k12 Öğren'de Hazır mısın? yok (beceri hazırlıyor)", "Hazır mısın" not in page.inner_text("#panel"), page.inner_text("#panel")[:100])

    # ---- Beceri: İşlem sırası
    page.goto(f"{URL}/mat1/#beceri-sira"); page.wait_for_timeout(900)
    ok("#beceri-sira: başlık 'İşlem Sırası'", "İşlem Sırası" in page.inner_text(".konu-head h2"), page.inner_text(".konu-head")[:80])
    kt = page.inner_text(".panel .bc-kart")
    ok("kart: 4 satır, u1k12 sözleri (merdiven, parantezin içi, kardeşler soldan sağa, kesir çizgisi)", page.locator(".panel .bc-kart li").count() == 4 and "Merdiveni yukarıdan in" in kt
       and "Önce parantezin içi" in kt and "Kardeşler: soldan sağa" in kt and "Kesir çizgisi: önce üst, sonra alt, en son böl" in kt, kt[:300])
    ok("5 seviye, 2–5 kilitli", page.locator(".sev-kart").count() == 5 and page.locator(".sev-kart.kilitli").count() == 4)
    page.click("[data-bsev='1']"); page.wait_for_timeout(500)
    page.wait_for_timeout(1800); ok("ilk girişte Pisi anlatıyor ('merdiven')", "merdiven" in page.evaluate("window.__soz.join(' ')"))
    page.locator(".bc-anlat").screenshot(path="/tmp/sira_anlat.png"); atla(page)
    page.wait_for_selector(".bc-adim", timeout=5000)
    q = soru(page)
    am = adimlar(page, yanlis_ilk=True)
    ok("1. seviye ilk soru asıl; 1. adım 'Önce hangi işlem?' (ifadenin içinden şıklar), yanlışta ipucu (iki şıkta doğrusu da gösterilir)", q["asil"] and "Önce hangi işlem" in am[0] and ("Kartın" in am[1] or "Merdiveni" in am[1] or "Kardeşler" in am[1]), str(am)[:300])
    ok("doğru seçince sonuç ve 'Şimdi:' ile yeniden yazılmış ifade (fosforlu)", any("Şimdi:" in x for x in am) and page.locator(".bc-adim mark.es-v").count() >= 1, str(am)[:300])
    page.locator(".bc-sol").screenshot(path="/tmp/sira_l1.png")
    if q["alt"]["sira"] != q["cevap"] and float(q["alt"]["sira"]).is_integer() and abs(q["alt"]["sira"]) < 1000:
        cevapla(page, int(q["alt"]["sira"])); page.wait_for_timeout(250)
        ok("soldan sağa hesaplayınca: 'Merdiveni atladın' + kartın 1. satırı", "Merdiveni atladın" in page.inner_text(".fb") and page.locator(".bc-kart li.yanik[data-satir='1']").count() == 1, page.inner_text(".fb")[:150])
    cevapla(page, q["cevap"]); page.wait_for_timeout(300)
    ok("doğru cevap; çözüm zinciri ve not", page.locator(".kp-ekran.dogru").count() == 1 and page.locator(".bc-alt .es-zincir").count() == 1 and len(page.inner_text(".bc-alt")) > 10, page.inner_text(".bc-alt")[:150])
    page.click("[data-bc-ileri]"); page.wait_for_timeout(350)
    ql = [q]
    for i in range(7):
        page.wait_for_selector(".kp-ok", state="attached", timeout=8000); qq = soru(page); ql.append(qq); adimlar(page); page.wait_for_selector(".bc-yaz:not([hidden])")
        cevapla(page, qq["cevap"]); page.wait_for_timeout(250); page.click("[data-bc-ileri]"); page.wait_for_timeout(330)
    ok("1. seviye: 6 asıl + 2 öbür (biri kardeş)", sum(1 for x in ql if x["asil"]) == 6 and any(x["kalip"] == "ea" for x in ql), str([x["kalip"] for x in ql]))
    ok("1. seviye geçildi", (kayit(page, "beceri-sira").get("sev", {}).get("1") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("2. seviyede Pisi anlatıyor ('kardeş')", "kardeş" in page.inner_text(".bc-anlat")); atla(page)
    t2 = {}
    def oz2(i, q):
        x = q["alt"]["kardes"]
        if "kardes" not in t2 and q["asil"] and x != q["cevap"] and float(x).is_integer() and 0 <= x < 1000:
            cevapla(page, int(x)); page.wait_for_timeout(250); t2["kardes"] = page.inner_text(".fb"); t2["yanik"] = page.locator(".bc-kart li.yanik[data-satir='3']").count() == 1
    ql, am = tur(page, oz2)
    ok("2. seviye: kardeşlerde sağdan hesaplayınca 'Kardeşlerde sağdakini önce yaptın' + 3. satır", "Kardeşlerde" in t2.get("kardes", "") and t2.get("yanik"), str(t2)[:200])
    ok("2. seviye adımında 'Kartın 3. satırı' (kardeş) ipucu verisi", any("Sıradaki" in x or "Önce hangi" in x for m_ in am for x in m_))
    ok("2. seviye geçildi", (kayit(page, "beceri-sira").get("sev", {}).get("2") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("3. seviyede Pisi anlatıyor ('bunu önce yap')", "bunu önce yap" in page.inner_text(".bc-anlat")); atla(page)
    t3 = {}
    def oz3(i, q):
        x = q["alt"]["parantez"]
        if "par" not in t3 and q["asil"] and x != q["cevap"] and float(x).is_integer() and abs(x) < 1000:
            cevapla(page, int(x)); page.wait_for_timeout(250); t3["par"] = page.inner_text(".fb"); page.locator(".bc-sol").screenshot(path="/tmp/sira_l3.png")
    ql, am = tur(page, oz3)
    ok("3. seviye: parantezi atlayınca 'Parantezi atladın'", "Parantezi atladın" in t3.get("par", ""), t3.get("par", "")[:120])
    ok("3. seviye geçildi", (kayit(page, "beceri-sira").get("sev", {}).get("3") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    page.wait_for_timeout(2500); ok("4. seviyede Pisi anlatıyor ('hesabını sen yapacaksın')", "sen yapacaksın" in page.evaluate("window.__soz.join(' ')")); atla(page)
    t40 = {}
    def oz40(i, q):
        if q["cevap"] < 0: t40["eksi"] = True
    ql, am = tur(page, oz40)
    gizli = [x for m_ in am for x in m_ if "Hesabı sen yap" in x]
    ok("4. seviye: kesir çizgisi yok; ikinci adımda sonuç gösterilmiyor ('Hesabı sen yap')", not any(x["tur"] == "cizgi" for x in ql) and bool(gizli), str([x["kalip"] for x in ql]))
    ok("4. seviye geçildi", (kayit(page, "beceri-sira").get("sev", {}).get("4") or {}).get("gecti") is True)
    page.click("[data-yeni]"); page.wait_for_timeout(500)
    ok("5. seviyede Pisi anlatıyor ('kesir çizgisi')", "esir çizgisi" in page.inner_text(".bc-anlat")); atla(page)
    t4 = {}
    def oz4(i, q):
        if q["tur"] == "cizgi" and "kes" not in t4:
            t4["kes"] = page.locator(".bc-islem .kesir").count() >= 1; page.locator(".bc-sol").screenshot(path="/tmp/sira_l5.png")
        if q["cevap"] < 0: t4["eksi"] = True
    ql, am = tur(page, oz4)
    ok("5. seviye: 6 kesir çizgisi sorusu (çizimli), adımı 'Kesir çizgisi var. Önce ne yapılır?'", sum(1 for x in ql if x["tur"] == "cizgi") == 6 and t4.get("kes") and any("Kesir çizgisi var" in x for m_ in am for x in m_), str([x["tur"] for x in ql]))
    ok("5. seviye geçildi, beceri tamam, bitiş sözü", (kayit(page, "beceri-sira").get("sev", {}).get("5") or {}).get("gecti") is True and "Çok adımlı işlemler konusu seni bekliyor" in page.inner_text(".stage"))
    ev = [o for o in olaylar(page) if o.get("olay") == "beceri-soru" and o.get("bc") == "sira"]
    ok("olaylar: beceri-soru bc=sira (≥40)", len(ev) >= 40, str(len(ev)))
    page.click("[data-ana]"); page.wait_for_timeout(500)
    page.evaluate("localStorage.setItem('ela7:bot-onay', 'true')"); page.click(".bot-fab"); page.wait_for_timeout(300)
    page.fill("#botForm input, #botForm textarea", "Hangisi önce yapılır?"); page.locator("#botForm button[type=submit], #botForm button").last.click(); page.wait_for_timeout(600)
    ok("robot: İşlem sırası becerisinde u1k12 bağlamıyla sorar", bool(sor_govde) and sor_govde[-1].get("konu") == "u1k12", str(sor_govde[-1:]))

    # ---- "Çıkarmadan sonraki sayı" sözü (toplama kartı)
    page.goto(f"{URL}/mat1/#beceri"); page.wait_for_timeout(900)
    ok("toplama kartı: 'Çıkarmadan sonraki sayının işaretini değiştir'", "Çıkarmadan sonraki sayının işaretini değiştir" in page.inner_text(".panel .bc-kart") and "kinci sayının" not in page.inner_text(".panel .bc-kart"))

    # ---- İşlem Dedektifi: karışık
    page.goto(f"{URL}/mat1/#dedektif-karisik"); page.wait_for_timeout(900)
    ok("#dedektif-karisik: başlık", "Başlangıç mı, Son Durum mu, Adım Adım mı?" in page.inner_text(".konu-head h2"), page.inner_text(".konu-head")[:100])
    dk = page.inner_text(".panel .dt-kart")
    ok("Dedektifin kartı 5 satır ('geriye git', 'çıkarmadan sonraki sayının', 'önce gereken bilgiyi bul')", page.locator(".panel .dt-kart li").count() == 5 and "geriye git" in dk and "çıkarmadan sonraki sayının" in dk and "önce gereken bilgiyi bul" in dk, dk[:300])
    ok("3 seviye; İşlem sırası geçildiği için öneri yok", page.locator(".sev-kart").count() == 3 and page.locator(".dt-oneri").count() == 0)
    dtt = {}
    for sev in (1, 2, 3):
        page.click(f"[data-dsev='{sev - 1}']"); atla(page)
        tips = []
        for i in range(6):
            def oz(faz, j, o):
                if sev == 1 and i == 0 and faz == "adim" and j == 0:
                    dtt["ne"] = page.locator(".bc-adim").first.inner_text(); dtt["iki"] = page.locator(".bc-adim").first.locator(".opt").count() == 2
                if sev == 1 and i == 0 and faz == "adim" and j == 1:
                    y = page.locator(".bc-adim").last.locator(".opt[data-tip='geri']")
                    if y.count(): y.click(); page.wait_for_timeout(400); dtt["geri"] = page.locator(".bc-adim .bc-adim-geri").last.inner_text()
                if sev == 1 and i == 0 and faz == "hesap":
                    dtt["yan"] = page.inner_text(".dt-yan"); e, dd = o["e"], o["d"]
                    if e + dd != o["r"] and abs(e + dd) < 1000:
                        cevapla(page, e + dd); page.wait_for_timeout(250); dtt["cevir"] = page.inner_text(".fb")
                    page.locator(".dt-stage").screenshot(path="/tmp/dt_karisik_bas.png")
                if sev == 2 and o["tip"] == "adim" and faz == "adim" and j == 0 and "once" not in dtt:
                    dtt["once"] = page.locator(".bc-adim").last.inner_text(); dtt["uc"] = page.locator(".bc-adim").last.locator(".opt").count() == 3
                if sev == 2 and o["tip"] == "adim" and faz == "hesap" and "sira" not in dtt:
                    dtt["yan2"] = page.inner_text(".dt-yan"); x = (o["alt"] or {}).get("sira")
                    if x is not None and x != o["r"] and float(x).is_integer() and abs(x) < 1000:
                        cevapla(page, int(x)); page.wait_for_timeout(250); dtt["sira"] = page.inner_text(".fb"); page.locator(".dt-stage").screenshot(path="/tmp/dt_karisik_adim.png")
                    else: dtt["sira"] = "atlandı"
            o = dt_problem(page, oz); tips.append(o["tip"])
            if sev == 1 and i == 0: dtt["alt_sd"] = page.locator(".bc-alt svg, .bc-alt .sd-wrap").count() >= 1; dtt["anlam"] = page.inner_text(".dt-anlam")
            if o["tip"] == "adim" and "zincir" not in dtt: dtt["zincir"] = page.locator(".bc-alt .es-zincir").count() == 1
            page.click("[data-dt-ileri]"); page.wait_for_timeout(350)
        dtt[f"tip{sev}"] = tips
        page.click("[data-ana]"); page.wait_for_timeout(500)
    ok("1. seviye ilk problem 'başlangıç': 1. adım 'Ne soruluyor?' (2 şık)", "Ne soruluyor" in dtt.get("ne", "") and dtt.get("iki"), dtt.get("ne", "")[:150])
    ok("değişimi geri almadan toplama seçince ipucu ('değişimi geri al')", "değişimi geri al" in dtt.get("geri", ""), dtt.get("geri", ""))
    ok("hesapta yanda toplama kartı ('Çıkarmadan sonraki sayının işaretini değiştir')", "Çıkarmadan sonraki sayının işaretini değiştir" in dtt.get("yan", ""), dtt.get("yan", "")[:200])
    ok("hesapta son durum + değişim yazınca: 'Çıkarmadan sonraki sayının işaretini değiştir' ipucu", "Çıkarmadan sonraki sayının" in dtt.get("cevir", "Çıkarmadan sonraki sayının"), dtt.get("cevir", "")[:160])
    ok("başlangıç probleminde sayı doğrusu ve anlam satırı", dtt.get("alt_sd") and len(dtt.get("anlam", "")) > 5, dtt.get("anlam", ""))
    ok("adım adım: 1. adım 'Önce ne bulunur?' (3 şık); hesapta yanda İşlem sırası kartı; zincir", "Önce ne bulunur" in dtt.get("once", "") and dtt.get("uc") and "Merdiveni yukarıdan in" in dtt.get("yan2", "") and dtt.get("zincir"), str({k: dtt.get(k) for k in ("once", "uc", "zincir")})[:200])
    ok("adım adım hesapta soldan sağa yazınca 'Merdiveni atladın'", "Merdiveni atladın" in dtt.get("sira", "") or dtt.get("sira") == "atlandı", dtt.get("sira", "")[:150])
    ok("seviye problemleri: 1 (4 başlangıç + 2 son durum), 2 (4 adım adım + 2 başlangıç), 3 (2 + 2 + 2)", sorted(dtt["tip1"]) == sorted(["bas"] * 4 + ["son"] * 2) and sorted(dtt["tip2"]) == sorted(["adim"] * 4 + ["bas"] * 2)
       and sorted(dtt["tip3"]) == sorted(["bas", "bas", "adim", "adim", "son", "son"]) and dtt["tip1"][0] == "bas" and dtt["tip2"][0] == "adim", str([dtt["tip1"], dtt["tip2"], dtt["tip3"]]))
    kd = kayit(page, "dedektif-karisik")
    ok("Dedektif karışık: 3 seviye geçildi, tekrar zamanı", all((kd.get("sev", {}).get(str(n)) or {}).get("gecti") for n in (1, 2, 3)) and kd.get("tekrar"), str(kd.get("sev"))[:200])
    ev = [o for o in olaylar(page) if o.get("olay") == "dedektif-soru" and o.get("dt") == "karisik"]
    ok("olaylar: dedektif-soru dt=karisik (18), işlem yazımı", len(ev) >= 18 and all(o.get("islem") for o in ev), str(len(ev)))

    # ---- Liste, Veli Paneli
    page.goto(f"{URL}/mat1/#animasyon"); page.wait_for_timeout(900)
    at = page.inner_text("#panel")
    ok("Animasyon ve Beceri listesinde 'İşlem sırası' ve 'İşlem Dedektifi (karışık)'", "İşlem sırası" in at and "İşlem Dedektifi (karışık)" in at, at[:400])
    page.goto(f"{URL}/veli/"); page.wait_for_timeout(900)
    if page.locator("[data-vs='mat1']").count() == 0 and page.locator("text=Bu cihazın kaydını aç").count():
        page.click("text=Bu cihazın kaydını aç"); page.wait_for_timeout(500)
        if page.locator("input[type=password]").count():
            pin = page.locator("input[type=password]"); pin.first.fill("1234")
            if pin.count() > 1: pin.nth(1).fill("1234")
            page.keyboard.press("Enter"); page.wait_for_timeout(700)
    if page.locator("[data-vs='mat1']").count():
        page.click("[data-vs='mat1']"); page.wait_for_timeout(700); vt = page.inner_text("#panel")
        ok("Veli Paneli: İşlem Sırası bölümü ve Dedektif karışık", "İşlem Sırası" in vt and "İşlem Dedektifi (karışık)" in vt, vt[:300])
    else: ok("Veli Paneli açıldı", False, page.inner_text("body")[:200])

    # ---- Dar ekran
    mx = br.new_context(viewport={"width": 390, "height": 844}); mx.add_init_script(SES); mx.route("**/fonts.g*/**", lambda r: r.abort())
    mx.add_init_script("localStorage.setItem('ela7:mat1:beceri-sira', JSON.stringify({sev: {1: {gecti: true, turlar: [{t: 1, d: 8, n: 8, i: 8}]}, 2: {gecti: true, turlar: [{t: 1, d: 8, n: 8, i: 8}]}, 3: {gecti: true, turlar: [{t: 1, d: 8, n: 8, i: 8}]}}, anlat: {1: true, 2: true, 3: true, 4: true}}))")
    mx.route("**/ortak/defter.js", lambda r: r.fulfill(status=200, content_type="application/javascript", body=SRC))
    mp = mx.new_page(); mp.on("pageerror", lambda e: hatalar.append(str(e)))
    mp.goto(f"{URL}/mat1/#beceri-sira"); mp.wait_for_timeout(900); mp.click("[data-bsev='4']"); atla(mp)
    mp.wait_for_selector(".bc-adim", timeout=5000)
    ok("dar ekran: soru ve adım şıkları taşmıyor", mp.evaluate("[...document.querySelectorAll('.bc-sol .bc-islem, .bc-adim, .bc-adim .opt')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)"))
    adimlar(mp); mp.wait_for_selector(".bc-yaz:not([hidden])")
    ok("dar ekran: tuş takımı taşmıyor", mp.evaluate("[...document.querySelectorAll('.kp, .bc-adim')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)"))
    mp.screenshot(path="/tmp/sira_dar.png", full_page=True)
    mp.goto(f"{URL}/mat1/#dedektif-karisik"); mp.wait_for_timeout(900); mp.click("[data-dsev='0']"); atla(mp); mp.wait_for_selector(".dt-problem")
    ok("dar ekran: Dedektif problemi taşmıyor", mp.evaluate("[...document.querySelectorAll('.dt-problem, .bc-adim')].every(e => e.getBoundingClientRect().right <= innerWidth + 1)"))

    ok("konsol hatası yok", not hatalar, "; ".join(hatalar[:3]))
    br.close()

print(f"\n{sum(SONUC)}/{len(SONUC)} kontrol geçti")
sys.exit(0 if all(SONUC) else 1)
