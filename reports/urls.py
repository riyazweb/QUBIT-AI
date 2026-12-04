from django.urls import path
from .views import ReportsHomeView, AnalyticsDataAPIView, ExportReportAPIView

app_name = 'reports'

urlpatterns = [
    path('', ReportsHomeView.as_view(), name='home'),
    path('api/data/', AnalyticsDataAPIView.as_view(), name='analytics_api'),
    path('export/<str:format_type>/', ExportReportAPIView.as_view(), name='export_api'),
]
