from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from .models import Cliente

from .forms import ClienteForm

from .selectors import listar_clientes

from .services import (
    criar_cliente,
    atualizar_cliente
)


def cliente_lista(request):

    busca = request.GET.get('busca')

    page = request.GET.get('page', 1)

    clientes = listar_clientes(
        busca=busca,
        page=page
    )

    template = 'clientes/lista.html'

    if request.htmx:
        template = 'clientes/partials/tabela_clientes.html'

    context = {
        'clientes': clientes
    }

    return render(
        request,
        template,
        context
    )


def cliente_criar(request):

    form = ClienteForm(request.POST or None)

    if form.is_valid():

        criar_cliente(
            dados=form.cleaned_data
        )

        return redirect('clientes:lista')

    context = {
        'form': form
    }

    return render(
        request,
        'clientes/form.html',
        context
    )


def cliente_editar(request, pk):

    cliente = get_object_or_404(
        Cliente,
        pk=pk
    )

    form = ClienteForm(
        request.POST or None,
        instance=cliente
    )

    if form.is_valid():

        atualizar_cliente(
            cliente=cliente,
            dados=form.cleaned_data
        )

        return redirect('clientes:lista')

    context = {
        'form': form
    }

    return render(
        request,
        'clientes/form.html',
        context
    )


def cliente_excluir(request, pk):

    cliente = get_object_or_404(
        Cliente,
        pk=pk
    )

    cliente.soft_delete()

    return redirect('clientes:lista')