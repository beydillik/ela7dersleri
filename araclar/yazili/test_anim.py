"""Animasyonlu Hatırla testi (30 Aralık 2026). Sunucu: cd public && python3 -m http.server 8765
Kullanım: python3 araclar/yazili/test_anim.py <kod> <hash> <yazılı id> [--resim KLASÖR] [--genis N]     (CHROMIUM=yol → hazır tarayıcı)
Sahte ses ve saat: bütün konular izlenir; dur-göster, bölüm sorusu (ilk konuda bir yanlış), kilit, boşlukların sesli okunması, yeniden açılış."""
import json, os, sys
from playwright.sync_api import sync_playwright
kod, hs, yid = sys.argv[1:4]; A = sys.argv
resim = A[A.index("--resim") + 1] if "--resim" in A else None; gen = int(A[A.index("--genis") + 1]) if "--genis" in A else 390
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open(f"{KOK}/public/{kod}/yazili/{yid}.json", encoding="utf-8")); V = json.load(open(f"{KOK}/public/{kod}/izle/{D['anim']}.json", encoding="utf-8"))
SAHTE = """(()=>{window.__s=[];const v=[{name:'Microsoft Ahmet Online (Natural) - Turkish',lang:'tr-TR',localService:false}];
const S={speaking:false,getVoices:()=>v,cancel(){clearTimeout(S.t)},speak(u){window.__s.push(u.text);S.t=setTimeout(()=>{u.onstart&&u.onstart();S.t=setTimeout(()=>u.onend&&u.onend(),400)},5)},addEventListener(){}};
Object.defineProperty(window,'speechSynthesis',{value:S});window.SpeechSynthesisUtterance=function(t){this.text=t};})()"""
err, hata = [], []
def bak(k, m):
    if not k: hata.append(m); print("✗", m)
