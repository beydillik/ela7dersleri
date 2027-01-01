"""Sonradan animasyon eklenen mat2 konularının (u5k2, u6k7, u8k9, u9k5; 1 Ocak 2027) ortak yardımcıları. Temel parçalar _ort9.py'den."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ort9.py")).items() if not k.startswith("__")})
def gez(ads, yer):
    """Pisi'yi adım sırası → (x, y) yerlerine gezdirir; son adımda köşesine döner. Yol çizgilerini (görünmez) döndürür."""
    cur, out = PB, ""
    for i, (x, y) in {**yer, len(ads) - 1: PB}.items():
        if (x, y) == cur: continue
        out += kay(f"y-g{i}", *cur, x, y, (cur[0] + x) / 2, min(cur[1], y) - 26); ads[i]["yol"] = {"n": "pisi", "p": [f"y-g{i}"]}; cur = (x, y)
    return out
def kayan(id_, ic, a=(1, 0, 0, 1, 0, 0), b=(1, 0, 0, 1, 0, 0), cls="", tik=False):
    """Afin geçişli grup: sinif {id: '+b'} ile a dönüşümünden b'ye kayar."""
    m = lambda t: "matrix(" + ",".join(f"{v:.4g}" for v in t) + ")"
    return f"<g id='{id_}' class='iz-afin{' ' + cls if cls else ''}' style='--a:{m(a)};--b:{m(b)}'" + (" data-tik='1'" if tik else "") + f">{ic}</g>"
def uzar(id_, ic, x0, k0=.001, k1=1, cls=""):
    """x0 kenarı sabit kalarak k0 oranından k1 oranına uzayan parça."""
    return kayan(id_, ic, (k0, 0, 0, 1, x0 * (1 - k0), 0), (k1, 0, 0, 1, x0 * (1 - k1), 0), cls)
def orn(*ic): return grup("soruOrn", "".join(ic), "iz-gizli")
def bolum(baslik, etiket, ic, ads, yer, ozet, sor, ara=None):
    b = {"baslik": baslik, "sahne": svg(etiket, ic + gez(ads, yer) + pisi(*PB)), "adimlar": ads, "ozet": ozet, "sor": sor}
    if ara: b["ara"] = ara
    return b
