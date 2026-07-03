from rest_framework import serializers
from .models import Rating

class RatingOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields ='__all__'


