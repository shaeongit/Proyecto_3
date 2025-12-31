# Kata 35: Crea la clase UsuarioBanco
# ◦ Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
# ◦ Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
# ◦ Código a seguir:
#     1. Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
#     2. Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
#     3. Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
#     4. Implementar agregar_dinero para aumentar el saldo del usuario.
# ◦ Caso de uso:
# a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# b. Agregar 20 unidades al saldo de Bob.
# c. Transferir 80 unidades de Bob a Alicia.
# d. Retirar 50 unidades del saldo de Alicia.



class UsuarioBanco:
    """
    Clase que representa a un usuario bancario con operaciones básicas.
    """
    def __init__(self, nombre, saldo, tiene_cuenta_corriente):
        """
        Inicializa un usuario bancario.
        
        Parámetros:
        nombre (str): Nombre del usuario
        saldo (float): Saldo inicial
        tiene_cuenta_corriente (bool): Indica si tiene cuenta corriente
        """
        self.nombre = nombre
        self.saldo = saldo
        self.tiene_cuenta_corriente = tiene_cuenta_corriente
    
    def retirar_dinero(self, cantidad):
        """
        Retira dinero del saldo del usuario.
        
        Parámetros:
        cantidad (float): Cantidad a retirar
        """
        try:
            if not self.tiene_cuenta_corriente:
                raise ValueError(f"{self.nombre} no tiene cuenta corriente")
            if cantidad > self.saldo:
                raise ValueError(f"Saldo insuficiente para la retirada. Saldo actual: {self.saldo}")
            
            self.saldo -= cantidad
            print(f"{self.nombre} retiró {cantidad}. Nuevo saldo: {self.saldo}")
        except ValueError as e:
            print(f"Error al retirar dinero: {e}")
    
    def transferir_dinero(self, destinatario, cantidad):
        """
        Transfiere dinero a otro usuario.
        
        Parámetros:
        destinatario (UsuarioBanco): Usuario receptor de la transferencia
        cantidad (float): Cantidad a transferir
        """
        try:
            if not self.tiene_cuenta_corriente:
                raise ValueError(f"{self.nombre} no tiene cuenta corriente")
            if not destinatario.tiene_cuenta_corriente:
                raise ValueError(f"{destinatario.nombre} no tiene cuenta corriente")
            if cantidad > self.saldo:
                raise ValueError(f"Saldo insuficiente para la transferencia. Saldo actual de {self.nombre}: {self.saldo}")
            
            self.saldo -= cantidad
            destinatario.saldo += cantidad
            print(f"{self.nombre} transfirió {cantidad} a {destinatario.nombre}")
        except ValueError as e:
            print(f"Error en la transferencia: {e}")
    
    def agregar_dinero(self, cantidad):
        """
        Agrega dinero al saldo del usuario.
        
        Parámetros:
        cantidad (float): Cantidad a agregar
        """
        self.saldo += cantidad
        print(f"Se agregaron {cantidad} a {self.nombre}. Nuevo saldo: {self.saldo}")


# Caso de uso
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

print(f"Saldos iniciales:")
print(f"  Alicia: {alicia.saldo}")
print(f"  Bob: {bob.saldo}\n")

# b. Agregar 20 a Bob
bob.agregar_dinero(20)

# c. Transferir 80 de Bob a Alicia (esto causará un error controlado)
bob.transferir_dinero(alicia, 80)

# d. Retirar 50 de Alicia
alicia.retirar_dinero(50)

print(f"\nSaldos finales:")
print(f"  Alicia: {alicia.saldo}")
print(f"  Bob: {bob.saldo}")
