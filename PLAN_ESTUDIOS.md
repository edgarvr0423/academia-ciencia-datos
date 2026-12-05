# 📚 Plan de Estudios Detallado (De Nivel 0 a Profesional)

Este temario está ordenado **de lo más fácil e intuitivo a lo más avanzado**, para que cada tema nuevo se apoye en lo que ya entendiste antes.

> **Regla de oro del curso:** Al terminar cada módulo harás un **Proyecto Práctico Propio** (revisado por tu profesor Senior) antes de pasar al siguiente lenguaje o herramienta.

---

## ¿Por qué este orden es el más fácil de entender desde Nivel 0?

```mermaid
flowchart TD
    M0["00. VS Code y Git\n(Aprender a usar tu escritorio y guardar tu trabajo)"]
    M1["01. Excel\n(Ver datos con tus ojos: filas, columnas y fórmulas)"]
    M2["02. SQL\n(Lo mismo que Excel, pero para millones de filas en bases de datos)"]
    M3["03. Python\n(Automatizar todo y crear programas propios)"]
    M4["04. Ciencia de Datos y ML\n(Usar Python + estadística para predecir el futuro)"]
    M5["05. Tableau\n(Contar historias visuales con dashboards profesionales)"]
    M6["06. AWS Cloud\n(Subir tus datos y programas a servidores en la nube)"]
    M7["07. Agentes de IA\n(Construir asistentes inteligentes que usan tus datos y código)"]
    M8["08. Proyecto Final End-to-End\n(Unir TODO en un caso real para tu portafolio)"]

    M0 --> M1 --> M2 --> M3 --> M4 --> M5 --> M6 --> M7 --> M8
```

---

## Módulo 00: VS Code, Terminal y Git/GitHub (Tu Taller)
- [x] **00.1** Entorno en VS Code: carpetas, archivos, terminal integrada y vista de diagramas.
- [ ] **00.2** ¿Qué es Git? El ciclo `Editar -> git add -> git commit -> git push`.
- [ ] **00.3** Comandos diarios: `git status`, `git log`, `git pull` y cómo deshacer errores sin pánico.
- [ ] **00.4** Ramas (`branch`) y fusiones (`merge`): cómo trabajan los equipos reales.
- [ ] 🏆 **PROYECTO 00:** Crear tu primera nota de aprendizaje, trabajarla en una rama, fusionarla a `main` y subirla a GitHub.

## Módulo 01: Excel para Análisis de Datos (Ver y Pensar en Datos)
- [ ] **01.1** Pensar en tablas: filas (registros), columnas (variables) y tipos de datos (texto, número, fecha).
- [ ] **01.2** Fórmulas esenciales de negocio: `SUMA`, `PROMEDIO`, `SI`, `SUMAR.SI.CONJUNTO`, `CONTAR.SI.CONJUNTO`.
- [ ] **01.3** Cruzar tablas con `BUSCARX (XLOOKUP)` y manejar errores con `SI.ERROR`.
- [ ] **01.4** Limpieza de datos: quitar duplicados, separar textos y arreglar fechas.
- [ ] **01.5** Tablas Dinámicas, gráficos básicos y Power Query (limpieza automática).
- [ ] 🏆 **PROYECTO 01 (Excel):** Construir un **Reporte Gerencial de Ventas de DataShop** con KPIs (ingresos, ticket promedio, mejor ciudad y mejor categoría) usando fórmulas y Tablas Dinámicas.

## Módulo 02: SQL (El Lenguaje de las Bases de Datos)
- [ ] **02.1** ¿Qué es una base de datos relacional? Tablas, llave primaria (PK) y llave foránea (FK).
- [ ] **02.2** Tus primeras consultas: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`.
- [ ] **02.3** Resumir datos: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY` y `HAVING`.
- [ ] **02.4** Cruzar tablas (`JOIN`): `INNER JOIN` y `LEFT JOIN` (con diagramas paso a paso).
- [ ] **02.5** SQL Intermedio: `CASE WHEN`, subconsultas y `CTEs (WITH)`.
- [ ] **02.6** Funciones de Ventana (`WINDOW FUNCTIONS`): `ROW_NUMBER()`, `RANK()`, `LAG()`, acumulados.
- [ ] 🏆 **PROYECTO 02 (SQL):** Responder **10 preguntas reales de negocio** sobre una base de datos multi-tabla de e-commerce (clientes, pedidos, productos y pagos) con scripts SQL comentados.

