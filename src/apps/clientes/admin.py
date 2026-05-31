from django.contrib import admin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nome',
        'cpf',
        'telefone',
        'ativo',
    )

    search_fields = (
        'nome',
        'cpf',
        'telefone',
    )

    list_filter = (
        'ativo',
    )

    ordering = (
        'nome',
    )

    search_fields = (
        'nome',
        'cpf',
    )

    list_per_page = 20