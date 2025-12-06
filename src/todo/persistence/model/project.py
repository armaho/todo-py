from dataclasses import dataclass
from todo.persistence.model import Entity


@dataclass
class Project(Entity):
    name: str
    description: str

