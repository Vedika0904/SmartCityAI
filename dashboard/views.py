from django.shortcuts import render
from .models import TrafficData, CameraData

def dashboard(request):
    latest = TrafficData.objects.last()

    camera = CameraData.objects.first()

    return render(request, 'dashboard/index.html', {
        'data': latest,
        'camera': camera
    })

def live_monitoring(request):
    return render(request, 'dashboard/live_monitoring.html')

def traffic_analysis(request):
    return render(request, 'dashboard/traffic_analysis.html')

def vehicle_tracking(request):
    return render(request, 'dashboard/vehicle_tracking.html')

def incident(request):
    return render(request, 'dashboard/incidents.html')

def report(request):
    return render(request, 'dashboard/reports.html')

def setting(request):
    return render(request, 'dashboard/settings.html')