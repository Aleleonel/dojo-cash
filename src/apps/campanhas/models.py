from django.db import models


class CampanhaCashback(models.Model):

    nome = models.CharField(
        max_length=255,
        unique=True,
    )

    percentual = models.DecimalField(
        max_digits=5,
        decimal_places=2,
    )

    ativo = models.BooleanField(
        default=True,
        db_index=True,
    )

    data_inicio = models.DateTimeField()

    data_fim = models.DateTimeField()

    criado_em = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ['nome']

    def __str__(self):
        return self.nome