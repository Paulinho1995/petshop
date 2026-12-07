from django.db import models
from clientes.models import Cliente
from servicos.models import servico


class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('Agendado', 'Agendado'),
        ('Concluído', 'Concluído'),
    ]

    data_agendamento = models.DateField()
    data_retirada = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Agendado')
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    servico = models.ForeignKey(servico, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.servico.titulo} - {self.cliente.nome} ({self.status})"