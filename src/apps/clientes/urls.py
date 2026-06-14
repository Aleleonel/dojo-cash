from django.urls import path

from . import views


app_name = 'clientes'

urlpatterns = [

    path(
        '',
        views.cliente_lista,
        name='lista'
    ),

    path(
        'novo/',
        views.cliente_criar,
        name='criar'
    ),

      path(
        '<int:pk>/carteira/',
        views.cliente_carteira,
        name='carteira'
    ),

    path(
        '<int:pk>/editar/',
        views.cliente_editar,
        name='editar'
    ),

    path(
        '<int:pk>/excluir/',
        views.cliente_excluir,
        name='excluir'
    ),
  
]