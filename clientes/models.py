from django.db import models


class Cliente(models.Model):
    nome = models.CharField('Nome', max_length=100)
    telefone = models.CharField('Telefone', max_length=20)
    endereco = models.CharField('Endereço', max_length=200)
    email = models.EmailField('E-mail')
    data_cadastro = models.DateTimeField('Data de cadastro', auto_now_add=True)

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['nome']

    def __str__(self):
        return self.nome
