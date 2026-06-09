from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from src.infrastructure.database import get_session
from src.infrastructure.repositories.sqlite_task_repository import SQLiteTaskRepository
from src.application.use_cases.create_task import CreateTaskUseCase, CreateTaskRequest
from src.application.use_cases.list_tasks import ListTasksUseCase
from src.domain.task import Task

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("", response_model=Task, status_code=201)
def create_task(request: CreateTaskRequest, session: Session = Depends(get_session)):
    repository = SQLiteTaskRepository(session)
    use_case = CreateTaskUseCase(repository)
    try:
        return use_case.execute(request)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("", response_model=List[Task])
def list_tasks(session: Session = Depends(get_session)):
    repository = SQLiteTaskRepository(session)
    use_case = ListTasksUseCase(repository)
    return use_case.execute()
