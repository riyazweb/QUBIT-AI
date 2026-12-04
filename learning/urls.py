from django.urls import path
from .views import LearningHomeView, LessonDetailView, CompleteQuizAPIView

app_name = 'learning'

urlpatterns = [
    path('', LearningHomeView.as_view(), name='home'),
    path('lesson/<slug:topic_slug>/', LessonDetailView.as_view(), name='lesson_detail'),
    path('api/complete/', CompleteQuizAPIView.as_view(), name='complete_quiz'),
]
