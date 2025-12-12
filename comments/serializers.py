from rest_framework import serializers
from .models import Comment, Article


class ArticleSerializer(serializers.ModelSerializer):
    """Сериализатор для статей"""
    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'author', 'published_at']


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор для комментариев"""
    article_title = serializers.CharField(source='article.title', read_only=True)
    
    class Meta:
        model = Comment
        fields = ['id', 'article', 'article_title', 'username', 'message', 'likes', 'created_at']
        read_only_fields = ['likes', 'created_at']  # likes только для чтения

    def validate_message(self, value):
        """Валидация: message не может быть пустым"""
        if not value or not value.strip():
            raise serializers.ValidationError("Текст комментария не может быть пустым")
        if len(value.strip()) < 3:
            raise serializers.ValidationError("Комментарий должен содержать минимум 3 символа")
        return value.strip()
