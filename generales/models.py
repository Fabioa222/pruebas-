from django.db import models
from django.utils import timezone

class Ejemplo(models.Model):
    """Modelo de ejemplo para pruebas generales"""
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    creado_en = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.nombre

class Item(models.Model):
    """Modelo de item para listado"""
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre