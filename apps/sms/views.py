from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import SMSLog
from .serializers import SMSLogSerializer, SendSMSSerializer
from apps.contacts.models import Contact, Category
from apps.logs.models import ActivityLog
from .tasks import send_sms_task

class SMSLogViewSet(viewsets.ModelViewSet):
    serializer_class = SMSLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'category']
    search_fields = ['recipient__phone_number']
    ordering = ['-sent_at']
    
    def get_queryset(self):
        return SMSLog.objects.filter(sent_by=self.request.user)
    
    @action(detail=False, methods=['post'])
    def send(self, request):
        """Send SMS to selected contacts"""
        serializer = SendSMSSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        message = serializer.validated_data['message']
        recipient_type = serializer.validated_data['recipient_type']
        
        # Get contacts
        if recipient_type == 'all':
            contacts = Contact.objects.filter(category__created_by=request.user)
        elif recipient_type == 'category':
            category_id = serializer.validated_data.get('category_id')
            category = Category.objects.get(id=category_id, created_by=request.user)
            contacts = category.contacts.all()
        elif recipient_type == 'individual':
            contact_ids = serializer.validated_data.get('contact_ids', [])
            contacts = Contact.objects.filter(id__in=contact_ids, category__created_by=request.user)
        else:
            return Response({'error': 'Invalid recipient type'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Create SMS logs
        sms_logs = []
        for contact in contacts:
            sms_log = SMSLog.objects.create(
                sent_by=request.user,
                recipient=contact,
                message=message,
                category=contact.category if recipient_type != 'all' else None
            )
            sms_logs.append(sms_log)
            # Queue SMS sending task
            send_sms_task.delay(sms_log.id)
        
        ActivityLog.objects.create(
            user=request.user,
            action='SEND_SMS',
            details=f"Sent SMS to {len(sms_logs)} contacts",
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
        )
        
        return Response(
            {'count': len(sms_logs), 'message': 'SMS queued for sending'},
            status=status.HTTP_201_CREATED
        )
