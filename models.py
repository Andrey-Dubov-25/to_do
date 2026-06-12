from datetime import datetime

from pydantic import BaseModel


class TaskResponse(BaseModel):
    """Модель задачи в API."""
    id: int
    title: str
    description: str | None = None
    is_completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TaskCreate(BaseModel):
    """Модель создания задачи."""
    title: str
    description: str | None = None
    is_completed: bool = False


class TaskUpdate(BaseModel):
    """Модель обновления задачи."""
    title: str | None = None
    description: str | None = None
    is_completed: str | None = None
