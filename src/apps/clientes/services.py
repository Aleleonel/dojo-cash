from .models import Cliente

from apps.cashback.models import (
    CarteiraCashback,
)


def criar_cliente(*, dados):

    cliente = Cliente.objects.create(
        nome=dados['nome'],
        cpf=dados['cpf'],
        telefone=dados['telefone'],
        email=dados['email'],
        data_aniversario=dados['data_aniversario'],
    )

    CarteiraCashback.objects.get_or_create(
        cliente=cliente
    )

    return cliente


def atualizar_cliente(*, cliente, dados):

    cliente.nome = dados['nome']
    cliente.cpf = dados['cpf']
    cliente.telefone = dados['telefone']
    cliente.email = dados['email']
    cliente.data_aniversario = dados['data_aniversario']

    cliente.save()