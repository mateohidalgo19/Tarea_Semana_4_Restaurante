
# ==========================================
# PROGRAMA PRINCIPAL
# SISTEMA DE GESTION DE RESTAURANTE
# ==========================================

# Importar las clases de los diferentes modulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Funcion principal del programa
def main():

    # Crear un objeto de la clase Restaurante
    restaurante = Restaurante("El Buen Sabor")

    # Crear productos del restaurante
    producto1 = Producto("Hamburguesa", "Comida", 5.00)
    producto2 = Producto("Pizza", "Comida", 8.50)
    producto3 = Producto("Jugo Natural", "Bebida", 2.00)

    # Crear clientes del restaurante
    cliente1 = Cliente("Jonathan", "0991234567")
    cliente2 = Cliente("Mateo", "0987654321")

    # Agregar los productos al restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)

    # Registrar los clientes
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # Mostrar informacion del restaurante
    print("\n====================================")
    print("SISTEMA DE GESTION DE RESTAURANTE")
    print("====================================")

    print(restaurante)

    # Mostrar los productos registrados
    restaurante.mostrar_productos()

    # Mostrar los clientes registrados
    restaurante.mostrar_clientes()

    print("\n===== FIN DEL PROGRAMA =====")


# Ejecutar el programa principal
if __name__ == "__main__":
    main()
