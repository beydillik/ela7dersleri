"""Din Kültürü 7 · 1. Dönem 2. Yazılı — Yazılıya Hazırlık verisi (#yazili2). Sınav 6 Ocak 2027 Çarşamba.
Kapsam: okulun seçtiği Senaryo 5 (Kemal, 31 Aralık 2026): DKAB.7.1.3 (2), 7.2.1 (1), 7.2.2 (1), 7.2.3 (2) = 6 soru.
Sorular: MEB TEGM "Yazılıya Hazırlanıyorum" Din Kültürü 7, 1. Dönem 2. Yazılı (13 soru, çözümleriyle). MEB tablosu: 7.1.1 → 1 · 7.1.2 → 2-3 · 7.1.3 → 4 ·
  7.2.1 → 5-6 · 7.2.2 → 7-8 · 7.2.3 → 9-10 · 7.2.4 → 11 · 7.3.1 → 12-13. Senaryoya giren 7 soru (4–10): hepsi burada. 7.1.3'ten sınavda 2 soru var, MEB'de 1:
  Ek Soru 1 ders kitabındaki "İnanıyorum Çünkü" etkinliğinden (s. 35).
Kemal'in çizgisi: az ama öz, alabileceği en çok puan, önce kolay puanlar. 7.1.3 1. yazılıda da vardı: aynı 5 Hazır Cümle kullanılır.
MEB 6. soruda sütun adı "Şaft" yazılmış; kitapta (s. 52) "şavt". 6. soru satırlara bölündü; isim/terim soruları (5, 6) kısa akış (d1y1'deki karar).
Dinî içerik: kitap ve MEB mealleri; peygamber ve melek çizilmez; kişisel ibadet sorusu yok.
Çalıştır: python3 -I araclar/yazili/din1_d1y2.py"""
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
    if notu: m["kalipNot"] = notu   # yalnız ilk maddede (d1y1 kararı)
    return m


K1, K2, K3, K4 = "DKAB.7.1.3", "DKAB.7.2.1", "DKAB.7.2.2", "DKAB.7.2.3"

Y = Yazili("din1", "d1y2",
    baslik="1. Dönem 2. Yazılı", ders="Din Kültürü ve Ahlak Bilgisi", senaryo="Senaryo 5", sure=40, tarih="2027-01-06", anim="d1y2", metinDinle=True,
    dagilim={K1: 2, K2: 1, K3: 1, K4: 2}, kazanimAd="konu",
    mebToplam=13,
    mebHaric=[{"no": 1, "kazanim": "DKAB.7.1.1", "ad": "Melekleri sınıflandırabilme"},
              {"no": 2, "kazanim": "DKAB.7.1.2", "ad": "Ahiret hayatının aşamalarını çözümleyebilme"}, {"no": 3, "kazanim": "DKAB.7.1.2", "ad": "Ahiret hayatının aşamalarını çözümleyebilme"},
              {"no": 11, "kazanim": "DKAB.7.2.4", "ad": "Kâfirun suresini ve anlamını yorumlayabilme"},
              {"no": 12, "kazanim": "DKAB.7.3.1", "ad": "Din anlayışındaki yorum farklılıkları"}, {"no": 13, "kazanim": "DKAB.7.3.1", "ad": "Din anlayışındaki yorum farklılıkları"}],
    giris="Okulun seçtiği senaryoda <b>6 soru</b> var: melek ve ahiret inancının kazandırdıkları 2, hac ve umre 1, kurban 1, hac ve kurbanın kültürümüze yansımaları 2. "
          "İlk konuyu <b>1. yazılıdan biliyorsun</b>: aynı 5 Hazır Cümle yine işine yarar. Cevaplar kısa: çoğunda <b>1–3 cümle</b> yeter. <b>Hiçbir soruyu boş bırakma</b>: bildiğin bir parçayı yaz.",
    soruGiris="Bunlar <b>MEB'in yazılıya hazırlık soruları</b>. Yazılıda sorular farklı olabilir ama <b>konular aynı</b>. Önce <b>★★★</b> olanları yap. Metin uzunsa 🔊 ile dinleyebilirsin.",
    kapsamDisi=["Meleklerin adları ve görevleri (1. yazılıda vardı)", "Ahiret hayatının aşamaları; ömür ve ecel", "Kâfirun suresi", "Din anlayışındaki yorum farklılıkları, mezhepler (3. ünite)"],
    puanNotu="Puanlar tahminidir: okul soruların puanını farklı dağıtabilir. Provada senaryodaki gibi 6 soru var, toplam 100 puan.",
    kaynakNotu="Kapsam: okulun seçtiği Senaryo 5. Sorular: MEB “Yazılıya Hazırlanıyorum” Din Kültürü ve Ahlak Bilgisi 7, 1. Dönem 2. Yazılı; metinler olduğu gibi, 5. ve 6. sorunun tabloları madde madde soruldu, 9. sorunun kökü tabloya göre kısaltıldı "
               "(tablodaki “Şaft”ın kitaptaki yazılışı “şavt”). Ayet ve hadisler MEB dosyası ve ders kitabındaki mealle verildi. Ek Soru 1 ders kitabının 35. sayfasındaki etkinlikten; benzer sorular ve prova bizim yazdıklarımız.")

# =====================================================================
# KONULAR (4). anim = araclar/izle/din1/d1y2.py bölüm sıraları
# =====================================================================
Y.kazanim(kod=K1, ad="Melek ve ahiret inancının insana kazandırdıkları konusunda analitik düşünebilme", kisa="İnancın İnsana Kazandırdıkları", soru=2, renk="#c2410c",
    konular=["u1k5"], sayfa="s. 32, 34, 35", anim=[0, 1], svg=Z.h_kazanc(),
    maddeler=["<b>1:</b> Yaptıklarımın <b>yazıldığını</b> bilirim, <b>sorumlu davranırım</b>. (s. 34)",
              "<b>2:</b> Ahirette <b>hesap</b> vereceğimi bilirim, <b>kötülükten uzak dururum</b>. (s. 34, 35)",
              "<b>3:</b> <b>Kimse görmese de</b> yazıldığını bilirim, <b>vicdanlı davranırım</b>. (s. 34, 1. yazılıdan)",
              "<b>4:</b> Dünyanın <b>imtihan</b> olduğunu bilirim, zorlukta <b>sabrederim</b>. (s. 34)",
              "<b>5:</b> Güzel davranışın <b>karşılığını</b> ahirette göreceğimi bilirim, <b>iyilik yaparım</b>. (s. 34)",
              "Hadisteki davranışlar: <b>komşusunu rahatsız etmez, misafirine ikram eder, güzel konuşur</b>. (s. 32, MEB soru 4)",
              "<b>Takılırsan bunu yaz:</b> hadisteki davranışı yaz, yanına “<b>çünkü</b> hesap vereceğini bilir” ekle."],
    kelimeler=["yazılıyor → sorumlu", "hesap → kötülükten uzak", "imtihan → sabır", "karşılığı var → iyilik", "değerler: dürüstlük, sorumluluk, yardımseverlik, adalet"],
    hatalar=[{"yanlis": "Yalnız “Sorumlu olur.” yazıp nedenini unutmak.", "dogru": "Nedenini ekle: “… çünkü yaptıklarının yazıldığını bilir.”"},
             {"yanlis": "Üç tane isteyen soruya bir tane yazmak.", "dogru": "Say: komşu, misafir, güzel söz. Üç tane oldu."}],
    tekrar=[{"c": "Yaptıklarının {yazıldığını|unutulduğunu} bilen insan sorumlu davranır.", "s": "s. 34"},
            {"c": "Ahirete inanan insan {hesap vereceğini|hiç sorulmayacağını} bilir.", "s": "s. 35"},
            {"c": "Dünyanın {imtihan|oyun} yeri olduğunu bilen, zorlukta sabreder.", "s": "s. 34"},
            {"c": "Ahirete inanan kişi komşusunu {rahatsız etmez|rahatsız eder}.", "s": "s. 32"},
            {"c": "Kazancı yazınca {çünkü|belki} ile nedenini eklerim.", "s": "cevap kalıbı"}])

