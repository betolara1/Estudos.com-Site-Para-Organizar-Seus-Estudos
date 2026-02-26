from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Categoria, Flashcard

class FlashcardTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client = Client()
        self.client.login(username='testuser', password='testpass123')
        self.categoria = Categoria.objects.create(nome='Python')
        self.novo_flashcard_url = reverse('novo_flashcard')

    def test_categoria_str(self):
        self.assertEqual(str(self.categoria), 'Python')

    def test_flashcard_creation(self):
        flashcard = Flashcard.objects.create(
            user=self.user,
            pergunta='O que é Django?',
            resposta='Um framework web.',
            categoria=self.categoria,
            dificuldade='F'
        )
        self.assertEqual(flashcard.css_dificuldade, 'flashcard-facil')

    def test_novo_flashcard_post(self):
        response = self.client.post(self.novo_flashcard_url, {
            'pergunta': 'Qual a versão do Django?',
            'resposta': '4.2',
            'categoria': self.categoria.id,
            'dificuldade': 'M'
        })
        self.assertRedirects(response, '/flashcard/novo_flashcard/')
        self.assertTrue(Flashcard.objects.filter(pergunta='Qual a versão do Django?').exists())
