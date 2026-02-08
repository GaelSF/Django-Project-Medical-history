from django.urls import path
from .views import dashboard_paciente, exportar_pdf

urlpatterns = [
    path('paciente/<int:paciente_id>/', dashboard_paciente, name='dashboard'),
    path('paciente/<int:paciente_id>/pdf/', exportar_pdf, name='exportar_pdf'),
]
