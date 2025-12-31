# Kata 8: Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.
def dividir_numeros():
    """
    Solicita dos números al usuario y realiza una división segura,
    manejando excepciones para entradas no válidas y división por cero.
    """
    try:
        num1 = float(input("Introduce el primer número: "))
        num2 = float(input("Introduce el segundo número: "))
        
        if num2 == 0:
            raise ZeroDivisionError("No se puede dividir por cero")
        
        resultado = num1 / num2
        print(f"El resultado de la división es: {resultado}")
        return resultado
    except ValueError:
        print("Error: Debes introducir valores numéricos")
    except ZeroDivisionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")

# Lanzamos la función
dividir_numeros()