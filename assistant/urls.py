from django.urls import path
from django.shortcuts import redirect
from .views import AIChatView, GenerateCircuitAPIView

app_name = 'assistant'

urlpatterns = [
    path('', lambda req: redirect('assistant:chat')),
    path('chat/', AIChatView.as_view(), name='chat'),
    path('api/generate/', GenerateCircuitAPIView.as_view(), name='generate_api'),
]
