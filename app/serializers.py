from rest_framework import serializers
from .models import Autor, Livro

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ['nome', 'nacionalidade', 'biografia']

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = ['titulo', 'ano_de_publicacao', 'isbn', 'numero_de_paginas', 'autor']
