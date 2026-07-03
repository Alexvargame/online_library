from django.db import models

from online_library.online_library_apps.users.models import BaseUser
from online_library.online_library_apps.books.models import Book


class Rating(models.Model):
    book = models.ForeignKey(Book, related_name='ratings', on_delete=models.CASCADE)
    user = models.ForeignKey(BaseUser, related_name='ratings_give', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Рейтинг'
        verbose_name_plural = 'Рейтинги'
        unique_together = ['book', 'user']

    def __str__(self):
        return f" {self.user}- {self.book}"
