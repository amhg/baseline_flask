from sqlalchemy import select, insert, update, delete
from sqlalchemy.orm import Session
from modules.models.db import Login
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.exceptions import InternalServerError, NotFound
from werkzeug.security import check_password_hash

class LoginRepository:

    def __init__(self, sess:Session):
        self.sess:Session = sess

    def insert(self, login:Login):
        try:
            sql = insert(Login).values(username=login.username,
                                       password=login.password,
                                       role=login.role
                                       )
            self.sess.execute(sql)
        except SQLAlchemyError as e:
            raise InternalServerError(f"Unexpected database error occurred {e}")
    
    
    def select_login_username(self, username:str, password:str):
        try:
            sql = select(Login).where(Login.username == username)
            result = self.sess.execute(sql).scalar()
            login_data = result

            if login_data is None:
                return None

            if not check_password_hash(login_data.password, password):
                return None

            return login_data

        except SQLAlchemyError as e:
            raise InternalServerError(f"Unexpected error occurred {e}")
