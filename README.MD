#  SISTEMA AGROCBA - Gestión de Inventario

# aprendiz: yeiner valencia rivera
# ficha:3409610


Aplicación de consola desarrollada en Python para la gestión, consulta y análisis de inventarios agrícolas. Permite realizar operaciones CRUD completas y garantiza la persistencia de datos mediante almacenamiento en formato JSON.

---

##  Características Principales

* **Gestión de Productos (CRUD):** Registrar, consultar, buscar, actualizar y eliminar productos.
* **Persistencia de Datos:** Carga y guardado automático de información en el archivo `inventario.json`.
* **Análisis e Informes de Stock:**
  * Cálculo del valor total monetario del inventario.
  * Recuento global de unidades disponibles.
  * Identificación del producto más costoso y del producto con mayor stock.
* **Filtros y Búsquedas Avanzadas:**
  * Búsqueda por categorías específicas.
  * Vista ordenada alfabéticamente por nombre.
  * Alertas automáticas para productos con bajo inventario ($\le 5$ unidades).
* **Interfaz de Usuario:** Menú interactivo estilizado con colores en consola mediante `colorama`.

---

##  Estructura del Proyecto

```text
agroCBA/
│
├── main.py           # Código fuente principal de la aplicación
├── inventario.json   # Base de datos local en formato JSON
├── .gitignore        # Archivos excluídos del control de versiones
└── README.MD         # Documentación del proyecto