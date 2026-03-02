from fastapi import FastAPI
from app.api.v1.routes.tasks import router as tasks_router
from app.api.v1.routes.insights import router as insights_router

app = FastAPI(title="FastAPI Exercise API", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(tasks_router, prefix="/api/v1", tags=["tasks"])
app.include_router(insights_router, prefix="/api/v1", tags=["insights"])
