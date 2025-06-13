from django.shortcuts import render

def index(request):
    calculators = [
        {"title": "IMC", "description": "Calcula tu Índice de Masa Corporal y conoce tu categoría de peso.", "icon": "bi-speedometer2", "url_name": "imc"},
        {"title": "Préstamos", "description": "Calcula el pago mensual de un préstamo con diferentes tasas y plazos.", "icon": "bi-cash-stack", "url_name": "prestamos"},
        {"title": "Calorías", "description": "Estima tus necesidades calóricas diarias según tu actividad física.", "icon": "bi-fire", "url_name": "calorias"},
        {"title": "Edad", "description": "Calcula tu edad exacta en años, meses y días.", "icon": "bi-calendar", "url_name": "edad"},
        {"title": "Divisas", "description": "Convierte entre diferentes monedas con tasas actualizadas.", "icon": "bi-currency-exchange", "url_name": "divisas"},
        {"title": "Edad Gestacional", "description": "Calcula la edad gestacional y la fecha probable de parto.", "icon": "bi-clipboard2-pulse", "url_name": "edad-gestantes"},
    ]
    return render(request, "calculadoras/index.html", {"calculators": calculators})


def imc(request):
    return render(request, 'calculadoras/imc.html')

def prestamos(request):
    return render(request, 'calculadoras/prestamos.html')

def calorias(request):
    return render(request, 'calculadoras/calorias.html')

def edad(request):
    return render(request, 'calculadoras/edad.html')

def divisas(request):
    return render(request, 'calculadoras/divisas.html')

def gestantes (request):
    return render(request, 'calculadoras/gestantes.html')

from django.shortcuts import render
from django.http import JsonResponse
from .forms import GestacionForm
from datetime import date
from dateutil.relativedelta import relativedelta
import math

# Funciones de cálculo
from datetime import date
from dateutil.relativedelta import relativedelta
import math
from django.shortcuts import render
from django.http import JsonResponse
from .forms import GestacionForm

from datetime import datetime, timedelta, date
from dateutil.relativedelta import relativedelta
from PIL import Image, ImageDraw, ImageFont
import textwrap
import math
import os
from django.conf import settings
from datetime import datetime, timedelta, date
from dateutil.relativedelta import relativedelta
from PIL import Image, ImageDraw, ImageFont
import textwrap
import math

# Configuración de directorios para imágenes
GESTACION_IMAGES_DIR = os.path.join(settings.MEDIA_ROOT, 'gestacion_images')

# Crear directorio si no existe
os.makedirs(GESTACION_IMAGES_DIR, exist_ok=True)

# Tabla Hadlock CRL estimado en mm por semana gestacional (Hadlock et al. 1984)
HADLOCK_CRL_MM = {
    6: 4, 7: 10, 8: 16, 9: 23, 10: 31, 11: 41, 12: 53, 13: 65, 14: 76
}

# Tabla de peso fetal estimado por semana (Williams Obstetrics 25th ed.)
FETAL_WEIGHT_GRAMS = {
    16: 100, 20: 300, 24: 600, 28: 1000, 32: 1800, 36: 2700, 40: 3400
}

# Tabla de longitud fetal estimada por semana (Williams Obstetrics 25th ed.)
FETAL_LENGTH_CM = {
    16: 11.6, 20: 25.6, 24: 30.0, 28: 37.6, 32: 42.4, 36: 47.4, 40: 51.2
}

def calcular_edad_gestacional_fum(fum):
    """Calcula la edad gestacional en días desde la FUM"""
    if not fum:
        raise ValueError("Debe ingresar la Fecha Última Menstruación (FUM)")
    return (date.today() - fum).days

def calcular_edad_gestacional_eco(longitud_embrion):
    """Calcula la edad gestacional usando la fórmula de Robinson (1975) para CRL"""
    if longitud_embrion is None:
        raise ValueError("Debe ingresar la longitud embrionaria para cálculo por Ecografía")
    if not 2 <= longitud_embrion <= 100:
        raise ValueError("La longitud CRL debe estar entre 2 y 100 mm")
    return round(8.052 * math.sqrt(longitud_embrion) + 23.73)  # días

def calcular_fpp(fum):
    """Calcula la Fecha Probable de Parto usando la regla de Naegele"""
    if not fum:
        raise ValueError("Se requiere FUM para calcular FPP")
    return fum + relativedelta(years=1, months=-3, days=7)

