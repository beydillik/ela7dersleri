# Sosyal u3k3 — İstanbul'un Fethi · İzle verisi (kitap s. 96–102)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu; metin "[s. 95]"–"[s. 102]" arası):
#   s. 96: Harita 3.6 (Doğu Roma toprakları Osmanlı toprakları arasında); II. Murad'ın vefatından sonra II. Mehmed 1451'de tahta;
#          cihan devleti yolunda önemli adımlar, en önemlisi İstanbul'un fethi; II. Murad döneminde mali ve siyasi ortam hazırlanmıştı;
#          jeopolitik açıdan çok önemli gördüğü İstanbul'un fethi için hazırlıklar.
#   s. 97: Bilgi Kutusu (münevver kişilik: öğrenmeye meraklı, Arapça-Farsça-Yunanca-İtalyanca, fetihten sonra bilim ve kültür merkezi,
#          sekiz medreseli Sahn-ı Seman, bilim insanlarını ağırlama, "Avnî" mahlası); fethin 5 nedeni (toprak bütünlüğü, İpek Yolu,
#          Doğu Roma'nın Avrupa devletleriyle iş birliği, beylikleri kışkırtma, hadis) ve siyasi/ekonomik/dinî gruplaması (kavram kartıyla aynı).
#   s. 98: Osmanlı'nın hazırlıkları (diplomatik antlaşmalarla sınır güvenliği, mühimmat ve erzak, kara ve denizden eş zamanlı saldırı planı;
#          Yıldırım Bayezid'in Anadolu Hisarı'nın karşısına Rumeli Hisarı; düzenli ve disiplinli kara ordusu; mancınık, kuşatma kuleleri, lağımcı birlikler;
#          Macar ustabaşı Urban'a şahi topları, çok sayıda gemi).
#   s. 99: Doğu Roma'nın hazırlıkları (üç katmanlı surlar onarıldı, kapılar ve kuleler güçlendirildi, hendekler temizlendi; Avrupa'dan yardım istendi,
#          az sayıda Haçlı askeri geldi; 8-9 bin kişilik kuvvet; yiyecek ve mühimmat stoku; Haliç girişine demir zincir; grejuva (Rum ateşi)).
#   s. 101: kuşatma (6 Nisan 1453, Haliç'ten Marmara'ya surların önü; teslim istendi, Konstantin reddetti; top ateşi, savaş kuleleri, ilk saldırılar sonuçsuz;
#          9 Nisan zinciri aşma girişimi başarısız, moral bozuldu; Akşemsettin'in manevi desteği; Galata surları önünden kızaklarla Haliç'e; gece boyunca;
#          Haliç'teki üstünlük ve gelmeyen yardım savunmayı zor durumda bıraktı; teslim çağrısı yine reddedildi; 29 Mayıs son büyük hücum; 53 gün);
#          sonuçlar (Türk tarihi: Fatih unvanı, başkent, toprakların birleşmesi ve güvenliği, Balkanlarda fetihler güvenle sürdü, İpek Yolu;
#          Dünya tarihi: ≈1000 yıllık Doğu Roma yıkıldı, İslam dünyasında saygınlık, Avrupa yeni ticaret yolları aradı, büyük toplar feodal sistemi zayıflattı,
#          İstanbul'u terk eden bilim insanları İtalya'da Rönesans'ın başlamasında etkili oldu).
# Bilerek alınmayanlar (etkinlik ya da test soruları): s. 99–100 grup etkinliği ve Harita 3.7 soruları, s. 101 manşet sorusu, s. 102 Kaynak Ç
#   (Fatih'in İstanbul'a girişi — test sorusu istimalet), karekod videosu.
# Kitap dışı basitleştirmeler:
#   "Boğaz'ın Anadolu yakasında" (Anadolu Hisarı'nın yeri) ve "konumu bakımından" (jeopolitik) — kelimenin sade açıklaması. Haritalar ve İstanbul planı sadeleştirilmiş, ölçeksiz ("kabaca gösteriyoruz").
#   İpek Yolu, Avrupa iş birliği ve kışkırtma okları yalnız gösterim. Hisar, top, mancınık, kule, çadır, kızak yolu ve gece karartması yalnız resimde.
#   Padişah, imparator, hoca ve askerler yüzsüz simge figür; tuğra, sancak, bayrak çizilmez. Fetih sonunda şehir yeşil parıltıyla gösterilir.

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})

PB = gorunum(18, 38, 46.5, 36.2, 0, 400, 24, 300)
_osm_b = [(21.0, 42.0), (21.2, 42.9), (22.8, 43.4), (25.5, 43.4), (27.7, 42.7), (28.0, 42.0), (27.8, 41.65), (27.7, 40.95), (27.5, 40.97), (27.1, 40.6),
          (26.67, 40.41), (26.2, 40.05), (26.1, 40.6), (25.0, 40.95), (24.0, 40.8), (22.9, 40.55), (22.0, 40.4), (21.0, 40.9)]
_osm_a = [(26.2, 39.4), (26.4, 40.12), (27.3, 40.4), (28.6, 40.4), (29.1, 40.43), (29.3, 40.9), (29.6, 41.17), (31.4, 41.3), (32.2, 41.2), (33.2, 40.6),
          (33.3, 39.5), (31.6, 38.7), (31.2, 37.6), (30.1, 37.6), (29.4, 38.6), (28.3, 39.1), (27.0, 39.0)]
_roma = [(27.5, 40.9), (27.6, 41.75), (28.3, 41.7), (29.4, 41.3), (29.4, 40.85)]


def kitap(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-14,-9 L0,-6 L14,-9 L14,9 L0,12 L-14,9 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1.2'/>"
            "<path d='M0,-6 L0,12' stroke='#1b2340' stroke-width='1.2'/><path d='M-10,-3 L-3,-2 M-10,1 L-3,2 M3,-2 L10,-3 M3,2 L10,1' stroke='#9fb0e0' stroke-width='1.2'/></g>")


def balon(x, y, s, w=60, renk="#f4f6fb", yazi="#1b2340", boy=10):
    return (f"<g transform='translate({x} {y})'><rect x='{-w / 2}' y='-11' width='{w}' height='20' rx='9' fill='{renk}' stroke='#1b2340' stroke-width='1'/>"
            f"<text y='3.5' text-anchor='middle' fill='{yazi}' font-size='{boy}' font-weight='700'>{s}</text></g>")


def medrese(x, y):
    return (f"<g transform='translate({x} {y})'><rect x='-22' y='-8' width='44' height='16' fill='#e9dcb5' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<path d='M{a},8 L{a},2 A2.6,2.6 0 0 1 {a + 5.2},2 L{a + 5.2},8' fill='#7e5a10'/>" for a in (-20, -14.5, -9, -3.5, 2, 7.5, 13, 18.5 - 1.3))
            + "<path d='M-6,-8 A6,6 0 0 1 6,-8 Z' fill='#9fb0e0' stroke='#1b2340' stroke-width='1'/></g>")


