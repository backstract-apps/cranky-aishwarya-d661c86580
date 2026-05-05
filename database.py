

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7cc9672bd2b2421e8b64c96383d17780-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5ODkxMzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmODY5LTJmMDEtNzcyZS04NzQwLTVjOWEwMzBmN2RiZSJdfSwicnciOnsibnMiOlsiMDE5ZGY4NjktMmYwMS03NzJlLTg3NDAtNWM5YTAzMGY3ZGJlIl19fSwicmlkIjoiOTk1NmI1MTctZTFmMC00ZmZmLTk1MjMtMWFmZDZlMDQxMmQyIn0.-bhcCaowDYpdjLY7XPERRMTHyYXlLyPQhdaCV8IxpdvwLvwzE4f5R-tSLUCx5XTkppJrq1sSWqJLtXEDtlWiAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

