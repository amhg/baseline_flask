# conftest.py

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from modules.models.db import Base  # Your SQLAlchemy Base
import os

# Load from env or hardcode your test DB URL (running in Docker)
DATABASE_URL = os.getenv("TEST_DATABASE_URL", "mysql+mysqlconnector://flaskuser:flaskpass@localhost/test_db")

# Create engine and sessionmaker once
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# --- SESSION-SCOPED FIXTURE: Create & drop schema once per test run ---
@pytest.fixture(scope="session", autouse=True)
def setup_database():
    print("Creating test schema...")
    Base.metadata.create_all(bind=engine)
    yield
    print("Dropping test schema...")
    Base.metadata.drop_all(bind=engine)


# --- FUNCTION-SCOPED FIXTURE: Truncate tables after each test ---
@pytest.fixture(scope="function")
def session():
    """Yields a DB session and truncates tables after the test."""
    sess = SessionLocal()
    yield sess
    # Truncate all tables in reverse dependency order
    for table in reversed(Base.metadata.sorted_tables):
        sess.execute(text(f'TRUNCATE TABLE "{table.name}" RESTART IDENTITY CASCADE'))
    sess.commit()
    sess.close()
