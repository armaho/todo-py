from typing import Protocol

from todo.persistence.repo import Repository
from todo.persistence.model import Project


class ProjectRepository(Repository[Project], Protocol):
    pass
