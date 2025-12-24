from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Category, Contact
from .serializers import CategorySerializer, ContactSerializer, BulkImportSerializer
from apps.logs.models import ActivityLog

class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['name']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Category.objects.filter(created_by=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
        
        ActivityLog.objects.create(
            user=self.request.user,
            action='CREATE_CATEGORY',
            details=f"Created category: {serializer.data['name']}",
            ip_address=self.request.META.get('REMOTE_ADDR'),
            user_agent=self.request.META.get('HTTP_USER_AGENT', '')[:500]
        )

class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = ContactSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['phone_number']
    ordering = ['-created_at']
    pagination_class = None  # Use default from settings
    
    def get_queryset(self):
        # Only show contacts in user's categories
        return Contact.objects.filter(category__created_by=self.request.user)
    
    def perform_create(self, serializer):
        # Verify category belongs to user
        category = serializer.validated_data['category']
        if category.created_by != self.request.user:
            return Response(
                {'error': 'Category does not belong to you'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer.save()
        
        ActivityLog.objects.create(
            user=self.request.user,
            action='CREATE_CONTACT',
            details=f"Added contact: {serializer.data['phone_number']}",
            ip_address=self.request.META.get('REMOTE_ADDR'),
            user_agent=self.request.META.get('HTTP_USER_AGENT', '')[:500]
        )
    
    @action(detail=False, methods=['post'])
    def bulk_import(self, request):
        """Bulk import contacts from CSV"""
        serializer = BulkImportSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            contacts = serializer.save()
            ActivityLog.objects.create(
                user=request.user,
                action='BULK_IMPORT_CONTACTS',
                details=f"Imported {len(contacts)} contacts",
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
            )
            return Response(
                {'count': len(contacts), 'message': 'Contacts imported successfully'},
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
