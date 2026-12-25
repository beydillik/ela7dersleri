"""Robot seslerini OpenRouter ile üretir (İzle 2. tur, 3 Aralık 2026). GitHub Action çalıştırır: .github/workflows/ses.yml

Kullanım:
  python3 araclar/ses/uret.py --bas        var olan dosyaların başına 250 ms sessizlik (API'siz)
  python3 araclar/ses/uret.py              eksik sesleri üret (OPENROUTER_API_KEY gerekir), liste.json yaz, artık dosyaları sil
  python3 araclar/ses/uret.py --say        yalnız say: kaç cümle gerekli, kaçı eksik, tahmini karakter (anahtar gerekmez)

Hangi derse: ders.json → bot.ses = {model, ses, talimat?} olan dersler. Hangi metinler: İzle'li konuların
(konu dosyasında "izle") anlatım adımları ve bölüm soruları + o konuların kavram kartları (cümle cümle).
Çıktı: public/<kod>/ses/<h>.mp3 ve public/<kod>/ses/liste.json = {anahtar, uzanti, dosyalar: {h: 1}}.
h = sha1(anahtar + "\\n" + metin) ilk 16 hex; anahtar = model|ses|talimat (ses değişince hepsi yeniden üretilir).
Metin ve cümle bölme kuralı public/ortak/defter.js'teki sesMetin / sesCumleler / kartCumleler ile birebir aynıdır;
değiştirirsen ikisini birlikte değiştir (araclar/izle/test_izle.py eksik cümle kalmadığını denetler).
Ayrıntı: docs/izle.md → "Ses".
"""
import glob, hashlib, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
API = "https://openrouter.ai/api/v1/audio/speech"
EN_COK = int(os.environ.get("SES_EN_COK", "400"))   # bir çalışmada en çok bu kadar cümle (harcama sınırı)


def ses_metin(s):
    s = re.sub(r"\{\{(.+?)\}\}", r"\1", str(s or ""))
    return re.sub(r"\s+", " ", s).strip()


def ses_cumleler(s):
    t = str(s or "").split()
    out, c = [], []
    for i, w in enumerate(t):
        c.append(w)
        n = t[i + 1] if i + 1 < len(t) else None
        j = " ".join(c)
        acik = (j.count("{{") - j.count("}}")) or (j.count("[[") - j.count("]]"))   # {{İngilizce}} ve [[kesir]] içinde bölme (defter.js ile aynı)
        if (re.search(r"[.!?…][\"”)\]}]*$", w) or re.search(r"\((?:SB |WB )?s\.\s?\d[^()]*\)$", j)) and (n is None or re.match(r"[A-ZÇĞİÖŞÜÂÎÛ0-9\"“({]", n)) and not acik and not re.fullmatch(r"X?(IX|IV|V?I{0,3})\.", w) and not re.fullmatch(r"\(?(s|ss|vb|vs|örn|bkz|yy|Dr|Prof|Hz|No|SB|WB)\.", w, re.I) and not re.match(r"\((s|SB|WB)\b", n or ""):   # "I. Murad": Roma rakamından sonra bölme
            out.append(" ".join(c)); c = []
    if c: out.append(" ".join(c))
    return out


def kart_cumleler(k):
    ak = re.sub(r"[.!?…]+$", "", str(k.get("akilda") or "").strip())
    return [f"{k['ad']}."] + ses_cumleler(k.get("aciklama")) + ses_cumleler(k.get("ek") or "") + [f"Akılda kalsın: {ak}."]


def anahtar(cfg):
    return "|".join([cfg.get("model", ""), cfg.get("ses", ""), cfg.get("talimat", "")])


def izle_geri(q):
    """İzle bölüm sorusunun sesli geri bildirimleri (defter.js izGeri ile birebir; 5 Aralık 2026)."""
    cevap = (q.get("ad") or q["hedef"]) if q.get("hedef") else q["secenekler"][q["dogru"]]
    return ["Evet, doğru bildin! Dikkatle izledin.", "Evet, doğru! İpucunu iyi kullandın.",
            f"Hayır, bu değil. {q.get('ipucu') or 'Anlatımı hatırla.'}", f"Hayır. Doğrusu: {cevap}."]


def ara_geri(q):
    """Bölüm ortasındaki "dur, göster"in sesli metinleri (defter.js araGeri + araCagri ile birebir; 25 Aralık 2026)."""
    return ["Evet, burası! Dikkatle izliyorsun.", f"Burası değil. {q.get('yanlis') or 'Bak, doğrusu burası.'}", f"Seni bekliyorum. {q['soru']}"]


def h_of(anah, metin):
    return hashlib.sha1((anah + "\n" + metin).encode("utf-8")).hexdigest()[:16]


