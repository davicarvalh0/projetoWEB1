from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.TextField()

    def __str__(self):
        return self.nome


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    quantidade_pecas = models.PositiveIntegerField(default=1)
    foto = models.ImageField(
        upload_to="produtos/",
        blank=True,
        default="",
    )
    disponivel = models.BooleanField(default=True)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name="produtos",
    )
    ingredientes = models.ManyToManyField(
        "ingredientes.Ingrediente",
        related_name="produtos",
        blank=True,
    )

    def __str__(self):
        return self.nome
