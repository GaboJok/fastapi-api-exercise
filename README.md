# FastAPI Exercise – API v1 (Local)

API REST construida con **FastAPI**, con versionamiento `/api/v1`, CRUD de tareas y un endpoint de **procesamiento local**
## Tech Stack
- Python 3.10+ (recomendado 3.11)
- FastAPI
- Uvicorn
- Pytest (pruebas)

## Estructura
```text
app/
  main.py
  api/v1/routes/
    tasks.py
    insights.py
  models/schemas.py
tests/
```

## Instalación
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

pip install -r requirements.txt
```

## Ejecutar local
```bash
uvicorn app.main:app --reload
```

- Health: http://127.0.0.1:8000/health
- Swagger: http://127.0.0.1:8000/docs

## Endpoints (v1)

### Tasks CRUD
- **POST** `/api/v1/tasks` (crear)
- **GET** `/api/v1/tasks` (listar)
- **GET** `/api/v1/tasks/{id}` (obtener)
- **PATCH** `/api/v1/tasks/{id}` (actualizar)
- **DELETE** `/api/v1/tasks/{id}` (eliminar)

Ejemplo (crear):
```bash
curl -X POST http://127.0.0.1:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Task 1\",\"description\":\"demo\"}"
```

### Creatividad (Procesamiento local) – Insights
- **GET** `/api/v1/insights/tasks/stats`

Devuelve:
- total de tareas
- tareas con/sin descripción
- longitud promedio del título
- top 10 palabras en títulos

Ejemplo:
```bash
curl http://127.0.0.1:8000/api/v1/insights/tasks/stats
```

## Pruebas
```bash
pytest -q
```

## Evidencia (capturas)

### 1) Uvicorn corriendo:
![Uvicorn](docs/screenshots/01-uvicorn.png)

### 2) Swagger:
![Swagger](docs/screenshots/02-swagger.png)

### 3) Crear una task (POST):
![Create Task](docs/screenshots/03-create-task.png)

### 4) Endpoint creativo:
![Insights](docs/screenshots/04-insights.png)
