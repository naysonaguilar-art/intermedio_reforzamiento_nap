from django.db import models

# Create your models here.
class Sala(models.Model):
    nombre=models.CharField(max_length=200)
    capacidad=models.IntegerField(default=0)

    def __str__(self):
        return f"{self.nombre}"
