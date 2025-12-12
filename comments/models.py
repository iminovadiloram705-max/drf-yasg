from django.db import models
class Article(models.Model):
    """Модель статьи"""
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержание")
    author = models.CharField(max_length=100, verbose_name="Автор")
    published_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ['-published_at']

    def __str__(self):
        return self.title


class Comment(models.Model):
    """Модель комментария"""
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name="Статья"
    )
    username = models.CharField(max_length=100, verbose_name="Имя пользователя")
    message = models.TextField(verbose_name="Текст комментария")
    likes = models.IntegerField(default=0, verbose_name="Количество лайков")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ['-created_at']

    def __str__(self):
        return f"Комментарий от {self.username}"
# Create your models here.
