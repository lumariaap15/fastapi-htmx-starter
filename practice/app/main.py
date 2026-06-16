# practice/app/main.py
# Fase 1 — "Hola Mundo" con FastAPI
#
# Objetivo: crear UN servidor web con UNA ruta (/) que devuelva texto.

from fastapi import FastAPI

# 'app' es tu aplicación: el objeto que representa al servidor entero.
# FastAPI lo usa para registrar rutas y para generar /docs automáticamente.
app = FastAPI()


# TODO 1: Escribe el DECORADOR que conecta la ruta "/" (método GET)
#         con la función de abajo.
#         Pista: empieza con @app. y usa el método get.
#
# <-- tu decorador aquí

# TODO 2: Haz que esta función DEVUELVA un texto de saludo.
#         Pista: usa 'return' con un string entre comillas.
def home():
    pass  # <-- reemplaza esto por tu 'return'
