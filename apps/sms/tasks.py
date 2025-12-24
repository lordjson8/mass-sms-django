from celery import shared_task
from django.conf import settings
from .models import SMSLog
from twilio.rest import Client
from datetime import datetime

client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

@shared_task
def send_sms_task(sms_log_id):
    """Send SMS using Twilio"""
    try:
        sms_log = SMSLog.objects.get(id=sms_log_id)
        
        message = client.messages.create(
            body=sms_log.message,
            from_=settings.TWILIO_PHONE_NUMBER,
            to=sms_log.recipient.phone_number
        )
        
        sms_log.twilio_sid = message.sid
        sms_log.status = 'SENT'
        sms_log.save()
        
    except SMSLog.DoesNotExist:
        pass
    except Exception as e:
        sms_log = SMSLog.objects.get(id=sms_log_id)
        sms_log.status = 'FAILED'
        sms_log.error_message = str(e)
        sms_log.failed_at = datetime.now()
        sms_log.save()
