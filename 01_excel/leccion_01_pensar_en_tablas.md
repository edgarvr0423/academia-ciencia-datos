# 📊 Módulo 01 — Lección 01.1: Pensar en Tablas (Filas, Columnas y Tipos de Datos)

Antes de escribir una sola fórmula en Excel (o una consulta en SQL, o código en Python), un Analista de Datos aprende a **mirar una tabla con ojos profesionales**.

Lo que aprendes hoy te va a servir **exactamente igual** en Excel, SQL, Python (Pandas) y Tableau.

---

## 1. Anatomía de una tabla de datos

```mermaid
flowchart TD
    T["📋 Tabla: ventas_datashop"]
    T --> F["➡️ Filas (Registros)\nCada fila = 1 venta real\nEj: Venta 1001 de Ana Perez"]
    T --> C["⬇️ Columnas (Variables)\nCada columna = 1 característica\nEj: fecha, ciudad, producto, precio"]
    F --> X["🔲 Celda (ej. G2)\nEl dato exacto donde se cruzan 1 fila y 1 columna"]
    C --> X
```

- **Fila (Registro):** cuenta una historia completa de **un solo evento** (una venta).
- **Columna (Variable / Campo):** guarda **un solo tipo de dato** para todas las ventas.
- **Celda:** el cruce de una columna (letra) y una fila (número), como `D2` (`Santo Domingo`).

---

## 2. Los 4 tipos de datos en `ventas_datashop.csv`

| Columna | Ejemplo | Tipo de dato | ¿Se puede sumar? |
| :--- | :--- | :--- | :---: |
| `id_venta` | `1001` | **Identificador (ID)** | ❌ No (es como una cédula o número de factura) |
| `fecha` | `2026-01-03` | **Fecha** | ❌ No (se agrupa por día, mes o año) |
| `cliente`, `ciudad`, `categoria`, `producto`, `metodo_pago` | `Santo Domingo`, `Tarjeta` | **Texto (Categoría)** | ❌ No (se cuenta o agrupa) |
| `cantidad` | `2` | **Número entero** | ✅ Sí |
| `precio_unitario` | `25.00` | **Número decimal / Moneda** | ✅ Sí (o se multiplica por `cantidad`) |

> **Consejo de Senior:** Un error muy común al empezar es pensar que todo lo que tiene números se suma. Nunca sumes códigos (`id_venta`), teléfonos ni años.

---

## 3. Las 3 Reglas de Oro de una Tabla Limpia

1. **Fila 1 = solo encabezados claros** (sin celdas combinadas ni títulos decorativos arriba).
2. **Una sola clase de dato por columna** (nunca mezcles texto con números en la misma columna).
3. **Sin filas vacías ni totales metidos en el medio** de tus registros.

---

## 🎯 Reto Práctico 01.1 (en Microsoft Excel)

1. Abre **Microsoft Excel** → **Libro en blanco**.
2. Ve a la pestaña **Datos** → **Desde el texto/CSV** *(si tu versión es distinta: **Datos → Obtener datos → De un archivo → Desde texto/CSV**)*.
3. Busca y elige el archivo:
   `C:\Users\Edgar\Documents\academia-ciencia-datos\datos\ventas_datashop.csv`
4. En la vista previa verás las columnas ordenadas automáticamente. Haz clic en **Cargar**.
5. Guarda tu libro de Excel en la carpeta `01_excel` con el nombre:
   `datashop_practica.xlsx`
6. Mira tu tabla en Excel y responde estas **2 preguntas de analista**:
   - **Pregunta 1:** ¿Cuántas **filas de ventas** (sin contar el encabezado) y cuántas **columnas** tiene `ventas_datashop`?
   - **Pregunta 2:** Mirando las columnas actuales, **¿qué columna nueva tendríamos que calcular** para saber cuánto dinero total entró en cada venta?
