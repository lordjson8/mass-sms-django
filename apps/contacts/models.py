from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator

User = get_user_model()

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Categories'
        indexes = [
            models.Index(fields=['created_by']),
            models.Index(fields=['name']),
        ]
    
    def __str__(self):
        return self.name

class Contact(models.Model:
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message='Phone number must be entered in E.164 format (e.g., +1234567890)'
    )
    
    phone_number = models.CharField(validators=[phone_regex], max_length=15)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='contacts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['phone_number', 'category']
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['phone_number']),
        ]
    
    def __str__(self):
        return f"{self.phone_number} ({self.category.name})"
