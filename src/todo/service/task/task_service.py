from datetime import date, datetime
from typing import Any

from todo.persistence.model.task import Task, TaskStatus
from todo.persistence.uow import UnitOfWork


def insert_task(name: str, description: str, deadline: date, 
    project_id: int, uow: UnitOfWork) -> Task:
    task = Task(project_id, name, description, deadline)

    with uow:
        uow.task_repo.insert(task)

    return task


def delete_task(_id, uow: UnitOfWork) -> None:
    with uow:
        uow.task_repo.delete_by_id(_id)
        uow.commit()


def update_task(task_id: int, 
                changes: dict[str, Any], 
                uow: UnitOfWork) -> Task:
    with uow:
        task = uow.task_repo.get(task_id)
        
        for key, value in changes.items():
            if not hasattr(task, key):
                raise AttributeError(f"Project has no attribute '{key}'")
            setattr(task, key, value)

        uow.commit()

    return task

def close_pending_tasks(uow: UnitOfWork) -> None:
    with uow:
        tasks = uow.task_repo.get_all_unclosed_tasks_with_missed_deadline()
        for t in tasks:
            t.status = TaskStatus.DONE
            t.closed_at = datetime.now()
        
        uow.commit()
