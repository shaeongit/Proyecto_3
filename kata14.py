# Kata 14: Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().
def filtrar_por_letra(palabras, letra):
    """
    Filtra palabras que comienzan con una letra específica.
    
    Parámetros:
    palabras (list): Lista de palabras
    letra (str): Letra inicial (case-insensitive)
    
    Retorna:
    list: Palabras que comienzan con la letra especificada
    """
    letra = letra.lower()
    # Usamos filter con una función lambda que verifica la primera letra
    filtradas = filter(lambda palabra: palabra.lower().startswith(letra), palabras)
    return list(filtradas)

# Ejemplo:
lista = ["Manzana", "pera", "Mango", "banana", "Melón"]
print(filtrar_por_letra(lista, "m"))  # ['Manzana', 'Mango', 'Melón']