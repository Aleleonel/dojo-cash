from django.contrib import admin
from .models import MovimentoCashback
from .models import ResgateCashback

from .models import CashbackGerado

from .models import (
    Compra,
    Cashback
)


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'valor_total',
        'percentual_cashback',
        'criado_em',
    )

    search_fields = (
        'cliente__nome',
        'cliente__cpf',
    )

    autocomplete_fields = (
        'cliente',
    )


@admin.register(Cashback)
class CashbackAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'valor',
        'status',
        'disponivel_em',
        'expira_em',
    )

    list_filter = (
        'status',
    )

    search_fields = (
        'cliente__nome',
        'cliente__cpf',
    )

    autocomplete_fields = ['cliente',]


@admin.register(MovimentoCashback)
class MovimentoCashbackAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'tipo',
        'valor',
        'criado_em',
    )

    list_filter = (
        'tipo',
    )

    search_fields = (
        'cliente__nome',
        'cliente__cpf',
    )

    date_hierarchy = 'criado_em'


@admin.register(CashbackGerado)
class CashbackGeradoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'valor',
        'status',
        'disponivel_em',
        'expira_em',
    )

    list_filter = (
        'status',
    )

    search_fields = (
        'cliente__nome',
        'cliente__cpf',
    )

@admin.register(ResgateCashback)
class ResgateCashbackAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'valor',
        'criado_em',
    )

    search_fields = (
        'cliente__nome',
        'cliente__cpf',
    )

    date_hierarchy = 'criado_em'