class Cliente:
    # Constructor de la clase
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    # Muestra la información del cliente
    def mostrar_info(self):
        print(self)

    # Representación del cliente como texto
    def __str__(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula}"