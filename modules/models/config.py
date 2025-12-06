import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker, scoped_session
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env", override=False)

DB_URL = os.getenv("SQLALCHEMY_DATABASE_URI")

if not DB_URL:
    raise RuntimeError("SQLALCHEMY_DATABASE_URI is not set in environment!")

engine = create_engine(DB_URL)

db_session = scoped_session(
    sessionmaker(autocommit=False,
                autoflush=False,
                bind=engine))

Base = declarative_base()