Y.kazanim(kod=K2, ad="Hac ve umre ibadetlerini çözümleyebilme", kisa="Hac ve Umre", soru=1, renk="#1a7f86",
    konular=["u2k1", "u2k2", "u2k3"], sayfa="s. 51–53, 56, 58", anim=[2, 3, 4], svg=Z.h_hac(),
    maddeler=["<b>Haccın 3 farzı:</b> <b>ihrama girmek</b>, <b>Arafat'ta vakfe</b>, <b>Kâbe'yi tavaf</b>. (s. 56)",
              "<b>Tavaf:</b> Kâbe'nin etrafında 7 kez dönmek. Bir tura <b>şavt</b> denir. (s. 52)",
              "<b>Say:</b> <b>Safa ile Merve</b> arasında 7 kez gidip gelmek. (s. 52)",
              "<b>Vakfe:</b> beklemek. Yerleri: <b>Arafat</b> ve <b>Müzdelife</b>. (s. 52)",
              "<b>Mina:</b> şeytan taşlanır, kurban kesilir. (s. 53)",
              "<b>Umre:</b> ihram → tavaf → say → tıraş. Arafat'a gidilmez. Hac günleri dışında yıl boyunca yapılır. Hac farz, umre sünnettir. (s. 51, 58)",
              "<b>Takılırsan bunu yaz:</b> soruda “dönmek” varsa tavaf, “Safa” varsa say, “beklemek” varsa vakfe."],
    kelimeler=["3 farz: ihram, Arafat vakfesi, tavaf", "tavaf: dönmek, tur = şavt", "say: Safa–Merve", "vakfe: beklemek", "Mina: şeytan taşlama, kurban", "umre: ihram, tavaf, say"],
    hatalar=[{"yanlis": "“Umrede Arafat'ta vakfe yapılır.”", "dogru": "Vakfe yalnız hacda var. Umrede ihram, tavaf, say."},
             {"yanlis": "“Say, haccın farzıdır.”", "dogru": "Say vaciptir. Farzlar: ihram, Arafat vakfesi, tavaf."},
             {"yanlis": "Tavaf ile say ibadetini karıştırmak.", "dogru": "Tavaf Kâbe'nin çevresinde dönmek, say iki tepe arasında yürümek."}],
    tekrar=[{"c": "Kâbe'nin etrafında yedi kez dönmek: {tavaf|say}", "s": "s. 52"},
            {"c": "Tavafta bir tura {şavt|mikat} denir.", "s": "s. 52"},
            {"c": "Safa ile Merve arasında gidip gelmek: {say|vakfe}", "s": "s. 52"},
            {"c": "Vakfe, {beklemek|koşmak} demektir.", "s": "s. 52"},
            {"c": "Haccın farzları: ihram, tavaf ve {Arafat'ta vakfe|say}.", "s": "s. 56"},
            {"c": "Şeytan taşlama {Mina'da|Arafat'ta} yapılır.", "s": "s. 53"},
            {"c": "Umrede ihram, tavaf ve {say|vakfe} vardır.", "s": "s. 58"}])

Y.kazanim(kod=K3, ad="Kurban ibadetini yapılandırabilme", kisa="Kurban İbadeti", soru=1, renk="#2f9e44",
    konular=["u2k4"], sayfa="s. 61, 62, 64", anim=[5, 6], svg=Z.h_ikili("KURBAN", [("Kıssa", "emre teslim oldular"), ("Niçin?", "Allah'ın rızası"), ("Ayet", "et değil, takva ulaşır"), ("Et", "üçe bölünür")], "Kurban ibadeti"),
    maddeler=["<b>Kıssa:</b> Hz. İbrahim ve Hz. İsmail Allah'ın emrine <b>teslim oldular</b>. Allah onlara bir kurbanlık gönderdi. (s. 61)",
              "<b>Bağı:</b> Müslümanlar kurban keserken bu olayı hatırlar, <b>Allah'a bağlılıklarını</b> gösterir. (s. 62)",
              "<b>Niçin kesilir?</b> Et ve kan için değil, <b>Allah'ın rızasını</b> kazanmak için. (s. 64, MEB soru 8)",
              "<b>Takva:</b> Allah'a karşı gelmekten sakınmak. Ayete göre Allah'a ulaşan <b>takvadır</b>. (s. 62)",
              "Hz. Peygamber etin <b>üçe</b> bölünmesini tavsiye etmiştir: ihtiyaç sahipleri, akraba ve komşular, aile. (s. 64)",
              "<b>Takılırsan bunu yaz:</b> “Allah'ın rızasını kazanmak ve O'na bağlılığını göstermek için.”"],
    kelimeler=["teslimiyet", "Allah'ın rızası", "bağlılık", "takva", "et üçe bölünür"],
    hatalar=[{"yanlis": "“Kurban, et dağıtmak için kesilir.”", "dogru": "Asıl amaç Allah'ın rızası. Et dağıtmak onun güzel bir sonucu."},
             {"yanlis": "Kıssayı baştan sona anlatmak.", "dogru": "Bağını yaz: onlar teslim oldu, Müslümanlar bağlılığını gösterir."}],
    tekrar=[{"c": "Hz. İbrahim ve Hz. İsmail Allah'ın emrine {teslim oldular|karşı çıktılar}.", "s": "s. 61"},
            {"c": "Kurban, Allah'ın {rızasını|malını} kazanmak için kesilir.", "s": "s. 64"},
            {"c": "Ayete göre Allah'a ulaşan {takvadır|ettir}.", "s": "s. 62"},
            {"c": "Kurban kesen kişi Allah'a {bağlılığını|gücünü} gösterir.", "s": "s. 62"},
            {"c": "Kurban etinin {üçe|ona} bölünmesi tavsiye edilir.", "s": "s. 64"}])

Y.kazanim(kod=K4, ad="Hac ve kurban ibadetinin kültürümüze yansımalarını müşahede edebilme", kisa="Kültürümüze Yansımaları", soru=2, renk="#7048e8",
    konular=["u2k5"], sayfa="s. 69–72", anim=[7, 8, 9], svg=Z.h_ikili("KÜLTÜRÜMÜZE KATKISI", [("Et dağıtmak", "paylaşma, yardımlaşma"), ("Ziyaret", "akrabalık, komşuluk"), ("Zemzem, hurma", "ikram, misafirperverlik"), ("Bayramlaşma", "birlik ve beraberlik")], "Hac ve kurbanın kültürümüze katkıları"),
    maddeler=["<b>Hac gelenekleri:</b> helalleşme, <b>hacı uğurlama</b>, hacı kapısı, <b>hacı ziyareti</b>, zemzem ve hurma ikramı. (s. 69)",
              "<b>Kurban gelenekleri:</b> <b>bayram hazırlığı</b>, bayram namazı, <b>bayram ziyareti</b>, çocuklara harçlık ve şeker, <b>et dağıtma</b>. (s. 70, 71)",
              "<b>4 Hazır Cümle:</b> <b>Paylaşma ve yardımlaşma</b> artar. <b>Akraba ve komşu ilişkileri</b> güçlenir. <b>Misafire ikram</b> geleneği sürer. <b>Birlik ve beraberlik</b> oluşur. (MEB soru 10)",
              "“Soru yazınız” derse: geleneği al, <b>nasıl, niçin, kime</b> ekle, soru işareti koy: “Hacılar niçin ziyaret edilir?” (s. 68, MEB soru 9)",
              "<b>Takılırsan bunu yaz:</b> “Paylaşmayı ve yardımlaşmayı artırır.”"],
    kelimeler=["paylaşma, yardımlaşma", "akraba, komşu", "ikram, misafir", "birlik, beraberlik", "nasıl? niçin? kime?"],
    hatalar=[{"yanlis": "Metni aynen yazmak: “Kurbanlar kesilir.”", "dogru": "Ne kazandırdığını yaz: “Paylaşmayı artırır.”"},
             {"yanlis": "“Soru yazınız” deyince gelenek adı yazmak.", "dogru": "Soru cümlesi yaz: “Kurban eti kimlere dağıtılır?”"}],
    tekrar=[{"c": "Kurban etini dağıtmak {paylaşmayı|küslüğü} artırır.", "s": "s. 72"},
            {"c": "Bayram ziyaretleri akrabalık bağlarını {güçlendirir|zayıflatır}.", "s": "MEB soru 10"},
            {"c": "Hacılar misafirlerine {zemzem ve hurma|pide ve ayran} ikram eder.", "s": "s. 69"},
            {"c": "Bayramda birlik ve {beraberlik|yalnızlık} oluşur.", "s": "MEB soru 10"},
            {"c": "Soru cümlesinin sonuna {soru işareti|nokta} koyarım.", "s": "MEB soru 9"}])

# =====================================================================
# CEVAP KALIPLARI
# =====================================================================
Y.formul(id="kazanc", ad="Kazandırdıkları", kalip="Davranış + çünkü + neden", ne="“İnsana kazandırdıklarını gerekçesiyle yazınız” sorularında", ornek="Sabreder, çünkü dünyanın imtihan olduğunu bilir.")
Y.formul(id="cunku", ad="Çünkü … tamamlama", kalip="Çünkü … biliyorum.", ne="“Çünkü …” diye yarım bırakılan cümlelerde", ornek="Çünkü iyiliğin karşılığını göreceğimi biliyorum.")
Y.formul(id="kavram", ad="İpucundan kavram", kalip="dönmek = tavaf · Safa–Merve = say · beklemek = vakfe · ev = Kâbe", ne="“Kavram veya mekân adını yazınız” sorularında", ornek="Bir tur dönmek: şavt.")
Y.formul(id="grup", ad="Hac ve umrede yapılanlar", kalip="Farz: ihram, vakfe, tavaf · Umre: ihram, tavaf, say · Mina: şeytan taşlama, kurban", ne="Tablo işaretleme sorularında", ornek="Umrede vakfe yok.")
Y.formul(id="kissa", ad="Kıssa ile kurbanın bağı", kalip="Onlar teslim oldu + Müslümanlar bağlılığını gösterir", ne="“İlişkiyi yazınız” sorusunda", ornek="Teslimiyetleri kurban ibadetinin temelidir.")
Y.formul(id="nicin", ad="Niçin kurban kesilir?", kalip="Et için değil, Allah'ın rızası için", ne="“Niçin yerine getirir?” sorularında", ornek="Allah'ın rızasını kazanmak ve bağlılığını göstermek için.")
Y.formul(id="kultur", ad="Kültürümüze katkısı (4 Hazır Cümle)", kalip="Paylaşma · akraba ve komşu · ikram · birlik", ne="“Çıkarımlarınızı yazınız” sorularında", ornek="Paylaşmayı artırır. Akrabalık bağlarını güçlendirir.")
Y.formul(id="soru", ad="Soru yazma", kalip="Gelenek + nasıl / niçin / kime + ?", ne="“Birer soru yazınız” denince", ornek="Hacılar niçin ziyaret edilir?")

