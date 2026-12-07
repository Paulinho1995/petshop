from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Agendamento
from .serializers import AgendamentoSerializer


class AgendamentoViewSet(viewsets.ModelViewSet):
    serializer_class = AgendamentoSerializer

    def get_queryset(self):
        queryset = Agendamento.objects.select_related('cliente', 'servico').all()
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param.upper())
        return queryset

    @action(detail=False, methods=['get'])
    def pendentes(self, request):
        pendentes = self.get_queryset().filter(status='AGENDADO')
        serializer = self.get_serializer(pendentes, many=True)
        return Response(serializer.data)