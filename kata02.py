# Kata 2: Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().
numeros = [1, 2, 3, 4, 5]

# Usamos map con una función lambda para duplicar cada valor
dobles = list(map(lambda x: x * 2, numeros))

# Ejemplo:
print(dobles)  # Salida: [2, 4, 6, 8, 10]