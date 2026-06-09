from typing import Protocol, List
from src.domain.task import Task

class TaskRepository(Protocol):
    def save(self, task: Task) -> Task:
        ...

    def list_all(self) -> List[Task]:
        ...
