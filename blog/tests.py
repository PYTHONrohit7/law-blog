from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Post, Category, Tag

class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testauthor', password='testpass123')
        self.category = Category.objects.create(name='Test Category', slug='test-category')
        self.post = Post.objects.create(
            title='Test Post',
            author=self.user,
            category=self.category,
            excerpt='Test excerpt',
            content='Test content',
            status='published'
        )

    def test_post_creation(self):
        self.assertEqual(self.post.title, 'Test Post')
        self.assertEqual(self.post.author.username, 'testauthor')
        self.assertTrue(self.post.slug)

    def test_post_absolute_url(self):
        self.assertTrue('/article/' in self.post.get_absolute_url())


class LoginTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass123')

    def test_user_login(self):
        response = self.client.post('/users/login/', {
            'username': 'testuser',
            'password': 'testpass123'
        }, follow=True)
        self.assertTrue(response.wsgi_request.user.is_authenticated)


class PostApprovalTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='author', password='pass123')
        self.admin = User.objects.create_superuser(username='admin', email='admin@test.com', password='pass123')
        self.category = Category.objects.create(name='Test', slug='test')
        self.post = Post.objects.create(
            title='Pending Post',
            author=self.user,
            category=self.category,
            excerpt='Test',
            content='Test',
            status='submitted'
        )

    def test_post_approval_flow(self):
        self.assertEqual(self.post.status, 'submitted')
        self.post.status = 'published'
        self.post.save()
        self.assertEqual(self.post.status, 'published')
