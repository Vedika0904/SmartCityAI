from django.contrib import admin
from .models import TrafficData, CameraData

admin.site.register(TrafficData)
admin.site.register(CameraData)