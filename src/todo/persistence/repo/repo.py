from typing import Generic, Protocol, TypeVar

from todo.persistence.model import Entity


TEntity = TypeVar("TEntity", bound=Entity)


class Repository(Protocol, Generic[TEntity]):
    def get(self, id: int) -> TEntity: ...
    def insert(self, entity: TEntity) -> None: ...


