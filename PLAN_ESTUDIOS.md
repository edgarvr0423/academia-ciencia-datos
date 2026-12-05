# 📚 Plan de Estudios Detallado (Roadmap Senior)

Este es el temario completo diseñado para prepararte para roles de **Data Analyst**, **Data Scientist**, **Analytics Engineer** y **AI Engineer Junior/Mid**.

Iremos marcando cada casilla `[x]` conforme domines y entiendas el tema con práctica real.

---

## Módulo 00: VS Code, Terminal y Git/GitHub (Base Profesional)
- [ ] **00.1** Entorno en VS Code: explorador, terminal integrada, extensiones y vista previa de diagramas.
- [ ] **00.2** ¿Qué es Git y por qué ninguna empresa trabaja sin él? (Working Directory -> Staging -> Commit -> Push).
- [ ] **00.3** Comandos diarios: `git status`, `git add`, `git commit`, `git push`, `git pull`.
- [ ] **00.4** Ramas (`branch`), fusiones (`merge`) y Pull Requests como en equipo real.

## Módulo 01: Excel para Análisis de Datos
- [ ] **01.1** Pensar en tablas: filas (registros), columnas (variables) y tipos de datos.
- [ ] **01.2** Fórmulas esenciales de negocio: `SI`, `SUMAR.SI.CONJUNTO`, `CONTAR.SI.CONJUNTO`, `BUSCARX (XLOOKUP)`.
- [ ] **01.3** Limpieza de datos: texto, fechas, duplicados y errores (`SI.ERROR`).
- [ ] **01.4** Tablas Dinámicas, segmentadores y KPIs ejecutivos.
- [ ] **01.5** Introducción a Power Query (automatizar limpieza sin repetir clics).

## Módulo 02: SQL (El Corazón de los Datos)
- [ ] **02.1** ¿Qué es una base de datos relacional? Tablas, llaves primarias (PK) y foráneas (FK).
- [ ] **02.2** Consultas base: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`.
- [ ] **02.3** Agregaciones: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY` y `HAVING`.
- [ ] **02.4** Cruce de tablas (`JOIN`): `INNER`, `LEFT`, `RIGHT` (con diagramas de conjuntos).
- [ ] **02.5** SQL Intermedio/Avanzado para entrevistas: `CASE WHEN`, subconsultas y `CTEs (WITH)`.
- [ ] **02.6** Funciones de Ventana (`WINDOW FUNCTIONS`): `ROW_NUMBER()`, `RANK()`, `LAG()`, `LEAD()`, acumulados.

## Módulo 03: Python para Ciencia de Datos
- [ ] **03.1** Variables, tipos de datos, entrada/salida y lógica básica.
- [ ] **03.2** Condicionales (`if/elif/else`) y bucles (`for`, `while`).
- [ ] **03.3** Estructuras de datos: listas, diccionarios, tuplas y conjuntos (`set`).
- [ ] **03.4** Funciones limpias, módulos y manejo de errores (`try/except`).
- [ ] **03.5** NumPy: arreglos y cálculo vectorizado rápido.
- [ ] **03.6** Pandas: DataFrames, lectura de CSV/Excel, filtros, `groupby`, `merge` y limpieza de nulos.
- [ ] **03.7** Visualización con Matplotlib y Seaborn (elegir el gráfico correcto para cada pregunta).

## Módulo 04: Estadística y Ciencia de Datos (Machine Learning)
- [ ] **04.1** Estadística descriptiva: media, mediana, moda, varianza, desviación estándar, percentiles y outliers.
- [ ] **04.2** Probabilidad, distribuciones, correlación vs. causalidad y Pruebas A/B.
- [ ] **04.3** ¿Cómo aprende una máquina? Train/Test Split, Overfitting y Underfitting.
- [ ] **04.4** Regresión (predecir números: ej. ventas o precios) con Scikit-Learn.
- [ ] **04.5** Clasificación (predecir categorías: ej. fuga de clientes / fraude) y métricas (Accuracy, Precision, Recall, F1).
- [ ] **04.6** Aprendizaje no supervisado: Clustering (K-Means) para segmentar clientes.

## Módulo 05: Tableau y Storytelling con Datos
- [ ] **05.1** Conexión de datos, dimensiones vs. medidas, continuo vs. discreto.
- [ ] **05.2** Gráficos clave de negocio (barras, líneas, mapas, dispersión, tablas de calor).
- [ ] **05.3** Campos calculados, parámetros y filtros interactivos.
- [ ] **05.4** Diseño de un Dashboard ejecutivo claro (jerarquía visual y storytelling).

## Módulo 06: AWS (Computación en la Nube para Datos)
- [ ] **06.1** ¿Qué es la nube? Regiones, seguridad con IAM y buenas prácticas de costos (Free Tier y alertas).
- [ ] **06.2** Amazon S3: almacenamiento de datos (Data Lake: zonas Bronze, Silver, Gold).
- [ ] **06.3** Consultas y bases de datos: Amazon RDS (SQL administrado) y Amazon Athena (SQL directo sobre S3).
- [ ] **06.4** Automatización serverless: AWS Lambda y conceptos de AWS Glue / ETL.
- [ ] **06.5** Arquitectura moderna de datos y ML en AWS (panorama de SageMaker y Bedrock).

## Módulo 07: Agentes de IA y LLMs
- [ ] **07.1** Cómo funciona un LLM (tokens, contexto, temperatura, salidas estructuradas en JSON).
- [ ] **07.2** Consumir modelos desde Python mediante APIs y buenas prácticas con variables de entorno (`.env`).
- [ ] **07.3** RAG (Retrieval-Augmented Generation): hacer que la IA responda usando tus propios documentos y datos.
- [ ] **07.4** ¿Qué es un Agente de IA? Ciclo Pensar -> Usar Herramienta -> Observar -> Responder (ReAct / Tool Calling).
- [ ] **07.5** Construir tu propio Agente Analista de Datos en Python (consulta SQL + genera análisis + explica hallazgos).

## Módulo 08: Proyecto Integrador de Portafolio
- [ ] **08.1** Definición del problema de negocio y KPIs.
- [ ] **08.2** Ingesta, limpieza y análisis en SQL + Python + modelo predictivo.
- [ ] **08.3** Dashboard en Tableau + arquitectura documentada en AWS + Agente IA consultor.
- [ ] **08.4** Presentación profesional en GitHub lista para entrevistas de trabajo.
