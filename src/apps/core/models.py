from django.db import models


class Empresa(models.Model):

    nome = models.CharField(
        max_length=255,
        unique=True,
    )

    ativo = models.BooleanField(
        default=True,
        db_index=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ['nome']

    def __str__(self):
        return self.nome


class Loja(models.Model):

    empresa = models.ForeignKey(
        Empresa,
        on_delete=models.PROTECT,
        related_name='lojas',
    )

    nome = models.CharField(
        max_length=255,
    )

    cnpj = models.CharField(
        max_length=18,
        unique=True,
    )

    telefone = models.CharField(
        max_length=20,
    )

    cidade = models.CharField(
        max_length=255,
    )

    ativo = models.BooleanField(
        default=True,
        db_index=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ['nome']

        indexes = [
            models.Index(fields=['empresa']),
            models.Index(fields=['ativo']),
        ]

    def __str__(self):
        return self.nome