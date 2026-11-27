from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Q
from django.db.models.functions import TruncMonth
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import HayvanForm, AsiForm, YemForm, IlacForm
from .models import Hayvan, Asi, YemKaydi, Ilac


# ---------- Hayvan ----------
class HayvanListView(LoginRequiredMixin, ListView):
    model = Hayvan
    template_name = "hayvanlar/hayvan_listesi.html"
    context_object_name = "hayvanlar"


class HayvanCreateView(LoginRequiredMixin, CreateView):
    model = Hayvan
    form_class = HayvanForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("hayvan_listesi")


class HayvanUpdateView(LoginRequiredMixin, UpdateView):
    model = Hayvan
    form_class = HayvanForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("hayvan_listesi")


class HayvanDeleteView(LoginRequiredMixin, DeleteView):
    model = Hayvan
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("hayvan_listesi")


# ---------- Aşı ----------
class AsiListView(LoginRequiredMixin, ListView):
    model = Asi
    template_name = "hayvanlar/asi_listesi.html"
    context_object_name = "asilar"

    def _hayvan_id(self):
        h = self.request.GET.get("hayvan", "")
        return h if h.isdigit() else None

    def get_queryset(self):
        qs = Asi.objects.select_related("hayvan").order_by("-tarih")
        if self._hayvan_id():
            qs = qs.filter(hayvan_id=self._hayvan_id())
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["hayvan"] = Hayvan.objects.filter(pk=self._hayvan_id()).first() if self._hayvan_id() else None
        return ctx


class AsiCreateView(LoginRequiredMixin, CreateView):
    model = Asi
    form_class = AsiForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("asi_listesi")

    def get_initial(self):
        initial = super().get_initial()
        h = self.request.GET.get("hayvan", "")
        if h.isdigit():
            initial["hayvan"] = h
        return initial


class AsiUpdateView(LoginRequiredMixin, UpdateView):
    model = Asi
    form_class = AsiForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("asi_listesi")


class AsiDeleteView(LoginRequiredMixin, DeleteView):
    model = Asi
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("asi_listesi")


# ---------- Yem ----------
class YemListView(LoginRequiredMixin, ListView):
    model = YemKaydi
    template_name = "hayvanlar/yem_listesi.html"
    context_object_name = "kayitlar"

    def get_queryset(self):
        return YemKaydi.objects.select_related("hayvan").order_by("-tarih")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["aylik"] = (
            YemKaydi.objects.annotate(ay=TruncMonth("tarih"))
            .values("ay")
            .annotate(
                alinan_kg=Sum("miktar_kg", filter=Q(islem="Alındı")),
                alinan_tutar=Sum("toplam_fiyat", filter=Q(islem="Alındı")),
                verilen_kg=Sum("miktar_kg", filter=Q(islem="Verildi")),
            )
            .order_by("-ay")
        )
        return ctx


class YemCreateView(LoginRequiredMixin, CreateView):
    model = YemKaydi
    form_class = YemForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("yem_listesi")


class YemUpdateView(LoginRequiredMixin, UpdateView):
    model = YemKaydi
    form_class = YemForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("yem_listesi")


class YemDeleteView(LoginRequiredMixin, DeleteView):
    model = YemKaydi
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("yem_listesi")


# ---------- İlaç ----------
class IlacListView(LoginRequiredMixin, ListView):
    model = Ilac
    template_name = "hayvanlar/ilac_listesi.html"
    context_object_name = "ilaclar"

    def get_queryset(self):
        return Ilac.objects.select_related("hayvan").order_by("-tarih")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["toplam"] = Ilac.objects.aggregate(t=Sum("fiyat"))["t"] or 0
        return ctx


class IlacCreateView(LoginRequiredMixin, CreateView):
    model = Ilac
    form_class = IlacForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("ilac_listesi")


class IlacUpdateView(LoginRequiredMixin, UpdateView):
    model = Ilac
    form_class = IlacForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("ilac_listesi")


class IlacDeleteView(LoginRequiredMixin, DeleteView):
    model = Ilac
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("ilac_listesi")