# Kata 15: Crea una función lambda que sume 3 a cada número de una lista dada.
sumar_tres = lambda numeros: list(map(lambda x: x + 3, numeros))

# Ejemplo:
numeros = [1, 2, 3, 4, 5]
resultado = sumar_tres(numeros)
print(resultado)  # [4, 5, 6, 7, 8]