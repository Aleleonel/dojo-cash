from django.db.models import Sum

from apps.clientes.models import Cliente
from apps.cashback.models import CarteiraCashback


def dashboard_resumo():

    total_clientes = Cliente.objects.count()

    totais = (
        CarteiraCashback.objects.aggregate(
            saldo_disponivel=Sum(
                "saldo_disponivel"
            ),
            saldo_pendente=Sum(
                "saldo_pendente"
            ),
            saldo_utilizado=Sum(
                "saldo_utilizado"
            ),
        )
    )

    return {
        "total_clientes": total_clientes,

        "saldo_disponivel":
            totais["saldo_disponivel"] or 0,

        "saldo_pendente":
            totais["saldo_pendente"] or 0,

        "saldo_utilizado":
            totais["saldo_utilizado"] or 0,
    }