"""
Punto de entrada de la aplicación FastAPI.

Esta app es una lista de tareas (Tasks) que demuestra el patrón
FastAPI + HTMX + Jinja2 + Postgres sin necesidad de escribir JavaScript.

Lee este archivo de arriba hacia abajo: cada sección está comentada
para que entiendas qué hace y por qué.
"""

from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app import models
from app.database import engine, get_db

# Crea las tablas en la base de datos si no existen todavía.
# (En proyectos grandes esto se hace con migraciones, ej. Alembic.
#  Para aprender, crear las tablas al arrancar es suficiente.)
models.Base.metadata.create_all(bind=engine)

# Instancia principal de la aplicación.
app = FastAPI(title="FastAPI + HTMX Starter")

# Sirve archivos estáticos (CSS, imágenes) desde la carpeta app/static.
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Configura el motor de plantillas: Jinja2 renderiza HTML en el servidor.
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
def index(request: Request, db: Session = Depends(get_db)):
    """Página principal: muestra la lista completa de tareas."""
    tasks = db.query(models.Task).order_by(models.Task.id).all()
    return templates.TemplateResponse(
        request, "index.html", {"tasks": tasks}
    )


@app.post("/tasks", response_class=HTMLResponse)
def create_task(
    request: Request,
    title: str = Form(...),
    db: Session = Depends(get_db),
):
    """
    Crea una tarea nueva.

    HTMX envía el formulario aquí y este endpoint devuelve SOLO el
    fragmento HTML de la lista actualizada (no la página completa).
    Eso es lo que hace que la UI se sienta dinámica sin JavaScript.
    """
    task = models.Task(title=title, done=False)
    db.add(task)
    db.commit()
    tasks = db.query(models.Task).order_by(models.Task.id).all()
    return templates.TemplateResponse(
        request, "partials/task_list.html", {"tasks": tasks}
    )


@app.post("/tasks/{task_id}/toggle", response_class=HTMLResponse)
def toggle_task(
    request: Request,
    task_id: int,
    db: Session = Depends(get_db),
):
    """Marca/desmarca una tarea como completada."""
    task = db.query(models.Task).get(task_id)
    if task:
        task.done = not task.done
        db.commit()
    tasks = db.query(models.Task).order_by(models.Task.id).all()
    return templates.TemplateResponse(
        request, "partials/task_list.html", {"tasks": tasks}
    )


@app.delete("/tasks/{task_id}", response_class=HTMLResponse)
def delete_task(
    request: Request,
    task_id: int,
    db: Session = Depends(get_db),
):
    """Elimina una tarea y devuelve la lista actualizada."""
    task = db.query(models.Task).get(task_id)
    if task:
        db.delete(task)
        db.commit()
    tasks = db.query(models.Task).order_by(models.Task.id).all()
    return templates.TemplateResponse(
        request, "partials/task_list.html", {"tasks": tasks}
    )
