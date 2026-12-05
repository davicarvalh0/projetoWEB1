from django.contrib import admin
from .models import Ingrediente


@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'alergeno', 'disponivel')
    list_filter = ('alergeno', 'disponivel')
    search_fields = ('nome',)
