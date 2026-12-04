"""
URL configuration for quantum_ai project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from users.views import DashboardView
from users.views import AlgorithmLibraryView
from django.shortcuts import redirect

def admin_redirect(request):
    return redirect('admin_panel:dashboard')

urlpatterns = [
    path('dashboard/', DashboardView.as_view(), name='home_dashboard'),
    path('algorithms/', AlgorithmLibraryView.as_view(), name='algorithms_direct'),
    path('learning-center/', include('learning.urls', namespace='learning_center_direct')),
    path('admin/', admin_redirect),
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('users/', include('users.urls', namespace='users')),
    path('assistant/', include('assistant.urls', namespace='assistant')),
    path('circuits/', include('circuits.urls', namespace='circuits')),
    path('learning/', include('learning.urls', namespace='learning')),
    path('simulator/', include('simulator.urls', namespace='simulator')),
    path('custom-admin/', include('admin_panel.urls', namespace='admin_panel')),
    path('reports/', include('reports.urls', namespace='reports')),
    path('', include('home.urls', namespace='home')),
]

admin.site.site_header = "QuantumAI Administration"
admin.site.site_title = "QuantumAI Admin Portal"
admin.site.index_title = "Welcome to QuantumAI Researcher Portal"

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
