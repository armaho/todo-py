from todo.config.env import get_env_int
from todo.persistence.model.project import Project, MAX_NAME_LEN, MAX_DESCRIPTION_LEN
from todo.persistence.uow.uow_factory import get_uow
from todo.validation import InvalidEntityError

def validate_updated_project(project: Project):
    if not project.name or len(project.name) > MAX_NAME_LEN:
        raise InvalidEntityError("Project name is too long")

    if not project.description or len(project.description) > MAX_DESCRIPTION_LEN:
        raise InvalidEntityError("Project description is too long")
    

_max_number_of_pojects: int = -1


def get_max_number_of_projects() -> int:
    global _max_number_of_pojects

    if _max_number_of_pojects == -1:
        try:
            _max_number_of_pojects = get_env_int("MAX_NUMBER_OF_PROJECTS")
        except ValueError:
            print("error: MAX_NUMBER_OF_PROJECTS should be int")

    return _max_number_of_pojects


def validate_new_project(project: Project):
    with get_uow() as uow:
        if (get_max_number_of_projects() <= uow.project_repo.count()):
            raise InvalidEntityError("Too many projects")

    validate_updated_project(project)

