from django.urls import path
from .views import SimulatorHomeView, RunSimulationAPIView

app_name = 'simulator'

urlpatterns = [
    path('', SimulatorHomeView.as_view(), name='home'),
    path('api/run/', RunSimulationAPIView.as_view(), name='run_api'),
]
