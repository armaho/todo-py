from abc import ABC, abstractmethod

from todo.persistence.repo import ProjectRepository, TaskRepository


class UnitOfWork(ABC):
    project_repo: ProjectRepository
    task_repo: TaskRepository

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
    

