# 🛠️ SETUP.md — Instalar todo desde cero

Sigue esto en orden. Al terminar, tendrás la app corriendo en tu máquina.
Tiempo estimado: 20–30 minutos la primera vez.

---

## 1. Instalar las herramientas base

### Python (3.11 o superior)
- **Windows/Mac:** descarga desde [python.org/downloads](https://www.python.org/downloads/).
  En Windows, **marca la casilla "Add Python to PATH"** durante la instalación.
- **Mac (alternativa):** `brew install python`
- Verifica en la terminal:
  ```bash
  python --version    # debe decir 3.11 o más (en Mac quizá sea python3)
  ```

### Docker Desktop (para Postgres sin dolor)
- Descarga desde [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/).
- Ábrelo una vez para que arranque el motor.
- Verifica:
  ```bash
  docker --version
  ```
> ¿Por qué Docker? Instalar PostgreSQL a mano es la causa #1 de frustración
> al empezar. Docker te lo levanta con un comando y lo apaga igual de fácil.

### Un editor de código
- **VS Code** ([code.visualstudio.com](https://code.visualstudio.com/)) — recomendado.
- Instala las extensiones: **Python** y **Even Better TOML**.

### Git
- Descarga desde [git-scm.com](https://git-scm.com/downloads).
- Verifica: `git --version`

---

## 2. Descargar el proyecto

```bash
git clone https://github.com/TU_USUARIO/fastapi-htmx-starter.git
cd fastapi-htmx-starter
```

---

## 3. Levantar la base de datos

```bash
docker compose up -d
```
Esto arranca PostgreSQL en segundo plano. Para apagarlo después:
`docker compose down` (tus datos quedan guardados).

---

## 4. Preparar Python

Crea un **entorno virtual** (una "caja aislada" para las librerías de este
proyecto, así no ensucian tu Python global):

```bash
# Crear el entorno
python -m venv .venv        # en Mac/Linux usa python3

# Activarlo
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Mac/Linux:
source .venv/bin/activate

# Instalar las dependencias del proyecto
pip install -r requirements.txt
```
> Sabrás que el entorno está activo porque verás `(.venv)` al inicio de la
> línea de tu terminal.

---

## 5. Configurar variables de entorno

```bash
# Copia el ejemplo a un archivo .env real
cp .env.example .env        # en Windows: copy .env.example .env
```
No necesitas cambiar nada si usaste el `docker-compose.yml` tal cual.

---

## 6. ¡Correr la app!

```bash
uvicorn app.main:app --reload
```
Abre tu navegador en **http://localhost:8000** → deberías ver "Mis Tareas".

También visita **http://localhost:8000/docs** para ver la documentación
interactiva que FastAPI genera sola. 🎉

---

## ❓ Si algo falla

| Síntoma | Causa probable | Solución |
|---|---|---|
| `connection refused` a la BD | Docker no está corriendo | Abre Docker Desktop y repite `docker compose up -d` |
| `command not found: uvicorn` | Entorno virtual no activado | Reactiva el `.venv` (paso 4) |
| `python: command not found` | Python no está en PATH | Reinstala marcando "Add to PATH" / usa `python3` |
| El puerto 8000 está ocupado | Otra app lo usa | Corre con `--port 8001` |

Cuando te trabes, copia el error completo y pégaselo a Claude pidiéndole
que te explique **qué significa** antes de darte la solución.
