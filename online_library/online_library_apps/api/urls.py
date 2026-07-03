

from django.urls import path, include


urlpatterns = [

    path('users/', include(('online_library.online_library_apps.users.urls', 'users'), namespace='users')),
    path('authors/', include(('online_library.online_library_apps.authors.urls', 'authors'), namespace='authors')),
    path('books/', include(('online_library.online_library_apps.books.urls', 'books'), namespace='books')),

]
