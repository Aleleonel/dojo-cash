from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from .models import (
    VoucherIndicacao,
    BonusIndicacao,
)

from apps.cashback.models import (
    CarteiraCashback,
    MovimentoCashback,
)


@transaction.atomic
def utilizar_voucher_indicacao(
    *,
    codigo,
    cliente_indicado,
):

    voucher = VoucherIndicacao.objects.select_for_update().get(
        codigo=codigo,
        status=VoucherIndicacao.STATUS_ATIVO,
    )

    if voucher.expirado():
        raise ValueError(
            "Voucher expirado."
        )

    if voucher.cliente_indicador == cliente_indicado:
        raise ValueError(
            "Não é permitido utilizar o próprio voucher."
        )

    valor_bonus = voucher.valor_bonus

    carteira_indicador, _ = (
        CarteiraCashback.objects.get_or_create(
            cliente=voucher.cliente_indicador
        )
    )

    carteira_indicado, _ = (
        CarteiraCashback.objects.get_or_create(
            cliente=cliente_indicado
        )
    )

    carteira_indicador.saldo_disponivel += valor_bonus
    carteira_indicado.saldo_disponivel += valor_bonus

    carteira_indicador.save()
    carteira_indicado.save()

    MovimentoCashback.objects.create(
        cliente=voucher.cliente_indicador,
        valor=valor_bonus,
        tipo=MovimentoCashback.TIPO_BONUS,
        observacao=(
            f"Bônus indicação "
            f"{voucher.codigo}"
        ),
    )

    MovimentoCashback.objects.create(
        cliente=cliente_indicado,
        valor=valor_bonus,
        tipo=MovimentoCashback.TIPO_BONUS,
        observacao=(
            f"Bônus indicação "
            f"{voucher.codigo}"
        ),
    )

    BonusIndicacao.objects.create(
        cliente=voucher.cliente_indicador,
        voucher=voucher,
        valor=valor_bonus,
        observacao="Indicador",
    )

    BonusIndicacao.objects.create(
        cliente=cliente_indicado,
        voucher=voucher,
        valor=valor_bonus,
        observacao="Indicado",
    )

    voucher.status = (
        VoucherIndicacao.STATUS_UTILIZADO
    )

    voucher.cliente_indicado = (
        cliente_indicado
    )

    voucher.utilizado_em = (
        timezone.now()
    )

    voucher.save()

    return voucher