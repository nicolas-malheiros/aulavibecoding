from typing import List
from src.domain.task import Task
from src.application.ports.task_repository import TaskRepository

class ListTasksUseCase:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self) -> List[Task]:
        return self.repository.list_all()
