from django.contrib import admin
from .models import Ejemplo, Item

@admin.register(Ejemplo)
class EjemploAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'creado_en')
    search_fields = ('nombre',)

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):  
    list_display = ('nombre',)
    search_fields = ('nombre',)