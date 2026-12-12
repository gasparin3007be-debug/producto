# Tarea Semana 2 - Programación Orientada a Objetos
# Estudiante: Bryan Steven Escobar Lara
# Tema: Clases y objetos (representación de un producto)


class Producto:
    """Representa un producto disponible para la venta."""

    def __init__(self, nombre, precio, cantidad):
        # Atributos del objeto
        self.nombre = nombre
        self.precio = precio        # precio por unidad en dólares
        self.cantidad = cantidad    # unidades en inventario

    def mostrar_informacion(self):
        """Muestra los datos del producto."""
        print(f"Producto: {self.nombre}")
        print(f"Precio:   ${self.precio:.2f}")
        print(f"Cantidad: {self.cantidad} unidades")
        print(f"Valor en inventario: ${self.calcular_valor():.2f}")
        print("-" * 35)

    def calcular_valor(self):
        """Devuelve el valor total del inventario."""
        return self.precio * self.cantidad

    def vender(self, unidades):
        """Descuenta unidades del inventario si hay suficientes."""
        if unidades <= 0:
            print("La cantidad a vender debe ser mayor que cero.")
        elif unidades > self.cantidad:
            print(f"No hay suficiente stock de {self.nombre}.")
        else:
            self.cantidad -= unidades
            total = unidades * self.precio
            print(f"Venta: {unidades} de {self.nombre}. Total: ${total:.2f}")

    def reabastecer(self, unidades):
        """Agrega unidades al inventario."""
        if unidades <= 0:
            print("La cantidad a agregar debe ser mayor que cero.")
        else:
            self.cantidad += unidades
            print(f"Se agregaron {unidades} unidades de {self.nombre}.")


# Creación de dos objetos diferentes
producto1 = Producto("Chocolate en barra", 2.50, 40)
producto2 = Producto("Café molido", 4.75, 25)

# Utilización de los objetos
print("=== INVENTARIO INICIAL ===")
producto1.mostrar_informacion()
producto2.mostrar_informacion()

print("=== OPERACIONES ===")
producto1.vender(10)
producto2.vender(30)        # supera el stock disponible
producto2.reabastecer(15)
producto2.vender(30)

print("\n=== INVENTARIO FINAL ===")
producto1.mostrar_informacion()
producto2.mostrar_informacion()