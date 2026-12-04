from django.db import models
from django.conf import settings

class GeneratedCircuit(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='circuits', null=True, blank=True, db_index=True)
    prompt = models.TextField()
    qiskit_code = models.TextField()
    diagram_path = models.CharField(max_length=512, blank=True, null=True)
    explanation = models.TextField(blank=True, null=True)
    optimization_suggestions = models.TextField(blank=True, null=True)
    gate_count = models.IntegerField(default=0)
    circuit_depth = models.IntegerField(default=0)
    qubit_count = models.IntegerField(default=0)
    execution_cost = models.FloatField(default=0.0)
    hardware_compatibility = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f"Circuit #{self.id} - {self.prompt[:30]}"
