# Kata 25: Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(cadena):
    """
    Cuenta el número de caracteres en una cadena, excluyendo espacios en blanco.
    
    Parámetros:
    cadena (str): Cadena de texto a analizar
    
    Retorna:
    int: Número de caracteres no espacios
    """
    valor = f"Funcion sin espacios. Texto: {cadena} -> Nº caracteres: {len(cadena.replace(' ', ''))}"
    return valor

def contar_caracteres_con_espacios(cadena):
    """
    Cuenta el número de caracteres en una cadena, incluyendo espacios en blanco.
    
    Parámetros:
    cadena (str): Cadena de texto a analizar
    
    Retorna:
    int: Número total de caracteres
    """
    valor = f"Funcion con espacios. Texto: {cadena} -> Nº caracteres: {len(cadena)}"
#    return len(cadena)
    return valor

# Ejemplo:
print(contar_caracteres("Hola mundo"))  # 9
print(contar_caracteres("Python es genial"))  # 14

print(contar_caracteres_con_espacios("Hola mundo"))  # 10
print(contar_caracteres_con_espacios("Python es genial"))  # 16
