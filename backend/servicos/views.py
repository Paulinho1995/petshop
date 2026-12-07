from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import servico
from .serializers import ServicoSerializer


@api_view(['GET', 'POST'])
def listar_ou_criar_servicos(request):
    if request.method == 'GET':
        servicos = servico.objects.all()
        serializer = ServicoSerializer(servicos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    serializer = ServicoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detalhe_servico(request, id):
    try:
        servico_obj = servico.objects.get(pk=id)
    except servico.DoesNotExist:
        return Response(
            {"detail": "Serviço não encontrado."},
            status=status.HTTP_404_NOT_FOUND,
        )

    if request.method == 'GET':
        serializer = ServicoSerializer(servico_obj)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'PUT':
        serializer = ServicoSerializer(servico_obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'PATCH':
        serializer = ServicoSerializer(servico_obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    servico_obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)