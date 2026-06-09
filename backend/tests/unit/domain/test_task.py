import pytest
from datetime import date
from src.domain.task import Task
from pydantic import ValidationError

def test_task_creation():
    task = Task(
        description="Test Task",
        completion_date=date(2026, 6, 15),
        responsible="John Doe"
    )
    assert task.description == "Test Task"
    assert task.responsible == "John Doe"
    assert task.creation_date is not None

def test_task_description_empty():
    with pytest.raises(ValidationError):
        Task.model_validate({
            "description": "",
            "completion_date": date(2026, 6, 15),
            "responsible": "John Doe"
        })
