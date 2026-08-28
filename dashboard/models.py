from django.db import models


class TrafficData(models.Model):
    cars = models.IntegerField(default=0)
    buses = models.IntegerField(default=0)
    trucks = models.IntegerField(default=0)
    motorcycles = models.IntegerField(default=0)
    total_vehicles = models.IntegerField(default=0)
    traffic_status = models.CharField(max_length=20, default="LOW")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.total_vehicles} Vehicles - {self.traffic_status}"


class CameraData(models.Model):
    camera_name = models.CharField(max_length=50)

    cars = models.IntegerField(default=0)
    buses = models.IntegerField(default=0)
    trucks = models.IntegerField(default=0)
    motorcycles = models.IntegerField(default=0)

    total_vehicles = models.IntegerField(default=0)

    traffic_status = models.CharField(
        max_length=20,
        default="LOW"
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.camera_name