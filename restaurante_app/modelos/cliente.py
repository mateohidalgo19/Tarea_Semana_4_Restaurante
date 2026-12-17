
# ==========================================
# CLASE CLIENTE
# SISTEMA DE GESTION DE RESTAURANTE
# ==========================================

# Crear la clase Cliente
class Cliente:

    # Constructor de la clase
    def __init__(self, nombre, telefono):

        # Atributos del cliente
        self.nombre = nombre
        self.telefono = telefono

    # Metodo especial para mostrar el cliente como texto
    def __str__(self):

        return f"Cliente: {self.nombre} | Telefono: {self.telefono}"
