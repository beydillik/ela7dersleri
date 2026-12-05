"""Ses denemesi (5 Aralık 2026, Kemal'in onayı): aynı 5 Sosyal cümlesini Gemini (Pusula'nın sesi) ve Piper'ın Türkçe
sesleriyle (düz + iki rötuş) üretir; Edge'in Ahmet/Emel sesleri sayfada canlı denenir. Sayfa: public/deneme/ses.html
GitHub Action çalıştırır: .github/workflows/ses-deneme.yml (bu klasör değişince). Çıktı: public/deneme/ses/*.mp3 + liste.json
Piper: açık kaynak, ücretsiz (https://pypi.org/project/piper-tts/); sesler Hugging Face rhasspy/piper-voices.
Gemini: OPENROUTER_API_KEY yoksa atlanır. Maliyet: 5 cümle, birkaç sent.
"""
import json, os, subprocess, sys, tempfile

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(KOK, "araclar", "ses"))
import uret as SES   # uret_bir (OpenRouter), bas_sessizlik

CIKTI = os.path.join(KOK, "public", "deneme", "ses")
CUMLELER = [
    "26 Ağustos 1071'de Malazgirt Savaşı yapıldı. Bu savaştan sonra Anadolu'da Türk beylikleri kuruldu.",
    "Orhan Bey Dönemi'nde Bursa fethedildi ve başkent oldu. I. Murad Dönemi'nde Edirne fethedildi ve başkent oldu.",
    "Fatih Sultan Mehmed 1453'te İstanbul'u fethetti ve şehir başkent oldu.",
    "Tarih, bir milletin ortak hafızasıdır. Akılda kalsın: Tarih, ortak hafızamız.",
    "Harika, dikkatle dinledin! Şimdi soruya geçelim: Osmanlı Beyliği nerede kuruldu?",
]
PIPER = ["tr_TR-fahrettin-medium", "tr_TR-dfki-medium", "tr_TR-fettah-medium"]
# Rötuşlar (ffmpeg): perde yükseltme (tempo korunur) ve hafif metalik "robot" tını
ROTUS = {
    "duz": None,
    "ince": "aresample=22050,asetrate=24696,aresample=22050,atempo=0.8929",                       # perde ×1,12
    "robot": "aresample=22050,asetrate=23373,aresample=22050,atempo=0.9434,aecho=0.8:0.85:7:0.35",  # perde ×1,06 + kısa yankı
}


# Ana dalda olmayan sesler: depo geçmişindeki sürümlerden (fahrettin 2083514 commit'inde; diğerleri PR dallarında olabilir)
HF = "https://huggingface.co/rhasspy/piper-voices/resolve/{ref}/tr/tr_TR/{ad}/medium/{v}{uz}"
REFS = ["2083514c726ed4e54d15dbf8d86285d6059642f0", "refs%2Fpr%2F5", "refs%2Fpr%2F6", "main"]


def yedek_indir(v, dizin):
    import urllib.request
    ad = v.split("-")[1]
    for ref in REFS:
        try:
            for uz in (".onnx.json", ".onnx"):
                urllib.request.urlretrieve(HF.format(ref=ref, ad=ad, v=v, uz=uz), os.path.join(dizin, v + uz))
            print("Piper sesi yedek adresten:", v, ref); return
        except Exception as e:
            for uz in (".onnx.json", ".onnx"):
                if os.path.exists(os.path.join(dizin, v + uz)): os.unlink(os.path.join(dizin, v + uz))
            print("  denendi:", ref, e)


def mp3(kaynak, hedef, filtre=None):
    k = ["ffmpeg", "-y", "-loglevel", "error", "-i", kaynak]
    if filtre: k += ["-af", filtre]
    subprocess.run(k + ["-ac", "1", "-b:a", "64k", hedef], check=True)
    SES.bas_sessizlik(hedef)


def main():
    os.makedirs(CIKTI, exist_ok=True)
    liste = {"cumleler": CUMLELER, "kaynaklar": []}
    # 1) Gemini: Pusula'nın sesi (sos1 ders.json → bot.ses)
    cfg = json.load(open(os.path.join(KOK, "public", "sos1", "ders.json"), encoding="utf-8"))["bot"]["ses"]
    if os.environ.get("OPENROUTER_API_KEY"):
        try:
            for i, c in enumerate(CUMLELER): SES.uret_bir(cfg, c, os.path.join(CIKTI, f"gemini-{i}.mp3"))
            liste["kaynaklar"].append({"id": "gemini", "ad": f"Gemini · {cfg['ses']} (Pusula'nın şu anki sesi)", "ucret": "ücretli (konu başına ≈ $0,07–0,10)"})
        except Exception as e: print("Gemini atlandı:", e)
    else: print("OPENROUTER_API_KEY yok: Gemini atlandı")
    # 2) Piper: her ses düz + rötuşlu
    sesdir = tempfile.mkdtemp()
    for v in PIPER:
        r = subprocess.run([sys.executable, "-m", "piper.download_voices", "--download-dir", sesdir, v], capture_output=True, text=True)
        model = os.path.join(sesdir, v + ".onnx")
        if not os.path.exists(model): yedek_indir(v, sesdir)
        if not os.path.exists(model): print("Piper sesi indirilemedi:", v, r.stderr[-300:]); continue
        ad = v.split("-")[1].capitalize()
        for i, c in enumerate(CUMLELER):
            wav = os.path.join(sesdir, f"{v}-{i}.wav")
            subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", wav, "--sentence-silence", "0.25", "--", c], check=True)
            for rid, f in ROTUS.items(): mp3(wav, os.path.join(CIKTI, f"piper-{ad.lower()}-{rid}-{i}.mp3"), f)
        for rid, etiket in (("duz", "düz"), ("ince", "rötuş: ince"), ("robot", "rötuş: robot")):
            liste["kaynaklar"].append({"id": f"piper-{ad.lower()}-{rid}", "ad": f"Piper · {ad} ({etiket})", "ucret": "ücretsiz"})
    json.dump(liste, open(os.path.join(CIKTI, "liste.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Kaynaklar:", [k["id"] for k in liste["kaynaklar"]])


if __name__ == "__main__":
    main()
