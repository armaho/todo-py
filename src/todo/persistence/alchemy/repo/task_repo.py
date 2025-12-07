from todo.persistence.alchemy.repo import AlchemyRepository
from todo.persistence.model.task import Task


class AlchemyTaskRepository(AlchemyRepository[Task]):
    __model__ = Task
