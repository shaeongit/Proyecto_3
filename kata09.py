# Kata 9: Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().
def filtrar_mascotas_permitidas(mascotas):
    """
    Filtra una lista de mascotas excluyendo especies prohibidas en España.
    
    Parámetros:
    mascotas (list): Lista de nombres de mascotas
    
    Retorna:
    list: Nueva lista con solo las mascotas permitidas
    """
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    
    # Usamos filter con una función lambda que verifica si la mascota no está en la lista de prohibidas
    permitidas = filter(lambda mascota: mascota not in prohibidas, mascotas)
    return list(permitidas)

# Ejemplo:
lista_mascotas = ["Perro", "Gato", "Mapache", "Loro", "Serpiente Pitón"]
print(filtrar_mascotas_permitidas(lista_mascotas))  # ['Perro', 'Gato', 'Loro']