# =====================================================================
# MEB SORULARI (7) + 1 ek soru — ★★★ 4, 5, 7, 8, 10 · ★★ 6, 9, Ek 1
# =====================================================================
N4 = "Kazandırdıkları → hadisteki davranışı yaz, “çünkü” ile nedenini ekle. Kaç tane istiyor, say."
DAV = ["iyilik", "iyi ses", "kötülükten", "komşu", "misafir", "güzel konuş", "güzel söz", "faydalı konuş", "faydalı söz", "hayırlı söz", "hayır söyle", "diline", "susar"]
GER = ["hesap", "hesab", "melekten", "meleğin", "karşılığ", "bildiği için", "bilir", "inandığı için"]
Y.meb(id="m4", no=4, kazanim=K1, oncelik=3,
    metin=["“Melek, insanı iyilik işlemeye yönlendirir. Kim içinden iyiliğe yönelten bir ses duyarsa bilsin ki o meleğin sesidir. Hemen o sese uysun…” (Tirmizi, Tefsir, 3)",
           "“Allah'a ve ahiret gününe iman eden kişi misafirine ikram etsin. Allah'a ve ahiret gününe iman eden kişi komşusunu rahatsız etmesin. Allah'a ve ahiret gününe iman eden kişi ya hayır söylesin ya da sussun.” (Ebu Dâvûd, Edeb, 122-123)"],
    maddeler=[Q(M("a", "Verilen hadislerden yararlanarak melek ve ahiret inancının insana kazandırdıklarından üçünü, hadislerdeki gerekçeleriyle (bağlantılarıyla) birlikte açıklayınız.",
        "İçindeki iyilik sesinin melekten geldiğini bilen kişi bu sese uyar, iyilik yapar. Ahirette hesap vereceğine inanan kişi komşusunu rahatsız etmez, misafirine ikram eder. Allah'a ve ahirete inanan kişi diline sahip çıkar, faydalı ve güzel konuşur.",
        [A("1. davranış", DAV), SIRA("2. davranış", DAV, DAV), SIRA("3. davranış", DAV, DAV, DAV), A("Gerekçe: melekten, hesap", GER)], "kazanc"),
        ["kazandırdıklarından üçünü", "gerekçeleriyle"], N4,
        "Meleklere inanan içindeki iyi sese uyar. Ahirete inanan komşusunu rahatsız etmez, güzel konuşur; çünkü hesap vereceğini bilir.",
        ("Komşusunu rahatsız etmez.", "Ahirete inanan kişi istediği gibi davranır.", "Soru üç davranış ve gerekçe istiyor.", "Üç davranış hadislerden alınmış, “çünkü” ile gerekçesi eklenmiş. (MEB çözümü)"),
        P("Meleklere inanan, içindeki o sese uyar ve", "iyilik yapar", ["herkese kızar", "uykuya dalar"], ["iyilik", "iyi"]),
        P("Ahirete inanan, yan evde oturanları düşünür:", "komşusunu rahatsız etmez", ["yüksek sesle müzik açar", "kapıyı çarpar"], ["komşu"]),
        P("Konuşurken:", "güzel konuşur", ["kırıcı sözler söyler", "yalan söyler"], ["güzel", "faydalı", "hayır"]),
        P("Neden? Çünkü ahirette", "hesap vereceğini bilir", ["uyuyacağını düşünür", "gezeceğini düşünür"], ["hesap", "hesab"]))],
    ikizler=[{"metin": ["“… İyi ve yararlı işleri en güzel şekilde yapın. Şüphesiz, Allah iyi ve yararlı işleri en güzel şekilde yapanları sever.” (Bakara suresi 195. ayet)",
                        "“… Âdil olun. Bu, Allah'a karşı gelmekten sakınmaya daha yakındır. Allah'a karşı gelmekten sakının. Şüphesiz Allah, yaptıklarınızdan hakkıyla haberdardır.” (Maide suresi 8. ayet)"],
        "maddeler": [Q(M("a", "Verilen ayetlerden yararlanarak ahiret inancının insana kazandırdıklarından ikisini gerekçeleriyle yazınız.",
            "Ahirete inanan kişi iyilik yapar, çünkü Allah'ın iyi işler yapanları sevdiğini bilir. Adaletli davranır, haksızlık yapmaz; çünkü Allah'ın yaptıklarından haberdar olduğunu bilir.",
            [A("İyilik yapar", "iyilik", "iyi iş", "yararlı iş", "yardım"), A("Adaletli davranır", "adalet", "adil", "haksızlık yapma"), A("Gerekçe", GER, "haberdar", "sever", "sevdi")], "kazanc"),
          ["kazandırdıklarından ikisini", "gerekçeleriyle"], N4, "İyilik yapar, çünkü Allah iyileri sever. Adaletli davranır, çünkü hesap vereceğini bilir.", None,
          P("1. ayet: Bu kişi", "iyilik yapar", ["kimseyle ilgilenmez", "tembellik eder"], ["iyilik", "iyi", "yardım"]),
          P("2. ayet: Bu kişi", "adaletli davranır", ["yalan söyler", "hile yapar"], ["adalet", "adil", "haksızlık yapma"]),
          P("Neden? Çünkü", "hesap vereceğini bilir", ["çok acelesi vardır", "canı sıkılmıştır"], ["hesap", "hesab", "haberdar", "sever"]))]}])

OLUM = ["bitme", "son bulma", "devam", "sonsuz", "amaç", "amac", "diril", "ibaret"]
YAZ = ["yaz", "kayded", "kayıt", "not al", "görüyor", "gördü"]
KARS = ["karşılığ", "sorulaca", "hesabını", "hesaba", "soracak", "hesap verece", "sorgu", "ödül", "mükafat"]
Y.meb(id="ek1", ek=True, etiket="Ek Soru 1", kazanim=K1, oncelik=2,
    metin=["Aşağıdaki cümleleri “çünkü” ile tamamlayınız. (Ders kitabı s. 35, “İnanıyorum Çünkü” etkinliği)"],
    maddeler=[
        Q(M("a", "Meleklerin varlığına inanmak davranışlarımı düzeltmemde motivasyon sağlar. Çünkü …", "Çünkü bütün davranışlarımın melekler tarafından kaydedildiğini biliyorum.",
            [A("Davranışlarım yazılıyor", YAZ)], "cunku"), ["davranışlarımı düzeltmemde", "Çünkü"], "Melek geçiyorsa → çünkü yaptıklarım yazılıyor.",
          "Çünkü davranışlarımın yazıldığını biliyorum.", ("Çünkü melekler vardır.", "Çünkü melekler yemek yer.", "Melekler davranışlarımızla ne yapar?", "Yazıldığını bilen insan davranışına dikkat eder. (s. 34)"),
          P("Çünkü davranışlarımın", "yazıldığını biliyorum", ["unutulduğunu sanıyorum", "önemsiz olduğunu düşünüyorum"], ["yazıl", "kaydedil"])),
        Q(M("b", "Ahiret inancı hayatıma anlam katar. Çünkü …", "Çünkü hayatın ölümle bitmediğini, her şeyin bir yaratılış amacı olduğunu biliyorum.",
            [A("Hayat ölümle bitmez, bir amacı var", OLUM)], "cunku"), ["hayatıma anlam katar", "Çünkü"], "“Anlam” geçiyorsa → çünkü hayat ölümle bitmez.",
          "Çünkü hayatın ölümle bitmediğini biliyorum.", ("Çünkü ahiret vardır.", "Çünkü hayat çok kısadır, boşa geçer.", "Ahirete inanan için hayat ne zaman biter?", "Hayatın devam ettiğini bilen insan yaşamına anlam verir. (s. 34)"),
          P("Çünkü hayatın", "ölümle bitmediğini biliyorum", ["çok sıkıcı olduğunu biliyorum", "boşa geçtiğini düşünüyorum"], OLUM)),
        Q(M("c", "Ahiret inancı bana sorumluluk ve hesap verme bilinci kazandırır. Çünkü …", "Çünkü dünyada yaptığım her şeyin karşılığını ahirette göreceğimi biliyorum.",
            [A("Yaptıklarının karşılığını görecek", KARS)], "cunku"), ["sorumluluk ve hesap verme bilinci", "Çünkü"], "“Hesap” geçiyorsa → çünkü yaptıklarımın karşılığını göreceğim.",
          "Çünkü yaptıklarımın karşılığını göreceğimi biliyorum.", ("Çünkü sorumluluk önemlidir.", "Çünkü kimse bir şey sormayacak.", "Ahirette yaptıklarımıza ne olur?", "Karşılığını göreceğini bilen insan sorumlu davranır. (s. 34, 35)"),
          P("Çünkü yaptıklarımın", "karşılığını göreceğimi biliyorum", ["unutulacağını sanıyorum", "önemsiz olduğunu düşünüyorum"], ["karşılığ", "hesabını"]))])