def parsomen(x, y, s, w=52):
    return (f"<g transform='translate({x} {y})'><rect x='{-w / 2}' y='-12' width='{w}' height='24' rx='3' fill='#f3e3b5' stroke='#7e5a10' stroke-width='1.2'/>"
            f"<circle cx='{-w / 2}' cy='0' r='4' fill='#e0c88a' stroke='#7e5a10'/><circle cx='{w / 2}' cy='0' r='4' fill='#e0c88a' stroke='#7e5a10'/>"
            f"<text y='4' text-anchor='middle' fill='#5a3d0c' font-size='10' font-style='italic' font-weight='700'>{s}</text></g>")


def hisar(x, y, id_, gizli=False, tik=False):
    c = " class='iz-gizli'" if gizli else ""
    t = " data-tik='1'" if tik else ""
    return (f"<g id='{id_}'{c}{t}><rect x='{x - 14}' y='{y - 14}' width='28' height='28' fill='#000' fill-opacity='0'/>"
            f"<rect x='{x - 10}' y='{y - 6}' width='20' height='12' fill='#bfae86' stroke='#1b2340' stroke-width='1'/>"
            f"<rect x='{x - 4}' y='{y - 13}' width='8' height='19' fill='#cbbb92' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<rect x='{x + a}' y='{y - 9}' width='3' height='3' fill='#bfae86' stroke='#1b2340' stroke-width='.7'/>" for a in (-10, -5.5, 3, 7))
            + f"<rect x='{x - 3}' y='{y - 16}' width='2' height='3' fill='#cbbb92' stroke='#1b2340' stroke-width='.6'/><rect x='{x + 1}' y='{y - 16}' width='2' height='3' fill='#cbbb92' stroke='#1b2340' stroke-width='.6'/>"
            f"<path d='M{x - 2},{y + 6} L{x - 2},{y + 1} A2,2 0 0 1 {x + 2},{y + 1} L{x + 2},{y + 6} Z' fill='#3d2b1f'/></g>")


def top(x, y, s=1.0, ates=False):
    a = "<circle cx='22' cy='-3' r='4' fill='#ffd166'/><circle cx='27' cy='-3' r='2.6' fill='#ff9f43'/>" if ates else ""
    return (f"<g transform='translate({x} {y}) scale({s})'><rect x='-16' y='-8' width='34' height='10' rx='5' fill='#5c5f6b' stroke='#1b2340' stroke-width='1.2'/>"
            "<circle cx='-6' cy='5' r='6' fill='#6b4a2b' stroke='#1b2340' stroke-width='1.2'/><circle cx='-6' cy='5' r='1.6' fill='#1b2340'/>"
            f"<rect x='-20' y='-6' width='5' height='6' rx='2' fill='#3f424b'/>{a}</g>")


def kule(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-7,10 L-5,-14 L5,-14 L7,10 Z' fill='#9c5b2e' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-5,-6 L5,-6 M-6,2 L6,2' stroke='#5a3214' stroke-width='1'/><path d='M-8,-14 L8,-14 L8,-18 L-8,-18 Z' fill='#b8743f' stroke='#1b2340' stroke-width='1'/>"
            "<circle cx='-5' cy='11' r='3' fill='#3d2b1f'/><circle cx='5' cy='11' r='3' fill='#3d2b1f'/></g>")


def mancinik(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-10,6 L10,6 M-6,6 L0,-4 L6,6' stroke='#6b4a2b' stroke-width='2.2' fill='none' stroke-linecap='round'/>"
            "<path d='M-12,-12 L10,2' stroke='#9c5b2e' stroke-width='2.4' stroke-linecap='round'/><circle cx='-13' cy='-13' r='3' fill='#7d8bb8'/></g>")


def cuval(x, y):
    return (f"<g transform='translate({x} {y})'><path d='M-7,8 Q-10,-2 -4,-6 L4,-6 Q10,-2 7,8 Z' fill='#d9b77a' stroke='#1b2340' stroke-width='1'/>"
            "<path d='M-4,-6 L-2,-9 L2,-9 L4,-6' fill='none' stroke='#1b2340' stroke-width='1'/></g>")


def kadirga(s=1.0, renk="#c0563a"):
    """Merkezi 0,0'da küçük kürekli gemi."""
    return (f"<g transform='scale({s})'><path d='M-16,0 L16,0 L12,6 L-12,6 Z' fill='#6b4a2b' stroke='#1b2340' stroke-width='1'/>"
            + "".join(f"<path d='M{a},5 L{a - 3},11' stroke='#3d2b1f' stroke-width='1'/>" for a in (-9, -4, 1, 6, 11))
            + f"<path d='M0,0 L0,-15' stroke='#3d2b1f' stroke-width='1.4'/><path d='M1,-14 L11,-3 L1,-3 Z' fill='{renk}' stroke='#1b2340' stroke-width='.6'/></g>")


def ordu(x, y, n=3, s=.5, renk="#c0563a"):
    return "".join(kisi2(x + i * 12 * s * 2, y, renk, s, sapka="migfer") for i in range(n))


def kisi2(x, y, govde, s=1.0, sapka=None, id_=None, tik=False, gizli=False, ek=""):
    """Yüzsüz simge figür (ayaklar x, y). sapka: 'kulah', 'migfer', 'sarik', 'tac' (taç değil: sade başlık) ya da None."""
    i = f" id='{id_}'" if id_ else ""
    t = " data-tik='1'" if tik else ""
    c = " class='iz-gizli'" if gizli else ""
    sp = {"kulah": "<path d='M-6,-36 L0,-54 L6,-36 Z' fill='#8b5a2b' stroke='#1b2340' stroke-width='1'/>",
          "migfer": "<path d='M-8,-33 Q0,-46 8,-33 Z' fill='#9aa4b8' stroke='#1b2340' stroke-width='1'/>",
          "kavuk": "<path d='M-8,-35 Q-9,-48 0,-49 Q9,-48 8,-35 Z' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/><path d='M-8,-36 L8,-36' stroke='#d9a441' stroke-width='2'/>",
          "sarik": "<ellipse cx='0' cy='-37' rx='8.5' ry='4.5' fill='#f4f6fb' stroke='#1b2340' stroke-width='1'/>"}.get(sapka, "")
    hit = "<rect x='-16' y='-58' width='32' height='60' fill='#000' fill-opacity='0'/>" if tik else ""
    return (f"<g{i}{t}{c} transform='translate({x} {y}) scale({s})'>{hit}<path d='M-11,0 Q-12,-24 0,-25 Q12,-24 11,0 Z' fill='{govde}' stroke='#1b2340' stroke-width='1'/>"
            f"<circle cy='-31' r='7' fill='#e9cfa8' stroke='#1b2340' stroke-width='1'/>{sp}{ek}</g>")


# ---------- İstanbul planı (sadeleştirilmiş; ekran koordinatı) ----------
_MARMARA = "M0,258 L120,262 L180,256 L232,244 L262,226 L276,224 L300,232 L330,250 L400,246 L400,300 L0,300 Z"
_BOGAZ = "M262,226 L270,196 L280,160 L288,124 L298,86 L310,48 L318,20 L352,20 L342,52 L330,90 L320,128 L312,164 L306,198 L300,232 Z"
_HALIC = "M270,196 L244,180 L214,162 L184,146 L158,134 L144,128 L141,135 L160,144 L186,158 L216,176 L246,196 L266,214 Z"
_SEHIR = "M266,214 L246,196 L216,176 L186,158 L160,144 L146,138 L132,200 L120,260 L180,256 L232,244 L262,226 Z"
_SUR = "M146,138 L132,200 L120,260"
_KARA_YOL = "M286,148 L264,124 L238,114 L206,118 L186,136 L178,149"


