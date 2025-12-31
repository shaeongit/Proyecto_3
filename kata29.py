# Kata 29: Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar(valor):
    """
    Enmascara todos los caracteres excepto los últimos cuatro.
    
    Parámetros:
    valor (any): Valor a enmascarar (se convertirá a string)
    
    Retorna:
    str: Cadena enmascarada
    
    Ejemplo:
    "12345678" -> "####5678"
    """
    cadena = str(valor)
    if len(cadena) <= 4:
        return cadena
    
    # Enmascaramos todos excepto los últimos 4 caracteres
    return '#' * (len(cadena) - 4) + cadena[-4:]

# Ejemplo:
print(enmascarar("1234567890"))  # "######7890"
print(enmascarar("ABCDE"))       # "#BCDE"
print(enmascarar(12345))         # "#2345"