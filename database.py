

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ab42a609fef041c9ba7688107eb0a58c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg5OTY0ODAsInAiOnsicm9hIjp7Im5zIjpbImQwNWQyNjRlLTRhZTAtNGI4MS05MGQyLWVlODM2OTI0NmRhMCJdfSwicnciOnsibnMiOlsiZDA1ZDI2NGUtNGFlMC00YjgxLTkwZDItZWU4MzY5MjQ2ZGEwIl19fSwicmlkIjoiZDVmMGM0NjEtYmZmOS00YzMxLTk2ZDgtOTc0YmNmZjRjMDIzIn0.5954h2sBG12PSmaaIh60qvO5C1mQvbqDOy1esuk26txijS8a3oMgjGsymE7opuxMcqmsmqE25TQByPNNhP6tBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

