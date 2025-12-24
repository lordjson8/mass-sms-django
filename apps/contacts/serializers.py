from rest_framework import serializers
from .models import Category, Contact

class CategorySerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.email', read_only=True)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'created_by', 'created_by_name', 'created_at']
        read_only_fields = ['id', 'created_by', 'created_at']

class ContactSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Contact
        fields = ['id', 'phone_number', 'category', 'category_name', 'created_at']
        read_only_fields = ['id', 'created_at']

class BulkImportSerializer(serializers.Serializer):
    contacts = ContactSerializer(many=True)
    
    def create(self, validated_data):
        contacts_data = validated_data['contacts']
        created_contacts = []
        for contact_data in contacts_data:
            contact = Contact.objects.create(**contact_data)
            created_contacts.append(contact)
        return created_contacts
