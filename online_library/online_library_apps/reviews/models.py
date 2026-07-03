from django.db import models

from online_library.online_library_apps.users.models import BaseUser
from online_library.online_library_apps.books.models import Book

class Review(models.Model):
    book = models.ForeignKey(Book, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(BaseUser,  related_name='reviews_give', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        unique_together = ['book', 'user']

    def __str__(self):
        return f" {self.user}- {self.book}"