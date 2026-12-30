"""Takılma taraması (Playwright; 31 Aralık 2026): ⚡ Hızlı akışını GERÇEK fare tıklamasıyla, düğmenin ortasına değil YAZININ üstüne basarak geçer.
Öteki testler düğmenin ortasına tıklıyor ya da olayı doğrudan gönderiyordu; şıktaki İngilizce yazının tıklamayı yuttuğu hata (own2 u5k3) bu yüzden kaçtı.
Önce: cd public && python3 -m http.server 8765 &
Kullanım: python3 araclar/izle/test_dokun.py <kod> [<konu> …]   (konu yoksa dersin hazır konularının hepsi; zamanlayıcılar hızlandırılır)"""
import json, os, sys, time
from playwright.sync_api import sync_playwright
KOD = sys.argv[1]; KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "public", KOD))
DERS = json.load(open(f"{KOK}/ders.json", encoding="utf-8"))
KS = sys.argv[2:] or [k["id"] for u in DERS["uniteler"] for k in u["konular"] if k.get("hazir") and k.get("tur") != "tarama"]
ILK = """(() => { const v = [{name: 'Microsoft Ahmet Online (Natural)', lang: 'tr-TR'}, {name: 'Microsoft Jenny Online (Natural)', lang: 'en-US'}];
  const st = window.setTimeout; window.setTimeout = (f, ms, ...a) => st(f, (ms || 0) * 0.15, ...a);
  const ss = { getVoices: () => v, speak(u) { st(() => u.onstart && u.onstart(), 1); st(() => u.onend && u.onend(), 5); }, cancel() {}, pause() {}, resume() {}, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; };
  try { localStorage.setItem('ela7:ayar', JSON.stringify({ gorunum: 'hizli', ogrenKilit: false, sikBekle: false })); } catch (e) {} })();"""
# Sıradaki dokunuş: {tur, x, y, imza}. Yazı varsa ilk yazı parçasının ortası; resimde hedefin gerçekten en üstte olduğu bir nokta.
SIRA = """V => { const g = e => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden', q = s => [...document.querySelectorAll('#hkBox ' + s)].filter(g);
  const yazi = (e, tur) => { e.scrollIntoView({ block: 'center' }); let r = null; const w = document.createTreeWalker(e, 4);
    while (w.nextNode()) if (w.currentNode.textContent.trim().length > (tur === 'opt' ? 3 : 0)) { const a = document.createRange(); a.selectNodeContents(w.currentNode); r = a.getClientRects()[0]; if (r) break; }
    r = r || e.getBoundingClientRect(); const x = r.x + r.width / 2, y = r.y + r.height / 2, u = document.elementFromPoint(x, y);
    return { tur, x, y, ad: e.textContent.trim().slice(0, 50), ustte: !!u && e.contains(u), ust: u ? u.outerHTML.slice(0, 90) : '' }; };
  const resim = (id, tur) => { const e = document.querySelector('.iz-sahne svg #' + CSS.escape(id)); e.closest('.iz-sahne').scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect();
    for (const n of [2, 6, 14, 30]) for (let i = 1; i < n; i++) for (let j = 1; j < n; j++) { const x = r.x + r.width * i / n, y = r.y + r.height * j / n, u = document.elementFromPoint(x, y); if (u && e.contains(u)) return { tur, x, y, ad: id, ustte: true }; }
    return { tur, x: r.x + r.width / 2, y: r.y + r.height / 2, ad: id, ustte: false, ust: 'görünür nokta yok' }; };
  if (q('.hk-son').length) return { tur: 'son', bitti: !document.querySelector('[data-hk-git]') };
  if (q('.hk-film').length || q('canvas').length) return { tur: 'film' };
  const svg = q('svg.iz-ara-dokun')[0]; if (svg) { const s = q('.iz-ara span')[0].textContent, B = V && V.find(b => b.ara && svg.querySelector('#' + CSS.escape(b.ara.hedef) + '[data-ara]') && duz(b.ara.soru) === duz(s)); return resim(B.ara.hedef, 'ara'); }
  function duz(s) { return s.replace(/\\{\\{|\\}\\}/g, '').replace(/\\s+/g, ' ').trim(); }
  const ka = q('.kart-ara:not(.bitti) [data-ka="1"]')[0]; if (ka) return yazi(ka, 'kart-ara');
  const so = q('.iz-soru:not([hidden])')[0]; if (so) { const B = V && V.find(b => b.sor && duz(so.textContent).includes(duz(b.sor.soru)));
    if (B && B.sor.secenekler) { const e = q(`[data-izs="${B.sor.dogru}"]:not(:disabled)`)[0]; if (e) return yazi(e, 'izle-sik'); } else if (B && q('svg.iz-dokun').length) return resim(B.sor.hedef, 'izle-resim'); }
  const hs = q('.hap-bos button[data-hs]')[0]; if (hs) return yazi(hs, 'hap');
  const qq = q('.q .opt:not(:disabled)').filter(e => !e.closest('.q').querySelector('.opt.right')); if (qq.length) return yazi(qq[0], 'opt');
  if (q('.q').some(e => e.querySelector('.kp-k, .sd-hit, svg [data-n]') && !e.querySelector('.fb:not([hidden])'))) return { tur: 'yazma' };   // tuş takımı / sayı doğrusu: bu taramanın dışında
  const il = [...q('.hk-s-ileri:not([hidden]) button'), ...q('[data-hk-ileri]:not(:disabled):not([aria-disabled="true"])')][0]; if (il) return yazi(il, 'ileri');
  const b = q('button').find(e => /başla|Dinlemek için dokun/i.test(e.textContent) && !e.disabled); if (b) return yazi(b, 'basla');
  return null; }"""
