from rest_framework import serializers
from .models import servico


class ServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = servico
        fields = ['id', 'titulo', 'categoria', 'preco', 'duracao_minutos']

    def validate_duracao_minutos(self, value):
        if value < 10 or value > 240:
            raise serializers.ValidationError("Duração inválida.")
        return value