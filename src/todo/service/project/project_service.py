from typing import Any
from todo.persistence.model import Project, project
from todo.persistence.uow import UnitOfWork


def insert_project(name: str, description: str, uow: UnitOfWork) -> Project:
    project = Project(name, description)
    
    with uow:
        uow.project_repo.insert(project)
        uow.commit()

    return project
    

def update_project(project_id: int, 
                   changes: dict[str, Any], 
                   uow: UnitOfWork) -> Project:
    with uow:
        project = uow.project_repo.get(project_id)
        
        for key, value in changes.items():
            if not hasattr(project, key):
                raise AttributeError(f"Project has no attribute '{key}'")
            setattr(project, key, value)

        uow.commit()

    return project

        
def delete_project(id: int, uow: UnitOfWork) -> None:
    with uow:
        project = uow.project_repo.get(id)
        uow.project_repo.delete(project)
        uow.commit()


def get_project(id: int, uow: UnitOfWork) -> Project:
    with uow:
        project = uow.project_repo.get(id)
        return project

def get_all_projects(uow: UnitOfWork) -> list[Project]:
    with uow:
        projects = uow.project_repo.get_all()
        return projects
