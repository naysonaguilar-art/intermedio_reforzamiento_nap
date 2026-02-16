from django.db import models
from django.utils import timezone

from funcion.models import Funcion
class Entrada(models.Model):

    codigo=models.CharField(max_length=50, default='E000')
    asiento=models.IntegerField(default=0)
    vendido=models.BooleanField(default=True)
    fecha_venta=models.DateField(default=timezone.now)

    funcion=models.ForeignKey(Funcion,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.codigo} - Asiento {self.asiento}"




