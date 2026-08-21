import cv2
import numpy as np
import mss
from ultralytics import YOLO

model = YOLO("yolo26n.pt")

sct = mss.mss()
monitor = sct.monitors[1]

while True:
    screenshot = sct.grab(monitor)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

    results = model(frame, verbose=False)
    annotated = results[0].plot()

    annotated = cv2.resize(annotated, (960, 540))
    cv2.imshow("Ekran Tespiti", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()