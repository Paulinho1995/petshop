from rest_framework import serializers
from .models import Agendamento

class AgendamentoSerializer(serializers.ModelSerializer):
    cliente_nome = serializers.CharField(source='cliente.nome', read_only=True)
    servico_titulo = serializers.CharField(source='servico.titulo', read_only=True)

    class Meta:
        model = Agendamento
        fields = ['id', 'data_agendamento', 'data_retirada', 'status', 'cliente', 'servico', 'cliente_nome', 'servico_titulo']
        read_only_fields = ['cliente_nome', 'servico_titulo']

    def validate(self, attrs):
        data_agendamento = attrs.get('data_agendamento',
        self.instance.data_agendamento if self.instance else None,)
        data_retirada = attrs.get('data_retirada', self.instance.data_retirada if self.instance else None)
        
        if data_agendamento and data_retirada and data_retirada < data_agendamento:
            raise serializers.ValidationError("A data de retirada não pode ser anterior à data de agendamento.")

        return attrs