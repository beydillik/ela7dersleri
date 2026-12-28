"""u9k1–u9k4 İzle dosyalarının ortak başlangıcı: _alan.py + kısa yazı yardımcıları."""
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_alan.py")).items() if not k.startswith("__")})
SY = lambda id_, x, y, t, r=ACIK, s=22, gizli=True: yazi(id_, x, y, t, r, s, "iz-gizli" if gizli else "")
T_ = lambda x, y, t, r=ACIK, s=18: yazi(None, x, y, t, r, s)
soru = lambda *L, s=30: "<g id='soruOrn' class='iz-gizli'>" + "".join(yazi(None, 200, round(135 + (i - (len(L) - 1) / 2) * s * 1.5, 1), t, ACIK, s) for i, t in enumerate(L)) + "</g>"
def sec(ids, y, L, w=110, cls="iz-gizli", s=19, x0=None):
    """Dokunulacak karolar; aralarında 24 birim boşluk."""
    x0 = x0 if x0 is not None else 186 - (len(L) * w + (len(L) - 1) * 24) / 2
    return "".join(tikla(i, x0 + k * (w + 24), y, w, 40, karo(x0 + k * (w + 24), y, w, t, MOR, 40, s), cls) for k, (i, t) in enumerate(zip(ids, L)))
