class Producto:
    # Constructor de la clase
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Muestra la información del producto
    def mostrar_info(self):
        print(self)

    # Representación del producto como texto
    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Categoría: {self.categoria}"