from django.db import models

# Create your models here.
class Producto(models.Model):
    titulo = models.CharField(max_length=100)
    precio = models.IntegerField
    descripcion = models.CharField(max_length=100, blank=True)
    imagen = models.URLField(max_length=100, blank=True)
    categoria = models.CharField(max_length=100)