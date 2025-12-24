from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SMSLogViewSet

router = DefaultRouter()
router.register(r'sms', SMSLogViewSet, basename='sms')

urlpatterns = [
    path('', include(router.urls)),
]
