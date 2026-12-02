from django.contrib import admin
from .models import Receita


@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'tempo_preparo', 'porcoes', 'vezes_feita')
    list_filter = ('tipo',)
    search_fields = ('nome', 'ingredientes')
