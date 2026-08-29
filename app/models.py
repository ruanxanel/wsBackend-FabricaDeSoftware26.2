from django.db import models

# Create your models here.

class Autor(models.Model):

    nome = models.CharField(max_length=80)
    nacionalidade = models.CharField(max_length=80, blank=True, null=True)
    biografia = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.nome


class Livro(models.Model):

    titulo = models.CharField(max_length=80)
    ano_de_publicacao = models.IntegerField()
    isbn = models.CharField(max_length=13) #? isbn é tipo um rg de um livro
    numero_de_paginas = models.IntegerField()
    autor = models.ForeignKey (Autor, on_delete=models.PROTECT, related_name='livros')

    def __str__(self):
        return self.titulo
    