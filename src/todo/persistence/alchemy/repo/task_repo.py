from datetime import datetime

from todo.persistence.alchemy.repo import AlchemyRepository
from todo.persistence.model.task import Task, TaskStatus


class AlchemyTaskRepository(AlchemyRepository[Task]):
    __model__ = Task

    def get_all_unclosed_tasks_with_missed_deadline(self) -> list[Task]: 
        now = datetime.now() 
        return self._session.query(Task).filter(Task.status != TaskStatus.DONE,
            Task.deadline != None,
            Task.deadline < now).all()
                  
