from django.db import models
from django.conf import settings

class Course(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    category = models.CharField(max_length=100, default='Fundamentals')
    icon = models.CharField(max_length=100, default='fa-atom')
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=255)
    slug = models.SlugField()
    content = models.TextField(help_text="Markdown or HTML content explaining the topic.")
    interactive_type = models.CharField(max_length=50, choices=[('bloch', 'Bloch Sphere'), ('gates', 'Gate Circuit Simulator'), ('quiz', 'Interactive Quiz')], default='bloch')
    quiz_data = models.JSONField(default=dict, blank=True, help_text="Questions, choices, and correct answers.")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

class UserProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='quantum_progress')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    quiz_score = models.IntegerField(default=0)
    completed_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'lesson')