def istanbul(kl, hisar_r=True, tik_sur=False, tik_galata=False, tik_hisar=False):
    ts = " data-tik='1'" if tik_sur else ""
    tg = " data-tik='1'" if tik_galata else ""
    return (f"<clipPath id='{kl}'><rect width='400' height='300' rx='22'/></clipPath><g clip-path='url(#{kl})'>"
            f"<rect width='400' height='300' fill='{KARA}'/>"
            f"<path d='{_MARMARA}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='1.2'/>"
            f"<path d='{_BOGAZ}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='1.2'/>"
            f"<path id='halic' d='{_HALIC}' fill='{DENIZ}' stroke='{KIYI}' stroke-width='1.2'/>"
            f"<path id='sehir' d='{_SEHIR}' fill='#eadfbd' stroke='#9c8a5a' stroke-width='1.6'/>"
            + "".join(f"<rect x='{x}' y='{y}' width='7' height='6' fill='#d3c193' stroke='#9c8a5a' stroke-width='.6'/>"
                      for x, y in ((170, 200), (190, 190), (210, 205), (200, 225), (230, 215), (160, 230), (180, 240), (150, 205), (225, 232), (245, 210)))
            + f"<g id='sur'{ts}><path d='{_SUR}' stroke='#000' stroke-opacity='0' stroke-width='18' fill='none'/>"
            f"<path d='{_SUR}' stroke='#7d6b45' stroke-width='3.4' fill='none' stroke-linejoin='round'/></g>"
            f"<g id='galata'{tg}><path d='M216,160 L222,138 L248,135 L264,160 L268,192 L244,178 Z' fill='#c9b48a' fill-opacity='.55' stroke='#7d6b45' stroke-width='2.4' stroke-linejoin='round'/>"
            "<rect x='238' y='146' width='7' height='14' fill='#bfae86' stroke='#1b2340' stroke-width='.8'/><path d='M236.5,146 L241.5,139 L246.5,146 Z' fill='#7d8bb8' stroke='#1b2340' stroke-width='.8'/></g>"
            + hisar(288, 84, "h-rumeli", gizli=not hisar_r, tik=tik_hisar) + hisar(340, 92, "h-anadolu", tik=tik_hisar)
            + "</g>"
            + lbl("y-avrupa", 190, 54, ["Avrupa yakası"], boy=11, renk="#5a4a2a", kalin=True, gizli=False).replace("stroke='#1b2340'", "stroke='#f2ead2'")
            + lbl("y-anadolu", 372, 170, ["Anadolu", "yakası"], boy=11, renk="#5a4a2a", gizli=False).replace("stroke='#1b2340'", "stroke='#f2ead2'")
            + lbl("y-marmara", 318, 272, ["Marmara Denizi"], boy=11, renk="#dce8ff", kalin=False, gizli=False)
            + lbl("y-karadeniz", 336, 38, ["↑ Karadeniz"], boy=10, renk="#dce8ff", kalin=False, gizli=False)
            + lbl("y-ist", 196, 222, ["İSTANBUL"], boy=12, renk="#5a4a2a", gizli=False).replace("stroke='#1b2340'", "stroke='#eadfbd'")
            + lbl("e-halic", 168, 128, ["Haliç"], boy=11, renk="#fff", gizli=False)
            + lbl("e-galata", 232, 132, ["Galata"], boy=10, renk="#fff", gizli=False)
            + lbl("e-plan", 392, 296, ["Plan sadeleştirilmiştir."], boy=8.5, renk="#dce8ff", kalin=False, gizli=False, anc="end"))


def baslik(id_, s):
    return "<rect width='400' height='24' fill='#1b2340' fill-opacity='.85'/>" + lbl(id_, 200, 17, [s], boy=13, renk="#ffd166", gizli=False)


# ---------- Bölüm 1: II. Mehmed ----------
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='II. Mehmed'>" + _ZEMIN
    + "<rect x='12' y='32' width='376' height='256' rx='16' fill='#2c3866'/>"
    + zaman(3)
    + "<circle id='p-hale' cx='84' cy='150' r='54' fill='#3b4a82'/>"
    + kisi2(84, 200, "#b03a48", 2.0, sapka="kavuk", id_="p-mehmed")
    + "<rect x='26' y='212' width='116' height='26' rx='8' fill='#1b2340' stroke='#ffd166'/>"
    + "<text x='84' y='230' text-anchor='middle' fill='#fff' font-size='13' font-weight='700'>II. Mehmed</text>"
    + lbl("e-1451", 84, 256, ["1451: tahta çıktı"], boy=12, renk="#ffd166")
    + lbl("e-murad", 84, 276, ["II. Murad’ın oğlu"], boy=10.5, renk="#c9d3f2", kalin=False)
    + "<g id='ortam' class='iz-gizli'>" + kese(170, 70) + parsomen(220, 70, "hazır") + "</g>"
    + lbl("e-ortam", 300, 75, ["mali ve siyasi", "ortam hazır"], boy=10.5, renk="#c9d3f2")
    + "<g id='merak' class='iz-gizli'>" + kitap(180, 118) + "</g>"
    + lbl("e-merak", 268, 122, ["öğrenmeye meraklı"], boy=12, renk="#b8ffd6")
    + "<g id='diller' class='iz-gizli'>" + balon(196, 152, "Arapça", 56) + balon(258, 152, "Farsça", 54) + balon(198, 176, "Yunanca", 60) + balon(266, 176, "İtalyanca", 64) + "</g>"
    + lbl("e-kultur", 340, 168, ["farklı", "kültürler"], boy=10.5, renk="#c9d3f2")
    + "<g id='sahn' class='iz-gizli'>" + medrese(204, 212) + "</g>"
    + lbl("e-sahn", 236, 216, ["Sahn-ı Seman: 8 medrese"], boy=10.5, renk="#fff", anc="start")
    + "<g id='avni' class='iz-gizli'>" + parsomen(204, 250, "Avnî") + "</g>"
    + lbl("e-avni", 240, 254, ["şiir yazdı: aydın (münevver)"], boy=10.5, renk="#fff", anc="start")
    + "<g id='ist' class='iz-gizli'><rect x='150' y='38' width='232' height='26' rx='9' fill='#1b2340' stroke='#ffd166' stroke-width='1.5'/>"
    "<text x='266' y='56' text-anchor='middle' fill='#ffd166' font-size='12' font-weight='700'>Hedef: İstanbul’un fethi</text></g>"
    + "</svg>"
)

