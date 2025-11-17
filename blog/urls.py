# blog/urls.py

from django.urls import path
from . import views

app_name = 'blog' # Пространство имен приложения

urlpatterns = [
    path('', views.index, name='index'), # Главная страница
    path('post/<int:pk>/', views.post_detail, name='post_detail'), # Детали поста
    path('create/', views.create_post, name='create_post'), # Создание поста
    path('post/<int:pk>/edit/', views.edit_post, name='edit_post'), # Редактирование поста
    path('post/<int:pk>/delete/', views.delete_post, name='delete_post'), # Удаление поста
    # path('register/', views.register, name='register'), # (Опционально)
]