N5 = "Kavram → ipucundaki kelimeye bak: dönme = tavaf, tepeler = say, Arafat'ta bekleme = vakfe, ev = Kâbe."
Y.meb(id="m5", no=5, kazanim=K2, oncelik=3,
    metin=["I. “… Yoluna gücü yetenlerin o evi haccetmesi, Allah'ın insanlar üzerinde bir hakkıdır…” (Al-i İmran suresi 97. ayet)", "İpucu: Ayette geçen evle kastedilen yerdir.",
           "II. “… hac fiillerini tamamlayıp temizlensinler, adaklarını yerine getirsinler ve o kadîm evi …… etsinler.” (Hac suresi 29. ayet)", "İpucu: Ayetin sonunda işaret edilen mekânın etrafında dönme emridir.",
           "III. “Hac Arafat (ta bulunmak) tır…” (Tirmizi, Tefsir, 3)", "İpucu: Hadiste geçen mekânda gerçekleştirilen haccın farzıdır.",
           "IV. “Safa ve Merve Allah'ın nişanelerindendir…” (Bakara suresi 158. ayet)", "İpucu: Ayette belirtilen tepeler arasında toplam yedi defa gidip gelmeyi ifade eder."],
    maddeler=[KA(M("a", "Verilen ipuçlarını kullanarak I, II, III ve IV için hac ve umre ibadetiyle alakalı olan kavram veya mekân isimlerini yazınız.", "I. Kâbe  II. Tavaf  III. Vakfe  IV. Say",
        [A("I: Kâbe", "kabe"), A("II: Tavaf", "tavaf"), A("III: Vakfe", "vakfe"), A("IV: Say", "^say", "sa'y")], "kavram"),
        "İpucunu kavramla eşleştir.", [("I. Ayetteki “ev”", "Kâbe"), ("II. Evin etrafında dönmek", "Tavaf"), ("III. Arafat'ta beklemek", "Vakfe"), ("IV. Safa ile Merve arası 7 kez", "Say")],
        "Ev Kâbe, dönmek tavaf, Arafat'ta beklemek vakfe, tepeler arası say. (s. 52, 53)", "Kâbe, tavaf, vakfe, say", ["kavram veya mekân isimlerini"], N5)],
    ikizler=[{"metin": ["1. Hac veya umreye niyet eden erkeklerin giydiği iki parçalı, dikişsiz, beyaz örtünün adıdır.", "2. Kâbe'nin etrafında atılan bir turdur.", "3. “Lebbeyk Allahümme lebbeyk…” diye başlayan duadır.", "4. Kurban Bayramı'nda şeytan taşlanan ve kurban kesilen yerdir."],
        "maddeler": [Q(M("a", "Açıklamaları verilen kavram veya mekân isimlerini sırasıyla yazınız.", "1. İhram  2. Şavt  3. Telbiye  4. Mina",
            [A("1: İhram", "ihram"), A("2: Şavt", "şavt", "şaft"), A("3: Telbiye", "telbiye"), A("4: Mina", "mina")], "kavram"),
          ["kavram veya mekân isimlerini"], "Açıklama → örtü = ihram, tur = şavt, Lebbeyk = telbiye, taşlama = Mina.", "İhram, şavt, telbiye, Mina", None,
          P("1. Beyaz örtü:", "ihram", ["cübbe", "sarık"], ["ihram"]), P("2. Bir tur:", "şavt", ["mikat", "zemzem"], ["şavt", "şaft"]), P("3. “Lebbeyk” duası:", "telbiye", ["teşrik", "ezan"], ["telbiye"]), P("4. Taş atılan yer:", "Mina", ["Medine", "Safa"], ["mina"]))]}])

Y.meb(id="m6", no=6, kazanim=K2, oncelik=2, svg=Z.tablo_hac(),
    metin=["Tablodaki hac ve umre ibadetleriyle alakalı açıklamaları okuyunuz. Açıklamalarda verilen ortak özelliğe uygun olarak her satırda doğru işaretlemelerde bulununuz."],
    maddeler=[
        KA(M("a", "1. satır: “Haccın farzlarıdır.” Hangi üç sütun işaretlenir?", "İhram, tavaf, vakfe", [A("İhram", "ihram"), A("Tavaf", "tavaf"), A("Vakfe", "vakfe")], "grup"),
           "Haccın üç farzını bul.", [("Hacca niyet edip yasaklara uymak", "İhram"), ("Kâbe'nin etrafında dönmek", "Tavaf"), ("Arafat'ta beklemek", "Vakfe")], "Üç farz: ihram, Arafat'ta vakfe, tavaf. (s. 56)",
           "İhram, tavaf, vakfe", ["Haccın farzlarıdır"], "Tablo → satırı oku, o gruba giren üç sütunu yaz."),
        KA(M("b", "2. satır: “Umrede yapılanlardır.” Hangi üç sütun işaretlenir?", "İhram, say, tavaf", [A("İhram", "ihram"), A("Tavaf", "tavaf"), A("Say", "^say", "sa'y")], "grup"),
           "Umrede yapılanları sırala.", [("Önce", "İhram"), ("Kâbe'de", "Tavaf"), ("Safa ile Merve'de", "Say")], "Umre: ihram, tavaf, say, sonra tıraş. Vakfe yok. (s. 58)",
           "İhram, tavaf, say", ["Umrede yapılanlardır"], None),
        KA(M("c", "3. satır: “Vakfe yapılan yerlerdir.” 4. satır: “Mina'da yapılanlardır.” Bu iki satırda işaretlenenleri yazınız.", "3. satır: Arafat ve Müzdelife. 4. satır: Kurban kesme ve şeytan taşlama.",
             [A("3: Arafat", "arafat"), A("3: Müzdelife", "müzdelife"), A("4: Kurban kesme", "kurban"), A("4: Şeytan taşlama", "taşla")], "grup"),
           "Doğru yere koy.", [("Vakfe yeri (farz olan)", "Arafat"), ("Vakfe yeri (vacip olan)", "Müzdelife"), ("Mina'da hayvan kesilir", "Kurban kesme"), ("Mina'da taş atılır", "Şeytan taşlama")], "Arafat ve Müzdelife'de beklenir; Mina'da şeytan taşlanır, kurban kesilir. (s. 52, 53)",
           "Arafat, Müzdelife; kurban kesme, şeytan taşlama", ["Vakfe yapılan yerlerdir", "Mina'da yapılanlardır"], None),
        KA(M("d", "5. satır: “Kâbe'nin etrafında dönüş vardır.” Hangi iki sütun işaretlenir?", "Tavaf ve şavt (tabloda “Şaft”)", [A("Tavaf", "tavaf"), A("Şavt", "şavt", "şaft")], "grup"),
           "Dönmeyi bul.", [("Yedi kez dönmek", "Tavaf"), ("Bir kez dönmek", "Şavt"), ("İki tepe arasında gidip gelmek", "Say")], "Yedi şavt bir tavaf eder. (s. 52)", "Tavaf ve şavt", ["etrafında dönüş vardır"], None)])

N7 = "İlişki → “Onlar Allah'ın emrine teslim oldu. Müslümanlar da kurbanla bağlılığını gösterir.”"
TES = ["teslim", "itaat", "emrine uy", "emre uy", "boyun eğ", "emrini yerine", "emri yerine", "emrini yap"]
BAG = ["bağlılı", "hatırla", "temel", "gösterir", "gösteriyor", "örnek al", "itaat eder", "itaate hazır"]
Y.meb(id="m7", no=7, kazanim=K3, oncelik=3,
    metin=["Hz. İbrahim, rüyasında Hz. İsmail'i kurban ettiğini gördü ve bunun ilahi bir emir olduğunu anlayınca durumu evladına anlattı. Hz. İsmail, babasına emrolunduğu şeyi yapmasını ve kendisinin bu duruma sabır göstereceğini bildirdi. Hz. İbrahim ve evladının eşsiz teslimiyeti karşısında Allah (cc), onlara bir kurbanlık gönderdi."],
    maddeler=[Q(M("a", "Buna göre Hz. İsmail kıssasıyla kurban ibadeti arasındaki ilişkiyi kısaca yazınız.",
        "Hz. İbrahim ve Hz. İsmail'in Allah'ın emrine teslimiyetleri, kurban ibadetinin temelini oluşturur. Müslümanlar da kurban keserek Allah'a bağlılıklarını ve teslimiyetlerini gösterirler.",
        [A("Emre teslim oldular", TES), A("Müslümanlar kurbanla bağlılığını gösterir, onları hatırlar", BAG)], "kissa"),
        ["ilişkiyi kısaca yazınız"], N7, "Hz. İbrahim ve Hz. İsmail Allah'ın emrine teslim oldu. Müslümanlar da kurbanla Allah'a bağlılıklarını gösterir.",
        ("Hz. İbrahim ve Hz. İsmail Allah'ın emrine teslim oldu.", "Hz. İbrahim bir kurbanlık satın aldı.", "İlişki iki tarafı bağlar: kıssa ve bugünkü kurban.", "Önce kıssadaki teslimiyet, sonra bugünkü kurbanla bağı yazılmış. (MEB çözümü)"),
        P("Hz. İbrahim ve Hz. İsmail", "Allah'ın emrine teslim oldular", ["yola çıkıp gezdiler", "rüyayı unuttular"], TES),
        P("Müslümanlar da kurban keserek", "Allah'a bağlılıklarını gösterir", ["alışveriş yapar", "tatile çıkar"], ["bağlılı", "teslim", "hatırla"]))],
    ikizler=[{"metin": ["Hz. İbrahim rüyasını anlatınca Hz. İsmail şöyle dedi: “Babacığım, sana emrolunanı yap. İnşallah beni sabredenlerden bulacaksın.” (Ders kitabı s. 61)"],
        "maddeler": [Q(M("a", "Hz. İsmail'in bu sözünden hangi değerler anlaşılmaktadır? İki tanesini yazınız.", "Teslimiyet ve sabır. (Allah'a bağlılık, fedakârlık da olur.)",
            [A("Teslimiyet", TES, "bağlılı", "fedakâr"), A("Sabır", "sabır", "sabr", "fedakâr", "güven")], "kissa"), ["hangi değerler", "İki tanesini"], "Değer → “emrolunanı yap” = teslimiyet, “sabredenlerden” = sabır.",
          "Teslimiyet ve sabır.", None, P("“Emrolunanı yap” →", "teslimiyet", ["inat", "kibir"], TES), P("Sözünün ikinci cümlesindeki değer:", "sabır", ["acele", "öfke"], ["sabır"])),
          Q(M("b", "Bu olayın kurban ibadetiyle ilişkisini yazınız.", "Hz. İbrahim ve Hz. İsmail Allah'ın emrine teslim oldular. Müslümanlar kurban keserken onların bu teslimiyetini hatırlar ve Allah'a bağlılıklarını gösterirler.",
            [A("Emre teslim oldular", TES), A("Müslümanlar hatırlar, bağlılığını gösterir", BAG)], "kissa"), ["ilişkisini yazınız"], N7,
          "Onlar Allah'ın emrine teslim oldular. Müslümanlar kurbanla bunu hatırlar, bağlılıklarını gösterir.", None,
          P("Hz. İbrahim ve Hz. İsmail", "Allah'ın emrine teslim oldular", ["yola çıkıp gezdiler", "rüyayı unuttular"], TES),
          P("Müslümanlar da kurban keserek", "Allah'a bağlılıklarını gösterir", ["alışveriş yapar", "tatile çıkar"], ["bağlılı", "teslim", "hatırla"]))]}])

