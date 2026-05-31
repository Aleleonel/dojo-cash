from django.db import models
from django.db.models import Q


class ClienteQuerySet(models.QuerySet):

    def ativos(self):
        return self.filter(ativo=True)

    def buscar(self, termo):

        return self.filter(
            Q(nome__icontains=termo) |
            Q(cpf__icontains=termo) |
            Q(telefone__icontains=termo)
        )


class ClienteManager(models.Manager):

    def get_queryset(self):
        return ClienteQuerySet(
            self.model,
            using=self._db
        ).filter(
            ativo=True
        )

    def buscar(self, termo):
        return self.get_queryset().buscar(termo)


class Cliente(models.Model):

    nome = models.CharField(
        max_length=255,
        db_index=True
    )

    cpf = models.CharField(
        max_length=14,
        unique=True
    )

    telefone = models.CharField(
        max_length=20,
        db_index=True
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    data_aniversario = models.DateField()

    ativo = models.BooleanField(
        default=True,
        db_index=True
    )

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    atualizado_em = models.DateTimeField(
        auto_now=True
    )

    objects = ClienteManager()

    all_objects = models.Manager()

    class Meta:

        ordering = ['nome']

        indexes = [
            models.Index(fields=['nome']),
            models.Index(fields=['cpf']),
            models.Index(fields=['telefone']),
            models.Index(fields=['ativo']),
        ]

    def soft_delete(self):
        self.ativo = False
        self.save(update_fields=['ativo'])

    def __str__(self):
        return self.nome