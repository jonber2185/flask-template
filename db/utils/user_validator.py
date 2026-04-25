import re
from errors import base as AppError

ALLOWED_ID_PATTERN = r'^[A-Za-z0-9._-]+$'
ALLOWED_PW_PATTERN = r'^[A-Za-z0-9!@#$%^&*()\-_+=\[\]{}:;,.?]+$'

class UserValidator:
    @staticmethod
    def validate_id(user_id: str):
        if not (4 <= len(user_id) <= 30):
            raise AppError.UserValidationError("ID MUST BE BETWEEN 4 AND 30 CHARACTERS.")
        if ' ' in user_id:
            raise AppError.UserValidationError("ID MUST NOT CONTAIN SPACES.")
        if not re.match(ALLOWED_ID_PATTERN, user_id):
            raise AppError.UserValidationError("ID FORMAT IS INVALID.")

    @staticmethod
    def validate_password(password: str):
        if len(password) < 8:
            raise AppError.UserValidationError("PASSWORD MUST BE AT LEAST 8 CHARACTERS.")
        if ' ' in password:
            raise AppError.UserValidationError("PASSWORD MUST NOT CONTAIN SPACES.")
        if not re.match(ALLOWED_PW_PATTERN, password):
             raise AppError.UserValidationError("PASSWORD CONTAINS INVALID SPECIAL CHARACTERS.")