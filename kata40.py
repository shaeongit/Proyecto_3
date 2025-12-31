# Kata 40: Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
# a. Solicitar al usuario el precio original de un artículo.
# b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
# c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
# d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
# e. Mostrar el precio final de la compra, considerando o no el descuento.
# f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.

def calcular_precio_final():
    """
    Calcula el precio final de una compra aplicando descuentos según el cupón del usuario.
    """
    try:
        # a. Solicitar precio original
        precio_original = float(input("Introduce el precio original del artículo: "))
        if precio_original < 0:
            raise ValueError("El precio no puede ser negativo")
        
        # b. Preguntar por cupón con validación
        while True:
            tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
            
            # f. Usar if, elif, else
            if tiene_cupon in ["sí", "si", "s", "yes", "y"]:
                # c. Solicitar valor del cupón
                valor_cupon = float(input("Introduce el valor del cupón de descuento: "))
                
                # d. Validar y aplicar cupón usando if, elif, else
                if valor_cupon <= 0:
                    print("Cupón no válido. El descuento debe ser mayor a cero.")
                    descuento = 0
                elif valor_cupon > precio_original:
                    print("Cupón no válido. El descuento no puede ser mayor al precio.")
                    descuento = 0
                else:
                    descuento = valor_cupon
                    print("Cupón aplicado correctamente.")
                break  # Salir del bucle
                    
            elif tiene_cupon in ["no", "n"]:
                print("No se aplicará descuento.")
                descuento = 0
                break  # Salir del bucle
            else:
                print("Respuesta no válida. Por favor, responde 'sí' o 'no'.")
                # No hay break, el bucle continúa
        
        # e. Calcular y mostrar precio final
        precio_final = precio_original - descuento
        print(f"\nPrecio original: {precio_original:.2f} €")
        print(f"Descuento aplicado: {descuento:.2f} €")
        print(f"Precio final: {precio_final:.2f} €")
        
        return precio_final
    
    except ValueError as e:
        print(f"Error: {e}")
        return None

# Ejemplo de uso
calcular_precio_final()