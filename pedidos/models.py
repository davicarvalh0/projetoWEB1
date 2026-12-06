from django.db import models

class Pedido(models.Model):
    STATUS_CHOICES = [
        ('recebido', 'Recebido'),
        ('em_preparo', 'Em preparo'),
        ('saiu_entrega', 'Saiu para entrega'),
        ('entregue', 'Entregue'),
        ('cancelado', 'Cancelado'),
    ]
    PAGAMENTO_CHOICES = [
        ('dinheiro', 'Dinheiro'),
        ('pix', 'Pix'),
        ('cartao', 'Cartão'),
    ]
    TIPO_CHOICES = [
        ('delivery', 'Delivery'),
        ('retirada', 'Retirada'),
    ]

    cliente = models.ForeignKey('clientes.Cliente', on_delete=models.CASCADE, related_name='pedidos')
    data_hora = models.DateTimeField('Data e hora', auto_now_add=True)
    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='recebido')
    forma_pagamento = models.CharField('Forma de pagamento', max_length=20, choices=PAGAMENTO_CHOICES)
    tipo = models.CharField('Tipo', max_length=20, choices=TIPO_CHOICES)
    observacao = models.TextField('Observação', blank=True)
    produtos = models.ManyToManyField('cardapio.Produto', through='ItemPedido', related_name='pedidos')

    def __str__(self):
        return f'Pedido {self.pk} - {self.cliente}'


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey('cardapio.Produto', on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField('Quantidade', default=1)
    preco_unitario = models.DecimalField('Preço unitário', max_digits=8, decimal_places=2)

    def __str__(self):
        return f'{self.quantidade}x {self.produto}'