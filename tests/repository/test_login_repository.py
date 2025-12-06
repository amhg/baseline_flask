import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from modules.models.config import Base
from modules.models.db import Login
from werkzeug.security import generate_password_hash
from modules.login.repository.login import LoginRepository
from werkzeug.exceptions import NotFound
from dotenv import load_dotenv
from pathlib import Path
import os

"""
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent.parent / '.env.testing')

TEST_DB_URL = os.environ["SQLALCHEMY_DATABASE_URI"]

@pytest.fixture(scope="function")
def session():
    engine = create_engine(TEST_DB_URL)
    Session = sessionmaker(bind=engine)

    # Optional: create tables if needed (should be done once before tests)
    Base.metadata.create_all(engine)

    sess = Session()
    yield sess
    #sess.rollback()  # rollback any changes made during test
    sess.close()

    # Optional: drop tables after tests if you want clean slate
    #Base.metadata.drop_all(engine)

"""

#@pytest.mark.skip(reason="skipping temporarily")
def test_insert_and_select_login(session):
    repo = LoginRepository(session)

    hashed_password = generate_password_hash("testpassword")
    login = Login(username="testuser", password=hashed_password, role="admin")
    repo.insert(login)
    #session.commit()

    result = repo.select_login_username("testuser", "testpassword")
    assert result.username == "testuser"
    assert result.role == "admin"

def test_select_login_user_none(session):
    repo = LoginRepository(session)
    result = repo.select_login_username("nonexistent", "somepassword")
    assert result == None

def test_select_login_user_exists(session):
    repo = LoginRepository(session)

    hashed_password = generate_password_hash("testpassword")
    login = Login(username="testuser", password=hashed_password, role="admin")
    repo.insert(login)
    
    result = repo.select_login_username("testuser", "testpassword")
    assert result.username == "testuser"
