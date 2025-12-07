from typing import Protocol
from todo.persistence.model import Task
from todo.persistence.repo import Repository


class TaskRepository(Repository[Task], Protocol):
    pass
