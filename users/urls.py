from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = 'users'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard_explicit'),
    path('chat/', RedirectView.as_view(pattern_name='assistant:chat', permanent=False), name='ai_chat'),
    path('circuit/create/', views.CircuitCreateView.as_view(), name='circuit_create'),
    path('circuit/optimize/', RedirectView.as_view(pattern_name='circuits:optimizer', permanent=False), name='circuit_optimize'),
    path('simulator/', views.SimulatorView.as_view(), name='simulator'),
    path('learning/', views.LearningCenterView.as_view(), name='learning_center'),
    path('algorithm-library/', views.AlgorithmLibraryView.as_view(), name='algorithm_library'),
    path('chat-history/', views.ChatHistoryView.as_view(), name='chat_history'),
    path('projects/', views.SavedProjectsView.as_view(), name='saved_projects'),
    path('reports/', views.ReportsView.as_view(), name='reports'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('settings/', views.SettingsView.as_view(), name='settings'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
]
