import pyautogui
import time
import random
import numpy as np
import easyocr
from difflib import SequenceMatcher
from PIL import Image

reader = easyocr.Reader(['tr'])

TAHMIN_KUTUSU = (866, 352)
TAHMIN_ET_BUTONU = (1063, 348)
FEEDBACK_SOL_UST = (769, 279)
FEEDBACK_SAG_ALT = (1152, 296)
ADINIZ_KUTUSU = (873, 575)
KAYDET_BUTONU = (1065, 568)


def benzerlik(a, b):
    return SequenceMatcher(None, a, b).ratio()


def geri_bildirimi_oku():
    x1, y1 = FEEDBACK_SOL_UST
    x2, y2 = FEEDBACK_SAG_ALT
    pad_x = 150
    pad_y = 15
    screenshot = pyautogui.screenshot(
        region=(x1 - pad_x, y1 - pad_y, (x2 - x1) + pad_x * 2, (y2 - y1) + pad_y * 2)
    )
    buyutulmus = screenshot.resize((screenshot.width * 3, screenshot.height * 3), Image.LANCZOS)
    sonuc = reader.readtext(np.array(buyutulmus), detail=0)
    return " ".join(sonuc).lower()


def tahmin_gir(sayi):
    pyautogui.click(TAHMIN_KUTUSU)
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    pyautogui.typewrite(str(sayi))
    pyautogui.click(TAHMIN_ET_BUTONU)
    time.sleep(1)


low, high = 1, 100
tahmin = (low + high) // 2
deneme = 0
max_deneme = 20

while deneme < max_deneme:
    deneme += 1
    print(f"Deneme {deneme}: {tahmin} tahmin ediliyor...")
    tahmin_gir(tahmin)

    metin = geri_bildirimi_oku()
    print(f"Okunan metin: {metin}")

    if any(kelime in metin for kelime in ["buldun", "harika", "denemede"]):
        print("Dogru sayi bulundu!")
        break

    dusur_skoru = benzerlik(metin, "cok yukari ciktin dusur")
    yukselt_skoru = benzerlik(metin, "cok asagida kaldin yukselt")

    if dusur_skoru > yukselt_skoru:
        high = tahmin - 1
    else:
        low = tahmin + 1

    tahmin = (low + high) // 2

time.sleep(1)
pyautogui.click(ADINIZ_KUTUSU)
isim = "Bot" + str(random.randint(1, 999))
pyautogui.typewrite(isim)
pyautogui.click(KAYDET_BUTONU)

print(f"Skor '{isim}' adiyla kaydedildi.")