from datetime import date

from django.db import models


class Arac(models.Model):
    TUR = [("araba", "Araba"), ("traktor", "Traktör")]

    tur = models.CharField(max_length=10, choices=TUR)
    marka = models.CharField(max_length=100)
    model_adi = models.CharField(max_length=100)
    plaka = models.CharField(max_length=20, blank=True)
    km_veya_saat = models.PositiveIntegerField(default=0)  # araba: km, traktör: çalışma saati

    def __str__(self):
        return f"{self.marka} {self.model_adi} ({self.plaka})"


class Bakim(models.Model):
    BAKIM_TURU = [(b, b) for b in [
        "Yağ değişimi",
        "Lastik değişimi",
        "Yağ filtresi",
        "Hava filtresi",
        "Yakıt filtresi",
        "Akü",
        "Fren bakımı",
        "Genel bakım",
        "Diğer",
    ]]

    arac = models.ForeignKey(Arac, on_delete=models.CASCADE)
    bakim_turu = models.CharField(max_length=100, choices=BAKIM_TURU)
    tarih = models.DateField()
    km_veya_saat = models.PositiveIntegerField(null=True, blank=True)
    sonraki_bakim_tarihi = models.DateField(null=True, blank=True)
    sonraki_bakim_km = models.PositiveIntegerField(null=True, blank=True)
    fiyat = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notlar = models.TextField(blank=True)


class Belge(models.Model):
    BELGE_TURU = [(b, b) for b in [
        "Muayene",
        "Trafik sigortası",
        "Kasko",
        "Diğer",
    ]]

    arac = models.ForeignKey(Arac, on_delete=models.CASCADE)
    belge_turu = models.CharField(max_length=100, choices=BELGE_TURU)
    bitis_tarihi = models.DateField()

    @property
    def kalan_gun(self):
        return (self.bitis_tarihi - date.today()).days