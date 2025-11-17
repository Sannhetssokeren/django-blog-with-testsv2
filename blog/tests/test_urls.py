# blog/tests.py (или blog/tests/test_urls.py)

from django.test import TestCase, Client
from django.urls import reverse, resolve
from blog import views

class PostUrlTest(TestCase):
    def test_index_url_resolves_to_index_view(self):
        """Тест: URL главной страницы разрешается в правильное представление."""
        found = resolve('/blog/') # или используйте reverse('blog:index')
        self.assertEqual(found.func, views.index)

    def test_post_detail_url_resolves_to_post_detail_view(self):
        """Тест: URL страницы деталей поста разрешается в правильное представление."""
        found = resolve('/blog/post/1/') # или используйте reverse('blog:post_detail', kwargs={'pk': 1})
        self.assertEqual(found.func, views.post_detail)

    def test_create_post_url_resolves_to_create_post_view(self):
        """Тест: URL страницы создания поста разрешается в правильное представление."""
        found = resolve('/blog/create/')
        self.assertEqual(found.func, views.create_post)

    def test_edit_post_url_resolves_to_edit_post_view(self):
        """Тест: URL страницы редактирования поста разрешается в правильное представление."""
        found = resolve('/blog/post/1/edit/')
        self.assertEqual(found.func, views.edit_post)

    def test_delete_post_url_resolves_to_delete_post_view(self):
        """Тест: URL страницы удаления поста разрешается в правильное представление."""
        found = resolve('/blog/post/1/delete/')
        self.assertEqual(found.func, views.delete_post)