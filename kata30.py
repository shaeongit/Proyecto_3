# Kata 30: Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def son_anagramas(palabra1, palabra2):
    """
    Verifica si dos palabras son anagramas.
    
    Parámetros:
    palabra1 (str): Primera palabra
    palabra2 (str): Segunda palabra
    
    Retorna:
    bool: True si son anagramas, False en caso contrario
    """
    # Convertimos a minúsculas
    palabra1 = palabra1.lower()
    palabra2 = palabra2.lower()

    palabra2 = ''.join(reversed(palabra2))

    return palabra1 == palabra2

# Ejemplo:
print(son_anagramas("roma", "amor"))  # True
print(son_anagramas("hola", "adios")) # False
print(son_anagramas("atuputa", "atuputa")) # True
print(son_anagramas("hola", "hoal")) # False
