import cv2
from ultralytics import YOLO

model = YOLO("yolo26n-pose.pt")

cap = cv2.VideoCapture(0)

count_right = 0
count_left = 0
right_up = False
left_up = False

RIGHT_SHOULDER, RIGHT_WRIST = 6, 10
LEFT_SHOULDER, LEFT_WRIST = 5, 9

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, verbose=False)
    annotated = results[0].plot()

    if results[0].keypoints is not None and len(results[0].keypoints.xy) > 0:
        kpts = results[0].keypoints.xy[0]

        r_shoulder_y = kpts[RIGHT_SHOULDER][1]
        r_wrist_y = kpts[RIGHT_WRIST][1]
        l_shoulder_y = kpts[LEFT_SHOULDER][1]
        l_wrist_y = kpts[LEFT_WRIST][1]

        if r_wrist_y > 0 and r_shoulder_y > 0:
            if r_wrist_y < r_shoulder_y and not right_up:
                right_up = True
                count_right += 1
            elif r_wrist_y > r_shoulder_y:
                right_up = False

        if l_wrist_y > 0 and l_shoulder_y > 0:
            if l_wrist_y < l_shoulder_y and not left_up:
                left_up = True
                count_left += 1
            elif l_wrist_y > l_shoulder_y:
                left_up = False

    cv2.putText(annotated, f"Sag: {count_right}  Sol: {count_left}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

    cv2.imshow("Kol Kaldirma Sayaci", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()