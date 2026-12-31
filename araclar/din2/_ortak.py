"""Din Kültürü 2. dönem (din2) konu betiklerinin ortak yardımcıları (31 Aralık 2026). JSON'lar bu betiklerden üretilir, elle düzenlenmez. Kurallar: docs/izle.md "Din Kültürü 2. dönem"."""
import os, runpy
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_O = runpy.run_path(os.path.join(K, "araclar", "own2", "_ortak.py")); S, _yaz = _O["S"], _O["yaz"]
M = {k: v for k, v in runpy.run_path(os.path.join(K, "araclar", "izle", "din2", "_medine.py")).items() if not k.startswith("__")}
def V(ad, svg, aciklama, ek, akilda, soru, **k): return {"ad": ad, "svg": svg, "aciklama": aciklama, "ek": ek, "akilda": akilda, **k, "soru": soru}
def yaz(no, KONU): _yaz(no, KONU, ders="din2")
