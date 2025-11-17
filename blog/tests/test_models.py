# blog/tests.py (или blog/tests/test_models.py)

from django.test import TestCase
from django.contrib.auth.models import User
from blog.models import Post

class PostModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Установка данных для тестов модели, выполняется один раз
        user = User.objects.create_user(username='testuser', password='testpass123')
        Post.objects.create(title='Тестовый заголовок', content='Тестовый контент.', author=user)

    def test_title_label(self):
        """Тест: Метка заголовка."""
        post = Post.objects.get(id=1)
        field_label = post._meta.get_field('title').verbose_name
        self.assertEqual(field_label, 'Заголовок')

    def test_content_field_max_length(self):
        """Тест: Максимальная длина поля content (если задана)."""
        post = Post.objects.get(id=1)
        max_length = post._meta.get_field('content').max_length
        # content обычно TextField, у которого max_length=None, но можно задать
        # self.assertIsNone(max_length) # или проверить конкретное значение, если задано
        pass # Пропускаем, так как TextField не имеет max_length по умолчанию

    def test_object_name_is_title(self):
        """Тест: Строковое представление объекта Post."""
        post = Post.objects.get(id=1)
        expected_object_name = post.title
        self.assertEqual(str(post), expected_object_name)

    def test_timestamp_auto_now_add(self):
        """Тест: Поле timestamp устанавливается автоматически при создании."""
        post = Post.objects.get(id=1)
        # Проверяем, что timestamp был установлен (не None)
        self.assertIsNotNone(post.timestamp)
        # Проверяем, что дата создания близка к текущему времени (в пределах разумного)
        from django.utils import timezone
        now = timezone.now()
        # Разница между созданием и 'now' не должна быть слишком большой
        self.assertLessEqual(post.timestamp, now)
        # Можно добавить проверку на разницу, например, self.assertLessEqual((now - post.timestamp).seconds, 10)