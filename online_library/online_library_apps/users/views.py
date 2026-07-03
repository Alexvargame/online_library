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

from .serializers import UserOutputSerializer, UserInputSerializer
from .models import BaseUser
from online_library.online_library_apps.books.models import Book
from online_library.online_library_apps.books.serializers import BookOutputSerializer
from online_library.online_library_apps.reviews.serializers import ReviewOutputSerializer
from online_library.online_library_apps.reviews.models import Review

class UserDetailApi( APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        if request.user is None:
            raise Http404
        serializer = UserOutputSerializer(request.user)
        return Response(serializer.data)


@method_decorator(csrf_exempt, name='dispatch')
class UserCreateApi(APIView):
    permission_classes = []
    authentication_classes = []

    def post(self, request):
        print("POST")
        serializer = UserInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=201)

class UserFavoriteBooksViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        favs = Book.objects.filter(favorities__user=request.user)
        serializer = BookOutputSerializer(favs, many=True)
        return Response(serializer.data)


class UserReviewsViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        reviews = Review.objects.filter(user=request.user)
        serializer = ReviewOutputSerializer(reviews, many=True)
        return Response(serializer.data)