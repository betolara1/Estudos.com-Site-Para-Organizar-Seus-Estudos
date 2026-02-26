from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Apostila
from django.core.files.uploadedfile import SimpleUploadedFile

class ApostilasTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client = Client()
        self.client.login(username='testuser', password='testpass123')
        self.adicionar_apostilas_url = reverse('adicionar_apostilas')

    def test_adicionar_apostilla_post_success(self):
        pdf_content = b"PDF content"
        pdf_file = SimpleUploadedFile("test.pdf", pdf_content, content_type="application/pdf")
        
        response = self.client.post(self.adicionar_apostilas_url, {
            'titulo': 'Minha Apostila',
            'arquivo': pdf_file
        })
        
        self.assertRedirects(response, self.adicionar_apostilas_url)
        self.assertTrue(Apostila.objects.filter(titulo='Minha Apostila').exists())

    def test_apostila_str(self):
        pdf_file = SimpleUploadedFile("test.pdf", b"content", content_type="application/pdf")
        apostila = Apostila.objects.create(user=self.user, titulo='Teste Str', arquivo=pdf_file)
        self.assertEqual(str(apostila), 'Teste Str')
