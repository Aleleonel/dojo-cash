from django.db.models import Sum

from django.utils import timezone

from .models import Cashback


def obter_cashbacks_disponiveis(*, cliente):

    agora = timezone.now()

    return Cashback.objects.filter(
        cliente=cliente,
        status=Cashback.STATUS_DISPONIVEL,
        disponivel_em__lte=agora,
        expira_em__gte=agora,
    )


def obter_saldo_cliente(*, cliente):

    saldo = obter_cashbacks_disponiveis(
        cliente=cliente
    ).aggregate(
        total=Sum('valor')
    )['total']

    return saldo or 0