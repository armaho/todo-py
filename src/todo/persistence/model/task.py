from dataclasses import dataclass, field
from datetime import date
from enum import Enum

from .project import Project
from .entity import Entity


MAX_NAME_LEN = 30
MAX_DESCRIPTION_LEN = 150


class TaskStatus(Enum):
    TODO = "todo"
    DOING = "doing"
    DONE = "done"


@dataclass
class Task(Entity):
    project_id: int
    name: str
    description: str
    deadline: date
    closed_at: date | None = field(default=None, init=False)
    status: TaskStatus = TaskStatus.TODO
    project: Project = field(init=False)
