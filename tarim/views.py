from django.shortcuts import render
from .models import Ekim


def ekim_listesi(request):
    ekimler = Ekim.objects.select_related("tarla").order_by("-ekim_tarihi")
    return render(request, "tarim/ekim_listesi.html", {"ekimler": ekimler})