# ---------- Bölüm 2: Fethin nedenleri ----------
_kis = [(29.0, 41.0), (31.5, 40.0), (33.8, 38.3)]
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Fethin nedenleri'>" + _ZEMIN
    + harita(PB, "kb2")
    + alan(PB, "osm-a", _osm_a, op=".65", gizli=False)
    + alan(PB, "osm-b", _osm_b, op=".65", gizli=False)
    + alan(PB, "roma", _roma, renk="#7d6bb0", op=".95", gizli=False)
    + leke(PB, "bey1", 34.6, 38.0, .9, .6, "#e07a3a") + leke(PB, "bey2", 33.9, 41.25, .7, .3, "#e07a3a")
    + denizler(PB)
    + ok(PB, "ipek", [(37.5, 38.4), (34.0, 39.6), (30.5, 40.6), (29.0, 41.05), (26.0, 42.0), (22.0, 42.6), (19.0, 42.9)], renk="#ffd166", w=2.6)
    + ok(PB, "avr1", [(19.5, 45.5), (24.0, 44.5), (27.8, 41.9)], renk="#e6dcff", w=2.4)
    + ok(PB, "avr2", [(19.0, 37.4), (23.5, 38.6), (27.6, 40.7)], renk="#e6dcff", w=2.4)
    + "<g id='kis' class='iz-gizli'>" + ok(PB, "kis1", [(29.1, 41.0), (31.5, 40.4), (33.4, 41.0)], renk="#ff6b6b", w=2.2, gizli=False)
    + ok(PB, "kis2", [(29.1, 40.9), (32.0, 39.4), (34.0, 38.3)], renk="#ff6b6b", w=2.2, gizli=False) + "</g>"
    + sehir(PB, "c-ist", 28.98, 41.01, "İstanbul", dy=22, yildiz=True, gizli=False)
    + "</g>"
    + baslik("t-neden", "FETHİN NEDENLERİ")
    + lbl("e-anadolu", 290, 222, ["Osmanlı (Anadolu)"], boy=11, renk="#b8ffd6", gizli=False)
    + lbl("e-balkan", 80, 92, ["Osmanlı (Balkanlar)"], boy=11, renk="#b8ffd6", gizli=False)
    + lbl("e-roma", 214, 148, ["Doğu Roma"], boy=11, renk="#e6dcff", gizli=False)
    + lbl("e-butun", 200, 278, ["toprak bütünlüğüne engel · siyasi"], boy=12, renk="#ffd166")
    + lbl("e-ipek", 200, 278, ["İpek Yolu (gösteriyoruz) · ekonomik"], boy=12, renk="#ffd166")
    + lbl("e-avr", 70, 150, ["Avrupa", "devletleriyle", "iş birliği"], boy=10.5, renk="#e6dcff")
    + lbl("e-kis", 200, 278, ["beylikleri kışkırtma · siyasi"], boy=12, renk="#ff9f9f")
    + "<g id='hadis' class='iz-gizli'><rect x='182' y='226' width='206' height='62' rx='10' fill='#1b2340' fill-opacity='.92' stroke='#ffd166'/>"
    "<text x='285' y='246' text-anchor='middle' fill='#fff' font-size='11' font-weight='700'>“İstanbul mutlaka</text>"
    "<text x='285' y='261' text-anchor='middle' fill='#fff' font-size='11' font-weight='700'>fethedilecektir.”</text>"
    "<text x='285' y='279' text-anchor='middle' fill='#c9d3f2' font-size='10'>Hz. Muhammed (sav)</text></g>"
    + lbl("e-dini", 92, 262, ["dinî dayanak"], boy=12, renk="#ffd166")
    + lbl("e-harita", 392, 40, ["Harita sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc="end")
    + "</svg>"
)

# ---------- Bölüm 3: Osmanlı'nın hazırlıkları ----------
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlının hazırlıkları'>" + _ZEMIN
    + istanbul("kb3", hisar_r=False, tik_hisar=True)
    + "<g id='diplo' class='iz-gizli'>" + parsomen(56, 50, "antlaşma", 70) + "</g>"
    + "<g id='erzak' class='iz-gizli'>" + cuval(28, 92) + cuval(44, 94) + cuval(60, 92) + kese(80, 94) + "</g>"
    + "<g id='plan' class='iz-gizli'><path class='iz-akis' d='M20,180 L104,190' stroke='#ffd166' stroke-width='3' fill='none'/>"
    "<path d='M96,184 L106,190 L96,197' stroke='#ffd166' stroke-width='3' fill='none' stroke-linecap='round'/>"
    "<path class='iz-akis' d='M110,286 L200,262' stroke='#ffd166' stroke-width='3' fill='none'/>"
    "<path d='M190,260 L201,262 L194,270' stroke='#ffd166' stroke-width='3' fill='none' stroke-linecap='round'/></g>"
    + lbl("e-plan2", 66, 140, ["karadan ve", "denizden", "aynı anda"], boy=10.5, renk="#ffd166")
    + "<path id='y-yardim' d='M330,24 L321,66' fill='none' stroke='none'/>"
    + "<g id='yardim' class='iz-gizli' transform='translate(330 24)'>" + kadirga(.8, "#e6dcff") + "</g>"
    + "<g id='x-yardim' class='iz-gizli'><path d='M312,62 L332,80 M332,62 L312,80' stroke='#ff4d4d' stroke-width='4' stroke-linecap='round'/></g>"
    + lbl("l-anadolu", 362, 116, ["Anadolu", "Hisarı"], boy=10, renk="#fff")
    + lbl("l-rumeli", 256, 100, ["Rumeli", "Hisarı"], boy=10, renk="#fff")
    + "<g id='ordu' class='iz-gizli'>" + ordu(46, 176, 3) + ordu(40, 214, 3) + ordu(34, 252, 3) + "</g>"
    + "<g id='kusatma' class='iz-gizli'>" + mancinik(104, 160) + kule(96, 240) + "</g>"
    + lbl("e-kusatma", 66, 290, ["mancınık · kule · lağımcı"], boy=10, renk="#fff")
    + f"<g id='o-top' class='iz-gizli' data-tik='1'><rect x='80' y='186' width='44' height='26' fill='#000' fill-opacity='0'/>{top(104, 200, .9)}</g>"
    + lbl("e-sahi", 104, 180, ["şahi topu"], boy=11, renk="#ffd166")
    + "<g id='filo' class='iz-gizli'>" + "".join(f"<g transform='translate({x} {y})'>{kadirga(.7)}</g>" for x, y in ((136, 282), (168, 278), (200, 284), (232, 278))) + "</g>"
    + baslik("t-osm", "OSMANLI'NIN HAZIRLIKLARI")
    + "</svg>"
)

