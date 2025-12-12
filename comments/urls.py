from django.urls import path
from . import views

app_name = 'comments'

urlpatterns = [
    path('comments/', views.comment_list, name='comment-list'),
    path('comments/<int:pk>/', views.comment_detail, name='comment-detail'),
]