from django.db import models

from pelicula.models import Pelicula
# Create your models here.
class Funcion(models.Model):

    fecha_hora=models.DateTimeField(max_length=200)
    precio=models.IntegerField(default=0)
    estado = models.BooleanField(max_length=200)

    pelicula=models.ForeignKey(Pelicula,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.pelicula}"