from rest_framework import serializers
from .models import SMSLog

class SMSLogSerializer(serializers.ModelSerializer):
    recipient_phone = serializers.CharField(source='recipient.phone_number', read_only=True)
    sent_by_email = serializers.CharField(source='sent_by.email', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True, allow_null=True)
    
    class Meta:
        model = SMSLog
        fields = [
            'id', 'sent_by', 'sent_by_email', 'recipient', 'recipient_phone',
            'message', 'status', 'category', 'category_name', 'twilio_sid',
            'sent_at', 'delivered_at', 'failed_at', 'error_message', 'updated_at'
        ]
        read_only_fields = [
            'id', 'sent_by', 'status', 'twilio_sid',
            'sent_at', 'delivered_at', 'failed_at', 'updated_at'
        ]

class SendSMSSerializer(serializers.Serializer):
    message = serializers.CharField(max_length=1600)
    recipient_type = serializers.ChoiceField(choices=['all', 'category', 'individual'])
    category_id = serializers.IntegerField(required=False, allow_null=True)
    contact_ids = serializers.ListField(child=serializers.IntegerField(), required=False, allow_null=True)
