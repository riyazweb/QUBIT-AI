from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    path('', views.LandingView.as_view(), name='landing'),
    path('algorithms/', views.AlgorithmsView.as_view(), name='algorithms'),
    path('simulator/', views.SimulatorView.as_view(), name='simulator'),
    path('learning/', views.LearningView.as_view(), name='learning'),
    path('pricing/', views.PricingView.as_view(), name='pricing'),
    path('about/', views.AboutView.as_view(), name='about'),
]
