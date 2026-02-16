from django.db import models

from entrada.models import Entrada
# Create your models here.
class Snackcompra(models.Model):

    producto=models.CharField(max_length=200)
    cantidad=models.IntegerField(default=1)  # Campo agregado
    precio_unitario=models.IntegerField(default=0)

    entrada=models.ForeignKey(Entrada, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.producto}"