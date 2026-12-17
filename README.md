
# TAREA SEMANA 4
## Organización modular de un proyecto Python aplicando Programación Orientada a Objetos

**Estudiante:** Jonathan Mateo Hidalgo Miles

## 1. Descripción del proyecto

El presente proyecto consiste en desarrollar un sistema básico de gestión de restaurante utilizando Python y Programación Orientada a Objetos.

El sistema permite registrar productos y clientes, almacenar su información y mostrar los datos de manera organizada en la consola.

## 2. Descripción de las clases

### Producto
Representa los productos disponibles en el restaurante. Contiene los atributos nombre, categoría y precio. Utiliza el método especial `__str__()` para mostrar su información.

### Cliente
Representa a las personas que visitan el restaurante. Contiene los atributos nombre y telefono, además del método __str__().

### Restaurante
Administra los productos y clientes registrados. Permite agregar productos, registrar clientes y mostrar la información almacenada.

## 3. Estructura del proyecto

```text
Tarea_Semana_4/
│
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   │
│   ├── servicios/
│   │   └── restaurante.py
│   │
│   └── main.py
│
└── README.md
```

## 4. Funcionamiento

El archivo main.py es el punto principal de ejecución. Desde este archivo se importan las clases, se crean los objetos del restaurante, los productos y los clientes. Posteriormente, se registran los objetos y se muestra la información en la consola.

## 5. Reflexión

Al desarrollar este proyecto comprendí la importancia de organizar un programa en diferentes módulos, ya que permite separar las responsabilidades y mantener el código más ordenado.

La carpeta modelos contiene las clases que representan las entidades del sistema, mientras que la carpeta servicios contiene la clase encargada de administrar las operaciones del restaurante.

Por otro lado, el archivo main.py coordina la ejecución del programa mediante las importaciones y la creación de objetos.

En conclusión, la organización modular facilita la comprensión, reutilización y mantenimiento del código, permitiendo desarrollar proyectos más ordenados y fáciles de ampliar.
