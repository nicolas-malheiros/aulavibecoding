from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.infrastructure.database import init_db
from src.infrastructure.config import settings

from src.api.routes.tasks import router as tasks_router

from src.api.middleware.error_handler import ErrorHandlerMiddleware

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(ErrorHandlerMiddleware)

app.include_router(tasks_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health")
def health_check():
    return {"status": "ok"}
