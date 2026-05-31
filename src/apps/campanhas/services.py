from django.utils import timezone

from .models import CampanhaCashback


def obter_percentual_cashback():

    agora = timezone.now()

    campanha = (
        CampanhaCashback.objects
        .filter(
            ativo=True,
            data_inicio__lte=agora,
            data_fim__gte=agora,
        )
        .order_by('-percentual')
        .first()
    )

    if campanha:
        return campanha.percentual

    return 5