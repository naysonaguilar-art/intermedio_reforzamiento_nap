from django.db import models

# Create your models here.
class Pelicula(models.Model):
    titulo=models.CharField(max_length=200)
    duracion=models.IntegerField(default=0)
    clasificacion=models.CharField(max_length=200)

    def __str__(self):
        return f"{self.titulo}"
