from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    digital_literacy_score = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Provider(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    clinic = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.specialty})"

class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE)
    scheduled_time = models.DateTimeField()
    reason = models.TextField()
    symptoms = models.TextField(blank=True)
    triage_status = models.CharField(max_length=50, default='Pending')
    evidence_drawer_link = models.URLField(blank=True)
    status = models.CharField(max_length=50, default='Scheduled')

    def __str__(self):
        return f"{self.patient} with {self.provider} at {self.scheduled_time}"

class SymptomIntake(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    symptoms = models.TextField()
    triage_result = models.CharField(max_length=100)
    ai_confidence = models.FloatField(default=0.0)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient} - {self.triage_result} ({self.ai_confidence})"


class Triage(models.Model):
    symptoms = models.TextField()
    triage_result = models.CharField(max_length=100)
    ai_confidence = models.FloatField(default=0.0)
    timestamp = models.DateTimeField()

    def __str__(self):
        return f"Triage: {self.triage_result} ({self.ai_confidence})"

class Evidence(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='evidence/', blank=True)
    created_at = models.DateTimeField()

    def __str__(self):
        return self.title
