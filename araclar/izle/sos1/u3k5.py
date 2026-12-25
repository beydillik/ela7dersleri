# Sosyal u3k5 — Coğrafi Keşifler ve Sömürgecilik · İzle verisi (kitap s. 113–116; konu s. 110–116)
# Kaynak cümleler (sayfa kuralı: [s. N] sayfanın sonu):
#   s. 113: sömürgecilik tanımı (sınırları dışındaki topraklar, askerî güç ya da çeşitli yollar, halkın kaynaklarını kendi çıkarları için);
#          büyük sorun ve çatışmalar; yeni yolların ve kıtaların keşfiyle hız kazandı; 15 ve 16. yüzyıllarda uzun deniz seyahatleri, özellikle Portekiz
#          ve İspanya; nedenler: Osmanlı İpek ve Baharat Yollarını kontrol → yeni yollar; Doğu'daki baharat, ipek, altın, gümüş; zenginleşmek isteyen
#          krallar destek; Müslümanlardan öğrenilen pusula ve haritacılık; okyanusa dayanıklı büyük gemiler; Hristiyanlığı yayma ve yeni yer merakı.
#   s. 114: Dias 1487 Ümit Burnu (Portekizli); Gama 1497 Ümit Burnu'nu geçip Hindistan, ilk kez deniz yoluyla; Kolomb 1492 Amerika'nın doğusundaki
#          adalar, Hindistan sandı; Vespucci yeni kıta; Macellan 1519–1521 sürekli batıya, öldürüldü, Del Cano tamamladı, Dünya yuvarlak.
#   s. 115: XV. yüzyıl ortalarından itibaren Amerika, yeni deniz yolları; bilinmeyen uygarlıklar, yeni bitki ve hayvanlar; patates, domates, mısır,
#          kakao, vanilya; altın, gümüş, tarım ürünleriyle zenginleşme; Hristiyanlık, dil ve kültür zorla; salgın, nüfus azaldı; gelenekler zarar gördü;
#          Avrupa'dan yoğun göç; Aztek, Maya, İnka, Aborjin yok olma tehlikesi; Akdeniz yolları önemini kaybetti, Atlas Okyanusu kıyısı gelişti;
#          burjuva (ticaretle uğraşan) → Rönesans, Aydınlanma; Dünya'nın yuvarlak olduğu → kiliseye güven sarsıldı → Reform.
#   s. 116: Osmanlı ekonomisi olumsuz; İpek ve Baharat Yolları önemini kaybetti; Karadeniz ve Akdeniz ticareti azaldı, liman şehirleri; gelirler
#          büyük oranda azaldı; Avrupalılara ticari ayrıcalıklar, yeterli olmadı.
# Bilerek alınmayanlar: s. 110–112 harita ve zaman şeridi etkinlikleri (Harita 3.9, 3.10), "Açıklayınız" soruları, s. 115 tablo etkinliği,
#   s. 116 Rönesans kısmı (u3k6).
# Kitap dışı basitleştirmeler:
#   Dünya haritası çok kaba ve ölçeksiz ("kabaca gösteriyoruz"); deniz yolları gösterim (gerçek rotalar değil); "Ümit Burnu Afrika'nın güney ucunda"
#   coğrafi bilgi (haritada görülüyor). Macellan'ın öldürüldüğü yer haritada yalnız gemi durarak gösterilir, adı verilmez.
#   Osmanlı'nın 16. yüzyıl sınırları kaba; İpek Yolu ve Baharat Yolu çizgileri gösterim. Salgını gösteren noktalar ve nüfus çubuğu yalnız resim.
#   Kişiler yüzsüz simge figür; haç gibi dinî semboller çizilmez (Hristiyanlık yalnız yazıyla).

import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita.py")).items() if not k.startswith("__")})

PW = gorunum(-100, 100, 64, -50, 0, 400, 24, 300)       # Atlas + Hint Okyanusu
PG = gorunum(-180, 180, 76, -58, 0, 400, 24, 300)       # bütün dünya (dünya turu)
PE = gorunum(-15, 90, 50, -10, 0, 400, 24, 300)          # Eski Dünya (Osmanlı ve ticaret yolları)

_osm16 = [(15.5, 45.2), (17, 46.5), (19.5, 47.8), (22.5, 48.0), (26.5, 47.5), (28.5, 46.8), (30.5, 46.5), (29.7, 45.2), (28.8, 44.5), (28.6, 43.8),
          (28.0, 43.2), (27.8, 42.6), (28.1, 41.6), (29.1, 41.2), (31.4, 41.3), (33.8, 42.0), (35.9, 41.7), (40, 41), (44, 41), (46, 38), (47.5, 31),
          (48, 30), (45, 28), (40, 27), (39, 21.5), (37, 19), (25, 22), (25, 31.6), (22, 36.5), (19.4, 40.4), (19.0, 42.1), (18.1, 42.65), (16.4, 43.5)]
IPEK = [(112, 36), (95, 40), (78, 40.5), (64, 39.5), (52, 38), (42, 38.5), (31, 40.5)]
BAHARAT = [(78, 11), (66, 14), (55, 13.5), (46, 12.8), (41, 17.5), (37, 23.5), (33.5, 28.5), (31.5, 30.5)]


def amerika_tik(P):
    """Kuzey + Güney Amerika tek dokunulabilir öge (r-amerika)."""
    d = yol_d(P, K_AMERIKA) + " " + yol_d(P, G_AMERIKA)
    return f"<path id='r-amerika' data-tik='1' d='{d}' fill='{KARA}' stroke='{KIYI}' stroke-width='.9' stroke-linejoin='round'/>"