# ---------- Bölüm 4: Doğu Roma'nın savunması ----------
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Doğu Romanın savunması'>" + _ZEMIN
    + istanbul("kb4")
    + "<g id='sur3' class='iz-gizli'>"
    + "".join(f"<path d='M{146 - d},{138 + d * .2} L{132 - d},200 L{120 - d},{260 + d * .1}' stroke='#5b4a2a' stroke-width='2.6' fill='none'/>" for d in (0, 5, 10))
    + "".join(f"<rect x='{x - 4}' y='{y - 4}' width='8' height='8' fill='#bfae86' stroke='#1b2340' stroke-width='.8'/>" for x, y in ((142, 156), (136, 184), (130, 214), (124, 242))) + "</g>"
    + lbl("e-sur", 70, 150, ["üç katmanlı", "surlar onarıldı"], boy=10.5, renk="#fff")
    + "<g id='hendek' class='iz-gizli'><path d='M128,140 L114,200 L102,262' stroke='#5aa9e6' stroke-width='3' fill='none' stroke-dasharray='6 3'/>"
    "<path d='M124,140 L110,200 L98,262' stroke='#fff' stroke-opacity='0' stroke-width='14' fill='none'/></g>"
    + lbl("e-hendek", 64, 214, ["hendekler", "temizlendi"], boy=10.5, renk="#bfe3ff")
    + "<path id='y-hacli' d='M60,292 L176,262' fill='none' stroke='none'/>"
    + "<g id='hacli' class='iz-gizli' transform='translate(60 292)'>" + kadirga(.75, "#f4f6fb") + "</g>"
    + lbl("e-yardim", 92, 282, ["az sayıda Haçlı askeri"], boy=10.5, renk="#ffd166")
    + "<g id='asker' class='iz-gizli'>" + "".join(kisi2(x, y, "#7d6bb0", .42, sapka="migfer") for x, y in ((156, 176), (150, 206), (144, 236), (240, 226), (214, 182))) + "</g>"
    + lbl("e-asker", 196, 186, ["8-9 bin kişi"], boy=10.5, renk="#5a3d0c").replace("stroke='#1b2340'", "stroke='#eadfbd'")
    + "<g id='stok' class='iz-gizli'>" + cuval(186, 236) + cuval(198, 238) + cuval(210, 236) + "</g>"
    + lbl("e-stok", 232, 256, ["yiyecek, mühimmat"], boy=9.5, renk="#5a3d0c").replace("stroke='#1b2340'", "stroke='#eadfbd'")
    + "<g id='zincir' class='iz-gizli'><path d='M256,185 L256,207' stroke='#2a2f3d' stroke-width='5' stroke-linecap='round'/>"
    "<path d='M256,185 L256,207' stroke='#c9ced8' stroke-width='3' stroke-dasharray='3 2.4'/></g>"
    + lbl("e-zincir", 298, 206, ["demir", "zincir"], boy=10.5, renk="#fff")
    + "<g id='grej' class='iz-gizli'><path d='M214,262 Q218,252 214,246 Q224,252 222,262 Z' fill='#ff9f43' stroke='#c2410c' stroke-width='1'/>"
    "<path d='M222,264 Q226,256 223,250 Q232,256 230,264 Z' fill='#ffd166' stroke='#c2410c' stroke-width='1'/><path d='M208,266 Q220,262 236,266' stroke='#9ad1ff' stroke-width='1.6' fill='none'/></g>"
    + lbl("e-grej", 222, 286, ["grejuva (Rum ateşi)"], boy=10, renk="#ffd166")
    + baslik("t-dr", "DOĞU ROMA'NIN SAVUNMASI")
    + "</svg>"
)

# ---------- Bölüm 5: Kuşatma ve gemilerin karadan yürütülmesi ----------
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kuşatma'>" + _ZEMIN
    + istanbul("kb5", tik_sur=True, tik_galata=True, tik_hisar=True)
    + "<path d='M256,185 L256,207' stroke='#2a2f3d' stroke-width='5' stroke-linecap='round'/><path d='M256,185 L256,207' stroke='#c9ced8' stroke-width='3' stroke-dasharray='3 2.4'/>"
    + "<g id='ordu' class='iz-gizli'>" + ordu(84, 170, 2) + ordu(76, 210, 2) + ordu(66, 250, 2) + "</g>"
    + lbl("e-6nisan", 60, 120, ["6 Nisan 1453"], boy=12, renk="#ffd166")
    + "<g id='teslim' class='iz-gizli'>" + balon(64, 92, "Teslim et!", 70) + balon(208, 116, "Hayır.", 50, "#e6dcff") + "</g>"
    + "<g id='ates' class='iz-gizli'>" + top(70, 196, .8, ates=True)
    + "".join(f"<path class='iz-akis' d='M92,{y} L{126 + (230 - y) * .2:.0f},{y - 6}' stroke='#ff9f43' stroke-width='2.4' fill='none'/>" for y in (186, 196, 206)) + "</g>"
    + "<path id='y-zincir' d='M330,236 L270,200' fill='none' stroke='none'/>"
    + "<g id='deneme' class='iz-gizli' transform='translate(330 236)'>" + kadirga(.7) + "</g>"
    + "<g id='x-zincir' class='iz-gizli'><path d='M266,186 L282,202 M282,186 L266,202' stroke='#ff4d4d' stroke-width='3.6' stroke-linecap='round'/></g>"
    + lbl("e-9nisan", 330, 222, ["9 Nisan:", "zincir aşılamadı"], boy=10, renk="#fff")
    + "<g id='aksem' class='iz-gizli'>" + kisi2(26, 130, "#2f9e6e", .6, sapka="sarik") + "</g>"
    + lbl("e-aksem", 66, 78, ["Akşemsettin:", "manevi destek"], boy=10.5, renk="#b8ffd6")
    + f"<path id='rota' class='iz-gizli' d='{_KARA_YOL}' stroke='#ffd166' stroke-width='3' fill='none' stroke-dasharray='5 4'/>"
    + f"<path id='y-kara' d='{_KARA_YOL}' fill='none' stroke='none'/>"
    + "<rect id='gece' class='iz-gizli' width='400' height='300' rx='22' fill='#0b1030' fill-opacity='.45'/>"
    + "<g id='filo-k' class='iz-gizli' transform='translate(286 148)'>" + kadirga(.75) + "<g transform='translate(9 9)'>" + kadirga(.6) + "</g></g>"
    + lbl("e-kizak", 244, 100, ["kızaklarla, karadan"], boy=10.5, renk="#ffd166")
    + lbl("e-zor", 196, 252, ["savunma zor durumda"], boy=10.5, renk="#a3261c").replace("stroke='#1b2340'", "stroke='#eadfbd'")
    + lbl("e-29", 196, 252, ["29 Mayıs: son büyük hücum"], boy=10.5, renk="#a3261c").replace("stroke='#1b2340'", "stroke='#eadfbd'")
    + "<path id='fetih' class='iz-gizli' d='" + _SEHIR + "' fill='#57d68d' fill-opacity='.45' stroke='#2f9e6e' stroke-width='2'/>"
    + lbl("e-53", 196, 252, ["53 gün sonra: fetih"], boy=12, renk="#14532d").replace("stroke='#1b2340'", "stroke='#d6f5e3'")
    + baslik("t-kus", "KUŞATMA VE FETİH · 1453")
    + "</svg>"
)

# ---------- Bölüm 6: Fethin sonuçları ----------
_TR = ["II. Mehmed “Fatih” unvanını aldı", "İstanbul başkent oldu", "topraklar birleşti, güvenlik sağlandı", "İpek Yolu Osmanlı’ya geçti"]
_DU = ["≈1000 yıllık Doğu Roma yıkıldı", "İslam dünyasında saygınlık arttı", "Avrupa yeni ticaret yolları aradı", "feodal sistem zayıfladı", "bilim insanları İtalya’ya: Rönesans"]


