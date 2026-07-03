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

from .serializers import AuthorOutputSerializer
from .models import Author

class AuthorsViewApi(APIView):

    permission_classes = []
    authentication_classes = []

    def get(self, request):
        authors = Author.objects.all()
        serializer = AuthorOutputSerializer(authors, many=True)
        return Response(serializer.data)

class AuthorDetailViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request, pk):
        author = get_object_or_404(Author, id=pk)
        serializer = AuthorOutputSerializer(author)
        return Response(serializer.data)




