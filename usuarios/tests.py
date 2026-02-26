from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User

class UsuariosTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.username = 'testuser'
        self.password = 'testpass123'
        self.cadastro_url = reverse('cadastro')
        self.login_url = reverse('login')
        self.index_url = reverse('index')

    def test_cadastro_get(self):
        response = self.client.get(self.cadastro_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'cadastro.html')

    def test_cadastro_post_success(self):
        response = self.client.post(self.cadastro_url, {
            'username': 'newuser',
            'senha': 'newpassword',
            'confirmar_senha': 'newpassword'
        })
        # Use explicit '/' as redir target
        self.assertRedirects(response, '/')
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_cadastro_post_passwords_dont_match(self):
        response = self.client.post(self.cadastro_url, {
            'username': 'mismatch',
            'senha': 'pass1',
            'confirmar_senha': 'pass2'
        })
        self.assertRedirects(response, '/usuarios/cadastro/')
        self.assertFalse(User.objects.filter(username='mismatch').exists())

    def test_login_success(self):
        User.objects.create_user(username=self.username, password=self.password)
        response = self.client.post(self.login_url, {
            'username': self.username,
            'senha': self.password
        })
        self.assertRedirects(response, '/')

    def test_login_failure(self):
        response = self.client.post(self.login_url, {
            'username': 'wronguser',
            'senha': 'wrongpassword'
        })
        self.assertRedirects(response, self.login_url)
