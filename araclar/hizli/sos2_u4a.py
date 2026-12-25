"""⚡ Hızlı, animasyonsuz konu verisi: Sosyal 2. dönem u4k1, u4k4 (26 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py sos2 u4k1 u4k4
Biçim: araclar/hizli/tr1.py. Cümleler kitaptan değil, bizim yazdığımız gündelik örnekler."""
KONU = {
 "u4k1": {
  "ara": {
   "Cumhuriyet": ("e", "Hangi cümlede temsilci seçiliyor?", "{Babam pazardan elma aldı.} {+Annem sandığa gidip oy verdi.} {Ablam konsere bilet buldu.}"),
   "Atatürk Milliyetçiliği": ("e", "Kim herkese eşit davranıyor?", "{Mert yalnız kendi köyünden olanla oynuyor.} {+Ece takıma isteyen herkesi alıyor.} {Can farklı konuşanla alay ediyor.}"),
   "Tamamlayıcı Nitelik": ("e", "Dayanışma hangi davranışta var?", "{+Sınıf, hasta arkadaşının notlarını tamamladı.} {Kaan sırasını kimseyle paylaşmadı.} {Derya eve tek başına yürüdü.}"),
  },
  "hap": [(0, "Anayasa, devletin temel {yasasıdır|binasıdır}."), (2, "Cumhuriyette egemenlik {milletindir|padişahındır}.")],
 },
 "u4k4": {
  "ara": {
   "Yargıtay": ("e", "İki kişi arasındaki sorun hangisi?", "{+Kiracı ile ev sahibi anlaşamadı.} {Mehmet Bey valiliğin kararına itiraz etti.} {Meclis yeni bir kanun yaptı.}"),
   "Danıştay": ("e", "Hangi olayda taraflardan biri devlet?", "{Oya, çarptığı arabanın sahibiyle tartıştı.} {İki kardeş tarlayı paylaşamadı.} {+Öğretmen, bakanlığın verdiği atama kararına itiraz etti.}"),
   "Cumhurbaşkanlığı Hükûmet Sistemi": ("e", "Hangi haber bu sisteme uyar?", "{Başbakan yeni bakanlarını açıkladı.} {Cumhurbaşkanını milletvekilleri seçti.} {+Seçmenler bir günde iki seçim için oy verdi.}"),
  },
  "hap": [(1, "Yargıtay, {kişiler|ülkeler} arasındaki davaların en üst mahkemesidir."), (3, "Cumhurbaşkanlığı Hükûmet Sistemi'nde cumhurbaşkanını {halk|Meclis} seçer.")],
 },
}
