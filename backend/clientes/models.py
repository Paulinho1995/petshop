from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20, unique=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} ({self.telefone})"