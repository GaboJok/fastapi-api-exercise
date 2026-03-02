from fastapi import APIRouter
from collections import Counter
import re
from app.models.schemas import TaskStats
from app.api.v1.routes import tasks as tasks_module

router = APIRouter()

WORD_RE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", re.UNICODE)

@router.get("/insights/tasks/stats", response_model=TaskStats)
def task_stats():
    """Procesamiento local: estadísticas básicas sobre las tareas (puntos extra)."""
    tasks = tasks_module.tasks_db

    total = len(tasks)
    with_desc = sum(1 for t in tasks if (t.get("description") or "").strip() != "")
    without_desc = total - with_desc

    if total == 0:
        avg_len = 0.0
    else:
        avg_len = sum(len((t.get("title") or "")) for t in tasks) / total

    words = []
    for t in tasks:
        title = (t.get("title") or "").strip()
        words.extend([w.lower() for w in WORD_RE.findall(title)])

    top = [{"word": w, "count": c} for w, c in Counter(words).most_common(10)]

    return {
        "total_tasks": total,
        "tasks_with_description": with_desc,
        "tasks_without_description": without_desc,
        "avg_title_length": round(avg_len, 2),
        "top_title_words": top,
    }
