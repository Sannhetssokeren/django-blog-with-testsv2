# myproject/urls.py

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views # Импортируем встроенные представления аутентификации

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),
    # Добавляем маршруты для входа/выхода (и других аутентификационных страниц)
    # Эти маршруты будут доступны по адресам /login/, /logout/ и т.д.
    path('accounts/', include('django.contrib.auth.urls')), # <- Добавьте эту строку
    # Альтернатива: добавить каждый маршрут вручную (не рекомендуется, если не нужно кастомизировать)
    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('login/', auth_views.LoginView.as_view(), name='login'),
    # и т.д. для password_reset, password_change и т.п.
]