"""
Configuración de la conexión a la base de datos PostgreSQL.

Usamos SQLAlchemy, que es la librería estándar de Python para hablar
con bases de datos relacionales sin escribir SQL a mano.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# La URL de conexión se lee de una variable de entorno.
# Así NUNCA pones contraseñas en el código (regla de oro).
# El valor por defecto apunta al Postgres del docker-compose.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/appdb",
)

# El "engine" es el motor que gestiona la conexión real.
engine = create_engine(DATABASE_URL)

# Cada request usará su propia sesión (transacción) de base de datos.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Clase base de la que heredan todos nuestros modelos (tablas).
Base = declarative_base()


def get_db():
    """
    Dependencia de FastAPI: abre una sesión de BD por request
    y la cierra al terminar, pase lo que pase.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
