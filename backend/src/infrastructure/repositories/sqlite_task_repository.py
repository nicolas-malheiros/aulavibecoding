from typing import List
from sqlmodel import Session, select
from src.domain.task import Task
from src.application.ports.task_repository import TaskRepository

class SQLiteTaskRepository(TaskRepository):
    def __init__(self, session: Session):
        self.session = session

    def save(self, task: Task) -> Task:
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def list_all(self) -> List[Task]:
        statement = select(Task)
        return self.session.exec(statement).all()
