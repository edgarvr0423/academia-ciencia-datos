# 🧰 Módulo 00 — Tu Taller Profesional: VS Code y Git/GitHub

Antes de analizar datos o entrenar modelos de IA, un profesional necesita dominar sus dos herramientas de todos los días:
1. **Visual Studio Code (VS Code):** donde escribes, lees, depuras y ejecutas tu código.
2. **Git y GitHub:** tu máquina del tiempo para no perder trabajo nunca y mostrar tu portafolio a reclutadores.

---

## 1. ¿Cómo funciona Git? (La analogía de las fotos en un álbum)

Imagina que Git es una **cámara fotográfica para tu proyecto**:
- **Working Directory (Tu escritorio):** los archivos que estás editando ahora mismo.
- **Staging Area (`git add`):** eliges exactamente qué archivos van a salir en la foto.
- **Repositorio Local (`git commit`):** tomas la foto y le pones una nota describiendo qué hiciste.
- **GitHub (`git push`):** subes el álbum a la nube para tener respaldo y compartirlo.

```mermaid
flowchart LR
    WD["📝 Working Directory\n(Archivos que editas)"]
    SA["📦 Staging Area\n(Preparados para guardar)"]
    LR["💾 Repositorio Local\n(Historial en tu PC)"]
    GH["☁️ GitHub\n(Respaldo y Portafolio)"]

    WD -->|"git add archivo"| SA
    SA -->|"git commit -m 'mensaje'"| LR
    LR -->|"git push"| GH
    GH -->|"git pull"| WD
```

---

## 2. Los 5 comandos de Git que usarás el 90% de tu carrera

```powershell
# 1. Ver qué archivos cambiaste o creaste (úsalo SIEMPRE, es gratis y seguro)
git status

# 2. Preparar todos los archivos modificados para la "foto"
git add .

# 3. Guardar la "foto" con un mensaje claro y profesional
git commit -m "feat: completar leccion 1 de python"

# 4. Subir tus cambios guardados a GitHub
git push

# 5. Ver el historial de fotos (commits) que has tomado
git log --oneline
```

> **Consejo de Senior:** Nunca pongas mensajes como `"cambios"` o `"final2"`. Describe *qué lograste*, por ejemplo: `"Completar ejercicios de filtros en SQL"`.

---

## 3. Atajos útiles en VS Code (Windows)

| Atajo | Para qué sirve |
| :--- | :--- |
| `` Ctrl + ` `` (o `Ctrl + Ñ`) | Abrir / cerrar la terminal integrada |
| `Ctrl + Shift + V` | Ver un archivo `.md` bonito con sus diagramas Mermaid |
| `Ctrl + P` | Buscar y abrir cualquier archivo rápido por nombre |
| `Ctrl + S` | Guardar el archivo actual |

---

## ✅ Reto Práctico del Módulo 00

1. Abre esta carpeta en VS Code (`academia-ciencia-datos`).
2. Abre la terminal integrada de VS Code y escribe:
   ```powershell
   git status
   ```
3. Abre este mismo archivo con `Ctrl + Shift + V` para comprobar que puedes ver el diagrama de flujo de Git.
4. Avísame cuando lo hayas probado y pasamos a elegir si empezamos de lleno con **Módulo 01 (Excel)**, **Módulo 02 (SQL)** o **Módulo 03 (Python)** (¡aunque ya tienes un primer script listo en `03_python/` para probar!).
