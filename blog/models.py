# blog/models.py

from django.db import models
from django.contrib.auth.models import User # Используем встроенную модель User
from django.urls import reverse # Для генерации URL

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержание")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    # Внешний ключ на встроенную модель User
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts', verbose_name="Автор")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        """
        Возвращает URL для конкретного поста.
        """
        return reverse('blog:post_detail', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = "Пост"
        verbose_name_plural = "Посты"
        ordering = ['-timestamp'] # Сортировка по умолчанию по дате (новые первыми)