# Kata 12: Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().
def longitud_palabras(frase):
    """
    Calcula la longitud de cada palabra en una frase.
    
    Parámetros:
    frase (str): Frase de entrada
    
    Retorna:
    list: Lista con las longitudes de cada palabra
    """
    # Dividimos la frase en palabras y usamos map para aplicar len a cada palabra
    palabras = frase.split()
    longitudes = map(len, palabras)
    
    return list(longitudes)

# Ejemplo:
print(longitud_palabras("Hola mundo desde Python"))  # [4, 5, 5, 6]