N8 = "Niçin → “Et ve kan için değil, Allah'ın rızasını kazanmak ve bağlılığını göstermek için.”"
Y.meb(id="m8", no=8, kazanim=K3, oncelik=3,
    metin=["“Onların etleri ve kanları asla Allah'a ulaşmaz. Fakat ona sizin takvanız (Allah'a karşı gelmekten sakınmanız) ulaşır.” (Hac suresi 37. ayet)"],
    maddeler=[Q(M("a", "Yukarıdaki ayetten hareketle Müslümanlar kurban ibadetini niçin yerine getirir? Kısaca açıklayınız.",
        "Müslümanlar kurbanı et veya kan gibi maddi şeyler için değil, yalnızca Allah'ın rızasını kazanmak ve O'na bağlılıklarını göstermek için keserler. Asıl amaç insanın içindeki takvayı, yani Allah'a karşı sevgi, saygı ve sorumluluğunu ortaya koymaktır.",
        [A("Et ve kan için değil", "et ve kan", "et veya kan", "^et için", "^eti için", "^kan için", "etleri", "maddi"), A("Allah'ın rızası", "rıza", "hoşnut"), A("Takva, bağlılık", "takva", "bağlılı", "saygı", "sakın", "teslim")], "nicin"),
        ["niçin yerine getirir"], N8, "Et ve kan için değil, Allah'ın rızasını kazanmak ve bağlılıklarını göstermek için.",
        ("Allah'ın rızasını kazanmak için.", "Çok et yemek için.", "Ayet neyin ulaşmadığını, neyin ulaştığını söylüyor. İkisini de kullan.", "Et değil, rıza ve bağlılık (takva): üç parça da var. (MEB çözümü)"),
        P("Ayete göre Allah'a ulaşmayan şeyler için değil:", "et ve kan için değil", ["sevgi için değil", "dua için değil"], ["et ve kan", "^et için", "^kan için"]),
        P("Asıl amaç:", "Allah'ın rızasını kazanmak", ["komşuya gösteriş yapmak", "para biriktirmek"], ["rıza"]),
        P("Bir de Allah'a", "bağlılıklarını göstermek", ["soru sormak", "mektup yazmak"], ["bağlılı", "takva", "saygı"]))],
    ikizler=[{"metin": ["“… Artık onlardan siz de yiyin, yoksula fakire de yedirin.” (Hac suresi 28. ayet)"],
        "maddeler": [Q(M("a", "Kurban eti kimlerle paylaşılır? Üçünü yazınız.", "Etin üçe bölünmesi tavsiye edilir: ihtiyaç sahiplerine verilir, akraba ve komşulara ayrılır, kalanı aile içinde yenir.",
            [A("İhtiyaç sahipleri", "ihtiyaç", "yoksul", "fakir"), A("Akraba ve komşular", "akraba", "komşu"), A("Aile", "aile", "ev halk", "evde", "kendi")]), ["kimlerle paylaşılır", "Üçünü"], "Et üçe → ihtiyaç sahipleri, akraba ve komşular, aile.",
          "İhtiyaç sahipleri, akraba ve komşular, aile.", None,
          P("1. bölüm:", "ihtiyaç sahiplerine", ["markete", "lokantaya"], ["ihtiyaç", "yoksul", "fakir"]), P("2. bölüm:", "akraba ve komşulara", ["turistlere", "müzeye"], ["akraba", "komşu"]), P("3. bölüm:", "aile içinde yenir", ["çöpe atılır", "satılır"], ["aile", "evde"])),
          Q(M("b", "Bu paylaşma topluma ne kazandırır? Bir cümleyle yazınız.", "Toplumda yardımlaşma ve dayanışmayı artırır, birlik ve beraberliği güçlendirir.", [A("Yardımlaşma, birlik", "yardımlaş", "dayanış", "birlik", "paylaş", "kardeş")], "kultur"),
          ["topluma ne kazandırır"], "Topluma katkısı → yardımlaşma, birlik.", "Yardımlaşmayı ve birliği artırır.", None, P("Toplumda", "yardımlaşmayı ve birliği artırır", ["kavgayı artırır", "trafiği artırır"], ["yardımlaş", "birlik", "dayanış"]))]}])

HG = ["uğurla", "hacı ziyaret", "hac ziyaret", "hacıları ziyaret", "hacdan dön", "hacı den", "hacı kapı", "karşıla", "helal", "zemzem", "hurma", "^kura ", "kura çek", "hac eğitim", "hacı eğitim"]
KG = ["bayram hazır", "tekbir", "bayram ziyaret", "bayram namaz", "bayramlaş", "misafirlere ikram", "et ikram", "harçlık", "şeker", "sevindir", "el öp", "elini öp", "dağıt", "paylaş", "bayramlık", "arife"]
SEP = [".", "\n", ",", ";"]   # iki öge ayrı cümlede ya da virgülle ayrılmış olmalı ("akraba ve komşu" tek çıkarım sayılır)
SEPN = [".", "\n", ";"]
SS = ["?", ".", "\n"]
SK = ["nedir", "mı?", "mu?", "nasıl", "niçin", "neden", "^kim", "^ne ", "^neler", "^hangi", "^kaç", "nerede", "ne zaman"]
Y.meb(id="m9", no=9, kazanim=K4, oncelik=2,
    metin=["Hac ve kurban ibadetinin kültürümüze yansımalarıyla ilgili aşağıdaki soruları cevaplayınız.", "Tablodaki örnek — Hac: Hac hazırlığı"],
    maddeler=[
        Q(M("a", "Hac ve kurban ibadetinin kültürümüze yansımalarıyla ilgili merak ettiğiniz konuları belirleyerek tabloya yazınız. (Hac için 2, kurban için 2 konu)",
            "Hac: hacı uğurlama, hacı ziyareti (hacdan dönenlere hacı denmesi de olur). Kurban: bayram hazırlığı, kurban etinin dağıtılması (teşrik tekbiri, bayram ziyareti, çocukları sevindirmek de olur).",
            [A("Hac: 1. konu", HG), SIRA("Hac: 2. konu", HG, HG), A("Kurban: 1. konu", KG), SIRA("Kurban: 2. konu", KG, KG)], "kultur"),
          ["merak ettiğiniz konuları", "tabloya yazınız"], "Konu → gelenek adı yaz: 2 hac, 2 kurban.", "Hac: hacı uğurlama, hacı ziyareti. Kurban: bayram hazırlığı, et dağıtma.",
          ("Hac: hacı uğurlama. Kurban: et dağıtma.", "Hac: namaz, oruç. Kurban: zekât, abdest.", "Her ibadet için kaç konu gerekiyor?", "İki hac, iki kurban geleneği var; hepsi kitapta geçiyor. (s. 69–71, MEB çözümü)"),
          P("Hac, yolculuktan önce:", "hacı uğurlama", ["yılbaşı kutlama", "piknik yapma"], ["uğurla", "helal", "hazır"]), P("Hac, yolculuktan sonra:", "hacı ziyareti", ["okul gezisi", "maç izleme"], ["ziyaret", "zemzem", "karşıla"]),
          P("Kurban, bayramdan önce:", "bayram hazırlığı", ["sınav hazırlığı", "tatil planı"], ["bayram hazır", "bayramlık", "arife"]), P("Kurban kesildikten sonra:", "et dağıtma", ["et satma", "resim yapma"], ["dağıt", "paylaş", "ikram"])),
        Q(M("b", "Belirlediğiniz konularla ilgili örnekteki gibi birer soru yazınız. (Örnek: Hacca gidecek vatandaşlarımız ne gibi hazırlıklar yapmaktadır?)",
            "Hacca gidenler kültürümüzde nasıl uğurlanır? Toplumumuzda hacdan dönenler niçin ziyaret edilir? Kültürümüzde bayram için ne gibi hazırlıklar yapılır? Kurban etleri kimlere dağıtılır?",
            [A("1. soru", SK), SIRA("2. soru", SK, SS, SK), SIRA("3. soru", SK, SS, SK, SS, SK), SIRA("4. soru", SK, SS, SK, SS, SK, SS, SK)], "soru"),
          ["birer soru yazınız"], "Soru yaz → gelenek + nasıl / niçin / kime + soru işareti.", "Hacılar nasıl uğurlanır? Hacılar niçin ziyaret edilir? Bayrama nasıl hazırlanılır? Et kimlere dağıtılır?",
          ("Hacılar nasıl uğurlanır?", "Hacı uğurlama, hacı ziyareti, bayram hazırlığı, et dağıtma.", "Dört konu var; her biri için bir soru cümlesi gerekiyor.", "Dört soru cümlesi var, her birinde soru kelimesi geçiyor. (MEB çözümü)"),
          P("Hacı uğurlama → Hacılar", "nasıl uğurlanır?", ["uğurlanır.", "gitti."], SK), P("Hacı ziyareti → Hacılar", "niçin ziyaret edilir?", ["ziyaret edilir.", "geldi."], SK),
          P("Bayram hazırlığı → Bayrama", "nasıl hazırlanılır?", ["hazırlanılır.", "az kaldı."], SK), P("Et dağıtma → Kurban eti", "kimlere dağıtılır?", ["dağıtılır.", "pişti."], SK))])

