from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import home, LogEntryViewSet, LogEntryListView, LogEntryCreateView

# ✅ Router
router = DefaultRouter()
router.register(r'logs-viewset', LogEntryViewSet, basename='logs')

urlpatterns = [
    # Home
    path('', home),

    # ✅ ViewSet (goes under /api/)
    path('api/', include(router.urls)),

    # ✅ Separate endpoints (NO conflict now)
    path('logs/', LogEntryListView.as_view(), name='list-logs'),
    path('logs/create/', LogEntryCreateView.as_view(), name='create-log'),
]