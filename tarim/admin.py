from django.contrib import admin
from .models import Tarla, Ekim, TarlaIslemi, Hasat

admin.site.register([Tarla, Ekim, TarlaIslemi, Hasat])