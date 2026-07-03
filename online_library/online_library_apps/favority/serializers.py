from rest_framework import serializers
from .models import Favorite



class FavoriteOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


