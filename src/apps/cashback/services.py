from decimal import Decimal

from django.db import transaction
from django.utils import timezone


from .models import (
    Compra,
    Cashback,
    CarteiraCashback,
    MovimentoCashback,
    CashbackGerado,
    ResgateCashback,
)

from apps.indicacoes.models import (
    VoucherIndicacao,
)

from apps.campanhas.services import (
    obter_percentual_cashback,
)

from .constants import (
    PERCENTUAL_CASHBACK,
    DIAS_PARA_LIBERAR,
    DIAS_VALIDADE,
)



def obter_ou_criar_carteira(cliente):

    carteira, _ = CarteiraCashback.objects.get_or_create(
        cliente=cliente
    )

    return carteira


@transaction.atomic
def criar_compra_legado(*, cliente, valor_total):

    compra = Compra.objects.create(
        cliente=cliente,
        valor_total=valor_total,
        percentual_cashback=PERCENTUAL_CASHBACK,
    )

    valor_cashback = (
        valor_total *
        PERCENTUAL_CASHBACK
    ) / Decimal('100')

    agora = timezone.now()

    cashback = Cashback.objects.create(

        cliente=cliente,

        compra=compra,

        valor=valor_cashback,

        disponivel_em=(
            agora +
            timezone.timedelta(days=DIAS_PARA_LIBERAR)
        ),

        expira_em=(
            agora +
            timezone.timedelta(days=DIAS_VALIDADE)
        ),
    )

    return compra, cashback


@transaction.atomic
def criar_compra(

    *,
    loja,
    cliente,
    valor_total,
    ):

    percentual_cashback = obter_percentual_cashback()
    
    compra = Compra.objects.create(
        loja=loja,
        cliente=cliente,
        valor_total=valor_total,
        percentual_cashback = percentual_cashback,
    )

    valor_cashback = (
        Decimal(valor_total)
        * Decimal(percentual_cashback)
    ) / Decimal("100")

    carteira = obter_ou_criar_carteira(
        cliente
    )

    movimento = MovimentoCashback.objects.create(
        cliente=cliente,
        valor=valor_cashback,
        tipo=MovimentoCashback.TIPO_CREDITO,
        observacao=f"Compra #{compra.id}",
    )

    agora = timezone.now()

    cashback_gerado = CashbackGerado.objects.create(
        cliente=cliente,
        movimento=movimento,
        valor=valor_cashback,
        disponivel_em=(
            agora +
            timezone.timedelta(
                days=DIAS_PARA_LIBERAR
            )
        ),
        expira_em=(
            agora +
            timezone.timedelta(
                days=DIAS_VALIDADE
            )
        ),
        status=CashbackGerado.STATUS_PENDENTE,
    )

    carteira.saldo_pendente += valor_cashback

    carteira.save(
        update_fields=[
            "saldo_pendente",
            "atualizado_em",
        ]
    )

    return {
        "compra": compra,
        "movimento": movimento,
        "cashback": cashback_gerado,
        "valor_cashback": valor_cashback,
    }


@transaction.atomic
def liberar_cashbacks():

    agora = timezone.now()

    cashbacks = CashbackGerado.objects.select_for_update().filter(
        status=CashbackGerado.STATUS_PENDENTE,
        disponivel_em__lte=agora,
    )

    total_processados = 0

    for cashback in cashbacks:

        carteira = CarteiraCashback.objects.select_for_update().get(
            cliente=cashback.cliente
        )

        carteira.saldo_pendente -= cashback.valor

        carteira.saldo_disponivel += cashback.valor

        carteira.save(
            update_fields=[
                "saldo_pendente",
                "saldo_disponivel",
                "atualizado_em",
            ]
        )

        MovimentoCashback.objects.create(

            cliente=cashback.cliente,
            valor=cashback.valor,
            tipo=MovimentoCashback.TIPO_LIBERACAO,
            observacao=f"Liberação cashback #{cashback.id}",
        )

        cashback.status = CashbackGerado.STATUS_DISPONIVEL

        cashback.save(
            update_fields=[
                "status",
            ]
        )

        total_processados += 1

    return total_processados


@transaction.atomic
def resgatar_cashback(
    *,
    cliente,
    valor,
    observacao="",
):

    valor = Decimal(valor)

    carteira = (
        CarteiraCashback.objects
        .select_for_update()
        .get(cliente=cliente)
    )

    if valor <= 0:
        raise ValueError(
            "Valor de resgate inválido."
        )

    if carteira.saldo_disponivel < valor:
        raise ValueError(
            "Saldo insuficiente."
        )

    movimento = MovimentoCashback.objects.create(
        cliente=cliente,
        valor=valor,
        tipo=MovimentoCashback.TIPO_RESGATE,
        observacao=observacao,
    )

    resgate = ResgateCashback.objects.create(
        cliente=cliente,
        valor=valor,
        observacao=observacao,
    )

    carteira.saldo_disponivel -= valor

    carteira.saldo_utilizado += valor

    carteira.save(
        update_fields=[
            "saldo_disponivel",
            "saldo_utilizado",
            "atualizado_em",
        ]
    )

    return {
        "movimento": movimento,
        "resgate": resgate,
    }

@transaction.atomic
def gerar_voucher_indicacao(
    *,
    cliente,
    valor_bonus=10,
    validade_dias=30,
):

    voucher = VoucherIndicacao.objects.create(
        cliente_indicador=cliente,
        valor_bonus=valor_bonus,
        validade_em=(
            timezone.now() +
            timezone.timedelta(days=validade_dias)
        ),
    )

    return voucher