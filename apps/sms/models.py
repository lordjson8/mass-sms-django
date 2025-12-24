from django.db import models
from django.contrib.auth import get_user_model
from apps.contacts.models import Contact, Category

User = get_user_model()

class SMSLog(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('SENT', 'Sent'),
        ('DELIVERED', 'Delivered'),
        ('FAILED', 'Failed'),
        ('BOUNCED', 'Bounced'),
    ]
    
    sent_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sms_logs')
    recipient = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name='sms_logs')
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    twilio_sid = models.CharField(max_length=100, unique=True, null=True, blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    failed_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-sent_at']
        indexes = [
            models.Index(fields=['sent_by']),
            models.Index(fields=['status']),
            models.Index(fields=['sent_at']),
        ]
    
    def __str__(self):
        return f"SMS to {self.recipient.phone_number} - {self.status}"
