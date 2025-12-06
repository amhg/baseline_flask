import pytest
import json
from modules.models.db import Login
from werkzeug.security import generate_password_hash
from sqlalchemy import text
from modules.models.config import Base
from sqlalchemy import select

@pytest.mark.skip(reason="skip temporary")
@pytest.mark.usefixtures("clean_db")
def test_signup_success(client):
    payload = {
        "username": "testuser2",
        "password": "securepassword",
        "role": "user"
    }

    response = client.post(
        '/login/signup',
        data=json.dumps(payload),
        content_type='application/json'
    )

    assert response.status_code == 200
    assert "Login success testuser2" in response.json["message"]

@pytest.mark.usefixtures("clean_db")
def test_signup_duplicate_username(client, session):
    # Insert user directly into DB using the session fixture
    user = Login(
        username="duplicateuser",
        password=generate_password_hash("securepassword"),
        role="user"
    )
    session.add(user)
    session.commit()


    # Attempt to register same username via API
    response = client.post(
        '/login/signup',
        data=json.dumps({
            "username": "duplicateuser",
            "password": "securepassword",
            "role": "admin"
        }),
        content_type='application/json'
    )

    assert "username already exists" in response.json["message"].lower()


