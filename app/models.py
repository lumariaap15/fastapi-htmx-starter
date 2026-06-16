"""
Modelos de datos: aquí defines cómo se ven tus tablas en la base de datos.

Cada clase = una tabla. Cada atributo Column = una columna.
"""

from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


class Task(Base):
    """Una tarea de la lista de pendientes."""

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    done = Column(Boolean, default=False)
