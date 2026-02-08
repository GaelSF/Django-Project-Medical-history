import matplotlib.pyplot as plt
import os
from django.conf import settings

def generar_graficas(paciente):
    mediciones = paciente.mediciones.order_by('fecha')

    fechas = [m.fecha for m in mediciones]
    tallas = [m.talla_cm for m in mediciones]
    masas = [m.masa_kg for m in mediciones]

    carpeta = os.path.join(settings.MEDIA_ROOT, 'graficas')
    os.makedirs(carpeta, exist_ok=True)

    ruta_talla = os.path.join(carpeta, f'talla_{paciente.id}.png')
    ruta_masa = os.path.join(carpeta, f'masa_{paciente.id}.png')

    # Talla
    plt.figure()
    plt.plot(fechas, tallas, marker='o')
    plt.xlabel('Fecha')
    plt.ylabel('Talla (cm)')
    plt.title('Talla vs tiempo')
    plt.tight_layout()
    plt.savefig(ruta_talla)
    plt.close()

    # Masa
    plt.figure()
    plt.plot(fechas, masas, marker='o')
    plt.xlabel('Fecha')
    plt.ylabel('Masa (kg)')
    plt.title('Masa vs tiempo')
    plt.tight_layout()
    plt.savefig(ruta_masa)
    plt.close()

    return ruta_talla, ruta_masa