def kart(id_, x, y, w, s, renk):
    return (f"<g id='{id_}' class='iz-gizli'><rect x='{x}' y='{y}' width='{w}' height='30' rx='8' fill='{renk}' fill-opacity='.22' stroke='{renk}'/>"
            f"<text x='{x + 8}' y='{y + 19}' fill='#fff' font-size='{9 if len(s) > 34 else 10.5}' font-weight='700'>{s}</text></g>")


S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Fethin sonuçları'>" + _ZEMIN
    + baslik("t-son", "İSTANBUL'UN FETHİNİN SONUÇLARI")
    + "<rect x='10' y='32' width='186' height='258' rx='14' fill='#24305a'/><rect x='204' y='32' width='186' height='258' rx='14' fill='#24305a'/>"
    + "<text x='103' y='52' text-anchor='middle' fill='#b8ffd6' font-size='12' font-weight='700'>Türk tarihi</text>"
    + "<text x='297' y='52' text-anchor='middle' fill='#bfe3ff' font-size='12' font-weight='700'>Dünya tarihi</text>"
    + "".join(kart(f"c{i}", 16, 62 + i * 38, 174, s, "#57d68d") for i, s in enumerate(_TR))
    + lbl("e-balkan", 103, 236, ["Balkanlarda fetihler", "güvenle sürdü"], boy=10, renk="#b8ffd6")
    + "".join(kart(f"d{i}", 210, 62 + i * 38, 174, s, "#5aa9e6") for i, s in enumerate(_DU))
    + "<g id='ozet' class='iz-gizli'><rect x='40' y='118' width='320' height='74' rx='14' fill='#1b2340' stroke='#ffd166' stroke-width='1.6'/>"
    "<text x='200' y='148' text-anchor='middle' fill='#ffd166' font-size='14' font-weight='700'>İstanbul’un fethi</text>"
    "<text x='200' y='172' text-anchor='middle' fill='#fff' font-size='12' font-weight='700'>Türk tarihini de dünya tarihini de değiştirdi</text></g>"
    + "</svg>"
)

