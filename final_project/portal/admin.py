from django.contrib import admin
from .models import Appointment, Patient, Provider, SymptomIntake, Evidence

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'provider', 'scheduled_time', 'status', 'triage_status')
    search_fields = ('patient__name', 'provider__name')
    list_filter = ('status', 'scheduled_time', 'triage_status')

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact', 'digital_literacy_score')
    search_fields = ('name', 'contact')

@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty', 'clinic')
    search_fields = ('name', 'specialty', 'clinic')

@admin.register(SymptomIntake)
class SymptomIntakeAdmin(admin.ModelAdmin):
    list_display = ('patient', 'triage_result', 'ai_confidence', 'timestamp')
    search_fields = ('patient__name', 'triage_result')
    list_filter = ('triage_result',)

@admin.register(Evidence)
class EvidenceAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'file', 'created_at')
    search_fields = ('title', 'description')
