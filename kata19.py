# Kata 19: Crea una función lambda que filtre los números impares de una lista dada.
filtrar_impares = lambda numeros: list(filter(lambda x: x % 2 != 0, numeros))

# No me queda claro si quieren que demos los impares o que los quitemos de la lista asi que dejo tambien la funcion para filtrar los pares por si hiciera falta.
filtrar_pares = lambda numeros: list(filter(lambda x: x % 2 == 0, numeros))

# Ejemplo:
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
impares = filtrar_impares(numeros)
print(impares)  # [1, 3, 5, 7, 9]
