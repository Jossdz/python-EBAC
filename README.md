# Tareas API — POC con FastAPI

Aplicación de ejemplo para el webinar **"Cómo funciona una app web explicado con Python"**. Demuestra los conceptos básicos de una API REST con FastAPI: base de datos, validación de datos y un frontend sencillo.

---

## Requisitos

- Python 3.9 o superior
- Conexión a internet (el frontend carga Arrow.js desde CDN)

---

## Instalación y arranque

```bash
# 1. Instalar dependencias
pip3 install -r requirements.txt

# 2. Iniciar el servidor
uvicorn main:app --reload o python3 -m uvicorn main:app --reload
```

Abre tu navegador en **http://localhost:8000**

La documentación interactiva de la API está en **http://localhost:8000/docs**

---

## Estructura del proyecto

```
python-ebac/
├── main.py              # Punto de entrada — arranca la app y conecta todo
├── database.py          # Conexión a SQLite y manejo de sesiones
├── models.py            # Estructura de la tabla en la base de datos
├── schemas.py           # Forma de los datos que entran y salen de la API
├── crud.py              # Operaciones sobre la base de datos (crear, leer, etc.)
├── routers/
│   └── tasks.py         # Endpoints HTTP de la API (/tasks)
├── static/
│   ├── index.html       # Interfaz web (frontend)
│   └── style.css        # Estilos
├── requirements.txt     # Dependencias de Python
└── tasks.db             # Base de datos SQLite (se crea al arrancar)
```

---

## Orden de lectura recomendado

Si es tu primera vez con FastAPI, lee los archivos en este orden:

1. **`database.py`** — cómo Python se conecta a una base de datos
2. **`models.py`** — cómo se define una tabla con código Python
3. **`schemas.py`** — cómo se validan los datos que llegan y salen de la API
4. **`crud.py`** — las operaciones básicas: crear, leer, actualizar y eliminar
5. **`routers/tasks.py`** — cómo se convierten esas operaciones en endpoints HTTP
6. **`main.py`** — cómo se ensambla todo en una sola aplicación
7. **`static/index.html`** — cómo el frontend consume la API desde el navegador

---

## Endpoints de la API

| Método   | Ruta             | Acción                  |
|----------|------------------|-------------------------|
| `POST`   | `/tasks`         | Crear una tarea         |
| `GET`    | `/tasks`         | Listar todas las tareas |
| `GET`    | `/tasks/{id}`    | Obtener una tarea       |
| `PUT`    | `/tasks/{id}`    | Actualizar una tarea    |
| `DELETE` | `/tasks/{id}`    | Eliminar una tarea      |

---

## Stack utilizado

| Herramienta     | Para qué sirve                                      |
|-----------------|-----------------------------------------------------|
| **FastAPI**     | Framework web para construir la API                 |
| **SQLAlchemy**  | ORM para interactuar con la base de datos en Python |
| **SQLite**      | Base de datos embebida (no requiere instalación)    |
| **Pydantic**    | Validación y serialización de datos                 |
| **Arrow.js**    | Reactividad en el frontend sin paso de compilación  |
| **Uvicorn**     | Servidor web para correr FastAPI                    |
