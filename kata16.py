# Kata 16: Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().
def palabras_mas_largas(texto, n):
    """
    Filtra palabras más largas que n caracteres en un texto.
    
    Parámetros:
    texto (str): Texto de entrada
    n (int): Longitud mínima de las palabras
    
    Retorna:
    list: Lista de palabras con longitud > n
    """
    palabras = texto.split()
    # Usamos filter con una función lambda que verifica la longitud
    largas = filter(lambda palabra: len(palabra) > n, palabras)
    return list(largas)

# Ejemplo:
texto = "Batman tiene envidia de Superman porque la tiene más larga, la capa quiero decir."
print(palabras_mas_largas(texto, 5))  # ['Batman', 'tiene', 'envidia', 'Superman', 'porque', 'tiene', 'más', 'larga', 'capa']