from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from pathlib import Path
import os

BASE_DIR = Path(__file__).parent

# Load shared config
load_dotenv(BASE_DIR / ".env")

# Load environment-specific config
env = os.getenv("FLASK_ENV", "local")
load_dotenv(BASE_DIR / f".env.{env}")

from modules.models.config import Base
from modules import create_app

app, jwt = create_app()
db = SQLAlchemy(app, metadata=Base.metadata)
migrate = Migrate(app, db)

import modules.models.db

__all__ = ['app', 'db', 'migrate']