def pusula(x, y, id_, s=1.0, gizli=True):
    c = " class='iz-gizli'" if gizli else ""
    return (f"<g id='{id_}'{c} transform='translate({x} {y}) scale({s})'><circle r='12' fill='#f4f6fb' stroke='#1b2340' stroke-width='1.5'/>"
            "<path d='M0,-9 L3,0 L0,9 L-3,0 Z' fill='#c0392b'/><path d='M0,0 L3,0 L0,9 L-3,0 Z' fill='#5c677d'/><circle r='1.6' fill='#1b2340'/></g>")


def kese_g(x, y, id_, gizli=True):
    c = " class='iz-gizli'" if gizli else ""
    return f"<g id='{id_}'{c}>{kese(x, y)}</g>"


def urun(x, y, renk, sekil="top"):
    if sekil == "top":
        return f"<circle cx='{x}' cy='{y}' r='4.5' fill='{renk}' stroke='#1b2340' stroke-width='.8'/>"
    return f"<rect x='{x - 4}' y='{y - 4}' width='8' height='8' rx='2' fill='{renk}' stroke='#1b2340' stroke-width='.8'/>"


def nota(y=294, x=392, anc="end"):
    return lbl("c-harita", x, y, ["Harita çok sadeleştirilmiştir."], boy=9, renk="#c9d3f2", kalin=False, gizli=False, anc=anc)


NOT = nota()

# ---------- Bölüm 1: Sömürgecilik ve deniz seyahatlerinin nedenleri ----------
_ist = PE(28.98, 41.01)
S1 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Sömürgecilik ve deniz seyahatleri'>" + _ZEMIN
    + dunya(PE, "k51")
    + alan(PE, "r-osm", _osm16, op=".55", gizli=False)
    + ok(PE, "ipek", IPEK, renk="#ffd166", w=2.6)
    + ok(PE, "baharat", BAHARAT, renk="#ff9f43", w=2.6)
    + "<g id='urunler' class='iz-gizli'>" + "".join(urun(*PE(lo, la), r) for lo, la, r in
                                                   ((80, 30, '#ff9f43'), (84, 27, '#f4f6fb'), (76, 25, '#ffd166'), (82, 22, '#c9d3f2'), (88, 31, '#d9480f'))) + "</g>"
    + sehir(PE, "c-ist", 28.98, 41.01, "İstanbul", dy=-8, gizli=False, boy=10)
    + "<g id='avr-isa'>" + sehir(PE, "e-por", -9.1, 38.7, "Portekiz", dx=22, dy=14, boy=10) + sehir(PE, "e-isp", -3.7, 40.4, "İspanya", dx=10, dy=-8, boy=10) + "</g>"
    + ok(PE, "yeniyol", [(-9.5, 38.5), (-14, 34), (-14, 26)], renk="#b8ffd6", w=2.6)
    + "</g>"
    + bant("YENİ YOLLAR ARAYIŞI")
    + kutu("tanim", 60, 92, 280, ["Sömürgecilik", "Bir devletin sınırları dışındaki toprakları ele geçirip", "oradaki halkın kaynaklarını kendi çıkarı için kullanması"], boy=10.5)
    + lbl("e-osm", 206, 114, ["Osmanlı"], boy=12, renk="#b8ffd6")
    + lbl("e-ipek", 330, 104, ["İpek Yolu"], boy=11, renk="#ffd166")
    + lbl("e-baharat", 300, 262, ["Baharat Yolu"], boy=11, renk="#ffb37a")
    + lbl("e-kontrol", 206, 160, ["iki yol da Osmanlı’nın", "kontrolünde"], boy=10.5, renk="#fff")
    + lbl("e-urun", 330, 152, ["baharat · ipek", "altın · gümüş"], boy=10.5, renk="#ffd166")
    + "<g id='kral' class='iz-gizli'><rect x='8' y='190' width='92' height='96' rx='10' fill='#1b2340' fill-opacity='.9' stroke='#ffd166'/>"
    + kisi(40, 252, "#7d4fb0", 1.1, "sapka") + kese(74, 244)
    + "<text x='54' y='268' text-anchor='middle' fill='#fff' font-size='10' font-weight='700'>Avrupalı krallar</text>"
    + "<text x='54' y='281' text-anchor='middle' fill='#ffd166' font-size='10' font-weight='700'>daha çok zenginlik</text></g>"
    + "<g id='arac' class='iz-gizli'>" + pusula(126, 214, "p-pus", 1.1, gizli=False) + gemi(160, 222, 1.3)
    + "<text x='143' y='246' text-anchor='middle' fill='#fff' font-size='9.5' font-weight='700' stroke='#1b2340' stroke-width='3' paint-order='stroke'>pusula · büyük gemi</text></g>"
    + lbl("e-merak", 112, 286, ["Hristiyanlığı yayma isteği · yeni yer merakı"], boy=10, renk="#fff", anc="start")
    + nota(38)
    + "</svg>"
)

