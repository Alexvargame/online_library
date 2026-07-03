from django.urls import path

from .views import AuthorsViewApi, AuthorDetailViewApi
app_name = 'authors'
urlpatterns =[
    path('/', AuthorsViewApi.as_view(), name='authors'),
    path('<int:pk>/', AuthorDetailViewApi.as_view(), name='author_detail'),


]