def gerekli(kod, kartlar=False):
    """{h: metin} — dersin "sesHazir": true işaretli İzle'li konularının animasyon cümleleri (anlatım + bölüm soruları).
    Kavram kartları 5 Aralık 2026'dan beri tarayıcı sesiyle okunur (Kemal: ücretli ses yalnız animasyonda); kartlar=True
    yalnız kart cümlelerini verir (ders.json bot.ses.kartlar == "koru" ise var olan kart sesleri silinmez, yenisi üretilmez). Ses ayarı yoksa (None, {})."""
    ders = json.load(open(os.path.join(KOK, "public", kod, "ders.json"), encoding="utf-8"))
    cfg = (ders.get("bot") or {}).get("ses")
    if not cfg: return None, {}
    anah = anahtar(cfg); m = {}
    for kd in sorted(glob.glob(os.path.join(KOK, "public", kod, "konular", "*.json"))):
        d = json.load(open(kd, encoding="utf-8"))
        fl = os.path.join(KOK, "public", kod, "film", d["id"] + ".json")   # sitede çizilen film (docs/film.md): Kemal onaylayınca konu dosyasında "filmSes": true
        if not kartlar and d.get("film") and d.get("filmSes") and os.path.exists(fl):
            for a in json.load(open(fl, encoding="utf-8"))["adimlar"]:
                for t in ([a["s"]] if a.get("s") else [a["sor"]["soru"]] + izle_geri(a["sor"])):
                    t = ses_metin(t); m[h_of(anah, t)] = t
        if not d.get("izle"): continue
        if not d.get("sesHazir"): continue   # ses yalnız Kemal animasyonu onaylayınca: konu dosyasında "sesHazir": true (taslak metne para ödenmesin)
        iz = os.path.join(KOK, "public", kod, "izle", d["id"] + ".json")
        if not os.path.exists(iz): continue
        V = json.load(open(iz, encoding="utf-8"))
        if kartlar: metinler = [c for k in d["kavramlar"] for c in kart_cumleler(k)]
        else: metinler = [a["s"] for b in V["bolumler"] for a in b["adimlar"]] + [t for b in V["bolumler"] for t in [b["sor"]["soru"]] + izle_geri(b["sor"])]
        if not kartlar and d.get("araSes"): metinler += [t for b in V["bolumler"] if b.get("ara") for t in [b["ara"]["soru"]] + ara_geri(b["ara"])]   # Kemal ara soruları onaylayınca: konu dosyasında "araSes": true
        for t in metinler:
            t = ses_metin(t)
            if "[[" in t: print(f"uyarı: {kod} {d['id']}: [[ ]] içeren metin ses üreticide düz okunur: {t[:50]}")
            m[h_of(anah, t)] = t
    return cfg, m


def okunus(s):
    """Ücretli sese giden metin: işaretli sayılar sözle (defter.js mathSay'in işaret kuralları; Matematik İzle soruları "8 − (−3)").
    Yalnız API'ye giden metni değiştirir; dosya anahtarı (h_of) ilk metinden, bu yüzden var olan sesler etkilenmez."""
    s = re.sub(r"(^|[\s(=:,;])[-−](\d)", r"\1eksi \2", s); s = re.sub(r"(^|[\s(=:,;])\+(\d)", r"\1artı \2", s)
    s = re.sub(r"\s=\s", " eşittir ", s); s = re.sub(r"(\d)\s[-−]\s", r"\1 eksi ", s)
    return re.sub(r"(\d|\))\s\+\s", r"\1 artı ", s)


def istek(cfg, metin, bicim, talimat=True):
    govde = {"model": cfg["model"], "input": okunus(metin), "voice": cfg["ses"], "response_format": bicim}
    if talimat and cfg.get("talimat"): govde["instructions"] = cfg["talimat"]
    r = urllib.request.Request(API, data=json.dumps(govde).encode("utf-8"), method="POST", headers={
        "Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"], "Content-Type": "application/json",
        "HTTP-Referer": "https://ela7dersleri.netlify.app", "X-Title": "Ela7 ders defteri sesleri"})
    with urllib.request.urlopen(r, timeout=120) as y:
        return y.read(), y.headers.get("Content-Type", "")


def pcm_wav(pcm, hz=24000):   # ham PCM (16 bit, tek kanal; Gemini TTS 24 kHz) → WAV
    import struct
    return b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, hz, hz * 2, 2, 16) + b"data" + struct.pack("<I", len(pcm)) + pcm


BAS_MS = 250   # her dosyanın başında en az bu kadar sessizlik (Kemal: ilk kelimenin başı yutuluyordu; ses çıkışı uyanırken ilk ~0,1 sn kayboluyor)


