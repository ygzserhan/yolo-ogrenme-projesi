import time
from mantik_2048 import hamle_yap

YONLER = ["sol", "sag", "yukari", "asagi"]

# koseye dogru katlanarak artan "yilan" agirlik matrisi.
# amac: en buyuk tasi sol-ust kosede tutup, komsu hucreleri de buyukten
# kucuge siralı (yilan gibi) dizmeyi tesvik etmek.
AGIRLIK_MATRISI = [
    [65536, 32768, 16384, 8192],
    [512,   1024,  2048,  4096],
    [256,   128,   64,    32],
    [2,     4,     8,     16],
]


def bos_hucreler(tahta):
    return [(r, c) for r in range(4) for c in range(4) if tahta[r][c] == 0]


def hucreye_koy(tahta, r, c, deger):
    yeni = [satir[:] for satir in tahta]
    yeni[r][c] = deger
    return yeni


def degerlendir(tahta):
    puan = 0
    for r in range(4):
        for c in range(4):
            puan += tahta[r][c] * AGIRLIK_MATRISI[r][c]
    # bos hucre sayisi da onemli: ne kadar cok bos alan, o kadar rahat hareket
    puan += len(bos_hucreler(tahta)) * 10000
    return puan


def expectimax(tahta, derinlik, max_seviyesi_mi):
    if derinlik == 0:
        return degerlendir(tahta)

    if max_seviyesi_mi:
        # bizim sira: 4 yonden en iyisini sec
        en_iyi = float('-inf')
        oynanabilir_hamle_var_mi = False
        for yon in YONLER:
            yeni_tahta, degisti_mi, _ = hamle_yap(tahta, yon)
            if not degisti_mi:
                continue
            oynanabilir_hamle_var_mi = True
            deger = expectimax(yeni_tahta, derinlik - 1, False)
            en_iyi = max(en_iyi, deger)
        if not oynanabilir_hamle_var_mi:
            return degerlendir(tahta)  # oyun bitti, hic hamle yok
        return en_iyi
    else:
        # oyunun sirasi: rastgele bir bos hucreye 2 (%90) ya da 4 (%10) dusuyor
        bosluklar = bos_hucreler(tahta)
        if not bosluklar:
            return degerlendir(tahta)
        toplam = 0
        for (r, c) in bosluklar:
            for deger, olasilik in [(2, 0.9), (4, 0.1)]:
                yeni_tahta = hucreye_koy(tahta, r, c, deger)
                toplam += olasilik * expectimax(yeni_tahta, derinlik - 1, True)
        return toplam / len(bosluklar)


def dinamik_derinlik(tahta):
    """Bos hucre azaldikca (oyun zorlastikca) daha derin ara,
    cok bos hucre varken sigda kal (performans icin)."""
    bos_sayisi = len(bos_hucreler(tahta))
    if bos_sayisi <= 4:
        return 4
    elif bos_sayisi <= 8:
        return 3
    else:
        return 2


def en_iyi_hamleyi_bul(tahta):
    derinlik = dinamik_derinlik(tahta)
    en_iyi_yon = None
    en_iyi_deger = float('-inf')
    for yon in YONLER:
        yeni_tahta, degisti_mi, _ = hamle_yap(tahta, yon)
        if not degisti_mi:
            continue
        deger = expectimax(yeni_tahta, derinlik - 1, False)
        if deger > en_iyi_deger:
            en_iyi_deger = deger
            en_iyi_yon = yon
    return en_iyi_yon


if __name__ == "__main__":
    test_tahta = [
        [8, 4, 2, 0],
        [16, 0, 0, 0],
        [2, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    baslangic = time.time()
    hamle = en_iyi_hamleyi_bul(test_tahta)
    sure = time.time() - baslangic
    print("Onerilen hamle:", hamle, f"({sure:.3f} saniye)")