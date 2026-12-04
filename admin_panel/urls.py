from django.urls import path
from .views import (
    AdminDashboardView,
    SaveSystemSettingsAPIView,
    SendBroadcastAPIView,
    ProvisionUserAPIView,
    CreateCourseAPIView,
    GenerateReportAPIView
)

app_name = 'admin_panel'

urlpatterns = [
    path('dashboard/', AdminDashboardView.as_view(), name='dashboard'),
    path('api/settings/save/', SaveSystemSettingsAPIView.as_view(), name='save_settings_api'),
    path('api/broadcast/send/', SendBroadcastAPIView.as_view(), name='send_broadcast_api'),
    path('api/user/provision/', ProvisionUserAPIView.as_view(), name='provision_user_api'),
    path('api/course/create/', CreateCourseAPIView.as_view(), name='create_course_api'),
    path('api/report/generate/', GenerateReportAPIView.as_view(), name='generate_report_api'),
]
