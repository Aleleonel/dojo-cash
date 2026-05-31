from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import CampanhaCashback


@admin.register(CampanhaCashback)
class CampanhaCashbackAdmin(admin.ModelAdmin):

    list_display = (
        "nome",
        "percentual",
        "ativo",
        "data_inicio",
        "data_fim",
    )

    list_filter = (
        "ativo",
    )

    search_fields = (
        "nome",
    )