## Módulo 03: Python para Ciencia de Datos (Programar desde Cero)
- [ ] **03.1** Variables, tipos de datos (`int`, `float`, `str`, `bool`), `print()` e `input()`.
- [ ] **03.2** Decisiones (`if`, `elif`, `else`) y repeticiones (`for`, `while`).
- [ ] **03.3** Colecciones de datos: listas (`list`), diccionarios (`dict`), tuplas (`tuple`) y conjuntos (`set`).
- [ ] **03.4** Funciones limpias, lectura de archivos y manejo de errores (`try/except`).
- [ ] **03.5** NumPy: arreglos numéricos rápidos.
- [ ] **03.6** Pandas: DataFrames, cargar CSV/Excel, filtrar, limpiar nulos, `groupby` y `merge`.
- [ ] **03.7** Visualización con Matplotlib y Seaborn.
- [ ] 🏆 **PROYECTO 03 (Python):** Crear un **Sistema Automático de Limpieza y Reporte de Ventas** en Python + Pandas que tome datos sucios, los limpie, calcule KPIs y genere gráficas guardadas automáticamente.

## Módulo 04: Estadística y Ciencia de Datos (Machine Learning)
- [ ] **04.1** Estadística descriptiva intuitiva: media, mediana, moda, desviación estándar y outliers.
- [ ] **04.2** Probabilidad, distribuciones, correlación vs. causalidad y Pruebas A/B.
- [ ] **04.3** Cómo aprende una máquina: datos de entrenamiento vs. prueba (`train_test_split`) y Overfitting.
- [ ] **04.4** Regresión: predecir números (ventas o precios) con Scikit-Learn.
- [ ] **04.5** Clasificación: predecir categorías (ej. qué clientes van a cancelar) y métricas (Precision, Recall, F1).
- [ ] **04.6** Clustering (K-Means): agrupar clientes automáticamente según su comportamiento.
- [ ] 🏆 **PROYECTO 04 (Ciencia de Datos):** Entrenar, evaluar y explicar un **Modelo Predictivo de Negocio** (desde la exploración de datos hasta las predicciones finales en Python).

## Módulo 05: Tableau y Storytelling con Datos (BI)
- [ ] **05.1** Conectar fuentes de datos, Dimensiones vs. Medidas, Continuo vs. Discreto.
- [ ] **05.2** Elegir el gráfico correcto (barras, líneas, dispersión, mapas, tablas de calor).
- [ ] **05.3** Campos calculados, parámetros y filtros interactivos.
- [ ] **05.4** Diseño de Dashboards ejecutivos y Storytelling (cómo presentar a un jefe).
- [ ] 🏆 **PROYECTO 05 (Tableau):** Diseñar un **Dashboard Ejecutivo Interactivo de DataShop** con filtros por fecha/ciudad/categoría y publicar el caso documentado en GitHub.

## Módulo 06: AWS (Nube para Datos e IA)
- [ ] **06.1** Fundamentos de la nube, regiones, seguridad con IAM y alertas de costo (Free Tier).
- [ ] **06.2** Amazon S3: construir un Data Lake (capas Bronze, Silver, Gold).
- [ ] **06.3** Bases de datos y consultas en la nube: Amazon RDS y Amazon Athena (SQL sobre S3).
- [ ] **06.4** Automatización sin servidores: AWS Lambda e introducción a AWS Glue (ETL).
- [ ] **06.5** Panorama de Machine Learning e IA en AWS (SageMaker y Bedrock).
- [ ] 🏆 **PROYECTO 06 (AWS):** Subir datasets a un **Data Lake en S3**, procesarlos y consultarlos con **SQL en Athena**, documentando la arquitectura en un diagrama.

## Módulo 07: Agentes de IA y LLMs
- [ ] **07.1** Cómo funciona un LLM por dentro (tokens, contexto, temperatura, formato JSON).
- [ ] **07.2** Conectar Python a un LLM con APIs de forma segura (`.env`).
- [ ] **07.3** RAG: hacer que una IA lea tus documentos y responda sin inventar datos.
- [ ] **07.4** Arquitectura de un Agente de IA: Pensar -> Elegir Herramienta -> Ejecutar -> Responder.
- [ ] **07.5** Function Calling / Tool Use con Python y SQL.
- [ ] 🏆 **PROYECTO 07 (Agentes de IA):** Construir tu propio **Agente Analista de Datos en Python** al que le preguntas en español (*"¿Cuál fue el producto más vendido en Santiago?"*), consulta tu base SQL automáticamente y te devuelve la respuesta explicada.

## Módulo 08: Proyecto Final Integrador de Portafolio
- [ ] **08.1** Plantear un problema real de negocio y definir KPIs.
- [ ] **08.2** Pipeline completo: Datos crudos -> SQL -> Python + ML -> Tableau -> AWS -> Agente de IA.
- [ ] **08.3** Documentación profesional con diagramas en GitHub.
- [ ] **08.4** Simulacro de entrevista técnica explicando tu proyecto.
- [ ] 🏆 **PROYECTO FINAL:** Repositorio estrella de portafolio listo para postular a empleos.
