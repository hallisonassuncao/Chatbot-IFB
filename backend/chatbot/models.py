from django.db import models
class Conteudo(models.Model):
    opcao=models.CharField(max_length=2,unique=True)
    resposta=models.TextField()
    fonte=models.URLField(blank=True)
    def __str__(self): return self.opcao
class Interacao(models.Model):
    tema=models.CharField(max_length=20)
    encontrado=models.BooleanField(default=False)
    data=models.DateTimeField(auto_now_add=True)
