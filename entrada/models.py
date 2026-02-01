from django.db import models

from funcion.models import Funcion
class Entrada(models.Model):

    asiento=models.IntegerField(default=0)
    vendido=models.BooleanField(default=True)

    funcion=models.ForeignKey(Funcion,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.asiento}"



# Create your models here.
