from decimal import Decimal

from django.db import models
from django.utils import timezone

from apps.clientes.models import Cliente
from apps.core.models import Loja

import secrets


class Compra(models.Model):

    loja = models.ForeignKey(
        Loja,
        on_delete=models.PROTECT,
        related_name='compras',
        db_index=True,
    )

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='compras',
        db_index=True,
    )

    valor_total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    percentual_cashback = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal('5.00')
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    class Meta:

        ordering = ['-criado_em']

        indexes = [
            models.Index(fields=['cliente']),
            models.Index(fields=['criado_em']),
        ]

    def __str__(self):
        return f'Compra #{self.id}'


class Cashback(models.Model):

    STATUS_PENDENTE = 'pendente'
    STATUS_DISPONIVEL = 'disponivel'
    STATUS_UTILIZADO = 'utilizado'
    STATUS_EXPIRADO = 'expirado'

    STATUS_CHOICES = [
        (STATUS_PENDENTE, 'Pendente'),
        (STATUS_DISPONIVEL, 'Disponível'),
        (STATUS_UTILIZADO, 'Utilizado'),
        (STATUS_EXPIRADO, 'Expirado'),
    ]

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='cashbacks',
        db_index=True,
    )

    compra = models.OneToOneField(
        Compra,
        on_delete=models.PROTECT,
        related_name='cashback',
    )

    valor = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDENTE,
        db_index=True,
    )

    disponivel_em = models.DateTimeField(
        db_index=True,
    )

    expira_em = models.DateTimeField(
        db_index=True,
    )

    utilizado_em = models.DateTimeField(
        blank=True,
        null=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ['-criado_em']

        indexes = [
            models.Index(fields=['cliente', 'status']),
            models.Index(fields=['status']),
            models.Index(fields=['disponivel_em']),
            models.Index(fields=['expira_em']),
        ]

    def esta_disponivel(self):

        agora = timezone.now()

        return (
            self.status == self.STATUS_DISPONIVEL
            and self.disponivel_em <= agora
            and self.expira_em >= agora
        )

    def __str__(self):
        return f'Cashback #{self.id}'
    

class CarteiraCashback(models.Model):

    cliente = models.OneToOneField(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='carteira'
    )

    saldo_disponivel = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    saldo_pendente = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    saldo_utilizado = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    saldo_expirado = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    atualizado_em = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"Carteira - {self.cliente.nome}"

class MovimentoCashback(models.Model):

    TIPO_CREDITO = "credito"

    TIPO_LIBERACAO = "liberacao"

    TIPO_RESGATE = "resgate"

    TIPO_EXPIRACAO = "expiracao"

    TIPO_AJUSTE = "ajuste"

    TIPO_BONUS = "bonus"

    TIPOS = [

        (TIPO_CREDITO, "Crédito"),

        (TIPO_LIBERACAO, "Liberação"),

        (TIPO_RESGATE, "Resgate"),

        (TIPO_EXPIRACAO, "Expiração"),

        (TIPO_AJUSTE, "Ajuste"),

        (TIPO_BONUS, "Bônus"),
    ]

    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='movimentos_cashback',
        db_index=True,
    )

    valor = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPOS,
        db_index=True,
    )

    observacao = models.TextField(
        blank=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    class Meta:

        ordering = ['-criado_em']

        indexes = [
            models.Index(fields=['cliente']),
            models.Index(fields=['tipo']),
            models.Index(fields=['criado_em']),
        ]

    def __str__(self):
        return f"{self.cliente.nome} - {self.tipo} - {self.valor}"
    

class CashbackGerado(models.Model):

    STATUS_PENDENTE = "pendente"
    STATUS_DISPONIVEL = "disponivel"
    STATUS_UTILIZADO = "utilizado"
    STATUS_EXPIRADO = "expirado"

    STATUS_CHOICES = [
        (STATUS_PENDENTE, "Pendente"),
        (STATUS_DISPONIVEL, "Disponível"),
        (STATUS_UTILIZADO, "Utilizado"),
        (STATUS_EXPIRADO, "Expirado"),
    ]

    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='cashbacks_gerados',
        db_index=True,
    )

    movimento = models.ForeignKey(
        'cashback.MovimentoCashback',
        on_delete=models.PROTECT,
        related_name='cashbacks',
    )

    valor = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    disponivel_em = models.DateTimeField(
        db_index=True,
    )

    expira_em = models.DateTimeField(
        db_index=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDENTE,
        db_index=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ['-criado_em']

        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['disponivel_em']),
            models.Index(fields=['expira_em']),
        ]

    def __str__(self):
        return (
            f"{self.cliente.nome} - "
            f"R$ {self.valor} - "
            f"{self.status}"
        ) 

class ResgateCashback(models.Model):

    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.PROTECT,
        related_name='resgates',
        db_index=True,
    )

    valor = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    observacao = models.TextField(
        blank=True,
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    class Meta:

        ordering = ['-criado_em']

        indexes = [
            models.Index(fields=['cliente']),
            models.Index(fields=['criado_em']),
        ]

    def __str__(self):
        return f"{self.cliente.nome} - R$ {self.valor}"
    

