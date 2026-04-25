from . import UserService
from ..repositories import AuthRepository
from ..entities import AuthEntity
from ..utils.security import (
    generate_tokens, 
    refresh_token as _refresh_token,
    check_token
)

import errors.base as AppError

class AuthService:
    def __init__(self):
        self.user_service = UserService()
        self.auth_repo = AuthRepository()
    
    def login(self, user_id, password, device_id, ip_address):
        # Authentication user
        self.user_service.verify_password(user_id, password)

        # create token
        identity={
            "user_id": user_id, 
            "device_id": device_id
        }
        tokens = generate_tokens(identity=identity)

        new_auth = AuthEntity(
            user_id=user_id,
            device_id=device_id,
            ip_address=ip_address,
            refresh_token=tokens['hashed_refresh_token']
        )
        # insert or update DB
        previous_user_auth = self.auth_repo.find_by_device_id(user_id, device_id)
        if previous_user_auth:
            self.auth_repo.update_token(new_auth)
        else: self.auth_repo.insert(new_auth)

        return {
            "access_token": tokens['access_token'], 
            "refresh_token": tokens['refresh_token']
        }

    def refresh_token(self, identity, old_token = ""):
        user_id = identity.get("user_id")
        device_id = identity.get("device_id")
        session = self.auth_repo.find_by_device_id(user_id, device_id)
        
        # check token
        if session is None:
            raise AppError.SessionTokenError("Invalid refresh token")
        if not check_token(old_token, session.refresh_token):
            raise AppError.SessionTokenStolenError()

        # create new token
        tokens = _refresh_token(session.login_at, session.user_id)
        if 'refresh_token' in tokens:
            session.refresh_token = tokens['hashed_refresh_token']
            self.auth_repo.update_token(session)
        
        return { "access_token": tokens['access_token'], "refresh_token": tokens['refresh_token'] }

    def logout(self, user_id, device_id):
        self.auth_repo.delete_token(user_id, device_id)
    
    def remove_device(self, user_id, device_id):
        self.auth_repo.delete_auth(user_id, device_id)