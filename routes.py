from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

import crud
import models
from database import get_db


router = APIRouter(prefix='/tasks', tags=['tasks'])


@router.get(
    '/',
    response_model=list[models.TaskResponse]
)
def get_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Возвращает список задач с пагинацией."""
    return crud.get_tasks(db, skip=skip, limit=limit)


@router.get('/{task_id}')
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Возвращает задачу по ее id."""
    task = crud.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Задача не найдена'
        )

    return task

@router.post(
    '/', response_model=models.TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(task: models.TaskCreate, db: Session = Depends(get_db)):
    """Создает новую задачу."""
    return crud.create_task(db, task)


@router.patch('/{task_id}')
def update_task(
    task_id: int, task_new: models.TaskCreate, db: Session = Depends(get_db)
):
    """Обновляет переданные поля задачи."""
    task = crud.update_task(db, task_id, task_new)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Задача не найдена'
        )

    return task


@router.delete('/{task_id}')
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Удаляет задачу по ее id."""
    task = crud.delete_task(db, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Задача не найдена'
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