# ---------- Bölüm 2: Ümit Burnu ve Hindistan ----------
_lz = PW(-9.1, 38.7)
DIAS = [(-9.1, 38.7), (-14, 32), (-19, 22), (-19, 12), (-12, 3), (2, 1), (8, -6), (10, -16), (13, -26), (17.5, -34.6)]
GAMA2 = [(17.5, -34.6), (22, -36.5), (30, -33), (37, -25), (41.5, -15), (42.5, -4), (47, -1), (58, 6), (68, 10), (75.5, 11.2)]
S2 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Ümit Burnu ve Hindistan yolu'>" + _ZEMIN
    + dunya(PW, "k52", tik=("afr", "avr", "gam"))
    + "<g id='e-yol'>" + yolok(PW, "dias", DIAS, renk="#ffd166") + yolok(PW, "gama", GAMA2, renk="#b8ffd6") + "</g>"
    + gemi_g("g-dias", *_lz, .8) + gemi_g("g-gama", *PW(17.5, -34.6), .8)
    + sehir(PW, "e-umit", 18.5, -34.4, "Ümit Burnu", dx=4, dy=16, yildiz=True, boy=11)
    + sehir(PW, "e-hint", 75.8, 11.2, "Hindistan", dx=0, dy=-10, boy=11)
    + sehir(PW, "c-lizbon", -9.1, 38.7, "Lizbon", dx=-6, dy=-8, gizli=False, boy=10)
    + "</g>"
    + bant("ÜMİT BURNU VE HİNDİSTAN YOLU")
    + lbl("e-dias", 64, 200, ["Bartolomeu Dias", "1487"], boy=11, renk="#ffd166")
    + lbl("e-gama", 316, 230, ["Vasco da Gama", "1497"], boy=11, renk="#b8ffd6")
    + lbl("e-ilk", 300, 64, ["ilk kez deniz yoluyla", "Hindistan’a"], boy=11, renk="#fff")
    + lbl("e-portekiz", 120, 104, ["Portekizli denizci"], boy=10.5, renk="#ffd166")
    + NOT
    + "</svg>"
)

# ---------- Bölüm 3: Kolomb, Vespucci, Macellan ----------
KOLOMB = [(-6.3, 36.8), (-16, 28.3), (-35, 26), (-55, 25), (-74, 24)]
MAC1 = [(-6.3, 36.8), (-16, 26), (-25, 8), (-29, -8), (-38, -24), (-52, -40), (-64, -51), (-68, -55.5), (-76, -53), (-82, -40), (-100, -20), (-130, -2), (-160, 10), (-180, 13)]
MAC2 = [(180, 13), (150, 13), (125, 10)]
MAC3 = [(125, 10), (115, -4), (100, -12), (80, -22), (55, -33), (25, -38), (15, -30), (8, -10), (-15, 5), (-20, 20), (-12, 32), (-6.3, 36.8)]
_sp = PG(-6.3, 36.8)
S3 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Kolomb ve Macellan'>" + _ZEMIN
    + dunya(PG, "k53")
    + yolok(PG, "kolomb", KOLOMB, renk="#ffd166") + yolok(PG, "mac1", MAC1, renk="#b8ffd6") + yolok(PG, "mac2", MAC2, renk="#b8ffd6")
    + yolok(PG, "mac3", MAC3, renk="#9fd8ff")
    + gemi_g("g-kol", *_sp, .7) + gemi_g("g-mac", *_sp, .7)
    + sehir(PG, "c-isp", -3.7, 40.4, "İspanya", dx=12, dy=-6, gizli=False, boy=9.5)
    + "<g id='ada' class='iz-gizli'>" + "".join(f"<ellipse cx='{PG(lo, la)[0]:.1f}' cy='{PG(lo, la)[1]:.1f}' rx='2.6' ry='1.6' fill='#ffd166' stroke='#7e5a10' stroke-width='.6'/>"
                                               for lo, la in ((-76, 24.5), (-78, 21.5), (-71, 19), (-66, 18.2))) + "</g>"
    + "</g>"
    + bant("YENİ BİR KITA VE DÜNYA TURU")
    + lbl("e-kolomb", 112, 92, ["Kristof Kolomb · 1492"], boy=11, renk="#ffd166")
    + lbl("e-sandi", 112, 106, ["“Burası Hindistan!” sandı"], boy=10.5, renk="#fff")
    + lbl("e-vesp", 92, 170, ["Amerigo Vespucci:", "“Bu yeni bir kıta!”"], boy=10.5, renk="#b8ffd6")
    + lbl("e-mac", 300, 64, ["Ferdinand Macellan · 1519–1521", "sürekli batıya"], boy=10.5, renk="#b8ffd6")
    + lbl("e-oldu", 336, 132, ["Macellan öldürüldü"], boy=10.5, renk="#ff9f9f")
    + lbl("e-delcano", 300, 252, ["seferi Del Cano tamamladı"], boy=10.5, renk="#9fd8ff")
    + kutu("yuvarlak", 120, 236, 160, ["Kanıtlandı:", "Dünya yuvarlaktır."], renk="#ffd166")
    + NOT
    + "</svg>"
)