N10 = "Çıkarım → metni yazma, ne kazandırdığını yaz: paylaşma, akraba ve komşu, ikram, birlik."
PAY = ["paylaş", "yardım", "dayanış", "cömert"]
AKR = ["akraba", "komşu"]
IKR = ["misafir", "ikram"]
BIR = ["birlik", "beraber", "kardeşlik", "ortak sevinç", "bir araya", "kaynaş"]
CK = PAY + AKR + IKR + BIR
Y.meb(id="m10", no=10, kazanim=K4, oncelik=3,
    metin=["Toplumumuzda Kurban Bayramı yaklaşırken, hacı adaylarını kutsal topraklara gidecek olmanın heyecanı sarar. Hazırlıklarını tamamlayan adaylar; eş, dost ve akrabalarıyla helalleşirler. Sevdikleri de onları uğurlamaya gelerek kendilerinden dua talep eder. Arife günü başlayan bayram coşkusu, bayram namazının ardından kesilen kurbanlar ve yapılan ziyaretlerle ibadete dönüşür. Kurban etleri ihtiyaç sahipleriyle paylaşılır, akraba ve komşulara ikram edilir. Bayram sonrasında ise hacdan dönenler ziyaret edilerek tebrik edilir; onlar da misafirlerine kutsal topraklardan getirdikleri zemzem suyu ve hurma ikram ederler."],
    maddeler=[Q(M("a", "Verilen metni inceleyerek hac ve kurban ibadetlerinin kültürümüze yansımalarıyla ilgili çıkarımlarınızı yazınız.",
        "Hac ve kurban ibadetleri toplumda paylaşma ve yardımlaşmayı artırır. Akrabalık ve komşuluk ilişkilerini canlı tutar. Misafirperverlik ve ikram geleneğinin sürmesini sağlar. Ortak sevinç yaşandığı için birlik ve beraberlik oluşur.",
        [A("Paylaşma, yardımlaşma", PAY), A("Akrabalık, komşuluk", AKR), A("Misafirperverlik, ikram", IKR), A("Birlik, beraberlik", BIR)], "kultur"),
        ["çıkarımlarınızı yazınız"], N10, "Paylaşma ve yardımlaşma artar. Akraba ve komşu ilişkileri güçlenir. Misafire ikram sürer. Birlik ve beraberlik oluşur.",
        ("Paylaşma ve yardımlaşma artar.", "Hacı adayları hazırlık yaptı, kurbanlar kesildi.", "“Çıkarımlarınızı” diyor: birden çok sonuç yaz. Metni yeniden anlatma.", "Dört çıkarım: paylaşma, akrabalık ve komşuluk, ikram, birlik. (MEB çözümü)"),
        P("Kurban etleri dağıtılır → Toplumda", "paylaşma ve yardımlaşma artar", ["kavga artar", "gürültü artar"], PAY), P("Ziyaretler yapılır →", "akraba ve komşu ilişkileri güçlenir", ["yollar kapanır", "herkes küser"], AKR),
        P("Zemzem, hurma verilir →", "misafire ikram geleneği sürer", ["para kazanılır", "oyun oynanır"], IKR), P("Bayramda herkes sevinir →", "birlik ve beraberlik oluşur", ["yalnızlık artar", "işler durur"], BIR))],
    ikizler=[{"metin": ["Bayram sabahı Emir, babasıyla camiye gitti. Namazdan sonra herkes birbirine sarılıp bayramlaştı. Eve dönünce hazırlanan et paketlerini kurban kesemeyen yan evlere götürdü. Öğleden sonra kapı hiç boş kalmadı: teyzeler, dayılar, kuzenler geldi. Annesi hepsine baklava verdi."],
        "maddeler": [Q(M("a", "Verilen metni inceleyerek kurban ibadetinin kültürümüze yansımalarıyla ilgili üç çıkarım yazınız.",
            "Kurban ibadeti paylaşma ve yardımlaşmayı artırır. Akrabalık ve komşuluk ilişkilerini güçlendirir. Bayramlaşma, toplumda birlik ve beraberlik oluşturur. (Misafire ikram geleneği de olur.)",
            [A("1. çıkarım", PAY, AKR, IKR, BIR), SIRA("2. çıkarım", CK, SEP, CK), SIRA("3. çıkarım", CK, SEP, CK, SEP, CK)], "kultur"),
          ["üç çıkarım yazınız"], N10, "Paylaşmayı artırır. Akrabalık bağlarını güçlendirir. Birlik ve beraberlik oluşturur.", None,
          P("Et paketleri dağıtıldı →", "paylaşmayı artırır", ["yorar", "zaman alır"], PAY), P("Teyzeler, dayılar geldi →", "akrabalık bağlarını güçlendirir", ["evi dağıtır", "gürültü yapar"], AKR), P("Herkes sarıldı →", "birlik ve beraberlik oluşturur", ["kalabalık yapar", "sıra oluşturur"], BIR))]}])

# =====================================================================
# LEKLE'NİN CEVABINI DÜZELT: 5 eksik + 2 yanılgı
# =====================================================================
def KH(kazanim, tur, soru, kuark, dogruSik, yanlis1, yanlis2, ipucu, aciklama, once, ornek, sonra, k, havuz):
    Y.kuark(kazanim=kazanim, tur=tur, soru=soru, kuark=kuark, secenekler=[dogruSik, yanlis1, yanlis2], dogru=0, ipucu=ipucu, aciklama=aciklama,
            dogruCevap=f"{once} {ornek} {sonra}".replace(" .", ".").strip(), tamamla={"once": once, "ornek": ornek, "sonra": sonra, "k": k, "havuz": havuz})
TAM, DOGRU_ = "Tam, eksik yok.", "Doğru, hata yok."
KH(K1, "eksik", "Meleklere inanmanın insana kazandırdıklarından birini gerekçesiyle yazınız.", "Sorumlu davranır.", "Eksik: gerekçesi yazılmamış.", "Yanlış: melek inancı sorumluluk kazandırmaz.", TAM,
   "“Gerekçesiyle” ne istiyor?", "Kazanç + çünkü + neden. (s. 34)", "Sorumlu davranır, çünkü yaptıklarının", "yazıldığını bilir", ".", ["yazıl", "kaydedil"], ["unutulduğunu sanır", "önemsiz olduğunu düşünür"])
KH(K2, "eksik", "Haccın farzlarını yazınız.", "İhrama girmek, Kâbe'yi tavaf etmek.", "Eksik: bir farz daha var.", "Yanlış: tavaf farz değildir.", TAM,
   "Haccın kaç farzı vardı?", "Üç farz: ihram, Arafat'ta vakfe, tavaf. (s. 56)", "İhrama girmek, Kâbe'yi tavaf etmek ve", "Arafat'ta vakfe yapmak", ".", ["arafat", "vakfe"], ["saçları tıraş etmek", "say yapmak"])
KH(K2, "yanilgi", "Umrede neler yapılır?", "İhrama girilir, tavaf ve say yapılır, Arafat'ta vakfe yapılır.", "Yanlış: umrede vakfe yoktur.", "Yanlış: umrede tavaf yoktur.", DOGRU_,
   "Hangisi yalnız hacda var?", "Umre: ihram, tavaf, say, tıraş. Arafat vakfesi yalnız hacda. (s. 58, 59)", "İhrama girilir, tavaf ve say yapılır, sonra", "tıraş olunur", ".", ["tıraş", "saç"], ["Arafat'a gidilir", "şeytan taşlanır"])
KH(K3, "yanilgi", "Müslümanlar kurbanı niçin keser?", "Et dağıtmak için.", "Yanlış: asıl amaç Allah'ın rızasıdır.", "Yanlış: kurban eti dağıtılmaz.", DOGRU_,
   "Kurban kimin için kesiliyor?", "Kurbanı yalnız et paylaşmak diye anlatmak doğru değildir. (s. 64)", "Kurban,", "Allah'ın rızasını kazanmak", "için kesilir.", ["rıza"], ["çok et yemek", "gösteriş yapmak"])
