from django.shortcuts import get_object_or_404

from .models import Cliente

from apps.cashback.models import (
    CarteiraCashback,
    MovimentoCashback,
)


def obter_carteira_cliente(*, cliente_id):

    cliente = get_object_or_404(
        Cliente,
        pk=cliente_id
    )

    carteira, _ = (
        CarteiraCashback.objects.get_or_create(
            cliente=cliente
        )
    )

    movimentos = (
        MovimentoCashback.objects
        .filter(cliente=cliente)
        .order_by('-criado_em')[:20]
    )

    return {
        "cliente": cliente,
        "carteira": carteira,
        "movimentos": movimentos,
    }