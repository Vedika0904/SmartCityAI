from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture("static/videos/camera1.mp4")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    frame = results[0].plot()

    cv2.imshow("Vehicle Detection", frame)

    if cv2.waitKey(1) == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()