# ---------- Bölüm 4: Avrupa için sonuçlar ----------
URUN_YOL = [(-80, 18), (-60, 26), (-40, 33), (-20, 37), (-9, 38.7)]
_u0 = PW(*URUN_YOL[0])
S4 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Avrupa için sonuçlar'>" + _ZEMIN
    + dunya(PW, "k54", tik=("afr", "avr"))
    + amerika_tik(PW)
    + yolok(PW, "e-urunyol", URUN_YOL, renk="#ffd166")
    + f"<g id='urun' class='iz-gizli' transform='translate({_u0[0]:.1f} {_u0[1]:.1f})'>" + gemi(0, 0, .9)
    + urun(-9, -20, "#c99a06") + urun(0, -24, "#e03131") + urun(9, -20, "#e9c23b", "kare") + "</g>"
    + "<g id='atlas' class='iz-gizli'>" + "".join(f"<circle cx='{PW(lo, la)[0]:.1f}' cy='{PW(lo, la)[1]:.1f}' r='4' fill='#b8ffd6' stroke='#1b2340' stroke-width='1'/>"
                                                 for lo, la in ((-9.1, 38.7), (-6, 36.5), (-1.5, 47), (4.5, 52), (-3, 50.5))) + "</g>"
    + "<g id='akd-sonuk' class='iz-gizli'><circle cx='" + f"{PW(18, 35)[0]:.1f}' cy='{PW(18, 35)[1]:.1f}'" + " r='14' fill='#1b2340' fill-opacity='.55'/>"
    + f"<ellipse cx='{PW(18, 36)[0]:.1f}' cy='{PW(18, 36)[1]:.1f}' rx='{(PW(35, 36)[0] - PW(1, 36)[0]) / 2:.1f}' ry='11' fill='#fff' fill-opacity='0'/></g>"
    + "</g>"
    + bant("AVRUPA İÇİN SONUÇLAR")
    + lbl("e-amerika", 90, 132, ["Amerika kıtası"], boy=11, renk="#ffd166")
    + lbl("e-yeni", 86, 238, ["bilinmeyen uygarlıklar", "yeni bitki ve hayvanlar"], boy=10.5, renk="#fff")
    + lbl("e-urunler", 116, 60, ["patates · domates · mısır", "kakao · vanilya"], boy=10.5, renk="#ffd166")
    + kutu("zengin", 236, 196, 156, ["Avrupalı devletler", "altın · gümüş · tarım ürünleri", "→ kısa sürede zenginleşti"], renk="#ffd166", boy=10)
    + lbl("e-akdeniz", 296, 140, ["Akdeniz yolları", "önemini kaybetti"], boy=10.5, renk="#ff9f9f")
    + lbl("e-atlas", 300, 56, ["Atlas Okyanusu kıyısındaki", "limanlar gelişti"], boy=10.5, renk="#b8ffd6")
    + kutu("burjuva", 220, 196, 172, ["burjuva (ticaretle uğraşan)", "→ Rönesans ve Aydınlanma Çağı"], renk="#b8ffd6", boy=10)
    + kutu("kilise", 220, 196, 172, ["“Dünya yuvarlak” kanıtlandı", "→ kiliseye güven sarsıldı", "→ Reform hareketleri"], renk="#9fd8ff", boy=10)
    + NOT
    + "</svg>"
)

# ---------- Bölüm 5: Yerli halklar için sonuçlar ----------
GOC = [(-9, 40), (-30, 36), (-50, 30), (-72, 24)]
PY = gorunum(-125, 160, 66, -48, 0, 400, 24, 300)
S5 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Yerli halklar için sonuçlar'>" + _ZEMIN
    + dunya(PY, "k55")
    + ok(PY, "goc", GOC, renk="#e6dcff", w=2.6)
    + "<g id='salgin' class='iz-gizli iz-kipir'>" + "".join(f"<circle cx='{PY(lo, la)[0]:.1f}' cy='{PY(lo, la)[1]:.1f}' r='2.6' fill='#e03131' fill-opacity='.85'/>"
                                                         for lo, la in ((-100, 20), (-90, 16), (-75, -5), (-70, -15), (-60, -10), (-95, 30), (-80, 0), (-65, 5))) + "</g>"
    + "".join(sehir(PY, f"e-{k}", lo, la, ad, dy=-7, boy=10) for k, lo, la, ad in
              (("aztek", -101, 21, "Aztek"), ("maya", -89, 17, "Maya"), ("inka", -72, -13.5, "İnka"), ("aborjin", 134, -25, "Aborjin")))
    + "</g>"
    + bant("YERLİ HALKLAR İÇİN SONUÇLAR")
    + kutu("zorla", 196, 40, 196, ["Avrupalılar zorla yaydı:", "Hristiyanlık · kendi dilleri", "kendi kültürleri"], renk="#ff9f9f", boy=10.5)
    + "<g id='nufus' class='iz-gizli'><rect x='196' y='108' width='196' height='56' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#ff9f9f'/>"
    + "<text x='294' y='124' text-anchor='middle' fill='#fff' font-size='10' font-weight='700'>salgın hastalıklar → nüfus azaldı</text>"
    + "".join(kisi(212 + i * 18, 158, "#c0563a" if i < 3 else "#5c677d", .5) for i in range(10))
    + "</g>"
    + "<g id='silik' class='iz-gizli'><rect x='262' y='130' width='126' height='30' fill='#1b2340' fill-opacity='.7'/></g>"
    + lbl("e-gelenek", 294, 182, ["geleneksel yaşam ve kültür", "zarar gördü"], boy=10.5, renk="#ff9f9f")
    + lbl("e-goc", 150, 50, ["Avrupa’dan yoğun göç"], boy=10.5, renk="#e6dcff")
    + lbl("e-tehlike", 120, 282, ["köklü yerli kültürler yok olma tehlikesinde"], boy=10.5, renk="#ffd166")
    + nota(38)
    + "</svg>"
)

