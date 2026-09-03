import json
from colorama import Fore, Back, Style, init

init(autoreset=True)

ARCHIVO_JSON = "inventario.json"
productos = {}

def cargar_datos():
    """Lee el archivo JSON al iniciar el programa."""
    global productos
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
            productos = json.load(archivo)
            print(Fore.CYAN + "¡Datos del inventario cargados correctamente!")
    except FileNotFoundError:
        productos = {}
    except json.JSONDecodeError:
        print(Fore.RED + "Error al leer el archivo JSON. Se iniciará con inventario vacío.")
        productos = {}

def guardar_datos():
    """Escribe el diccionario 'productos' en el archivo JSON."""
    try:
        with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
            json.dump(productos, archivo, indent=4, ensure_ascii=False)
    except Exception as e:
        print(Fore.RED + f"Error al guardar los datos: {e}")

def mostrar_menu():
    print(Fore.GREEN + Style.BRIGHT + "\n      SISTEMA AGROCBA   " + Style.RESET_ALL)
    print("1. Registrar producto")
    print("2. Consultar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Mostrar valor total del inventario")
    print("7. Mostrar unidades totales existentes")
    print("8. Mostrar producto de mayor precio")
    print("9. Mostrar producto con mayor cantidad disponible")
    print("10. Consultar productos por categoría")
    print("11. Ordenar productos alfabéticamente")
    print("12. Mostrar productos con bajo inventario (<= 5)")
    print("13. Salir")

def registrar_producto():
    print("\n--- Registrar Producto ---")
    codigo = input("Código: ").strip()
    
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
    
    guardar_datos()  # <-- Guardar en JSON
    print("¡Producto registrado con éxito y guardado en JSON!")

def consultar_productos():
    print("\n--- Consultar Productos ---")
    if not productos:
        print("No hay productos registrados.")
        return

    for cod, prod in productos.items():
        print(f"[{cod}] {prod['nombre']} | Cat: {prod['categoria']} | Cant: {prod['cantidad']} | Precio: ${prod['precio']}")

def buscar_producto():
    print("\n--- Buscar Producto ---")
    codigo = input("Ingrese el código a buscar: ").strip()

    if codigo in productos:
        p = productos[codigo]
        print(f"Código: {codigo}\nNombre: {p['nombre']}\nCategoría: {p['categoria']}\nCantidad: {p['cantidad']}\nPrecio: ${p['precio']}")
    else:
        print("Producto no encontrado.")

def actualizar_producto():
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
            guardar_datos()  # <-- Guardar en JSON
            print("¡Producto actualizado correctamente y guardado en JSON!")
        else:
            print("Datos inválidos, no se realizó ningún cambio.")
    except ValueError:
        print("Los valores numéricos ingresados no son válidos.")

def eliminar_producto():
    print("\n--- Eliminar Producto ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip()

    if codigo not in productos:
        print("Producto no encontrado.")
        return

    confirmacion = input(f"¿Desea eliminar '{productos[codigo]['nombre']}'? (y/n): ").strip().lower()
    if confirmacion == 'y':
        del productos[codigo]
        guardar_datos()  # <-- Guardar en JSON
        print("Producto eliminado correctamente.")
    else:
        print("Eliminación cancelada.")

def calcular_inventario():
    print("\n--- Valor Total del Inventario ---")
    total = sum(p["cantidad"] * p["precio"] for p in productos.values())
    print(f"El valor total del inventario es: ${total:.2f}")

def unidades_existentes():
    print("\n--- Unidades Totales Existentes ---")
    if not productos:
        print("No hay productos registrados.")
        return
    total_unidades = sum(p["cantidad"] for p in productos.values())
    print(f"El total de unidades en stock es: {total_unidades}")

def producto_mayor_precio():
    print("\n--- Producto de Mayor Precio ---")
    if not productos:
        print("No hay productos registrados.")
        return
    cod_mayor = max(productos, key=lambda cod: productos[cod]["precio"])
    p = productos[cod_mayor]
    print(f"[{cod_mayor}] {p['nombre']} | Precio: ${p['precio']} | Cant: {p['cantidad']}")

def producto_mayor_cantidad():
    print("\n--- Producto con Mayor Cantidad Disponible ---")
    if not productos:
        print("No hay productos registrados.")
        return
    cod_mayor = max(productos, key=lambda cod: productos[cod]["cantidad"])
    p = productos[cod_mayor]
    print(f"[{cod_mayor}] {p['nombre']} | Cantidad: {p['cantidad']} unidades | Precio: ${p['precio']}")

def consultar_por_categoria():
    print("\n--- Consultar Productos por Categoría ---")
    if not productos:
        print("No hay productos registrados.")
        return
    
    categoria_buscar = input("Ingrese la categoría a buscar: ").strip().lower()
    encontrados = False

    for cod, prod in productos.items():
        if prod["categoria"].lower() == categoria_buscar:
            print(f"[{cod}] {prod['nombre']} | Cant: {prod['cantidad']} | Precio: ${prod['precio']}")
            encontrados = True

    if not encontrados:
        print(f"No se encontraron productos en la categoría '{categoria_buscar}'.")

def ordenar_alfabeticamente():
    print("\n--- Productos Ordenados Alfabéticamente ---")
    if not productos:
        print("No hay productos registrados.")
        return

    productos_ordenados = sorted(productos.items(), key=lambda item: item[1]["nombre"].lower())

    for cod, prod in productos_ordenados:
        print(f"[{cod}] {prod['nombre']} | Cat: {prod['categoria']} | Cant: {prod['cantidad']} | Precio: ${prod['precio']}")

def mostrar_bajo_inventario():
    print("\n--- Productos con Bajo Inventario (<= 5 unidades) ---")
    if not productos:
        print("No hay productos registrados.")
        return

    encontrados = False
    for cod, prod in productos.items():
        if prod["cantidad"] <= 5:
            print(f"[{cod}] {prod['nombre']} | Cant: {prod['cantidad']} unidades | Precio: ${prod['precio']}")
            encontrados = True

    if not encontrados:
        print("No hay productos con bajo inventario.")

def main():
    cargar_datos()  # <-- Carga los productos al arrancar el programa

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
            unidades_existentes()
        elif opcion == "8":
            producto_mayor_precio()
        elif opcion == "9":
            producto_mayor_cantidad()
        elif opcion == "10":
            consultar_por_categoria()
        elif opcion == "11":
            ordenar_alfabeticamente()
        elif opcion == "12":
            mostrar_bajo_inventario()
        elif opcion == "13":
            print("Saliendo del Sistema AgroCBA...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__": main()