KH(K3, "eksik", "Hz. İsmail kıssasıyla kurban ibadeti arasındaki ilişkiyi yazınız.", "Hz. İbrahim ve Hz. İsmail Allah'ın emrine teslim oldular.", "Eksik: bugünkü kurbanla bağı yazılmamış.", "Yanlış: emre karşı çıktılar.", TAM,
   "“İlişki” iki tarafı bağlar.", "Kıssa + bugün: Müslümanlar bağlılığını gösterir. (MEB soru 7)", "Onlar teslim oldular. Müslümanlar da kurban keserek", "Allah'a bağlılıklarını gösterir", ".", ["bağlılı", "teslim"], ["alışveriş yapar", "yolculuğa çıkar"])
KH(K4, "eksik", "Hac ve kurbanın kültürümüze yansımalarıyla ilgili iki çıkarım yazınız.", "Paylaşmayı artırır.", "Eksik: bir çıkarım daha gerekiyor.", "Yanlış: paylaşmayı azaltır.", TAM,
   "Soru kaç çıkarım istiyor?", "4 Hazır Cümle'den ikincisini ekle. (MEB soru 10)", "Paylaşmayı artırır. Ayrıca", "akrabalık bağlarını güçlendirir", ".", AKR + BIR + IKR, ["yolları kapatır", "gürültü yapar"])
KH(K4, "eksik", "“Hacı ziyareti” konusuyla ilgili bir soru yazınız.", "Hacı ziyareti.", "Eksik: bu bir soru cümlesi değil.", "Yanlış: hacılar ziyaret edilmez.", TAM,
   "Soru cümlesinde nasıl, niçin gibi bir kelime olur.", "Gelenek + soru kelimesi + soru işareti. (MEB soru 9)", "Hacılar", "niçin ziyaret edilir?", "", ["niçin", "neden", "nasıl"], ["ziyaret edilir.", "evdedir."])

# =====================================================================
# PROVA (1): senaryodaki dağılım, 6 soru, 100 puan
# =====================================================================
FARK = ["farz", "sünnet", "zaman", "vakti", "vakit", "vakfe", "taşla", "kurban", "arafat", "belli gün", "istenen", "yıl boyu"]
DEG = ["dürüst", "doğru", "sorumlu", "güven", "emanet", "adalet", "yardım", "vicdan", "merhamet"]
Y.prova(id="p1", ad="Prova", sorular=[
    {"kazanim": K1, "puan": 16, "benzer": "m4",
     "metin": ["Duru, teneffüste boş sınıfta içinde para olan bir cüzdan buldu. Etrafta kimse yoktu. “Kimse görmese de bunu almam doğru olmaz.” diye düşündü ve cüzdanı hemen nöbetçi öğretmene götürdü."],
     "maddeler": [M("a", "Duru'nun davranışında melek ve ahiret inancının etkisini gerekçesiyle açıklayınız.", "Duru, yaptıklarının melekler tarafından yazıldığını ve ahirette hesap vereceğini bilir. Bu yüzden haksızlık yapmaz, cüzdanı teslim eder.",
                    [A("Yazıldığını, hesap vereceğini bilir", "yazıl", "kaydedil", "hesap", "hesab"), A("Bu yüzden haksızlık yapmaz, teslim eder", "haksızlık", "teslim", "geri ver", "almadı", "almaz", "kötülükten", "sorumlu", "çalma", "dürüst")], "kazanc", 8),
                  M("b", "Bu davranışta görülen iki ahlaki değeri yazınız.", "Dürüstlük (doğruluk) ve sorumluluk.", [A("1. değer", DEG), SIRA("2. değer", DEG, [",", ".", "\n", " ve "], DEG)], None, 8)]},
    {"kazanim": K1, "puan": 16, "benzer": "ek1",
     "metin": ["Aşağıdaki cümleleri “çünkü” ile tamamlayınız."],
     "maddeler": [M("a", "Ahirete inanan insan zorluklar karşısında sabreder. Çünkü …", "Çünkü dünyanın bir imtihan yeri olduğunu bilir.", [A("Dünya imtihan yeri", "imtihan", "sınav", "karşılığ", "ödül", "mükafat")], "cunku", 8),
                  M("b", "Meleklere inanan insan yalandan ve haksızlıktan uzak durur. Çünkü …", "Çünkü davranışlarının melekler tarafından kaydedildiğini bilir.", [A("Davranışları yazılır", YAZ)], "cunku", 8)]},
    {"kazanim": K2, "puan": 18, "benzer": "m6",
     "metin": ["Hac ve umre ibadetleriyle ilgili aşağıdaki soruları cevaplayınız."],
     "maddeler": [M("a", "Haccın farzlarını yazınız.", "İhrama girmek, Arafat'ta vakfe yapmak, Kâbe'yi tavaf etmek.", [A("İhram", "ihram"), A("Arafat'ta vakfe", "vakfe", "arafat"), A("Tavaf", "tavaf")], "grup", 9),
                  M("b", "Hac ile umre arasındaki farklardan ikisini yazınız.", "Hac farzdır, umre sünnettir. Haccın belirli bir zamanı vardır, umre hac günleri dışında yıl boyunca yapılabilir. (Hacda vakfe ve şeytan taşlama vardır, umrede yoktur.)",
                    [A("1. fark", FARK), SIRA("2. fark", FARK, SEPN, FARK)], "grup", 9)]},
    {"kazanim": K3, "puan": 16, "benzer": "m8",
     "metin": ["“… Şu hâlde yalnız O'na teslim olun. Alçak gönüllüleri müjdele!” (Hac suresi 34. ayet)", "Müslümanlar kurban keserken Hz. İbrahim ile Hz. İsmail'i hatırlarlar."],
     "maddeler": [M("a", "Ayetten de yararlanarak Müslümanların kurban keserken Hz. İbrahim ve Hz. İsmail'i hatırlamasının nedenini yazınız.", "Çünkü Hz. İbrahim ve Hz. İsmail Allah'ın emrine teslim olmuşlardır. Kurban kesen Müslüman da Allah'a bağlılığını gösterir.",
                    [A("Emre teslim oldular", TES), A("Müslüman bağlılığını gösterir", BAG, "rıza")], "kissa", 8),
                  M("b", "Kurban ibadetinin bir amacını ve topluma bir kazandırdığını yazınız.", "Amacı: Allah'ın rızasını kazanmak. Topluma kazandırdığı: Paylaşmayı ve yardımlaşmayı artırır.",
                    [A("Allah'ın rızası, takva", "rıza", "takva", "bağlılı", "şükür", "yakınlaş", "yaklaş"), A("Paylaşma, yardımlaşma", PAY, "birlik")], "nicin", 8)]},
    {"kazanim": K4, "puan": 18, "benzer": "m10",
     "metin": ["Hasan amca hacdan dönmeden önce ailesi evin kapısını süsledi. Kardeşleri, yeğenleri ve alt kattaki aileler onu tebrik etmeye geldi. Hasan amca herkese zemzem ve hurma verdi, çocuklara tesbih dağıttı. O akşam ev şenlendi."],
     "maddeler": [M("a", "Verilen metni inceleyerek hac ibadetinin kültürümüze yansımalarıyla ilgili üç çıkarım yazınız.", "Komşuluk ve akrabalık ilişkilerini güçlendirir. Misafirperverlik ve ikram geleneğini sürdürür. Paylaşmayı artırır, insanlar arasında birlik ve beraberlik oluşturur.",
                    [A("1. çıkarım", PAY, AKR, IKR, BIR), SIRA("2. çıkarım", CK, SEP, CK), SIRA("3. çıkarım", CK, SEP, CK, SEP, CK)], "kultur", 18)]},
    {"kazanim": K4, "puan": 16, "benzer": "m9",
     "metin": ["Kurban Bayramı kültürümüzde birçok geleneğin yaşatılmasını sağlar."],
     "maddeler": [M("a", "Kurban Bayramı'yla ilgili iki gelenek yazınız.", "Bayram ziyareti yapmak, kurban etini dağıtmak. (Bayram namazından sonra bayramlaşmak, çocuklara harçlık vermek de olur.)", [A("1. gelenek", KG, "ziyaret"), SIRA("2. gelenek", KG + ["ziyaret"], SEP + [" ve "], KG + ["ziyaret"])], "kultur", 8),
                  M("b", "Yazdığınız geleneklerle ilgili iki soru yazınız.", "Bayramda kimler ziyaret edilir? Kurban eti nasıl paylaştırılır?", [A("1. soru", SK), SIRA("2. soru", SK, SS, SK)], "soru", 8)]}])

