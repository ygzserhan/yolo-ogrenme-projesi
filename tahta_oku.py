import time
import mss
import numpy as np
import cv2
import easyocr
import pyautogui

# --- Oyunun sabit kordinatlari (koordinat_bul.py ile bulundu) ---
ISIM_KUTUSU = (430, 676)
BASLA_BUTONU = (695, 673)
GRID_SOL_UST = (255, 564)
GRID_SAG_ALT = (701, 1016)

GRID_GENISLIK = GRID_SAG_ALT[0] - GRID_SOL_UST[0]
GRID_YUKSEKLIK = GRID_SAG_ALT[1] - GRID_SOL_UST[1]

HUCRE_GENISLIK = GRID_GENISLIK / 4
HUCRE_YUKSEKLIK = GRID_YUKSEKLIK / 4

reader = easyocr.Reader(['en'])


def oyunu_baslat(isim="Bot"):
    """Sayfayi yeniler (bastan basla ekranina doner), isim yazar, basla butonuna basar."""
    pyautogui.hotkey('f5')
    time.sleep(2)

    pyautogui.click(ISIM_KUTUSU)
    time.sleep(0.3)
    pyautogui.typewrite(isim, interval=0.05)
    time.sleep(0.3)
    pyautogui.click(BASLA_BUTONU)
    time.sleep(1.5)


def tahtayi_oku(debug_kaydet=False):
    with mss.mss() as sct:
        bolge = {
            "left": GRID_SOL_UST[0],
            "top": GRID_SOL_UST[1],
            "width": GRID_GENISLIK,
            "height": GRID_YUKSEKLIK,
        }
        ekran_goruntusu = sct.grab(bolge)
        frame = np.array(ekran_goruntusu)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

    tahta = [[0, 0, 0, 0] for _ in range(4)]
    pad = 8  # hucre kenarliklarini (border) disarida birakmak icin ic bosluk

    for satir in range(4):
        for sutun in range(4):
            x1 = int(sutun * HUCRE_GENISLIK) + pad
            y1 = int(satir * HUCRE_YUKSEKLIK) + pad
            x2 = int((sutun + 1) * HUCRE_GENISLIK) - pad
            y2 = int((satir + 1) * HUCRE_YUKSEKLIK) - pad

            hucre = frame[y1:y2, x1:x2]
            if hucre.size == 0:
                continue

            # hucreyi buyuterek OCR'in isini kolaylastiriyoruz
            hucre_buyuk = cv2.resize(hucre, None, fx=4, fy=4, interpolation=cv2.INTER_LANCZOS4)

            sonuclar = reader.readtext(hucre_buyuk, allowlist='0123456789')

            if sonuclar:
                # birden fazla parca okunursa en yuksek guvenli olani al
                en_iyi = max(sonuclar, key=lambda s: s[2])
                metin = en_iyi[1].strip()
                if metin.isdigit():
                    tahta[satir][sutun] = int(metin)

    if debug_kaydet:
        cv2.imwrite("yakalanan_grid.png", frame)
        print("Yakalanan goruntu 'yakalanan_grid.png' olarak kaydedildi, ac ve kontrol et.")

    return frame, tahta


if __name__ == "__main__":
    print("3 saniye icinde tarayicidaki oyun sekmesine gec...")
    time.sleep(3)

    oyunu_baslat("Bot")

    frame, tahta = tahtayi_oku(debug_kaydet=True)

    print("Okunan Tahta:")
    for satir in tahta:
        print(satir)