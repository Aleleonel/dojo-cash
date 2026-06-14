from django.core.paginator import Paginator

from .models import Cliente


def listar_clientes(*, busca=None, page=1):

    queryset = (
        Cliente.objects
        .select_related('carteira')
    )

    if busca:
        queryset = queryset.buscar(busca)

    queryset = queryset.only(
        'id',
        'nome',
        'cpf',
        'telefone',
        'ativo',

        'carteira__saldo_disponivel',
        'carteira__saldo_pendente',
    )

    paginator = Paginator(
        queryset,
        10
    )

    return paginator.get_page(page)