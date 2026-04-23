from rest_framework import serializers

from .models import Category, Book




class CategorySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Category
        fields = ['id', 'name']
        read_only_fields = ['id',]




class BookSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Book
        fields = ['id', 'category', 'title', 'price']
        read_only_fields = ['id',]



    def validate_price(self, value):
        
        if value <= 0:
            raise serializers.ValidationError("Narhi 0 dan kattta bolishi kerak")
        
        return value
