from todo.config.env import get_env_int
from todo.persistence.model.task import Task, MAX_NAME_LEN, MAX_DESCRIPTION_LEN
from todo.persistence.uow.uow_factory import get_uow
from todo.validation import InvalidEntityError

def validate_updated_task(task: Task):
    if not task.name or len(task.name) > MAX_NAME_LEN:
        raise InvalidEntityError("Task name is too long")

    if not task.description or len(task.description) > MAX_DESCRIPTION_LEN:
        raise InvalidEntityError("Task description is too long")
    

_max_number_of_tasks: int = -1


def get_max_number_of_tasks() -> int:
    global _max_number_of_tasks

    if _max_number_of_tasks == -1:
        try:
            _max_number_of_tasks = get_env_int("MAX_NUMBER_OF_TASKS")
        except ValueError:
            print("error: MAX_NUMBER_OF_TASKS should be int")

    return _max_number_of_tasks


def validate_new_task(task: Task):
    with get_uow() as uow:
        if (get_max_number_of_tasks() <= uow.task_repo.count()):
            raise InvalidEntityError("Too many tasks")

    validate_updated_task(task)