def generar_curva_crecimiento(semanas_actuales):
    """Genera datos para la curva de crecimiento fetal basada en Hadlock"""
    semanas_minimas = 6
    semanas_maximas = 14
    
    # Rango de semanas a mostrar (desde 6 hasta la actual + 1 o 14 lo que sea menor)
    inicio = semanas_minimas
    fin = min(semanas_actuales + 1, semanas_maximas)
    
    labels = list(range(inicio, fin + 1))
    valores = [HADLOCK_CRL_MM.get(s, None) for s in labels]
    
    return {
        'labels': labels,
        'valores': valores,
        'minima': semanas_minimas,
        'maxima': semanas_maximas
    }

def calcular_proximo_control(semanas):
    """Determina el próximo control recomendado basado en la edad gestacional"""
    if semanas < 10:
        return "1-2 semanas"  # Primer trimestre controles más frecuentes
    elif 10 <= semanas < 28:
        return "4 semanas"   # Segundo trimestre
    elif 28 <= semanas < 36:
        return "2 semanas"   # Tercer trimestre inicial
    else:
        return "1 semana"     # Tercer trimestre final

def obtener_datos_fetales(semana):
    """
    Devuelve información sobre el desarrollo fetal
    y recomendaciones para la semana específica
    """
    datos = {
        'tamano': "",
        'descripcion': "",
        'recomendaciones': ""
    }
    
    # Calcular tamaño y peso interpolando los datos de las tablas
    semanas_clave = sorted(FETAL_LENGTH_CM.keys())
    
    if semana < min(semanas_clave):
        longitud = FETAL_LENGTH_CM[min(semanas_clave)] * semana / min(semanas_clave)
        peso = FETAL_WEIGHT_GRAMS[min(semanas_clave)] * (semana / min(semanas_clave))**3
    elif semana > max(semanas_clave):
        longitud = FETAL_LENGTH_CM[max(semanas_clave)]
        peso = FETAL_WEIGHT_GRAMS[max(semanas_clave)]
    else:
        # Encontrar los puntos más cercanos para interpolación
        semanas_inferiores = [s for s in semanas_clave if s <= semana]
        semanas_superiores = [s for s in semanas_clave if s >= semana]
        
        semana_inf = max(semanas_inferiores) if semanas_inferiores else min(semanas_clave)
        semana_sup = min(semanas_superiores) if semanas_superiores else max(semanas_clave)
        
        # Interpolación lineal
        if semana_inf == semana_sup:
            longitud = FETAL_LENGTH_CM[semana_inf]
            peso = FETAL_WEIGHT_GRAMS[semana_inf]
        else:
            ratio = (semana - semana_inf) / (semana_sup - semana_inf)
            longitud = FETAL_LENGTH_CM[semana_inf] + ratio * (FETAL_LENGTH_CM[semana_sup] - FETAL_LENGTH_CM[semana_inf])
            peso = FETAL_WEIGHT_GRAMS[semana_inf] + ratio * (FETAL_WEIGHT_GRAMS[semana_sup] - FETAL_WEIGHT_GRAMS[semana_inf])
    
    datos['tamano'] = f"{longitud:.1f} cm | {peso:.0f} g"
    
    # Descripción del desarrollo fetal por trimestre
    if semana < 14:
        datos['descripcion'] = "Formación de órganos principales. Desarrollo rápido del sistema nervioso."
    elif 14 <= semana < 28:
        datos['descripcion'] = "Período de crecimiento acelerado. Desarrollo de sistemas sensoriales."
    else:
        datos['descripcion'] = "Maduración final de órganos. Aumento de grasa corporal. Preparación para el parto."
    
    # Recomendaciones por trimestre
    if semana < 14:
        datos['recomendaciones'] = "Suplementos de ácido fólico. Evitar alcohol/tabaco. Controlar náuseas matutinas."
    elif 14 <= semana < 28:
        datos['recomendaciones'] = "Ecografía morfológica. Ejercicio moderado. Dieta equilibrada con hierro y calcio."
    elif 28 <= semana < 36:
        datos['recomendaciones'] = "Control de glucosa. Contar movimientos fetales. Preparar plan de parto."
    else:
        datos['recomendaciones'] = "Visitas semanales. Reconocer signos de parto. Preparar maleta hospitalaria."
    
    return datos

