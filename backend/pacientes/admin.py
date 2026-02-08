from django.contrib import admin
from .models import Paciente, Medicion, Vacuna, Vacunacion

admin.site.register(Paciente)
admin.site.register(Medicion)
admin.site.register(Vacuna)
admin.site.register(Vacunacion)
