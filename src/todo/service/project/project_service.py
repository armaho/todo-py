from todo.persistence.model import Project
from todo.persistence.uow import UnitOfWork


def insert_project(name: str, description: str, uow: UnitOfWork) -> Project:
    project = Project(name, description)
    
    with uow:
        uow.project_repo.insert(project)
        uow.commit()

    return project
    

def get_project(id: int, uow: UnitOfWork) -> Project:
    project: Project

    with uow:
        project = uow.project_repo.get(id)

    return project
        
