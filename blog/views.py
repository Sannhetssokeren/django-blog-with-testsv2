# blog/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required # Если нужна авторизация
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm # Для регистрации (если добавим)
from .models import Post
from .forms import PostForm

def index(request):
    """
    Отображает главную страницу с пагинированным списком постов.
    """
    post_list = Post.objects.select_related('author').all().order_by('-timestamp')
    paginator = Paginator(post_list, 5) # 5 постов на страницу

    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    return render(request, 'blog/index.html', {'posts': posts})

def post_detail(request, pk):
    """
    Отображает детали поста.
    """
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

@login_required # Только для авторизованных пользователей (если авторизация реализована)
def create_post(request):
    """
    Отображает форму создания поста и обрабатывает её отправку.
    """
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user # Привязываем пост к текущему пользователю
            post.save()
            messages.success(request, 'Пост успешно создан!')
            return redirect('blog:index')
    else:
        form = PostForm()
    return render(request, 'blog/create_post.html', {'form': form})

@login_required # Только для авторизованных пользователей
def edit_post(request, pk):
    """
    Отображает форму редактирования поста и обрабатывает её отправку.
    """
    post = get_object_or_404(Post, pk=pk)

    # Проверка, является ли пользователь автором поста (опционально)
    if post.author != request.user:
        messages.error(request, 'У вас нет прав для редактирования этого поста.')
        return redirect('blog:post_detail', pk=post.pk)

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Пост успешно обновлен!')
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/edit_post.html', {'form': form, 'post': post})

@login_required # Только для авторизованных пользователей
def delete_post(request, pk):
    """
    Отображает подтверждение и обрабатывает удаление поста.
    """
    post = get_object_or_404(Post, pk=pk)

    # Проверка, является ли пользователь автором поста (опционально)
    if post.author != request.user:
        messages.error(request, 'У вас нет прав для удаления этого поста.')
        return redirect('blog:post_detail', pk=post.pk)

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Пост успешно удален.')
        return redirect('blog:index')

    return render(request, 'blog/delete_post.html', {'post': post})

# --- Регистрация (опционально) ---
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт {username} создан!')
            # Автоматический вход после регистрации
            login(request, user)
            return redirect('blog:index')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})