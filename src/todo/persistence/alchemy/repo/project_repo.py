from .repo import AlchemyRepository
from todo.persistence.model import Project


class AlchemyProjectRepository(AlchemyRepository[Project]):
    __model__ = Project
