from typing import Generic, TypeVar

from sqlalchemy.orm import Session

from todo.persistence.model import Entity
from todo.persistence.errors import EntityNotFoundError


TEntity = TypeVar("TEntity", bound=Entity)


class AlchemyRepository(Generic[TEntity]):
    __model__: type[TEntity]

    def __init__(self, session: Session):
        self._session = session

    def get(self, id: int) -> TEntity:
        entity = self._session.get(self.__model__, id)
        if entity is None:
            raise EntityNotFoundError(
                    f"cannot find entity \"{self.__model__.__name__}\" "
                    f"with id={id}")

        return entity

    def insert(self, entity: TEntity) -> None:
        self._session.add(entity)
        print(f"idddddddddddd: {entity.id}")

