# Importación de las clases del proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creación del restaurante
restaurante = Restaurante("Sabores de Casa")

# Creación de productos
producto1 = Producto("Arroz con pollo", 3.50, "Plato")
producto2 = Producto("Jugo natural", 1.50, "Bebida")
producto3 = Producto("Seco de pollo", 4.00, "Plato")

# Creación de clientes
cliente1 = Cliente("María López", "1234567890")
cliente2 = Cliente("Carlos Pérez", "0987654321")

# Registro de productos en el restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Registro de clientes en el restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Presentación de la información
print("RESTAURANTE:", restaurante.nombre)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()