# ---------- Bölüm 6: Osmanlı için sonuçlar ----------
S6 = (
    "<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Osmanlı için sonuçlar'>" + _ZEMIN
    + dunya(PE, "k56")
    + alan(PE, "r-osm", _osm16, op=".55", gizli=False)
    + ok(PE, "ipek", IPEK, renk="#ffd166", w=2.6, gizli=False)
    + ok(PE, "baharat", BAHARAT, renk="#ff9f43", w=2.6, gizli=False)
    + ok(PE, "okyanus", [(76, 8), (64, 1), (50, -4), (40, -8)], renk="#b8ffd6", w=2.6)
    + "<g id='sonuk' class='iz-gizli'>" + f"<path d='{yol_d(PE, IPEK, kapali=False)}' stroke='#1b2340' stroke-opacity='.65' stroke-width='6' fill='none'/>"
    + f"<path d='{yol_d(PE, BAHARAT, kapali=False)}' stroke='#1b2340' stroke-opacity='.65' stroke-width='6' fill='none'/></g>"
    + "<g id='liman'>" + "".join(sehir(PE, f"c-{k}", lo, la, ad, dx=dx, dy=dy, gizli=False, boy=9.5) for k, lo, la, ad, dx, dy in
                                 (("ist", 28.98, 41.01, "İstanbul", 0, -8), ("isk", 29.9, 31.2, "İskenderiye", -26, 4), ("hal", 37.1, 36.2, "Halep", 18, -2))) + "</g>"
    + "<g id='denizsonuk' class='iz-gizli'>" + f"<path d='{yol_d(PE, KARADENIZ)}' fill='#1b2340' fill-opacity='.5'/><path d='{yol_d(PE, AKDENIZ)}' fill='#1b2340' fill-opacity='.45'/></g>"
    + "</g>"
    + bant("OSMANLI İÇİN SONUÇLAR")
    + kutu("olumsuz", 8, 34, 122, ["Osmanlı ekonomisi", "olumsuz etkilendi"], renk="#ff9f9f", boy=10.5)
    + lbl("e-yeniyol", 300, 276, ["yeni deniz yolu (gösteriyoruz)"], boy=10, renk="#b8ffd6")
    + lbl("e-onem", 306, 92, ["İpek ve Baharat Yolları", "önemini kaybetti"], boy=10.5, renk="#ff9f9f")
    + lbl("e-ticaret", 104, 200, ["Karadeniz ve Akdeniz ticareti azaldı", "liman şehirleri önemini yitirdi"], boy=10.5, renk="#fff")
    + "<g id='gelir' class='iz-gizli'><rect x='196' y='196' width='108' height='92' rx='9' fill='#1b2340' fill-opacity='.9' stroke='#ff9f9f'/>"
    + "<text x='250' y='212' text-anchor='middle' fill='#fff' font-size='10' font-weight='700'>devletin gelirleri</text>"
    + "".join(f"<rect x='{210 + i * 22}' y='{280 - h}' width='14' height='{h}' fill='#ffd166'/>" for i, h in enumerate((56, 44, 30, 18)))
    + "<path d='M212,230 L290,268' stroke='#ff6b6b' stroke-width='2.4'/><path d='M282,268 L291,269 L288,260' stroke='#ff6b6b' stroke-width='2.4' fill='none'/></g>"
    + kutu("ayricalik", 196, 140, 196, ["Avrupalılara", "ticari ayrıcalıklar verildi"], renk="#ffd166", boy=10.5)
    + lbl("e-yetmedi", 294, 186, ["→ yeterli olmadı"], boy=11, renk="#ff9f9f")
    + NOT
    + "</svg>"
)