IMZA = r"""() => { const b = document.querySelector('#hkBox'); let h = 0; for (const c of b ? b.innerHTML.replace(/style="[^"]*"|class="iz-robot[^"]*"|konusuyor/g, '') : '') h = (h * 31 + c.charCodeAt(0)) | 0; return b ? h + '|' + [...b.querySelectorAll('.iz-soru, .iz-ara, .q, .hap-bos, .iz-geri')].map(e => e.className + e.textContent.length + e.hidden + e.querySelectorAll(':disabled').length + e.querySelectorAll('.wrong,.right,.yanlis,.dogru').length).join() : '' }"""
kotu = 0; toplam = {}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for konu in KS:
        d = json.load(open(f"{KOK}/konular/{konu}.json", encoding="utf-8")); vp = f"{KOK}/izle/{konu}.json"
        V = json.load(open(vp, encoding="utf-8"))["bolumler"] if d.get("izle") and os.path.exists(vp) else None
        if not (V or d.get("kavramlar")): continue
        ctx = br.new_context(viewport={"width": 1366, "height": 900}); p = ctx.new_page(); hata = []; p.on("pageerror", lambda e: hata.append("PAGEERROR " + str(e)[:200]))
        p.route("**/fonts.g*/**", lambda r: r.abort()); p.route(f"**/{KOD}/ses/*", lambda r: r.fulfill(status=404, body="")); p.add_init_script(ILK)
        p.goto(f"http://localhost:8765/{KOD}/#{konu}"); say = {}; t0 = son = time.time(); bitti = False; atla = 0
        try:
            p.wait_for_selector("[data-hkgit]", timeout=15000); nb = p.locator("[data-hkgit]").count()
            yer = lambda: p.evaluate("() => [...document.querySelectorAll('[data-hkgit]')].findIndex(e => e.getAttribute('aria-current') === 'true')")
            while time.time() - t0 < 150:
                s = p.evaluate(SIRA, V)
                if not s:
                    if time.time() - son > 12: hata.append(f"12 sn boyunca dokunacak yer çıkmadı (bölüm {yer() + 1}/{nb})"); p.screenshot(path=f"/tmp/dokun-{KOD}-{konu}.png"); break
                    p.wait_for_timeout(40); continue
                if s["tur"] == "son": bitti = True; break
                if s["tur"] in ("film", "yazma"): atla += 1; i = max(yer(), 0); p.locator("[data-hkgit]").nth(min(i + 1, nb - 1)).click(); son = time.time(); p.wait_for_timeout(60); continue
                if not s["ustte"]: p.wait_for_timeout(250); s = p.evaluate(SIRA, V) or s
                if s["tur"] in ("son", "film", "yazma"): continue
                gecti = False
                for deneme in range(3):   # ekran o anda kayıyorsa ilk dokunuş boşa gidebilir; gerçek takılma üç dokunuşta da sürer
                    if deneme: p.wait_for_timeout(400); s = p.evaluate(SIRA, V) or s
                    if "x" not in s: gecti = True; break
                    once = p.evaluate(IMZA); p.mouse.click(s["x"], s["y"])
                    for _ in range(30):
                        p.wait_for_timeout(30)
                        if p.evaluate(IMZA) != once: gecti = True; break
                    if gecti: break
                say[s["tur"]] = say.get(s["tur"], 0) + 1; son = time.time()
                if not gecti: hata.append(f"TAKILDI {s['tur']} “{s['ad']}” üstte: {s.get('ust', '')}"); p.screenshot(path=f"/tmp/dokun-{KOD}-{konu}.png"); break
            else: hata.append("süre doldu")
        except Exception as e: hata.append("HATA " + str(e).split("\n")[0][:200])
        for k, v in say.items(): toplam[k] = toplam.get(k, 0) + v
        if hata or not bitti: kotu += 1; print(f"✗ {KOD} {konu}: {hata or 'sona gelmedi'} {say}", flush=True)
        ctx.close()
print(f"{KOD}: {len(KS) - kotu}/{len(KS)} konu takılmadan bitti | dokunuş {toplam}")
