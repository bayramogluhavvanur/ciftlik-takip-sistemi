from django.db import models


class Hayvan(models.Model):
    CINSIYET = [("disi", "Dişi"), ("erkek", "Erkek")]
    CINS = [(c, c) for c in [
        "Holstein",
        "Simental",
        "Montofon",
        "Jersey",
        "Yerli Kara",
        "Angus",
        "Şarole",
        "Melez",
        "Diğer",
    ]]

    DURUM = [(d, d) for d in [
        "Sürüde",
        "Satıldı",
        "Kesildi",
        "Öldü",
    ]]
    kupe_no = models.CharField(max_length=30, blank=True)
    isim = models.CharField(max_length=100, blank=True)
    cins = models.CharField(max_length=100, blank=True)
    cinsiyet = models.CharField(max_length=10, choices=CINSIYET)
    dogum_tarihi = models.DateField(null=True, blank=True)
    durum = models.CharField(max_length=50, default="Sürüde")

    def __str__(self):
        return self.isim or self.kupe_no


class Asi(models.Model):
    DURUM = [("Oldu", "Oldu"), ("Olacak", "Olacak")]

    hayvan = models.ForeignKey(Hayvan, on_delete=models.CASCADE)
    asi_adi = models.CharField(max_length=100)
    durum = models.CharField(max_length=20, choices=DURUM, default="Oldu")
    tarih = models.DateField()
    sonraki_asi_tarihi = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.hayvan} - {self.asi_adi}"


class YemKaydi(models.Model):
    ISLEM = [("Alındı", "Alındı")]
    YEM_TURU = [(y, y) for y in [
        "Süt yemi", "Besi yemi", "Büyütme Yemi", "Küspe", "Kepek", "Yarma","Diğer"
    ]]

    islem = models.CharField(max_length=10, choices=ISLEM, default="Alındı")
    tarih = models.DateField()
    yem_turu = models.CharField(max_length=100, choices=YEM_TURU)
    miktar_kg = models.DecimalField(max_digits=10, decimal_places=2)
    toplam_fiyat = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    hayvan = models.ForeignKey(Hayvan, on_delete=models.SET_NULL, null=True, blank=True)
    notlar = models.TextField(blank=True)


class Ilac(models.Model):
    hayvan = models.ForeignKey(Hayvan, on_delete=models.SET_NULL, null=True, blank=True)
    ilac_adi = models.CharField(max_length=150)
    tarih = models.DateField()
    fiyat = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notlar = models.TextField(blank=True)

    def __str__(self):
        return self.ilac_adi