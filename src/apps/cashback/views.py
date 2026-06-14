from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import VendaForm
from .services import criar_compra


def nova_venda(request):

    if request.method == "POST":

        form = VendaForm(request.POST)

        if form.is_valid():

            criar_compra(
                loja=form.cleaned_data["loja"],
                cliente=form.cleaned_data["cliente"],
                valor_total=form.cleaned_data["valor_total"],
            )

            messages.success(
                request,
                "Venda registrada com sucesso."
            )

            return redirect(
                "cashback:nova_venda"
            )

    else:

        form = VendaForm()

    return render(
        request,
        "cashback/nova_venda.html",
        {
            "form": form
        }
    )