from flask import Blueprint

login_bp = Blueprint('login_bp', __name__)

import modules.login.api.login