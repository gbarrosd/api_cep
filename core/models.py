from django.db import models


class Cidade(models.Model):
    nome = models.CharField(max_length=100)
    cep = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nome}"