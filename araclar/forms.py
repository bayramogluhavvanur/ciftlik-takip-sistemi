from django import forms
from .models import Arac, Bakim, Belge


def tarih_kutusu():
    return forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")


class AracForm(forms.ModelForm):
    class Meta:
        model = Arac
        fields = ["tur", "marka", "model_adi", "plaka", "km_veya_saat"]


class BakimForm(forms.ModelForm):
    class Meta:
        model = Bakim
        fields = ["arac", "bakim_turu", "tarih", "km_veya_saat",
                  "sonraki_bakim_tarihi", "sonraki_bakim_km", "fiyat", "notlar"]
        widgets = {"tarih": tarih_kutusu(), "sonraki_bakim_tarihi": tarih_kutusu()}


class BelgeForm(forms.ModelForm):
    class Meta:
        model = Belge
        fields = ["arac", "belge_turu", "bitis_tarihi"]
        widgets = {"bitis_tarihi": tarih_kutusu()}