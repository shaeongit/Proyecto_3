# Kata 38: Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
# ◦ Reglas:
# 0 - 69: insuficiente
# 70 - 79: bien
# 80 - 89: muy bien
# 90 - 100: excelente

def obtener_calificacion_texto(nota):
    """
    Convierte una calificación numérica a texto según las reglas establecidas.
    
    Parámetros:
    nota (int/float): Calificación numérica entre 0 y 100
    
    Retorna:
    str: Calificación en texto
    
    Lanza:
    ValueError: Si la nota no está en el rango 0-100
    """
    if not 0 <= nota <= 100:
        raise ValueError("La calificación debe estar entre 0 y 100")
    
    if nota <= 69:
        return "insuficiente"
    elif nota <= 79:
        return "bien"
    elif nota <= 89:
        return "muy bien"
    else:
        return "excelente"

def main_kata38():
    """
    Programa principal que solicita una calificación al usuario
    y muestra la calificación en texto.
    """
    try:
        nota = float(input("Introduce la calificación numérica (0-100): "))
        calificacion = obtener_calificacion_texto(nota)
        print(f"La calificación es: {calificacion}")
    except ValueError as e:
        print(f"Error: {e}")

# Lanzamos el programa
main_kata38()