from django.db import models
from django.conf import settings

class SystemLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=255)
    category = models.CharField(max_length=100, default='SYSTEM')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.category}] {self.action} at {self.timestamp}"

class SystemSetting(models.Model):
    key = models.CharField(max_length=100, unique=True)
    value = models.TextField()

    def __str__(self):
        return f"{self.key} = {self.value}"

class BroadcastNotification(models.Model):
    subject = models.CharField(max_length=255)
    message = models.TextField()
    target = models.CharField(max_length=100, default='All Registered Users')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.target}] {self.subject}"
