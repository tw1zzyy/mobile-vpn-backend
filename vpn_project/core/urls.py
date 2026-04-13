from django.urls import path
from .views import ServerNodeListView, DeviceAuthView, TunnelAllocateView

urlpatterns = [
    path('servers/', ServerNodeListView.as_view(), name='server-list'),
    path('auth/device/', DeviceAuthView.as_view(), name='device-auth'),
    path('tunnels/allocate/', TunnelAllocateView.as_view(), name='tunnel-allocate'),
]