with sync_playwright() as pw:
    yol = os.environ.get("CHROMIUM"); b = pw.chromium.launch(**({"executable_path": yol, "args": ["--no-sandbox"]} if yol else {}))
    c = b.new_context(viewport={"width": gen, "height": 900}); c.route("**/fonts.g*/**", lambda r: r.abort()); c.add_init_script(SAHTE)
    p = c.new_page(); p.on("pageerror", lambda e: err.append(str(e)[:200])); p.on("console", lambda m: err.append(m.text[:150]) if m.type == "error" and "ERR_" not in m.text and "404" not in m.text else None)
    p.clock.install(time="2026-12-31T10:00:00")
    J = p.evaluate
    def ilerle(kosul, ne, sn=90):
        for _ in range(sn * 4):
            if J(f"!!({kosul})"): return True
            p.clock.run_for(250); p.wait_for_timeout(3)
        bak(False, "zaman aşımı: " + ne); return False
    p.goto("http://localhost:8765/" + kod + "/" + hs); ilerle("document.querySelector('.yz-adim')", "açılış")
    print("ana:", J("document.querySelector('.yz-sayac')?.innerText"), "|", J("document.querySelector('.yz-adim').innerText").replace("\n", " · "))
    J("document.querySelector('[data-yz=hatirla]').click()"); topla = 0
    for i, z in enumerate(D["kazanimlar"]):
        for j, bi in enumerate(z["anim"]):
            B = V["bolumler"][bi]; J("window.__s.length=0")
            ilerle("document.querySelector('.yz-anim .iz-sahne svg')", "sahne")
            bak(J("document.querySelector('.yz-anim h3').textContent") == z["kisa"], "konu adı")
            bak(not J("document.querySelector('.iz-baslat')"), f"{z['kisa']} {j+1}: kendiliğinden başlamadı")
            bak(J("document.querySelector('[data-ileri]').hidden"), f"{z['kisa']} {j+1}: ileri düğmesi baştan açık")
            if "ara" in B:
                if ilerle("document.querySelector('.iz-ara:not([hidden])')", "dur-göster"):
                    if resim and i < 7: p.wait_for_timeout(50); p.screenshot(path=f"{resim}/ara{bi}.png")
                    J("h=>{const e=[...document.querySelectorAll('.iz-sahne [data-ara]')].find(x=>x.dataset.ara===h),r=(e.querySelector('polygon,rect,circle,path,text')||e).getBoundingClientRect();e.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2}))}", B["ara"]["hedef"])
                    bak(J("document.querySelector('.iz-ara').classList.contains('dogru')"), f"bölüm {bi}: dur-göster doğru sayılmadı")
            ilerle("document.querySelector('.iz-soru:not([hidden])')", "bölüm sorusu")
            if resim: p.wait_for_timeout(50); p.screenshot(path=f"{resim}/soru{bi}.png", full_page=True)
            p.clock.run_for(600); p.wait_for_timeout(5); say = J("window.__s"); bak(len(say) >= len(B["adimlar"]) + 1, f"bölüm {bi}: {len(say)} seslendirme")
            q = B["sor"]
            if "hedef" in q: J("h=>document.querySelector('.iz-sahne #'+h).dispatchEvent(new MouseEvent('click',{bubbles:true}))", q["hedef"])
            else:
                if i == 0 and j == 0:
                    J(f"document.querySelector('[data-izs=\"{1 - q['dogru']}\"]').click()"); bak(J("document.querySelector('.iz-no')?.textContent.includes('Hayır')"), "yanlışta ipucu yok"); bak(J("document.querySelector('[data-ileri]').hidden"), "yanlıştan sonra ileri açıldı")
                J(f"document.querySelector('[data-izs=\"{q['dogru']}\"]').click()")
            p.clock.run_for(300); topla += 1
            bak(J("document.documentElement.scrollWidth") <= gen + 1, f"bölüm {bi}: yatay taşma"); bak(not J("document.querySelector('[data-ileri]').hidden"), "ileri açılmadı")
            J("document.querySelector('[data-ileri]').click()"); p.clock.run_for(100)
        ilerle("document.querySelector('.yz-ht')", "boşluklar"); J("window.__s.length=0")
        if resim and i == 0: p.screenshot(path=f"{resim}/bosluk.png", full_page=True)
        for t in z["tekrar"]:
            import re
            for d in [x.split("|")[0] for x in re.findall(r"\{([^{}]+)\}", t["c"])]:
                r = J("d=>{const s=document.querySelector('select[data-b]');if(!s)return 'boşluk yok';s.value=d;if(s.value!==d)return 'şık yok '+d;s.dispatchEvent(new Event('change'));return ''}", d); bak(not r, str(r))
            p.clock.run_for(2500); p.wait_for_timeout(3)
        s = J("window.__s"); bak(len(s) >= len(z["tekrar"]), f"{z['kisa']}: boşluk cümleleri okunmadı ({len(s)})")
        if i < 4: print("  okunan:", s[1:4])
        print(f"{i+1}. {z['kisa']}: {len(z['anim'])} bölüm ✓ ·", re.search(r"\d+ / \d+ kelimeyi", J("document.querySelector('.yz-ht').innerText")).group(0))
        J("document.querySelector('[data-sonraki]').click()"); p.clock.run_for(100)
    print("bitiş:", J("document.querySelector('.yz-h1').textContent"), "| izlenen bölüm", topla)
    J("[...document.querySelectorAll('#yzMenu [data-git]')].find(x=>x.dataset.git==='hatirla').click()"); p.clock.run_for(400); p.wait_for_timeout(50)
    bak(J("!!document.querySelector('.iz-baslat')"), "izlenmiş konu dokunmadan başladı"); bak(not J("document.querySelector('[data-ileri]').hidden"), "izlenmiş konuda ileri kapalı")
    J("document.querySelector('.yz-anim-d').open=true")
    if resim: p.screenshot(path=f"{resim}/kart.png", full_page=True)
    b.close()
print("sayfa hatası:", err or "yok"); print("SONUÇ:", "HATA " + str(len(hata)) if hata or err else "hepsi ✓"); sys.exit(bool(hata or err))
