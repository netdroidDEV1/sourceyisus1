from datetime import date, timedelta
import matplotlib.pyplot as plt
from io import BytesIO
import base64

def calcular_semanas(dias):
    return f"{dias//7} semanas y {dias%7} días"

def validar_ecografia(longitud):
    return 2 <= longitud <= 100

def generar_calendario_obstetrico(fum):
    calendario = []
    fecha_actual = fum
    for semana in range(40):
        calendario.append({
            'semana': semana + 1,
            'fecha': fecha_actual,
            'hito': obtener_hitos(semana + 1)
        })
        fecha_actual += timedelta(weeks=1)
    return calendario

def obtener_hitos(semana):
    hitos = {
        8: "Primer latido cardiaco detectable",
        12: "Ecografía de translucencia nucal",
        20: "Ecografía morfológica",
        28: "Test de O'Sullivan",
        40: "Fecha probable de parto"
    }
    return hitos.get(semana, "Control prenatal estándar")

def calcular_curva_crecimiento(historial):
    plt.switch_backend('AGG')
    semanas = [h.calcular_edad_gestacional()//7 for h in historial]
    medidas = [h.longitud_embrion for h in historial if h.longitud_embrion]
    
    if len(semanas) > 1 and len(medidas) > 1:
        plt.figure(figsize=(10, 6))
        plt.plot(semanas, medidas, marker='o')
        plt.title('Curva de Crecimiento Fetal')
        plt.xlabel('Semanas de Gestación')
        plt.ylabel('Longitud (mm)')
        plt.grid(True)
        
        buf = BytesIO()
        plt.savefig(buf, format='png')
        image_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
        plt.close()
        return f"data:image/png;base64,{image_base64}"
    return None