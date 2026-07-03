from django.shortcuts import render, get_object_or_404
from django.http import Http404
from django.utils import timezone
from dateutil.relativedelta import relativedelta
from rest_framework.views import APIView
from rest_framework import status
from django.db.models import Q

from django.contrib.auth.mixins import LoginRequiredMixin
from rest_framework.permissions import IsAuthenticated
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from rest_framework.response import Response

from .serializers import BookOutputSerializer, GenreOutputSerializer, BookInputSerializer
from .models import Genre, Book
from .tasks import send_notification

from online_library.online_library_apps.reviews.models import Review
from online_library.online_library_apps.reviews.serializers import ReviewOutputSerializer
from online_library.online_library_apps.ratings.models import Rating
from online_library.online_library_apps.ratings.serializers import RatingOutputSerializer
from online_library.online_library_apps.favority.models import Favorite
from online_library.online_library_apps.favority.serializers import FavoriteOutputSerializer
from online_library.online_library_apps.users.models import BaseUser


class BookAddViewApi(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = BookInputSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            users = BaseUser.objects.all()
            for user in users:
                send_notification.delay(user.id, f"Add nnew book")
            return Response(serializer.data)
        return Response(serializer.errors)

class BooksViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request):
        books = Book.objects.all()
        search = request.GET.get('search')
        if search:
            books = books.filter(title__icontains=search)
        author_id = request.GET.get('author')
        if author_id:
            books = books.filter(author_id=author_id)
        genre_id = request.GET.get('genre')
        if genre_id:
            books = books.filter(genres__id=genre_id)
        published_year = request.GET.get('published_year')
        if published_year:
            books = books.filter(published_year=published_year)
        year_min = request.GET.get('year_min')
        year_max = request.GET.get('year_max')
        if year_min:
            books = books.filter(published_year__gte=year_min)
        if year_max:
            books = books.filter(published_year__lte=year_max)
        price_min = request.GET.get('price_min')
        price_max = request.GET.get('price_max')
        if price_min:
            books = books.filter(price__gte=price_min)
        if price_max:
            books = books.filter(price__lte=price_max)
        paginator = PageNumberPagination()
        paginator.page_size = 10
        result_page = paginator.paginate_queryset(books, request, context={'request': request})
        serializer = BookOutputSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)


class BookDetailViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request, pk):
        book = get_object_or_404(Book, id=pk)
        serializer = BookOutputSerializer(book, context={'request': request})
        return Response(serializer.data)


class GenresViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request):
        genres = Genre.objects.all()
        serializer = GenreOutputSerializer(genres, many=True)
        return Response(serializer.data)


class GenreDetailViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request, pk):
        genre = get_object_or_404(Genre, id=pk)
        serializer = GenreOutputSerializer(genre)
        return Response(serializer.data)

class BookReviewCreateViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        book = get_object_or_404(Book, id=pk)
        if Review.objects.filter(user=request.user, book=book).exists():
            return Response({"errors": "Only one review can user make"}, status=403)
        rating = request.data.get('rating')
        if rating < 1 or rating > 5:
            return Response({"errors": "Rating must be between 1 and 5"}, status=400)
        comment = request.data.get('comment')

        review = Review.objects.create(
            book=book,
            user=request.user,
            rating=rating,
            comment=comment
        )
        serializer = ReviewOutputSerializer(review)
        return Response(serializer.data)


class BookRatingCreateViewApi(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        book = get_object_or_404(Book, id=pk)
        if Rating.objects.filter(user=request.user, book=book).exists():
            return Response({"errors": "Only one review can user make"}, status=403)
        rating = request.data.get('rating')
        if rating < 1 or rating > 5:
            return Response({"errors": "Rating must be between 1 and 5"}, status=400)

        rat = Rating.objects.create(
            book=book,
            user=request.user,
            rating=rating,
        )
        serializer = RatingOutputSerializer(rat)
        return Response(serializer.data)

class BookUserFavoriteAddDeleteViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        book = get_object_or_404(Book, id=pk)
        if Favorite.objects.filter(user=request.user, book=book).exists():
            fav = Favorite.objects.filter(user=request.user, book=book)
            fav.delete()
            return Response("removed")
        fav = Favorite.objects.create(user=request.user, book=book)
        serializer = FavoriteOutputSerializer(fav)
        return Response(serializer.data)