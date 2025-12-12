from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Comment
from .serializers import CommentSerializer


class CommentPagination(PageNumberPagination):
    """Пагинация: 6 комментариев на страницу"""
    page_size = 6
    page_size_query_param = 'page_size'
    max_page_size = 100


@swagger_auto_schema(
    method='get',
    operation_description="Получить список всех комментариев с пагинацией (6 на страницу)",
    responses={200: CommentSerializer(many=True)},
    manual_parameters=[
        openapi.Parameter(
            'page',
            openapi.IN_QUERY,
            description="Номер страницы",
            type=openapi.TYPE_INTEGER
        )
    ]
)
@swagger_auto_schema(
    method='post',
    operation_description="Создать новый комментарий",
    request_body=CommentSerializer,
    responses={
        201: CommentSerializer,
        400: "Ошибка валидации"
    }
)
@api_view(['GET', 'POST'])
def comment_list(request):
    """
    GET: Получить список всех комментариев с пагинацией
    POST: Создать новый комментарий
    """
    if request.method == 'GET':
        comments = Comment.objects.all()
        
        paginator = CommentPagination()
        paginated_comments = paginator.paginate_queryset(comments, request)
        serializer = CommentSerializer(paginated_comments, many=True)
        
        return paginator.get_paginated_response(serializer.data)
    
    elif request.method == 'POST':
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method='get',
    operation_description="Получить один комментарий по ID",
    responses={
        200: CommentSerializer,
        404: "Комментарий не найден"
    }
)
@swagger_auto_schema(
    method='put',
    operation_description="Обновить комментарий по ID",
    request_body=CommentSerializer,
    responses={
        200: CommentSerializer,
        400: "Ошибка валидации",
        404: "Комментарий не найден"
    }
)
@swagger_auto_schema(
    method='delete',
    operation_description="Удалить комментарий по ID",
    responses={
        204: "Комментарий успешно удален",
        404: "Комментарий не найден"
    }
)
@api_view(['GET', 'PUT', 'DELETE'])
def comment_detail(request, pk):
    """
    GET: Получить один комментарий
    PUT: Обновить комментарий
    DELETE: Удалить комментарий
    """
    try:
        comment = Comment.objects.get(pk=pk)
    except Comment.DoesNotExist:
        return Response(
            {'error': 'Комментарий не найден'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        serializer = CommentSerializer(comment)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = CommentSerializer(comment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        comment.delete()
        return Response(
            {'message': 'Комментарий успешно удален'},
            status=status.HTTP_204_NO_CONTENT
        )

# Create your views here.
