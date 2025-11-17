# blog/tests.py (или blog/tests/test_views.py)

from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from blog.models import Post

class PostViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.post = Post.objects.create(title='Тестовый пост', content='Содержание тестового поста.', author=self.user)

    def test_index_view_status_code(self):
        """Тест: Статус код главной страницы."""
        response = self.client.get(reverse('blog:index'))
        self.assertEqual(response.status_code, 200)

    def test_index_view_uses_correct_template(self):
        """Тест: Главная страница использует правильный шаблон."""
        response = self.client.get(reverse('blog:index'))
        self.assertTemplateUsed(response, 'blog/index.html')

    def test_post_detail_view_status_code(self):
        """Тест: Статус код страницы деталей поста."""
        response = self.client.get(reverse('blog:post_detail', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 200)

    def test_post_detail_view_uses_correct_template(self):
        """Тест: Страница деталей поста использует правильный шаблон."""
        response = self.client.get(reverse('blog:post_detail', kwargs={'pk': self.post.pk}))
        self.assertTemplateUsed(response, 'blog/post_detail.html')

    def test_post_detail_view_shows_correct_post(self):
        """Тест: На странице деталей отображается правильный пост."""
        response = self.client.get(reverse('blog:post_detail', kwargs={'pk': self.post.pk}))
        self.assertContains(response, self.post.title)
        self.assertContains(response, self.post.content)

    def test_create_post_view_requires_login(self):
        """Тест: Страница создания поста требует авторизации."""
        response = self.client.get(reverse('blog:create_post'))
        # Ожидаем редирект на страницу входа (status 302)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('blog:create_post')}")

    def test_create_post_view_success(self):
        """Тест: Успешное создание поста для авторизованного пользователя."""
        self.client.login(username='testuser', password='testpass123')

        post_data = {
            'title': 'Новый тестовый пост',
            'content': 'Содержание нового тестового поста.',
        }
        response = self.client.post(reverse('blog:create_post'), post_data)
        # После успешного создания должен быть редирект на главную
        self.assertRedirects(response, reverse('blog:index'))

        # Проверяем, что пост действительно создан в БД
        self.assertTrue(Post.objects.filter(title='Новый тестовый пост').exists())

    def test_edit_post_view_requires_login(self):
        """Тест: Страница редактирования поста требует авторизации."""
        response = self.client.get(reverse('blog:edit_post', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('blog:edit_post', kwargs={'pk': self.post.pk})}")

    def test_delete_post_view_requires_login(self):
        """Тест: Страница удаления поста требует авторизации."""
        response = self.client.get(reverse('blog:delete_post', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('blog:delete_post', kwargs={'pk': self.post.pk})}")

    # Дополнительно: тест на проверку прав доступа (если реализована проверка авторства)
    # def test_edit_post_requires_author(self):
    #     another_user = User.objects.create_user(username='another_user', password='pass')
    #     another_post = Post.objects.create(title='Другой пост', content='...', author=another_user)
    #     self.client.login(username='testuser', password='testpass123')
    #     response = self.client.get(reverse('blog:edit_post', kwargs={'pk': another_post.pk}))
    #     # Ожидаем ошибку 403 или редирект
    #     self.assertEqual(response.status_code, 403) # или 302, в зависимости от реализации в views