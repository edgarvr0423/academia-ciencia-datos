# 🎓 Academia de Ciencia de Datos, IA y Cloud (De Cero a Profesional)

¡Bienvenido a tu espacio de entrenamiento práctico! Este repositorio es tu **cuaderno de trabajo, laboratorio de código y portafolio profesional** en Visual Studio Code.

Aquí aprenderás **paso a paso**, entendiendo el *porqué* de cada concepto, con ejemplos claros, diagramas visuales y código 100% comentado.

---

## 🗺️ Mapa Visual de tu Ruta de Aprendizaje

```mermaid
flowchart TD
    M0["Módulo 00: VS Code y Git/GitHub\n(Tu taller y portafolio)"]
    M1["Módulo 01: Excel Profesional\n(Lógica de tablas, fórmulas y KPIs)"]
    M2["Módulo 02: SQL\n(Consultar y cruzar bases de datos)"]
    M3["Módulo 03: Python para Datos\n(Programación, Pandas y gráficas)"]
    M4["Módulo 04: Ciencia de Datos y ML\n(Estadística y modelos predictivos)"]
    M5["Módulo 05: Tableau\n(Dashboards y Storytelling)"]
    M6["Módulo 06: AWS Cloud\n(Datos en la nube a escala real)"]
    M7["Módulo 07: Agentes de IA\n(LLMs, herramientas y automatización)"]
    M8["Módulo 08: Proyecto Final End-to-End\n(Caso real listo para entrevistas)"]

    M0 --> M1 --> M2 --> M3
    M3 --> M4
    M3 --> M5
    M4 --> M6
    M5 --> M6
    M6 --> M7 --> M8
```

---

## 🧠 ¿Cómo se conectan todas estas tecnologías en un trabajo real?

En una empresa, estas herramientas **no viven separadas**; forman una cadena de valor llamada **Pipeline de Datos**:

```mermaid
flowchart LR
    A["📂 Datos Crudos\n(Excel, CSV, Apps)"] -->|Guardar en la nube| B["☁️ AWS S3 / RDS"]
    B -->|Consultar y filtrar| C["🗄️ SQL"]
    C -->|Limpiar y modelar| D["🐍 Python + ML"]
    D -->|Visualizar decisiones| E["📊 Tableau"]
    D -->|Asistir y automatizar| F["🤖 Agentes de IA"]
    G["🔧 Git + GitHub"] -.->|Controla versiones de todo el código| C
    G -.-> D
    G -.-> F
```

---

## 📁 Estructura de Carpetas del Proyecto

| Carpeta | Qué contiene | Estado |
| :--- | :--- | :--- |
| `00_herramientas_git_vscode/` | Cómo usar VS Code, terminal, Git y GitHub sin miedo | 🟢 Listo para empezar |
| `01_excel/` | Fórmulas, tablas dinámicas, limpieza y análisis de negocio | ⏳ Próximamente |
| `02_sql/` | Consultas, JOINs, CTEs, Window Functions y ejercicios con SQLite | ⏳ Próximamente |
| `03_python/` | Python desde cero hasta Pandas, NumPy y visualización | 🟢 Lección 01 lista |
| `04_ciencia_datos_ml/` | Estadística práctica, probabilidad y Machine Learning | ⏳ Próximamente |
| `05_tableau/` | Diseño de dashboards, KPIs y storytelling visual | ⏳ Próximamente |
| `06_aws/` | Fundamentos de nube, S3, Athena, Lambda y arquitectura de datos | ⏳ Próximamente |
| `07_agentes_ia/` | LLMs, Prompts estructurados, Tools, RAG y Agentes autónomos | ⏳ Próximamente |
| `08_proyecto_final/` | Proyecto integrador para tu portafolio laboral | ⏳ Próximamente |
| `datos/` | Datasets limpios y realistas (`DataShop`) usados en las prácticas | 🟢 Dataset inicial listo |

---

## 🛠️ Cómo trabajar cada lección en VS Code

1. Abre esta carpeta (`C:\Users\Edgar\Documents\academia-ciencia-datos`) en **Visual Studio Code**.
2. Instala las extensiones recomendadas (VS Code te preguntará automáticamente usando `.vscode/extensions.json`), especialmente **Markdown Preview Mermaid Support** para ver todos los diagramas en vivo (`Ctrl + Shift + V`).
3. En cada lección seguirás el ciclo de aprendizaje profesional:
   - **1. Entender el concepto** (teoría simple + analogía de la vida real + diagrama).
   - **2. Leer y ejecutar el ejemplo** (código explicado línea por línea).
   - **3. Resolver el reto práctico** (tú escribes el código y yo lo reviso como Senior).
   - **4. Subir tu progreso a GitHub** (`git add`, `git commit`, `git push`).

---

## 📋 Seguimiento de Progreso

Consulta el plan detallado tema por tema en [PLAN_ESTUDIOS.md](./PLAN_ESTUDIOS.md).
