from django.db import models
from portal.models import Appointment

class UsageStat(models.Model):
    user = models.CharField(max_length=100)
    action = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)
    details = models.TextField(blank=True)
    session = models.ForeignKey(Appointment, on_delete=models.CASCADE, null=True, blank=True)
    compliance = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user} - {self.action} at {self.timestamp}"

class SatisfactionReport(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    satisfaction_score = models.IntegerField()
    feedback = models.TextField(blank=True)
    exported_report = models.FileField(upload_to='reports/', blank=True, null=True)

    def __str__(self):
        return f"Satisfaction for {self.appointment}"
