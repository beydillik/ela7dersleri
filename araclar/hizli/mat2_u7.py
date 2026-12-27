"""⚡ Hızlı, animasyonsuz konu verisi: Matematik 2. dönem u7k2, u7k3 (27 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py mat2 u7k2 u7k3 (araclar/mat2/u7.py de çağırır)
Biçim: araclar/hizli/tr1.py. Örnekler bizimdir, kitaptan alınmadı."""
KONU = {
 "u7k2": {
  "ara": {
   "Tümleyen Olay": ("e", "Vişne çekmenin tümleyenine dokun, hangisi?", "Kâsede üç şeker var. {Vişne çekmek} · {+Limon ya da nane çekmek} · {Yalnız nane çekmek}"),
   "Toplam 1": ("e", "Hangi ikili tümleyen olabilir?", "{0,2 ile 0,6} · {+0,4 ile 0,6} · {0,5 ile 0,6}"),
   "Yüzdeyle ve Ondalıkla": ("e", "Otobüse yetişememe olasılığı hangisi?", "Yetişme olasılığı %80. Yetişememe olasılığı: {%80} · {+%20} · {%120}"),
  },
  "hap": [(2, "Olay ile tümleyeninin olasılıkları toplamı {1'dir|2'dir}."), (5, "Olasılık 0'dan küçük, {1'den|100'den} büyük olamaz.")],
 },
 "u7k3": {
  "ara": {
   "Eşit Olasılıklı Olaylar": ("e", "Hangi iki rengin şansı aynı?", "4 mor, 4 bej, 9 gri düğme: {+Mor ile bej} · {Mor ile gri} · {Bej ile gri}"),
   "Çıktı Sayısı Farklıysa": ("e", "Hangisinin gelmesi daha olası?", "Kavanozda {3 fıstık} ve {+11 badem} var."),
   "Her Zaman %50 Değil": ("e", "Paydaya hangi sayı yazılır?", "Kutuda {2 kırmızı}, {2 yeşil}, {2 mor} kalem var; hepsi {+6 kalem}."),
  },
  "hap": [(1, "Çıktısı {çok|az} olan olay daha olasıdır."), (4, "Olasılığın paydasına {bütün|istenen} çıktı sayısı yazılır.")],
 },
}
