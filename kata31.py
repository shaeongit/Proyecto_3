# Kata 31: Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.
class NombreNoEncontradoError(Exception):
    """Excepción para cuando un nombre no se encuentra en la lista"""
    pass

def buscar_nombre():
    """
    Solicita una lista de nombres y busca un nombre específico.
    Lanza una excepción personalizada si el nombre no se encuentra.
    """
    try:
        # Solicitar lista de nombres con validación
        while True:
            entrada = input("Introduce una lista de nombres separados por comas: ")
            nombres = [nombre.strip() for nombre in entrada.split(",") if nombre.strip()]
            if nombres:  # Si hay al menos un nombre válido
                break
            print("Debes introducir al menos un nombre. Intenta de nuevo.")
        
        # Solicitar nombre a buscar con validación
        while True:
            nombre_buscar = input("Introduce el nombre a buscar: ").strip()
            if nombre_buscar:  # Si se ha introducido algo
                break
            print("Debes introducir un nombre. Intenta de nuevo.")
        
        if nombre_buscar in nombres:
            print(f"¡Encontrado! {nombre_buscar} está en la lista.")
        else:
            raise NombreNoEncontradoError(f"El nombre '{nombre_buscar}' no está en la lista.")
    
    except NombreNoEncontradoError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")

# Ejemplo:
buscar_nombre()