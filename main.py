# Diccionario global para guardar los productos del inventario
productos = {}

def mostrar_menu():
    """Muestra el menú principal de opciones"""
    print("\n=====================================")
    print("       SISTEMA AGROCBA")
    print("=====================================")
    print("1. Registrar producto")
    print("2. Consultar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Mostrar valor total del inventario")
    print("7. Salir")

def registrar_producto():
    """RF01: Registra un producto solicitando código, nombre, categoría, cantidad y precio"""
    print("\n--- Registrar Producto ---")
    codigo = input("Código: ").strip()
    
    # Validaciones obligatorias de código
    if not codigo:
        print("El código no puede estar vacío.")
        return
    if codigo in productos:
        print("El código ya existe.")
        return

    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    if not nombre or not categoria:
        print("El nombre y la categoría no pueden estar vacíos.")
        return

    try:
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))

        if cantidad < 0 or precio <= 0:
            print("La cantidad debe ser >= 0 y el precio > 0.")
            return
    except ValueError:
        print("Debe ingresar valores numéricos válidos.")
        return

    productos[codigo] = {
        "nombre": nombre,
        "categoria": categoria,
        "cantidad": cantidad,
        "precio": precio
    }
    print("¡Producto registrado con éxito!")

def consultar_productos():
    """RF02: Muestra la lista de todos los productos o notifica si no existen registros"""
    print("\n--- Consultar Productos ---")
    if not productos:
        print("No hay productos registrados.")
        return

    for cod, prod in productos.items():
        print(f"[{cod}] {prod['nombre']} | Cat: {prod['categoria']} | Cant: {prod['cantidad']} | Precio: ${prod['precio']}")

def buscar_producto():
    """RF03: Busca un producto por código y muestra sus datos"""
    print("\n--- Buscar Producto ---")
    codigo = input("Ingrese el código a buscar: ").strip()

    if codigo in productos:
        p = productos[codigo]
        print(f"Código: {codigo}\nNombre: {p['nombre']}\nCategoría: {p['categoria']}\nCantidad: {p['cantidad']}\nPrecio: ${p['precio']}")
    else:
        print("Producto no encontrado.")

def actualizar_producto():
    """RF04: Modifica los datos de un producto conservando su código"""
    print("\n--- Actualizar Producto ---")
    codigo = input("Ingrese el código del producto a actualizar: ").strip()

    if codigo not in productos:
        print("Producto no encontrado.")
        return

    print("Ingrese los nuevos datos:")
    nombre = input("Nuevo nombre: ").strip()
    categoria = input("Nueva categoría: ").strip()

    try:
        cantidad = int(input("Nueva cantidad: "))
        precio = float(input("Nuevo precio: "))

        if cantidad >= 0 and precio > 0 and nombre and categoria:
            productos[codigo] = {
                "nombre": nombre,
                "categoria": categoria,
                "cantidad": cantidad,
                "precio": precio
            }
            print("¡Producto actualizado correctamente!")
        else:
            print("Datos inválidos, no se realizó ningún cambio.")
    except ValueError:
        print("Los valores numéricos ingresados no son válidos.")

def eliminar_producto():
    """RF05: Elimina un producto por código pidiendo confirmación"""
    print("\n--- Eliminar Producto ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip()

    if codigo not in productos:
        print("Producto no encontrado.")
        return

    confirmacion = input(f"¿Desea eliminar '{productos[codigo]['nombre']}'? (y/n): ").strip().lower()
    if confirmacion == 'y':
        del productos[codigo]
        print("Producto eliminado correctamente.")
    else:
        print("Eliminación cancelada.")

def calcular_inventario():
    """RF06: Calcula la suma total de (cantidad * precio) de todos los productos"""
    print("\n--- Valor Total del Inventario ---")
    total = sum(p["cantidad"] * p["precio"] for p in productos.values())
    print(f"El valor total del inventario es: ${total:.2f}")

def main():
    """Función principal para el control del menú"""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            consultar_productos()
        elif opcion == "3":
            buscar_producto()
        elif opcion == "4":
            actualizar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "6":
            calcular_inventario()
        elif opcion == "7":
            print("Saliendo del Sistema AgroCBA...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()
    def calcular_inventario():
    print("\n--- Valor Total del Inventario ---")
    # ERROR INTENCIONAL: se usó + en vez de *
    total = sum(p["cantidad"] + p["precio"] for p in productos.values())
    print(f"El valor total del inventario es: ${total:.2f}")