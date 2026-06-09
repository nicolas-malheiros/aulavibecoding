from sqlmodel import create_engine, SQLModel, Session
from .config import settings

connect_args = {"check_same_thread": False}
engine = create_engine(
    settings.DATABASE_URL, 
    echo=settings.DEBUG, 
    connect_args=connect_args
)

def init_db():
    SQLModel.metadata.create_all(engine)
    with engine.connect() as connection:
        connection.exec_driver_sql("PRAGMA journal_mode=WAL;")

def get_session():
    with Session(engine) as session:
        yield session
