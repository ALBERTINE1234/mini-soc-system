from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import LogEntry

@admin.register(LogEntry)
class LogEntryAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'source_ip', 'event_type', 'threat_detected')
    list_filter = ('threat_detected', 'event_type')
    search_fields = ('source_ip', 'event_type', 'message')