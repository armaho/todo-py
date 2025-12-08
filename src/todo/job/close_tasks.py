import schedule

from todo.persistence.uow.uow_factory import get_uow
from todo.service.task.task_service import close_pending_tasks

schedule.every(10).minutes.do(lambda : close_pending_tasks(get_uow()))