IZLE = {
    "baslik": "İstanbul'un fethi",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 3, "c": "Doğu Roma surları onardı, Haliç'e {zincir|köprü} çekti."},
            {"i": 4, "c": "Gemiler {karadan|denizden} Haliç'e indirildi; 53 günlük kuşatmayla şehir 29 Mayıs 1453'te fethedildi."}],
    "bolumler": [
        {
            "baslik": "II. Mehmed",
            "sahne": S1,
            "adimlar": [
                {"s": "II. Murad'ın vefatından sonra oğlu II. Mehmed, 1451 yılında Osmanlı tahtına çıktı.",
                 "ac": ["e-1451", "e-murad"], "vurgu": ["p-mehmed", "e-1451"], "isaret": "p-mehmed"},
                {"s": "II. Murad döneminde büyük bir fetih için mali ve siyasi ortam hazırlanmıştı.",
                 "ac": ["ortam", "e-ortam"], "vurgu": ["ortam"], "isaret": "ortam"},
                {"s": "II. Mehmed öğrenmeye meraklıydı. Padişah olduktan sonra da araştırmalarına devam etti.",
                 "kapa": ["ortam", "e-ortam"], "ac": ["merak", "e-merak"], "vurgu": ["merak"], "isaret": "merak"},
                {"s": "Arapça, Farsça, Yunanca, İtalyanca gibi dilleri öğrenerek farklı kültürleri tanımaya çalıştı.",
                 "ac": ["diller", "e-kultur"], "vurgu": ["diller"], "isaret": "diller"},
                {"s": "Fetihten sonra İstanbul'u bilim ve kültür merkezi yapmak istedi. Sekiz medreseden oluşan Sahn-ı Seman Medreseleri kuruldu.",
                 "ac": ["sahn", "e-sahn"], "vurgu": ["sahn"], "isaret": "sahn"},
                {"s": "Sanata ilgi duydu, Avnî mahlasıyla şiirler yazdı. Yani aydın, münevver bir padişahtı.",
                 "ac": ["avni", "e-avni"], "vurgu": ["avni"], "isaret": "avni"},
                {"s": "Konumu bakımından çok önemli gördüğü İstanbul'un fethi için hazırlıklara başladı.",
                 "ac": ["ist"], "vurgu": ["ist"], "isaret": "ist"},
                {"s": "Akılda kalsın: II. Mehmed 1451'de tahta çıktı. En önemli adımı İstanbul'un fethi oldu.",
                 "kapa": ["e-merak", "e-kultur"], "vurgu": ["e-1451", "ist"], "isaret": "e-1451"},
            ],
            "ozet": [0, 3, 5],
            "ara": {"sonra": 4, "soru": "Sahn-ı Seman Medreseleri hangisi? Dokun.", "hedef": "sahn", "dokun": ["sahn", "merak", "diller"]},
            "sor": {"soru": "II. Mehmed'in Arapça, Farsça, Yunanca ve İtalyanca öğrenmesi neyi gösterir?",
                    "secenekler": ["Farklı kültürleri tanımak istediğini", "Denizciliğe ilgi duyduğunu"], "dogru": 0,
                    "ipucu": "Pusula dilleri anlatırken II. Mehmed'in neyi tanımaya çalıştığını söyledi. Hatırla."},
        },
        {
            "baslik": "Fethin nedenleri",
            "sahne": S2,
            "adimlar": [
                {"s": "II. Mehmed İstanbul'un fethini gerekli görüyordu. Bunun birkaç nedeni vardı. Haritada sınırları kabaca gösteriyoruz.",
                 "vurgu": ["osm-a", "osm-b"], "isaret": "c-ist"},
                {"s": "İstanbul, Anadolu ile Balkanlardaki Osmanlı toprakları arasında kalıyordu. Toprak bütünlüğüne engel oluyordu.",
                 "ac": ["e-butun"], "vurgu": ["roma"], "isaret": "e-roma"},
                {"s": "İstanbul, İpek Yolu gibi önemli ticaret yolları üzerindeydi. Ekonomik açıdan büyük önem taşıyordu.",
                 "kapa": ["e-butun"], "ac": ["ipek", "e-ipek"], "vurgu": ["e-ipek"], "isaret": "ipek"},
                {"s": "Doğu Roma, Avrupa devletleriyle iş birliği yapıyordu. Bu, Osmanlı için sürekli bir tehditti.",
                 "kapa": ["e-ipek"], "ac": ["avr1", "avr2", "e-avr"], "vurgu": ["e-avr"], "isaret": "avr1"},
                {"s": "Doğu Roma, Anadolu'daki Türk beyliklerini Osmanlı'ya karşı kışkırtıyordu.",
                 "ac": ["bey1", "bey2", "kis", "e-kis"], "vurgu": ["bey1", "bey2"], "isaret": "bey1"},
                {"s": "Hazreti Muhammed'in, İstanbul'un fethedileceğini müjdeleyen hadisi de fetih için güçlü bir dinî dayanaktı.",
                 "kapa": ["e-kis"], "ac": ["hadis", "e-dini"], "vurgu": ["hadis"], "isaret": "hadis"},
                {"s": "Akılda kalsın: Fethin siyasi, ekonomik ve dinî nedenleri vardı.",
                 "kapa": ["hadis", "e-dini", "e-avr"], "vurgu": ["c-ist"], "isaret": "c-ist"},
            ],
            "ozet": [1, 2, 5],
            "ara": {"sonra": 4, "soru": "Kışkırtılan Türk beylikleri hangileri? Birine dokun.", "hedef": "bey1", "dokun": ["bey1", "roma", "osm-a"], "es": {"bey2": "bey1", "osm-b": "osm-a"}},
            "sor": {"soru": "Hazreti Muhammed'in İstanbul'un fethedileceğini müjdelemesi fethin hangi nedenidir?",
                    "secenekler": ["Ekonomik neden", "Dinî neden"], "dogru": 1,
                    "ipucu": "Pusula hadisin fetih için nasıl bir dayanak olduğunu söyledi. Hatırla."},
        },
        {
            "baslik": "Osmanlı'nın hazırlıkları",
            "sahne": S3,
            "adimlar": [
                {"s": "Osmanlı fetih için büyük hazırlık yaptı. Kuşatmadan önce diplomatik antlaşmalarla sınır güvenliği sağlandı. Şehrin planını kabaca gösteriyoruz.",
                 "ac": ["diplo"], "vurgu": ["diplo"], "isaret": "diplo"},
                {"s": "Gerekli mühimmat ve erzak hazırlandı. Karadan ve denizden aynı anda saldırı planlandı.",
                 "ac": ["erzak", "plan", "e-plan2"], "vurgu": ["plan"], "isaret": "erzak"},
                {"s": "Boğaz'ın Anadolu yakasında, daha önce Yıldırım Bayezid'in yaptırdığı Anadolu Hisarı vardı.",
                 "kapa": ["e-plan2"], "ac": ["l-anadolu"], "vurgu": ["h-anadolu"], "isaret": "h-anadolu"},
                {"s": "Onun karşısına Rumeli Hisarı yaptırıldı. Doğu Roma'ya denizden yardım gelmesini engellemek içindi.",
                 "ac": ["h-rumeli", "l-rumeli", "yardim"], "yol": {"n": "yardim", "p": ["y-yardim"]}, "isaret": "h-rumeli"},
                {"s": "II. Mehmed düzenli ve disiplinli bir kara ordusu kurdu.",
                 "ac": ["x-yardim", "ordu"], "vurgu": ["ordu"], "isaret": "ordu"},
                {"s": "Kara savaşları için mancınık, kuşatma kuleleri ve lağımcı birlikler hazırlandı.",
                 "kapa": ["x-yardim", "yardim"], "ac": ["kusatma", "e-kusatma"], "vurgu": ["kusatma"], "isaret": "kusatma"},
                {"s": "Macar ustabaşı Urban'a şahi adı verilen büyük toplar döktürüldü.",
                 "ac": ["o-top", "e-sahi"], "vurgu": ["o-top"], "isaret": "o-top"},
                {"s": "Şehri kuşatmak için çok sayıda gemi de yapıldı.",
                 "ac": ["filo"], "vurgu": ["filo"], "isaret": "filo"},
                {"s": "Akılda kalsın: Osmanlı hem karadan hem denizden saldırmaya hazırlandı.",
                 "kapa": ["e-kusatma", "e-sahi", "y-anadolu", "y-avrupa"], "vurgu": ["ordu", "filo"], "isaret": "filo"},
            ],
            "ozet": [3, 6, 7],
            "ara": {"sonra": 6, "soru": "Urban'a döktürülen silah hangisi? Dokun.", "hedef": "o-top", "dokun": ["o-top", "kusatma", "ordu"]},
            "sor": {"soru": "Daha önce Yıldırım Bayezid'in yaptırdığı hisara dokun.",
                    "hedef": "h-anadolu", "ad": "Anadolu Hisarı",
                    "ipucu": "Rumeli Hisarı sonradan, eski hisarın karşısına yapıldı. Eski hisarın adını hatırla."},
        },
        {
            "baslik": "Doğu Roma'nın savunması",
            "sahne": S4,
            "adimlar": [
                {"s": "Doğu Roma da fethe karşı hazırlandı.", "vurgu": ["sur"], "isaret": "y-ist"},
                {"s": "İstanbul'u çevreleyen üç katmanlı surlar onarıldı. Kale kapıları ve kuleler güçlendirildi.",
                 "ac": ["sur3", "e-sur"], "vurgu": ["sur3"], "isaret": "sur3"},
                {"s": "Surların çevresindeki hendekler temizlendi. Savunma hattı hazır hâle getirildi.",
                 "kapa": ["e-sur"], "ac": ["hendek", "e-hendek"], "vurgu": ["hendek"], "isaret": "hendek"},
                {"s": "Doğu Roma, Avrupa'dan askerî yardım istedi. Ama şehre az sayıda Haçlı askeri geldi.",
                 "kapa": ["e-hendek"], "ac": ["hacli", "e-yardim"], "yol": {"n": "hacli", "p": ["y-hacli"]}, "isaret": "hacli"},
                {"s": "Şehri savunmak için sekiz-dokuz bin kişilik bir askerî kuvvet oluşturuldu.",
                 "kapa": ["e-yardim"], "ac": ["asker", "e-asker"], "vurgu": ["asker"], "isaret": "asker"},
                {"s": "Uzun sürecek bir kuşatmaya karşı yiyecek ve mühimmat stoklandı.",
                 "kapa": ["e-asker"], "ac": ["stok", "e-stok"], "vurgu": ["stok"], "isaret": "stok"},
                {"s": "Osmanlı donanması Haliç'e girmesin diye Haliç girişine büyük bir demir zincir çekildi.",
                 "kapa": ["e-stok"], "ac": ["zincir", "e-zincir"], "vurgu": ["zincir"], "isaret": "zincir"},
                {"s": "Denizden gelecek saldırılara karşı su üzerinde yanabilen grejuva, yani Rum ateşi de stoklandı.",
                 "ac": ["grej", "e-grej"], "vurgu": ["grej"], "isaret": "grej"},
                {"s": "Akılda kalsın: Doğu Roma surlarını onardı ve Haliç'e zincir çekti.",
                 "kapa": ["e-grej", "hacli"], "vurgu": ["sur3", "zincir"], "isaret": "zincir"},
            ],
            "ozet": [1, 3, 6],
            "ara": {"sonra": 4, "soru": "Surların çevresindeki hendek hangisi? Dokun.", "hedef": "hendek", "dokun": ["hendek", "sur3", "asker"]},
            "sor": {"soru": "Doğu Roma Avrupa'dan askerî yardım isteyince ne oldu?",
                    "secenekler": ["Büyük bir Haçlı ordusu geldi", "Şehre az sayıda Haçlı askeri geldi"], "dogru": 1,
                    "ipucu": "Pusula Avrupa'dan gelen yardımın büyük mü küçük mü olduğunu söyledi. Hatırla."},
        },
        {
            "baslik": "Kuşatma ve fetih",
            "sahne": S5,
            "adimlar": [
                {"s": "Osmanlı ordusu 6 Nisan 1453'te harekete geçti. Haliç'ten Marmara'ya uzanan surların önüne yerleşti.",
                 "ac": ["ordu", "e-6nisan"], "vurgu": ["ordu"], "isaret": "ordu"},
                {"s": "II. Mehmed şehrin teslim edilmesini istedi. İmparator Konstantin teslim etmeyince surlar top ateşiyle dövüldü.",
                 "kapa": ["e-6nisan"], "ac": ["teslim", "ates"], "vurgu": ["sur"], "isaret": "ates"},
                {"s": "İlk saldırılardan istenen sonuç alınamadı. 9 Nisan'da donanma Haliç'teki zinciri de aşamadı.",
                 "kapa": ["teslim"], "ac": ["deneme", "e-9nisan"], "yol": {"n": "deneme", "p": ["y-zincir"]}, "isaret": "deneme"},
                {"s": "Bu zorluklar ordunun moralini bozdu. II. Mehmed'in hocası Akşemsettin manevi destek verdi; fetih azmi güçlendi.",
                 "ac": ["x-zincir", "aksem", "e-aksem"], "vurgu": ["aksem"], "isaret": "aksem"},
                {"s": "II. Mehmed, donanmanın bir kısmının Galata surları önünden kızaklarla kaydırılarak Haliç'e indirilmesini emretti.",
                 "kapa": ["deneme", "e-9nisan", "x-zincir", "e-aksem"], "ac": ["rota", "e-kizak", "filo-k"], "vurgu": ["galata", "rota"], "isaret": "galata"},
                {"s": "Askerler gece boyunca gemileri karadan yürüterek Haliç'e indirdi.",
                 "ac": ["gece"], "yol": {"n": "filo-k", "p": ["y-kara"]}, "sure": 5200, "isaret": "filo-k"},
                {"s": "Haliç'teki Osmanlı donanması üstün geldi ve şehre yardım ulaşmadı. Doğu Roma savunması zor durumda kaldı.",
                 "kapa": ["gece", "e-kizak"], "ac": ["e-zor"], "vurgu": ["filo-k"], "isaret": "e-zor"},
                {"s": "Konstantin yine teslim olmadı. 29 Mayıs'ta son büyük hücum başladı.",
                 "kapa": ["e-zor"], "ac": ["e-29"], "vurgu": ["ordu", "sur"], "isaret": "sur"},
                {"s": "Akılda kalsın: 53 gün süren kuşatmanın sonunda şehir fethedildi.",
                 "kapa": ["e-29", "rota", "ates"], "ac": ["fetih", "e-53"], "vurgu": ["fetih"], "isaret": "e-53"},
            ],
            "ozet": [2, 4, 5],
            "ara": {"sonra": 5, "soru": "Gemiler nereye indirildi? Dokun.", "hedef": "halic", "dokun": ["halic", "galata", "sehir"], "es": {"filo-k": "halic"}, "gizle": ["gece"]},
            "sor": {"soru": "Gemiler karadan yürütülürken önünden geçtikleri surlara dokun.",
                    "hedef": "galata", "ad": "Galata surları",
                    "ipucu": "Pusula gemilerin hangi surların önünden geçtiğini adıyla söyledi. Hatırla."},
        },
        {
            "baslik": "Fethin sonuçları",
            "sahne": S6,
            "adimlar": [
                {"s": "II. Mehmed vezirleri ve komutanlarıyla İstanbul'a girdi ve Fatih unvanını aldı.", "ac": ["c0"], "vurgu": ["c0"], "isaret": "c0"},
                {"s": "İstanbul başkent yapıldı. Bu, Osmanlı'nın cihan devleti olmasında önemli bir adımdı.", "ac": ["c1"], "vurgu": ["c1"], "isaret": "c1"},
                {"s": "Osmanlı toprakları birleşti ve güvenliği sağlandı. Balkanlardaki fetihler güvenle devam etti.",
                 "ac": ["c2", "e-balkan"], "vurgu": ["c2"], "isaret": "c2"},
                {"s": "İpek Yolu Osmanlı Devleti'nin kontrolüne geçti.", "ac": ["c3"], "vurgu": ["c3"], "isaret": "c3"},
                {"s": "Fethin dünya tarihi açısından da sonuçları vardı. Yaklaşık bin yıl süren Doğu Roma yıkıldı.", "ac": ["d0"], "vurgu": ["d0"], "isaret": "d0"},
                {"s": "Osmanlı'nın İslam dünyasındaki saygınlığı arttı. Avrupa devletleri yeni ticaret yolları aramaya başladı.",
                 "ac": ["d1", "d2"], "vurgu": ["d1", "d2"], "isaret": "d2"},
                {"s": "Büyük topların surları yıkabilmesi Avrupa'daki feodal sistemi zayıflattı.", "ac": ["d3"], "vurgu": ["d3"], "isaret": "d3"},
                {"s": "İstanbul'u terk eden bilim insanları İtalya'da Rönesans'ın başlamasında etkili oldu.", "ac": ["d4"], "vurgu": ["d4"], "isaret": "d4"},
                {"s": "Akılda kalsın: İstanbul'un fethi hem Türk tarihini hem dünya tarihini değiştirdi.",
                 "kapa": ["c0", "c1", "c2", "c3", "e-balkan", "d0", "d1", "d2", "d3", "d4"], "ac": ["ozet"], "vurgu": ["ozet"], "isaret": "ozet"},
            ],
            "ozet": [1, 4, 6],
            "ara": {"sonra": 4, "soru": "Ticaretle ilgili sonuç hangisi? Dokun.", "hedef": "c3", "dokun": ["c0", "c1", "c2", "c3"]},
            "sor": {"soru": "Büyük topların surları yıkabilmesi Avrupa'da neyi zayıflattı?",
                    "secenekler": ["Feodal sistemi", "Rönesans'ı"], "dogru": 0,
                    "ipucu": "Pusula topların surları yıkabilmesinin Avrupa'daki bir düzeni zayıflattığını söyledi. O düzenin adını hatırla."},
        },
    ],
    "kartlar": {
        "II. Mehmed": {"bolum": 0, "kadar": 6, "vurgu": ["p-mehmed", "avni"], "klip": [0, 6]},
        "Fethin Nedenleri": {"bolum": 1, "kadar": 6, "vurgu": ["roma", "ipek"], "klip": [1, 6]},
        "Rumeli Hisarı": {"bolum": 2, "kadar": 4, "vurgu": ["h-rumeli", "h-anadolu"], "klip": [2, 4]},
        "Şahi Topları": {"bolum": 2, "kadar": 8, "vurgu": ["o-top", "filo"], "klip": [6, 8]},
        "Doğu Roma'nın Savunması": {"bolum": 3, "kadar": 8, "vurgu": ["sur3", "zincir"], "klip": [1, 8]},
        "Gemilerin Karadan Yürütülmesi": {"bolum": 4, "kadar": 6, "vurgu": ["filo-k", "rota"], "klip": [2, 6]},
        "Fethin Sonuçları": {"bolum": 5, "kadar": 8, "vurgu": ["c0", "d0"], "klip": [0, 8]},
    },
}
