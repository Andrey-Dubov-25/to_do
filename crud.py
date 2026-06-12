from sqlalchemy.orm import Session

from database import TaskModel
from models import TaskResponse, TaskCreate


def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    """Возвращает список задач с пагинацией."""
    tasks = db.query(TaskModel).offset(skip).limit(limit).all()
    return [TaskResponse.model_validate(task) for task in tasks]

def get_task(db: Session, task_id: int):
    """Возвращает задачу по ее id."""
    return db.query(TaskModel).filter(TaskModel.id==task_id).first()


def create_task(db: Session, task: TaskCreate):
    """Создает новую задачу."""
    new_task = TaskModel(
        title=task.title,
        description=task.description,
        is_completed=task.is_completed
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def update_task(db: Session, task_id: int, task_new: TaskCreate):
    """Получает задачу по ее id и обновляет переданные поля.."""
    task = get_task(db, task_id)

    if not task:
        return None

    update_data = task_new.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int):
    """Получает задачу по ее id и удаляет."""
    task = get_task(db, task_id)

    if task:
        db.delete(task)
        db.commit()
        return True

    return False
