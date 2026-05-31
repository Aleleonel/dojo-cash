from django.core.management.base import BaseCommand

from django.utils import timezone

from apps.cashback.models import Cashback


class Command(BaseCommand):

    help = 'Processa cashback pendente e expirado'

    def handle(self, *args, **kwargs):

        agora = timezone.now()

        liberados = Cashback.objects.filter(
            status=Cashback.STATUS_PENDENTE,
            disponivel_em__lte=agora,
        ).update(
            status=Cashback.STATUS_DISPONIVEL
        )

        expirados = Cashback.objects.filter(
            status=Cashback.STATUS_DISPONIVEL,
            expira_em__lt=agora,
        ).update(
            status=Cashback.STATUS_EXPIRADO
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'{liberados} liberados | '
                f'{expirados} expirados'
            )
        )