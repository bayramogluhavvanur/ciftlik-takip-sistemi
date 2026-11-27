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
    arac = models.ForeignKey(Arac, on_delete=models.CASCADE)
    bakim_turu = models.CharField(max_length=100)  # yağ değişimi, lastik, filtre...
    tarih = models.DateField()
    km_veya_saat = models.PositiveIntegerField(null=True, blank=True)
    sonraki_bakim_tarihi = models.DateField(null=True, blank=True)
    sonraki_bakim_km = models.PositiveIntegerField(null=True, blank=True)


class Belge(models.Model):
    arac = models.ForeignKey(Arac, on_delete=models.CASCADE)
    belge_turu = models.CharField(max_length=100)  # muayene, sigorta, kasko...
    bitis_tarihi = models.DateField()