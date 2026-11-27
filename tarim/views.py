from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from django.db.models import Sum
from .forms import EkimForm, HasatForm
from .models import Tarla, Ekim, Hasat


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

class HasatListView(LoginRequiredMixin, ListView):
    model = Hasat
    template_name = "tarim/hasat_listesi.html"
    context_object_name = "hasatlar"

    def _yil(self):
        y = self.request.GET.get("yil", "")
        return y if y.isdigit() else ""

    def get_queryset(self):
        qs = Hasat.objects.select_related("ekim__tarla").order_by("-bicim_tarihi")
        if self._yil():
            qs = qs.filter(bicim_tarihi__year=self._yil())
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        qs = self.object_list
        ctx["yillar"] = [d.year for d in Hasat.objects.dates("bicim_tarihi", "year", order="DESC")]
        ctx["secili_yil"] = self._yil()
        ctx["genel_toplam"] = qs.aggregate(t=Sum("balya_sayisi"))["t"] or 0
        ctx["tur_toplam"] = (
            qs.values("urun_turu").annotate(toplam=Sum("balya_sayisi")).order_by("urun_turu")
        )
        ctx["tarla_toplam"] = (
            qs.values("ekim__tarla__isim", "urun_turu")
            .annotate(toplam=Sum("balya_sayisi"))
            .order_by("ekim__tarla__isim", "urun_turu")
        )
        return ctx


class HasatCreateView(LoginRequiredMixin, CreateView):
    model = Hasat
    form_class = HasatForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("hasat_listesi")


class HasatUpdateView(LoginRequiredMixin, UpdateView):
    model = Hasat
    form_class = HasatForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("hasat_listesi")


class HasatDeleteView(LoginRequiredMixin, DeleteView):
    model = Hasat
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("hasat_listesi")