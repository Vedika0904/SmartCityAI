from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('live-monitoring/', views.live_monitoring, name='live_monitoring'),
    path('traffic-analysis/', views.traffic_analysis, name='traffic_analysis'),
    path('vehicle-tracking/', views.vehicle_tracking, name='vehicle_tracking'),
    path('incidents/', views.incident, name='incident'),
    path('reports/', views.report, name='report'),
    path('settings/', views.setting, name='setting'),
]