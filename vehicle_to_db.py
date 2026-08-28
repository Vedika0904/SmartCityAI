import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "smartcity.settings")
django.setup()

from ultralytics import YOLO
import cv2

from dashboard.models import CameraData

model = YOLO("yolov8n.pt")

video_path = "static/videos/camera1.mp4"

cap = cv2.VideoCapture(video_path)

cars = 0
buses = 0
trucks = 0
motorcycles = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    for box in results[0].boxes:
        cls = int(box.cls[0])

        name = model.names[cls]

        if name == "car":
            cars += 1

        elif name == "bus":
            buses += 1

        elif name == "truck":
            trucks += 1

        elif name == "motorcycle":
            motorcycles += 1

cap.release()

total = cars + buses + trucks + motorcycles

if total < 50:
    status = "LOW"
elif total < 150:
    status = "MEDIUM"
else:
    status = "HIGH"

CameraData.objects.update_or_create(
    camera_name="Camera 1",
    defaults={
        "cars": cars,
        "buses": buses,
        "trucks": trucks,
        "motorcycles": motorcycles,
        "total_vehicles": total,
        "traffic_status": status,
    }
)

print("Data Saved Successfully")
print("Cars:", cars)
print("Buses:", buses)
print("Trucks:", trucks)
print("Motorcycles:", motorcycles)
print("Traffic Status:", status)