IZLE = {
    "baslik": "Coğrafi Keşifler ve Sömürgecilik",
    # ⚡ Hızlı'nın hap bilgisinde boşluklu cümleler (süslü parantezin ilk kelimesi doğru; açılınca akildaKalsin[i] ile birebir)
    "hap": [{"i": 3, "c": "Macellan ve Del Cano'nun yolculuğu Dünya'nın {yuvarlak|düz} olduğunu kanıtladı."},
            {"i": 4, "c": "Avrupa {zenginleşti|yoksullaştı}; yerli halklar ve kültürleri büyük zarar gördü."}],
    "bolumler": [
        {
            "baslik": "Yeni yollar arayışı",
            "sahne": S1,
            "adimlar": [
                {"s": "Sömürgecilik, bir devletin sınırları dışındaki toprakları ele geçirip oradaki halkın kaynaklarını kendi çıkarları için kullanmasıdır.",
                 "ac": ["tanim"], "vurgu": ["tanim"], "isaret": "tanim"},
                {"s": "On beşinci ve on altıncı yüzyıllarda Avrupalı devletler uzun deniz seyahatlerine çıktı. Bu süreci özellikle Portekiz ve İspanya başlattı.",
                 "kapa": ["tanim"], "ac": ["e-por", "e-isp"], "vurgu": ["e-por", "e-isp"], "isaret": "e-por"},
                {"s": "Osmanlı Devleti İpek ve Baharat Yollarını kontrol altına almıştı. Haritada yolları kabaca gösteriyoruz.",
                 "ac": ["e-osm", "ipek", "baharat", "e-ipek", "e-baharat", "e-kontrol"], "vurgu": ["r-osm"], "isaret": "e-kontrol"},
                {"s": "Bu yüzden Avrupalılar yeni ticaret yolları aramaya başladı.",
                 "kapa": ["e-kontrol"], "ac": ["yeniyol"], "isaret": "yeniyol"},
                {"s": "Avrupalılar Doğu'daki baharat, ipek, altın ve gümüş gibi değerli ürünlere ulaşmak istiyordu.",
                 "ac": ["urunler", "e-urun"], "vurgu": ["urunler"], "isaret": "e-urun"},
                {"s": "Daha çok zenginleşmek isteyen Avrupalı krallar da bu seyahatlere destek verdi.",
                 "ac": ["kral"], "vurgu": ["kral"], "isaret": "kral"},
                {"s": "Müslümanlardan öğrenilen pusula ve haritacılık gelişti. Okyanus şartlarına dayanıklı büyük gemiler yapıldı.",
                 "ac": ["arac"], "vurgu": ["p-pus"], "isaret": "arac"},
                {"s": "Hristiyanlığı yayma isteği ve yeni yerler görme merakı da seyahatlerde etkili oldu.",
                 "ac": ["e-merak"], "isaret": "e-merak"},
                {"s": "Akılda kalsın: Eski yollar Osmanlı'nın kontrolündeydi; Avrupalılar okyanuslarda yeni yollar aradı.",
                 "kapa": ["kral", "e-merak", "urunler", "e-urun"], "vurgu": ["yeniyol", "r-osm"], "isaret": "yeniyol"},
            ],
            "ozet": [2, 3, 6],
            "ara": {"sonra": 4, "soru": "Osmanlı'nın kontrol ettiği yollardan birine dokun.", "hedef": "ipek", "dokun": ["ipek", "yeniyol"], "es": {"baharat": "ipek"}},
            "sor": {"soru": "Avrupalı krallar deniz seyahatlerine neden destek verdi?",
                    "secenekler": ["Daha çok zenginleşmek istedikleri için", "Osmanlı ile ticareti artırmak istedikleri için"], "dogru": 0,
                    "ipucu": "Krallardan söz eden cümleyi hatırla."},
        },
        {
            "baslik": "Ümit Burnu ve Hindistan",
            "sahne": S2,
            "adimlar": [
                {"s": "Portekizli denizci Bartolomeu Dias, Afrika kıyıları boyunca güneye doğru yol aldı. Yolunu kabaca gösteriyoruz.",
                 "ac": ["e-portekiz", "e-dias", "g-dias", "dias"], "yol": {"n": "g-dias", "p": ["y-dias"]}, "sure": 5200, "isaret": "g-dias"},
                {"s": "Dias 1487 yılında Ümit Burnu'na ulaştı.",
                 "ac": ["e-umit"], "vurgu": ["e-umit"], "isaret": "e-umit"},
                {"s": "On yıl sonra, 1497 yılında Vasco da Gama da aynı yoldan güneye indi.",
                 "kapa": ["e-portekiz", "g-dias"], "ac": ["e-gama", "g-gama"], "vurgu": ["dias"], "isaret": "g-gama"},
                {"s": "Gama Ümit Burnu'nu geçti ve Hindistan'a ulaştı.",
                 "ac": ["gama"], "yol": {"n": "g-gama", "p": ["y-gama"]}, "sure": 5000, "isaret": "g-gama"},
                {"s": "Böylece ilk kez bir Avrupalı denizci deniz yoluyla Hindistan'a ulaşmış oldu.",
                 "ac": ["e-hint", "e-ilk"], "vurgu": ["e-hint"], "isaret": "e-ilk"},
                {"s": "Akılda kalsın: Dias 1487'de Ümit Burnu'na, Gama 1497'de Hindistan'a ulaştı.",
                 "kapa": ["e-ilk"], "vurgu": ["e-umit", "e-hint"], "isaret": "e-umit"},
            ],
            "ozet": [1, 3, 4],
            "sor": {"soru": "Dias ve Gama'nın Hindistan yolunda kıyısı boyunca güneye indiği kıtaya dokun.",
                    "hedef": "r-afr", "ad": "Afrika",
                    "ipucu": "Ümit Burnu'nun hangi kıtada olduğunu düşün. Hatırla."},
        },
        {
            "baslik": "Yeni bir kıta ve dünya turu",
            "sahne": S3,
            "adimlar": [
                {"s": "1492 yılında Kristof Kolomb Atlas Okyanusu'nu batıya doğru geçti. Yolunu kabaca gösteriyoruz.",
                 "ac": ["e-kolomb", "g-kol", "kolomb"], "yol": {"n": "g-kol", "p": ["y-kolomb"]}, "sure": 4200, "isaret": "g-kol"},
                {"s": "Kolomb, Amerika'nın doğusundaki adalara ayak bastı ama burayı Hindistan sandı.",
                 "ac": ["ada", "e-sandi"], "vurgu": ["ada"], "isaret": "e-sandi"},
                {"s": "Amerigo Vespucci, yaptığı yolculuklar sonucunda bu toprakların yeni bir kıta olduğunu fark etti.",
                 "kapa": ["e-sandi", "g-kol"], "ac": ["e-vesp"], "vurgu": ["e-vesp"], "isaret": "e-vesp"},
                {"s": "Ferdinand Macellan 1519'da yola çıktı. Dünya'nın çevresini dolaşmak için sürekli batıya gitti.",
                 "kapa": ["e-vesp", "e-kolomb"], "ac": ["e-mac", "g-mac", "mac1", "mac2"], "yol": {"n": "g-mac", "p": ["y-mac1", "y-mac2"]}, "sure": 6500,
                 "isaret": "g-mac"},
                {"s": "Ancak Macellan yolculuk sırasında öldürüldü.",
                 "ac": ["e-oldu"], "vurgu": ["e-oldu"], "isaret": "e-oldu"},
                {"s": "Seferi, Macellan'ın yardımcısı Del Cano tamamladı.",
                 "ac": ["mac3", "e-delcano"], "yol": {"n": "g-mac", "p": ["y-mac3"]}, "sure": 5500, "isaret": "g-mac"},
                {"s": "Bu yolculukla Dünya'nın yuvarlak olduğu kanıtlandı.",
                 "kapa": ["e-oldu", "e-delcano", "e-mac"], "ac": ["yuvarlak"], "vurgu": ["yuvarlak"], "isaret": "yuvarlak"},
                {"s": "Akılda kalsın: Kolomb 1492'de Amerika'ya ulaştı. Dünya turu, Dünya'nın yuvarlak olduğunu kanıtladı.",
                 "ac": ["e-kolomb"], "vurgu": ["ada", "yuvarlak"], "isaret": "yuvarlak"},
            ],
            "ozet": [1, 2, 6],
            "ara": {"sonra": 3, "soru": "Kolomb'un ayak bastığı adalar neresi? Dokun.", "hedef": "ada", "dokun": ["ada", "c-isp", "g-mac"]},
            "sor": {"soru": "Macellan öldürülünce seferi kim tamamladı?",
                    "secenekler": ["Amerigo Vespucci", "Del Cano"], "dogru": 1,
                    "ipucu": "Seferi tamamlayan, Macellan'ın yardımcısıydı. Hatırla."},
        },
        {
            "baslik": "Avrupa için sonuçlar",
            "sahne": S4,
            "adimlar": [
                {"s": "Avrupalı denizciler okyanusları aşarak Amerika kıtasına ulaştı. Daha önce bilinmeyen uygarlıklar, yeni bitki ve hayvan türleri tanındı.",
                 "ac": ["e-amerika", "e-yeni"], "vurgu": ["r-amerika"], "isaret": "e-amerika"},
                {"s": "Sömürgeleştirilen bu topraklardan Avrupa'ya patates, domates, mısır, kakao ve vanilya gibi yeni ürünler getirildi.",
                 "kapa": ["e-yeni"], "ac": ["urun", "e-urunyol", "e-urunler"], "yol": {"n": "urun", "p": ["y-e-urunyol"]}, "sure": 5000, "isaret": "urun"},
                {"s": "Avrupalı devletler sömürgelerden elde ettikleri altın, gümüş ve tarım ürünleriyle kısa sürede zenginleşti.",
                 "kapa": ["e-urunler"], "ac": ["zengin"], "vurgu": ["zengin"], "isaret": "zengin"},
                {"s": "Akdeniz üzerindeki ticaret yolları önemini kaybetti. Atlas Okyanusu kıyısındaki yollar ve liman kentleri gelişti.",
                 "kapa": ["zengin"], "ac": ["akd-sonuk", "e-akdeniz", "atlas", "e-atlas"], "vurgu": ["atlas"], "isaret": "e-atlas"},
                {"s": "Zenginleşen burjuva, yani ticaretle uğraşan sınıf, Rönesans ve Aydınlanma Çağı'nın ortaya çıkmasına katkıda bulundu.",
                 "kapa": ["e-akdeniz"], "ac": ["burjuva"], "vurgu": ["burjuva"], "isaret": "burjuva"},
                {"s": "Dünya'nın yuvarlak olduğunun kanıtlanması kilisenin görüşleriyle çelişti. Kiliseye güven sarsıldı; bu, Reform hareketlerinde etkili oldu.",
                 "kapa": ["burjuva"], "ac": ["kilise"], "vurgu": ["kilise"], "isaret": "kilise"},
                {"s": "Akılda kalsın: Coğrafi keşiflerle Avrupa zenginleşti, ticaret Atlas Okyanusu kıyılarına kaydı.",
                 "kapa": ["kilise", "urun"], "vurgu": ["atlas"], "isaret": "e-atlas"},
            ],
            "ozet": [1, 2, 3],
            "ara": {"sonra": 3, "soru": "Önemini kaybeden ticaret yolları nerede? Dokun.", "hedef": "akd-sonuk", "dokun": ["akd-sonuk", "atlas"], "gizle": ["urun"]},
            "sor": {"soru": "Patates, domates ve kakao Avrupa'ya hangi kıtadan getirildi? Kıtaya dokun.",
                    "hedef": "r-amerika", "ad": "Amerika",
                    "ipucu": "Bu ürünler, denizcilerin okyanusu aşarak ulaştığı yeni topraklardan geldi. Hatırla."},
        },
        {
            "baslik": "Yerli halklar için sonuçlar",
            "sahne": S5,
            "adimlar": [
                {"s": "Avrupalılar ele geçirdikleri topraklarda Hristiyanlık inancını, kendi dillerini ve kültürlerini zorla yaymaya başladı.",
                 "ac": ["zorla"], "vurgu": ["zorla"], "isaret": "zorla"},
                {"s": "Yerli halklar salgın hastalıklarla karşılaştı. Birçok insan hayatını kaybetti, nüfusları önemli ölçüde azaldı.",
                 "kapa": ["zorla"], "ac": ["salgin", "nufus", "silik"], "vurgu": ["nufus"], "isaret": "nufus"},
                {"s": "Geleneksel yaşam biçimleri ve kültürel değerleri de zarar gördü.",
                 "ac": ["e-gelenek"], "isaret": "e-gelenek"},
                {"s": "Yeni keşfedilen topraklara Avrupa'dan yoğun göçler yaşandı.",
                 "ac": ["goc", "e-goc"], "isaret": "goc"},
                {"s": "Amerika'daki Aztek, Maya ve İnka uygarlıkları yok olma tehlikesiyle karşı karşıya kaldı.",
                 "ac": ["e-aztek", "e-maya", "e-inka", "e-tehlike"], "vurgu": ["e-aztek", "e-maya", "e-inka"], "isaret": "e-inka"},
                {"s": "Avustralya'da yaşayan Aborjin halkları da aynı tehlikeyle karşılaştı.",
                 "ac": ["e-aborjin"], "vurgu": ["e-aborjin"], "isaret": "e-aborjin"},
                {"s": "Akılda kalsın: Sömürgecilik, yerli halkların nüfusuna ve kültürüne büyük zarar verdi.",
                 "kapa": ["e-goc", "goc"], "vurgu": ["nufus", "e-tehlike"], "isaret": "e-tehlike"},
            ],
            "ozet": [1, 4, 5],
            "ara": {"sonra": 3, "soru": "Avrupa'dan gelen göçleri gösteren hangisi? Dokun.", "hedef": "goc", "dokun": ["goc", "salgin", "nufus"]},
            "sor": {"soru": "Avrupalılar ele geçirdikleri topraklarda neyi zorla yaymaya başladı?",
                    "secenekler": ["Hristiyanlığı, kendi dillerini ve kültürlerini", "Patates, domates ve mısır tarımını"], "dogru": 0,
                    "ipucu": "Bölümün ilk cümlesini hatırla."},
        },
        {
            "baslik": "Osmanlı için sonuçlar",
            "sahne": S6,
            "adimlar": [
                {"s": "Büyük deniz seyahatleri Osmanlı Devleti'ni özellikle ekonomi alanında olumsuz etkiledi.",
                 "ac": ["olumsuz"], "vurgu": ["r-osm"], "isaret": "olumsuz"},
                {"s": "Yeni ticaret yolları bulununca Osmanlı'nın kontrolündeki İpek ve Baharat Yolları önemini kaybetti.",
                 "ac": ["okyanus", "e-yeniyol", "sonuk", "e-onem"], "vurgu": ["okyanus"], "isaret": "e-onem"},
                {"s": "Karadeniz ve Akdeniz ticaretinin canlılığı azaldı. Osmanlı liman şehirleri eski önemini yitirdi.",
                 "kapa": ["e-yeniyol"], "ac": ["denizsonuk", "e-ticaret"], "vurgu": ["liman"], "isaret": "e-ticaret"},
                {"s": "Bunun sonucunda devletin gelirleri büyük oranda azaldı.",
                 "ac": ["gelir"], "vurgu": ["gelir"], "isaret": "gelir"},
                {"s": "Osmanlı, bu yolları yeniden canlandırmak için Avrupalı devletlere ticari ayrıcalıklar verdi.",
                 "kapa": ["olumsuz"], "ac": ["ayricalik"], "vurgu": ["ayricalik"], "isaret": "ayricalik"},
                {"s": "Ancak verilen ayrıcalıklar, yolların ve Akdeniz ticaretinin eski önemini kazanması için yeterli olmadı.",
                 "ac": ["e-yetmedi"], "vurgu": ["e-yetmedi"], "isaret": "e-yetmedi"},
                {"s": "Akılda kalsın: Coğrafi keşiflerden sonra Osmanlı'nın ticaret yolları ve gelirleri zayıfladı.",
                 "kapa": ["ayricalik", "e-yetmedi"], "vurgu": ["gelir", "sonuk"], "isaret": "gelir"},
            ],
            "ozet": [1, 2, 3],
            "ara": {"sonra": 2, "soru": "Önemini kaybeden yollardan birine dokun.", "hedef": "ipek", "dokun": ["ipek", "okyanus"], "es": {"baharat": "ipek", "sonuk": "ipek"}},
            "sor": {"soru": "Osmanlı, Avrupalı devletlere ticari ayrıcalıkları neden verdi?",
                    "secenekler": ["Avrupalıların yeni kıtalara ulaşmasına yardım etmek için", "İpek ve Baharat Yollarını yeniden canlandırmak için"], "dogru": 1,
                    "ipucu": "Ayrıcalıklardan söz eden cümleyi hatırla."},
        },
    ],
    "kartlar": {
        "Sömürgecilik": {"bolum": 0, "kadar": 1, "vurgu": ["tanim"], "klip": [0, 2]},
        "Deniz Seyahatlerinin Nedenleri": {"bolum": 0, "kadar": 7, "vurgu": ["yeniyol", "p-pus"], "klip": [2, 8]},
        "Ümit Burnu ve Hindistan Yolu": {"bolum": 1, "kadar": 5, "vurgu": ["e-umit", "e-hint"], "klip": [0, 5]},
        "Amerika ve Dünya Turu": {"bolum": 2, "kadar": 7, "vurgu": ["ada", "yuvarlak"], "klip": [0, 7]},
        "Avrupa İçin Sonuçlar": {"bolum": 3, "kadar": 4, "vurgu": ["atlas", "e-akdeniz"], "klip": [1, 5]},
        "Yerli Halklar İçin Sonuçlar": {"bolum": 4, "kadar": 6, "vurgu": ["nufus", "e-tehlike"], "klip": [0, 6]},
        "Osmanlı İçin Sonuçlar": {"bolum": 5, "kadar": 6, "vurgu": ["sonuk", "gelir"], "klip": [0, 6]},
    },
}
