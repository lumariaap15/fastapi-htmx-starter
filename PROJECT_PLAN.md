
# 🗺️ PROJECT_PLAN.md — Tu mapa para construir esta app con ayuda de IA

Este archivo es el corazón de tu aprendizaje. La idea es simple:

> **Tú no copias y pegas código. Tú construyes la app fase por fase,
> y usas a Claude como un tutor que te guía, no como una máquina que
> hace el trabajo por ti.**

El repo que descargaste ya tiene la app **terminada y funcionando**.
Sirve como "solución de referencia": puedes correrla, romperla, y mirar
cómo está hecha. Pero el verdadero aprendizaje es **reconstruirla tú**,
una fase a la vez.

---

## 🧠 Cómo trabajar cada fase con Claude (léelo una vez, bien)

Para **cada fase** de abajo, abre Claude y escribe algo como esto:

> *"Estoy aprendiendo desarrollo fullstack. Quiero implementar la **Fase X**
> de mi PROJECT_PLAN.md (te pego el texto de la fase). Actúa como tutor en
> **modo aprendizaje**: no me des el código completo de golpe. Primero
> explícame el concepto, después pídeme que prediga qué debería pasar,
> luego guíame para escribirlo yo con TODOs, y al final hazme una o dos
> preguntas para verificar que entendí. Si me trabo, dame pistas antes que
> soluciones."*

Este patrón se llama **PRIMM** (Predict, Run, Investigate, Modify, Make)
y es la forma probada de aprender programando, no solo de copiar.

**Regla de oro:** si en algún momento Claude te da código y tú no sabrías
explicar qué hace cada línea, **detente y pregúntale**. Entender > avanzar.

---

## 📋 Las Fases

Cada fase es una **unidad conceptual pequeña**. No pases a la siguiente
hasta que la actual corra y la entiendas.

### Fase 0 — Preparar el entorno
**Concepto:** entornos virtuales, dependencias, variables de entorno, Docker.
- [ ] Instalar Python, Docker y un editor (ver `SETUP.md`)
- [ ] Levantar Postgres con `docker compose up -d`
- [ ] Crear un entorno virtual e instalar dependencias
- [ ] Correr la app y ver la lista de tareas en el navegador
- **Verifica que entendiste:** ¿qué es un entorno virtual y por qué no
  instalamos las librerías "a lo global"?

### Fase 1 — "Hola Mundo" con FastAPI
**Concepto:** qué es un servidor web, qué es una ruta (endpoint), request/response.
- [ ] Crear `app/main.py` con UNA ruta `/` que devuelva texto
- [ ] Correr `uvicorn app.main:app --reload` y verla en el navegador
- [ ] Abrir `/docs` y descubrir la documentación automática de FastAPI
- **Verifica:** cuando escribes una URL en el navegador, ¿qué viaja al
  servidor y qué vuelve? Dibújalo.

### Fase 2 — Renderizar HTML con Jinja2
**Concepto:** plantillas, separar lógica de presentación, server-side rendering.
- [ ] Configurar `Jinja2Templates`
- [ ] Crear `base.html` e `index.html`
- [ ] Hacer que `/` devuelva una página HTML real en vez de texto
- **Verifica:** ¿por qué el HTML se arma en el servidor y no en el navegador?

### Fase 3 — Conectar PostgreSQL con SQLAlchemy
**Concepto:** bases de datos relacionales, ORM, modelos, sesiones.
- [ ] Crear `app/database.py` (engine + sesión + `get_db`)
- [ ] Crear `app/models.py` con el modelo `Task`
- [ ] Crear las tablas y confirmar que existen en Postgres
- **Verifica:** ¿qué es un ORM y qué problema te ahorra frente a escribir SQL?

### Fase 4 — Leer datos: mostrar la lista de tareas
**Concepto:** consultar la BD, pasar datos del backend a la plantilla, bucles en Jinja.
- [ ] En `/`, consultar todas las tareas y pasarlas a la plantilla
- [ ] Recorrerlas con un `{% for %}` en el HTML
- [ ] Crear el parcial `partials/task_list.html`
- **Verifica:** traza el camino de un dato desde Postgres hasta la pantalla.

### Fase 5 — Crear datos: tu primer formulario con HTMX
**Concepto:** métodos HTTP (GET vs POST), formularios, qué hace HTMX por ti.
- [ ] Crear el endpoint `POST /tasks`
- [ ] Agregar el `<form>` con atributos `hx-post`, `hx-target`, `hx-swap`
- [ ] Lograr que la tarea aparezca SIN recargar la página
- **Verifica:** ¿qué devuelve el servidor a HTMX: una página completa o un
  fragmento? ¿Por qué importa?

### Fase 6 — Actualizar datos: marcar como completada
**Concepto:** rutas con parámetros (`/{id}`), actualizar un registro.
- [ ] Crear `POST /tasks/{id}/toggle`
- [ ] Hacer clic en una tarea para tacharla
- **Verifica:** ¿de dónde sale el `{id}` y cómo llega a tu función?

### Fase 7 — Borrar datos: completar el CRUD
**Concepto:** el método DELETE, `hx-confirm`, el ciclo CRUD completo.
- [ ] Crear `DELETE /tasks/{id}`
- [ ] Botón de borrar con confirmación
- **Verifica:** ya tienes Crear, Leer, Actualizar y Borrar. ¿Qué significa
  cada letra de CRUD y qué método HTTP usa cada una?

### Fase 8 — Pulir y desplegar (opcional, estírate aquí)
**Concepto:** despliegue, variables de entorno en producción, siguiente nivel.
- [ ] Agregar un contador de tareas pendientes
- [ ] Investigar cómo desplegar en Render o Railway (gratis)
- [ ] Abrir un Pull Request y dejar que **CodeRabbit** revise tu código
- **Verifica:** ¿qué cambia entre correr en tu máquina y correr "en la nube"?

---

## 🎯 Tu reto final (sin mirar la solución)

Cuando termines, borra el modelo `Task` y construye desde cero una
funcionalidad nueva tú solo, con Claude solo como tutor:

> **Agrega "categorías" a las tareas** (ej: Trabajo, Personal) y un filtro
> para ver solo las de una categoría.

Si logras eso explicando cada parte, ya eres fullstack junior. 🚀

