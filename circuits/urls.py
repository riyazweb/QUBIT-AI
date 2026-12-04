from django.urls import path
from .views import OptimizerView, OptimizeCircuitAPIView

app_name = 'circuits'

urlpatterns = [
    path('optimizer/', OptimizerView.as_view(), name='optimizer'),
    path('api/optimize/', OptimizeCircuitAPIView.as_view(), name='optimize_api'),
]
