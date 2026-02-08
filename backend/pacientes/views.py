# pacientes/views.py
import pdfkit
from django.shortcuts import render, get_object_or_404
from .models import Paciente
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.conf import settings
from .utils import generar_graficas




def exportar_pdf(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id)
    mediciones = paciente.mediciones.order_by('fecha')
    vacunas = paciente.vacunacion_set.select_related('vacuna')

    ruta_talla, ruta_masa = generar_graficas(paciente)
    
    html = render_to_string('pacientes/pdf.html', {
        'paciente': paciente,
        'mediciones': mediciones,
        'vacunas': vacunas,
        'ruta_talla': ruta_talla,
        'ruta_masa': ruta_masa,
    })

    config = pdfkit.configuration(wkhtmltopdf=settings.WKHTMLTOPDF_CMD)
    pdf = pdfkit.from_string(html, False, configuration=config)

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{paciente.nombre}.pdf"'
    return response


def dashboard_paciente(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id)
    mediciones = paciente.mediciones.order_by('fecha')

    fechas = [m.fecha.strftime('%Y-%m-%d') for m in mediciones]
    tallas = [m.talla_cm for m in mediciones]
    masas = [m.masa_kg for m in mediciones]

    context = {
        'paciente': paciente,
        'fechas': fechas,
        'tallas': tallas,
        'masas': masas,
    }
    return render(request, 'pacientes/dashboard.html', context)
