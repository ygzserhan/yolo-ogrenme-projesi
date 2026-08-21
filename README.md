# YOLO Öğrenme ve Proje Geliştirme Yolculuğu

Bu repo, YOLO (You Only Look Once) nesne tespitini sıfırdan öğrenmek amacıyla
başlayan ve zamanla genişleyen bir dizi projeyi içeriyor: temel çıkarımdan özel
model eğitimine, poz tahmininden bir web arayüzüne, oradan da ekran otomasyonu
ile çalışan iki oyun botuna kadar.

## Ortam

- İşletim sistemi: Windows
- Python: 3.14.6
- GPU: NVIDIA GeForce RTX 5050 Laptop GPU (CUDA 12.8)
- Sanal ortam: `venv` (`venv\Scripts\activate` ile aktive edilir)

Kurulum:
```
python -m venv venv
venv\Scripts\activate
pip install ultralytics opencv-python torch torchvision --index-url https://download.pytorch.org/whl/cu128
pip install onnx onnxruntime onnxslim flask mss pyautogui easyocr lap
```

> Not: `torch`/`torchvision` GPU olmadan da (`pip install torch torchvision`) kurulabilir,
> sadece eğitim/çıkarım CPU üzerinde daha yavaş çalışır.

---

## 1. Temel YOLO Kullanımı

| Dosya | Ne yapar | Nasıl çalıştırılır |
|---|---|---|
| `ilk_test.py` | Hazır `yolo11n.pt` modeliyle örnek bir görsel üzerinde ilk çıkarım testi. | `python ilk_test.py` |
| `webcam_test.py` | YOLO'suz, sade bir OpenCV webcam döngüsü (temel `cv2` alıştırması). | `python webcam_test.py` — çıkmak için `q` |
| `yolo_webcam.py` | Canlı webcam görüntüsü üzerinde YOLO nesne tespiti, manuel kutu/etiket çizimi. | `python yolo_webcam.py` |
| `yolo_sayac.py` | `model.track(persist=True)` ile takip + çizgi geçişine göre giriş/çıkış sayacı, sonucu `cikti.mp4`'e kaydeder. | `python yolo_sayac.py` |

## 2. Özel Model Eğitimi — Künye/Bileklik Tespiti

| Dosya | Ne yapar | Nasıl çalıştırılır |
|---|---|---|
| `foto_cek.py` | Webcam'den `veri/` klasörüne eğitim fotoğrafı çeker (`s`: kaydet, `q`: çık). | `python foto_cek.py` |
| `egitim.py` | Roboflow'dan export edilen `dataset/` üzerinde YOLO11n eğitimi. | `python egitim.py` |
| `egitim_yolo26.py` | Aynı veri setiyle YOLO26n eğitimi (karşılaştırma için). | `python egitim_yolo26.py` |
| `test_kunye.py` | Eğitilmiş modeli webcam üzerinde canlı test eder (`conf_threshold=0.5` filtresiyle). | `python test_kunye.py` |
| `export_onnx.py` | Eğitilmiş `best.pt` modelini ONNX formatına çevirir. | `python export_onnx.py` |

**Sonuçlar** (44 fotoğraflık küçük bir veri setiyle, `dataset/data.yaml`):

| Model | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO11n (`train-8`) | 0.767 | 0.473 | 0.621 | 0.894 |
| YOLO26n (`train-9`) | 0.783 | **0.516** | **0.787** | 0.673 |

YOLO26, aynı küçük veri setinde belirgin şekilde daha az yanlış pozitif üretiyor
(precision farkı), bu yüzden bu projede varsayılan model YOLO26.

## 3. Poz Tahmini

| Dosya | Ne yapar | Nasıl çalıştırılır |
|---|---|---|
| `webcam_pose.py` | Hazır `yolo26n-pose.pt` ile 17 noktalı (COCO keypoints) canlı iskelet tespiti. | `python webcam_pose.py` |
| `kol_sayaci.py` | Omuz/bilek y-koordinatı karşılaştırmasıyla (durum makinesi mantığıyla) sağ+sol kol kaldırma tekrar sayacı. | `python kol_sayaci.py` |

## 4. Segmentasyon (keşif)

| Dosya | Ne yapar | Nasıl çalıştırılır |
|---|---|---|
| `webcam_segment.py` | Hazır `yolo26n-seg.pt` (COCO 80 sınıf) ile canlı segmentasyon denemesi. Künyeyi tanımaz — bunun için özel eğitim gerekir (henüz yapılmadı). | `python webcam_segment.py` |

## 5. Web Arayüzü

| Dosya | Ne yapar | Nasıl çalıştırılır |
|---|---|---|
| `app.py` + `templates/index.html` | Fotoğraf yükleyip künye tespiti sonucunu tarayıcıda gösteren basit Flask uygulaması. | `python app.py` → `http://127.0.0.1:5000` |

## 6. Ekran Otomasyonu / Oyun Botları

