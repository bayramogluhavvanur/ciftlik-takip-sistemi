from django.db import models


class Tarla(models.Model):
    isim = models.CharField(max_length=100)
    donum = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    notlar = models.TextField(blank=True)

    def __str__(self):
        return self.isim


class Ekim(models.Model):
    tarla = models.ForeignKey(Tarla, on_delete=models.CASCADE)
    urun = models.CharField(max_length=100)
    ekim_tarihi = models.DateField()
    tahmini_bicim_tarihi = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.tarla} - {self.urun} ({self.ekim_tarihi.year})"


class TarlaIslemi(models.Model):
    tarla = models.ForeignKey(Tarla, on_delete=models.CASCADE)
    islem_turu = models.CharField(max_length=50)  # gübreleme, ilaçlama, sürme...
    tarih = models.DateField()
    madde_ve_miktar = models.CharField(max_length=150, blank=True)
    notlar = models.TextField(blank=True)


class Hasat(models.Model):
    URUN_TURU = [(u, u) for u in ["Ot", "Saman", "Yonca"]]

    ekim = models.ForeignKey(Ekim, on_delete=models.CASCADE)
    bicim_tarihi = models.DateField()
    urun_turu = models.CharField(max_length=100, choices=URUN_TURU)
    balya_sayisi = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.ekim} - {self.urun_turu}: {self.balya_sayisi} balya"