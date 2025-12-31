# Kata 32: Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def buscar_empleado(nombre_completo, empleados):
    """
    Busca un empleado por nombre completo en una lista de diccionarios de empleados.
    
    Parámetros:
    nombre_completo (str): Nombre completo a buscar
    empleados (list): Lista de diccionarios con información de empleados.
                      Cada diccionario debe tener las claves 'nombre' y 'puesto'
    
    Retorna:
    str: Puesto del empleado si se encuentra, o mensaje de no encontrado
    """
    nombre_completo = nombre_completo.lower().strip()
    for empleado in empleados:
        if empleado['nombre'].lower().strip() == nombre_completo:
            return f"{empleado['nombre']} - {empleado['puesto']}"
    return "La persona no trabaja aquí."

# Ejemplo:
lista_empleados = [
    {"nombre": "Ana García", "puesto": "Desarrolladora"},
    {"nombre": "Carlos López", "puesto": "Diseñador"},
    {"nombre": "María Pérez", "puesto": "Gerente"}
]
print(buscar_empleado("Ana García", lista_empleados))  # "Ana García - Desarrolladora"
print(buscar_empleado("Juan Martínez", lista_empleados))  # "La persona no trabaja aquí."