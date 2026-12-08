from django.db import models

class Tarea(models.Model):
    titulo = models.CharField(max_length=150)
    materia = models.CharField(max_length=100)
    fecha_entrega = models.DateField()
    completada = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo