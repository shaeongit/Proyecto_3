# Kata 26: Crea una función lambda que calcule el resto de la división entre dos números dados.
def calcular_resto(a, b):
    """
    Calcula el resto de la división entre dos números.
    
    Parámetros:
    a (int/float): Dividendo
    b (int/float): Divisor
    
    Retorna:
    str/int/float: 
        - Si la operación es válida: el resto de la división (int/float)
        - Si hay división por cero: un mensaje de error (str)
        - Si los parámetros no son numéricos: un mensaje de error (str)
    
    Esta función maneja internamente los errores en lugar de lanzar excepciones.
    """
    # Validar tipos de entrada
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return "Error: Ambos parámetros deben ser números (int o float)"
    
    # Validar división por cero
    if b == 0:
        return "Error: No se puede calcular el resto con divisor cero"
    
    return a % b

# Ejemplos:

print(f"calcular_resto(10, 3) = {calcular_resto(10, 3)}")  # 1
print(f"calcular_resto(15, 4) = {calcular_resto(15, 4)}")  # 3
print(f"calcular_resto(10, 0) = {calcular_resto(10, 0)}")  # Mensaje de error
print(f"calcular_resto('10', 3) = {calcular_resto('10', 3)}")  # Mensaje de error