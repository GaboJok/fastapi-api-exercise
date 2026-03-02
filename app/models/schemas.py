from pydantic import BaseModel, Field
from typing import Optional, List, Dict

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=300)

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=300)

class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str] = None

class TaskStats(BaseModel):
    total_tasks: int
    tasks_with_description: int
    tasks_without_description: int
    avg_title_length: float
    top_title_words: List[Dict[str, int]]
