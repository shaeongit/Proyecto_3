# Kata 36: Crea una función llamada procesar_texto
# ◦ Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
# ◦ Código a seguir:
#     1. Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario.
#     2. Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado.
#     3. Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella.
#     4. Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida.
# ◦ Caso de uso:
#     ▪ Verificar el funcionamiento completo de procesar_texto.

def contar_palabras(texto):
    """
    Cuenta la frecuencia de cada palabra en el texto.
    
    Parámetros:
    texto (str): Texto a analizar
    
    Retorna:
    dict: Diccionario con palabras como claves y frecuencias como valores
    """
    # Limpiamos el texto: minúsculas y eliminamos signos de puntuación
    texto_limpio = ''.join(c if c.isalnum() or c.isspace() else ' ' for c in texto.lower())
    palabras = texto_limpio.split()
    
    frecuencias = {}
    for palabra in palabras:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    """
    Reemplaza todas las ocurrencias de una palabra por otra en el texto.
    
    Parámetros:
    texto (str): Texto original
    palabra_original (str): Palabra a reemplazar
    palabra_nueva (str): Palabra nueva
    
    Retorna:
    str: Texto modificado
    """
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra_eliminar):
    """
    Elimina todas las ocurrencias de una palabra del texto.
    
    Parámetros:
    texto (str): Texto original
    palabra_eliminar (str): Palabra a eliminar
    
    Retorna:
    str: Texto sin la palabra especificada
    """
    return ' '.join(palabra for palabra in texto.split() if palabra != palabra_eliminar)

def procesar_texto(texto, opcion, *args):
    """
    Procesa un texto según la opción especificada.
    
    Parámetros:
    texto (str): Texto a procesar
    opcion (str): Opción de procesamiento ("contar", "reemplazar", "eliminar")
    *args: Argumentos adicionales según la opción
    
    Retorna:
    varía según la opción:
        - "contar": dict con frecuencias
        - "reemplazar": str texto modificado
        - "eliminar": str texto modificado
    
    Lanza:
    ValueError: Si la opción no es válida o faltan argumentos
    """
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) < 2:
            raise ValueError("Para reemplazar se necesitan dos argumentos: palabra_original y palabra_nueva")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if not args:
            raise ValueError("Para eliminar se necesita especificar la palabra a eliminar")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError("Opción no válida. Use 'contar', 'reemplazar' o 'eliminar'")

# Caso de uso
texto_ejemplo = "Hola mundo, hola Python. Python es genial."
 
print(procesar_texto(texto_ejemplo, "contar"))
# {'hola': 2, 'mundo': 1, 'python': 2, 'es': 1, 'genial': 1}

print(procesar_texto(texto_ejemplo, "reemplazar", "Python", "Java"))
# "Hola mundo, hola Java. Java es genial."

print(procesar_texto(texto_ejemplo, "eliminar", "hola"))
# "mundo, Python. Python es genial."