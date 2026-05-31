from django.conf import settings

from django.db import models


class AuditoriaModel(models.Model):

    criado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='%(class)s_criado_por',
        blank=True,
        null=True,
    )

    atualizado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='%(class)s_atualizado_por',
        blank=True,
        null=True,
    )

    class Meta:
        abstract = True