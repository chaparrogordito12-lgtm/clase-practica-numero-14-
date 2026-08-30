MONEDA = "C$"
IVA = 0.15

def agregar_producto(nombre, precio, cantidad):
    print("Producto:", nombre)
    print("Precio:", MONEDA, precio)
    print("Cantidad:", cantidad)


def calcular_valor_total(precio, cantidad):
    total = precio * cantidad
    total = total + total * IVA
    return total


def mostrar_inventario(nombre, precio, cantidad):
    print("Producto:", nombre)
    print("Precio:", MONEDA, precio)
    print("Cantidad:", cantidad)


mostrar_inventario("Arroz", 50, 3)
mostrar_inventario("Frijoles", 40, 2)
mostrar_inventario("Aceite", 80, 1)

print("Total arroz:", MONEDA, calcular_valor_total(50, 3))
print("Total frijoles:", MONEDA, calcular_valor_total(40, 2))
print("Total aceite:", MONEDA, calcular_valor_total(80, 1))

