from django.shortcuts import render
from rest_framework import viewsets, status
from .models import Autor, Livro
from .serializers import AutorSerializer, LivroSerializer
from django.db.models import ProtectedError
from rest_framework.response import Response
from rest_framework.decorators import action
import requests
# Create your views here.

class AutorViewSet(viewsets.ModelViewSet):

    queryset = Autor.objects.all()
    serializer_class = AutorSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({'error': 'Não é possível deletar esse autor'}, status=status.HTTP_400_BAD_REQUEST)

class LivroViewSet(viewsets.ModelViewSet):

    queryset = Livro.objects.all()
    serializer_class = LivroSerializer

    @action(detail=False, methods=['get'])
    def buscar_externo(self, request):
        isbn = request.query_params.get('isbn')
        if not isbn:
            return Response({'error': 'É necessário informar um ISBN'} , status=status.HTTP_400_BAD_REQUEST)
        try:
            resposta = requests.get(f'https://openlibrary.org/isbn/{isbn}.json')

            if resposta.status_code == 200:
                livro = resposta.json()
            else:
                return Response({'error': 'Livro não encontrado'}, status=status.HTTP_404_NOT_FOUND)
        except requests.exceptions.RequestException:
            return Response({'error': 'Erro ao buscar livro no OpenLibrary'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(livro, status=status.HTTP_200_OK)