def bas_sessizlik(yol):
    """Baştaki sessizlik BAS_MS'den kısaysa tamamlar (tekrar çalıştırmak zararsız). Değiştiyse True."""
    import re
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", yol, "-af", "silencedetect=n=-40dB:d=0.02", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"silence_(start|end): ([\d.]+)", o)
    bas = float(m[1][1]) * 1000 if len(m) > 1 and m[0] == ("start", "0") else 0.0
    ek = int(BAS_MS - bas)
    if ek < 20: return False
    gecici = yol + ".tmp.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", yol, "-af", f"adelay={ek}:all=1", "-ac", "1", "-b:a", "64k", gecici], check=True)
    os.replace(gecici, yol); return True


def uret_bir(cfg, metin, hedef):
    son_hata = None
    for bicim in ("mp3", "wav", "pcm"):
        for talimat in (True, False):
            if not talimat and not cfg.get("talimat"): continue
            for deneme in range(3):
                try:
                    veri, tur = istek(cfg, metin, bicim, talimat)
                    if len(veri) < 200: raise ValueError(f"ses çok kısa ({len(veri)} bayt)")
                    if bicim == "pcm": veri = pcm_wav(veri)
                    with tempfile.NamedTemporaryFile(suffix=".mp3" if bicim == "mp3" else ".wav", delete=False) as f:
                        f.write(veri); ham = f.name
                    # hepsi aynı biçime: tek kanal, 64 kbps mp3 (tarayıcıların hepsi çalar, dosya küçük)
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", ham, "-ac", "1", "-b:a", "64k", hedef], check=True)
                    os.unlink(ham); bas_sessizlik(hedef)
                    return
                except urllib.error.HTTPError as e:
                    son_hata = f"HTTP {e.code}: {e.read()[:300]!r}"
                    if e.code in (400, 404, 415, 422): break          # bu biçim/talimat desteklenmiyor: sıradakini dene
                    if e.code in (401, 402, 403): raise SystemExit(f"OpenRouter reddetti ({son_hata}). Anahtarı ve bakiyeyi kontrol et.")
                    time.sleep(3 * (deneme + 1))
                except Exception as e:   # ağ, ffmpeg
                    son_hata = repr(e); time.sleep(3 * (deneme + 1))
    raise RuntimeError(son_hata)


def main():
    if "--bas" in sys.argv:   # var olan dosyaların başına sessizlik (API'siz, ücretsiz)
        n = sum(bas_sessizlik(p) for p in glob.glob(os.path.join(KOK, "public", "*", "ses", "*.mp3")))
        print(f"Baş sessizliği eklenen dosya: {n}"); return
    say = "--say" in sys.argv
    dersler = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(KOK, "public", "*", "ders.json")))
    anah_var = bool(os.environ.get("OPENROUTER_API_KEY"))
    if not say and not anah_var:
        print("OPENROUTER_API_KEY yok: ses üretilmedi. (GitHub → Settings → Secrets and variables → Actions → OPENROUTER_API_KEY)")
        return
    toplam_uretilen, hatalar = 0, []
    for kod in dersler:
        cfg, m = gerekli(kod)
        if not cfg: continue
        klasor = os.path.join(KOK, "public", kod, "ses"); os.makedirs(klasor, exist_ok=True)
        var = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(klasor, "*.mp3"))}
        eksik = [h for h in m if h not in var]
        print(f"{kod}: {len(m)} cümle gerekli, {len(eksik)} eksik, eksik karakter {sum(len(m[h]) for h in eksik)} · ses {anahtar(cfg)}")
        if say: continue
        for h in eksik:
            if toplam_uretilen >= EN_COK: print(f"Sınır ({EN_COK}) doldu; kalanlar bir sonraki çalışmada."); break
            try:
                uret_bir(cfg, m[h], os.path.join(klasor, h + ".mp3")); var.add(h); toplam_uretilen += 1
                print(f"  ✓ {m[h][:70]}")
            except RuntimeError as e:
                hatalar.append(f"{kod}: {m[h][:50]} → {e}"); print(f"  ✗ {m[h][:50]} → {e}")
        koru = set(gerekli(kod, kartlar=True)[1]) if cfg.get("kartlar") == "koru" else set()   # Fen: önceden üretilmiş kart sesleri kalır
        for h in var - set(m) - koru:   # ses değişti ya da metin değişti: artık kullanılmayan dosyalar
            os.unlink(os.path.join(klasor, h + ".mp3")); var.discard(h)
        liste = {"anahtar": anahtar(cfg), "uzanti": "mp3", "dosyalar": {h: 1 for h in sorted(var & (set(m) | koru))}}
        open(os.path.join(klasor, "liste.json"), "w", encoding="utf-8").write(json.dumps(liste, ensure_ascii=False, indent=0) + "\n")
    print(f"Üretilen: {toplam_uretilen}" + (f" · hata: {len(hatalar)}" if hatalar else ""))
    if hatalar and not toplam_uretilen: sys.exit(1)


if __name__ == "__main__":
    main()
