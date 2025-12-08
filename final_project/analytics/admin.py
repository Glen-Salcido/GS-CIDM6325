from django.contrib import admin
from .models import UsageStat, SatisfactionReport

@admin.register(UsageStat)
class UsageStatAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'timestamp', 'session', 'compliance')
    search_fields = ('user', 'action')
    list_filter = ('action', 'timestamp', 'compliance')

@admin.register(SatisfactionReport)
class SatisfactionReportAdmin(admin.ModelAdmin):
    list_display = ('appointment', 'satisfaction_score', 'exported_report')
    search_fields = ('appointment__patient__name',)
    list_filter = ('satisfaction_score',)
