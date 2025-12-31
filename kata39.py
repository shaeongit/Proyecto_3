# Kata 39: Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).
import math

def calcular_area(figura, datos):
    """
    Calcula el área de una figura geométrica según los datos proporcionados.
    
    Parámetros:
    figura (str): Tipo de figura ("rectangulo", "circulo", "triangulo")
    datos (tuple): Datos necesarios para el cálculo:
        - rectangulo: (base, altura)
        - circulo: (radio)
        - triangulo: (base, altura)
    
    Retorna:
    float: Área de la figura
    
    Lanza:
    ValueError: Si la figura no es válida o faltan datos
    """
    figura = figura.lower()
    
    if figura == "rectangulo":
        if len(datos) != 2:
            raise ValueError("Para rectángulo se necesitan dos valores: base y altura")
        base, altura = datos
        return f"El área del rectángulo es: {base * altura}"
    
    elif figura == "circulo":
        if len(datos) != 1:
            raise ValueError("Para círculo se necesita un valor: radio")
        radio, = datos
        return f"El área del círculo es: {math.pi * (radio ** 2)}"

    elif figura == "triangulo":
        if len(datos) != 2:
            raise ValueError("Para triángulo se necesitan dos valores: base y altura")
        base, altura = datos
        return f"El área del triángulo es: {(base * altura) / 2}"

    else:
        raise ValueError("Figura no válida. Use 'rectangulo', 'circulo' o 'triangulo'")

# Ejemplos:
print(calcular_area("rectangulo", (5, 3)))  # 15
print(calcular_area("circulo", (4,)))       # ~50.27
print(calcular_area("triangulo", (6, 4)))   # 12
