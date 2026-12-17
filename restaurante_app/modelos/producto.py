
# ==========================================
# CLASE PRODUCTO
# SISTEMA DE GESTION DE RESTAURANTE
# ==========================================

# Crear la clase Producto
class Producto:

    # Constructor de la clase
    def __init__(self, nombre, categoria, precio):

        # Atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Metodo especial para mostrar el producto como texto
    def __str__(self):

        return f"Producto: {self.nombre} | Categoria: {self.categoria} | Precio: ${self.precio:.2f}"
