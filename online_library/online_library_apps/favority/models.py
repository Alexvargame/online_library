from django.db import models

from online_library.online_library_apps.users.models import BaseUser
from online_library.online_library_apps.books.models import Book

class Favorite(models.Model):

    user = models.ForeignKey(BaseUser, related_name='favorities', on_delete=models.CASCADE)
    book = models.ForeignKey(Book, related_name='favorities', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Избраное'
        verbose_name_plural = 'Избраное'
        unique_together = ('user', 'book')

    def __str__(self):
        return f"{self.user}, {self.book}"