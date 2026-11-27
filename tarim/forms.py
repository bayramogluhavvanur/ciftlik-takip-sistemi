from django import forms
from .models import Ekim


class EkimForm(forms.ModelForm):
    class Meta:
        model = Ekim
        fields = ["tarla", "urun", "ekim_tarihi", "tahmini_bicim_tarihi"]
        widgets = {
            "ekim_tarihi": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "tahmini_bicim_tarihi": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }