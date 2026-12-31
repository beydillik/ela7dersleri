# Din Kültürü 2. dönem u4k6 — Medine'de Yeni Toplum · İzle verisi (kitap s. 140–142)
# Kaynak: s. 140 (Medinetü'r-Resul, muhacir, ensar, muahat), s. 141 (Evs ve Hazrec, Medine Sözleşmesi, Mescid-i Nebevi'nin yapımı), s. 142 (Suffe, odalar, mescidin işlevleri).
# s. 141'deki "Yahudi kabileleri sözleşmeyi ihlal etmişlerdir" cümlesi kitaba uyum için eklendi (Kemal, 1 Ocak 2027); yorumsuz aktarılır. Muhacir ve ensar çizilmez: develer ve bohça / evler ve hurmalık. Mahallelerin yeri temsilî.
import os, runpy
globals().update({k: v for k, v in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_medine.py")).items() if not k.startswith("__")})
KAR = sahne("Medine kardeşliği", g("muhacir", koy(deve(), 66, 258, 1.2) + koy(bohca(), 122, 260, 1.05) + koy(bohca("#5a8f6a"), 148, 262, .8), gizli=False, tik=True, alan=(14, 192, 152, 72)) + g("ensar", koy(hurma(), 238, 260, 1.25) + koy(tasev("#f4ecd4", True), 286, 258, 1.15) + koy(tasev("#e8cfa0", True), 346, 252, 1.05), gizli=False, tik=True, alan=(212, 180, 166, 80))
    + e("muhacir", 90, 285, "muhacir", 17) + e("ensar", 290, 285, "ensar", 17) + g("ad", plaka(200, 82, "Medinetü'r-Resul: Peygamber şehri", 330, SARI, 15))
    + g("bag", "<path d='M96,186 Q190,96 290,178' fill='none' stroke='#ffd166' stroke-width='5' stroke-dasharray='3 11' stroke-linecap='round'/>" + koy(kalp(), 192, 136, 1.25) + plaka(192, 84, "muahat: kardeşlik", 200, SARI, 17))
    + "<path id='y-ver' d='M292,176 Q196,92 96,178' fill='none' stroke='none'/>" + nesne("hediye", 292, 176, koy(giysi(), -34, 10, .95) + koy(ekmek(), 0, 10, 1) + koy(sepet(), 34, 10, .95)) + g("ortak", koy(sepet(), 166, 172, 1.2) + T(192, 166, "+", 24) + koy(sepet(), 220, 172, 1.2) + plaka(192, 84, "ortak kazanç", 140, SARI, 17))
    + bant("MEDİNE'DE KARDEŞLİK"), yer=246, gok="#6d9fc9", cim="#c9b06f")

def mah(id_, x, y, r1, r2): return g(id_, koy(tasev(r1), x - 28, y, .95) + koy(tasev(r2), x + 28, y - 5, .95), gizli=False, tik=True, alan=(x - 60, y - 56, 120, 60))
SOZ = ("<svg viewBox='0 0 400 300' xmlns='http://www.w3.org/2000/svg' role='img' aria-label='Medine mahalleleri'><rect width='400' height='300' fill='#dcc58f'/><path d='M80,150 L200,210 L320,150 M200,210 V262' stroke='#cdb176' stroke-width='16' fill='none' stroke-linecap='round'/>" + ize("sur", "M200,48 C330,48 386,106 386,170 C386,250 310,294 200,294 C90,294 14,250 14,170 C14,106 70,48 200,48 Z", "#2f9e6e", 7)
    + mah("evs", 100, 148, "#f4ecd4", "#e8cfa0") + mah("hazrec", 300, 148, "#e8cfa0", "#f4ecd4") + mah("yahudi", 200, 254, "#f4ecd4", "#e8cfa0") + e("evs", 100, 170, "Evs", 17) + e("hazrec", 300, 170, "Hazrec", 17) + e("yahudi", 200, 276, "Yahudi kabileleri", 15)
    + g("kavga", koy(bulut("#a3543c"), 200, 128, 1.35) + "<path d='M196,132 l-9,18 h12 l-7,18' stroke='#e0565b' stroke-width='5' fill='none' stroke-linejoin='round' stroke-linecap='round'/>") + g("baris", "<path d='M150,120 Q200,82 250,120' stroke='#2f9e6e' stroke-width='6' fill='none' stroke-linecap='round'/>" + koy(tikli(0, 0, 15), 200, 100))
    + g("sozlesme", koy(ferman(), 200, 198, 1.9), tik=True, alan=(168, 130, 64, 74)) + g("hak", "".join(koy(kalkan(), x, y, .85) for x, y in ((100, 78), (300, 78), (284, 238)))) + bant("ŞEHRİN KURALLARI") + "</svg>")

TAS = "".join(f"<path d='M{x},{y} h18' stroke='#cbb98d' stroke-width='2'/>" for x, y in ((186, 238), (222, 230), (262, 240), (170, 224), (286, 226)))
MES = sahne("Mescidin yapılışı", g("evler", koy(tasev(), 44, 214, .95) + koy(tasev("#d9bd8c"), 92, 208, .85), gizli=False, tik=True, alan=(14, 164, 106, 54)) + g("pazar", koy(pazar(), 354, 212, .8), gizli=False, tik=True, alan=(322, 166, 66, 50))
    + g("arsa", f"<path d='M176,212 H292 L318,266 H150 Z' fill='#b98f5a' stroke='#7c5c38' stroke-width='2' stroke-dasharray='8 6'/>" + "".join(f"<path d='M{x},{y} v-14' stroke='#6b4a2b' stroke-width='4' stroke-linecap='round'/>" for x, y in ((176, 214), (292, 214), (318, 268), (150, 268))), gizli=False, tik=True, alan=(150, 206, 168, 64))
    + g("ihtiyac", koy(mescit(74, 34), 234, 120, 1) + f"<rect x='182' y='70' width='104' height='62' rx='14' fill='none' stroke='#fff' stroke-width='3' stroke-dasharray='6 7'/>" + T(302, 110, "?", 26))
    + "<path id='y-gel' d='M370,292 Q300,296 236,258' fill='none' stroke='none'/>" + nesne("deve", 370, 292, koy(deve(), 0, 0, 1.15)) + nesne("coken", 236, 268, koy(coken(), 0, 0, 1.25))
    + g("sahip", plaka(234, 96, "iki yetim kardeşin arsası", 246, SARI, 16)) + g("para", koy(kese(), 226, 160, 1.35) + plaka(234, 96, "arsanın değeri ödendi", 226, SARI, 16))
    + g("duvar", f"<rect x='160' y='216' width='148' height='48' fill='#e6dcc0' stroke='{KOYU}' stroke-width='1.4'/>{TAS}<path d='M222,264 V242 Q234,226 246,242 V264 Z' fill='#6b4a2b'/>") + g("cati", "<path d='M152,214 H316' stroke='#8a5a2e' stroke-width='9'/><path d='M154,207 H314' stroke='#5f9a57' stroke-width='8' stroke-dasharray='14 4'/>") + g("ay7", koy(yaprak("7", "ay"), 234, 156, 1.25)) + e("mescit", 234, 288, "Mescid-i Nebevi", 17)
    + bant("MESCİT YAPILIYOR"), yer=200, gok="#6d9fc9", cim="#d3b67c")

IK = (("ibadet", seccade()), ("eğitim", koy(kitap("#e0565b"), 0, 10, .95)), ("sağlık", "<path d='M0,-11 V11 M-11,0 H11' stroke='#57d68d' stroke-width='7' stroke-linecap='round'/>"), ("adalet", terazi("#ffd166", .62)), ("yönetim", koy(ferman(), 0, 14, .8)), ("elçiler", koy(zarf(), 0, 0, 1.4)))
def ik(i): x = 34 + 66 * i + 1; return koy(f"<circle r='23' fill='{KOYU}' stroke='{SARI}' stroke-width='2'/>" + IK[i][1], x, 74) + T(x, 116, IK[i][0], 14)
ISL = sahne("Mescid-i Nebevi ve bölümleri", "<path d='M96,236 H124 M276,236 H304' stroke='#d8c99c' stroke-width='26'/>" + g("mescit", koy(mescit(152, 78), 200, 252), gizli=False, tik=True, alan=(120, 166, 160, 88)) + g("suffe", f"<rect x='34' y='206' width='64' height='46' fill='#e6dcc0' stroke='{KOYU}' stroke-width='1.3'/><rect x='42' y='216' width='48' height='36' fill='#6b4a2b'/><path d='M58,214 V252 M74,214 V252' stroke='#e6dcc0' stroke-width='4'/><path d='M28,205 H104' stroke='#5f9a57' stroke-width='9' stroke-dasharray='12 3'/>", gizli=False, tik=True, alan=(28, 196, 74, 58))
    + g("odalar", f"<rect x='302' y='210' width='68' height='42' fill='#f4ecd4' stroke='{KOYU}' stroke-width='1.3'/><path d='M312,252 V234 Q319,224 326,234 V252 Z M346,252 V234 Q353,224 360,234 V252 Z' fill='#8a5a2e' stroke='{KOYU}'/><path d='M298,208 H374' stroke='#8a5a2e' stroke-width='7'/>", gizli=False, tik=True, alan=(300, 198, 74, 56))
    + e("mescit", 200, 278, "Mescid-i Nebevi", 16) + e("suffe", 66, 278, "Suffe", 17) + e("odalar", 318, 278, "odalar", 16) + g("ilim", koy(kitap("#e0565b"), 52, 188, 1.1) + koy(kitap("#2f9e6e"), 86, 188, 1.1)) + g("i1", ik(0) + ik(1)) + g("i2", ik(2) + ik(3)) + g("i3", ik(4) + ik(5)) + bant("ŞEHRİN MERKEZİNDE"), yer=244, gok="#4f7fae", cim="#d3b67c")

IZLE = {
    "baslik": "Medine'de yeni hayat nasıl kuruldu?",
    "hap": [{"i": 0, "c": "Muhacirlere yardım eden Medinelilere {ensar|müşrik} denir."}, {"i": 3, "c": "Mescid-i Nebevi'nin yapımı {yedi ay|üç yıl} sürdü."}],
    "bolumler": [
        {"baslik": "Medine'de kardeşlik", "sahne": KAR, "adimlar": [
            {"s": "Hazreti Muhammed'in düzenlemeleriyle Yesrib bir şehir oldu. Bu şehre Medinetü'r-Resul, yani Peygamber şehri de denildi.", "ac": ["ad"], "vurgu": ["ad"], "isaret": "ad"},
            {"s": "Mekke'den Medine'ye hicret eden Müslümanlara muhacir denir.", "kapa": ["ad"], "ac": ["e-muhacir"], "vurgu": ["muhacir"], "isaret": "muhacir"},
            {"s": "Muhacirlere yardım eden Medineli Müslümanlara ise ensar denir.", "ac": ["e-ensar"], "vurgu": ["ensar"], "isaret": "ensar"},
            {"s": "Hazreti Muhammed, ensar ile muhacir arasında kardeşlik kurdu. Buna muahat denir.", "ac": ["bag"], "vurgu": ["bag"], "isaret": "bag"},
            {"s": "Ensar; evini, yiyeceğini ve giyeceğini muhacir kardeşiyle paylaştı.", "kapa": ["bag"], "ac": ["hediye"], "yol": {"n": "hediye", "p": ["y-ver"]}, "isaret": None},
            {"s": "Kardeşler birlikte çalışacak, kazançları da ortak olacaktı.", "kapa": ["hediye"], "ac": ["ortak"], "vurgu": ["ortak"], "isaret": "ortak"},
            {"s": "Akılda kalsın: Kabilecilik yerine din kardeşliği önem kazandı.", "kapa": ["ortak"], "isaret": "t-bas"}],
         "ozet": [1, 2, 3],
         "ara": {"sonra": 2, "soru": "Muhacirler hangi tarafta? Dokun.", "hedef": "muhacir", "dokun": ["muhacir", "ensar"]},
         "sor": {"soru": "Ensar, muhacir kardeşleri için ne yaptı?", "secenekler": ["Evini ve yiyeceğini paylaştı", "Onlara pazarda mal sattı"], "dogru": 0, "ipucu": "Yiyecek ve giyecekten söz eden cümleyi hatırla."}},
        {"baslik": "Şehrin kuralları", "sahne": SOZ, "adimlar": [
            {"s": "Medine'de Evs ve Hazrec adlı iki Arap kabilesi vardı. Aralarında yıllardır süren bir düşmanlık bulunuyordu.", "ac": ["e-evs", "e-hazrec", "kavga"], "vurgu": ["kavga"], "isaret": "kavga"},
            {"s": "Hazreti Muhammed onları barıştırdı.", "kapa": ["kavga"], "ac": ["baris"], "vurgu": ["baris"], "isaret": "baris"},
            {"s": "Şehirde Yahudi kabileleri de yaşıyordu.", "ac": ["e-yahudi"], "vurgu": ["yahudi"], "isaret": "yahudi"},
            {"s": "Hazreti Muhammed, şehirdeki bütün inanç gruplarıyla yazılı bir anlaşma yaptı. Buna Medine Sözleşmesi denir.", "kapa": ["baris"], "ac": ["sozlesme"], "vurgu": ["sozlesme"], "isaret": "sozlesme"},
            {"s": "Bu sözleşme, şehirde yaşayan herkesin hak ve özgürlüklerini güvence altına aldı.", "ac": ["hak"], "vurgu": ["hak"], "isaret": "evs"},
            {"s": "Medine'ye bir saldırı olursa hepsi savunmada yardımlaşacaktı.", "kapa": ["hak"], "ac": ["sur"], "isaret": None},
            {"s": "Kitabımıza göre Müslümanlar sözleşmenin bütün şartlarına uydu. Yahudi kabileleri ise sözleşmeyi ihlal etti, yani ona uymadı.", "kapa": ["sur"], "vurgu": ["sozlesme"], "isaret": "sozlesme"},
            {"s": "Akılda kalsın: Sözleşmenin asıl amacı, şehrin güvenliğini sağlamaktı.", "isaret": "t-bas"}],
         "ozet": [1, 3, 4],
         "ara": {"sonra": 4, "soru": "Ortak kurallar nerede yazıyor? Dokun.", "hedef": "sozlesme", "dokun": ["sozlesme", "evs", "hazrec"], "gizle": ["hak"]},
         "sor": {"soru": "Sözleşme kimlerin haklarını güvence altına aldı?", "secenekler": ["Yalnız Müslümanların", "Şehirde yaşayan herkesin"], "dogru": 1, "ipucu": "Hak ve özgürlüklerden söz eden cümleyi hatırla."}},
        {"baslik": "Mescit yapılıyor", "sahne": MES, "adimlar": [
            {"s": "Müslümanların bir araya gelip ibadet edebileceği bir yer gerekiyordu.", "ac": ["ihtiyac"], "vurgu": ["ihtiyac"], "isaret": "ihtiyac"},
            {"s": "Mescit, Hazreti Muhammed'in devesinin ilk çöktüğü yere yapılacaktı.", "kapa": ["ihtiyac"], "ac": ["coken"], "vurgu": ["coken"], "isaret": None},
            {"s": "Bu arsa iki yetim kardeşindi. Onlar arsayı bağışlamak istediler.", "ac": ["sahip"], "vurgu": ["sahip"], "isaret": "sahip"},
            {"s": "Hazreti Muhammed bağışı kabul etmedi. Arsanın değerini Hazreti Ebu Bekir ödedi.", "kapa": ["sahip"], "ac": ["para"], "vurgu": ["para"], "isaret": "para"},
            {"s": "Hemen işe başlandı. Yapım yedi ay sürdü.", "kapa": ["para", "coken"], "ac": ["duvar", "ay7"], "vurgu": ["ay7"], "isaret": "ay7"},
            {"s": "Hazreti Muhammed'in kendisi de çalıştı. Böylece Mescid-i Nebevi tamamlandı.", "kapa": ["ay7"], "ac": ["cati", "e-mescit"], "vurgu": ["cati"], "isaret": "duvar"},
            {"s": "Akılda kalsın: Mescid-i Nebevi, Medine'deki işlerin merkezi olacaktı.", "isaret": "t-bas"}],
         "ozet": [1, 3, 5],
         "ara": {"sonra": 2, "soru": "Mescit nereye yapılacak? Dokun.", "hedef": "arsa", "dokun": ["arsa", "evler", "pazar"], "gizle": ["coken", "sahip"]},
         "sor": {"soru": "Mescidin arsası nasıl alındı?", "secenekler": ["Değeri ödenerek", "Bağış kabul edilerek"], "dogru": 0, "ipucu": "Hazreti Ebu Bekir'den söz eden cümleyi hatırla."}},
        {"baslik": "Şehrin merkezinde", "sahne": ISL, "adimlar": [
            {"s": "Mescidin bitişiğine Suffe adı verilen bir bölüm yapıldı.", "ac": ["e-mescit", "e-suffe"], "vurgu": ["suffe"], "isaret": "suffe"},
            {"s": "Kalacak yeri olmayanlar ve ilim öğrenmek isteyenler burada kaldı.", "ac": ["ilim"], "vurgu": ["ilim"], "isaret": "ilim"},
            {"s": "Hazreti Muhammed ve ailesi için de mescide bitişik odalar yapıldı.", "ac": ["e-odalar"], "vurgu": ["odalar"], "isaret": "odalar"},
            {"s": "Mescitte namaz kılınıyor, eğitim yapılıyordu.", "kapa": ["ilim"], "ac": ["i1"], "vurgu": ["i1"], "isaret": "i1"},
            {"s": "Yaralılar tedavi ediliyor, davalar görülüyordu.", "ac": ["i2"], "vurgu": ["i2"], "isaret": "i2"},
            {"s": "Önemli kararlar burada alınıyor, elçiler de burada ağırlanıyordu.", "ac": ["i3"], "vurgu": ["i3"], "isaret": "i3"},
            {"s": "Akılda kalsın: Suffe'de kalanların çoğu muhacirdi.", "kapa": ["i1", "i2", "i3"], "isaret": "t-bas"}],
         "ozet": [0, 3, 4, 5],
         "ara": {"sonra": 2, "soru": "İlim öğrenmek isteyenler nerede kaldı? Dokun.", "hedef": "suffe", "dokun": ["suffe", "mescit", "odalar"], "gizle": ["ilim"]},
         "sor": {"soru": "Mescid-i Nebevi ne için kullanılıyordu?", "secenekler": ["Yalnız namaz kılmak için", "Namaz ve başka birçok iş için"], "dogru": 1, "ipucu": "Yaralılardan ve elçilerden söz eden cümleleri hatırla."}},
    ],
    "kartlar": {
        "Muhacir": {"bolum": 0, "kadar": 2, "vurgu": ["muhacir"], "klip": [1, 3]},
        "Ensar": {"bolum": 0, "kadar": 3, "vurgu": ["ensar"], "klip": [2, 5]},
        "Muahat": {"bolum": 0, "kadar": 4, "vurgu": ["bag"], "klip": [3, 6]},
        "Medine Sözleşmesi": {"bolum": 1, "kadar": 4, "vurgu": ["sozlesme"], "klip": [3, 6]},
        "Mescid-i Nebevi": {"bolum": 2, "kadar": 6, "vurgu": ["duvar"], "klip": [1, 6]},
        "Suffe": {"bolum": 3, "kadar": 2, "vurgu": ["suffe"], "klip": [0, 2]},
    },
}
