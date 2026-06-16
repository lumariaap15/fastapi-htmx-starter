# 🥝 FastAPI + HTMX Starter — Tu primer proyecto fullstack

Una app de lista de tareas (CRUD completo) construida con
**FastAPI + HTMX + Jinja2 + PostgreSQL**. Pensada para **aprender**
desarrollo fullstack con Python, apoyándote en IA como tutor.

> **Empieza aquí:**
> 1. Lee este README completo (5 min).
> 2. Sigue [`SETUP.md`](./SETUP.md) para instalar y correr la app.
> 3. Abre [`PROJECT_PLAN.md`](./PROJECT_PLAN.md) y empieza la Fase 0.

---

## 🤔 ¿Qué es cada cosa? (el stack en 30 segundos)

| Pieza | Qué hace | Analogía |
|---|---|---|
| **FastAPI** | El backend: recibe peticiones y responde | El mesero que toma tu orden |
| **PostgreSQL** | La base de datos: guarda la información | La despensa donde está todo |
| **SQLAlchemy** | Traduce entre Python y la base de datos | El traductor mesero↔despensa |
| **Jinja2** | Arma las páginas HTML en el servidor | La cocina que emplata el pedido |
| **HTMX** | Hace la página dinámica sin escribir JavaScript | El timbre que avisa "ya está listo" |

El **flujo completo:** el navegador pide algo → FastAPI recibe → consulta
Postgres con SQLAlchemy → Jinja2 arma el HTML → HTMX lo inserta en la página
sin recargar.

---

## 📂 Estructura del proyecto

```
fastapi-htmx-starter/
├── app/
│   ├── main.py              # Las rutas (endpoints) de la app
│   ├── database.py          # Conexión a PostgreSQL
│   ├── models.py            # La tabla "tasks"
│   ├── templates/           # HTML con Jinja2
│   │   ├── base.html
│   │   ├── index.html
│   │   └── partials/
│   │       └── task_list.html
│   └── static/
│       └── styles.css
├── docker-compose.yml       # Levanta Postgres
├── requirements.txt         # Dependencias de Python
├── .coderabbit.yaml         # Config del code review con IA
├── SETUP.md                 # 👉 Guía de instalación
└── PROJECT_PLAN.md          # 👉 Tu plan de aprendizaje por fases
```

---

## 🤖 Code review automático con CodeRabbit (gratis)

Cuando subas tu código a GitHub y abras un **Pull Request**, puedes tener
una IA que revise tu código y te enseñe a mejorarlo:

1. Haz tu repo **público** en GitHub.
2. Entra a [coderabbit.ai](https://www.coderabbit.ai/) y conéctalo con GitHub
   (es **gratis e ilimitado para repos públicos**, sin tarjeta).
3. Abre un Pull Request → CodeRabbit comentará tu código línea por línea.

Ya dejamos configurado `.coderabbit.yaml` en modo didáctico y en español,
para que te explique el *porqué* de cada sugerencia.

---

## 🐍 Antes de empezar: refresca Python

Si hace tiempo no tocas Python, dale una pasada rápida a lo esencial que
este proyecto usa (variables, listas, diccionarios, funciones, bucles,
clases básicas). Recursos recomendados:

- **[Python para principiantes — Microsoft Learn](https://learn.microsoft.com/es-es/training/paths/beginner-python/)**
  (gratis, en español, interactivo)
- **[learnpython.org](https://www.learnpython.org/)** — ejercicios cortos en el navegador.
- **[Exercism — Python track](https://exercism.org/tracks/python)** — práctica con feedback.

No necesitas algoritmos avanzados para este proyecto. Con lo básico basta.

---

## 📚 Para profundizar (sin abrumarte — uno a la vez)

Cuando termines el proyecto y quieras ir más allá:

- **FastAPI** — la [documentación oficial](https://fastapi.tiangolo.com/es/) es excelente y tiene tutorial paso a paso.
- **HTMX** — [htmx.org](https://htmx.org/docs/) y el libro gratuito [Hypermedia Systems](https://hypermedia.systems/).
- **SQL/Postgres** — [SQLBolt](https://sqlbolt.com/) para aprender SQL jugando.
- **Migraciones de BD** — busca "Alembic" cuando tu modelo crezca.
- **Siguiente paso de carrera** — el mercado pide **React/Next.js**. HTMX
  fue tu andamiaje para entender la web; React es el paso que sigue para
  empleabilidad. [react.dev](https://react.dev/) tiene un tutorial oficial.
- **Despliegue gratis** — [Render](https://render.com/) o [Railway](https://railway.app/).

---

## 💡 La filosofía de este repo

Este código está **terminado a propósito**, para que tengas una solución
de referencia. Pero el objetivo **no** es leerlo y ya: es **reconstruirlo
tú mismo** siguiendo el `PROJECT_PLAN.md`, usando la IA como tutor que te
explica, no como autocompletado que piensa por ti.

Construye. Rómpelo. Arréglalo. Pregunta *por qué*. Eso es aprender a programar.
