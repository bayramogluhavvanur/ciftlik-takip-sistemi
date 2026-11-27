from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Tarla, Ekim
from .forms import EkimForm


@login_required
def ekim_listesi(request):
    ekimler = Ekim.objects.select_related("tarla").order_by("-ekim_tarihi")
    yillar = [d.year for d in Ekim.objects.dates("ekim_tarihi", "year", order="DESC")]
    secili_yil = request.GET.get("yil", "")
    if secili_yil:
        ekimler = ekimler.filter(ekim_tarihi__year=secili_yil)
    return render(
        request,
        "tarim/ekim_listesi.html",
        {
            "ekimler": ekimler,
            "yillar": yillar,
            "secili_yil": secili_yil,
        },
    )


class TarlaListView(LoginRequiredMixin, ListView):
    model = Tarla
    template_name = "tarim/tarla_listesi.html"
    context_object_name = "tarlalar"


class TarlaCreateView(LoginRequiredMixin, CreateView):
    model = Tarla
    fields = ["isim", "donum", "notlar"]
    template_name = "tarim/form.html"
    success_url = reverse_lazy("tarla_listesi")


class TarlaUpdateView(LoginRequiredMixin, UpdateView):
    model = Tarla
    fields = ["isim", "donum", "notlar"]
    template_name = "tarim/form.html"
    success_url = reverse_lazy("tarla_listesi")


class TarlaDeleteView(LoginRequiredMixin, DeleteView):
    model = Tarla
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("tarla_listesi")


class EkimCreateView(LoginRequiredMixin, CreateView):
    model = Ekim
    form_class = EkimForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("ekim_listesi")


class EkimUpdateView(LoginRequiredMixin, UpdateView):
    model = Ekim
    form_class = EkimForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("ekim_listesi")


class EkimDeleteView(LoginRequiredMixin, DeleteView):
    model = Ekim
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("ekim_listesi")