# =====================================================================
# HIZLI TEKRAR (Kemal, 2 Ocak 2027): kâğıtta provadan önce, konu başına 1 kısa animasyon + hap bilgi + mini oyun.
# PROVA ADIMLARI: "Birlikte çöz" ekranında provadaki yanlışları adım adım tamamlamak için; sıra, maddenin anahtar sırasıyla aynı.
# =====================================================================
DEG = ["adil", "ahlak", "dürüst", "doğru", "sorumlu", "güven", "emanet", "adalet", "yardım", "vicdan", "merhamet"]
FARK = ["farz", "sünnet", "zaman", "vakti", "vakit", "vakfe", "taşla", "kurban", "arafat", "belli gün", "belli", "istenen", "yıl boyu"]
CIK = ["paylaş", "yardım", "dayanış", "cömert", "akraba", "komşu", "misafir", "ikram", "birlik", "beraber", "kardeşlik", "ortak sevinç", "bir araya", "kaynaş", "mutlu", "sevin"]
GEL = ["hazırlı", "kıyafet", "mezar", "kabir", "tekbir", "ziyaret", "bayram namaz", "bayramlaş", "ikram", "harçlık", "şeker", "sevindir", "el öp", "elini öp", "dağıt", "paylaş", "bayramlık", "arife"]
SORU = ["nedir", "mı?", "mu?", "mi?", "nasıl", "niçin", "neden", "^kim", "^ne ", "^neler", "^hangi", "^kaç", "nerede", "ne zaman"]
Y.adim("p1",
    s1a=[P("Duru, yaptıklarının melekler tarafından …", "yazıldığını bilir", ["unutulduğunu bilir", "görülmediğini bilir"], ["yazıl", "kaydedil", "kayıt", "görüldüğ", "hesap", "hesab"]),
         P("Bu yüzden ne yapar?", "haksızlık yapmaz, cüzdanı teslim eder", ["cüzdanı saklar", "parayı harcar"], ["haksızlık", "teslim", "geri ver", "almaz", "almadı", "dürüst", "öğretmen", "götür"])],
    s1b=[P("1. değer:", "dürüstlük", ["kıskançlık", "korku"], DEG), P("2. değer:", "sorumluluk", ["tembellik", "inat"], DEG)],
    s2a=[P("Dünya nasıl bir yerdir?", "bir imtihan yeri", ["bir oyun yeri", "bir tatil yeri"], ["imtihan", "sınav", "karşılığ", "ödül", "mükafat"])],
    s2b=[P("Çünkü melekler davranışlarını …", "yazar, kaydeder", ["unutur", "değiştirir"], ["yaz", "kayded", "kayıt", "not al", "görüyor", "görür"])],
    s3a=[P("1. farz, hacca başlarken:", "ihrama girmek", ["tıraş olmak", "say yapmak"], ["ihram"]), P("2. farz, Arafat'ta beklemek. Adı:", "vakfe", ["say", "tavaf"], ["vakfe"]), P("3. farz, Kâbe'nin etrafında dönmek. Adı:", "tavaf", ["say", "vakfe"], ["tavaf"])],
    s3b=[P("1. fark:", "Hac farzdır, umre sünnettir", ["İkisinde de tavaf var", "İkisinde de ihrama girilir"], FARK), P("2. fark:", "Hac belli günlerde, umre hac günleri dışında yıl boyunca yapılır", ["İkisinde de say var", "İkisinde de tavaf var"], FARK)],
    s4a=[P("Hz. İbrahim ve Hz. İsmail ne yaptı?", "Allah'ın emrine teslim oldular", ["Emre karşı çıktılar", "Emri unuttular"], ["teslim", "itaat", "emrine uy", "emre uy", "boyun eğ", "emrini yerine", "emri yerine", "emrini yap"]),
         P("Kurban kesen Müslüman neyi gösterir?", "Allah'a bağlılığını", ["zenginliğini", "gücünü"], ["bağlı", "teslim", "itaat", "rıza", "hoşnut"])],
    s4b=[P("Amacı, neyi kazanmak?", "Allah'ın rızasını", ["çok para", "çok et"], ["rıza", "takva", "bağlı", "şükür", "yakın", "yaklaş", "hoşnut"]), P("Topluma ne kazandırır?", "paylaşma ve yardımlaşma", ["yarışma", "gösteriş"], ["paylaş", "yardım", "dayanış", "cömert", "birlik", "beraber", "kardeş"])],
    s5a=[P("1. çıkarım (tebrike gelenleri düşün):", "Akraba ve komşu ilişkileri güçlenir", ["Evin kapısı süslendi", "Hasan amca hacdan döndü"], CIK), P("2. çıkarım (zemzem ve hurmayı düşün):", "Misafire ikram geleneği sürer", ["Hurma tatlıdır", "Zemzem sudur"], CIK),
         P("3. çıkarım (evin şenlenmesini düşün):", "Birlik ve beraberlik oluşur", ["Akşam oldu", "Evin kapısı süslendi"], CIK)],
    s6a=[P("1. gelenek:", "bayram ziyareti yapmak", ["okula gitmek", "spor yapmak"], GEL), P("2. gelenek:", "kurban etini dağıtmak", ["film izlemek", "yazı yazmak"], GEL)],
    s6b=[P("1. soru (soru işaretiyle bitir):", "Bayramda kimler ziyaret edilir?", ["Bayram ziyareti", "Bayramda büyükler ziyaret edilir."], SORU), P("2. soru (soru işaretiyle bitir):", "Kurban eti nasıl paylaştırılır?", ["Kurban eti", "Kurban eti dağıtılır."], SORU)])

IN_, HU_, KB_, KU_ = "DKAB.7.1.3", "DKAB.7.2.1", "DKAB.7.2.2", "DKAB.7.2.3"
Y.hizli(IN_, 0, ["Davranışı <b>“çünkü”</b> ile bağla: “… çünkü yaptıklarının <b>yazıldığını</b> bilir.”", "Ahirette <b>hesap vereceğini</b> bilen insan kötülükten uzak durur.", "Dünya <b>imtihan</b> yeridir. Bunu bilen zorlukta <b>sabreder</b>."],
    SINAV("Ali, kimse görmediği hâlde kopya çekmedi. Melek inancının etkisini hangi cevap tam anlatır?", "Davranış ve nedeni birlikte yazılmış.", "Kopya çekmedi, çünkü yaptıklarının yazıldığını bilir.", "Kopya çekmedi.", "Çünkü dersine çalışmış."),
    BOS("Ahirete inanan insan kötülükten uzak durur, çünkü {hesap vereceğini|unutulacağını} bilir."),
    BOS("İyiliğin karşılığını ahirette göreceğini bilen insan {iyilik yapar|iyilikten vazgeçer}."))
Y.hizli(HU_, 4, ["<b>Haccın 3 farzı:</b> ihrama girmek, Arafat'ta vakfe, Kâbe'yi tavaf.", "<b>Tavaf:</b> Kâbe'nin etrafında dönmek. <b>Say:</b> Safa ile Merve arası. <b>Vakfe:</b> beklemek.", "<b>Hac farzdır</b>, belli günlerde yapılır. <b>Umre sünnettir</b>, hac günleri dışında yıl boyunca yapılır."],
    SINAV("Safa ile Merve arasında gidip gelmenin adı ne?", "Safa ve Merve geçiyorsa cevap say.", "Say", "Tavaf", "Vakfe"),
    SIRALA("Umre nasıl yapılır? Sırayla dokun.", "İhrama girilir", "Tavaf yapılır", "Say yapılır", "Tıraş olunur"),
    DY("Umrede Arafat'ta vakfe yapılır.", False, "Vakfe yalnız hacda var."))
Y.hizli(KB_, 5, ["Hz. İbrahim ve Hz. İsmail Allah'ın emrine <b>teslim oldular</b>.", "Kurban, <b>Allah'ın rızasını</b> kazanmak için kesilir.", "Topluma kazandırdığı: <b>paylaşma ve yardımlaşma</b>."],
    SINAV("Soru “Kurban niçin kesilir?” diyor. Hangi cevap doğru?", "Et dağıtmak güzel bir sonuçtur. Asıl amaç Allah'ın rızasıdır.", "Allah'ın rızasını kazanmak için", "Yalnız et dağıtmak için"),
    BOS("Kurban kesen Müslüman, Allah'a {bağlılığını|gücünü|zenginliğini} gösterir."),
    DY("Kurban kesen kişi etin hepsini kendine ayırmalıdır.", False, "Et paylaşılır. Hz. Peygamber üçe bölmeyi tavsiye etmiştir: ihtiyaç sahipleri, akraba ve komşular, aile."))
Y.hizli(KU_, 8, ["Hazır cümle: <b>Paylaşma artar. Akraba ve komşu ilişkileri güçlenir.</b>", "İki tane daha: <b>Misafire ikram sürer. Birlik ve beraberlik oluşur.</b>", "“Soru yazınız” derse <b>soru cümlesi</b> yaz: “Hacılar niçin ziyaret edilir?”"],
    SINAV("“Çocuklar bayramda kapı kapı dolaştı, komşular onlara şeker verdi.” Hangisi bir çıkarımdır?", "Metni tekrar etme, ne kazandırdığını yaz.", "Komşuluk ilişkileri güçlenir.", "Komşular şeker verdi.", "Çocuklar kapı kapı dolaştı."),
    SINAV("“Bayram namazıyla ilgili bir soru yazınız.” Hangisi doğru?", "Soru kelimesi ve soru işareti var.", "Bayram namazı ne zaman kılınır?", "Bayram namazı", "Bayram namazı sabah kılınır."),
    BOS("Hac ve kurban gelenekleri paylaşmayı {artırır|azaltır}."))

# =====================================================================
# OTURUMLAR (Kemal, 1 Ocak 2027): önce Ela tek başına, DUR, sonra birlikte
# =====================================================================
Y.oturum("İnanç, Hac ve Umre", [f"ht:{IN_}", "soru:m4", f"ht:{HU_}", "soru:m5"], ["okuma:m4,m5", "soru:ek1"])
Y.oturum("Kurban ve Kültürümüz", ["tekrar:ek1", f"ht:{KB_}", "soru:m8", f"ht:{KU_}", "soru:m10"], ["okuma:ek1,m8,m10", "soru:m7", "soru:m9"])
Y.oturum("Prova", ["tekrar:m7", "soru:m6", "kuark", "hizli"], ["okuma:m7", "prova:p1", "eksik"])

Y.yaz()
