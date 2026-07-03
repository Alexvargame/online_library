from django.urls import path

from .views import UserDetailApi, UserCreateApi, UserReviewsViewApi, UserFavoriteBooksViewApi

app_name = 'users'
urlpatterns =[
    path('me/', UserDetailApi.as_view(), name='me_detail'),
    path('register/', UserCreateApi.as_view(), name='user_register'),
    path('me/favorites/', UserFavoriteBooksViewApi.as_view(), name='me_favotites'),
    path('me/revoews/', UserReviewsViewApi.as_view(), name='user_reviews')

]