| Dosya | Ne yapar | Nasıl çalıştırılır |
|---|---|---|
| `screen_detect.py` | `mss` ile ekran görüntüsü alıp YOLO26 (COCO 80 sınıf) ile canlı ekran tespiti — keşif amaçlı. | `python screen_detect.py` |
| `koordinat_bul.py` | Yardımcı araç: 5 saniye bekler, farenin o anki ekran koordinatını yazdırır. Diğer botların koordinatlarını bulmak için kullanılır. | `python koordinat_bul.py` |
| `sayi_botu.py` | Yazarın kendi web sitesindeki bir sayı tahmin oyununu OCR (`easyocr`) + **ikili arama** ile otomatik oynar, kazanınca skor kaydeder. | `python sayi_botu.py` |
| `mantik_2048.py` | 2048'in kayma/birleşme mantığı — saf Python fonksiyonları, ekrana dokunmaz. | (doğrudan çalıştırılmaz, diğer dosyalar tarafından import edilir) |
| `2048_ai.py` | **Expectimax arama algoritması** — en iyi hamleyi hesaplar (max node + rastgele taş düşmesini temsil eden chance node). | `python 2048_ai.py` (küçük bir test tahtasında dener) |
| `2048_bot.py` | Hepsini birleştiren ana döngü: ekranı okur, `2048_ai.py` ile hamle seçer, tuşa basar. | `python 2048_bot.py` |

---

## ⚠️ Ekran boyutu ve hedef site bağımlılığı

`sayi_botu.py` ve `2048_bot.py`/`tahta_oku.py`, ekran görüntüsü + sabit piksel
koordinatlarına dayanan bir yöntemle çalışıyor (yapay zeka/OCR modeli değil,
`pyautogui`/`mss` kütüphaneleri). Bu yüzden:

- **Koordinatlar, yazarın kendi ekranına ve kendi tarayıcı penceresi
  boyutuna göre sabitlenmiş.** Farklı bir ekran çözünürlüğünde, farklı bir
  Windows ölçekleme ayarında (%100/%125/%150 gibi) veya tarayıcı penceresi
  farklı boyutta/konumda açıksa bu koordinatlar **doğru yeri işaret etmez**.
- `sayi_botu.py` yazarın kendi (herkese açık olmayan) sayı tahmin oyununu
  hedefliyor — bu haliyle başka birinin bilgisayarında **çalışmaz**, çünkü
  hedef site zaten herkesin erişimine açık değil.
- `2048_bot.py` de benzer şekilde yazarın kendi 2048 sayfasını hedefliyor.
  Herkese açık bir 2048 klonuna (örn. `https://play2048.co`) yöneltilirse
  çalışabilir, ama yine koordinatların o kişinin ekranına göre yeniden
  bulunması gerekir.

### Farklı bir bilgisayarda nasıl ayarlanır

1. `koordinat_bul.py`'yi çalıştır: `python koordinat_bul.py`
2. Script 5 saniye bekler — bu süre içinde farenin imlecini istediğin
   noktaya (örneğin oyun tahtasının sol-üst köşesine) götür.
3. Script o anki `(x, y)` koordinatını yazdırır.
4. İlgili botun dosyasının en üstünde sabit olarak tanımlanmış değişkenleri
   (örneğin `2048_bot.py`/`tahta_oku.py` içinde `GRID_SOL_UST`,
   `GRID_SAG_ALT`; `sayi_botu.py` içinde `TAHMIN_KUTUSU`,
   `TAHMIN_ET_BUTONU` gibi) kendi bulduğun değerlerle değiştir.
5. `2048_bot.py` için gereken 2 nokta: grid'in sol-üst ve sağ-alt köşesi.
   `sayi_botu.py` için gereken noktalar dosyanın başındaki yorum
   satırlarında hangi elemana denk geldiği belirtilerek listelenmiş.
6. Hedef siteyi de kendi durumuna göre değiştirebilirsin — `2048_bot.py`
   için herkese açık bir alternatif `https://play2048.co`.

Bu iki bot, "ekrana bakıp otomatik oynayan bir yapay zeka botu nasıl
yazılır" sorusunun cevabını gösteren birer örnek olarak düşünülmeli —
kopyala-çalıştır bir araç olarak değil, üzerine kendi hedefini
koyabileceğin bir şablon olarak.

---

## GitHub'a yükleme

Aşağıdaki adımlar `yolo_proje` klasörünü olduğu gibi bir GitHub reposuna
dönüştürür.

**1. Bu README'yi ve `.gitignore`'ı klasöre koy.** (Bu mesajla birlikte
gönderilen `README.md` ve `.gitignore` dosyalarını `yolo_proje` klasörünün
içine kopyala, üzerine yaz.)

**2. Kişisel/özel içerikleri gözden geçir.** `veri/` klasöründe kendi
fotoğrafların var (bileğin/künyen görünüyor) — bunları herkese açık bir
repoda paylaşmak istemeyebilirsin. Üç seçeneğin var: (a) `.gitignore`'a
zaten eklendi, yani commit'e dahil olmayacaklar, (b) GitHub'da repoyu
**private** (özel) oluşturup yine de dahil edebilirsin, (c) istersen
`.gitignore`'dan o satırı silip bilerek public'e ekleyebilirsin. Karar
sana kalmış.

**3. Git kurulu mu kontrol et:**
```
git --version
```
Yoksa git-scm.com'dan indirip kur.

**4. GitHub'da yeni repo oluştur:** github.com/new → repo adı (örn.
`yolo-ogrenme-projesi`) → **README/gitignore/license ekleme** (bizde zaten
var) → "Create repository".

**5. Yerelde başlat ve gönder** (`yolo_proje` klasöründeyken):
```
cd C:\Users\serha\OneDrive\Desktop\yolo_proje
git init
git add .
git commit -m "YOLO ogrenme yolculugu: tespit, egitim, poz tahmini, web arayuzu, oyun botlari"
git branch -M main
git remote add origin <GitHub'ın sana verdiği repo adresi>
git push -u origin main
```

Bittiğinde repo linkini paylaş, birlikte kontrol edelim.
