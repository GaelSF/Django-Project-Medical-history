from django.db import models

class Paciente(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
    ]

    nombre = models.CharField(max_length=100)
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    fecha_nacimiento = models.DateField()
    foto = models.ImageField(upload_to='pacientes/', blank=True, null=True)

    def __str__(self):
        return self.nombre
    
    @property
    def edad_meses(self):
        from datetime import date
        today = date.today()
        return (today.year - self.fecha_nacimiento.year) * 12 + today.month - self.fecha_nacimiento.month


class Medicion(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='mediciones')
    fecha = models.DateField()
    talla_cm = models.FloatField()
    masa_kg = models.FloatField()

    def __str__(self):
        return f"{self.paciente.nombre} - {self.fecha}"

class Vacuna(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Vacunacion(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    vacuna = models.ForeignKey(Vacuna, on_delete=models.CASCADE)
    fecha = models.DateField()
