import bcrypt
from hashlib import sha256
from datetime import datetime, timedelta
from flask_jwt_extended import create_access_token, create_refresh_token

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def generate_tokens(identity) -> dict:
    access_token = create_access_token(identity=identity)
    refresh_token = create_refresh_token(identity=identity)
    hashed_refresh_token = sha256(refresh_token.encode()).hexdigest()
    return {"access_token": access_token, "refresh_token": refresh_token, "hashed_refresh_token": hashed_refresh_token}

def refresh_token(login_at, identity) -> dict:
    if not login_at: return True

    # check time for refresh
    expiration_date = login_at + timedelta(days=30)
    should_refresh = (expiration_date - datetime.now()) <= timedelta(days=7)

    # create new token
    if should_refresh: return generate_tokens(identity=identity)
    else:
        access_token = create_access_token(identity=identity)
        return {"access_token": access_token}

def check_token(token: str, hashed_token: str) -> bool:
    return sha256(token.encode()).hexdigest() == hashed_token
