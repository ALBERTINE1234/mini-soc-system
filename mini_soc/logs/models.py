
from django.db import models

class LogEntry(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    source_ip = models.GenericIPAddressField(null=True, blank=True)
    event_type = models.CharField(max_length=100)
    message = models.TextField()
    threat_detected = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.event_type} - {self.timestamp}"

    def save(self, *args, **kwargs):
        # Simple detection logic
        threat_keywords = ['failed login', 'brute force', 'port scan', 'malware', 'unauthorized']
        if any(keyword.lower() in self.message.lower() for keyword in threat_keywords):
            self.threat_detected = True
        else:
            self.threat_detected = False
        super().save(*args, **kwargs)