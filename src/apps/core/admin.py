from django.contrib import admin

from .models import (
    Empresa,
    Loja
)


@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nome',
        'ativo',
    )


@admin.register(Loja)
class LojaAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nome',
        'empresa',
        'cidade',
        'ativo',
    )

    list_filter = (
        'ativo',
        'empresa',
    )

    search_fields = (
        'nome',
        'cnpj',
    )