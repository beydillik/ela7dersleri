# Sosyal 2. dönem u6k4 — Problem Çözme ve Bilimsel Etik · İzle verisi (kitap s. 136–140)
# Kaynak: s. 136 (Serap'ın hikâyesi: Mahalledeki Çevre Kirliliği), s. 137 (problem, toplumsal sorun, altı adım), s. 138 (bilimsel etik, kaynakça, dipnot, intihal), s. 140 (çözüm ölçütleri).
# Yorum: kitap adımları sayfada iki sütun hâlinde, numarasız verir; sıra adımların kendi metninden çıkarıldı ("hazırlanan plana göre araştırma", "analiz edilen verilere dayanarak çözüm"): tanıma → model → araştırma → analiz → çözüm → değerlendirme.
#   Serap'ın yaptıklarının adımlarla eşleştirilmesi bizimdir. Ölçütlerden yalnız ekonomiklik, güvenilirlik, sürdürülebilirlik anlatılır; beşi de "Biliyor musun"da.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_bilim.py")).items() if not k.startswith("__")})
def serap(k=1.7): return koy(kadin("#c86bd6"), 0, 0, k)
EVLER = koy(ev(), 40, 226, 1.7) + koy(ev("#e3dccb", "#8a6bb8"), 124, 226, 1.7) + koy(market("#2f9e6e"), 226, 226, 1.35) + koy(konut(), 344, 226, 1.35)
YOL_ = "<rect y='226' width='400' height='74' fill='#8a93ad'/><path d='M0,228 H400' stroke='#c9d3f2' stroke-width='4'/>"
def kart3(id_, x, ic, s, w=112): return g(id_, f"<rect x='{x - w / 2}' y='46' width='{w}' height='104' rx='12' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + ic + "".join(T(x, 128 + 15 * i, t, 13.5) for i, t in enumerate(s)))

SOK = sahne("Serap bir sorun görüyor", YOL_ + g("evler", EVLER, gizli=False)
    + g("kutu", f"<g transform='translate(208 276) rotate(-84)'>{koy(copkutusu(), 0, 0, 1.2)}</g>", gizli=False, alan=(146, 246, 66, 46)) + g("cop", koy(cop(), 244, 288, 1.4) + koy(cop(), 300, 294, 1.2) + koy(cop(), 350, 286, 1.3), gizli=False, alan=(222, 244, 172, 52))
    + "<path id='y-yur' d='M20,290 L92,290' fill='none' stroke='none'/>" + nesne("serap", 20, 290, serap(), gizli=False)
    + g("anahtar", koy("<ellipse rx='62' ry='34' fill='#fff' stroke='#1b2340' stroke-width='2'/>" + koy(anahtar(), -8, -4, 1.7), 122, 126) + "<circle cx='100' cy='176' r='8' fill='#fff' stroke='#1b2340'/><circle cx='94' cy='198' r='5' fill='#fff' stroke='#1b2340'/>")
    + "<g id='toplum' class='iz-gizli'><rect width='400' height='300' fill='#34588f'/><rect y='226' width='400' height='74' fill='#3f7a55'/>" + g("kalabalik", halk(200, 262, 9, 1.35, 40) + halk(200, 292, 8, 1.35, 42), gizli=False) + "</g>"
    + kart3("s1", 72, koy(cop(), 70, 110, 1.4), ["çevre kirliliği"]) + kart3("s2", 200, koy(fabrika(), 196, 110, .62) + koy(carpi(), 200, 86, 1.1), ["işsizlik"]) + kart3("s3", 328, koy(araba("#e0565b"), 308, 98, .78) + koy(araba("#4f7cff"), 344, 112, .78), ["trafik"])
    + "<g id='tani' class='iz-gizli'><rect width='400' height='300' fill='#5b9bd0'/>" + YOL_ + koy(copkutusu(True), 318, 286, 1.7) + koy(cop(), 366, 288, 1.3) + koy(buyutec(), 296, 226, 2.4) + koy(kadin("#c86bd6"), 92, 290, 2.3)
    + f"<rect x='40' y='44' width='320' height='78' rx='14' fill='{KOYU}' stroke='{SARI}' stroke-width='2.5'/>" + T(200, 76, "Neden ortaya çıktı?", 19) + T(200, 106, "Kimleri etkiliyor?", 19) + "</g>"
    + bant("SERAP BİR SORUN GÖRÜYOR"), yer=226, gok="#5b9bd0")

def adim_(id_, x, n, s): return g(id_, f"<rect x='{x - 60}' y='32' width='120' height='26' rx='10' fill='{KOYU}' stroke='{SARI}' stroke-width='1.6'/>" + T(x, 50, f"{n}. {s}", 13.5, SARI))
PLAN = sahne("Serap işe koyuluyor", "<rect y='232' width='400' height='68' fill='#b98a55'/>"
    + g("plan", sayfa(12, 72, 124, 146, "#fff7e0") + "".join(f"<circle cx='34' cy='{y}' r='9' fill='#4f7cff'/>" + T(34, y + 4.5, str(i + 1), 13) + T(50, y + 5, s, 13.5, KOYU, "start") for i, (y, s) in enumerate(((98, "kutuları say"), (132, "sor"), (166, "yaz"), (198, "incele")))) + "<path d='M34,108 V122 M34,142 V156 M34,176 V188' stroke='#4f7cff' stroke-width='3'/>")
    + g("defter", koy(kitap("#c86bd6"), 326, 284, 1.9) + koy(kagit(), 374, 268, 1.2), gizli=False, alan=(292, 238, 100, 58))
    + "<g id='saha' class='iz-gizli'><rect width='400' height='300' fill='#5b9bd0'/>" + YOL_ + koy(market("#2f9e6e"), 300, 228, 2.1) + koy(copkutusu(), 52, 284, 1.4) + koy(copkutusu(True), 104, 284, 1.4) + koy(kadin("#c86bd6"), 176, 290, 2) + kisi(266, 290, "#2f9e6e", 2)
    + koy(balon("#fff", koy(soru("#1d6fa3", 24), 0, -21)), 176, 200, 1.35) + koy(balon("#fff", koy(satir(-16, 16, (-27, -21, -15)), 0, 0), True), 262, 200, 1.2) + "</g>"
    + "<g id='yollar' class='iz-gizli'><rect width='400' height='300' fill='#4a78a8'/><rect y='232' width='400' height='68' fill='#b98a55'/>"
    + "".join(f"<circle cx='{x}' cy='150' r='54' fill='#24305a' stroke='{SARI}' stroke-width='3'/>" + ic + T(x, 226, s, 16) for x, ic, s in ((72, koy(kagit(), 72, 150, 2.5) + tikli(88, 172, 10), "anket"), (200, koy(buyutec(), 192, 142, 2), "gözlem"), (328, koy(kisi(0, 0, "#4f7cff"), 306, 188, 1.5) + koy(kadin("#e08a3a"), 350, 188, 1.5), "görüşme"))) + "</g>"
    + g("grafik", sayfa(146, 72, 108, 146) + "<path d='M160,86 V200 H242' stroke='#1b2340' stroke-width='3' fill='none'/>" + "".join(f"<rect x='{x}' y='{200 - h}' width='18' height='{h}' fill='{c}' stroke='{KOYU}'/>" for x, h, c in ((168, 34, "#57d68d"), (192, 66, "#ffd166"), (216, 100, "#e0565b"))))
    + g("bulgu", sayfa(276, 72, 114, 146, "#fff7e0") + koy(copkutusu(True), 306, 140, .95) + T(306, 158, "dolu", 13, KOYU) + koy(copkutusu(), 360, 140, .95) + T(360, 158, "az", 13, KOYU) + koy(takvim(), 333, 206, .9))
    + adim_("e-a2", 70, 2, "Model") + adim_("e-a3", 200, 3, "Araştırma") + adim_("e-a4", 200, 4, "Analiz") + bant("SERAP İŞE KOYULUYOR"), yer=232, gok="#4a78a8", cim="#b98a55")

COZ = sahne("Çözüm ve değerlendirme", kart3("o1", 72, koy(copkutusu(), 72, 108, 1.3), ["yeni kutu"]) + kart3("o2", 200, koy(takvim(), 200, 106, 1.15), ["düzenli toplama"]) + kart3("o3", 328, koy(ses(), 322, 84, 1.2), ["bilgilendirme"])
    + g("olcut", "".join(f"<rect x='{x - 60}' y='172' width='120' height='34' rx='10' fill='#fff7e0' stroke='{KOYU}' stroke-width='1.5'/>" + T(x, 194, s, 14.5, KOYU) for x, s in ((72, "ekonomik mi?"), (200, "güvenilir mi?"), (328, "kalıcı mı?"))))
    + g("dusun", koy(kadin("#c86bd6"), 200, 292, 1.9), gizli=False)
    + "<g id='sun' class='iz-gizli'><rect width='400' height='300' fill='#5b9bd0'/><rect y='226' width='400' height='74' fill='#3f7a55'/>" + koy(muhtarlik(), 292, 228, 1.75) + g("cocuklar", koy(kadin("#c86bd6"), 124, 288, 1.75) + koy(cocuk(), 40, 288, 1.7) + koy(cocuk("#2f9e6e"), 82, 288, 1.7) + koy(kagit("#fff7e0"), 154, 256, 1.3), gizli=False, alan=(14, 210, 158, 82)) + g("muhtar", kisi(262, 288, "#5c677d", 1.9), gizli=False, alan=(234, 208, 56, 84)) + "</g>"
    + "<g id='temiz' class='iz-gizli'><rect width='400' height='300' fill='#7fb8e6'/>" + YOL_ + EVLER + "".join(koy(copkutusu(), x, 288, 1.45) for x in (50, 150, 250)) + koy(agac(), 340, 292, 1.05) + "</g>"
    + g("kontrol", f"<rect x='70' y='40' width='260' height='50' rx='14' fill='{KOYU}' stroke='{SARI}' stroke-width='2.5'/>" + T(172, 72, "Problem çözüldü mü?", 18) + koy(buyutec(), 298, 60, .8))
    + bant("BİRLİKTE ÇÖZELİM"), yer=226, gok="#4a78a8")

ETIK = sahne("Dürüst araştırmacı", g("ilke", koy(bilimci(), 140, 262, 2.7) + koy(kalkan(), 250, 190, 2.4))
    + g("sahte", sayfa(14, 64, 82, 124) + "<path d='M26,78 V172 H86' stroke='#1b2340' stroke-width='2.5' fill='none'/>" + "".join(f"<rect x='{x}' y='{172 - h}' width='13' height='{h}' fill='{c}' stroke='{KOYU}'/>" for x, h, c in ((32, 24, "#57d68d"), (50, 34, "#ffd166"), (68, 82, "#e0565b"))) + "<path d='M70,136 h10' stroke='#fff' stroke-width='3'/><g transform='translate(76 90) rotate(40)'><rect x='-4' y='-26' width='8' height='30' fill='#ffd166' stroke='#1b2340'/><path d='M-4,4 L0,13 L4,4 Z' fill='#1b2340'/></g>", tik=True, alan=(14, 64, 82, 124))
    + g("kopya", sayfa(120, 54, 60, 100, "#dfe6f5") + satir(130, 170, (70, 82, 94)) + sayfa(130, 86, 64, 102) + satir(140, 184, (104, 118, 132, 146, 160, 174), "#e0565b") , tik=True, alan=(118, 54, 78, 134))
    + g("liste", sayfa(212, 64, 82, 124) + "".join(koy(kitap(c), 226, y, .42) + satir(238, 284, (y - 4,)) for y, c in ((86, "#e0565b"), (108, "#4f7cff"), (130, "#2f9e6e"), (152, "#e08a3a"), (174, "#c86bd6"))), tik=True, alan=(212, 64, 82, 124))
    + g("dip", sayfa(308, 64, 82, 124) + satir(318, 380, (80, 92, 104, 116, 128)) + "<circle cx='380' cy='124' r='3' fill='#e0565b'/><path d='M318,146 H350' stroke='#1b2340' stroke-width='2'/>" + satir(326, 380, (158, 170), "#4f7cff") + "<circle cx='319' cy='158' r='3' fill='#e0565b'/>", tik=True, alan=(308, 64, 82, 124))
    + g("x1", koy(carpi(), 55, 214, 1.1)) + g("x2", koy(carpi(), 158, 214, 1.1)) + g("t1", tikli(253, 214, 14)) + g("t2", tikli(349, 214, 14))
    + lbl("l-sahte", 55, 252, ["değiştirilmiş", "sonuç"], 14) + lbl("l-kopya", 158, 252, ["intihal"], 15) + lbl("l-liste", 253, 252, ["kaynakça"], 15) + lbl("l-dip", 349, 252, ["dipnot"], 15)
    + bant("DÜRÜST ARAŞTIRMACI"), yer=300, gok="#34588f")

IZLE = {
    "baslik": "Bir problem nasıl çözülür?",
    "hap": [{"i": 1, "c": "Problem çözmenin {ilk|son} adımı, problemi tanımaktır."}, {"i": 3, "c": "Araştırma tahmine değil, {kanıta|söylentiye} dayanır."}],
    "bolumler": [
        {"baslik": "Serap bir sorun görüyor", "sahne": SOK, "adimlar": [
            {"s": "Serap okuldan dönerken sokakta biriken çöpleri fark etti. Kötü koku onu rahatsız etti.", "yol": {"n": "serap", "p": ["y-yur"]}, "vurgu": ["cop"], "isaret": "cop"},
            {"s": "Bazı kutular devrilmişti. Bazı sokaklarda ise hiç kutu yoktu.", "vurgu": ["kutu"], "isaret": "kutu"},
            {"s": "Çözüm gerektiren her durum bir problemdir. Anahtarını evde unutmak da bir problemdir.", "ac": ["anahtar"], "vurgu": ["anahtar"], "isaret": "anahtar"},
            {"s": "Toplumun büyük kısmını etkileyen problemlere toplumsal sorun denir.", "kapa": ["anahtar"], "ac": ["toplum"], "vurgu": ["kalabalik"], "isaret": "kalabalik"},
            {"s": "Çevre kirliliği, işsizlik ve trafik sorunları böyledir.", "ac": ["s1", "s2", "s3"], "vurgu": ["s1", "s2", "s3"], "isaret": "s3"},
            {"s": "Birinci adım, problemi tanımaktır. Neden ortaya çıktı, kimleri etkiliyor diye sorulur.", "kapa": ["toplum", "s1", "s2", "s3"], "ac": ["tani"], "vurgu": ["tani"], "isaret": "tani"},
            {"s": "Akılda kalsın: Yanlış tanınan problem, yanlış çözüme götürür.", "kapa": ["tani"], "isaret": "t-bas"}],
         "ozet": [2, 3, 4, 5],
         "ara": {"sonra": 1, "soru": "Kötü kokunun kaynağı hangisi? Dokun.", "hedef": "cop", "dokun": ["cop", "evler", "serap"], "gizle": ["kutu"]},
         "sor": {"soru": "Hangisi toplumsal sorundur?", "secenekler": ["Bir öğrencinin servisi kaçırması", "Bir şehirde çok kişinin işsiz olması"], "dogru": 1, "ipucu": "Toplumdan söz eden cümleyi hatırla."}},
        {"baslik": "Serap işe koyuluyor", "sahne": PLAN, "adimlar": [
            {"s": "İkinci adım model geliştirmektir. Çözüme giden bir yol haritası hazırlanır.", "ac": ["plan", "e-a2"], "vurgu": ["plan"], "isaret": "plan"},
            {"s": "Üçüncü adım araştırmadır. Serap çöp kutularını saydı, market çalışanlarına sorular sordu.", "kapa": ["e-a2"], "ac": ["saha", "e-a3"], "vurgu": ["saha"], "isaret": None},
            {"s": "Anket, gözlem ve görüşme bilgi toplamanın yollarıdır. Kaynaklar güvenilir olmalıdır.", "ac": ["yollar"], "vurgu": ["yollar"], "isaret": None},
            {"s": "Dördüncü adım verilerin analizidir. Bilgiler düzenlenir, tablo ya da grafik hâline getirilir.", "kapa": ["saha", "yollar", "e-a3"], "ac": ["grafik", "e-a4"], "vurgu": ["grafik"], "isaret": "grafik"},
            {"s": "Serap sonucu gördü: Sorun yalnız dikkatsizlik değildi. Temizlik hizmeti de yetersizdi.", "ac": ["bulgu"], "vurgu": ["bulgu"], "isaret": "bulgu"},
            {"s": "Akılda kalsın: Tahmine değil, kanıta güven.", "kapa": ["bulgu", "e-a4"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 3, "soru": "Bilgiler düzenlenince ortaya ne çıktı? Dokun.", "hedef": "grafik", "dokun": ["grafik", "plan", "defter"]},
         "sor": {"soru": "Serap'ın market çalışanlarına soru sorması hangi adımdır?", "secenekler": ["Araştırma", "Model geliştirme"], "dogru": 0, "ipucu": "Çöp kutularını saymaktan söz eden cümleyi hatırla."}},
        {"baslik": "Birlikte çözelim", "sahne": COZ, "adimlar": [
            {"s": "Beşinci adım çözüm üretmektir. Birden çok çözüm bulunur ve karşılaştırılır.", "ac": ["o1", "o2", "o3"], "vurgu": ["o1", "o2", "o3"], "isaret": "o2"},
            {"s": "Çözüm ekonomik mi, güvenilir mi, kalıcı mı? En uygun olan seçilir.", "ac": ["olcut"], "vurgu": ["olcut"], "isaret": "olcut"},
            {"s": "Serap ve arkadaşları, çözüm önerilerini muhtara sundu.", "kapa": ["o1", "o2", "o3", "olcut", "dusun"], "ac": ["sun"], "vurgu": ["cocuklar"], "isaret": "cocuklar"},
            {"s": "Belediye yeni çöp kutuları yerleştirdi. Temizlik hizmeti düzenli hâle geldi.", "kapa": ["sun"], "ac": ["temiz"], "vurgu": ["temiz"], "isaret": None},
            {"s": "Son adım değerlendirmedir: Problem çözüldü mü? Çözüm yetmediyse süreç yeniden gözden geçirilir.", "ac": ["kontrol"], "vurgu": ["kontrol"], "isaret": "kontrol"},
            {"s": "Akılda kalsın: İyi çözüm, uygulanabilen çözümdür.", "kapa": ["kontrol"], "isaret": "t-bas"}],
         "ozet": [0, 2, 3, 4],
         "ara": {"sonra": 2, "soru": "Öneriler kime anlatıldı? Dokun.", "hedef": "muhtar", "dokun": ["muhtar", "cocuklar"]},
         "sor": {"soru": "Çözüm uygulandı ama sokak yine kirlendi. Ne yapılmalı?", "secenekler": ["Problemden vazgeçilmeli", "Sürece yeniden bakılmalı"], "dogru": 1, "ipucu": "Değerlendirmeden söz eden cümleleri hatırla."}},
        {"baslik": "Dürüst araştırmacı", "sahne": ETIK, "adimlar": [
            {"s": "Araştırma yaparken dürüst, tarafsız ve sorumlu davranırız. Buna bilimsel etik denir.", "ac": ["ilke"], "vurgu": ["ilke"], "isaret": "ilke"},
            {"s": "Sonuçları değiştirmek ve gerçek dışı veri eklemek bilimsel etiğe aykırıdır.", "kapa": ["ilke"], "ac": ["sahte", "x1", "l-sahte"], "vurgu": ["sahte"], "isaret": "sahte"},
            {"s": "Başkasının bilgisini kaynak göstermeden kullanmak intihaldir. Bu, bilgi hırsızlığıdır.", "ac": ["kopya", "x2", "l-kopya"], "vurgu": ["kopya"], "isaret": "kopya"},
            {"s": "Doğrusu, yararlanılan kaynağı belirtmektir. Kaynakların listesine kaynakça denir.", "ac": ["liste", "t1", "l-liste"], "vurgu": ["liste"], "isaret": "liste"},
            {"s": "Sayfanın altına ya da çalışmanın sonuna konulan açıklama ya da kaynak bilgisine dipnot denir.", "ac": ["dip", "t2", "l-dip"], "vurgu": ["dip"], "isaret": "dip"},
            {"s": "Akılda kalsın: Başkasının emeğine saygı göster.", "kapa": ["x1", "x2", "t1", "t2"], "isaret": "t-bas"}],
         "ozet": [0, 1, 2, 3],
         "ara": {"sonra": 2, "soru": "Kaynağı yazılmadan kopyalanan hangisi? Dokun.", "hedef": "kopya", "dokun": ["kopya", "sahte"], "gizle": ["x1", "x2"]},
         "sor": {"soru": "Yararlanılan kitapların sıralandığı sayfa hangisi? Dokun.", "hedef": "liste", "ad": "Kaynakça", "ipucu": "Kaynakları belirtmekten söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Toplumsal Sorun": {"bolum": 0, "kadar": 5, "vurgu": ["kalabalik"], "klip": [2, 5]},
        "Problemi Tanıma": {"bolum": 0, "kadar": 6, "vurgu": ["tani"], "klip": [5, 7]},
        "Model Geliştirme": {"bolum": 1, "kadar": 1, "vurgu": ["plan"], "klip": [0, 1]},
        "Araştırma ve Analiz": {"bolum": 1, "kadar": 4, "vurgu": ["grafik"], "klip": [1, 5]},
        "Çözüm ve Değerlendirme": {"bolum": 2, "kadar": 5, "vurgu": ["kontrol"], "klip": [0, 5]},
        "Bilimsel Etik": {"bolum": 3, "kadar": 2, "vurgu": ["sahte"], "klip": [0, 2]},
        "Kaynakça ve İntihal": {"bolum": 3, "kadar": 5, "vurgu": ["liste"], "klip": [2, 5]},
    },
}
