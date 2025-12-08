from dataclasses import dataclass, field
from todo.persistence.model import Entity


MAX_NAME_LEN = 30
MAX_DESCRIPTION_LEN = 150


@dataclass
class Project(Entity):
    name: str
    description: str
    tasks: list = field(default_factory=list, init=False)


