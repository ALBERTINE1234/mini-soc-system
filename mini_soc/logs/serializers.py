from rest_framework import serializers
from .models import LogEntry

class LogEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = LogEntry
        fields = ['id', 'timestamp', 'source_ip', 'event_type', 'message', 'threat_detected']
        read_only_fields = ['threat_detected', 'timestamp']
        
        