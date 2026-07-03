from rest_framework import serializers
from .models import Genre, Book

from online_library.online_library_apps.favority.models import Favorite
class GenreOutputSerializer(serializers.ModelSerializer):

    class Meta:
        model = Genre
        fields = '__all__'


class BookOutputSerializer(serializers.ModelSerializer):
    reviews = serializers.SerializerMethodField()
    is_favorite = serializers.SerializerMethodField()
    class Meta:
        model = Book
        fields = ['id', 'title', 'description', 'author', 'genres', 'is_favorite',
                  'price', 'cover', 'published_year', 'created_at', 'updated_at', 'reviews']

    def get_reviews(self, obj):
        return obj.reviews.all()

    def get_is_favorite(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, book=obj).exists()
        return False


class BookInputSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = [ 'title', 'description', 'author', 'genres',
                  'price', 'cover', 'published_year',]
