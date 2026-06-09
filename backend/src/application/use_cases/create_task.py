from src.domain.task import Task
from src.application.ports.task_repository import TaskRepository
from pydantic import BaseModel
from datetime import date

class CreateTaskRequest(BaseModel):
    description: str
    completion_date: date
    responsible: str

class CreateTaskUseCase:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, request: CreateTaskRequest) -> Task:
        task = Task(
            description=request.description,
            completion_date=request.completion_date,
            responsible=request.responsible
        )
        return self.repository.save(task)
