from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import ActivityLog
from .serializers import ActivityLogSerializer

class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['action']
    search_fields = ['details']
    ordering = ['-timestamp']
    
    def get_queryset(self):
        # Superadmin sees all logs, others see only their own
        if self.request.user.is_superadmin():
            return ActivityLog.objects.all()
        return ActivityLog.objects.filter(user=self.request.user)
