from django import forms

from apps.clientes.models import Cliente
from apps.core.models import Loja


class VendaForm(forms.Form):

    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.all(),
        label="Cliente",
    )

    loja = forms.ModelChoiceField(
        queryset=Loja.objects.all(),
        label="Loja",
    )

    valor_total = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        label="Valor da Venda",
    )