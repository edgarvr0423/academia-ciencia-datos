"""
=============================================================================
MÓDULO 03 - LECCIÓN 01: TU PRIMER ANÁLISIS DE DATOS EN PYTHON
=============================================================================
Objetivo:
  Entender variables, tipos de datos, bucles y cómo leer un archivo CSV
  real (ventas de la tienda DataShop) usando solo Python puro,
  antes de pasar a librerías avanzadas como Pandas.

Cómo ejecutarlo en la terminal de VS Code:
  python 03_python/leccion_01_hola_datos.py
=============================================================================
"""

# 'csv' es un módulo integrado de Python para leer archivos separados por comas.
import csv

# 'Path' nos ayuda a construir rutas de archivos de forma segura en Windows, Mac o Linux.
from pathlib import Path


def analizar_ventas() -> None:
    """Lee el archivo de ventas de DataShop y calcula métricas clave de negocio."""

    # 1. DEFINIR LA RUTA DEL ARCHIVO DE DATOS
    # __file__ es la ruta de ESTE script; .parent sube a '03_python',
    # y el segundo .parent sube a la raíz del proyecto 'academia-ciencia-datos'.
    ruta_proyecto = Path(__file__).resolve().parent.parent
    ruta_csv = ruta_proyecto / "datos" / "ventas_datashop.csv"

    # 2. VARIABLES ACUMULADORAS (donde guardaremos nuestros resultados)
    # float (número decimal) para dinero, int (número entero) para conteos,
    # dict (diccionario clave: valor) para agrupar ingresos por categoría.
    ingresos_totales: float = 0.0
    total_unidades: int = 0
    cantidad_ventas: int = 0
    ingresos_por_categoria: dict[str, float] = {}

    # 3. ABRIR Y LEER EL ARCHIVO CSV FILA POR FILA
    # 'with open(...)' abre el archivo y garantiza que se cierre automáticamente al terminar.
    # 'encoding="utf-8"' evita problemas con tildes o caracteres especiales.
    with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
        # DictReader convierte cada fila en un diccionario usando la primera fila como encabezados.
        # Ejemplo de fila: {"producto": "Mouse Inalambrico", "cantidad": "2", "precio_unitario": "25.00", ...}
        lector = csv.DictReader(archivo)

        # Recorremos una por una todas las ventas registradas en el archivo
        for fila in lector:
            # En un archivo CSV todo viene como texto (str), así que convertimos
            # 'cantidad' a entero (int) y 'precio_unitario' a decimal (float).
            cantidad = int(fila["cantidad"])
            precio = float(fila["precio_unitario"])
            categoria = fila["categoria"]

            # Calculamos el ingreso de ESTA venta específica
            subtotal = cantidad * precio

            # Actualizamos nuestros contadores globales
            ingresos_totales += subtotal
            total_unidades += cantidad
            cantidad_ventas += 1

            # Sumamos el subtotal a la categoría correspondiente.
            # .get(categoria, 0.0) devuelve 0.0 si la categoría aparece por primera vez.
            ingresos_por_categoria[categoria] = (
                ingresos_por_categoria.get(categoria, 0.0) + subtotal
            )

    # 4. CALCULAR UNA MÉTRICA DE NEGOCIO (KPI): TICKET PROMEDIO
    # El ticket promedio responde: "¿Cuánto gasta un cliente en promedio por cada compra?"
    # Validamos que cantidad_ventas > 0 para evitar el error de dividir entre cero.
    ticket_promedio = ingresos_totales / cantidad_ventas if cantidad_ventas > 0 else 0.0

    # 5. MOSTRAR EL REPORTE EN CONSOLA (usando f-strings para dar formato limpio)
    print("=" * 55)
    print("  REPORTE EJECUTIVO - DATASHOP (PYTHON PURO)")
    print("=" * 55)
    print(f"Total de transacciones : {cantidad_ventas}")
    print(f"Total de unidades      : {total_unidades}")
    # :,.2f significa: separador de miles con coma y 2 decimales
    print(f"Ingresos totales       : ${ingresos_totales:,.2f}")
    print(f"Ticket promedio        : ${ticket_promedio:,.2f}")
    print("-" * 55)
    print("Ingresos por categoría:")

    # Recorremos el diccionario ordenado de mayor a menor ingreso
    for categoria, monto in sorted(
        ingresos_por_categoria.items(), key=lambda item: item[1], reverse=True
    ):
        # Calculamos qué porcentaje del total representa cada categoría
        porcentaje = (monto / ingresos_totales) * 100
        print(f"  - {categoria:<15} : ${monto:>8,.2f} ({porcentaje:5.1f}%)")

    print("=" * 55)


# Esta condición asegura que la función se ejecute solo cuando corres este archivo directamente
# (buena práctica profesional en Python).
if __name__ == "__main__":
    analizar_ventas()
