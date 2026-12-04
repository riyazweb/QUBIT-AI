from django.db import models
from django.conf import settings

class GeneratedReport(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reports', null=True, blank=True, db_index=True)
    title = models.CharField(max_length=255)
    report_type = models.CharField(max_length=50, choices=[('circuit', 'Circuit Optimization Report'), ('simulation', 'Simulation Benchmark'), ('usage', 'AI Usage Analytics')], db_index=True)
    format_type = models.CharField(max_length=10, choices=[('PDF', 'PDF Document'), ('CSV', 'CSV Dataset'), ('HTML', 'HTML Summary')], default='PDF')
    file_path = models.CharField(max_length=512, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.format_type})"
