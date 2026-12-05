from django.db import models


class Ingrediente(models.Model):
    nome = models.CharField('Nome', max_length=50)
    alergeno = models.BooleanField('Alérgeno', default=False)
    disponivel = models.BooleanField('Disponível', default=True)

    class Meta:
        verbose_name = 'Ingrediente'
        verbose_name_plural = 'Ingredientes'
        ordering = ['nome']

    def __str__(self):
        return self.nome
