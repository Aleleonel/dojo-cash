from django.urls import path

from .views import nova_venda

app_name = "cashback"

urlpatterns = [

    path(
        "nova-venda/",
        nova_venda,
        name="nova_venda",
    ),

]