import os
from modules.login import login_bp
from flask import request, jsonify, make_response
from werkzeug.security import generate_password_hash
from modules.login.repository.login import LoginRepository
from modules.models.config import db_session
from modules.models.db import Login
from flask_jwt_extended import (
     create_access_token,
     create_refresh_token    
)

import requests
import json

@login_bp.get('/greet')
def greet():
    return f"simple greet {os.getpid()}"


@login_bp.post('/login/signup')
def login_signup():
    print(f"Incoming request: {request.get_json()}")
    try:
        login_json = request.get_json()
        username = login_json['username']
        password = login_json['password']
        role = login_json['role']

        hashed_password = generate_password_hash(password)

        login = Login(username=username, password=hashed_password, role=role)

        with db_session() as sess:
            with sess.begin():
                repo = LoginRepository(sess)
                username_exist = repo.select_login_username(username, password)
                print(f'username_exist: {username_exist}')

                if username_exist is not None:
                    return jsonify(message = "Username already exists")
                
                repo.insert(login)
                return jsonify(message= f'Login success {username}')
    
    except Exception as e:
        return jsonify(f'an error ocurred {e} {e.__cause__}')
    
@login_bp.post('/login/auth')
def login_auth():
    try:
     login_json = request.get_json()
     username = login_json['username']
     password = login_json['password']

     with db_session() as sess:
         with sess.begin():
             repo = LoginRepository(sess)
             username_exist = repo.select_login_username(username, password)

             if username_exist is not None:
                 additional_claims = {"role": username_exist.role}
                 access_token = create_access_token(identity=username, additional_claims=additional_claims)
                 refresh_token = create_refresh_token(identity=username) 

                 response = make_response(jsonify(username = username,
                                                access_token = access_token,
                                                refresh_token = refresh_token ), 200)
                 return response

             return jsonify(message = "User not registered")
     
    except Exception as e:
        return jsonify(f'an error ocurred {e} {e.__cause__}')
    