"""⚡ Hızlı, animasyonsuz konu verisi: Matematik 2. dönem u8k1, u8k4 (27 Aralık 2026). Yaz: python3 -I araclar/hizli/uret.py mat2 u8k1 u8k4 (araclar/mat2/u8.py de çağırır)
Biçim: araclar/hizli/tr1.py. Örnekler bizimdir, kitaptan alınmadı."""
KONU = {
 "u8k1": {
  "ara": {
   "Terim": ("e", "Bu ifadenin son terimi hangisi?", "2p + 5k − 7 ifadesinde: {5k} · {+−7} · {7}"),
   "Gizli 1": ("e", "Hangisinin önünde gizli bir 1 var?", "{3t} · {+t} · {8t}"),
   "Benzer Terim": ("e", "Hangisi 9n ile benzer terimdir?", "{9p} · {n²} · {+−2n}"),
  },
  "hap": [(1, "+ ve − ile ayrılan her parçaya {terim|değişken} denir."), (4, "Harf içermeyen terime {sabit terim|katsayı} denir.")],
 },
 "u8k4": {
  "ara": {
   "Ortak Çarpanı Bulma": ("e", "10x ile 15 hangi sayıya birlikte bölünür?", "Deneyelim: {2} · {+5} · {10}"),
   "Dağıtarak Kontrol Et": ("e", "Kontrol için parantezi nasıl açarız?", "2(k + 8) için: {2k + 8} · {+2k + 16}"),
   "İşlem Önceliği": ("e", "Önce hangisini yaparız?", "9 − 2 · 3n işleminde: {9 − 2} · {+2 · 3n}"),
  },
  "hap": [(1, "Ortak çarpanı parantezin {dışına|içine} yaz."), (4, "Çarpma ve bölme, toplama ve çıkarmadan {önce|sonra} yapılır.")],
 },
}
