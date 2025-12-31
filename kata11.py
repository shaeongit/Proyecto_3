# Kata 11: Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def validar_edad():
    """
    Solicita la edad al usuario y valida que sea un número entero
    dentro del rango 0-120. Maneja excepciones para entradas inválidas.
    """
    while True:
        try:
            edad = int(input("Introduce tu edad (0-120): "))
            
            if edad < 0 or edad > 120:
                raise ValueError("Edad fuera del rango válido (0-120 años)")
            
            print(f"Edad válida introducida: {edad} años")
            return edad
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Error: Debes introducir un número entero")
            else:
                print(f"Error: {e}")

# Ejemplo:
validar_edad()