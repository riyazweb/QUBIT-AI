from django.db import models
from django.conf import settings

class QuantumSimulation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, db_index=True)
    title = models.CharField(max_length=255, default="Quantum Circuit Run")
    shots = models.IntegerField(default=1024)
    backend = models.CharField(max_length=100, default="qasm_simulator", db_index=True)
    noise_model = models.CharField(max_length=100, default="ideal")
    results = models.JSONField(default=dict)
    statevector = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['backend', '-created_at']),
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f"{self.title} ({self.backend})"
