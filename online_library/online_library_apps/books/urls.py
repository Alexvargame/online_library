from django.urls import path

from .views import (BookDetailViewApi, BooksViewApi,
                    GenresViewApi, GenreDetailViewApi,
                    BookRatingCreateViewApi, BookReviewCreateViewApi,
                    BookUserFavoriteAddDeleteViewApi, BookAddViewApi)
app_name = 'books'
urlpatterns =[
    path('/', BooksViewApi.as_view(), name='books'),
    path('<int:pk>/', BookDetailViewApi.as_view(), name='book_detail'),
    path('genres/', GenresViewApi.as_view(), name='genres'),
    path('genres/<int:pk>/', GenreDetailViewApi.as_view(), name='genre_detail'),
    path('/rating/create/', BookRatingCreateViewApi.as_view(), name='rating_create'),
    path('/review/create/', BookReviewCreateViewApi.as_view(), name='review_create'),
    path('/favorite/', BookUserFavoriteAddDeleteViewApi.as_view(), name='favotite'),
    path('add/', BookAddViewApi.as_view(), name='add_book')


]