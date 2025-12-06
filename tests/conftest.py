import importlib
import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from modules.models.config import Base
from modules import create_app
from dotenv import load_dotenv
from pathlib import Path
import pytest
from sqlalchemy import text
from modules.models.config import engine, Base, db_session

os.environ["FLASK_SKIP_DOTENV"] = "1"

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent.parent / '.env.testing', override=True)
TEST_DB_URL = os.environ["SQLALCHEMY_DATABASE_URI"]

@pytest.fixture(scope="session")
def engine():
    engine = create_engine(TEST_DB_URL)
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)

@pytest.fixture(scope="function")
def session(engine):
    """Provide a transactional scope around each test."""
    connection = engine.connect()
    transaction = connection.begin()

    Session = sessionmaker(bind=connection)
    sess = Session()

    yield sess  # This is what you'll pass to your repository/services

    sess.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def clean_db(engine):
    yield
    with engine.begin() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(text(f"TRUNCATE TABLE {table.name}"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))


@pytest.fixture(scope="session")
def app():
    app, jwt = create_app()
    return app

@pytest.fixture
def client(app, session):
    from modules.models.config import db_session
    db_session.remove()
    db_session.configure(bind=session.bind)

    with app.test_client() as client:
        yield client
