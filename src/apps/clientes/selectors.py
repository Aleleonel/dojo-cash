from django.core.paginator import Paginator

from .models import Cliente


def listar_clientes(*, busca=None, page=1):

    queryset = Cliente.objects.all()

    if busca:
        queryset = queryset.buscar(busca)

    queryset = queryset.only(
        'id',
        'nome',
        'cpf',
        'telefone',
        'ativo',
    )

    paginator = Paginator(queryset, 10)

    return paginator.get_page(page)