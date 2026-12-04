"""
Custom user model extending AbstractUser.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    def __str__(self):
        return self.username


class Profile(models.Model):
    """Extended user profile with additional UI preferences & Quantum AI credentials."""
    user = models.OneToOneField('users.CustomUser', on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    theme = models.CharField(max_length=20, default='light')
    researcher_role = models.CharField(max_length=100, default='Quantum Algorithms Researcher', blank=True)
    research_focus = models.CharField(max_length=150, default='Quantum Circuits & VQE Algorithms', blank=True)
    ibm_q_api_token = models.CharField(max_length=255, blank=True, null=True)
    preferred_backend = models.CharField(max_length=100, default='ibm_brisbane (127 Qubits)', blank=True)
    transpiler_level = models.IntegerField(default=3)

    def __str__(self):
        return f"Profile of {self.user.username}"


class UserProject(models.Model):
    user = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE, related_name='saved_projects', db_index=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    circuit_code = models.TextField()
    language = models.CharField(max_length=50, default='Qiskit')
    is_favorite = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f"{self.title} ({self.user.username})"
