"""Türkçe 7 · 1. Dönem 2. Yazılı — Yazılıya Hazırlık verisi (#yazili2). ÜLKE GENELİ ORTAK SINAV: 5 Ocak 2027, 10.30, 40 dakika, 7 açık uçlu soru.
Kapsam: MEB "Ülke Geneli 1. Dönem 2. Ortak Yazılı Sınavlar Kılavuzu" (25 Aralık 2026), Ek-1 konu soru dağılım tablosu:
T.O.7.4, T.O.7.8, T.O.7.15, T.O.7.18, T.O.7.19, T.O.7.20, T.Y.7.1 (1'er soru). Puanlar: 1 soru 10, 2 soru 12, 3 soru 14, 1 soru 24; hangi sorunun kaç puan olduğu yazmıyor.
  https://odsgm.meb.gov.tr/www/ulke-geneli-1-donem-2-ortak-yazili-sinavlar-kilavuzu-yayimlandi/icerik/1806/tr
Sorular: MEB TEGM "Yazılıya Hazırlanıyorum" Türkçe 7, 1. Dönem 2. Yazılı (7 soru, çözümleriyle; Kemal, 30 Aralık 2026). 7'si de tabloyla birebir: hepsi burada.
Kemal'in kararı (30 Aralık 2026): tam puan değil, alabileceği en çok puan; Türkçe Matematikten iyi, çok zor konu yoksa eleme yok. Ders robotu HECE.
Öncelik: 2, 4, 1, 7 ★★★ · 6, 5 ★★ · 3 ★ (derin anlam en zoru). 1b, 5b, 6b aynı kalıpla yazılır: "Birbirini tamamlar + ne yapar + böylece anlatım …".
5. soru: şiirin tamamı konmadı (telif); yalnız MEB çözümünde geçen dört mısra. Tamamı MEB dosyasında s. 4.
Benzer sorular ve provadaki metinler, dörtlükler bizim yazdıklarımız.
Çalıştır: python3 -I araclar/yazili/tr1_d1y2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from yazili import Yazili
import cizim_tr as Z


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


KT, KD, KA, KG, KS, KI, KY = "T.O.7.4", "T.O.7.8", "T.O.7.15", "T.O.7.18", "T.O.7.19", "T.O.7.20", "T.Y.7.1"

Y = Yazili("tr1", "d1y2",
    baslik="1. Dönem 2. Yazılı", ders="Türkçe", senaryo="Ülke geneli ortak sınav", sure=40, tarih="2027-01-05", anim="d1y2", metinDinle=True,
    dagilim={KT: 1, KD: 1, KA: 1, KG: 1, KS: 1, KI: 1, KY: 1}, kazanimAd="konu",
    mebToplam=7, mebHaric=[],
    kapsamNot="MEB'in hazırlık dosyasındaki <b>7 sorunun hepsi</b> burada. Yazılıda da <b>bu 7 konudan 1'er soru</b> çıkacak.",
    soruGiris="Bunlar <b>MEB'in yazılıya hazırlık soruları</b>. Yazılıda metinler <b>farklı olacak</b>, soruların biçimi de biraz değişebilir ama <b>konular aynı</b>. Önce <b>★★★</b> olanları yap. Metin uzunsa 🔊 ile dinleyebilirsin; önce soruyu oku, sonra metne dön.",
    giris="Yazılıda <b>7 soru</b> var ve hangi konulardan çıkacağı belli: burada 7 konu, 7 MEB sorusu var. Cevapların <b>uzun olması gerekmiyor</b>: çoğu soruda <b>2–3 kısa cümle</b> yeter. "
          "Üç sorunun b bölümü <b>aynı hazır kalıpla</b> yazılıyor, onu öğren. <b>Hiçbir soruyu boş bırakma</b>: bildiğin bir parçayı yaz.",
    kapsamDisi=["İkilemeler, noktalı virgül, üç nokta (1. yazılının konusuydu)", "İsim ve fiil çekim ekleri", "Taslak yazma (Giriş – Gelişme – Sonuç)", "Kafiye, hece ölçüsü"],
    puanNotu="Provadaki puanlar tahminidir. MEB kılavuzuna göre 1 soru 10, 2 soru 12, 3 soru 14, 1 soru 24 puan; hangi sorunun kaç puan olacağı yazmıyor. Biz 24 puanı yazma sorusuna verdik.",
    kaynakNotu="Kapsam: MEB Ülke Geneli 1. Dönem 2. Ortak Yazılı Sınavlar Kılavuzu (25 Aralık 2026). Sorular: MEB “Yazılıya Hazırlanıyorum” Türkçe 7, 1. Dönem 2. Yazılı; metinler olduğu gibi, uzun sorular küçük maddelere bölündü (4. soruda her kelime ayrı madde). "
               "5. soruda şiirin yalnız dört mısrası var; tamamı MEB dosyasının 4. sayfasında. Benzer sorular ve prova bizim yazdıklarımız.")

# =====================================================================
# KONULAR (7): Hatırla kartları + boşluklu tekrar. anim = araclar/izle/tr1/d1y2.py bölüm sıraları
# =====================================================================
Y.kazanim(kod=KT, ad="Metinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme", kisa="Kelimenin Anlamını Tahmin Etme", soru=1, renk="#2f9e44",
    konular=["u1k1"], sayfa="s. 30, 32", anim=[0], svg=Z.h_liste("TAHMİN + İPUCU", [("Tahminim", "kelime … demek"), ("İpucum", "metinde “…” yazıyor")], "Tahmin ve ipucu"),
    maddeler=["Bu soru <b>iki parça</b> ister: 1) <b>tahminin</b>, 2) metindeki <b>ipucu</b>. İkisini de yaz. (MEB soru 4)",
              "Kelimeyi atla, <b>yanındaki cümleleri</b> oku. Anlamı onlar söyler. (s. 30, 32)",
              "Tahminini <b>başka kelimelerle</b> yaz. Tam sözlük anlamı şart değil: yakın bir anlam da kabul edilir. (MEB soru 4)",
              "İpucu <b>metinden</b> alınır, kendi fikrin değildir.",
              "<b>Takılırsan bunu yaz:</b> kelimenin hemen yanındaki cümleyi ipucu olarak yaz."],
    kelimeler=["tahminim: …", "ipucum: metinde “…”", "yanındaki cümle"],
    hatalar=[{"yanlis": "Yalnız tahmini yazıp ipucunu unutmak.", "dogru": "İki satırı da doldur: tahmin + ipucu."},
             {"yanlis": "İpucuna “Bence öyle.” yazmak.", "dogru": "İpucu metindeki cümledir."}],
    tekrar=[{"c": "Bu soru iki parça ister: tahmin ve {ipucu|başlık}.", "s": "MEB soru 4"},
            {"c": "Kelimenin anlamını {yanındaki cümleler|metnin uzunluğu} söyler.", "s": "s. 30"},
            {"c": "İpucunu {metinden|kendi fikrimden} alırım.", "s": "MEB soru 4"},
            {"c": "Tam anlamını bilmesem de {tahminimi yazarım|boş bırakırım}.", "s": "cevap kalıbı"}])

Y.kazanim(kod=KD, ad="Metnin derin anlamını belirlemeye yönelik üst düzey çıkarımlar yapabilme", kisa="Hikâyenin Gizli Anlamı", soru=1, renk="#7048e8",
    konular=["u2k2", "u1k3"], sayfa="s. 105, 116", anim=[1, 2], svg=Z.h_liste("GİZLİ ANLAM", [("Ne yaptı?", "davranışı bul"), ("Ne hissetti?", "duyguyu yaz"), ("Yazar ne diyor?", "… -meliyiz")], "Davranış, duygu, ana fikir"),
    maddeler=["Yazar duyguyu her zaman yazmaz. Kişinin <b>ne yaptığına</b> bak, <b>ne hissettiğini</b> bul. (s. 105)",
              "“Metinden kanıtla destekleyiniz” derse kişinin yaptığını yaz: <b>“Kanıt: … yaptı.”</b> (MEB soru 3)",
              "“Değişim” sorulursa <b>eskiden</b> nasıldı, <b>şimdi</b> nasıl, ikisini yaz.",
              "<b>Ana fikir</b> bir cümledir ve ders verir: <b>“… -meliyiz / -malıyız.”</b> (s. 116, 126)",
              "<b>Takılırsan bunu yaz:</b> metindeki en önemli davranışı kanıt diye yaz. Ana fikri “-meliyiz” ile bitir."],
    kelimeler=["ne yaptı → ne hissetti", "kanıt: …", "eskiden … şimdi …", "-meliyiz / -malıyız"],
    hatalar=[{"yanlis": "Olayı baştan anlatmak.", "dogru": "Olayın ne anlama geldiğini yaz: “Eskiden … , artık … .”"},
             {"yanlis": "Kanıtı unutmak.", "dogru": "Metinden bir davranış ekle."},
             {"yanlis": "Ana fikre tek kelime yazmak: “Çiçek.”", "dogru": "Ana fikir bir cümledir, ders verir."}],
    tekrar=[{"c": "Kişinin duygusunu {yaptıklarından|adından} anlarım.", "s": "s. 105"},
            {"c": "Kanıt, metindeki bir {davranış ya da cümledir|resimdir}.", "s": "s. 105"},
            {"c": "Değişim sorusunda {eskisini ve şimdisini|yalnız adını} yazarım.", "s": "MEB soru 3"},
            {"c": "Ana fikir bir {cümledir|kelimedir}.", "s": "s. 116"},
            {"c": "Ana fikri “{-meliyiz|-mişti}” ile bitirebilirim.", "s": "cevap kalıbı"}])

Y.kazanim(kod=KA, ad="Bilgilendirici metinde anahtar kelimeleri belirlemeye yönelik çözümleme yapabilme", kisa="Anahtar Kelimeler", soru=1, renk="#e67700",
    konular=["u2k3", "u1k1"], sayfa="s. 16, 88", anim=[3], svg=Z.h_liste("ANAHTAR KELİME", [("Kimi anlatıyor?", "penguen"), ("Ne yapıyor?", "sokulma"), ("Ne oluyor?", "ısınma")], "Anahtar kelime bulma soruları"),
    maddeler=["Anahtar kelime <b>metnin konusunu taşır</b> ve çoğu zaman <b>sık geçer</b>. (s. 88)",
              "Üç soru sor: <b>Kimi anlatıyor? Ne yapıyor? Ne oluyor?</b> Cevaplar anahtar kelimedir.",
              "“çok, önemli, büyük, olay” anahtar kelime değildir: her metinde geçebilir.",
              "“İlişkisini açıklayınız” derse: <b>“Metnin konusu … . Bu kelimeler … gösterir.”</b> (MEB soru 2)",
              "<b>Takılırsan bunu yaz:</b> metinde en çok geçen isimleri yaz."],
    kelimeler=["konuyu taşır", "sık geçer", "kimi? ne yapıyor? ne oluyor?", "Metnin konusu …"],
    hatalar=[{"yanlis": "“çok, önemli” gibi kelimeler seçmek.", "dogru": "Konuyla ilgili isimleri seç: penguen, ısınma."},
             {"yanlis": "b bölümünde yalnız kelimeleri tekrar yazmak.", "dogru": "Konuyla bağını söyle: “Metnin konusu …”"}],
    tekrar=[{"c": "Anahtar kelime metnin {konusunu|harf sayısını} taşır.", "s": "s. 88"},
            {"c": "Anahtar kelimeler metinde {sık|hiç} geçer.", "s": "MEB soru 2"},
            {"c": "“Penguenler sokulup ısınır.” Anahtar kelime: {penguen|oldukça}.", "s": "MEB soru 2"},
            {"c": "İlişkiyi anlatırken “Metnin {konusu|yazarı} …” diye başlarım.", "s": "cevap kalıbı"}])

Y.kazanim(kod=KG, ad="Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme", kisa="Düşünceyi Geliştirme Yolları", soru=1, renk="#1971c2",
    konular=["u1k6", "u3k3"], sayfa="s. 32, 137, 168", anim=[4, 5], svg=Z.h_liste("YOLU BUL", [("Tanımlama", "… nedir? sorusuna cevap"), ("Örneklendirme", "örneğin, mesela"), ("Karşılaştırma", "daha, ise, göre")], "Düşünceyi geliştirme yolları"),
    maddeler=["<b>Tanımlama:</b> <b>“… nedir?”</b> sorusuna cevap verir. Sonu “-dır” ya da “denir” olur ama her “-dır” tanım değildir. (s. 32, MEB soru 1)",
              "<b>Örneklendirme:</b> örnek verir. İpucu: <b>“örneğin, mesela”</b>. (s. 32, MEB soru 1)",
              "<b>Karşılaştırma:</b> iki şeyin farkını söyler. İpucu: <b>“daha, ise, -e göre”</b>. (s. 32, MEB soru 1)",
              "Ayrıca: <b>tanık gösterme</b> (ünlü birinin sözü), <b>benzetme</b> (gibi), <b>sayısal veri</b> (sayılar). “Araştırmalar gösteriyor” tek başına <b>tanık gösterme değildir</b>: kişi adı ve sözü olmalı. (MEB soru 1)",
              "<b>b bölümünün hazır cümlesi:</b> “Bu yollar <b>birbirini tamamlar</b>. Tanımlama konuyu <b>açıklar</b>, örnek <b>somutlaştırır</b>, karşılaştırma <b>farkı gösterir</b>. Böylece anlatım <b>daha açık ve etkili</b> olur.” (MEB soru 1)",
              "<b>Takılırsan bunu yaz:</b> “Örneğin” ile başlayan cümleyi bul, yanına “örneklendirme” yaz."],
    kelimeler=["tanımlama: nedir?", "örneklendirme: örneğin", "karşılaştırma: daha, ise", "birbirini tamamlar", "daha açık ve etkili"],
    hatalar=[{"yanlis": "Yolun adını yazıp cümleyi yazmamak.", "dogru": "Yolun adı + metindeki cümle."},
             {"yanlis": "“Bilim insanlarının araştırmaları” cümlesine tanık gösterme demek.", "dogru": "Tanık göstermede kişinin adı ve sözü olur."}],
    tekrar=[{"c": "“… nedir?” sorusuna cevap veren yol {tanımlamadır|karşılaştırmadır}.", "s": "MEB soru 1"},
            {"c": "“Örneğin” kelimesi {örneklendirmeyi|tanımlamayı} gösterir.", "s": "MEB soru 1"},
            {"c": "“daha, ise” kelimeleri {karşılaştırmayı|tanık göstermeyi} gösterir.", "s": "MEB soru 1"},
            {"c": "Tanık göstermede kişinin adı ve {sözü|yaşı} olur.", "s": "MEB soru 1"},
            {"c": "Bu yollar birbirini {tamamlar|bozar}.", "s": "MEB soru 1"},
            {"c": "Böylece anlatım daha açık ve {etkili|uzun} olur.", "s": "MEB soru 1"}])

Y.kazanim(kod=KS, ad="Metindeki söz sanatlarını belirlemeye yönelik çözümleme yapabilme", kisa="Şiirde Söz Sanatları", soru=1, renk="#c2255c",
    konular=["u1k8", "u3k8"], sayfa="s. 47, 160", anim=[6, 7], svg=Z.h_liste("SÖZ SANATI", [("Kişileştirme", "insan gibi davranır"), ("Benzetme", "gibi, sanki"), ("Abartma", "gerçekte olamaz")], "Söz sanatları"),
    maddeler=["<b>Kişileştirme:</b> insan olmayan bir şey <b>insan gibi</b> davranır ya da hisseder. (MEB soru 5)",
              "<b>Benzetme:</b> bir şey başka bir şeye benzetilir. İpucu: <b>“gibi, sanki”</b>. Bazen “gibi” yoktur: “inci dişler”. (MEB soru 5)",
              "<b>Abartma:</b> gerçekte olamayacak kadar büyütme: “Sesini dünya duydu.”",
              "a bölümü: <b>sanatın adı + mısra</b>. İki <b>farklı</b> sanat seç. (MEB soru 5)",
              "<b>b bölümünün hazır cümlesi:</b> “Kişileştirme … <b>insan özelliği verir</b>. Benzetme … <b>gözümüzde canlandırır</b>. Böylece anlatım <b>daha etkili</b> olur.”",
              "<b>Takılırsan bunu yaz:</b> “gibi” ya da “sanki” geçen mısrayı bul, “benzetme” yaz."],
    kelimeler=["kişileştirme: insan gibi", "benzetme: gibi, sanki", "sanatın adı + mısra", "gözümüzde canlandırır", "daha etkili"],
    hatalar=[{"yanlis": "İki tane benzetme yazmak.", "dogru": "Soru iki farklı sanat ister: kişileştirme ve benzetme."},
             {"yanlis": "Mısrayı yazmamak.", "dogru": "Adını yaz, yanına mısrayı ekle."}],
    tekrar=[{"c": "Ağacın insan gibi el sallaması {kişileştirmedir|abartmadır}.", "s": "MEB soru 5"},
            {"c": "“Gibi” ve “sanki” kelimeleri {benzetmeyi|kişileştirmeyi} gösterir.", "s": "MEB soru 5"},
            {"c": "Sanatın adının yanına {mısrayı|şairin yaşını} yazarım.", "s": "MEB soru 5"},
            {"c": "Kişileştirme, varlığa {insan özelliği|renk} verir.", "s": "MEB soru 5"},
            {"c": "Benzetme, anlatılanı {gözümüzde canlandırır|gözden saklar}.", "s": "MEB soru 5"}])

Y.kazanim(kod=KI, ad="Metinde kullanılan ikna etme tekniklerini belirlemeye yönelik çözümleme yapabilme", kisa="İkna Etme Teknikleri", soru=1, renk="#0c8599",
    konular=["u2k5", "u2k6"], sayfa="s. 99", anim=[8, 9], svg=Z.h_liste("İKNA TEKNİĞİ", [("Toplumsal kanıt", "çok kişi yapıyor"), ("Otorite", "uzman, resmî kurum"), ("Kıtlık", "az kaldı, son gün")], "İkna teknikleri"),
    maddeler=["<b>Toplumsal kanıt:</b> “Çok kişi yapıyor.” İpucu: <b>büyük sayılar, herkes</b>. (s. 99)",
              "<b>Otorite:</b> uzman bir kişi ya da <b>güvenilir kurum</b> söylüyor. (s. 99)",
              "<b>Kıtlık:</b> az kaldı, süre bitiyor. Okuru <b>acele ettirir</b>. Yalnız bir <b>tarih</b> yazması kıtlık değildir. (s. 99, MEB soru 6)",
              "Ötekiler: <b>karşılıkta bulunma</b> (iyiliğe karşılık), <b>sevgi</b> (sevdiğin istiyor), <b>tutarlılık</b> (sözü ve işi aynı), <b>karşıtlık</b> (zıtlar yan yana), <b>uzlaşma</b> (ortak çözüm). (s. 99)",
              "<b>b bölümünün hazır cümlesi:</b> “Bu teknikler <b>birbirini tamamlar</b>. Toplumsal kanıt <b>merak</b>, otorite <b>güven</b> uyandırır. Böylece okur … <b>ikna olur</b>.” (MEB soru 6)",
              "<b>Takılırsan bunu yaz:</b> metinde büyük bir sayı ara, yanına “toplumsal kanıt” yaz."],
    kelimeler=["toplumsal kanıt: çok kişi", "otorite: uzman, kurum", "kıtlık: az kaldı", "merak + güven", "ikna olur"],
    hatalar=[{"yanlis": "Açılış tarihine “kıtlık” demek.", "dogru": "Kıtlıkta “son gün, az kaldı” gibi bir sınır olur."},
             {"yanlis": "Tekniğin adını yazıp metindeki ifadeyi boş bırakmak.", "dogru": "Tablonun iki sütununu da doldur."}],
    tekrar=[{"c": "“Binlerce kişi kullanıyor” sözü {toplumsal kanıttır|kıtlıktır}.", "s": "s. 99"},
            {"c": "Uzmanın ya da resmî kurumun sözüne dayanmak {otoritedir|sevgidir}.", "s": "s. 99"},
            {"c": "“Son 5 yer kaldı” sözü {kıtlıktır|otoritedir}.", "s": "s. 99"},
            {"c": "Otorite okurda {güven|korku} uyandırır.", "s": "MEB soru 6"},
            {"c": "Tekniğin adının yanına metindeki {ifadeyi|resmi} yazarım.", "s": "MEB soru 6"}])

Y.kazanim(kod=KY, ad="Yazma sürecini yönetebilme", kisa="E-posta ve Dilekçe Yazma", soru=1, renk="#5f3dc4",
    konular=["u1k9"], sayfa="s. 27, 60", anim=[10, 11], svg=Z.h_liste("E-POSTA KALIBI", [("1. Hitap", "Sayın Müdürüm, merhaba."), ("2. Sorun", "… olduğu için üzülüyorum."), ("3. İstek", "… istiyorum."), ("4. Bitiş", "Saygılarımla. Ad, 7/A")], "E-posta kalıbı"),
    maddeler=["Araç seçme sorusunda üçü de kabul edilir; önemli olan <b>nedeni</b>. Biz <b>e-postayı</b> seçelim: “<b>Hızlı ve yazılı</b> ulaşır.” (MEB soru 7)",
              "E-posta 4 parça: <b>Hitap → Sorun ve duygum → İsteğim → Bitiş</b>. (s. 27, MEB soru 7)",
              "Hitap: <b>“Sayın Müdürüm, merhaba.”</b> Bitiş: <b>“Saygılarımla.”</b> + adın ve sınıfın.",
              "Dilekçe istenirse: hitap <b>“… Ortaokulu Müdürlüğüne”</b>, bitiş <b>“Gereğinin yapılmasını saygılarımla arz ederim.”</b>; tarih, ad ve imza sağ altta. (MEB soru 7)",
              "Araya <b>3 cümle</b> yaz: seviyorum + üzülüyorum + istiyorum. Hitap ve bitiş bu sayıya <b>girmez</b>. Emoji ve “slm” gibi kısaltma yok. (MEB soru 7)",
              "<b>Takılırsan bunu yaz:</b> hitabı ve bitişi yaz. Araya “… istiyorum, çünkü …” koy."],
    kelimeler=["Sayın Müdürüm, merhaba.", "… olduğu için üzülüyorum", "… istiyorum", "Saygılarımla.", "ad, sınıf"],
    hatalar=[{"yanlis": "“Kolay olduğu için seçtim.” deyip bırakmak.", "dogru": "Açıkla: “İsteğimi hızlı ve yazılı ulaştırır.”"},
             {"yanlis": "Hitabı ya da bitişi unutmak.", "dogru": "İlk satır “Sayın …”, son satır “Saygılarımla.”"},
             {"yanlis": "İsteğin nedenini yazmamak.", "dogru": "“… olduğu için” ya da “çünkü …” ekle."}],
    tekrar=[{"c": "E-postaya “{Sayın Müdürüm|Selam kanka}, merhaba.” diye başlarım.", "s": "MEB soru 7"},
            {"c": "Sorunu söylerim, sonra {isteğimi|fıkra} yazarım.", "s": "s. 27"},
            {"c": "İsteğimin {nedenini|rengini} de yazarım.", "s": "MEB soru 7"},
            {"c": "Yazıyı “{Saygılarımla|Hadi bay bay}” ile bitiririm.", "s": "MEB soru 7"},
            {"c": "Dilekçede “Gereğinin yapılmasını saygılarımla {arz ederim|bekliyorum bak}.” yazılır.", "s": "MEB soru 7"}])

# =====================================================================
# CEVAP KALIPLARI
# =====================================================================
Y.formul(id="tahmin", ad="Tahmin + ipucu", kalip="Tahminim: … · İpucum: Metinde “…”", ne="“Anlamını tahmin ediniz, ipucunu yazınız” sorularında", ornek="Bitkin: çok yorgun. İpucu: Metinde “dizleri titriyordu”.")
Y.formul(id="gizli", ad="Ne yaptı → ne hissetti", kalip="Eskiden … · Artık … · Kanıt: … yaptı.", ne="“Nasıl bir değişime işaret eder, kanıtlayınız” sorularında", ornek="Eskiden ders çalışmazdı, artık derslerini önemsiyor. Kanıt: Masasını topladı, kitabını açtı.")
Y.formul(id="anafikir", ad="Ana fikir", kalip="Bir cümle: “… -meliyiz / -malıyız.”", ne="“Ana fikrini yazınız” sorularında", ornek="Sabırla çalışmalıyız.")
Y.formul(id="anahtar", ad="Anahtar kelimeler", kalip="Kimi anlatıyor? Ne yapıyor? Ne oluyor?", ne="“Anahtar kelimelerini yazınız” sorularında", ornek="penguen, soğuk, sokulma, ısınma")
Y.formul(id="iliski", ad="Kelimelerin metinle ilişkisi", kalip="Metnin konusu … . Bu kelimeler … gösterir.", ne="“İlişkisini açıklayınız” (anahtar kelime) sorularında", ornek="Metnin konusu penguenlerin ısınması. Bu kelimeler nasıl ısındıklarını gösterir.")
Y.formul(id="bulyaz", ad="Adı + metindeki cümle", kalip="Yolun / sanatın / tekniğin adı: “metindeki cümle”", ne="“İkisini belirleyip yazınız” sorularında", ornek="Örneklendirme: “Örneğin düğünlerde davul çalınır.”")
Y.formul(id="tamamlar", ad="Hazır cümle: birbirini tamamlar", kalip="Birbirini tamamlar. Biri …, öbürü … . Böylece anlatım daha etkili olur. (İknada: Böylece okur … ister.)", ne="“İlişkisini ve katkısını açıklayınız” sorularında: düşünceyi geliştirme, söz sanatı, ikna", ornek="Tanımlama açıklar, örnek somutlaştırır. Böylece anlatım daha etkili olur.")
Y.formul(id="arac", ad="Araç seçme", kalip="E-posta; çünkü hızlı ve yazılı ulaşır.", ne="“Birini seçiniz, nedenini yazınız” sorularında", ornek="E-posta. İsteğimi müdüre hızlı ve yazılı ulaştırır.")
Y.formul(id="eposta", ad="E-posta", kalip="Sayın …, merhaba. → sorun + duygu → istek → Saygılarımla. Ad, sınıf", ne="“3–4 cümlelik bir metin yazınız” sorularında", ornek="Sayın Müdürüm, merhaba. … istiyorum. Saygılarımla. Elif, 7/A")

# ortak anahtar kökleri
YOL = ["tanım", "örnek", "karşılaştır"]
TAM = ["tamamla", "destekle"]
TAM1 = TAM + ["birbirini açıkla", "birbirini somut"]   # MEB çözümü: tamamladığı, açıkladığı veya somutlaştırdığı
ETKI = ["etkili", "anlaşılır", "daha açık", "açık ol", "açık hâle", "somut hâle", "somut ol", "daha somut", "daha güzel", "inandırıcı"]
SEC = ["dilekçe", "e-posta", "eposta", "e posta", "sosyal medya", "elektronik posta"]
NEDEN = ["resmî", "hızlı", "yazılı", "kısa süre", "hemen", "çabuk", "uygun"]
BITIS = ["saygılar", "saygıyla", "arz eder", "teşekkür"]

# =====================================================================
# MEB SORULARI (7) — ★★★ 2, 4, 1, 7 · ★★ 6, 5 · ★ 3
# =====================================================================
CUM1 = ["uygunsuz", "örneğin bina", "reklam pano", "ihtiyaç duyulan", "manyetik", "kırsal"]
N1A = "Yol + cümle → “nedir?” tanımlama, “örneğin” örneklendirme, “daha” karşılaştırma. İki yol yaz."
N1B = "Hazır cümle → “Birbirini tamamlar. Biri açıklar, öbürü somutlaştırır. Böylece anlatım daha etkili olur.”"
def YOLLAR(cum): return [A("1. yolun adı", YOL), SIRA("2. yolun adı", YOL, YOL), A("1. cümle", cum), SIRA("2. cümle", cum, cum)]
KATKI1 = [A("İlişkisi: birbirini tamamlar", TAM1), A("Ne yaptıkları: açıklar, somutlaştırır", "açıkla", "somut", "anlamamız", "öğren", "fark"), A("Katkısı: daha açık, etkili", ETKI)]
Y.meb(id="m1", no=1, kazanim=KG, oncelik=3,
    metin=["Her yıl pek çok kuş, üreme ve beslenme alanlarına ulaşmak için uzun mesafeler katederek göç eder. Bu yolculukların bir bölümü gece gerçekleşir. Kuşlar yönlerini bulurken yıldızlardan, Ay'dan ve Dünya'nın manyetik alanından yararlanır ancak hızla büyüyen şehirler, bu yolculuğu zorlaştıran ışık kirliliği sorununu ortaya çıkarmıştır. Işık kirliliği; ışık kaynağının konumu, yeri, yönü, zamanı ve yoğunluğu bakımından yanlış ve uygunsuz biçimde kullanılmasıdır.",
           "Şehirlerdeki birçok ışık kaynağı, kuşların yön bulma becerilerini olumsuz etkiler. Örneğin binaların dış cephelerindeki aydınlatmalar, reklam panoları ve sokak lambaları kuşların yönlerini şaşırmasına neden olur. Kuşlar, ışıkların az olduğu kırsal bölgelerde yönlerini daha kolay bulurken ışıkların yoğun olduğu şehirlerde daha çok zorlanır. Göç dönemlerinde parlak ışıkların bulunduğu bölgelerden geçerken rotalarından uzaklaşan kuşlar, binaların camlarına çarpabilir.",
           "Bilim insanlarının araştırmaları, gereksiz yapay aydınlatmanın azaltılmasının -enerji tasarrufu sağlamak açısından da önemli olan bu uygulamanın- ışık kirliliğinin kuşlar üzerindeki olumsuz etkilerini hafifletebileceğini göstermektedir. Dış aydınlatma araçlarının yalnızca ihtiyaç duyulan alanları aydınlatacak biçimde düzenlenmesi ve göç dönemlerinde binalardaki gereksiz ışıkların kapatılması, alınabilecek önlemler arasındadır."],
    maddeler=[
        Q(M("a", "Metinde kullanılan düşünceyi geliştirme yollarından ikisini belirleyerek bu yolların kullanıldığı cümleleri yazınız.",
            "Tanımlama: “Işık kirliliği; ışık kaynağının konumu, yeri, yönü, zamanı ve yoğunluğu bakımından yanlış ve uygunsuz biçimde kullanılmasıdır.” Örneklendirme: “Örneğin binaların dış cephelerindeki aydınlatmalar, reklam panoları ve sokak lambaları kuşların yönlerini şaşırmasına neden olur.” (Karşılaştırma da olur: “… kırsal bölgelerde yönlerini daha kolay bulurken …”)",
            [A("1. yolun adı", YOL), SIRA("2. yolun adı", YOL, YOL), A("1. cümle", CUM1), SIRA("2. cümle", ["uygunsuz", "örneğin bina", "ihtiyaç duyulan", "manyetik", "kırsal"], ["uygunsuz", "örneğin bina", "ihtiyaç duyulan", "manyetik", "kırsal"])], "bulyaz"),
          ["ikisini belirleyerek", "cümleleri yazınız"], N1A,
          "Tanımlama: “Işık kirliliği; … yanlış ve uygunsuz biçimde kullanılmasıdır.” Örneklendirme: “Örneğin binaların dış cephelerindeki aydınlatmalar …”",
          ("Tanımlama ve örneklendirme.", "Tanık gösterme: “Bilim insanlarının araştırmaları …” Benzetme: “Kuşlar göç eder.”",
           "Soru iki şey istiyor: yolun adı ve cümlesi. Tanık göstermede kişi adı olur.", "İki yolun adı da cümlesi de yazılmış. MEB “tanık gösterme” cevabını kabul etmiyor: adı verilen bir kişi ve sözü yok. (MEB çözümü)"),
          P("1. paragrafın son cümlesi “nedir?” sorusuna cevap veriyor. Yolun adı:", "tanımlama", ["benzetme", "abartma"], ["tanım"]),
          P("Onun cümlesi: “Işık kirliliği; …", "yanlış ve uygunsuz biçimde kullanılmasıdır”", ["kuşlar göç eder”", "yıldızlar parlaktır”"], ["uygunsuz"]),
          P("2. paragrafta lambalar, panolar sıralanıyor. Yolun adı:", "örneklendirme", ["tanık gösterme", "abartma"], ["örnek"]),
          P("Onun cümlesinin başı:", "“Örneğin binaların dış cephelerindeki aydınlatmalar …”", ["“Göç dönemlerinde …”", "“Bilim insanları …”"], ["örneğin bina"])),
        Q(M("b", "Belirlediğiniz düşünceyi geliştirme yollarının birbiriyle ilişkisini ve anlatıma katkısını açıklayınız.",
            "Bu yollar birbirini tamamlar. Tanımlama ışık kirliliğinin ne olduğunu açıklar, örneklendirme bunu somutlaştırır. Böylece metnin anlatımı daha açık, anlaşılır ve etkili olur.", KATKI1, "tamamlar"),
          ["birbiriyle ilişkisini", "anlatıma katkısını"], N1B,
          "Birbirini tamamlarlar. Tanımlama konuyu açıklar, örnek somutlaştırır. Böylece anlatım daha açık ve etkili olur.",
          ("Birbirini tamamlarlar.", "Metni uzatırlar, okumayı zorlaştırırlar.", "Soru iki şey soruyor: ilişkisi ve katkısı.", "İlişkisi: tamamlar. Katkısı: anlatımı açık ve etkili yapar. Bu cümle üç soruda işine yarar. (MEB çözümü)"),
          P("İlişkisi: Bu yollar birbirini", "tamamlar", ["bozar", "siler"], TAM),
          P("Tanım konuyu tanıtır, örnek ise konuyu", "somutlaştırır", ["gizler", "bitirir"], ["somut", "açıkla", "anlat"]),
          P("Katkısı: Böylece anlatım", "daha açık ve etkili olur", ["çok uzun olur", "karışık olur"], ["etkili", "anlaşılır", "açık"]))],
    ikizler=[{"metin": ["Geri dönüşüm, kullanılmış maddelerin işlenerek yeniden kullanılır hâle getirilmesidir. Bu iş evimizde başlar. Örneğin cam şişeler, eski gazeteler ve plastik kutular ayrı kutularda biriktirilebilir.",
                        "Ayrı biriktirilen atıklar daha kolay işlenir. Karışık çöpün ayıklanması ise daha çok zaman ve emek ister. Bu yüzden çöpü atarken bir an durup doğru kutuyu seçmek önemlidir."],
        "maddeler": [
            Q(M("a", "Metinde kullanılan düşünceyi geliştirme yollarından ikisini belirleyerek bu yolların kullanıldığı cümleleri yazınız.",
                "Tanımlama: “Geri dönüşüm, kullanılmış maddelerin işlenerek yeniden kullanılır hâle getirilmesidir.” Örneklendirme: “Örneğin cam şişeler, eski gazeteler ve plastik kutular ayrı kutularda biriktirilebilir.” (Karşılaştırma da olur: “… daha kolay işlenir.”)",
                YOLLAR(["yeniden kullanıl", "örneğin cam", "daha kolay işlen", "karışık çöp"]), "bulyaz"), ["ikisini belirleyerek", "cümleleri yazınız"], N1A,
              "Tanımlama: “Geri dönüşüm … yeniden kullanılır hâle getirilmesidir.” Örneklendirme: “Örneğin cam şişeler, eski gazeteler …”", None,
              P("İlk cümle “nedir?” sorusuna cevap veriyor. Yolun adı:", "tanımlama", ["benzetme", "abartma"], ["tanım"]),
              P("Onun cümlesi: “Geri dönüşüm …", "yeniden kullanılır hâle getirilmesidir”", ["evde başlar”", "önemlidir”"], ["yeniden kullanıl"]),
              P("Şişe, gazete, kutu sıralanıyor. Yolun adı:", "örneklendirme", ["tanık gösterme", "abartma"], ["örnek"]),
              P("Onun cümlesinin başı:", "“Örneğin cam şişeler …”", ["“Bu yüzden çöpü …”", "“Bu iş evimizde …”"], ["örneğin cam"])),
            Q(M("b", "Belirlediğiniz düşünceyi geliştirme yollarının birbiriyle ilişkisini ve anlatıma katkısını açıklayınız.",
                "Bu yollar birbirini tamamlar. Tanımlama geri dönüşümün ne olduğunu açıklar, örnek onu somutlaştırır. Böylece anlatım daha açık ve etkili olur.", KATKI1, "tamamlar"), ["birbiriyle ilişkisini", "anlatıma katkısını"], N1B,
              "Birbirini tamamlarlar. Tanımlama konuyu açıklar, örnek somutlaştırır. Böylece anlatım daha açık ve etkili olur.", None,
              P("İlişkisi: Bu yollar birbirini", "tamamlar", ["bozar", "siler"], TAM),
              P("Tanım konuyu tanıtır, örnek ise konuyu", "somutlaştırır", ["gizler", "bitirir"], ["somut", "açıkla", "anlat"]),
              P("Katkısı: Böylece anlatım", "daha açık ve etkili olur", ["çok uzun olur", "karışık olur"], ["etkili", "anlaşılır", "açık"]))]}])

ARI = ["^arı", "bitki", "çiçek", "bal öz", "döllen", "tohum", "çoğal", "çeşit", "doğa", "polen", "^bal"]
N2A = "Anahtar kelime → Kimi anlatıyor? Ne yapıyor? Ne oluyor? Konuyla ilgili 4 isim yaz."
N2B = "İlişki → “Metnin konusu … . Bu kelimeler … gösterir.”"
def DORT(L): return [A("1. kelime", L), SIRA("2. kelime", L, L), SIRA("3. kelime", L, L, L), SIRA("4. kelime", L, L, L, L)]
Y.meb(id="m2", no=2, kazanim=KA, oncelik=3,
    metin=["Arılar doğadaki bitkilerin çoğalmasında önemli bir rol oynar. Bir arı, çiçeklerden bal özü toplarken vücuduna çiçek tozları yapışır. Arı başka bir çiçeğe konduğunda bu tozların bir kısmı yeni çiçeğe taşınır. Böylece arı, bitkilerin döllenmesine ve tohum oluşmasına yardımcı olur. Bu olay, bitkilerin çoğalmasına ve doğadaki canlı çeşitliliğinin devam etmesine katkıda bulunur. Arılar ise çiçeklerden topladıkları bal özünü besin üretiminde kullanır. Arıların ve bitkilerin bu karşılıklı ilişkisi, doğal yaşamın devamlılığı açısından oldukça önemlidir."],
    maddeler=[
        Q(M("a", "Metnin anahtar kelimelerinden dördünü yazınız.", "arı, çiçek tozu, çoğalma, canlı çeşitliliği (bitki, bal özü, döllenme, tohum, doğal yaşam da olur)", DORT(ARI), "anahtar"),
          ["anahtar kelimelerinden dördünü"], N2A, "arı, çiçek tozu, çoğalma, canlı çeşitliliği",
          ("arı, çiçek", "önemli, oldukça, böylece, başka", "Soru dört kelime istiyor. Hepsi konuyla ilgili mi?", "Dördü de arıların doğadaki işini anlatıyor. “önemli, oldukça” her metinde geçebilir; anahtar değildir. (MEB çözümü)"),
          P("Metin hangi canlıyı anlatıyor?", "arı", ["balina", "kedi"], ["^arı"]),
          P("Vücuduna ne yapışıyor?", "çiçek tozu", ["yağmur suyu", "kum"], ["çiçek", "toz", "polen"]),
          P("Tozlar taşınınca ne artıyor? Buna ne denir?", "çoğalma", ["kuruma", "donma"], ["çoğal", "döllen", "tohum"]),
          P("Sonuçta ne sürüyor? Canlı …", "çeşitliliği", ["sesleri", "rengi"], ["çeşit"])),
        Q(M("b", "Yazdığınız anahtar kelimelerin metnin içeriğiyle ilişkisini açıklayınız.",
            "Metnin konusu arıların doğadaki önemidir. “Arı” konunun kendisidir. “Çiçek tozu” ve “çoğalma”, arıların bitkilere nasıl yardım ettiğini gösterir. “Canlı çeşitliliği” ise bunun doğadaki sonucudur.",
            [A("Metnin konusuyla bağı", "konu", "arıların önemi", "doğadaki önem"), A("Kelimelerin ne gösterdiği", "göster", "anlat", "açıkla", "yardım", "yarar"), SIRA("Yazdığın kelimeleri kullanma", ARI, ARI)], "iliski"),
          ["ilişkisini açıklayınız"], N2B, "Metnin konusu arıların önemidir. Çiçek tozu ve çoğalma, arıların bitkilere yardımını gösterir.",
          ("Bu kelimeler metinde geçiyor.", "Kelimeler alfabetik sıraya göre yazılmıştır.", "Kelimeler metnin konusuna nasıl bağlanıyor?", "Önce konu söylenmiş, sonra kelimelerin ne gösterdiği. (MEB çözümü)"),
          P("Metnin", "konusu arıların doğadaki önemidir", ["başlığı yoktur", "yazarı bellidir"], ["konu", "önem"]),
          P("Seçtiğim kelimeler, onların", "bitkilere nasıl yardım ettiğini gösterir", ["kaç yaşında olduğunu söyler", "rengini söyler"], ["yardım", "göster", "yarar"]))],
    ikizler=[{"metin": ["Ağaçların kökleri toprağın derinlerine uzanır ve toprağı bir ağ gibi tutar. Yağmur yağdığında bu toprak kolay kolay akıp gitmez. Ağaçsız yamaçlarda ise yağmur suyu verimli toprağı sürükler. Toprağın su ve rüzgârla taşınmasına erozyon denir. Erozyonu önlemenin en etkili yollarından biri, yamaçlara fidan dikmektir."],
        "maddeler": [
            Q(M("a", "Metnin anahtar kelimelerinden dördünü yazınız.", "ağaç, kök, toprak, erozyon (yağmur, fidan, yamaç da olur)", DORT(["ağaç", "^kök", "toprak", "toprağ", "erozyon", "yağmur", "fidan", "yamaç", "rüzgâr", "^su ", "^su,"]), "anahtar"), ["anahtar kelimelerinden dördünü"], N2A,
              "ağaç, kök, toprak, erozyon", None,
              P("Metin hangi bitkiyi anlatıyor?", "ağaç", ["gül", "yosun"], ["ağaç"]), P("Onun yerin altındaki bölümü:", "kök", ["yaprak", "çiçek"], ["kök"]),
              P("Neyi tutuyor?", "toprak", ["bulut", "kuş"], ["toprak", "toprağ"]), P("Yerdeki verimli katmanın suyla akıp gitmesine ne denir?", "erozyon", ["deprem", "gölge"], ["erozyon"])),
            Q(M("b", "Yazdığınız anahtar kelimelerin metnin içeriğiyle ilişkisini açıklayınız.",
                "Metnin konusu ağaçların toprağı korumasıdır. Kök ve toprak, ağacın toprağı nasıl tuttuğunu gösterir. Erozyon ise ağaç olmayınca ne olduğunu anlatır.",
                [A("Metnin konusuyla bağı", "konu", "korunma", "korumas"), A("Kelimelerin ne gösterdiği", "göster", "anlat", "açıkla", "yarar", "önle"), SIRA("Yazdığın kelimeleri kullanma", ["ağaç", "^kök", "toprak", "toprağ", "erozyon", "yağmur", "fidan"], ["ağaç", "^kök", "toprak", "toprağ", "erozyon", "yağmur", "fidan"])], "iliski"),
              ["ilişkisini açıklayınız"], N2B, "Metnin konusu ağaçların toprağı korumasıdır. Kök ve erozyon, bunun nasıl olduğunu gösterir.", None,
              P("Metnin", "konusu ağaçların toprağı korumasıdır", ["başlığı yoktur", "yazarı bellidir"], ["konu", "koru"]),
              P("Seçtiğim kelimeler, bunun nasıl olduğunu", "gösterir", ["saklar", "unutturur"], ["göster", "anlat", "açıkla"]))]}])

N3A = "Değişim → “Eskiden … , artık …” + “Kanıt: … yaptı.”"
N3B = "Karşılaştır + ana fikir → “Biri … , öbürü … temsil eder.” + “… -meliyiz.”"
Y.meb(id="m3", no=3, kazanim=KD, oncelik=1,
    metin=["Zamanın su gibi akıp gittiği bu büyük şehirde insanlar gökyüzüne bakmayı çoktan unutmuştu. Dev binaların camlarına yansıyan sadece kendi telaşlı yüzleriydi. Ali Bey de her sabah aynı saatte evden çıkar, aynı otobüse biner, aynı gri binadaki masasına otururdu. Ta ki bir sabah otobüs durağının hemen yanındaki beton çatlağından inatla boy veren cılız ama parlak sarı renkteki karahindibayı görene kadar... Ali Bey duraksadı, saatine baktı. Otobüs durakta durdu ama Ali Bey ilk defa o sabah otobüse binmedi. Eğilip o küçük çiçeğe uzun uzun gülümsedi."],
    maddeler=[
        Q(M("a", "Ali Bey'in her gün bindiği otobüse binmek yerine beton çatlağından çıkan karahindibayla ilgilenmesi, onun iç dünyasında ve hayata bakış açısında nasıl bir değişime işaret etmektedir? Cevabınızı metinden kanıtlarla destekleyiniz.",
            "Ali Bey'in içindeki telaş gitmiş, yerine huzur ve sevinç gelmiştir. Artık küçük güzellikleri fark ediyor, onlara değer veriyor. Kanıt: Saatine baktığı hâlde otobüse binmedi, çiçeğe uzun uzun gülümsedi.",
            [A("İç dünyası: telaş yerine huzur, sevinç", "huzur", "sevin", "mutlu", "dingin", "sakin", "rahatla", "telaşı"), A("Bakışı: küçük güzelliklere değer verme", "fark ed", "fark et", "değer", "önem ver", "güzellik", "uyan"), A("Kanıt: davranışı", "binmedi", "gülümse")], "gizli"),
          ["nasıl bir değişime", "kanıtlarla destekleyiniz"], N3A, "Eskiden telaşlıydı, artık huzurlu ve küçük güzellikleri fark ediyor. Kanıt: Otobüse binmedi, çiçeğe gülümsedi.",
          ("Otobüse binmedi, çiçeğe baktı.", "Ali Bey işten atıldığı için üzgündür.", "Olayı anlatmak yetmez: Ali Bey'in içinde ne değişti?", "Hem değişim (huzur, fark etme) hem kanıt (binmedi, gülümsedi) var. (MEB çözümü)"),
          P("İç dünyası: Eskiden telaşlıydı, artık", "huzurlu ve mutlu", ["kızgın", "korkak"], ["huzur", "mutlu", "sevin", "sakin"]),
          P("Hayata bakışı: Artık küçük", "güzellikleri fark ediyor", ["paraları sayıyor", "hataları arıyor"], ["güzellik", "fark ed"]),
          P("Kanıt: Ali Bey", "otobüse binmedi, çiçeğe gülümsedi", ["evden çıktı", "masasına oturdu"], ["binmedi", "gülümse"])),
        Q(M("b", "Metinde betimlenen büyük şehir ile karahindibanın temsil ettiği özellikleri karşılaştırarak metnin ana fikrini yazınız.",
            "Büyük şehir telaşı ve hep aynı geçen günleri temsil eder. Karahindiba ise zorluklara rağmen yaşama tutunmayı temsil eder. Ana fikir: Telaş içinde bile küçük ve doğal güzellikleri fark etmeliyiz.",
            [A("Büyük şehir: telaş, tekdüzelik", "telaş", "tekdüze", "hızlı", "rutin", "hep aynı", "yabancılaş"), A("Karahindiba: yaşama tutunma, umut", "tutun", "umut", "yaşama", "direnç", "dayan", "doğallı", "zorluk"), A("Ana fikir cümlesi", "fark etmeli", "fark edebil", "meliyiz", "malıyız", "melidir", "gerekir", "özgür")], "anafikir"),
          ["karşılaştırarak", "ana fikrini yazınız"], N3B, "Şehir telaşı, karahindiba yaşama tutunmayı temsil eder. Ana fikir: Küçük güzellikleri fark etmeliyiz.",
          ("Şehir büyük, karahindiba küçüktür.", "Ana fikir: Otobüse geç kalmamalıyız.", "Ana fikir yazarın verdiği derstir: “… -meliyiz.”", "Şehrin ve çiçeğin neyi temsil ettiği, sonra ana fikir cümlesi var. (MEB çözümü)"),
          P("Büyük şehir neyi temsil eder?", "telaşı ve hep aynı geçen günleri", ["tatili", "denizi"], ["telaş", "tekdüze", "aynı", "hız"]),
          P("Karahindiba neyi temsil eder?", "yaşama tutunmayı, umudu", ["yorgunluğu", "trafiği"], ["tutun", "umu", "yaşa"]),
          P("Ana fikir: Küçük güzellikleri", "fark etmeliyiz", ["koparıyoruz", "satıyoruz"], ["meliyiz", "malıyız", "melidir"]))],
    ikizler=[{"metin": ["Zeynep akşam yemeklerinde hep telefonuna bakardı. Annesi bir şey sorunca “Hı hı” der, başını bile kaldırmazdı. Bir akşam elektrikler kesildi. Dedesi bir mum yaktı ve çocukken yaşadığı komik bir olayı anlatmaya başladı. Herkes gülüyordu. Zeynep de elini çenesine dayamış, dedesini dinliyordu. Işıklar geri geldi. Telefonu masada titredi ama Zeynep ona uzanmadı. “Sonra ne oldu dede?” dedi."],
        "maddeler": [
            Q(M("a", "Zeynep'in ışıklar gelince telefonuna uzanmaması, onda nasıl bir değişime işaret etmektedir? Cevabınızı metinden kanıtlarla destekleyiniz.",
                "Zeynep eskiden ailesiyle ilgilenmiyordu. Artık onlarla konuşmaktan mutlu oluyor, sohbete değer veriyor. Kanıt: Telefonuna uzanmadı, “Sonra ne oldu dede?” diye sordu.",
                [A("Duygusu: mutlu, ilgili", "mutlu", "ilgi", "sevin", "merak", "keyif", "hoşuna"), A("Bakışı: aileye, sohbete değer verme", "değer", "önem", "sohbet", "ailesi", "fark et", "fark ed"), A("Kanıt: davranışı", "uzanmadı", "sonra ne oldu", "sordu", "almadı")], "gizli"),
              ["nasıl bir değişime", "kanıtlarla destekleyiniz"], N3A, "Eskiden dinlemiyordu, artık sohbete değer veriyor, mutlu. Kanıt: Telefona uzanmadı, dedesine soru sordu.", None,
              P("Duygusu: Artık", "mutlu ve ilgili", ["kızgın", "uykulu"], ["mutlu", "ilgi", "sevin"]),
              P("Bakışı: Artık", "ailesiyle sohbete değer veriyor", ["mumları topluyor", "erken yatıyor"], ["değer", "önem", "sohbet"]),
              P("Kanıt: Zeynep", "telefonuna uzanmadı", ["yemek yedi", "başını eğdi"], ["uzanmadı", "sordu", "almadı"])),
            Q(M("b", "Metindeki telefon ile mum ışığındaki sohbeti karşılaştırarak metnin ana fikrini yazınız.",
                "Telefon insanları birbirinden uzaklaştırır. Mum ışığındaki sohbet ise aileyi yakınlaştırır. Ana fikir: Sevdiklerimize zaman ayırmalıyız.",
                [A("Telefon: uzaklaştırır", "uzaklaş", "ayır", "yalnız", "kopar", "ilgisiz"), A("Sohbet: yakınlaştırır", "yakınlaş", "birleştir", "bir araya", "mutlu", "paylaş"), A("Ana fikir cümlesi", "malıyız", "meliyiz", "melidir", "malıdır", "gerekir")], "anafikir"),
              ["karşılaştırarak", "ana fikrini yazınız"], N3B, "Telefon uzaklaştırır, sohbet yakınlaştırır. Ana fikir: Ailemize zaman ayırmalıyız.", None,
              P("Telefon insanları", "birbirinden uzaklaştırır", ["doyurur", "ısıtır"], ["uzaklaş", "ayır"]),
              P("Sohbet ise aileyi", "yakınlaştırır", ["uyutur", "yorar"], ["yakınlaş", "bir araya", "birleştir"]),
              P("Ana fikir: Sevdiklerimize", "zaman ayırmalıyız", ["mum alıyoruz", "telefon alıyoruz"], ["malıyız", "meliyiz"]))]}])

N4 = "İki satır → “Tahminim: … demek.” + “İpucum: Metinde … yazıyor.”"
def KEL(harf, k, cevap, tah, ip, kisa, eksik, yanlis, ipucu, acik, p1, p2, puan=None, tek=False):
    m = M(harf, f"{k}: Anlamını tahmin ediniz ve metinden yararlandığınız ipucunu yazınız.", cevap, [A("Tahmin", tah), A("Metindeki ipucu", ip)], "tahmin", puan)
    if puan is not None: return m
    return Q(m, ["Anlamını tahmin ediniz", "ipucunu yazınız"], N4, kisa, None if tek else (eksik, yanlis, ipucu, acik), P("Tahminim:", *p1), P("Metindeki ipucum:", *p2))
Y.meb(id="m4", no=4, kazanim=KT, oncelik=3, alt=["silüeti", "cılız", "doğaçlama"],
    metin=["Ay Nereye Gitti?",
           "Gölge oyunu başlamak üzereydi. Tuğçe, ışıkla perde arasına kartondan yaptığı tilkiyi yerleştirdi. Perdede tilkinin silüeti belirdi. Seyirciler onun sivri kulaklarını ve uzun kuyruğunu seçebiliyor ancak gözlerini ve ağzını göremiyordu.",
           "Tuğçe'nin ilk sözü, “Bu gece ay ne kadar parlak!” olacaktı. Sesi öyle cılız çıktı ki ön sıradaki öğrenciler bile ne dediğini duyamadı. Tuğçe derin bir nefes alıp sözünü daha yüksek sesle tekrarladı. Tam o sırada Alper'in tuttuğu kartondan yapılmış ay, çubuğundan ayrılıp yere düştü. Perdede tilkinin gölgesi kaldı.",
           "Tuğçe bir an durdu, doğaçlama konuşmaya başladı. “Ay nereye gitti? Yoksa bulutlar onu sakladı mı?” dedi. Bu sözler oyunun metninde yoktu. Alper, Tuğçe'nin ne yapmak istediğini anlayınca masadaki karton bulutu perdenin arkasına tuttu. Oyun böyle devam etti."],
    maddeler=[
        KEL("a", "silüet", "Tahminim: Bir şeyin yalnız dış çizgileriyle görünen gölgesi. İpucum: Seyirciler tilkinin kulaklarını ve kuyruğunu görüyor ama gözlerini ve ağzını göremiyor.",
            ["gölge", "karaltı", "dış çizgi", "dış hat", "kenar", "görüntü"], ["kulak", "kuyru", "göz", "ağz", "gölgesi kal"], "Tahminim: gölgesi, dış çizgileri. İpucum: Kulaklarını görüyorlar, gözlerini göremiyorlar.",
            "Gölge demek.", "Tilkinin adı demek.", "Soru iki satır istiyor: tahmin ve ipucu.", "Tahmin de ipucu da yazılmış. MEB “gölge, karaltı” cevabını kabul ediyor. (MEB çözümü)",
            ("gölge gibi, yalnız dış çizgileri görünen şekil", ["tilkinin sesi", "oyunun adı"], ["gölge", "karaltı", "dış"]), ("Kulakları görünüyor, gözleri görünmüyor.", ["Oyun başlamak üzere.", "Tuğçe derin nefes aldı."], ["kulak", "kuyru", "göz"])),
        KEL("b", "cılız", "Tahminim: Zayıf, güçsüz, zor duyulan. İpucum: Ön sıradaki öğrenciler bile ne dediğini duyamadı.",
            ["zayıf", "güçsüz", "kısık", "zor duy", "az duy", "hafif", "alçak ses", "belli belirsiz", "sessiz", "az çık", "^ince"], ["ön sıra", "duyama", "yüksek sesle tekrar"], "Tahminim: kısık, zayıf. İpucum: Ön sıradakiler bile duyamadı.",
            "Kısık demek.", "Çok yüksek demek.", "Ön sıradakiler sesi duyabildi mi?", "Ses duyulmadıysa kısık ve zayıftır. İpucu da metinden. (MEB çözümü)",
            ("kısık, zayıf", ["çok yüksek", "neşeli"], ["kısık", "zayıf", "güçsüz", "zor duy"]), ("Ön sıradakiler bile duyamadı.", ["Ay parlaktı.", "Tilki kartondandı."], ["ön sıra", "duyama"])),
        KEL("c", "doğaçlama", "Tahminim: Hazırlıksız, o anda aklına geldiği gibi. İpucum: Bu sözler oyunun metninde yoktu.",
            ["hazırlıksız", "o anda", "o an", "aklına gel", "içinden gel", "içine doğ", "uydur", "hazırlanmadan", "ezbersiz", "ezberlemeden", "ezbere değil"], ["metninde yok", "metinde yok", "yere düş"], "Tahminim: o anda aklına geldiği gibi. İpucum: Sözler oyunun metninde yoktu.",
            "Hazırlıksız demek.", "Ezberleyerek demek.", "Ay düşünce Tuğçe ne yaptı? Sözleri nereden buldu?", "Sözler metinde yoksa Tuğçe onları o anda bulmuştur. (MEB çözümü)",
            ("hazırlıksız, o anda aklına geldiği gibi", ["yüksek sesle", "çok yavaş"], ["hazırlıksız", "o an", "aklına gel"]), ("Sözler oyunun metninde yoktu.", ["Alper bulutu tuttu.", "Perde kapandı."], ["metninde yok", "metinde yok", "yere düş"]))],
    ikizler=[{"alt": ["bitkin", "tedirgin"], "metin": ["Kardeşim üst kata üçüncü koliyi de taşıyınca bitkin düştü. Dizleri titriyor, zorla nefes alıyordu. Bir bardak su içip hemen koltuğa uzandı.",
                        "Annem ise yeni okulumuzun ilk gününü düşünüyordu. O gün çok tedirgin görünüyordu. Ellerini ovuşturuyor, ikide bir saate bakıyordu."],
        "maddeler": [
            KEL("a", "bitkin", "Tahminim: Çok yorgun. İpucum: Dizleri titriyor, zorla nefes alıyordu.", ["yorgun", "yorul", "güçsüz", "hâlsiz", "gücü kalma"], ["titri", "nefes", "koltuğa"], "Tahminim: çok yorgun. İpucum: Dizleri titriyordu.",
                "", "", "", "", ("çok yorgun, gücü kalmamış", ["çok neşeli", "aç"], ["yorgun", "gücü", "hâlsiz"]), ("Dizleri titriyor, zorla nefes alıyordu.", ["Annem saate baktı.", "Yeni okulumuz var."], ["titri", "nefes", "koltuğa"]), tek=True),
            KEL("b", "tedirgin", "Tahminim: Huzursuz, endişeli. İpucum: Ellerini ovuşturuyor, ikide bir saate bakıyordu.", ["huzursuz", "endişe", "kaygı", "merak", "heyecan", "gergin", "rahat değil", "stres", "kork", "telaş"], ["ovuştur", "saate bak"], "Tahminim: endişeli. İpucum: Ellerini ovuşturuyordu.",
                "", "", "", "", ("huzursuz, endişeli", ["çok sakin", "uykulu"], ["huzursuz", "endişe", "kaygı"]), ("Ellerini ovuşturuyor, saate bakıyordu.", ["Kardeşim su içti.", "Koliler ağırdı."], ["ovuştur", "saate"]), tek=True)]}])

N5A = "Sanat + mısra → insan gibi davranıyorsa kişileştirme, “gibi/sanki” ya da benzetilen varsa benzetme."
N5B = "Hazır cümle → “Kişileştirme insan özelliği verir. Benzetme gözümüzde canlandırır. Böylece anlatım daha etkili olur.”"
def SANAT(kis, ben): return [A("Kişileştirme", "kişileştir"), A("Kişileştirme mısrası", kis), A("Benzetme", "benzetme", "teşbih"), A("Benzetme mısrası", ben)]
KATKI5 = [A("Kişileştirme: insan özelliği, hareket", "insan", "hareket kat", "canlıymış"), A("Benzetme: gözümüzde canlanır", "gözümüz", "gözünde", "canlandır", "hayal"), A("Anlatım: daha etkili, güzel", "etkili", "güzel", "duygu", "güçlü", "tekdüze")]
Y.meb(id="m5", no=5, kazanim=KS, oncelik=2,
    metin=["Ahmet Muhip Dıranas, “Şehrin Üstünden Geçen Bulutlar” şiirinde bulutlara bakar ve onlarla gitmek ister. Şiirden dört mısra:",
           "1) “Onların hevesine uyaraktan”", "2) “Yer alsaydık şu bulut kervanında”", "3) “Uzansaydık yağarak iplik iplik”", "4) “Tohumları susamış tarlalara”",
           "(Şiirin tamamı MEB'in hazırlık dosyasında, 4. sayfada. 1. mısradaki “onlar” bulutlardır.)"],
    maddeler=[
        Q(M("a", "Şiirde kullanılan iki farklı söz sanatını belirleyerek bu söz sanatlarının kullanıldığı mısraları yazınız.",
            "Kişileştirme: “Onların hevesine uyaraktan” (bulutlar insan gibi heves duyuyor). Benzetme: “Yer alsaydık şu bulut kervanında” (bulutlar kervana benzetilmiş).", SANAT(["heves", "susamış", "koşan", "kervan"], ["kervan", "iplik", "sanki", "akıyoruz"]), "bulyaz"),
          ["iki farklı söz sanatını", "mısraları yazınız"], N5A, "Kişileştirme: “Onların hevesine uyaraktan”. Benzetme: “Yer alsaydık şu bulut kervanında”.",
          ("Benzetme: “bulut kervanı” ve “iplik iplik”.", "Abartma: “Tohumları susamış”. Konuşturma: “iplik iplik”.", "Soru iki FARKLI sanat istiyor.", "Heves duymak insana özgüdür: kişileştirme. Bulutlar kervana benzetilmiş: benzetme. (MEB çözümü)"),
          P("Bulutlar insan gibi istek duyuyor. Sanatın adı:", "kişileştirme", ["abartma", "benzetme"], ["kişileştir"]),
          P("Onun mısrası:", "“Onların hevesine uyaraktan”", ["“iplik iplik”", "“yağarak”"], ["heves", "susamış"]),
          P("Bulutlar yola çıkmış bir kafile gibi. Sanatın adı:", "benzetme", ["abartma", "konuşturma"], ["benzetme"]),
          P("Bunun mısrası:", "“Yer alsaydık şu bulut kervanında”", ["“Onların hevesine”", "“susamış tarlalara”"], ["kervan", "iplik"])),
        Q(M("b", "Belirlediğiniz söz sanatları, şiirin anlatımına nasıl katkı sağlamaktadır? Gerekçelendirerek açıklayınız.",
            "Kişileştirme bulutlara insan özelliği verir ve şiire hareket katar. Benzetme, bulutların gökyüzündeki yolculuğunu gözümüzde canlandırır. Böylece şiirin anlatımı daha etkili olur.", KATKI5, "tamamlar"),
          ["nasıl katkı sağlamaktadır"], N5B, "Kişileştirme bulutlara insan özelliği verir. Benzetme onları gözümüzde canlandırır. Böylece anlatım daha etkili olur.",
          ("Şiiri güzelleştirir.", "Şiiri kısaltır ve kafiye yapar.", "“Gerekçelendirerek” diyor: her sanat ne yapıyor?", "İki sanatın ne yaptığı ve sonucu yazılmış. (MEB çözümü)"),
          P("Kişileştirme bulutlara", "insan özelliği verir", ["renk verir", "isim verir"], ["insan"]),
          P("Benzetme onların yolculuğunu", "gözümüzde canlandırır", ["durdurur", "bitirir"], ["gözümüz", "canlan", "hayal"]),
          P("Böylece şiirin anlatımı daha", "etkili olur", ["sessiz olur", "kısa olur"], ["etkili", "güzel"]))],
    ikizler=[{"metin": ["Rüzgâr kapımı çaldı bu sabah,", "Yapraklar fısıldaştı dallarda.", "Altın bir tepsi gibi güneş", "Yükseldi yavaşça dağlarda."],
        "maddeler": [
            Q(M("a", "Dörtlükte kullanılan iki farklı söz sanatını belirleyerek bu söz sanatlarının kullanıldığı mısraları yazınız.",
                "Kişileştirme: “Rüzgâr kapımı çaldı bu sabah” (kapı çalmak insana özgüdür). Benzetme: “Altın bir tepsi gibi güneş” (güneş tepsiye benzetilmiş).", SANAT(["kapımı çal", "fısılda"], ["tepsi"]), "bulyaz"),
              ["iki farklı söz sanatını", "mısraları yazınız"], N5A, "Kişileştirme: “Rüzgâr kapımı çaldı”. Benzetme: “Altın bir tepsi gibi güneş”.", None,
              P("Rüzgâr insan gibi davranıyor. Sanatın adı:", "kişileştirme", ["abartma", "benzetme"], ["kişileştir"]), P("Onun mısrası:", "“Rüzgâr kapımı çaldı bu sabah”", ["“Yükseldi yavaşça”", "“bir tepsi gibi”"], ["kapımı çal", "fısılda"]),
              P("Mısrada “gibi” var. Sanatın adı:", "benzetme", ["abartma", "konuşturma"], ["benzetme"]), P("Bunun mısrası:", "“Altın bir tepsi gibi güneş”", ["“Rüzgâr kapımı çaldı”", "“Yükseldi yavaşça”"], ["tepsi"])),
            Q(M("b", "Belirlediğiniz söz sanatları, dörtlüğün anlatımına nasıl katkı sağlamaktadır? Gerekçelendirerek açıklayınız.",
                "Kişileştirme rüzgâra insan özelliği verir ve dörtlüğe hareket katar. Benzetme güneşi gözümüzde canlandırır. Böylece anlatım daha etkili olur.", KATKI5, "tamamlar"),
              ["nasıl katkı sağlamaktadır"], N5B, "Kişileştirme rüzgâra insan özelliği verir. Benzetme güneşi gözümüzde canlandırır. Böylece anlatım daha etkili olur.", None,
              P("Kişileştirme rüzgâra", "insan özelliği verir", ["renk verir", "isim verir"], ["insan"]), P("Benzetme güneşi", "gözümüzde canlandırır", ["söndürür", "saklar"], ["gözümüz", "canlan", "hayal"]),
              P("Böylece anlatım daha", "etkili olur", ["sessiz olur", "kısa olur"], ["etkili", "güzel"]))]}])

N6A = "Teknik + ifade → büyük sayı: toplumsal kanıt · uzman/kurum: otorite · az kaldı: kıtlık."
N6B = "Hazır cümle → “Birbirini tamamlar. Biri merak, öbürü güven uyandırır. Böylece okur ikna olur.”"
KATKI6 = [A("İlişkisi: birbirini tamamlar", TAM), A("Okurda ne uyandırır: merak, güven", "güven", "merak", "ilgi", "acele", "kaçırma"), A("Amaca katkısı: ikna", "ikna", "kullanmak", "özendir", "tanıt", "denemek", "katılmak", "deneme isteği", "istek", "bilgilendir")]
Y.meb(id="m6", no=6, kazanim=KI, oncelik=2,
    metin=["Millî Eğitim Bakanlığının “Eğitimde Yapay Zekâ Politika Belgesi ve Eylem Planı (2025-2029)” kapsamında öğrencilerin yanı sıra öğretmenler, veliler, gençler ve yaşam boyu öğrenmeye devam eden tüm bireylere yönelik tasarlanan Yabancı Dil Öğrenme Platformu (DİLİM), 16 Haziran'da erişime açıldı.",
           "Yabancı dil öğrenme süreçlerini dijital teknolojilerle desteklemek amacıyla geliştirilen “DİLİM”; kullanıcıların konuşma, yazma, okuma ve dinleme becerilerini geliştirmesine katkı sağlıyor.",
           "Yapay zekâ destekli değerlendirme mekanizmalarıyla kullanıcılara kişiselleştirilmiş geri bildirimler sunan platformda, bireylerin eksiklerini fark ederek kendi öğrenme hızlarına uygun şekilde ilerlemeleri amaçlanıyor.",
           "Kullanıma sunulduğu tarihten bu yana 453 bin 222 kullanıcıya ulaşan platformda, 9 milyon 909 bin 174 işlem gerçekleştirildi.", "(...)",
           "Ayrıca öğretim programlarıyla uyumlu soru havuzunun oluşturulması ve platformdaki yapay zekâ asistanının yeteneklerinin geliştirilmesi de Bakanlığın 2027 yılı hedefleri arasında yer alıyor.",
           "(meb.gov.tr, 23.12.2026)"],
    maddeler=[
        Q(M("a", "Metinde kullanılan iki ikna etme tekniğini belirleyerek bu tekniklerin kullanıldığı bölümleri yazınız.",
            "Toplumsal kanıt: “453 bin 222 kullanıcıya ulaşan platformda, 9 milyon 909 bin 174 işlem gerçekleştirildi.” Otorite: “Millî Eğitim Bakanlığının … kapsamında” (yetkili bir kurumun çalışması).",
            [A("Toplumsal kanıt", "toplumsal kanıt"), A("İfadesi: çok sayıda kullanıcı", "453", "9 milyon", "kullanıcıya ulaş"), A("Otorite", "otorite"), A("İfadesi: Bakanlık", "bakanlı")], "bulyaz"),
          ["iki ikna etme tekniğini", "bölümleri yazınız"], N6A, "Toplumsal kanıt: “453 bin 222 kullanıcıya ulaşan”. Otorite: “Millî Eğitim Bakanlığının … kapsamında”.",
          ("Toplumsal kanıt ve otorite.", "Kıtlık: “16 Haziran'da açıldı”. Sevgi: “kişiselleştirilmiş”.", "Tekniğin yanına metindeki ifadeyi de yaz. 16 Haziran bir süre sınırı mı?", "Sayılar çok kişinin kullandığını gösterir; Bakanlık yetkili kurumdur. MEB “kıtlık” cevabını kabul etmiyor: 16 Haziran açılış tarihi. (MEB çözümü)"),
          P("Çok kişinin kullandığı söyleniyor. Tekniğin adı:", "toplumsal kanıt", ["kıtlık", "sevgi"], ["toplumsal kanıt"]), P("Metindeki sayı:", "“453 bin 222 kullanıcıya ulaşan”", ["“16 Haziran'da”", "“2025-2029”"], ["453", "9 milyon"]),
          P("Yetkili bir kurumun çalışması. Tekniğin adı:", "otorite", ["karşıtlık", "uzlaşma"], ["otorite"]), P("Metindeki kurum:", "“Millî Eğitim Bakanlığının … kapsamında”", ["“soru havuzu”", "“kullanıcılar”"], ["bakanlı"])),
        Q(M("b", "Belirlediğiniz ikna etme tekniklerinin birbiriyle ilişkisini ve metnin amacına katkısını açıklayınız.",
            "Metin, okuru platformu kullanmaya özendirir. Toplumsal kanıt okurda merak, otorite ise güven uyandırır. Merak ve güven birbirini tamamlar. Böylece okur platformu kullanmak ister.", KATKI6, "tamamlar"),
          ["birbiriyle ilişkisini", "amacına katkısını"], N6B, "Birbirini tamamlarlar. Biri merak, öbürü güven uyandırır. Böylece okur platformu kullanmak ister.",
          ("Birbirini tamamlarlar.", "Okuru korkutur ve metni uzatır.", "İki şey yaz: ilişkisi ve amaca katkısı.", "Tamamlar + merak ve güven + kullanmak ister. (MEB çözümü)"),
          P("İlişkisi: Bu iki teknik birbirini", "tamamlar", ["bozar", "siler"], TAM), P("Toplumsal kanıt ve otorite okurda ne uyandırır?", "merak ve güven", ["korku ve kaygı", "uyku"], ["güven"]),
          P("Böylece okur platformu", "kullanmak ister", ["kapatır", "unutur"], ["kullan", "dene"]))],
    ikizler=[{"metin": ["“Her Gün 20 Sayfa” etkinliğimiz başladı! Okulumuzdaki 640 öğrencinin 512'si etkinliğe katıldı bile.", "Çocuk gelişimi uzmanı Dr. Aylin Demir, “Her gün düzenli okumak kelime hazinesini geliştirir.” diyor.", "Sen de okuma günlüğünü al, aramıza katıl. Günlüklerden yalnız 40 tane kaldı!"],
        "maddeler": [
            Q(M("a", "Metinde kullanılan iki ikna etme tekniğini belirleyerek bu tekniklerin kullanıldığı bölümleri yazınız.",
                "Toplumsal kanıt: “640 öğrencinin 512'si etkinliğe katıldı bile.” Otorite: “Çocuk gelişimi uzmanı Dr. Aylin Demir …” (Kıtlık da olur: “yalnız 40 tane kaldı”.)",
                [A("1. tekniğin adı", "toplumsal kanıt", "otorite", "kıtlık"), SIRA("2. tekniğin adı", ["toplumsal kanıt", "otorite", "kıtlık"], ["toplumsal kanıt", "otorite", "kıtlık"]), A("1. ifade", "512", "uzman", "aylin", "40 tane"), SIRA("2. ifade", ["512", "uzman", "aylin", "40 tane"], ["512", "uzman", "aylin", "40 tane"])], "bulyaz"),
              ["iki ikna etme tekniğini", "bölümleri yazınız"], N6A, "Toplumsal kanıt: “640 öğrencinin 512'si etkinliğe katıldı bile”. Otorite: “uzmanı Dr. Aylin Demir”.", None,
              P("Çok kişinin katıldığı söyleniyor. Tekniğin adı:", "toplumsal kanıt", ["tutarlılık", "sevgi"], ["toplumsal kanıt"]), P("Metindeki sayı:", "“640 öğrencinin 512'si etkinliğe katıldı bile”", ["“20 Sayfa”", "“her gün”"], ["512"]),
              P("İşi bilen biri konuşuyor. Tekniğin adı:", "otorite", ["karşıtlık", "uzlaşma"], ["otorite"]), P("Metindeki kişi:", "“Çocuk gelişimi uzmanı Dr. Aylin Demir”", ["“öğrenciler”", "“okulumuz”"], ["uzman", "aylin"])),
            Q(M("b", "Belirlediğiniz ikna etme tekniklerinin birbiriyle ilişkisini ve metnin amacına katkısını açıklayınız.",
                "Teknikler birbirini tamamlar. Toplumsal kanıt merak, otorite güven uyandırır. Böylece okur etkinliğe katılmak ister.", KATKI6, "tamamlar"),
              ["birbiriyle ilişkisini", "amacına katkısını"], N6B, "Birbirini tamamlarlar. Biri merak, öbürü güven uyandırır. Böylece okur katılmak ister.", None,
              P("İlişkisi: Bu iki teknik birbirini", "tamamlar", ["bozar", "siler"], TAM), P("Toplumsal kanıt ve otorite okurda ne uyandırır?", "merak ve güven", ["korku ve kaygı", "uyku"], ["güven"]),
              P("Böylece okur etkinliğe", "katılmak ister", ["kızar", "uyur"], ["katıl"]))]}])

N7A = "Araç + neden → “E-posta; çünkü hızlı ve yazılı ulaşır.”"
N7B = "4 parça → Hitap · Sorun ve duygum · İsteğim · Bitiş ve adım."
Y.meb(id="m7", no=7, kazanim=KY, oncelik=3,
    metin=["Okulunuzun kütüphanesi öğle aralarında kapalıdır. Kitap okumayı sevdiğiniz için bu durumdan rahatsızlık duyuyor ve kütüphanenin öğle aralarında da açık olmasını istiyorsunuz. İsteğinizi okul müdürüne yazılı olarak iletmeye karar veriyorsunuz.",
           "• Dilekçe   • E-posta   • Sosyal medya mesajı"],
    maddeler=[
        Q(M("a", "İsteğinizi iletmek için aşağıdaki yazışma araçlarından birini seçiniz ve seçiminizin nedenini yazınız.",
            "E-posta. Çünkü isteğimi okul müdürüne hızlı, yazılı ve resmî biçimde ulaştırır.", [A("Seçim", SEC), A("Neden", NEDEN)], "arac"),
          ["birini seçiniz", "nedenini yazınız"], N7A, "E-posta; çünkü isteğimi hızlı ve yazılı ulaştırır.",
          ("E-posta, çünkü kolay.", "Telefon, çünkü konuşmak daha iyi.", "MEB “kolay olduğu için” cevabını yeterli bulmuyor. Araç üç seçenekten biri olmalı.", "Seçim ve açık bir neden var. Üç araç da kabul edilir; biz hep e-postayı seçelim. (MEB çözümü)"),
          P("Seçimim:", "e-posta", ["telefon", "mektup zarfı"], SEC), P("Çünkü isteğimi müdüre", "hızlı ve yazılı ulaştırır", ["unutturur", "saklar"], ["hızlı", "yazılı", "resmî"])),
        Q(M("b", "Seçtiğiniz araca uygun, 3-4 cümlelik bir metin yazınız. Metninizde duygu ve düşünceleriniz ile isteğinizin gerekçesine yer veriniz. Araca uygun selam, hitap ve bitiş ifadeleri kullanınız.",
            "Sayın Müdürüm, merhaba. Kitap okumayı çok seviyorum ve öğle aralarını kitap okuyarak değerlendirmek istiyorum. Okul kütüphanemiz öğle aralarında kapalı olduğu için üzülüyorum. Kütüphanemizin öğle aralarında da açık olmasını istiyorum. Saygılarımla. Elif Yılmaz, 7/A",
            [A("Hitap", "sayın müdür", "müdürüm", "müdürlüğüne"), A("Duygu ve gerekçe", "seviyorum", "üzül", "çünkü", "okuyam", "değerlendirmek"), A("İstek: kütüphane açık olsun", "açık olmas", "açık olsun", "açık kal", "açılmas", "açılsın", "açabil", "açar mı", "açmanız"), A("Bitiş", BITIS)], "eposta"),
          ["isteğinizin gerekçesine", "selam, hitap ve bitiş"], N7B, "Sayın Müdürüm, merhaba. Kitap okumayı çok seviyorum. Kütüphane kapalı olunca üzülüyorum. Öğle aralarında da açık olmasını istiyorum. Saygılarımla. Elif, 7/A",
          ("Kütüphane öğle aralarında açılsın.", "Slm müdürüm 😀 kütüphane niye kapalı, açın artık!", "Hitap, duygu ve gerekçe, istek, bitiş: dördü de var mı?", "Dört parça da var, dil saygılı. Emoji ve kısaltma yok. (MEB çözümü)"),
          P("Hitap:", "Sayın Müdürüm, merhaba.", ["Selam kanka,", "Canım arkadaşım,"], ["müdür"]), P("Duygum: Kitap okumayı", "çok seviyorum", ["bilmiyorum", "bıraktım"], ["sev"]),
          P("Sorun: Kütüphane kapalı olunca", "üzülüyorum", ["uyuyorum", "gülüyorum"], ["üzül", "okuyam"]), P("İsteğim: Kütüphanenin", "öğle aralarında da açık olmasını istiyorum", ["boyanmasını istiyorum", "taşınmasını istiyorum"], ["öğle ara", "açık"]),
          P("Bitiş ve adım:", "Saygılarımla. Elif Yılmaz, 7/A", ["Hadi görüşürüz.", "Bay bay!"], ["saygı", "teşekkür"]))],
    ikizler=[{"metin": ["Okulunuzun bahçesinde bisiklet park yeri yoktur. Okula bisikletle gelmek istiyor ama bisikletinizi bırakacak güvenli bir yer bulamıyorsunuz. İsteğinizi okul müdürüne yazılı olarak iletmeye karar veriyorsunuz.", "• Dilekçe   • E-posta   • Sosyal medya mesajı"],
        "maddeler": [
            Q(M("a", "İsteğinizi iletmek için aşağıdaki yazışma araçlarından birini seçiniz ve seçiminizin nedenini yazınız.", "E-posta. Çünkü isteğimi okul müdürüne hızlı ve yazılı ulaştırır.", [A("Seçim", SEC), A("Neden", NEDEN)], "arac"),
              ["birini seçiniz", "nedenini yazınız"], N7A, "E-posta; çünkü isteğimi hızlı ve yazılı ulaştırır.", None,
              P("Seçimim:", "e-posta", ["telefon", "mektup zarfı"], SEC), P("Çünkü isteğimi müdüre", "hızlı ve yazılı ulaştırır", ["unutturur", "saklar"], ["hızlı", "yazılı", "resmî"])),
            Q(M("b", "Seçtiğiniz araca uygun, 3-4 cümlelik bir metin yazınız. Metninizde duygu ve düşünceleriniz ile isteğinizin gerekçesine yer veriniz. Araca uygun selam, hitap ve bitiş ifadeleri kullanınız.",
                "Sayın Müdürüm, merhaba. Bisiklete binmeyi çok seviyorum ve okula bisikletle gelmek istiyorum. Okulumuzda park yeri olmadığı için gelemiyorum, buna üzülüyorum. Bahçemize bisiklet park yeri yapılmasını istiyorum. Saygılarımla. Elif Yılmaz, 7/A",
                [A("Hitap", "sayın müdür", "müdürüm", "müdürlüğüne"), A("Duygu ve gerekçe", "seviyorum", "üzül", "çünkü", "gelemi", "çalın"), A("İstek: park yeri", "park yeri yap", "park yeri aç", "park yeri iste", "park yeri kur", "park yeri olmas", "park yeri koy"), A("Bitiş", BITIS)], "eposta"),
              ["isteğinizin gerekçesine", "selam, hitap ve bitiş"], N7B, "Sayın Müdürüm, merhaba. Bisiklete binmeyi çok seviyorum. Park yeri olmadığı için okula bisikletle gelemiyorum. Bahçemize bisiklet park yeri yapılmasını istiyorum. Saygılarımla. Elif, 7/A", None,
              P("Hitap:", "Sayın Müdürüm, merhaba.", ["Selam kanka,", "Canım arkadaşım,"], ["müdür"]), P("Duygum: Bisiklete binmeyi", "çok seviyorum", ["bilmiyorum", "bıraktım"], ["sev"]),
              P("Sorun: Okula bisikletle", "gelemiyorum", ["uçuyorum", "yüzüyorum"], ["gelemi", "üzül"]), P("İsteğim: Bahçemize", "bisiklet park yeri yapılmasını istiyorum", ["havuz yapılmasını istiyorum", "ağaç dikiyorum"], ["park yeri"]),
              P("Bitiş ve adım:", "Saygılarımla. Elif Yılmaz, 7/A", ["Hadi görüşürüz.", "Bay bay!"], ["saygı", "teşekkür"]))]}])

# =====================================================================
# HECE'NİN CEVABINI DÜZELT: 5 eksik + 2 yanılgı (yanılgılar Hatırla'daki sık hatalardan)
# =====================================================================
def KH(kazanim, tur, soru, kuark, dogruSik, yanlis1, yanlis2, ipucu, aciklama, once, ornek, sonra, k, havuz):
    Y.kuark(kazanim=kazanim, tur=tur, soru=soru, kuark=kuark, secenekler=[dogruSik, yanlis1, yanlis2], dogru=0, ipucu=ipucu, aciklama=aciklama,
            dogruCevap=f"{once} {ornek} {sonra}".replace(" .", ".").strip(), tamamla={"once": once, "ornek": ornek, "sonra": sonra, "k": k, "havuz": havuz})
TAMM, DOGRU_ = "Tam, eksik yok.", "Doğru, hata yok."
KH(KT, "eksik", "“Sesi öyle cılız çıktı ki ön sıradakiler bile duyamadı.” cümlesindeki “cılız” kelimesini tahmin ediniz, ipucunu yazınız.", "Tahminim: kısık.",
   "Eksik: metindeki ipucu yazılmamış.", "Yanlış: “cılız” yüksek demektir.", TAMM, "Soru kaç şey istiyor?", "Tahmin + ipucu: “Ön sıradakiler bile duyamadı.” (MEB soru 4)",
   "Tahminim: kısık. İpucum:", "ön sıradakiler bile duyamadı", ".", ["duyama", "ön sıra"], ["Tuğçe oyuncuydu", "oyun güzeldi"])
KH(KG, "eksik", "Düşünceyi geliştirme yollarının ilişkisini ve anlatıma katkısını açıklayınız.", "Birbirini tamamlarlar.",
   "Eksik: anlatıma katkısı yazılmamış.", "Yanlış: birbirini bozarlar.", TAMM, "Soruda “katkısını” kelimesi de var.", "İlişkisi: tamamlar. Katkısı: anlatım daha açık ve etkili olur. (MEB soru 1)",
   "Birbirini tamamlarlar. Böylece anlatım", "daha açık ve etkili olur", ".", ["etkili", "anlaşılır", "açık"], ["çok uzun olur", "karışık olur"])
KH(KI, "eksik", "“453 bin 222 kullanıcıya ulaşan platform” ifadesindeki ikna tekniğini ifadesiyle birlikte yazınız.", "Toplumsal kanıt.",
   "Eksik: metindeki ifade yazılmamış.", "Yanlış: bu kıtlıktır.", TAMM, "Tablonun iki sütunu vardı.", "Tekniğin adı + metindeki ifade. (MEB soru 6)",
   "Toplumsal kanıt:", "“453 bin 222 kullanıcıya ulaşan”", "", ["453"], ["“16 Haziran'da açıldı”", "“soru havuzu”"])
KH(KY, "eksik", "Okul müdürüne kütüphane için bir e-posta yazınız.", "Sayın Müdürüm, merhaba. Kütüphanenin öğle aralarında açık olmasını istiyorum, çünkü okumayı seviyorum.",
   "Eksik: bitiş ifadesi ve ad yok.", "Yanlış: müdüre “Sayın” denmez.", TAMM, "Yazı nasıl biter?", "Son satır: “Saygılarımla.” + ad ve sınıf. (MEB soru 7)",
   "Son satıra", "“Saygılarımla. Elif, 7/A”", "yazılır.", ["saygı"], ["“Görüşürüz”", "“Bay bay”"])
KH(KD, "eksik", "Ali Bey'in otobüse binmeyip çiçeğe gülümsemesi nasıl bir değişimi gösterir? Kanıtlayınız.", "Artık küçük güzellikleri fark ediyor.",
   "Eksik: metinden kanıt yok.", "Yanlış: işe geç kaldığını gösterir.", TAMM, "“Kanıtlayınız” ne istiyor?", "Kanıt, metindeki davranıştır. (MEB soru 3)",
   "Artık küçük güzellikleri fark ediyor. Kanıt:", "otobüse binmedi, çiçeğe gülümsedi", ".", ["binmedi", "gülümse"], ["masasına oturdu", "evden çıktı"])
KH(KG, "yanilgi", "“Bilim insanlarının araştırmaları, ışıkların azaltılması gerektiğini gösteriyor.” Bu cümlede tanık gösterme var mı?", "Var, çünkü bilim insanlarından söz ediyor.",
   "Yanlış: kişinin adı ve sözü yok.", "Yanlış: bu benzetmedir.", DOGRU_, "Tanık göstermede ne olmalıydı?", "Adı verilen bir kişi ve onun sözü gerekir. (MEB soru 1)",
   "Tanık gösterme yok, çünkü kişinin", "adı ve sözü verilmemiş", ".", ["adı", "sözü"], ["yaşı yazılmış", "resmi çizilmiş"])
KH(KI, "yanilgi", "“DİLİM, 16 Haziran'da erişime açıldı.” Bu cümlede kıtlık tekniği var mı?", "Var, çünkü tarih yazıyor.",
   "Yanlış: bu açılış tarihi; süre sınırı yok.", "Yanlış: bu sevgi tekniğidir.", DOGRU_, "Kıtlıkta “son gün, az kaldı” gibi bir söz olur.", "Kıtlık, azlığı ya da süre sınırını vurgular. (s. 99, MEB soru 6)",
   "Kıtlık yok, çünkü", "süre sınırı yok", ".", ["sınır"], ["sayı büyük", "herkes katılmış"])

# =====================================================================
# PROVA (1): kılavuzdaki gibi 7 soru, 100 puan (10 + 12 + 12 + 14 + 14 + 14 + 24; eşleştirme bizim tahminimiz). Metinler bizim.
# =====================================================================
Y.prova(id="p1", ad="Prova", sorular=[
    {"kazanim": KT, "puan": 10, "benzer": "m4", "alt": ["ıssızdı", "tereddüt"],
     "metin": ["Sokak o saatte ıssızdı. Ne bir araba geçiyor ne de bir ses duyuluyordu. Mert, komşusunun kapısının önünde tereddüt etti. Elini zile uzattı, geri çekti. Sonra bir daha uzattı."],
     "maddeler": [KEL("a", "ıssız", "Tahminim: Kimsenin olmadığı, sessiz. İpucum: Ne bir araba geçiyor ne de bir ses duyuluyordu.", ["kimse", "sessiz", "boş", "tenha", "terk edil"], ["araba geç", "ses duyul"], "", "", "", "", "", (), (), puan=5),
                  KEL("b", "tereddüt etmek", "Tahminim: Karar verememek, duraksamak. İpucum: Elini zile uzattı, geri çekti.", ["karar vere", "kararsız", "durakla", "duraksa", "emin olama", "çekin", "ikilem"], ["zile", "geri çek"], "", "", "", "", "", (), (), puan=5)]},
    {"kazanim": KA, "puan": 12, "benzer": "m2",
     "metin": ["Yunuslar karanlık sularda yollarını sesle bulur. Çıkardıkları sesler çevredeki cisimlere çarpar ve yankı olarak geri döner. Yunus, yankıyı dinleyerek balığın yerini ve uzaklığını anlar. Buna yankıyla yer bulma denir. Yunus bu sayede bulanık suda bile avlanabilir."],
     "maddeler": [M("a", "Metnin anahtar kelimelerinden dördünü yazınız.", "yunus, ses, yankı, yer bulma (balık, avlanma, su da olur)", DORT(["yunus", "^ses", "yankı", "yer bul", "^balı", "avlan", "uzaklık", "^su ", "^su,", "bulanık"]), "anahtar", puan=6),
                  M("b", "Yazdığınız anahtar kelimelerin metnin içeriğiyle ilişkisini açıklayınız.", "Metnin konusu yunusların sesle yer bulmasıdır. Ses ve yankı, yunusun balığı nasıl bulduğunu gösterir.",
                    [A("Metnin konusuyla bağı", "konu", "yer bulması", "yer bulma"), A("Kelimelerin ne gösterdiği", "göster", "anlat", "açıkla", "yarar"), SIRA("Yazdığın kelimeleri kullanma", ["yunus", "^ses", "yankı", "^balı", "avlan"], ["yunus", "^ses", "yankı", "^balı", "avlan"])], "iliski", puan=6)]},
    {"kazanim": KD, "puan": 12, "benzer": "m3",
     "metin": ["Hasan Dede seksen yaşındaydı. Bahçesine incecik bir ceviz fidanı dikiyordu. Komşusu güldü: “Bu ağacın cevizini sen yiyemezsin ki!” Hasan Dede toprağı eliyle bastırdı. Sokakta oynayan çocuklara baktı, gülümsedi. “Ben de başkalarının diktiği ağaçların cevizini yedim.” dedi."],
     "maddeler": [M("a", "Hasan Dede'nin çocuklara bakıp gülümsemesi, onun nasıl bir insan olduğunu göstermektedir? Cevabınızı metinden kanıtlarla destekleyiniz.",
                    "Hasan Dede başkalarını düşünen, cömert bir insandır. Çocuklar için sevinir. Kanıt: Cevizini yiyemeyeceğini bildiği hâlde fidanı dikiyor.",
                    [A("Özelliği: başkalarını düşünür, cömert", "düşün", "cömert", "iyi kalp", "iyiliksever", "paylaş", "fedakâr", "yardımsever", "bencil değil", "iyi bir insan", "iyi insan"), A("Kanıt: davranışı ya da sözü", "dik", "fidan", "başkalarının diktiği", "gülümse")], "gizli", puan=6),
                  M("b", "Metnin ana fikrini yazınız.", "Yalnız kendimiz için değil, bizden sonrakiler için de çalışmalıyız.",
                    [A("Başkaları, gelecek için", "başkalar", "sonraki", "gelecek", "çocuklar", "diğer insan"), A("Ders veren cümle", "malıyız", "meliyiz", "malıdır", "melidir", "gerekir")], "anafikir", puan=6)]},
    {"kazanim": KG, "puan": 14, "benzer": "m1",
     "metin": ["Bisiklet, pedal çevrilerek ilerleyen iki tekerlekli bir taşıttır. Günlük işlerimizin çoğunda bisiklet kullanabiliriz. Örneğin okula, markete ya da parka bisikletle gidebiliriz.",
               "Bisiklet, otomobile göre daha az yer kaplar. Otomobil havayı kirletirken bisiklet çevreye zarar vermez."],
     "maddeler": [M("a", "Metinde kullanılan düşünceyi geliştirme yollarından ikisini belirleyerek bu yolların kullanıldığı cümleleri yazınız.",
                    "Tanımlama: “Bisiklet, pedal çevrilerek ilerleyen iki tekerlekli bir taşıttır.” Örneklendirme: “Örneğin okula, markete ya da parka bisikletle gidebiliriz.” (Karşılaştırma da olur: “Bisiklet, otomobile göre daha az yer kaplar.”)",
                    YOLLAR(["taşıttır", "örneğin okul", "daha az yer", "havayı kirlet"]), "bulyaz", puan=8),
                  M("b", "Belirlediğiniz düşünceyi geliştirme yollarının birbiriyle ilişkisini ve anlatıma katkısını açıklayınız.",
                    "Bu yollar birbirini tamamlar. Tanımlama bisikletin ne olduğunu açıklar, örnek bunu somutlaştırır. Böylece anlatım daha açık ve etkili olur.", KATKI1, "tamamlar", puan=6)]},
    {"kazanim": KS, "puan": 14, "benzer": "m5",
     "metin": ["Deniz bu gece ninni söylüyor,", "Ay, suda gümüş bir kayık gibi.", "Yıldızlar uykuya dalmış çoktan,", "Kıyıda bekliyor eski iskele."],
     "maddeler": [M("a", "Dörtlükte kullanılan iki farklı söz sanatını belirleyerek bu söz sanatlarının kullanıldığı mısraları yazınız.",
                    "Kişileştirme: “Deniz bu gece ninni söylüyor” (ninni söylemek insana özgüdür). Benzetme: “Ay, suda gümüş bir kayık gibi” (Ay kayığa benzetilmiş).", SANAT(["ninni", "uykuya dal", "bekliyor"], ["kayık"]), "bulyaz", puan=8),
                  M("b", "Belirlediğiniz söz sanatları, dörtlüğün anlatımına nasıl katkı sağlamaktadır? Gerekçelendirerek açıklayınız.",
                    "Kişileştirme denize insan özelliği verir. Benzetme Ay'ı gözümüzde canlandırır. Böylece anlatım daha etkili olur.", KATKI5, "tamamlar", puan=6)]},
    {"kazanim": KI, "puan": 14, "benzer": "m6",
     "metin": ["Geçen yıl Fidan Günü'ne şehrimizden 1200 kişi katıldı, bu yıl sen de gel!", "Orman mühendisi Selim Kaya, “Bugün dikilen bir fidan, yıllarca toprağı korur.” diyor.", "Kayıtlar pazar günü bitiyor. Yalnız 50 kişilik yer kaldı."],
     "maddeler": [M("a", "Metinde kullanılan iki ikna etme tekniğini belirleyerek bu tekniklerin kullanıldığı bölümleri yazınız.",
                    "Toplumsal kanıt: “Geçen yıl Fidan Günü'ne şehrimizden 1200 kişi katıldı.” Otorite: “Orman mühendisi Selim Kaya …” (Kıtlık da olur: “Yalnız 50 kişilik yer kaldı.”)",
                    [A("1. tekniğin adı", "toplumsal kanıt", "otorite", "kıtlık"), SIRA("2. tekniğin adı", ["toplumsal kanıt", "otorite", "kıtlık"], ["toplumsal kanıt", "otorite", "kıtlık"]), A("1. ifade", "1200", "mühendis", "selim", "50 kişi", "pazar gün"), SIRA("2. ifade", ["1200", "mühendis", "selim", "50 kişi", "pazar gün"], ["1200", "mühendis", "selim", "50 kişi", "pazar gün"])], "bulyaz", puan=8),
                  M("b", "Belirlediğiniz ikna etme tekniklerinin birbiriyle ilişkisini ve metnin amacına katkısını açıklayınız.",
                    "Bu teknikler birbirini tamamlar. Toplumsal kanıt merak, otorite güven uyandırır. Böylece okur Fidan Günü'ne katılmak ister.", KATKI6, "tamamlar", puan=6)]},
    {"kazanim": KY, "puan": 24, "benzer": "m7",
     "metin": ["Okulunuzun kantininde meyve satılmamaktadır. Teneffüslerde sağlıklı bir şey yemek istiyor ama bulamıyorsunuz. Kantinde meyve de satılmasını istiyor, isteğinizi okul müdürüne yazılı olarak iletmeye karar veriyorsunuz.", "• Dilekçe   • E-posta   • Sosyal medya mesajı"],
     "maddeler": [M("a", "İsteğinizi iletmek için aşağıdaki yazışma araçlarından birini seçiniz ve seçiminizin nedenini yazınız.", "E-posta. Çünkü isteğimi okul müdürüne hızlı ve yazılı ulaştırır.", [A("Seçim", SEC), A("Neden", NEDEN)], "arac", puan=6),
                  M("b", "Seçtiğiniz araca uygun, 3-4 cümlelik bir metin yazınız. Metninizde duygu ve düşünceleriniz ile isteğinizin gerekçesine yer veriniz. Araca uygun selam, hitap ve bitiş ifadeleri kullanınız.",
                    "Sayın Müdürüm, merhaba. Teneffüslerde sağlıklı bir şey yemek istiyorum ama kantinde meyve bulamadığım için üzülüyorum. Meyve bizi güçlü tutar. Kantinimizde meyve de satılmasını istiyorum. Saygılarımla. Elif Yılmaz, 7/A",
                    [A("Hitap", "sayın müdür", "müdürüm", "müdürlüğüne"), A("Duygu ve gerekçe", "üzül", "çünkü", "sağlık", "seviyorum", "bulam"), A("İstek: meyve satılması", "satılmas", "satılsın", "satmas", "satabil", "meyve olmas", "meyve olsun", "meyve iste", "meyve kon"), A("Bitiş", BITIS)], "eposta", puan=18)]}])

Y.yaz()
