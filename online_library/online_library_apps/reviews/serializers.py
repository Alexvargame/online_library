from rest_framework import serializers
from .models import Review

class ReviewOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields ='__all__'


