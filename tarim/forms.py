from django import forms
from .models import Ekim, Hasat


class EkimForm(forms.ModelForm):
    class Meta:
        model = Ekim
        fields = ["tarla", "urun", "ekim_tarihi", "tahmini_bicim_tarihi"]
        widgets = {
            "ekim_tarihi": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "tahmini_bicim_tarihi": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }
    
class HasatForm(forms.ModelForm):
    class Meta:
        model = Hasat
        fields = ["ekim", "bicim_tarihi", "urun_turu", "balya_sayisi"]
        widgets = {
            "bicim_tarihi": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }    