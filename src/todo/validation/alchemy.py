from typing import Callable
from sqlalchemy import event
from todo.persistence.model import Project, Task
from todo.persistence.model.entity import Entity
from todo.validation.project import validate_new_project, validate_updated_project
from todo.validation.task import validate_new_task, validate_updated_task

def create_listener(callback):
    return lambda mapper, connection, target: callback(target)

def setup_validation_alchemy():
    event.listen(Project, "before_insert", create_listener(validate_new_project))
    event.listen(Project, "before_update", create_listener(validate_updated_project))

    event.listen(Task, "before_insert", create_listener(validate_new_task))
    event.listen(Task, "before_update", create_listener(validate_updated_task))
