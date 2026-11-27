from django.urls import path
from . import views

urlpatterns = [
    path("", views.HayvanListView.as_view(), name="hayvan_listesi"),
    path("ekle/", views.HayvanCreateView.as_view(), name="hayvan_ekle"),
    path("<int:pk>/duzenle/", views.HayvanUpdateView.as_view(), name="hayvan_duzenle"),
    path("<int:pk>/sil/", views.HayvanDeleteView.as_view(), name="hayvan_sil"),

    path("asilar/", views.AsiListView.as_view(), name="asi_listesi"),
    path("asilar/ekle/", views.AsiCreateView.as_view(), name="asi_ekle"),
    path("asilar/<int:pk>/duzenle/", views.AsiUpdateView.as_view(), name="asi_duzenle"),
    path("asilar/<int:pk>/sil/", views.AsiDeleteView.as_view(), name="asi_sil"),

    path("yem/", views.YemListView.as_view(), name="yem_listesi"),
    path("yem/ekle/", views.YemCreateView.as_view(), name="yem_ekle"),
    path("yem/<int:pk>/duzenle/", views.YemUpdateView.as_view(), name="yem_duzenle"),
    path("yem/<int:pk>/sil/", views.YemDeleteView.as_view(), name="yem_sil"),

    path("ilaclar/", views.IlacListView.as_view(), name="ilac_listesi"),
    path("ilaclar/ekle/", views.IlacCreateView.as_view(), name="ilac_ekle"),
    path("ilaclar/<int:pk>/duzenle/", views.IlacUpdateView.as_view(), name="ilac_duzenle"),
    path("ilaclar/<int:pk>/sil/", views.IlacDeleteView.as_view(), name="ilac_sil"),
]