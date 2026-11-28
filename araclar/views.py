from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import AracForm, BakimForm, BelgeForm
from .models import Arac, Bakim, Belge


# ---------- Araç ----------
class AracListView(LoginRequiredMixin, ListView):
    model = Arac
    template_name = "araclar/arac_listesi.html"
    context_object_name = "araclar"


class AracDetailView(LoginRequiredMixin, DetailView):
    model = Arac
    template_name = "araclar/arac_detay.html"
    context_object_name = "arac"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["belgeler"] = self.object.belge_set.order_by("bitis_tarihi")
        ctx["bakimlar"] = self.object.bakim_set.order_by("-tarih")
        return ctx


class AracCreateView(LoginRequiredMixin, CreateView):
    model = Arac
    form_class = AracForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("arac_listesi")


class AracUpdateView(LoginRequiredMixin, UpdateView):
    model = Arac
    form_class = AracForm
    template_name = "tarim/form.html"
    success_url = reverse_lazy("arac_listesi")


class AracDeleteView(LoginRequiredMixin, DeleteView):
    model = Arac
    template_name = "tarim/silme_onay.html"
    success_url = reverse_lazy("arac_listesi")


# ---------- Bakım ve Belge: işlem bitince aracın sayfasına dön ----------
class AracaDonMixin:
    def get_success_url(self):
        return reverse("arac_detay", args=[self.object.arac_id])


class AracOnDoldurMixin:
    def get_initial(self):
        initial = super().get_initial()
        a = self.request.GET.get("arac", "")
        if a.isdigit():
            initial["arac"] = a
        return initial


class BakimCreateView(LoginRequiredMixin, AracOnDoldurMixin, AracaDonMixin, CreateView):
    model = Bakim
    form_class = BakimForm
    template_name = "tarim/form.html"


class BakimUpdateView(LoginRequiredMixin, AracaDonMixin, UpdateView):
    model = Bakim
    form_class = BakimForm
    template_name = "tarim/form.html"


class BakimDeleteView(LoginRequiredMixin, AracaDonMixin, DeleteView):
    model = Bakim
    template_name = "tarim/silme_onay.html"


class BelgeCreateView(LoginRequiredMixin, AracOnDoldurMixin, AracaDonMixin, CreateView):
    model = Belge
    form_class = BelgeForm
    template_name = "tarim/form.html"


class BelgeUpdateView(LoginRequiredMixin, AracaDonMixin, UpdateView):
    model = Belge
    form_class = BelgeForm
    template_name = "tarim/form.html"


class BelgeDeleteView(LoginRequiredMixin, AracaDonMixin, DeleteView):
    model = Belge
    template_name = "tarim/silme_onay.html"