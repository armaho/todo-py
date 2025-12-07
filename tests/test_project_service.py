import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from todo.persistence.alchemy import AlchemyUnitOfWork
from todo.persistence.model import Project
from todo.persistence.uow import UnitOfWork
from todo.service import project
from todo.service.project import insert_project
from todo.persistence.alchemy.mapping import metadata


@pytest.fixture
def in_memory_uow() -> UnitOfWork:
    engine = create_engine("sqlite:///:memory:", echo=True)
    metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)
    
    return AlchemyUnitOfWork(session_factory)


def test_insert_and_get_project(in_memory_uow: UnitOfWork):
    with in_memory_uow:
        project = insert_project(name="todo project", 
                                 description="fuck this i wanna die", 
                                 uow=in_memory_uow)
        
        in_memory_uow.commit()

        assert project.id == 1

        p = in_memory_uow.project_repo.get(1)

        assert p.id == 1
        assert p.name == "todo project"
        assert p.description == "fuck this i wanna die"

