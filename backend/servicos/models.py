from django.db import models

class servico(models.Model):
    CATEGORIA_CHOICES = [
        ('BANHO', 'Banho'),
        ('TOSA', 'Tosa'),
        ('CONSULTA', 'Consulta'),
    ]

    titulo = models.CharField(max_length=100)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    duracao_minutos = models.IntegerField()

    def __str__(self):
        return f"{self.titulo} - R${self.preco}"


Servico = servico