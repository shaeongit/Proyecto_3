# Kata 37: Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.
def determinar_periodo(hora):
    """
    Determina si es de noche, día o tarde según la hora.
    
    Parámetros:
    hora (int): Hora en formato 24h (0-23)
    
    Retorna:
    str: Periodo del día ('noche', 'mañana', 'tarde')
    
    Lanza:
    ValueError: Si la hora no está en el rango 0-23
    """
    if not 0 <= hora <= 23:
        raise ValueError("La hora debe estar entre 0 y 23")
    
    if 6 <= hora < 13:
        return "mañana"
    elif 13 <= hora < 21:
        return "tarde"
    else:
        return "noche"

def main_kata37():
    """
    Programa principal que solicita la hora al usuario y muestra el período del día.
    """
    try:
        hora = int(input("Introduce la hora (0-23): "))
        periodo = determinar_periodo(hora)
        print(f"A las {hora}:00 horas es por la {periodo}")
    except ValueError as e:
        print(f"Error: {e}")

# Lanzamos el programa
main_kata37()
