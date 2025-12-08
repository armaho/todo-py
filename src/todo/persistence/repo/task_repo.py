from typing import Protocol
from todo.persistence.model import Task
from todo.persistence.repo import Repository


class TaskRepository(Repository[Task], Protocol):
    def get_all_unclosed_tasks_with_missed_deadline(self) -> list[Task]: ...
