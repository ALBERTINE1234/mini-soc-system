
from rest_framework import viewsets, permissions, status, generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import LogEntry
from .serializers import LogEntrySerializer
# logs/views.py

# Analyzer function (internal logic)
def analyze_log(message):
    """
    Simple analyzer to detect threats from log messages.
    Returns event_type and status.
    """
    message_lower = message.lower()  # make it case-insensitive

    if "failed password" in message_lower:
        return "Brute Force Attempt", "suspicious"
    elif "nmap scan" in message_lower:
        return "Port Scanning", "suspicious"
    elif "sudo failed" in message_lower:
        return "Privilege Abuse", "suspicious"
    else:
        return "Normal", "safe"

# ✅ HOME API
@api_view(['GET'])
def home(request):
    return Response({
        "status": "success",
        "message": "Welcome to Mini SOC API",
        "endpoints": {
            "viewset": "/api/logs-viewset/",
            "list_logs": "/api/logs/",
            "create_log": "/api/logs/create/",
        }
    })

class LogEntryViewSet(viewsets.ModelViewSet):
    queryset = LogEntry.objects.all().order_by('-timestamp')
    serializer_class = LogEntrySerializer
    permission_classes = [permissions.AllowAny]
    
    #GET ALL
    def list(self, request):
        logs = self.get_queryset()
        serializer = self.get_serializer(logs, many=True)
        return Response({
            "status": "success",
            "count": len(serializer.data),
            "data": serializer.data
        })

    # GET ONE
    def retrieve(self, request, pk=None):
        log = self.get_object()
        serializer = self.get_serializer(log)
        return Response({
            "status": "success",
            "data": serializer.data
        })


    # CREATE
    def create(self, request, *args, **kwargs):
        data = request.data.copy()  # copy request data to modify
        message = data.get("message", "")

        # Run analyzer
        event_type, status_value = analyze_log(message)
        data["event_type"] = event_type
        data["status"] = status_value

        serializer = self.get_serializer(data=data)
        if serializer.is_valid():
            self.perform_create(serializer)
            return Response({
                "status": "created",
                "message": "Log created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "status": "error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
         # UPDATE
    def update(self, request, pk=None):
        log = self.get_object()
        serializer = self.get_serializer(log, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "success",
                "message": "Log updated successfully",
                "data": serializer.data
            })

        return Response({
            "status": "error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    def destroy(self, request, pk=None):
        log = self.get_object()
        log.delete()
        return Response({
            "status": "success",
            "message": "Log deleted successfully"
        })




# 🔹 2️⃣ LIST ONLY (SEPARATE)
class LogEntryListView(generics.ListAPIView):
    queryset = LogEntry.objects.all().order_by('-timestamp')
    serializer_class = LogEntrySerializer
    permission_classes = [permissions.AllowAny]

    def list(self, request):
        logs = self.get_queryset()
        serializer = self.get_serializer(logs, many=True)
        return Response({
            "status": "success",
            "count": len(serializer.data),
            "data": serializer.data
        })


# 🔹 3️⃣ CREATE ONLY (SEPARATE)
class LogEntryCreateView(generics.CreateAPIView):
    queryset = LogEntry.objects.all()
    serializer_class = LogEntrySerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "created",
                "message": "Log created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "status": "error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)