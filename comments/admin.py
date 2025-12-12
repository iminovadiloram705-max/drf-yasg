from django.contrib import admin
from .models import Article, Comment


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_at']
    search_fields = ['title', 'content', 'author']
    list_filter = ['published_at']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['username', 'article', 'likes', 'created_at']
    list_filter = ['created_at', 'article']
    search_fields = ['username', 'message']
    readonly_fields = ['created_at', 'likes']


# Register your models here.
