from django.urls import path
from .views import detalhe_servico, listar_ou_criar_servicos

urlpatterns = [
    path('servicos/', listar_ou_criar_servicos, name='listar-ou-criar-servicos'),
    path('servicos/<int:id>/', detalhe_servico, name='detalhe-servico'),
]