# Sistema de Gestión de Restaurante

**Estudiante:** Yomira Haydee Gaibor Melendres

## Descripción del proyecto

Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python mediante Programación Orientada a Objetos. Permite registrar productos y clientes, almacenar su información y mostrar los datos organizadamente en la consola.

## Estructura del proyecto

- **modelos/producto.py:** contiene la clase Producto, encargada de representar los alimentos y bebidas del restaurante.
- **modelos/cliente.py:** contiene la clase Cliente, que almacena los datos de las personas registradas.
- **servicios/restaurante.py:** contiene la clase Restaurante, encargada de administrar los productos y clientes.
- **main.py:** es el archivo principal, donde se importan las clases, se crean los objetos y se ejecutan sus métodos.

## Ejecución del programa

Para ejecutar el sistema, abra una terminal en la carpeta principal del proyecto y escriba:

```bash
python main.py
```

## Reflexión

La organización modular permite distribuir el código en archivos con responsabilidades específicas, facilitando su comprensión, mantenimiento y reutilización. Además, separar los modelos de los servicios ayuda a mantener una estructura ordenada y permite ampliar el proyecto sin modificar innecesariamente todos sus componentes.