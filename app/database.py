from sqlmodel import create_engine, Session, SQLModel
import os

# Database file stored in your data directory for ZFS protection [cite: 161]
sqlite_file_name = "data/database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=False)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session