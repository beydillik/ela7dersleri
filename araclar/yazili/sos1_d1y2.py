"""Sosyal Bilgiler 7 · 1. Dönem 2. Yazılı — Yazılıya Hazırlık verisi (#yazili2). Sınav 12 Ocak 2027 Salı.
Kapsam: okulun seçtiği Senaryo 1 (Kemal, 1 Ocak 2027): SB.7.2.1 (1), 7.2.2 (2), 7.3.1 (2), 7.3.2 (1) = 6 soru.
Sorular: MEB TEGM "Yazılıya Hazırlanıyorum" Sosyal Bilgiler 7, 1. Dönem 2. Yazılı (10 soru, çözümleriyle). MEB tablosu: 7.1.1 → 1 · 7.1.2 → 2 · 7.1.3 → 3 · 7.2.1 → 4 ·
  7.2.2 → 5-6 · 7.3.1 → 7-8 · 7.3.2 → 9-10. Senaryoya giren 7 soru (4–10): hepsi burada. MEB'de örneği olmayan iki yer için 2 ek soru, ders kitabından:
  Ek 1 İstanbul'un Fethi (s. 97, 101; 7.3.1'den sınavda 2 soru), Ek 2 yenilik ve nedeni (s. 126–128, 131; 7.3.2 "neden ve sonuçlarıyla").
Kemal'in çizgisi: az ama öz, alabileceği en çok puan. 7.2.1 1. yazılıda da vardı.
"Devşirme" kelimesi ders kitabında geçmiyor (yalnız Enderun, s. 142); bilgi MEB çözümünden (soru 8).
Çalıştır: python3 -I araclar/yazili/sos1_d1y2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from yazili import Yazili, BOS, DY, SINAV, SIRALA
import cizim_din as Z


def A(ad, *k): return {"ad": ad, "k": [y for x in k for y in (x if isinstance(x, list) else [x])]}
def SIRA(ad, *g): return {"ad": ad, "sira": [list(x) for x in g]}
def M(harf, soru, cevap, an, formul=None, puan=None):
    m = {"harf": harf, "soru": soru, "cevap": cevap, "anahtarlar": an}
    if formul: m["formul"] = formul
    if puan is not None: m["puan"] = puan
    return m
def P(bas, ornek, havuz, k): return {"bas": bas, "ornek": ornek, "havuz": havuz, "k": k}
def Q(m, tetik, notu, kisa, sec=None, *parcalar):
    """sec = (eksik, yanlış, ipucu, açıklama); benzer sorularda None (doğrudan yazma)."""
    m.update(kisaCevap=kisa, tetik=tetik, kalipNot=notu, basamak={"parcalar": list(parcalar)})
    if sec: m["basamak"] = {"sec": {"secenekler": [kisa, sec[0], sec[1]], "dogru": 0, "ipucu": sec[2], "aciklama": sec[3]}, "parcalar": list(parcalar)}
    return m
def KA(m, soru, ciftler, aciklama, kisa, tetik, notu):
    """Kısa akış (isim/terim): eşleştir → aklından yaz."""
    m.update(iskele={"tur": "eslestir", "soru": soru, "ciftler": [{"sol": a, "sag": b} for a, b in ciftler], "aciklama": aciklama}, kisaCevap=kisa, tetik=tetik)
    if notu: m["kalipNot"] = notu
    return m


K1, K2, K3, K4 = "SB.7.2.1", "SB.7.2.2", "SB.7.3.1", "SB.7.3.2"

Y = Yazili("sos1", "d1y2",
    baslik="1. Dönem 2. Yazılı", ders="Sosyal Bilgiler", senaryo="Senaryo 1", sure=40, tarih="2027-01-12", anim="d1y2", metinDinle=True,
    dagilim={K1: 1, K2: 2, K3: 2, K4: 1}, kazanimAd="konu",
    mebToplam=10,
    mebHaric=[{"no": 1, "kazanim": "SB.7.1.1", "ad": "Etkili iletişimin önemi"}, {"no": 2, "kazanim": "SB.7.1.2", "ad": "Özel gereksinimli bireyler için fırsat eşitliği"},
              {"no": 3, "kazanim": "SB.7.1.3", "ad": "Millî meseleler karşısında tutum ve davranışlar"}],
    giris="Okulun seçtiği senaryoda <b>6 soru</b> var: küreselleşme 1, Türkiye'nin sorunların çözümündeki rolü 2, Osmanlı'yı cihan devleti yapan politikalar 2, Osmanlı'da yenilikler 1. "
          "Küreselleşmeyi <b>1. yazılıdan biliyorsun</b>. Birçok sorunun cevabı <b>verilen metnin içinde</b>: önce metni oku. Çoğunda <b>1–3 cümle</b> yeter. <b>Hiçbir soruyu boş bırakma.</b>",
    soruGiris="Bunlar <b>MEB'in yazılıya hazırlık soruları</b>. Yazılıda sorular farklı olabilir ama <b>konular aynı</b>. Önce <b>★★★</b> olanları yap. Metin uzunsa 🔊 ile dinleyebilirsin.",
    kapsamDisi=["Etkili iletişim, ben dili, empati (1. yazılıda vardı)", "Özel gereksinimli bireyler ve fırsat eşitliği (1. yazılıda vardı)", "Millî meseleler, Millî Mücadele (1. yazılıda vardı)",
                "Osmanlı kültür ve medeniyeti: divan, vakıflar, ahilik, sanat (s. 136'dan sonrası; yalnız Enderun'u bil)"],
    puanNotu="Puanlar tahminidir: MEB dosyasında puan yok, okul farklı dağıtabilir. Provada senaryodaki gibi 6 soru var, toplam 100 puan.",
    kaynakNotu="Kapsam: okulun seçtiği Senaryo 1. Sorular: MEB “Yazılıya Hazırlanıyorum” Sosyal Bilgiler 7, 1. Dönem 2. Yazılı; metinler olduğu gibi. Ek sorular ders kitabının 97, 101 ve 126–128. sayfalarından; "
               "benzer sorular ve prova bizim yazdıklarımız. “Devşirme sistemi” ders kitabında geçmiyor, bilgi MEB çözümünden.")

# =====================================================================
# KONULAR (4). anim = araclar/izle/sos1/d1y2.py bölüm sıraları
# =====================================================================
Y.kazanim(kod=K1, ad="Küreselleşmenin insan ve toplum hayatında meydana getirdiği değişimi yorumlayabilme", kisa="Küreselleşme", soru=1, renk="#7048e8",
    konular=["u2k1", "u2k2"], sayfa="s. 58, 60–63, 65", anim=[0, 1], svg=Z.h_ikili("KÜRESELLEŞME", [("İletişim (+)", "saniyeler içinde haberleşme"), ("Ulaşım (+)", "birkaç saatte uzak ülke"), ("Kültür (−)", "aile sohbeti, gelenek azalır"), ("Sağlık, çevre (−)", "hastalık yayılır, kirlilik artar")], "Küreselleşmenin olumlu ve olumsuz etkileri"),
    maddeler=["<b>Küreselleşme:</b> dünyanın birbirine <b>daha bağlı</b> hâle gelmesi. (s. 60)",
              "<b>Olumlu:</b> uzaktaki insanlarla <b>hızlı ve kolay iletişim</b> kurarız. (s. 58, 62)",
              "<b>Olumlu:</b> yolculuklar kısaldı, başka ülkelerden alışveriş yapılabiliyor, <b>farklı kültürleri</b> tanıyoruz. (s. 58, 62)",
              "<b>Olumsuz:</b> popüler kültür yayılır, <b>kendi kültürümüz ve geleneklerimiz zayıflar</b>. (s. 62, 65)",
              "<b>Olumsuz:</b> ekranda uzun süre kalınca <b>aile içi iletişim zayıflar</b>. (MEB soru 4)",
              "<b>Olumsuz:</b> hastalıklar hızlı yayılır, çevre kirliliği artar. (s. 63)",
              "<b>Takılırsan bunu yaz:</b> “Olumlu: … çünkü … Olumsuz: … çünkü …” Örnekleri metinden al."],
    kelimeler=["birbirine bağlı dünya", "hızlı ve kolay iletişim", "aile içi iletişim zayıflar", "geleneklerden uzaklaşma", "olumlu + olumsuz"],
    hatalar=[{"yanlis": "Yalnız olumlu etkiyi yazmak.", "dogru": "Soru ikisini de istiyor: bir olumlu, bir olumsuz."},
             {"yanlis": "“Telefon kötüdür.” yazıp bırakmak.", "dogru": "Metinden örnek ver: “Aile sohbeti azaldı, çünkü saatlerce video izliyor.”"}],
    tekrar=[{"c": "Küreselleşme, dünyanın birbirine daha {bağlı|uzak} hâle gelmesidir.", "s": "s. 60"},
            {"c": "Genel ağ sayesinde uzaktaki arkadaşına {saniyeler içinde|aylar sonra} yazabilirsin.", "s": "s. 58"},
            {"c": "Popüler kültür yayılınca geleneklerimiz {zayıflayabilir|hiç değişmez}.", "s": "s. 62, 65"},
            {"c": "Ekranda uzun süre kalınca aile içi iletişim {zayıflar|güçlenir}.", "s": "MEB soru 4"},
            {"c": "Küreselleşen dünyada hastalıklar daha {hızlı|yavaş} yayılır.", "s": "s. 63"},
            {"c": "Etkiyi yazınca {çünkü|belki} ile nedenini eklerim.", "s": "cevap kalıbı"}])

Y.kazanim(kod=K2, ad="Bölgesel ve küresel sorunların çözümünde ülkemizin rolünü özetleyebilme", kisa="Türkiye'nin Rolü", soru=2, renk="#1a7f86",
    konular=["u2k4", "u2k5"], sayfa="s. 63, 69, 70, 72, 74–76", anim=[2, 3], svg=Z.h_ikili("TÜRKİYE'NİN ROLÜ", [("Ara bulucu", "tarafları masada buluşturur"), ("TİKA", "okul, hastane, su kuyusu"), ("Türk Kızılay", "gıda, çadır, giyim"), ("AFAD", "arama kurtarma, afet")], "Türkiye'nin ara buluculuğu ve yardım kuruluşları"),
    maddeler=["<b>Ara buluculuk:</b> anlaşamayan tarafları bir araya getirip <b>barış için uğraşmak</b>. (s. 72)",
              "<b>Tahıl anlaşması:</b> Türkiye, Rusya ile Ukrayna arasında ara bulucu oldu. Anlaşma <b>İstanbul'da</b> imzalandı. (s. 76)",
              "Sonucu: tahıl ihtiyacı olan ülkelere <b>güvenle ulaştı</b>, <b>açlık sorunu azaldı</b>. (MEB soru 5)",
              "<b>TİKA:</b> okul ve hastane yapar, su kuyusu açar (MEB soru 6); hastanelere cihaz verir. (s. 63, 70)",
              "<b>Türk Kızılay:</b> gıda, çadır, giyim yardımı götürür. (s. 76; MEB soru 6)",
              "<b>AFAD:</b> afetlerde arama kurtarma yapar, yardımı yönetir. (s. 69, 75; MEB soru 6)",
              "<b>Takılırsan bunu yaz:</b> “Türkiye ara bulucu oldu. Böylece dünya barışına katkı sağladı.”"],
    kelimeler=["ara bulucu", "barış, uzlaşma", "tahıl → açlık azaldı", "TİKA: okul, hastane, kuyu", "Kızılay: gıda, çadır", "AFAD: arama kurtarma"],
    hatalar=[{"yanlis": "“Türkiye savaşa katıldı.”", "dogru": "Türkiye tarafsız kaldı, iki tarafı masada buluşturdu."},
             {"yanlis": "Yalnız kuruluşun adını yazmak: “AFAD”.", "dogru": "Yanına ne yaptığını yaz: “AFAD: arama kurtarma yapar.”"},
             {"yanlis": "TİKA ile Kızılay'ın işini karıştırmak.", "dogru": "TİKA kalıcı yapılar yapar (okul, hastane). Kızılay acil yardım götürür (gıda, çadır)."}],
    tekrar=[{"c": "Anlaşamayan tarafları masada buluşturan ülke {ara bulucu|gözlemci} olur.", "s": "s. 72"},
            {"c": "Tahıl anlaşması {İstanbul'da|Paris'te} imzalandı.", "s": "s. 76"},
            {"c": "Tahıl ihtiyacı olan ülkelere ulaşınca {açlık|turizm} sorunu azaldı.", "s": "MEB soru 5"},
            {"c": "Okul ve hastane yapan kuruluş: {TİKA|AFAD}", "s": "MEB soru 6"},
            {"c": "Gazze'ye İyilik Gemisi gönderen kuruluş: Türk {Kızılay|Hava Yolları}", "s": "s. 76"},
            {"c": "Afette arama kurtarma yapan kuruluş: {AFAD|TİKA}", "s": "MEB soru 6"},
            {"c": "Türkiye'nin yardımları dünya {barışına|savaşına} katkı sağlar.", "s": "s. 75"}])

Y.kazanim(kod=K3, ad="Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikaları sorgulayabilme", kisa="Osmanlı'yı Büyüten Politikalar", soru=2, renk="#c2410c",
    konular=["u3k1", "u3k2", "u3k3", "u3k11"], sayfa="s. 93–95, 97, 101, 142", anim=[4, 5, 6], svg=Z.h_ikili("OSMANLI NASIL BÜYÜDÜ?", [("İskân", "Türkleri yeni yere yerleştir"), ("İstimalet", "halkın gönlünü kazan"), ("Devşirme", "yetenekli çocuğu yetiştir"), ("Merkezî otorite", "tek elden, düzenli yönet")], "Osmanlı'nın cihan devleti olmasını sağlayan politikalar"),
    maddeler=["<b>İskân:</b> Anadolu'daki Türkleri fethedilen yerlere <b>yerleştirmek</b>. Amaç: <b>Türk nüfusunu artırmak</b>, güvenliği sağlamak, orada kalıcı olmak. (s. 94, MEB soru 7)",
              "<b>İstimalet:</b> halkın dinine ve diline karışmamak, <b>adil davranmak</b>. Amaç: halkın <b>gönlünü kazanmak</b>, devlete bağlamak. (s. 95)",
              "<b>Devşirme sistemi:</b> yetenekli çocuklar seçilir, eğitilir; <b>devlet adamı ve asker</b> olur. (MEB soru 8)",
              "<b>Enderun:</b> sarayın içindeki okul. Üst düzey yönetici yetiştirir. (s. 142)",
              "<b>Merkezî otorite:</b> kararların <b>merkezden</b> alınması. Ülkede düzen olur, devlet güçlenir. (s. 93)",
              "<b>İstanbul'un Fethi (1453):</b> topraklar birleşti, <b>İpek Yolu</b> Osmanlı'ya geçti. Cihan devleti olma yolunda büyük adım. (s. 101)",
              "<b>Takılırsan bunu yaz:</b> metinde “yerleştirme” varsa iskân, “dinine, diline karışmama” varsa istimalet."],
    kelimeler=["iskân = yerleştir", "istimalet = gönül kazan", "devşirme → devlet adamı, asker", "Enderun: saray okulu", "merkezî otorite: düzen", "İpek Yolu"],
    hatalar=[{"yanlis": "İskân ile istimaleti karıştırmak.", "dogru": "İskân yerleştirmek. İstimalet hoşgörüyle gönül kazanmak."},
             {"yanlis": "Politikanın adını yazıp amacını yazmamak.", "dogru": "Ad + amaç: “İskân: Türk nüfusunu artırıp orada kalıcı olmak için.”"},
             {"yanlis": "“Osmanlı, halkın dinini zorla değiştirdi.”", "dogru": "İstimalet tam tersi: dinine ve diline karışmadı."}],
    tekrar=[{"c": "Türk aileleri yeni topraklara yerleştirmek: {iskân|istimalet} politikası", "s": "s. 94"},
            {"c": "Halkın dinine, diline karışmayıp gönlünü kazanmak: {istimalet|iskân} politikası", "s": "s. 95"},
            {"c": "İskânın amacı Türk nüfusunu artırmak ve orada {kalıcı|misafir} olmaktır.", "s": "s. 94"},
            {"c": "Yetenekli çocukların devlet için yetiştirildiği sistem: {devşirme|matbaa}", "s": "MEB soru 8"},
            {"c": "Saraydaki yönetici okulu: {Enderun|sıbyan mektebi}", "s": "s. 142"},
            {"c": "Kararların merkezden alınması ülkede {düzeni|karışıklığı} sağlar.", "s": "s. 93"},
            {"c": "İstanbul'un Fethi'yle {İpek Yolu|Kral Yolu} Osmanlı'nın kontrolüne geçti.", "s": "s. 101"}])

Y.kazanim(kod=K4, ad="Değişen dünya dengeleri karşısında Osmanlı Devleti'nin uyguladığı yenilikleri neden ve sonuçlarıyla yorumlayabilme", kisa="Osmanlı'da Yenilikler", soru=1, renk="#2f9e44",
    konular=["u3k7", "u3k8", "u3k9"], sayfa="s. 122, 124–130", anim=[7, 8, 9], svg=Z.h_ikili("NEDEN → YENİLİK", [("Kitap az, pahalı", "matbaa (1727)"), ("Büyük yangınlar", "Tulumbacılar (1720)"), ("Yeniçeri isyanları", "ocak kaldırıldı (1826)"), ("Ucuz Avrupa malı", "yerli fabrikalar")], "Osmanlı'da yenilikler ve nedenleri"),
    maddeler=["<b>Niçin yenilik?</b> Osmanlı, Avrupa'nın <b>gerisinde kaldığını</b> fark etti, yeniden <b>güçlenmek</b> istedi. (s. 124)",
              "<b>Matbaa (1727, Lale Devri):</b> kitap basımı <b>hızlandı</b>, kitaplar <b>ucuzladı</b>, bilgi yayıldı. (s. 125, MEB soru 9)",
              "<b>Tulumbacılar Ocağı (1720):</b> ilk itfaiye. Nedeni: İstanbul'daki büyük yangınlar. (s. 126)",
              "<b>Nizâm-ı Cedîd Ordusu (III. Selim):</b> Avrupa usulüne göre eğitilen yeni ordu. Nedeni: Yeniçeri Ocağı'nın <b>disiplini bozulmuştu</b>. (s. 127)",
              "<b>1826 (II. Mahmud):</b> isyan eden <b>Yeniçeri Ocağı kaldırıldı</b>, yerine yeni ordu kuruldu. (s. 128)",
              "<b>Sanayi:</b> Avrupa'nın makineyle yaptığı <b>ucuz mallar</b> geldi. Esnaf <b>rekabet edemedi</b>, yerli üretim zayıfladı. Osmanlı da fabrikalar kurdu ama para ve teknoloji yetmedi. (s. 122, 130, MEB soru 10)",
              "<b>İki yenilik daha:</b> Takvim-i Vekayi (1831): ilk resmî gazete, kararları <b>halka duyurmak</b> için. Tanzimat Fermanı (1839): herkesin <b>can ve mal güvenliği</b> için. (s. 124, 128)",
              "<b>Takılırsan bunu yaz:</b> neden: “Avrupa'nın gerisinde kalmıştı.” Sonuç: “Devlet güçlenmeye çalıştı, … kolaylaştı.”"],
    kelimeler=["matbaa: hızlı, ucuz kitap", "Tulumbacılar: itfaiye", "Nizâm-ı Cedîd: yeni ordu", "1826: Yeniçeri Ocağı kaldırıldı", "ucuz mal → esnaf zor durumda", "fabrika: yerli üretim"],
    hatalar=[{"yanlis": "Neden sorulunca sonucu yazmak.", "dogru": "Neden = önce olan. Sonuç = sonra olan."},
             {"yanlis": "“Ucuz Avrupa malları esnafı zengin etti.”", "dogru": "Tersi: esnaf rekabet edemedi, atölyeler kapandı."},
             {"yanlis": "İki sonuç isteyen soruya bir tane yazmak.", "dogru": "Say: kitaplar ucuzladı, bilgi hızla yayıldı. İki oldu."}],
    tekrar=[{"c": "Matbaa kurulunca kitaplar {ucuzladı|pahalandı}.", "s": "MEB soru 9"},
            {"c": "İlk Türk matbaasını {İbrahim Müteferrika|Mimar Sinan} açtı.", "s": "s. 125"},
            {"c": "Tulumbacılar Ocağı {yangınları|savaşları} söndürmek için kuruldu.", "s": "s. 126"},
            {"c": "III. Selim'in Avrupa usulü yeni ordusu: {Nizâm-ı Cedîd|Yeniçeri Ocağı}", "s": "s. 127"},
            {"c": "II. Mahmud 1826'da {Yeniçeri Ocağı'nı|matbaayı} kaldırdı.", "s": "s. 128"},
            {"c": "Ucuz Avrupa malları gelince Osmanlı esnafı {rekabet edemedi|zenginleşti}.", "s": "s. 130"},
            {"c": "Osmanlı yerli üretimi güçlendirmek için {fabrikalar|kaleler} kurdu.", "s": "MEB soru 10"},
            {"c": "Takvim-i Vekayi, kararları halka duyuran ilk resmî {gazetedir|okuldur}.", "s": "s. 128"}])

# =====================================================================
# CEVAP KALIPLARI
# =====================================================================
Y.formul(id="artieksi", ad="Olumlu ve olumsuz", kalip="Olumlu: … çünkü … · Olumsuz: … çünkü …", ne="“Olumlu ve olumsuz etkilerini açıklayınız” sorularında", ornek="Olumlu: Uzaktaki arkadaşıyla konuşur, çünkü genel ağ hızlıdır.")
Y.formul(id="rol", ad="Türkiye'nin rolü", kalip="Türkiye ara bulucu oldu. Böylece … sorunu azaldı.", ne="“Nasıl bir rol üstlenmiştir?” sorularında", ornek="Ara bulucu oldu, barışa katkı sağladı.")
Y.formul(id="kurum", ad="Kuruluş + işi", kalip="TİKA: okul, hastane · Kızılay: gıda, çadır · AFAD: arama kurtarma", ne="“Kuruluşları yazınız, çalışmalarını açıklayınız” sorularında", ornek="AFAD: afetlerde arama kurtarma yapar.")
Y.formul(id="politika", ad="Politika + amaç", kalip="Yerleştirme → iskân (Türk nüfusu artsın, güvenlik olsun) · dinine karışmama → istimalet (gönül kazanmak)", ne="“Politikanın adını ve amacını yazınız” sorularında", ornek="İskân: Türk nüfusunu artırıp orada kalıcı olmak için.")
Y.formul(id="katki", ad="Devlete katkısı", kalip="Nitelikli devlet adamı + asker + güçlü merkez", ne="“Büyümesine nasıl katkı sağladı?” sorularında", ornek="Devlet, bilgili yöneticiler ve asker kazandı.")
Y.formul(id="sonuc", ad="İki sonuç", kalip="1. … 2. … (hız, fiyat, bilgi, eğitim)", ne="“Sonuçlarından ikisini yazınız” sorularında", ornek="Kitaplar ucuzladı. Bilgi hızla yayıldı.")
Y.formul(id="neden", ad="Neden → sonuç", kalip="Önce olan: neden · Sonra olan: sonuç", ne="“Nedenini yazınız”, “Nasıl etkilemiştir?” sorularında", ornek="Neden: ucuz mal geldi. Sonuç: atölyeler kapandı.")

# =====================================================================
# MEB SORULARI (7) + 2 ek soru — ★★★ 4, 5, 7, 9, 10 · ★★ 6, 8, Ek 1, Ek 2
# =====================================================================
N4 = "Olumlu + olumsuz → “Olumlu: … çünkü …” “Olumsuz: … çünkü …”"
Y.meb(id="m4", no=4, kazanim=K1, oncelik=3,
    metin=["Ayşe; dedesinin eskiden sadece radyodan dinleyebildiği türküleri, akıllı telefonu sayesinde Meksika'daki arkadaşı Maria'ya saniyeler içinde gönderebilmektedir. Ayşe, aynı akıllı telefonda saatlerce popüler kültür içerikli videolar izlemekte, akşam yemeklerinde ailesiyle sohbet etmekten sıkılmakta ve geleneksel bayram ziyaretlerine gitmeyi gereksiz görmektedir."],
    maddeler=[Q(M("a", "Metne göre, küreselleşen dünyada iletişim teknolojilerinin Ayşe'nin hayatındaki olumlu ve olumsuz etkilerini gerekçeleriyle açıklayınız.",
        "Olumlu: İletişim teknolojileri sayesinde Ayşe, farklı ülkelerdeki insanlarla hızlı ve kolay iletişim kurar. Olumsuz: Ekranda uzun süre vakit geçirdiği için aile içi iletişimi zayıflamış, geleneklerden uzaklaşmıştır.",
        [A("Olumlu etki: uzaktakiyle iletişim", "iletişim kur", "haberleş", "konuş", "gönder", "maria", "arkadaşı", "paylaş"), A("Gerekçesi: hızlı, kolay", "hızlı", "kolay", "saniye", "anında", "internet", "genel ağ", "teknoloji sayes", "telefon sayesinde", "telefonu sayesinde"),
         A("Olumsuz etki: aile iletişimi, gelenek", "aile", "sohbet", "gelenek", "bayram", "ziyaret"), A("Gerekçesi: ekranda uzun süre", "ekran", "video", "saatlerce", "uzun süre", "popüler", "hep telefon", "telefona bak", "sürekli telefon", "telefonla")], "artieksi"),
        ["olumlu ve olumsuz etkilerini", "gerekçeleriyle"], N4,
        "Olumlu: Uzaktaki arkadaşıyla iletişim kurar, çünkü telefonla saniyeler içinde haberleşir. Olumsuz: Ailesiyle sohbeti azaldı, çünkü saatlerce video izliyor.",
        ("Olumlu: Uzaktaki arkadaşıyla iletişim kurar.", "Olumlu: Telefonu güzeldir. Olumsuz: Türkü dinliyor.", "Soru iki etki istiyor: olumlu ve olumsuz. Nedenlerini de ekle.", "Bir olumlu, bir olumsuz etki var; ikisinin de nedeni “çünkü” ile yazılmış. (MEB çözümü)"),
        P("Olumlu: Meksika'daki kişiyle", "kolayca iletişim kurar", ["kavga eder", "yarış yapar"], ["iletişim", "görüş", "haberleş", "konuş", "gönder"]),
        P("Neden? Çünkü akıllı telefon türküyü", "saniyeler içinde gönderir", ["siler", "çok yavaş açar"], ["saniye", "hızlı", "anında", "kolay"]),
        P("Olumsuz: Akşam yemeğinde", "ailesiyle sohbet etmiyor", ["çok hızlı yiyor", "türkü söylüyor"], ["aile", "sohbet"]),
        P("Neden? Çünkü telefonda", "saatlerce video izliyor", ["pil kalmıyor", "ödev yapıyor"], ["video", "saatlerce", "ekran"]))],
    ikizler=[{"metin": ["Kerem, bilgisayar oyununu Japonya'daki ve Brezilya'daki çocuklarla birlikte oynuyor. Bu sayede İngilizcesi ilerledi, yeni arkadaşlar edindi. Ama artık mahalledeki arkadaşlarıyla dışarı çıkmıyor. Ninesinin yaptığı mantıyı istemiyor, her gün hazır yemek söylüyor."],
        "maddeler": [Q(M("a", "Metne göre küreselleşmenin Kerem'in hayatındaki bir olumlu ve bir olumsuz etkisini gerekçesiyle açıklayınız.",
            "Olumlu: Başka ülkelerden arkadaşlar edindi, İngilizcesi ilerledi; çünkü genel ağ sayesinde onlarla oynuyor. Olumsuz: Mahalledeki arkadaşlarından ve kendi yemeklerimizden uzaklaştı; çünkü zamanını ekranda geçiriyor, hazır yemek yiyor.",
            [A("Olumlu etki", "yeni arkadaş", "arkadaş edin", "ingilizce", "farklı ülke", "başka ülke", "farklı kültür", "yabancı"), A("Gerekçesi", "japonya", "brezilya", "genel ağ", "internet", "birlikte oyna", "onlarla oyn"),
             A("Olumsuz etki", "mahalle", "dışarı çık", "yemeklerimiz", "kültürümüz", "mantı", "gelenek", "nine"), A("Gerekçesi", "ekran", "bilgisayar", "hazır yeme", "sürekli oyun")], "artieksi"),
          ["bir olumlu ve bir olumsuz", "gerekçesiyle"], N4, "Olumlu: Yeni arkadaşlar edindi, çünkü genel ağ ile birlikte oynuyorlar. Olumsuz: Kendi yemeklerimizden uzaklaştı, çünkü hazır yemeğe alıştı.", None,
          P("Olumlu: Kerem uzak ülkelerden", "yeni arkadaşlar edindi", ["hediye çaldı", "çok korktu"], ["arkadaş"]), P("Neden? Çünkü", "genel ağ ile birlikte oynuyorlar", ["aynı evde oturuyorlar", "mektup yazıyorlar"], ["genel ağ", "internet", "birlikte oyn"]),
          P("Olumsuz: Kerem", "kendi yemeklerimizden uzaklaştı", ["oyundan uzaklaştı", "okuldan uzaklaştı"], ["yemeklerimiz", "mantı"]), P("Neden? Çünkü her gün", "hazır yemek yiyor", ["okula gidiyor", "kitap okuyor"], ["hazır"]))]}])

N5 = "Rol → “Ara bulucu oldu: iki tarafı masada buluşturdu.”"
N5b = "Katkı → “Böylece … ulaştı, … sorunu azaldı.”"
ARA = ["ara bulu", "arabulu", "kolaylaştırıcı", "aracı ol", "aracılık", "barıştır", "uzlaştır"]
Y.meb(id="m5", no=5, kazanim=K2, oncelik=3,
    metin=["Türkiye, Karadeniz'deki tahıl sevkiyatını etkileyen Rusya-Ukrayna krizi ve gıda tedarik sorunları karşısında taraflarla yürüttüğü diplomatik görüşmeler sayesinde uluslararası bir anlaşmaya ev sahipliği yapmıştır. Böylece küresel gıda güvenliğinin sağlanmasına ve açlık sorununun çözümüne önemli katkılar sunmuştur."],
    maddeler=[
        Q(M("a", "Bu habere göre Türkiye, küresel sorunun çözümünde nasıl bir rol üstlenmiştir?", "Türkiye, Rusya ile Ukrayna arasında ara bulucu ve kolaylaştırıcı bir rol üstlenmiştir. Anlaşma İstanbul'da imzalanmıştır.",
            [A("Ara bulucu", ARA), A("İki tarafı buluşturdu", "rusya", "ukrayna", "iki taraf", "taraflar", "görüştü", "görüşme", "ev sahipliği", "anlaşma")], "rol"),
          ["nasıl bir rol üstlenmiştir"], N5, "Ara bulucu oldu. Rusya ile Ukrayna'yı anlaşma için buluşturdu.",
          ("Anlaşma imzalandı.", "Türkiye savaşa katıldı, bir tarafı tuttu.", "Rolün bir adı var: iki tarafın arasını bulan kişiye ne denir?", "Rolün adı “ara bulucu”; kimlerin arasında olduğu da yazılmış. (MEB çözümü)"),
          P("Türkiye'nin rolünün adı:", "ara bulucu", ["izleyici", "satıcı"], ARA), P("Kimleri buluşturdu?", "Rusya ile Ukrayna'yı", ["Almanya ile Fransa'yı", "iki futbol takımını"], ["rusya", "ukrayna"])),
        Q(M("b", "Türkiye'nin tutumu, sorunun çözümüne hangi yönde katkı sağlamıştır?", "Tahılların ihtiyaç sahibi ülkelere güvenle ulaşması sağlanmış, dünyada yaşanabilecek gıda ve açlık krizi azalmıştır.",
            [A("Tahıl ulaştı", "tahıl", "buğday", "ulaş", "gönderil", "sevkiyat"), A("Açlık, gıda sorunu azaldı", "açlık", "açlığ", "gıda", "kıtlık", "aç kalma")], "rol"),
          ["hangi yönde katkı"], N5b, "Tahıl ihtiyacı olan ülkelere ulaştı. Açlık sorunu azaldı.",
          ("Tahıl ihtiyacı olan ülkelere ulaştı.", "Türkiye'nin turist sayısı arttı.", "Tahıl ulaşınca hangi sorun azalır?", "Önce ne oldu, sonra hangi sorun azaldı: iki adım da var. (MEB çözümü)"),
          P("Anlaşmadan sonra gemilerdeki", "tahıl ülkelere ulaştı", ["petrol denize döküldü", "yolcular indi"], ["tahıl"]), P("Böylece dünyada", "açlık sorunu azaldı", ["trafik sorunu azaldı", "kuraklık başladı"], ["açlık", "gıda"]))],
    ikizler=[{"metin": ["Etiyopya ile Somali arasında bir sorun yaşanıyordu. Türkiye iki ülkeyle de görüştü, temsilcilerini aynı masada buluşturdu. Görüşmelerde sorunu savaşmadan, konuşarak çözmeleri için çalıştı."],
        "maddeler": [
            Q(M("a", "Türkiye bu sorunda nasıl bir rol üstlenmiştir?", "Türkiye, Etiyopya ile Somali arasında ara bulucu olmuştur.", [A("Ara bulucu", ARA), A("İki tarafı buluşturdu", "etiyopya", "somali", "iki ülke", "iki taraf", "taraflar", "aynı masa")], "rol"),
              ["nasıl bir rol üstlenmiştir"], N5, "Ara bulucu oldu. Etiyopya ile Somali'yi buluşturdu.", None,
              P("Türkiye'nin rolünün adı:", "ara bulucu", ["seyirci", "hakem yardımcısı"], ARA), P("Kimleri buluşturdu?", "Etiyopya ile Somali'yi", ["Rusya ile Çin'i", "iki okulu"], ["etiyopya", "somali"])),
            Q(M("b", "Türkiye'nin bu tutumu dünya barışına nasıl katkı sağlar?", "Sorun savaşa dönüşmeden konuşarak çözülür, insanlar zarar görmez, barış korunur.", [A("Savaş önlenir", "savaş önle", "savaşmadan", "savaşı önle", "savaş çıkma", "savaş olma", "savaşa dön", "çatışma"), A("Barış, insanlar zarar görmez", "barış koru", "barış sağla", "barış ol", "barış içinde", "zarar görme", "huzur", "güven", "ölme")], "rol"),
              ["dünya barışına nasıl katkı"], "Barışa katkı → “Savaş önlenir. İnsanlar zarar görmez.”", "Savaş önlenir, insanlar zarar görmez.", None,
              P("Konuşarak çözülürse", "savaş önlenir", ["okullar kapanır", "yollar uzar"], ["savaş"]), P("Böylece insanlar", "zarar görmez", ["geç kalır", "aç kalır"], ["zarar görme", "huzur", "güven"]))]}])

KUR = ["tika", "kızılay", "afad", "ihh", "diyanet vakf", "maarif vakf", "yunus emre", "deniz feneri", "beşir"]
IS = ["okul", "hastane", "kuyu", "kalkınma", "gıda", "çadır", "giyim", "giysi", "giyecek", "kıyafet", "sağlık", "ilaç", "arama", "kurtar", "afet", "koordine", "eğitim", "yiyecek", "yemek", "battaniye", "deprem"]
Y.meb(id="m6", no=6, kazanim=K2, oncelik=2,
    metin=["Dünya genelinde savaş, afet veya kıtlık yaşayan coğrafyalara Türkiye'den yardım eli uzatan resmî kuruluşlar ve sivil toplum örgütleri bulunmaktadır."],
    maddeler=[KA(M("a", "Türkiye'nin küresel insani yardım faaliyetlerinde görev alan üç kuruluşunu yazınız ve bu kuruluşların çalışmalarını kısaca açıklayınız.",
        "TİKA: Dost ve kardeş ülkelerde okul, hastane yapar, su kuyuları açar. Türk Kızılay: Afet ve çatışma bölgelerine gıda, çadır, giyim ve sağlık yardımı ulaştırır. AFAD: Afet ve acil durumlarda arama kurtarma ve yardım çalışmalarını yönetir.",
        [A("1. kuruluş", KUR), SIRA("2. kuruluş", KUR, KUR), SIRA("3. kuruluş", KUR, KUR, KUR), A("1. çalışma", IS), SIRA("2. çalışma", IS, KUR, IS), SIRA("3. çalışma", IS, KUR, IS, KUR, IS)], "kurum"),
        "Kuruluşu yaptığı işle eşleştir.", [("TİKA", "okul, hastane yapar, su kuyusu açar"), ("Türk Kızılay", "gıda, çadır, giyim yardımı götürür"), ("AFAD", "afetlerde arama kurtarma yapar")],
        "TİKA kalıcı yapılar yapar, Kızılay acil yardım götürür, AFAD afette koşar. (MEB çözümü)", "TİKA: okul, hastane yapar. Kızılay: gıda, çadır götürür. AFAD: arama kurtarma yapar.",
        ["üç kuruluşunu", "çalışmalarını kısaca"], "Kuruluş + işi → TİKA okul, hastane · Kızılay gıda, çadır · AFAD arama kurtarma.")],
    ikizler=[{"metin": ["1. Senegal'deki bir sağlık merkezinin acil servisini tıbbi cihazlarla donattı.", "2. “İyilik Gemisi” ile Gazze'ye gıda kolisi, giyim ve barınma malzemesi gönderdi.", "3. Büyük bir yangında, farklı şehirlerden gelen ekiplerle birlikte görev yaptı; afet ve acil durumlardan sorumludur."],
        "maddeler": [
            Q(M("a", "Bu çalışmaları yapan kuruluşların adlarını sırasıyla yazınız. (AFAD, TİKA, Türk Kızılay)", "1. TİKA  2. Türk Kızılay  3. AFAD", [SIRA("1: TİKA, 2: Kızılay, 3: AFAD", ["tika"], ["kızılay"], ["afad"])], "kurum"),
              ["sırasıyla yazınız"], "Cihaz, bina → TİKA · koli, gemi → Kızılay · afet → AFAD.", "TİKA, Kızılay, AFAD", None,
              P("1. Hastaneye cihaz veren:", "TİKA", ["PTT", "TRT"], ["tika"]), P("2. Gıda kolisi gönderen:", "Türk Kızılay", ["Orman Genel Müdürlüğü", "Millî Eğitim Bakanlığı"], ["kızılay"]), P("3. Afette görev yapan:", "AFAD", ["TÜBİTAK", "MEB"], ["afad"])),
            Q(M("b", "Türkiye'nin bu yardımları yapması dünya için neden önemlidir? Bir cümleyle yazınız.", "Zor durumdaki insanların hayatını kolaylaştırır, dünya barışına ve dayanışmaya katkı sağlar.", [A("Barış, dayanışma, zor durumdakine destek", "barış", "dayanış", "kolaylaş", "zor durum", "ihtiyac", "kardeşlik", "hayat kurtar")], "rol"),
              ["neden önemlidir"], "Önemi → zordaki insana destek, dünya barışı.", "Zor durumdaki insanlara destek olur, dünya barışına katkı sağlar.", None,
              P("Yardımlar dünyada", "barışa katkı sağlar", ["gürültüyü artırır", "yolları kapatır"], ["barış", "dayanış"]))]}])

N7 = "Ad + amaç → “dinine, diline karışmadı” = istimalet (gönül kazanmak) · “yerleştirdi” = iskân (Türk nüfusunu artırmak, güvenlik)."
BAGL = ["bağlı", "bağla", "gönlünü", "gönül", "sadık", "güvenini kazan", "isyan et", "isyan çık", "huzur", "sevsin", "memnun", "mutlu"]
KALI = ["kalıcı hâk", "kalıcı hak", "kalıcı hâl", "orada kalıcı", "yerde kalıcı", "yerlerde kalıcı", "bölgede kalıcı", "topraklarda kalıcı", "kalıcı kal", "iskân: kalıcı", "iskân kalıcı", "iskân politikası: kalıcı", "iskân: balkanlarda kalıcı", "türk ve", "türkler art", "türkleri art", "türkleş", "türk nüf", "türk ve müs", "nüfusu art", "nüfusunu art", "nüfusu çoğ", "güvenli", "hâkimiyet"]
Y.meb(id="m7", no=7, kazanim=K3, oncelik=3,
    metin=["Osmanlı Devleti, fethettiği Balkan topraklarında yaşayan Hristiyan halkın dinine, diline ve yaşantısına karışmamış; anlayışlı ve adaletli bir yönetim anlayışı benimsemiştir. Ayrıca Anadolu'daki konargöçer Türkmen ailelerini, bölgenin nüfus yapısını güçlendirmek için yeni fethedilen bu topraklara yerleştirmiştir."],
    maddeler=[Q(M("a", "Metinde bahsedilen uygulamalardan yola çıkarak Osmanlı Devleti'nin Balkanlarda kalıcı olmak için uyguladığı iki farklı politikanın adını yazınız ve bu politikaların amaçlarını açıklayınız.",
        "İstimalet politikası: Halkın dinine, diline ve yaşayışına karışmayarak onların devlete bağlılığını sağlamak amaçlanmıştır. İskân politikası: Türkmen aileleri yerleştirilerek bölgede Türk ve Müslüman nüfusu artırmak, güvenliği sağlamak ve hâkimiyeti kalıcı yapmak amaçlanmıştır.",
        [A("1. politika: istimalet", "istimalet"), A("Amacı: halkı devlete bağlamak", BAGL), A("2. politika: iskân", "^iskan"), A("Amacı: güvenlik, Türk nüfusu, kalıcı hâkimiyet", KALI)], "politika"),
        ["iki farklı politikanın adını", "amaçlarını açıklayınız"], N7, "İstimalet: halkın gönlünü kazanıp devlete bağlamak. İskân: Türk nüfusu artırıp bölgede güvenliği sağlamak.",
        ("İstimalet ve iskân.", "Devşirme: vergi toplamak. Matbaa: kitap basmak.", "Adlarını yazdın. Soru amaçlarını da istiyor.", "İki ad, iki amaç: dört parça da var. (MEB çözümü)"),
        P("Dinine ve diline karışmadı. Adı:", "istimalet politikası", ["ıslahat", "sömürgecilik"], ["istimalet"]), P("Amacı: Halkı", "devlete bağlamak", ["göçe zorlamak", "cezalandırmak"], BAGL),
        P("Türkmen ailelerini yerleştirdi. Adı:", "iskân politikası", ["ticaret politikası", "coğrafi keşif"], ["^iskan"]), P("Amacı: Bölgede", "Türk nüfusu artırmak, güvenliği sağlamak", ["maden aramak", "tatil yapmak"], ["nüfus", "güvenli", "kalıcı", "türkleş"]))],
    ikizler=[{"metin": ["A. Fatih Sultan Mehmed, İstanbul'a girince Ayasofya'da toplanan halka “Artık hayatınız ve hürriyetiniz için korkmayınız.” dedi. Askerlerine de halka kötü davranmamalarını emretti. (Ders kitabı s. 102'den kısaltıldı)",
                        "B. Anadolu'dan getirilen Türk aileler yeni fethedilen yerlere yerleştirildi. Buralara cami, köprü, medrese ve han yapıldı."],
        "maddeler": [
            Q(M("a", "A ve B'de anlatılan politikaların adlarını yazınız.", "A: İstimalet politikası. B: İskân politikası.", [SIRA("A: istimalet, B: iskân", ["istimalet"], ["^iskan"])], "politika"),
              ["politikaların adlarını"], "A'da halka iyi davranma, B'de yerleştirme var → istimalet, iskân.", "A: istimalet, B: iskân", None,
              P("A: Halka korkmayın dedi. Adı:", "istimalet", ["devşirme", "seferberlik"], ["istimalet"]), P("B: Aileler yerleşti. Adı:", "iskân", ["ihracat", "ihtilal"], ["^iskan"])),
            Q(M("b", "Bu politikalardan birinin Osmanlı Devleti'nin büyümesine katkısını açıklayınız.", "İstimalet sayesinde halk devlete bağlandı, isyan çıkmadı. (İskân sayesinde fethedilen yerler güvenli ve kalıcı Osmanlı toprağı oldu.)",
                [A("Halk bağlandı ya da topraklar kalıcı oldu", BAGL, "isyan", "kalıcı", "güvenli", "türkleş", "nüfus", "güçlen")], "politika"),
              ["büyümesine katkısını"], "Katkısı → halk devlete bağlandı / topraklar kalıcı oldu.", "Halk devlete bağlandı, topraklar kalıcı oldu.", None,
              P("Halk", "devlete bağlandı", ["başka yere kaçtı", "çok üzüldü"], BAGL), P("Fethedilen topraklar", "kalıcı oldu", ["satıldı", "boş kaldı"], ["kalıcı", "güvenli"]))]}])

Y.meb(id="m8", no=8, kazanim=K3, oncelik=2,
    metin=["“Ben Sokullu Mehmed Paşa. Bosna'da doğdum. Küçük yaşta saray eğitimi almak üzere seçilerek İstanbul'a getirildim. Enderun'da yetiştikten sonra devlet görevlerinde bulundum ve zamanla sadrazamlığa kadar yükseldim.”"],
    maddeler=[
        Q(M("a", "Sokullu Mehmed Paşa'nın çocukluk döneminden itibaren devlet hizmetine alınarak yetiştirilmesini sağlayan sistemin adını yazınız.", "Devşirme sistemi", [A("Devşirme sistemi", "devşirme")], "katki"),
          ["sistemin adını"], "Çocuk seçilip yetiştiriliyor → devşirme sistemi.", "Devşirme sistemi",
          ("Enderun", "İskân politikası", "Enderun okulun adı. Çocuk seçme sisteminin adı ne?", "Çocukların seçilip devlet için yetiştirildiği sistem devşirmedir; Enderun o sistemin okuludur. (MEB çözümü)"),
          P("Küçük yaşta seçilip yetiştirme:", "devşirme sistemi", ["vakıf sistemi", "posta sistemi"], ["devşirme"])),
        Q(M("b", "Bu sistemin Osmanlı Devleti'nin büyümesine nasıl katkı sağladığını açıklayınız.",
            "Zeki ve yetenekli çocuklar Enderun'da eğitilip sadrazam, vezir gibi üst düzey görevlere geldi; diğerleri asker oldu. Böylece devletin nitelikli yönetici ve asker ihtiyacı karşılandı, padişaha bağlı bir kadro oluştu, merkezî otorite güçlendi.",
            [A("Nitelikli devlet adamı yetişti", "devlet adamı", "yönetici", "yönet", "vezir", "görevli", "sadrazam"), A("Asker yetişti", "asker", "ordu", "yeniçeri", "savaştı"), A("Merkez güçlendi", "güçlen", "otorite", "merkez", "padişaha bağlı", "bağlı kadro")], "katki"),
          ["büyümesine nasıl katkı"], "Katkı → iyi yöneticiler + askerler + güçlü devlet.", "İyi yöneticiler ve askerler yetişti. Devlet güçlendi.",
          ("İyi yöneticiler yetişti.", "Çocuklar okula gitmedi, devlet küçüldü.", "Çocuklar yalnız yönetici mi oldu? Devlete ne oldu?", "Yönetici, asker ve güçlenen devlet: üç parça da var. (MEB çözümü)"),
          P("Yetenekli çocuklar büyüyünce", "devlet adamı oldu", ["turist oldu", "çiftçi oldu"], ["devlet adamı", "yönetici", "vezir"]), P("Bir bölümü de", "asker oldu", ["ressam oldu", "aşçı oldu"], ["asker"]), P("Böylece devlet", "güçlendi", ["zayıfladı", "bölündü"], ["güçlen"]))])

FN = ["toprak bütün", "arasında kal", "ortasında", "toprakları birleş", "toprakların birleş", "engel", "ipek", "ticaret", "tehdit", "avrupa devletleriyle", "iş birliği", "kışkırt", "hadis", "müjde"]
FS = ["cihan devleti", "başkent", "ipek", "ticaret yol", "birleş", "güvenli", "balkan", "doğu roma yıkıl", "doğu roma'nın yıkıl", "bizans", "saygın", "yeni ticaret", "rönesans", "fatih ünvan", "fatih unvan"]
SEP = [".", "\n", ";", "2", ",", " ve "]
Y.meb(id="ek1", ek=True, etiket="Ek Soru 1", kazanim=K3, oncelik=2,
    metin=["1453 yılında II. Mehmed (Fatih), 53 gün süren kuşatmanın sonunda İstanbul'u fethetti. (Ders kitabı s. 97, 101)"],
    maddeler=[
        Q(M("a", "İstanbul'un fethedilmek istenmesinin iki nedenini yazınız.", "İstanbul, Anadolu ile Balkanlardaki Osmanlı topraklarının birleşmesine engel oluyordu. İpek Yolu gibi önemli ticaret yolları üzerindeydi. (Doğu Roma'nın tehdit olması da olur.)",
            [A("1. neden", FN), SIRA("2. neden", FN, SEP, FN)], "neden"),
          ["iki nedenini"], "Neden → toprakların arasında engeldi + İpek Yolu üzerindeydi.", "Osmanlı toprakları arasında engeldi. İpek Yolu üzerindeydi.",
          ("İpek Yolu üzerindeydi.", "Osmanlı matbaayı oradan almak istedi.", "Kaç neden istiyor?", "Biri siyasi, biri ekonomik: iki neden var. (s. 97)"),
          P("İstanbul, Osmanlı toprakları arasında", "engel oluşturuyordu", ["boş bir çöldü", "küçük bir adaydı"], ["engel"]), P("Kazanç açısından:", "İpek Yolu üzerindeydi", ["hiç limanı yoktu", "kimse uğramazdı"], ["ipek"])),
        Q(M("b", "Fethin Osmanlı Devleti açısından iki sonucunu yazınız.", "Osmanlı toprakları birleşti ve güvenliği sağlandı. İpek Yolu Osmanlı'nın kontrolüne geçti. (İstanbul başkent oldu, cihan devleti olma yolunda önemli adım atıldı da olur.)",
            [A("1. sonuç", FS), SIRA("2. sonuç", FS, SEP, FS)], "sonuc"),
          ["iki sonucunu"], "Sonuç → topraklar birleşti + İpek Yolu Osmanlı'ya geçti.", "Osmanlı toprakları birleşti. İpek Yolu Osmanlı'ya geçti.",
          ("Osmanlı toprakları birleşti.", "Osmanlı Devleti yıkıldı.", "Bir sonuç daha gerekiyor.", "İki sonuç var; ikisi de nedenlerin tersinden bulunuyor: engel kalktı, yol kazanıldı. (s. 101)"),
          P("Engel kalkınca Osmanlı toprakları", "birleşti", ["küçüldü", "bölündü"], ["birleş"]), P("Önemli yol Osmanlı'ya geçti:", "İpek Yolu", ["Kral Yolu", "Orta Koridor"], ["ipek"]))])

S9 = ["hızl", "fazla sayıda", "çok sayıda", "çok kitap", "kitap sayısı", "ucuz", "çoğald", "fiyatı düş", "fiyatları düş", "fiyatlar düş", "fiyatı az", "fiyatları az", "ulaş", "yayıl", "okuma", "okur", "okuyab", "okudu", "eğitim gel", "bilim", "kültür gel", "öğrenme", "kolaylaş", "yaygın"]
SP9 = [".", "\n", ";", ",", " ve ", "2"]
N9 = "İki sonuç → hız ya da fiyat + bilgi ya da eğitim."
Y.meb(id="m9", no=9, kazanim=K4, oncelik=3,
    metin=["XVIII. yüzyıla kadar Osmanlı Devleti'nde kitaplar hattatlar tarafından elle yazılarak çoğaltılıyordu. Bir kitabın yazılması aylarca sürdüğü için kitap sayısı azdı ve fiyatları çok yüksekti. Lale Devri'nde İbrahim Müteferrika'nın ilk Türk matbaasını kurmasıyla kitaplar hızlıca basılmaya başlandı."],
    maddeler=[Q(M("a", "Matbaanın Osmanlı toplumunda kullanılmasıyla birlikte eğitim ve kültür hayatında meydana gelen olumlu sonuçlardan ikisini yazınız.",
        "Kitapların fiyatları düştü, daha fazla insan kitaba ulaştı. Bilginin yayılması hızlandı, okuma ve öğrenme imkânları arttı. (Kitapların daha hızlı ve çok sayıda basılması da olur.)",
        [A("1. sonuç", S9), SIRA("2. sonuç", S9, SP9, S9)], "sonuc"),
        ["olumlu sonuçlardan ikisini"], N9, "Kitaplar ucuzladı. Bilgi hızla yayıldı.",
        ("Kitaplar ucuzladı.", "Hattatlar daha çok kitap yazdı.", "Kaç sonuç istiyor?", "Eskiden az ve pahalıydı; matbaayla tersi oldu. İki sonuç var. (MEB çözümü)"),
        P("Eskiden kitap pahalıydı. Matbaayla kitaplar", "ucuzladı", ["kayboldu", "ağırlaştı"], ["ucuz", "fiyat"]), P("Daha çok kişi kitap aldı. Bilgi", "hızla yayıldı", ["unutuldu", "yasaklandı"], ["yayıl", "hızl"]))],
    ikizler=[{"metin": ["Lale Devri'nde İstanbul'daki evlerin çoğu ahşaptı. Büyük yangınlarda askerlerin ve halkın çabası yetmiyordu. 1720'de ilk itfaiye olan Tulumbacılar Ocağı kuruldu. Aynı dönemde çiçek aşısı uygulaması da yaygınlaştı."],
        "maddeler": [Q(M("a", "Bu iki yeniliğin halkın hayatındaki birer olumlu sonucunu yazınız.", "Tulumbacılar Ocağı sayesinde yangınlara daha hızlı ve düzenli müdahale edildi, evler korundu. Çiçek aşısı sayesinde insanlar hastalıktan korundu.",
            [A("Tulumbacılar: yangın söndürme", "yangınlar sön", "yangınları sön", "yangın sön", "hemen sön", "söndür", "müdahale", "evler koru", "evler kurtul", "yangından", "can kayb", "daha az ev"), A("Aşı: hastalıktan korunma", "hastalık", "hastalan", "hasta ol", "sağlık", "ölümler", "ölümü önle")], "sonuc"),
          ["birer olumlu sonucunu"], "Her yenilik için bir sonuç → itfaiye: yangın · aşı: hastalık.", "Yangınlar söndürüldü, evler korundu. Aşı, insanları hastalıktan korudu.", None,
          P("Tulumbacılar sayesinde", "yangınlar söndürüldü", ["kitaplar basıldı", "laleler büyüdü"], ["yangın"]), P("Çiçek aşısı insanları", "hastalıktan korudu", ["askere gönderdi", "yoldan çevirdi"], ["hastalık", "sağlık"]))]}])

N10 = "Nasıl etkilemiş? → “Esnaf rekabet edemedi. Yerli üretim zayıfladı.”"
ZAY = ["zayıfla", "azal", "kapan", "kapat", "geriled", "düştü", "işsiz", "durdu", "zarar gör", "üretim olumsuz", "üretimi olumsuz"]
Y.meb(id="m10", no=10, kazanim=K4, oncelik=3,
    metin=["Sanayi İnkılabı sonrası Avrupalı devletler, fabrikalarda makinelerle seri üretim yaparak ucuz mallarını Osmanlı pazarlarında satmaya başladı. El tezgâhlarında çalışan Osmanlı esnafı, bu mallarla rekabet edemediği için olumsuz etkilendi. Bunun üzerine Osmanlı Devleti, yerli üretimi güçlendirmek amacıyla makineli üretim yapan fabrikalar kurdu."],
    maddeler=[Q(M("a", "Yukarıda verilen metne göre, Avrupalı devletlerin seri ve ucuz üretim yapması, Osmanlı esnafını ve yerli üretimi nasıl etkilemiştir? Açıklayınız.",
        "Avrupa'dan gelen ucuz mallar karşısında yerli esnaf rekabet edememiş ve yerli üretim zayıflamıştır.",
        [A("Esnaf rekabet edemedi", "rekabet ed", "yarışama", "satamadı", "satamaz", "baş edeme", "zor durum"), A("Yerli üretim zayıfladı", ZAY)], "neden"),
        ["Osmanlı esnafını ve yerli üretimi", "nasıl etkilemiştir"], N10, "Esnaf ucuz mallarla rekabet edemedi. Yerli üretim zayıfladı.",
        ("Esnaf rekabet edemedi.", "Esnaf zengin oldu, üretim arttı.", "Soru iki şeyi soruyor: esnaf ve yerli üretim.", "Hem esnafa hem yerli üretime ne olduğu yazılmış. (MEB çözümü)"),
        P("Osmanlı esnafı ucuz mallarla", "rekabet edemedi", ["çok para kazandı", "arkadaş oldu"], ["rekabet"]), P("Bu yüzden yerli üretim", "zayıfladı", ["çok büyüdü", "rekor kırdı"], ZAY))],
    ikizler=[{"metin": ["Dokumacı Hasan Usta, İstanbul'daki küçük atölyesinde bir top kumaşı bir haftada dokuyordu. Çarşıya, makinede dokunmuş ucuz Avrupa kumaşları geldi. Müşterileri artık o kumaşları alıyordu. Bir süre sonra devlet, İstanbul'da kumaş üreten bir fabrika kurdu."],
        "maddeler": [
            Q(M("a", "Ucuz Avrupa kumaşlarının gelmesi Hasan Usta'yı nasıl etkilemiş olabilir?", "Ucuz kumaşlarla rekabet edememiştir. Kumaşını satamadığı için atölyesini kapatmak zorunda kalmış olabilir.", [A("Rekabet edemedi, satamadı", "rekabet ed", "satama", "kimse alma", "müşterisi az", "müşterileri az", "müşteri kalma", "zor durum", "yarışama"), A("Atölyesi kapandı, kazancı azaldı", "kapan", "kapat", "kazancı az", "kazanama", "işsiz", "azald", "para kazanam", "iflas", "zarar et")], "neden"),
              ["nasıl etkilemiş"], N10, "Rekabet edemedi, atölyesini kapattı.", None,
              P("Hasan Usta ucuz kumaşlarla", "rekabet edemedi", ["perde dikti", "yarışı kazandı"], ["rekabet"]), P("Sonunda atölyesini", "kapattı", ["büyüttü", "boyadı"], ["kapat"])),
            Q(M("b", "Osmanlı Devleti kumaş fabrikasını niçin kurmuştur?", "Yerli üretimi güçlendirmek ve Avrupa mallarıyla rekabet edebilmek için.", [A("Yerli üretimi güçlendirmek", "yerli", "üretimi güç", "üretimi art", "rekabet ed", "kendi kumaş")], "neden"),
              ["niçin kurmuştur"], "Niçin fabrika? → yerli üretimi güçlendirmek için.", "Yerli üretimi güçlendirmek için.", None, P("Fabrikanın amacı:", "yerli üretimi güçlendirmek", ["kumaşı pahalı yapmak", "askere almak"], ["yerli", "üretimi"]))]}])

Y.meb(id="ek2", ek=True, etiket="Ek Soru 2", kazanim=K4, oncelik=2,
    metin=["Aşağıda Osmanlı Devleti'ndeki bazı yeniliklerin nedenleri verilmiştir. (Ders kitabı s. 126–128)", "1. İstanbul'daki ahşap evlerde büyük yangınlar çıkıyordu.", "2. (III. Selim) Yeniçeri Ocağı'nın disiplini bozulmuştu; Avrupa usulüne göre eğitilen bir orduya ihtiyaç vardı.",
           "3. (II. Mahmud, 1826) Yeniçeriler sık sık isyan ediyordu.", "4. Devletin kararlarını halka duyurmak gerekiyordu."],
    maddeler=[KA(M("a", "Her nedene karşı yapılan yeniliği sırasıyla yazınız.", "1. Tulumbacılar Ocağı kuruldu. 2. Nizâm-ı Cedîd Ordusu kuruldu. 3. Yeniçeri Ocağı kaldırıldı. 4. Takvim-i Vekayi gazetesi çıkarıldı.",
        [A("1: Tulumbacılar (itfaiye)", "tulumba", "itfaiye"), A("2: Nizâm-ı Cedîd Ordusu", "nizam", "cedid", "yeni ordu", "yeni bir ordu"), SIRA("3: Yeniçeri Ocağı kaldırıldı", ["nizam", "cedid", "yeni ordu", "yeni bir ordu", "3"], ["kaldır", "kapatıl", "asakir"]), A("4: Takvim-i Vekayi", "takvim", "vekayi", "gazete")], "neden"),
        "Nedeni yenilikle eşleştir.", [("Büyük yangınlar", "Tulumbacılar Ocağı kuruldu"), ("Bozulan disiplin, Avrupa usulü eğitim", "Nizâm-ı Cedîd Ordusu kuruldu"), ("Yeniçeri isyanları", "Yeniçeri Ocağı kaldırıldı"), ("Kararları halka duyurmak", "Takvim-i Vekayi gazetesi çıktı")],
        "Yenilik, o günkü bir soruna çözümdür. (s. 126–128)", "Tulumbacılar, Nizâm-ı Cedîd, Yeniçeri Ocağı kaldırıldı, Takvim-i Vekayi", ["yapılan yeniliği"], "Neden → yangın: Tulumbacılar · yeni ordu: Nizâm-ı Cedîd · isyan: ocak kaldırıldı · duyuru: gazete.")])

# =====================================================================
# PUSULA'NIN CEVABINI DÜZELT: 5 eksik + 2 yanılgı
# =====================================================================
def KH(kazanim, tur, soru, kuark, dogruSik, yanlis1, yanlis2, ipucu, aciklama, once, ornek, sonra, k, havuz):
    Y.kuark(kazanim=kazanim, tur=tur, soru=soru, kuark=kuark, secenekler=[dogruSik, yanlis1, yanlis2], dogru=0, ipucu=ipucu, aciklama=aciklama,
            dogruCevap=f"{once} {ornek} {sonra}".replace(" .", ".").strip(), tamamla={"once": once, "ornek": ornek, "sonra": sonra, "k": k, "havuz": havuz})
TAM, DOGRU_ = "Tam, eksik yok.", "Doğru, hata yok."
KH(K1, "eksik", "Akıllı telefonun hayatımıza olumlu ve olumsuz etkisini yazınız.", "Olumlu: Uzaktaki kişilerle hızlı haberleşiriz.", "Eksik: olumsuz etki yazılmamış.", "Yanlış: telefonla haberleşilmez.", TAM,
   "Soru kaç etki istiyor?", "Bir olumlu, bir olumsuz. (MEB soru 4)", "Uzaktaki kişilerle hızlı haberleşiriz ama ailemizle", "sohbetimiz azalır", ".", ["sohbet", "iletişim", "konuşma"], ["yemeğimiz artar", "evimiz büyür"])
KH(K2, "eksik", "İnsani yardım yapan bir kuruluş yazınız, çalışmasını açıklayınız.", "Türk Kızılay.", "Eksik: ne yaptığı yazılmamış.", "Yanlış: Kızılay yardım kuruluşu değildir.", TAM,
   "“Çalışmasını açıklayınız” ne istiyor?", "Kuruluş + işi. (MEB soru 6)", "Türk Kızılay, zor durumdaki insanlara", "gıda ve çadır", "götürür.", ["gıda", "çadır", "giyim", "yiyecek"], ["oyuncak araba", "uçak bileti"])
KH(K2, "yanilgi", "Rusya ile Ukrayna arasındaki tahıl sorununda Türkiye'nin rolü neydi?", "Türkiye savaşa katıldı.", "Yanlış: Türkiye savaşa katılmadı, ara bulucu oldu.", "Yanlış: Türkiye bu sorunla ilgilenmedi.", DOGRU_,
   "Anlaşma nerede imzalandı, kim buluşturdu?", "Türkiye tarafsız kaldı, iki tarafı buluşturdu. (s. 76)", "Türkiye iki taraf arasında", "ara bulucu", "oldu.", ["ara bulu", "arabulu"], ["asker", "satıcı"])
KH(K3, "eksik", "Osmanlı'nın fethettiği yerlerde uyguladığı bir politikanın adını ve amacını yazınız.", "İskân politikası.", "Eksik: amacı yazılmamış.", "Yanlış: iskân bir politika değildir.", TAM,
   "Ad var. Amaç nerede?", "Ad + amaç. (s. 94, MEB soru 7)", "İskân politikası: Fethedilen yerlerde", "Türk nüfusunu artırmak", "için uygulandı.", ["nüfus", "kalıcı", "güvenli", "türkleş"], ["tatil yapmak", "maden satmak"])
KH(K3, "yanilgi", "İstimalet politikası nedir?", "Türk ailelerini fethedilen yerlere yerleştirmektir.", "Yanlış: bu iskân politikasıdır.", "Yanlış: bu devşirme sistemidir.", DOGRU_,
   "Yerleştirmenin adı neydi?", "Yerleştirmek iskân, gönül kazanmak istimalet. (s. 94, 95)", "İstimalet, halkın dinine karışmayıp", "gönlünü kazanmaktır", ".", ["gönl", "gönül", "bağla", "güven"], ["evini almaktır", "vergisini artırmaktır"])
KH(K4, "eksik", "Matbaanın iki olumlu sonucunu yazınız.", "Kitaplar ucuzladı.", "Eksik: bir sonuç daha gerekiyor.", "Yanlış: kitaplar pahalandı.", TAM,
   "Soru kaç sonuç istiyor?", "İki sonuç: fiyat ve bilgi. (MEB soru 9)", "Kitaplar ucuzladı ve bilgi", "hızla yayıldı", ".", ["yayıl", "hızl"], ["unutuldu", "azaldı"])
KH(K4, "eksik", "Ucuz Avrupa malları Osmanlı esnafını ve yerli üretimi nasıl etkiledi?", "Esnaf rekabet edemedi.", "Eksik: yerli üretime ne olduğu yazılmamış.", "Yanlış: esnaf çok kazandı.", TAM,
   "Soruda iki şey var: esnaf ve yerli üretim.", "Esnaf rekabet edemedi, yerli üretim zayıfladı. (MEB soru 10)", "Esnaf rekabet edemedi ve yerli üretim", "zayıfladı", ".", ZAY, ["hızla büyüdü", "çok kazandırdı"])

# =====================================================================
# PROVA (1): senaryodaki dağılım, 6 soru, 100 puan
# =====================================================================
Y.prova(id="p1", ad="Prova", sorular=[
    {"kazanim": K1, "puan": 16, "benzer": "m4",
     "metin": ["Duru, Almanya'da okuyan ablasıyla her akşam görüntülü konuşuyor. Ablasını ekranda görünce çok seviniyor. Ama günün geri kalanında da telefonu elinden bırakmıyor. Yabancı dizilerdeki kelimelerle konuşuyor, dedesinin masal gecelerine artık katılmıyor."],
     "maddeler": [M("a", "Metne göre küreselleşmenin Duru'nun hayatındaki bir olumlu ve bir olumsuz etkisini gerekçesiyle açıklayınız.",
        "Olumlu: Uzaktaki ablasıyla her gün görüşebiliyor, çünkü genel ağ sayesinde iletişim hızlı ve kolay. Olumsuz: Ailesiyle geçirdiği zaman azaldı, dili ve gelenekleri zayıflıyor; çünkü telefonda uzun süre kalıyor.",
        [A("Olumlu etki", "ablasıyla", "ablası", "görüş", "iletişim kur", "haberleş"), A("Gerekçesi", "genel ağ", "internet", "hızlı", "kolay", "görüntülü", "teknoloji"),
         A("Olumsuz etki", "dedesi", "masal", "aile", "dili", "türkçe", "gelenek", "kültür"), A("Gerekçesi", "telefonu elinden", "telefonu bırak", "telefonda", "telefona", "uzun süre", "sürekli telefon", "ekran", "dizi")], "artieksi", 16)]},
    {"kazanim": K2, "puan": 16, "benzer": "m5",
     "metin": ["İki komşu ülke, ortak bir nehrin suyunu paylaşamıyor, sınıra asker gönderiyordu. Türkiye iki ülkenin temsilcilerini İstanbul'a davet etti. Günler süren görüşmelerin sonunda suyu birlikte kullanma anlaşması imzalandı. (Kurgu metin)"],
     "maddeler": [M("a", "Türkiye bu sorunun çözümünde nasıl bir rol üstlenmiştir?", "Türkiye iki ülke arasında ara bulucu olmuş, onları aynı masada buluşturmuştur.", [A("Ara bulucu", ARA), A("İki ülkeyi buluşturdu", "iki ülke", "buluştur", "davet", "görüşme", "ev sahipliği", "bir araya", "taraflar")], "rol", 8),
                  M("b", "Bu rolün iki ülkeye ve dünya barışına katkısını açıklayınız.", "Savaş önlendi, sorun konuşarak çözüldü. İki ülke suyu paylaştı, bölgede barış sağlandı.", [A("Savaş önlendi, sorun çözüldü", "savaş", "sorun çöz", "sorunu çöz", "çatışma", "suyu paylaş", "anlaştı", "anlaşma"), A("Barış, huzur", "barış sağla", "barış kor", "barış ol", "barış gel", "barışa kat", "huzur", "güven", "dostluk")], "rol", 8)]},
    {"kazanim": K2, "puan": 18, "benzer": "m6",
     "metin": ["Türkiye; Gazze, Somali, Karabağ gibi yerlerde zor durumda kalan insanlara kuruluşları aracılığıyla yardım ulaştırmaktadır."],
     "maddeler": [M("a", "Türkiye'nin insani yardım yapan iki kuruluşunu ve birer çalışmasını yazınız.", "TİKA: hastane ve okul yapar. Türk Kızılay: gıda ve çadır gönderir. (AFAD: afetlerde arama kurtarma yapar.)",
                    [A("1. kuruluş", KUR), SIRA("2. kuruluş", KUR, KUR), A("1. çalışma", IS), SIRA("2. çalışma", IS, KUR, IS)], "kurum", 12),
                  M("b", "Bu yardımların dünya barışına katkısını bir cümleyle yazınız.", "Zor durumdaki insanların hayatı kolaylaşır, ülkeler arasında dayanışma ve dostluk artar. Böylece barış güçlenir.", [A("Dayanışma, dostluk, zordaki insana destek", "dayanış", "dostluk", "kardeşlik", "kolaylaş", "huzur", "güven", "barış art", "barış güç", "barışı güç", "barışı sağ", "umut", "destek", "yardım ed", "savaşlar az")], "rol", 6)]},
    {"kazanim": K3, "puan": 18, "benzer": "m7",
     "metin": ["Bir Balkan köylüsü anlatıyor: “Osmanlı gelince kiliselerimize dokunmadı, kendi dilimizi konuştuk, vergimiz de azaldı. Bir süre sonra köyümüzün yanına Anadolu'dan aileler geldi. Ev yaptılar, tarla ektiler, bir de köprü kurdular.” (Kurgu metin)"],
     "maddeler": [M("a", "Metinde anlatılan iki politikanın adını yazınız.", "İstimalet politikası ve iskân politikası.", [A("İstimalet", "istimalet"), A("İskân", "^iskan")], "politika", 8),
                  M("b", "Bu iki politikanın amacını yazınız.", "İstimaletle halkın gönlünü kazanıp devlete bağlamak; iskânla Türk nüfusu artırıp fethedilen yerde kalıcı olmak amaçlanmıştır.", [A("Halkı devlete bağlamak", BAGL), A("Kalıcı olmak, nüfus, güvenlik", KALI, "kalıcı", "nüfus", "osmanlının ol")], "politika", 10)]},
    {"kazanim": K3, "puan": 16, "benzer": "m8",
     "metin": ["Balkanlarda bir köyde yaşayan yetenekli bir çocuk devlet için seçildi. İstanbul'da, sarayın içindeki okulda yıllarca eğitim aldı. Büyüyünce padişahın en güvendiği vezirlerden biri oldu."],
     "maddeler": [M("a", "Çocuğun seçildiği sistemin ve eğitim aldığı okulun adını yazınız.", "Sistem: devşirme. Okul: Enderun.", [A("Devşirme sistemi", "devşirme"), A("Enderun", "enderun")], "katki", 8),
                  M("b", "Böyle yetişen kişilerin Osmanlı Devleti'ne iki katkısını yazınız.", "Nitelikli devlet adamı ihtiyacını karşıladılar. Padişaha bağlı oldukları için merkezî otoriteyi güçlendirdiler. (Orduya asker olmaları da olur.)",
                    [A("1. katkı", "devlet adamı", "yönetici", "asker", "ordu", "güçlen", "otorite", "bağlı", "yönet", "savaş"), SIRA("2. katkı", ["devlet adamı", "yönetici", "asker", "ordu", "güçlen", "otorite", "bağlı", "yönet", "savaş"], [".", "\n", ",", ";", " ve ", "2"], ["devlet adamı", "yönetici", "asker", "ordu", "güçlen", "otorite", "bağlı", "yönet", "savaş"])], "katki", 8)]},
    {"kazanim": K4, "puan": 16, "benzer": "ek2",
     "metin": ["II. Mahmud tahta çıktığında yeniçeriler görevlerini yapmıyor, sık sık isyan ediyordu. Padişah 1826 yılında Yeniçeri Ocağı'nı kaldırdı, yerine çağın koşullarına uygun, düzenli bir ordu kurdu."],
     "maddeler": [M("a", "Yeniçeri Ocağı'nın kaldırılmasının nedenini yazınız.", "Yeniçerilerin disiplini bozulmuştu, sık sık isyan ediyorlardı.", [A("İsyan, disiplinsizlik", "isyan", "disiplin", "görevlerini yapm", "düzeni boz", "başkaldır")], "neden", 8),
                  M("b", "Bu yeniliğin Osmanlı Devleti'ne bir sonucunu yazınız.", "Daha düzenli ve disiplinli bir ordu kuruldu, devlet güçlendi. (İsyanlar azaldı da olur.)", [A("Düzenli ordu, güçlenen devlet", "düzenli ordu", "düzenli bir ordu", "düzene gir", "disiplinli", "yeni ordu", "yeni bir ordu", "modern", "güçlen", "isyanlar az", "isyanlar bit", "isyanlar sona")], "sonuc", 8)]}])

# =====================================================================
# HIZLI TEKRAR (Kemal, 2 Ocak 2027): kâğıtta provadan önce, konu başına 1 kısa animasyon + hap bilgi + mini oyun.
# PROVA ADIMLARI: "Birlikte çöz" ekranında provadaki yanlışları adım adım tamamlamak için; sıra, maddenin anahtar sırasıyla aynı.
# =====================================================================
Y.adim("p1",
    s1a=[P("Olumlu etki. Duru ne yapabiliyor?", "ablasıyla her gün görüşüyor", ["erken kalkıyor", "ders çalışıyor"], ["ablası", "görüş", "iletişim", "haberleş"]), P("Çünkü genel ağ ile iletişim …", "hızlı ve kolay", ["yavaş ve zor", "pahalı"], ["hızlı", "kolay", "görüntülü", "çabuk"]),
         P("Olumsuz etki. Ne azaldı?", "ailesiyle geçirdiği zaman", ["ders sayısı", "ablasıyla konuşması"], ["dede", "masal", "aile", "dili", "türkçe", "gelenek", "kültür"]), P("Çünkü Duru …", "telefonda uzun süre kalıyor", ["çok uyuyor", "erken kalkıyor"], ["telefon", "uzun süre", "ekran", "dizi"])],
    s2a=[P("Türkiye'nin rolü:", "ara bulucu", ["taraf", "seyirci"], ARA + ["^aracı"]), P("Ne yaptı?", "iki ülkeyi aynı masada buluşturdu", ["sınıra asker gönderdi", "nehrin suyunu kesti"], ["iki ülke", "buluştur", "davet", "görüşme", "ev sahipliği", "bir araya", "taraflar", "anlaş", "barıştır"])],
    s2b=[P("İki ülkeye katkısı:", "savaş önlendi, sorun çözüldü", ["nehir kurudu", "sınır uzadı"], ["savaş", "sorun", "çatışma", "suyu paylaş", "anlaş"]), P("Bölgede ve dünyada ne sağlandı?", "barış", ["sıcaklık", "yağmur"], ["barış", "huzur", "güven", "dost"])],
    s3a=[P("Türkiye'nin 1. kuruluşu:", "TİKA", ["NATO", "UNESCO"], ["^tika"] + KUR[1:]), P("Türkiye'nin 2. kuruluşu:", "Türk Kızılay", ["NATO", "Avrupa Birliği"], ["^tika"] + KUR[1:]),
         P("TİKA'nın çalışması:", "okul ve hastane yapar", ["uçak üretir", "maç düzenler"], ["okul", "hastane", "kuyu", "sağlık", "cihaz", "eğitim", "kalkınma"]), P("Türk Kızılay'ın çalışması:", "gıda ve çadır gönderir", ["film çeker", "maç düzenler"], ["gıda", "çadır", "giy", "kıyafet", "yiyecek", "yemek", "battaniye", "ilaç", "sağlık"])],
    s3b=[P("Ülkeler arasında ne artar?", "dayanışma ve dostluk", ["rekabet", "mesafe"], ["dayanış", "dost", "kardeşlik", "huzur", "güven", "barış", "destek", "yardımlaş"])],
    s4a=[P("Kiliseye ve dile dokunmadı. Bu politikanın adı:", "istimalet", ["iskân", "devşirme"], ["istimalet"]), P("Anadolu'dan aileler geldi. Bu politikanın adı:", "iskân", ["istimalet", "devşirme"], ["^iskan"])],
    s4b=[P("İstimaletin amacı, halkı …", "devlete bağlamak", ["korkutmak", "göç ettirmek"], BAGL), P("İskânın amacı, fethedilen yerde …", "kalıcı olmak", ["kısa süre durmak", "ticareti bitirmek"], ["kalıcı", "nüfus", "güvenli", "türk", "hâkim", "düzen"])],
    s5a=[P("Yetenekli çocukların seçildiği sistem:", "devşirme", ["iskân", "istimalet"], ["devşirme"]), P("Sarayın içindeki okul:", "Enderun", ["Tulumbacılar Ocağı", "Nizâm-ı Cedîd"], ["enderun"])],
    s5b=[P("1. katkı. Devletin hangi ihtiyacını karşıladılar?", "nitelikli devlet adamı", ["gemi", "kitap"], ["devlet adamı", "yönetici", "asker", "ordu", "yönet", "vezir", "komutan"]), P("2. katkı. Merkezî otorite ne oldu?", "güçlendi", ["zayıfladı", "bitti"], ["güçlen", "bağlı", "arttı", "kuvvet", "sağlam"])],
    s6a=[P("Yeniçeriler ne yapıyordu?", "sık sık isyan ediyorlardı", ["kitap basıyorlardı", "yangın söndürüyorlardı"], ["isyan", "disiplin", "görevlerini yapm", "görevini yapm", "düzeni boz", "bozul", "ayaklan", "başkaldır"])],
    s6b=[P("Yerine nasıl bir ordu kuruldu?", "düzenli ve disiplinli", ["dağınık", "yalnız denizcilerden"], ["düzenli", "disiplinli", "yeni ordu", "yeni bir", "modern", "güçlü", "çağın", "çağdaş", "eğitimli"])])

Y.hizli(K1, 1, ["<b>Olumlu:</b> uzaktakilerle <b>hızlı ve kolay</b> iletişim kurarız.", "<b>Olumsuz:</b> <b>aile sohbeti</b> azalır, <b>geleneklerimiz</b> zayıflar.", "Her etkiyi <b>“çünkü”</b> ile yaz. Örneği <b>metinden</b> al."],
    SINAV("“Mert başka bir ülkeden oyuncak sipariş etti. Ama kendi sokak oyunlarımızı unuttu.” Olumsuz etki hangisi?", "Kendi kültürümüz zayıflıyor. Bu olumsuz bir etkidir.", "Kendi sokak oyunlarımızı unuttu.", "Başka bir ülkeden sipariş verdi."),
    BOS("Uzaktaki insanlarla {hızlı ve kolay|yavaş ve zor} iletişim kurarız. Bu {olumlu|olumsuz} bir etkidir."),
    BOS("Ali halk oyunları kursunu bıraktı, {çünkü|ama} bütün gün yabancı videolar izliyor."))
Y.hizli(K2, 3, ["<b>Ara bulucu:</b> anlaşamayan tarafları <b>bir araya getirir</b>, barış için uğraşır.", "<b>TİKA:</b> okul, hastane. <b>Türk Kızılay:</b> gıda, çadır. <b>AFAD:</b> arama kurtarma.", "Sonuç cümlesi: “Türkiye <b>dünya barışına</b> katkı sağladı.”"],
    SINAV("Afette arama kurtarma yapan kuruluş hangisi?", "AFAD afetlerde arama kurtarma yapar.", "AFAD", "TİKA"),
    SINAV("“İki komşu ülke sınırdaki köprü için tartışıyordu. Türkiye onları görüşmeye çağırdı.” Türkiye ne oldu?", "Anlaşamayan iki tarafı buluşturana ara bulucu denir.", "Ara bulucu", "Taraf", "Seyirci"),
    BOS("{TİKA|AFAD} okul ve hastane yapar. {Türk Kızılay|UNESCO} gıda ve çadır götürür."))
Y.hizli(K3, 4, ["<b>İskân:</b> fethedilen yere <b>yerleştirmek</b>. Amaç: orada <b>kalıcı olmak</b>.", "<b>İstimalet:</b> dinine ve diline <b>karışmamak</b>. Amaç: <b>gönül kazanmak</b>.", "<b>Devşirme:</b> yetenekli çocukları seçip yetiştirmek. <b>Enderun:</b> saraydaki okul."],
    SINAV("“Anadolu'dan göçen Türk aileler, yeni alınan kasabaya yerleştirildi.” Bu hangi politika?", "“Yerleştirildi” kelimesi iskânı gösterir.", "İskân", "İstimalet", "Devşirme"),
    DY("İstimalet, halkın dinini zorla değiştirmektir.", False, "Tam tersi: dinine ve diline karışmamaktır."),
    BOS("Enderun'da {devlet adamı|çiftçi|denizci} yetiştirilir, devlet {güçlenir|zayıflar}."))
Y.hizli(K4, 8, ["Yeniliklerin nedeni: Osmanlı, <b>Avrupa'nın gerisinde</b> kaldığını fark etti.", "<b>Matbaa:</b> kitaplar ucuzladı. <b>Tulumbacılar:</b> yangınları söndürdü.", "<b>Yeniçeri Ocağı</b> sık sık <b>isyan</b> ediyordu, 1826'da kaldırıldı. <b>Yeni ordu</b> kuruldu."],
    SINAV("Soru “Osmanlı niçin yenilik yaptı, nedenini yazınız.” diyor. Hangisi nedendir?", "Neden önce olandır. Sonuç sonra olandır.", "Avrupa'nın gerisinde kalmıştı.", "Devlet yeniden güçlenmeye başladı."),
    BOS("Matbaa gelince kitaplar {ucuzladı|pahalandı}, bilgi {yayıldı|azaldı}."),
    BOS("Ucuz Avrupa malları gelince Osmanlı esnafı {rekabet edemedi|zengin oldu}."))

# =====================================================================
# OTURUMLAR (Kemal, 1 Ocak 2027): önce Ela tek başına, DUR, sonra birlikte
# =====================================================================
Y.oturum("Küreselleşme ve Türkiye'nin Rolü", [f"ht:{K1}", "soru:m4", f"ht:{K2}", "soru:m5", "soru:m6"], ["okuma:m4,m5,m6"])
Y.oturum("Osmanlı: Büyüme ve Yenilikler", [f"ht:{K3}", "soru:m7", f"ht:{K4}", "soru:m9", "soru:m10"], ["okuma:m7,m9,m10", "soru:m8", "soru:ek1"])
Y.oturum("Prova", ["tekrar:m8", "soru:ek2", "kuark", "hizli"], ["okuma:m8", "prova:p1", "eksik"])

Y.yaz()
