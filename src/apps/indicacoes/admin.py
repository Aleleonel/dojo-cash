from django.contrib import admin

from .models import (
    VoucherIndicacao,
    BonusIndicacao,
)


@admin.register(VoucherIndicacao)
class VoucherIndicacaoAdmin(admin.ModelAdmin):

    list_display = (
        "codigo",
        "cliente_indicador",
        "status",
        "valor_bonus",
        "validade_em",
    )

    search_fields = (
        "codigo",
        "cliente_indicador__nome",
    )

    list_filter = (
        "status",
    )


@admin.register(BonusIndicacao)
class BonusIndicacaoAdmin(admin.ModelAdmin):

    list_display = (
        "cliente",
        "voucher",
        "valor",
        "criado_em",
    )