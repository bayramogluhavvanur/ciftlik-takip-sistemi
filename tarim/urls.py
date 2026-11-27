from django.urls import path
from . import views

urlpatterns = [
    path("", views.ekim_listesi, name="ekim_listesi"),
    path("tarlalar/", views.TarlaListView.as_view(), name="tarla_listesi"),
    path("tarlalar/ekle/", views.TarlaCreateView.as_view(), name="tarla_ekle"),
    path(
        "tarlalar/<int:pk>/duzenle/",
        views.TarlaUpdateView.as_view(),
        name="tarla_duzenle",
    ),
    path("tarlalar/<int:pk>/sil/", views.TarlaDeleteView.as_view(), name="tarla_sil"),
    path("ekimler/ekle/", views.EkimCreateView.as_view(), name="ekim_ekle"),
    path(
        "ekimler/<int:pk>/duzenle/", views.EkimUpdateView.as_view(), name="ekim_duzenle"
    ),
    path("ekimler/<int:pk>/sil/", views.EkimDeleteView.as_view(), name="ekim_sil"),
]
