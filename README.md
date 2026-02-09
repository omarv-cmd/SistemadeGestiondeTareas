# TODO Manager - Sistema de Gestión de Tareas

[![Licencia](https://img.shields.io/badge/Licencia-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python)](https://www.python.org/)
[![Estado](https://img.shields.io/badge/Estado-Listo%20para%20entrega-brightgreen)](#)

> Sistema CLI minimalista para gestionar tareas diarias con persistencia automática en JSON.

---

# Repositorio

- **GitHub**: https://github.com/OmarFVD/TodoManager
- **Clonar**: 
  ```bash
  git clone https://github.com/OmarFVD/TodoManager.git


\# Características



\- ✅ Agregar tareas con título

\- ✅ Listar todas las tareas (con estado visual: ✅/⏳)

\- ✅ Marcar tareas como completadas

\- ✅ Eliminar tareas

\- ✅ Persistencia automática en `tareas.json`

\- ✅ Manejo robusto de errores

\- ✅ Sin dependencias externas (solo biblioteca estándar de Python)



\# Inicio rápido



\# Requisitos previos

\- Python 3.7 o superior

\- Sistema operativo: Windows, macOS o Linux



\# Instalación



```bash

\# 1. Clonar/crear el proyecto

git clone https://github.com/OmarFVD/TodoManager.git

cd TodoManager



\# 2. Crear entorno virtual (recomendado)

python -m venv venv



\# 3. Activar entorno virtual

\# Windows (PowerShell):

.\\venv\\Scripts\\Activate.ps1



\# 4. Instalar dependencias (ninguna en este caso)

pip install -r requirements.txt

Uso del programa
=== TODO Manager ===
1. Agregar Tarea
2. Listar Tareas
3. Completar tarea
4. Eliminar tarea
5. Salir

Selecciona una opcion: 1
Ingresa el título de la tarea: Comprar leche
✅ Tarea agregada exitosamente.

Selecciona una opcion: 2

 Lista de tareas:
1. ⏳ Comprar leche
2. ⏳ Estudiar Python

Selecciona una opcion: 3
Ingresa el número de la tarea a completar: 1
✅ Tarea marcada como completada.

Selecciona una opcion: 5
 ¡Hasta luego!
