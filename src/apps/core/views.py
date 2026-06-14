from django.shortcuts import render

from .selectors import (
    dashboard_resumo
)


def dashboard(request):

    context = dashboard_resumo()

    return render(
        request,
        "core/dashboard.html",
        context
    )