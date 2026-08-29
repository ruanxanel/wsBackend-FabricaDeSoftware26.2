from django.shortcuts import render
from rest_framework import viewsets, status
from .models import Autor, Livro
from .serializers import AutorSerializer, LivroSerializer
from django.db.models import ProtectedError
from rest_framework.response import Response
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
