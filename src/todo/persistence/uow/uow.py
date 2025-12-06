from abc import ABC, abstractmethod

from todo.persistence.repo import ProjectRepository


class UnitOfWork(ABC):
    project_repo: ProjectRepository

    @abstractmethod
    def rollback(self) -> None:
        pass

    @abstractmethod
    def commit(self) -> None:
        pass

    def __enter__(self) -> UnitOfWork:
        return self

    def __exit__(self, *args) -> None:
        self.rollback()
    