def generar_imagen_gestacional(fum=None, longitud_embrion=None):
    """
    Genera una imagen PNG con la información de seguimiento gestacional
    Acepta FUM o longitud embrionaria para el cálculo
    Devuelve la ruta relativa a MEDIA_URL
    """
    # Calcular fechas según el método proporcionado
    if fum:
        fum_date = fum if isinstance(fum, date) else datetime.strptime(fum, "%Y-%m-%d").date()
        edad_dias = calcular_edad_gestacional_fum(fum_date)
        fpp = calcular_fpp(fum_date)
    elif longitud_embrion:
        edad_dias = calcular_edad_gestacional_eco(longitud_embrion)
        fum_estimada = date.today() - timedelta(days=edad_dias)
        fpp = calcular_fpp(fum_estimada)
    else:
        raise ValueError("Se requiere FUM o longitud embrionaria")
    
    semanas = edad_dias // 7
    dias = edad_dias % 7
    semana_actual = min(semanas, 40)  # Máximo 40 semanas
    
    # Obtener datos del desarrollo fetal
    datos = obtener_datos_fetales(semana_actual)
    
    # Configuración de la imagen
    width, height = 800, 600
    img = Image.new('RGB', (width, height), color=(250, 250, 255))
    draw = ImageDraw.Draw(img)
    
    # Fuentes (ajustar según sistema)
    try:
        title_font = ImageFont.truetype("arialbd.ttf", 28)
        subtitle_font = ImageFont.truetype("arialbd.ttf", 20)
        text_font = ImageFont.truetype("arial.ttf", 16)
        small_font = ImageFont.truetype("arial.ttf", 14)
    except:
        # Fuentes alternativas para sistemas sin Arial
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Colores
    primary_color = (70, 130, 180)    # Azul acero
    secondary_color = (100, 149, 237) # Azul claro
    accent_color = (106, 90, 205)     # Púrpura medio
    text_color = (50, 50, 50)         # Gris oscuro
    light_gray = (220, 220, 220)
    
    # Título
    draw.text((width//2, 40), "SEGUIMIENTO DE EMBARAZO", 
              fill=accent_color, font=title_font, anchor="mm")
    
    # Barra de progreso
    bar_y = 120
    bar_width = 700
    bar_height = 30
    bar_x = (width - bar_width) // 2
    
    # Fondo barra
    draw.rounded_rectangle([bar_x, bar_y, bar_x + bar_width, bar_y + bar_height], 
                           radius=15, fill=light_gray)
    
    # Progreso actual
    progress_width = min(bar_width * semana_actual // 40, bar_width)
    draw.rounded_rectangle([bar_x, bar_y, bar_x + progress_width, bar_y + bar_height], 
                           radius=15, fill=secondary_color)
    
    # Marcador de semana actual
    marker_x = bar_x + progress_width
    marker_size = 20
    draw.polygon([
        (marker_x, bar_y + bar_height + 5),
        (marker_x - marker_size//2, bar_y + bar_height + marker_size),
        (marker_x + marker_size//2, bar_y + bar_height + marker_size)
    ], fill=accent_color)
    
    # Texto semana actual
    semana_text = f"SEMANA {semana_actual}"
    text_width = draw.textlength(semana_text, font=subtitle_font)
    draw.text((marker_x - text_width//2, bar_y + bar_height + marker_size + 10), 
              semana_text, fill=accent_color, font=subtitle_font)
    
    # Indicadores de tiempo
    draw.text((bar_x, bar_y - 30), "SEM 1", fill=text_color, font=small_font)
    mid_x = bar_x + bar_width // 2
    draw.text((mid_x - 15, bar_y - 30), "SEM 20", fill=text_color, font=small_font)
    draw.text((bar_x + bar_width - 30, bar_y - 30), "SEM 40", fill=text_color, font=small_font)
    
    # Sección de información
    info_y = bar_y + bar_height + 100
    box_width = width - 100
    box_height = 300
    info_x = (width - box_width) // 2
    
    # Fondo de información
    draw.rounded_rectangle([info_x, info_y, info_x + box_width, info_y + box_height], 
                           radius=10, fill=(240, 248, 255), outline=light_gray, width=2)
    
    # Datos principales
    draw.text((info_x + 20, info_y + 20), 
              f"Fecha Probable de Parto: {fpp.strftime('%d/%m/%Y')}", 
              fill=text_color, font=subtitle_font)
    
    draw.text((info_x + 20, info_y + 60), 
              f"Tiempo transcurrido: {semanas} semanas y {dias} días", 
              fill=text_color, font=text_font)
    
    draw.text((info_x + 20, info_y + 90), 
              f"Tamaño fetal estimado: {datos['tamano']}", 
              fill=text_color, font=text_font)
    
    # Desarrollo fetal
    desarrollo_y = info_y + 130
    draw.text((info_x + 20, desarrollo_y), "Desarrollo fetal:", 
              fill=primary_color, font=text_font)
    
    wrapped = textwrap.wrap(datos['descripcion'], width=65)
    for i, line in enumerate(wrapped):
        draw.text((info_x + 40, desarrollo_y + 30 + i*25), 
                  line, fill=text_color, font=small_font)
    
    # Recomendaciones
    recomend_y = desarrollo_y + 100
    draw.text((info_x + 20, recomend_y), "Recomendaciones:", 
              fill=primary_color, font=text_font)
    
    wrapped_rec = textwrap.wrap(datos['recomendaciones'], width=65)
    for i, line in enumerate(wrapped_rec):
        draw.text((info_x + 40, recomend_y + 30 + i*25), 
                  line, fill=text_color, font=small_font)
    
    # Pie de imagen
    footer = f"Actualizado: {datetime.now().strftime('%d/%m/%Y')}"
    if fum:
        footer += f" | FUM: {fum_date.strftime('%d/%m/%Y')}"
    else:
        footer += f" | Longitud embrionaria: {longitud_embrion} mm"
        
    draw.text((width//2, height - 20), footer, 
              fill=(150, 150, 150), font=small_font, anchor="mm")
    
    # Generar nombre de archivo único para evitar colisiones
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"gestacion_semana_{semana_actual}_{timestamp}.png"
    filepath = os.path.join(GESTACION_IMAGES_DIR, filename)
    
    # Guardar imagen en el directorio MEDIA
    img.save(filepath)
    
    # Retornar la ruta relativa a MEDIA_URL
    return os.path.join('gestacion_images', filename)

def edadGestantes(request):
    """Vista principal que maneja tanto GET como POST (AJAX y tradicional)"""
    if request.method == 'POST':
        form = GestacionForm(request.POST)
        
        if form.is_valid():
            metodo = form.cleaned_data['metodo']
            fum = form.cleaned_data['fum']
            longitud = form.cleaned_data.get('longitud_embrion')
            
            try:
                # Cálculos principales
                if metodo == 'FUM':
                    edad_dias = calcular_edad_gestacional_fum(fum)
                    fpp = calcular_fpp(fum)
                else:
                    edad_dias = calcular_edad_gestacional_eco(longitud)
                    fum_estimada = date.today() - timedelta(days=edad_dias)
                    fpp = calcular_fpp(fum_estimada)
                
                semanas = edad_dias // 7
                dias = edad_dias % 7
                
                # Generar imagen profesional
                if metodo == 'FUM':
                    imagen_rel_path = generar_imagen_gestacional(fum=fum)
                else:
                    imagen_rel_path = generar_imagen_gestacional(longitud_embrion=longitud)
                
                # Construir URL completa para la imagen
                imagen_url = request.build_absolute_uri(settings.MEDIA_URL + imagen_rel_path)
                
                # Resultado estructurado
                resultado = {
                    'semanas': f"{semanas} semanas y {dias} días",
                    'semanas_numero': semanas,
                    'dias_numero': dias,
                    'fpp': fpp.strftime("%d/%m/%Y"),
                    'proximo_control': calcular_proximo_control(semanas),
                    'metodo_utilizado': metodo,
                    'imagen_url': imagen_url,
                    'imagen_path': os.path.join(settings.MEDIA_URL, imagen_rel_path)
                }
                
                # Datos para el gráfico
                resultado['grafico'] = generar_curva_crecimiento(semanas)
                
                # Manejo de respuesta AJAX
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse(resultado)
                
                # Respuesta para POST tradicional
                return render(request, 'calculadoras/edadGestantes.html', {
                    'form': form,
                    'resultado': resultado
                })
            
            except Exception as e:
                # Manejo de errores
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'error': str(e)}, status=400)
                form.add_error(None, str(e))
    else:
        # GET request - mostrar formulario vacío
        form = GestacionForm()
    
    return render(request, 'calculadoras/edadGestantes.html', {'form': form})