import cv2
import os

save_dir = "veri"
os.makedirs(save_dir, exist_ok=True)

cap = cv2.VideoCapture(0)
img_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Foto Cek - s: kaydet, q: cik", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        img_count += 1
        filename = os.path.join(save_dir, f"kunye_{img_count}.jpg")
        cv2.imwrite(filename, frame)
        print(f"Kaydedildi: {filename}")

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print(f"Toplam {img_count} foto cekildi.")