from django.db import models

# Create your models here.
class Materias(models.Model):
    tittle = models.CharField(max_length=80)
    description = models.TextField()
    def __str__(self): #Este metodo permite mostrar el nombre del campo en la base de datos
        return self.tittle
      

class Professor(models.Model):
    name = models.CharField(max_length=80)
    username = models.CharField(max_length=25)
    correo = models.CharField(max_length=50)
    celular =  models.CharField(max_length=12)
    password = models.CharField(max_length=16)
    materia = models.ForeignKey(Materias,null=True, on_delete=models.PROTECT, )
    def __str__(self):    #Este metodo permite mostrar el nombre del campo en la base de datos
        return self.name