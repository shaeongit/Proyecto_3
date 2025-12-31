# Kata 5: Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.
def calcular_estado(notas, nota_aprobado=5):
    """
    Calcula la media de notas y determina el estado académico.
    
    Parámetros:
    notas (list): Lista de calificaciones numéricas
    nota_aprobado (int/float): Nota mínima para aprobar (default: 5)
    
    Retorna:
    tuple: (media, estado) donde estado es "aprobado" o "suspenso"
    """
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")
    
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (round(media, 2), estado)

# Ejemplo:
print(calcular_estado([6, 7, 4, 8]))  # (6.25, 'aprobado')
print(calcular_estado([3, 4, 5], 4))  # (4.0, 'aprobado')
print(calcular_estado([2, 3, 4]))     # (3.0, 'suspenso')