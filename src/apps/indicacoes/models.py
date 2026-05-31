from decimal import Decimal
import secrets

from django.db import models
from django.utils import timezone


class VoucherIndicacao(models.Model):

    STATUS_ATIVO = "ativo"
    STATUS_UTILIZADO = "utilizado"
    STATUS_EXPIRADO = "expirado"

    STATUS_CHOICES = [
        (STATUS_ATIVO, "Ativo"),
        (STATUS_UTILIZADO, "Utilizado"),
        (STATUS_EXPIRADO, "Expirado"),
    ]

    codigo = models.CharField(
        max_length=20,
        unique=True,
        db_index=True,
    )

    cliente_indicador = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='vouchers_gerados',
        db_index=True,
    )

    cliente_indicado = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='vouchers_utilizados',
        blank=True,
        null=True,
    )

    valor_bonus = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("10.00"),
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_ATIVO,
        db_index=True,
    )

    validade_em = models.DateTimeField(
        db_index=True,
    )

    utilizado_em = models.DateTimeField(
        blank=True,
        null=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    class Meta:

        ordering = ['-criado_em']

        indexes = [
            models.Index(fields=['codigo']),
            models.Index(fields=['status']),
            models.Index(fields=['cliente_indicador']),
            models.Index(fields=['validade_em']),
        ]

    def save(self, *args, **kwargs):

        if not self.codigo:

            self.codigo = (
                secrets.token_hex(4)
                .upper()
            )

        super().save(*args, **kwargs)

    def expirado(self):

        return (
            timezone.now() >
            self.validade_em
        )

    def __str__(self):

        return (
            f"{self.codigo} - "
            f"{self.cliente_indicador.nome}"
        )


class BonusIndicacao(models.Model):

    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='bonus_indicacoes',
        db_index=True,
    )

    voucher = models.ForeignKey(
        VoucherIndicacao,
        on_delete=models.PROTECT,
        related_name='bonus_gerados',
        db_index=True,
    )

    valor = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    observacao = models.CharField(
        max_length=255,
        blank=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    class Meta:

        ordering = ['-criado_em']

    def __str__(self):

        return (
            f"{self.cliente.nome} - "
            f"R$ {self.valor}"
        )