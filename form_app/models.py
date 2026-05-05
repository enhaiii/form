from django.db import models

class Books(models.Model):
    title = models.CharField('Название', max_length=80)
    author = models.CharField('Автор', max_length=80)

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"

    def __str__(self):
        return f"{self.title}"