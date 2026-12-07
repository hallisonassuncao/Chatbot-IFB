from django.test import TestCase
from .views import responder
from .models import Conteudo, Interacao
class ChatTests(TestCase):
    def test_menu(self): self.assertIn('Editais',responder('menu'))
    def test_conteudo(self):
        Conteudo.objects.create(opcao='1',resposta='Teste')
        self.assertEqual(responder('1'),'Teste')
        self.assertTrue(Interacao.objects.get().encontrado)
    def test_fallback(self): self.assertIn('Não encontrei',responder('xyz'))
