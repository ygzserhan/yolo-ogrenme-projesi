import time
from importlib import import_module

from mantik_2048 import hamle_yap
from tahta_oku import oyunu_baslat, tahtayi_oku
import pyautogui

ai = import_module("2048_ai")

YON_TUS_ESLESTIRME = {
    "sol": "left",
    "sag": "right",
    "yukari": "up",
    "asagi": "down",
}


def bot_calistir(maks_hamle=2000):
    print("3 saniye icinde tarayicidaki oyun sekmesine gec...")
    time.sleep(3)

    oyunu_baslat("Bot")

    onceki_tahta = None
    ayni_tahta_sayaci = 0

    for hamle_no in range(1, maks_hamle + 1):
        _, tahta = tahtayi_oku()

        if tahta == onceki_tahta:
            ayni_tahta_sayaci += 1
        else:
            ayni_tahta_sayaci = 0
        onceki_tahta = tahta

        if ayni_tahta_sayaci >= 5:
            print("Tahta 5 hamledir degismiyor, oyun bitmis olabilir. Duruluyor.")
            break

        yon = ai.en_iyi_hamleyi_bul(tahta)
        if yon is None:
            print("Oynanabilir hamle kalmadi. Oyun bitti.")
            break

        pyautogui.press(YON_TUS_ESLESTIRME[yon])
        time.sleep(0.2)  # kayma/birlesme animasyonunun bitmesini bekle

        if hamle_no % 20 == 0:
            max_tas = max(max(satir) for satir in tahta)
            print(f"{hamle_no}. hamle | yon={yon} | max tas={max_tas}")

    _, son_tahta = tahtayi_oku(debug_kaydet=True)
    print("\n--- BITTI ---")
    print("En buyuk tas:", max(max(satir) for satir in son_tahta))
    for satir in son_tahta:
        print(satir)


if __name__ == "__main__":
    bot_calistir()