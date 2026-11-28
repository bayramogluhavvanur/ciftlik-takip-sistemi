from django.urls import path
from . import views

urlpatterns = [
    path("", views.AracListView.as_view(), name="arac_listesi"),
    path("ekle/", views.AracCreateView.as_view(), name="arac_ekle"),
    path("<int:pk>/", views.AracDetailView.as_view(), name="arac_detay"),
    path("<int:pk>/duzenle/", views.AracUpdateView.as_view(), name="arac_duzenle"),
    path("<int:pk>/sil/", views.AracDeleteView.as_view(), name="arac_sil"),

    path("bakim/ekle/", views.BakimCreateView.as_view(), name="bakim_ekle"),
    path("bakim/<int:pk>/duzenle/", views.BakimUpdateView.as_view(), name="bakim_duzenle"),
    path("bakim/<int:pk>/sil/", views.BakimDeleteView.as_view(), name="bakim_sil"),

    path("belge/ekle/", views.BelgeCreateView.as_view(), name="belge_ekle"),
    path("belge/<int:pk>/duzenle/", views.BelgeUpdateView.as_view(), name="belge_duzenle"),
    path("belge/<int:pk>/sil/", views.BelgeDeleteView.as_view(), name="belge_sil"),
]