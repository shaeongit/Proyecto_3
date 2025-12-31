# Kata 18: Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.
estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 85},
    {"nombre": "Carlos", "edad": 22, "calificacion": 90},       # Yo
    {"nombre": "María Teresa", "edad": 21, "calificacion": 99}, # Una alumna fuera de serie
    {"nombre": "Luis", "edad": 19, "calificacion": 88}
]

# Usamos filter con una función lambda para filtrar estudiantes con calificación >= 90
destacados = list(filter(lambda est: est["calificacion"] >= 90, estudiantes))

# Ejemplo:
print(destacados)  # [{'nombre': 'Carlos', ...}, {'nombre': 'María Teresa', ...}]