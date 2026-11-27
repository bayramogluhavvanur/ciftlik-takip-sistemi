from django import forms
from .models import Hayvan, Asi, YemKaydi, Ilac


def tarih_kutusu():
    return forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")


class HayvanForm(forms.ModelForm):
    class Meta:
        model = Hayvan
        fields = ["kupe_no", "isim", "cins", "cinsiyet", "dogum_tarihi", "durum"]
        widgets = {"dogum_tarihi": tarih_kutusu()}


class AsiForm(forms.ModelForm):
    class Meta:
        model = Asi
        fields = ["hayvan", "asi_adi", "durum", "tarih", "sonraki_asi_tarihi"]
        widgets = {"tarih": tarih_kutusu(), "sonraki_asi_tarihi": tarih_kutusu()}


class YemForm(forms.ModelForm):
    class Meta:
        model = YemKaydi
        fields = ["islem", "tarih", "yem_turu", "miktar_kg", "toplam_fiyat", "hayvan", "notlar"]
        widgets = {"tarih": tarih_kutusu()}


class IlacForm(forms.ModelForm):
    class Meta:
        model = Ilac
        fields = ["hayvan", "ilac_adi", "tarih", "fiyat", "notlar"]
        widgets = {"tarih": tarih_kutusu()}