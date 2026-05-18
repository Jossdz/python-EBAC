# main.py — punto de entrada de la aplicación
# Crea la app FastAPI, conecta la BD, monta archivos estáticos y registra las rutas

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from database import Base, engine
from routers import tasks

# Crea todas las tablas definidas en models.py si aún no existen.
# Se ejecuta una vez al iniciar — no se necesita herramienta de migraciones para un POC.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tasks API", version="1.0.0")

# Sirve todo lo que está en /static bajo la ruta URL /static.
# El HTML/JS del frontend vive aquí.
app.mount("/static", StaticFiles(directory="static"), name="static")

# Registra el router de tasks — todas sus rutas empiezan con /tasks
app.include_router(tasks.router)


# Ruta raíz: devuelve la página HTML para que el navegador cargue el frontend
@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse("static/index.html")
