import os
from flask import Flask
from pathlib import Path
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv

from modules.config_env import config_map

BASE_DIR = Path(__file__).parent.parent
jwt = JWTManager()

if not os.getenv("RUNNING_PYTEST"):
    load_dotenv(BASE_DIR / ".env")
    env = os.getenv("FLASK_ENV", "local")
    load_dotenv(BASE_DIR / f".env.{env}")
else:
    os.environ["FLASK_ENV"] = "testing"
    load_dotenv(BASE_DIR / ".env.testing", override=True)
    env = "testing"

def create_app():
    app = Flask(__name__)
    app.config.from_object(config_map[env])
    jwt.init_app(app)

    with app.app_context():
        from modules.login import login_bp

        app.register_blueprint(login_bp)

    return app, jwt
