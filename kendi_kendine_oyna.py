import random
import time
from mantik_2048 import hamle_yap
from importlib import import_module
mod = import_module("2048_ai")


def bos_tasi_sec(tahta):
    bosluklar = [(r, c) for r in range(4) for c in range(4) if tahta[r][c] == 0]
    r, c = random.choice(bosluklar)
    deger = 2 if random.random() < 0.9 else 4
    tahta[r][c] = deger
    return tahta


def yeni_oyun():
    tahta = [[0] * 4 for _ in range(4)]
    bos_tasi_sec(tahta)
    bos_tasi_sec(tahta)
    return tahta


tahta = yeni_oyun()
skor = 0
hamle_sayisi = 0
baslangic = time.time()

while True:
    en_iyi = mod.en_iyi_hamleyi_bul(tahta)
    if en_iyi is None:
        break
    yeni_tahta, degisti, kazanilan = hamle_yap(tahta, en_iyi)
    if not degisti:
        break
    skor += kazanilan
    tahta = yeni_tahta
    bos_tasi_sec(tahta)
    hamle_sayisi += 1
    if hamle_sayisi % 200 == 0:
        print(f"{hamle_sayisi} hamle, skor={skor}, max tas={max(max(satir) for satir in tahta)}")

sure = time.time() - baslangic
print("\n--- OYUN BITTI ---")
print("Toplam hamle:", hamle_sayisi)
print("Skor:", skor)
print("En buyuk tas:", max(max(satir) for satir in tahta))
print(f"Sure: {sure:.1f} saniye")
for satir in tahta:
    print(satir)