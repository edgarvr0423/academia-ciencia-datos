# 🧮 Módulo 01 — Lección 01.2: Fórmulas Esenciales de Negocio en Excel

En toda empresa te van a pedir números rápidos para tomar decisiones: **¿cuánto vendimos en total?**, **¿cuál es el ticket promedio?**, **¿cuánto vendimos solo en Santo Domingo?**.

Hoy aprendes las **5 fórmulas que resuelven el 80% del trabajo diario** en Excel.

---

## 1. Regla de oro para escribir cualquier fórmula en Excel

- Toda fórmula **siempre empieza con el signo `=`**.
- **Ojo con el separador (`,` vs `;`):** según el idioma de tu Windows, Excel usa coma `,` o punto y coma `;` para separar argumentos. Cuando escribas `=SI(`, mira el cuadrito de ayuda que aparece abajo en Excel: ahí te dice si debes usar `,` o `;`.

```mermaid
flowchart LR
    A["1. Crear columnas calculadas\n(total_venta y nivel_venta)"] --> B["2. Calcular KPIs globales\n(SUMA y PROMEDIO)"]
    B --> C["3. Responder preguntas con filtro\n(SUMAR.SI.CONJUNTO y CONTAR.SI.CONJUNTO)"]
```

---

## 2. Las 5 fórmulas de negocio que dominarás hoy

| Fórmula (Excel en Español) | Para qué sirve | Ejemplo en `datashop_practica.xlsx` |
| :--- | :--- | :--- |
| `=G2*H2` | Multiplica `cantidad` × `precio_unitario` para sacar el dinero total de esa venta. | Columna `J` (`total_venta`) |
| `=SI(J2>=100, "Alta", "Normal")` | Toma una **decisión automática** (si la venta es de \$100 o más → `"Alta"`, si no → `"Normal"`). | Columna `K` (`nivel_venta`) |
| `=SUMA(J2:J13)` | Suma todos los ingresos totales de DataShop. | KPI: **Ingresos Totales** |
| `=PROMEDIO(J2:J13)` | Calcula cuánto gasta en promedio un cliente por compra. | KPI: **Ticket Promedio** |
| `=SUMAR.SI.CONJUNTO(J2:J13, D2:D13, "Santo Domingo")` | Suma los ingresos **solo** de las filas donde `ciudad` sea `"Santo Domingo"`. | KPI: **Ventas en Santo Domingo** |
| `=CONTAR.SI.CONJUNTO(D2:D13, "Santo Domingo")` | Cuenta **cuántas ventas** ocurrieron en `"Santo Domingo"`. | KPI: **Pedidos en Santo Domingo** |

*(Nota: si tu Excel usa punto y coma, reemplaza `,` por `;`, por ejemplo `=SI(J2>=100; "Alta"; "Normal")`).*

---

## 🎯 Reto Práctico 01.2 (en tu archivo `01_excel/datashop_practica.xlsx`)

Abre `01_excel/datashop_practica.xlsx` en la hoja **`ventas_datashop`** y haz estos 3 pasos:

### Paso 1 — Crear 2 columnas nuevas en tu tabla
1. En la celda **`J1`**, escribe `total_venta` y presiona Enter *(verás que la tabla azul se expande sola)*.
2. En **`J2`**, escribe:
   ```excel
   =G2*H2
   ```
   y presiona Enter *(¡magia: Excel llenará las 12 filas automáticamente!)*.
3. En la celda **`K1`**, escribe `nivel_venta` y presiona Enter.
4. En **`K2`**, escribe:
   ```excel
   =SI(J2>=100, "Alta", "Normal")
   ```
   *(o con `;` si tu Excel te lo indica)*.

### Paso 2 — Crear tu mini panel de KPIs (a la derecha, en columnas `M` y `N`)
Escribe las etiquetas en la columna `M` y las fórmulas en la columna `N`:

| Celda `M` (Etiqueta) | Celda `N` (Fórmula a escribir) |
| :--- | :--- |
| `M2`: `Ingresos Totales` | `N2`: `=SUMA(J2:J13)` |
| `M3`: `Ticket Promedio` | `N3`: `=PROMEDIO(J2:J13)` |
| `M4`: `Ventas Santo Domingo` | `N4`: `=SUMAR.SI.CONJUNTO(J2:J13, D2:D13, "Santo Domingo")` |
| `M5`: `Pedidos Santo Domingo` | `N5`: `=CONTAR.SI.CONJUNTO(D2:D13, "Santo Domingo")` |

### Paso 3 — Guardar y reportar tus KPIs
1. Guarda el archivo con **`Ctrl + S`**.
2. Escríbeme aquí los **4 resultados numéricos** que te dieron en `N2`, `N3`, `N4` y `N5` para revisarlos como tu profesor Senior! 🚀
